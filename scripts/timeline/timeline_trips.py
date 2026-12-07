#!/usr/bin/env python3
"""Turn a Google Maps on-device Timeline export into data/trips.js (window.TRIPS, so travels.html works from file://).

    python3 scripts/timeline/timeline_trips.py [data/timeline/Timeline-*.json]   (default: newest in data/timeline/)

A trip = a run of located points more than AWAY_KM from every home Google
labelled HOME, ending when you're back near a home. Only away points are
published, so home and everyday routes never leave this machine.
City names come from OpenStreetMap Nominatim, cached in data/timeline/geocache.json.
"""
from bisect import bisect_left, bisect_right
import glob, json, math, os, sys, time, urllib.parse, urllib.request
from collections import Counter, defaultdict
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
AWAY_KM = 100
VIA = {"2020-01-16": [(55.976, 37.413)]}  # stopovers Timeline missed, by trip start date: Bucharest > Moscow > Phuket
FLY_KM = 500            # unexplained jump bigger than this = flight
MIN_HOURS = 20          # ponytail: drops day trips; lower it to keep them
MAX_PATH = 400          # points per trip polyline
CACHE = os.path.join(ROOT, "data", "timeline", "geocache.json")


def ll(s):
    a, b = s.replace("°", "").split(",")
    return float(a), float(b)


def km(p, q):
    la1, lo1, la2, lo2 = map(math.radians, (*p, *q))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def t(s):
    return datetime.fromisoformat(s)


def homes(segs):
    """Cluster HOME-labelled visits to ~10 km cells; keep cells seen often."""
    c = Counter()
    for s in segs:
        v = s.get("visit", {}).get("topCandidate", {})
        if v.get("semanticType") in ("HOME", "INFERRED_HOME"):
            la, lo = ll(v["placeLocation"]["latLng"])
            c[(round(la, 1), round(lo, 1))] += 1
    return [k for k, n in c.items() if n >= 10]


def points(segs):
    """Every located (time, (lat, lng), kind) in the export, time-sorted."""
    out = []
    for s in segs:
        if "visit" in s:
            out.append((t(s["startTime"]), ll(s["visit"]["topCandidate"]["placeLocation"]["latLng"]), "visit", s))
        elif "activity" in s:
            a = s["activity"]
            out.append((t(s["startTime"]), ll(a["start"]["latLng"]), "move", s))
            out.append((t(s["endTime"]), ll(a["end"]["latLng"]), "move", s))
        elif "timelinePath" in s:
            out += [(t(p["time"]), ll(p["point"]), "path", None) for p in s["timelinePath"]]
    out.sort(key=lambda p: p[0])
    return out


def split_trips(pts, home):
    trips, cur = [], []
    for p in pts:
        if min(km(p[1], h) for h in home) > AWAY_KM:
            cur.append(p)
        elif cur:
            trips.append(cur)
            cur = []
    if cur:
        trips.append(cur)
    return [tr for tr in trips if (tr[-1][0] - tr[0][0]).total_seconds() >= MIN_HOURS * 3600]


def geocode(lat, lng, cache):
    key = f"{lat:.2f},{lng:.2f}"
    if key not in cache:
        q = urllib.parse.urlencode({"lat": lat, "lon": lng, "format": "jsonv2", "zoom": 10, "accept-language": "en"})
        req = urllib.request.Request(f"https://nominatim.openstreetmap.org/reverse?{q}",
                                     headers={"User-Agent": "calatorii-travels/1.0 (personal travel page)"})
        try:
            a = json.load(urllib.request.urlopen(req, timeout=20)).get("address", {})
            name = next((a[k] for k in ("city", "town", "village", "municipality", "county", "state") if k in a), "?")
            cache[key] = {"name": name, "country": a.get("country", "?"), "cc": a.get("country_code", "").upper()}
        except Exception as e:  # leave uncached so a rerun retries
            print("  geocode failed", key, e, file=sys.stderr)
            return {"name": "?", "country": "?", "cc": ""}
        time.sleep(1.1)  # Nominatim policy: max 1 req/s
        with open(CACHE, "w") as f:
            json.dump(cache, f)
    return cache[key]


def summarise(tr, cache, pts, times):
    start, end = tr[0][0], tr[-1][0]
    # extend with the last point at home before and the first after, so legs to/from home are drawn
    i, j = bisect_left(times, start), bisect_right(times, end)
    ext = pts[max(i - 1, 0):i] + tr + pts[j:j + 1]
    ext[min(i, 1):min(i, 1)] = [(start, w, "path", None) for w in VIA.get(start.strftime("%Y-%m-%d"), [])]
    # places: visit clusters (~5 km), ranked by time spent
    stay = defaultdict(float)
    where = {}
    for _, (la, lo), kind, s in tr:
        if kind == "visit":
            cell = (round(la * 20) / 20, round(lo * 20) / 20)
            stay[cell] += (t(s["endTime"]) - t(s["startTime"])).total_seconds() / 3600
            where.setdefault(cell, (la, lo))
    places, seen = [], set()
    for cell, hours in sorted(stay.items(), key=lambda kv: -kv[1]):
        g = geocode(*where[cell], cache)
        if g["name"] == "?":  # lookup failed or open sea: skip, rerun retries uncached ones
            continue
        if (g["name"], g["cc"]) in seen:
            next(p for p in places if (p["name"], p["cc"]) == (g["name"], g["cc"]))["hours"] += round(hours, 1)
            continue
        seen.add((g["name"], g["cc"]))
        places.append({**g, "lat": round(where[cell][0], 3), "lng": round(where[cell][1], 3), "hours": round(hours, 1)})
    if not places:  # no visits recorded: name the farthest point
        g = geocode(*tr[len(tr) // 2][1], cache)
        places = [{**g, "lat": round(tr[len(tr) // 2][1][0], 3), "lng": round(tr[len(tr) // 2][1][1], 3), "hours": 0}]

    modes, seen_seg = Counter(), set()
    ivs = {(t(s["startTime"]), t(s["endTime"])) for *_, kind, s in ext if kind == "move"}
    for a, b in zip(ext, ext[1:]):
        if any(st < b[0] and en > a[0] for st, en in ivs):  # a recorded movement already covers this span
            continue
        # ponytail: a >FLY_KM jump with no recorded movement is assumed to be a flight (a data hole on a road trip would be mislabelled)
        if km(a[1], b[1]) > FLY_KM:
            modes["FLYING"] += km(a[1], b[1])
    for *_, kind, s in tr:
        if kind == "move" and id(s) not in seen_seg:
            seen_seg.add(id(s))
            a = s["activity"]
            modes[a["topCandidate"]["type"]] += a.get("distanceMeters", 0) / 1000
    path = [(round(p[1][0], 3), round(p[1][1], 3)) for p in ext]
    path = [p for i, p in enumerate(path) if i == 0 or p != path[i - 1]]
    step = max(1, len(path) // MAX_PATH)
    countries = list(dict.fromkeys(p["country"] for p in places if p["country"] != "?"))
    return {
        "id": start.strftime("%Y-%m-%d"),
        "start": start.isoformat(), "end": end.isoformat(),
        "nights": (end.date() - start.date()).days,
        "countries": countries,
        "cc": list(dict.fromkeys(p["cc"] for p in places if p["cc"])),
        "places": places[:12],
        "km": round(sum(modes.values())),
        "modes": {k: round(v) for k, v in modes.most_common() if v >= 1},
        "path": path[::step] + ([path[-1]] if path[::step][-1] != path[-1] else []),
    }


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else max(glob.glob(os.path.join(ROOT, "data", "timeline", "Timeline*.json")), key=os.path.basename)  # date in filename
    segs = json.load(open(src))["semanticSegments"]
    home = homes(segs)
    pts = points(segs)
    times = [p[0] for p in pts]
    trips = split_trips(pts, home)
    print(f"{src}: {len(home)} home cells, {len(trips)} trips", file=sys.stderr)
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    out = []
    for i, tr in enumerate(trips, 1):
        out.append(summarise(tr, cache, pts, times))
        print(f"  [{i}/{len(trips)}] {out[-1]['id']} {', '.join(p['name'] for p in out[-1]['places'][:3])}", file=sys.stderr)
    with open(os.path.join(ROOT, "data", "trips.js"), "w") as f:
        f.write("window.TRIPS = ")
        json.dump({"generated": datetime.now().isoformat(timespec="seconds"), "trips": out}, f, separators=(",", ":"), ensure_ascii=False)
        f.write(";\n")


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        assert ll("45.0850067°, 23.4476147°") == (45.0850067, 23.4476147)
        assert 200 < km((44.43, 26.10), (45.08, 23.45)) < 240  # Bucharest-Gorj ~220 km
        h = [(44.4, 26.1)]
        T = lambda d: t(f"2026-06-{d:02d}T12:00:00+03:00")
        pts = [(T(1), (44.4, 26.1), "path", None), (T(2), (41.1, 16.9), "path", None),
               (T(5), (40.0, 18.3), "path", None), (T(6), (44.4, 26.1), "path", None)]
        assert len(split_trips(pts, h)) == 1 and len(split_trips(pts, h)[0]) == 2
        print("ok")
    else:
        main()
