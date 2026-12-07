#!/usr/bin/env python3
"""Unfiltered, true-local-time dump of one date range from a Timeline export -> data/timeline/<name>_detail.md

    python3 scripts/timeline/timeline_detail.py 2026-06-10 2026-06-19 puglia

The export prints every time in the exporting phone's zone (+03:00), but each segment carries the real local
offset in *TimezoneUtcOffsetMinutes. Convert with that. Stops get the named OSM features within 40 m (Overpass).
"""
import glob, json, math, os, sys, time, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
a, b, name = sys.argv[1:4]
src = max(glob.glob(os.path.join(ROOT, "data", "timeline", "Timeline-*.json")), key=os.path.basename)
S = json.load(open(src))["semanticSegments"]
CACHE = os.path.join(ROOT, "data", "timeline", "overpass_cache.json")
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}


def local(ts, off):
    return datetime.fromisoformat(ts).astimezone(timezone(timedelta(minutes=off)))


def ll(s):
    x, y = s.replace("°", "").split(",")
    return float(x), float(y)


def km(p, q):
    la1, lo1, la2, lo2 = map(math.radians, (*p, *q))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


KEYS = ("amenity", "tourism", "shop", "historic", "leisure", "natural", "man_made", "railway", "aeroway")


MIRRORS = ["https://overpass-api.de/api/interpreter", "https://overpass.kumi.systems/api/interpreter", "https://overpass.private.coffee/api/interpreter"]
POI = os.path.join(ROOT, "data", "timeline", "poicache.json")  # Nominatim names from an earlier pass
poi = json.load(open(POI)) if os.path.exists(POI) else {}


def near(p):
    k = f"{p[0]:.5f},{p[1]:.5f}"
    if k not in cache or cache[k][:1] and str(cache[k][0]).startswith("(lookup failed"):
        q = f'[out:json][timeout:25];nwr(around:45,{p[0]},{p[1]})["name"];out tags center 25;'
        for attempt in range(6):
            try:
                r = urllib.request.Request(MIRRORS[attempt % 3], data=urllib.parse.urlencode({"data": q}).encode(), headers={"User-Agent": "calatorii-travels/1.0 (personal)"})
                els = json.load(urllib.request.urlopen(r, timeout=40))["elements"]
                cache[k] = sorted({f'{e["tags"]["name"]} [{next((e["tags"][x] for x in KEYS if x in e["tags"]), e["tags"].get("building", "?"))}]' for e in els})[:8]
                break
            except Exception as e:
                time.sleep(3 + 2 * attempt)
        else:
            return ["(overpass unavailable)"] + nominatim(p)
        json.dump(cache, open(CACHE, "w"), ensure_ascii=False)
        time.sleep(1.2)
    return cache[k] + nominatim(p)


def nominatim(p):
    v = poi.get(f"{p[0]:.4f},{p[1]:.4f}")
    return [f'OSM-reverse: {v["name"]} [{v["type"]}] {v["town"]}'] if v and v.get("name") not in ("", "?") else []


rows = []
for s in S:
    so, eo = s.get("startTimeTimezoneUtcOffsetMinutes"), s.get("endTimeTimezoneUtcOffsetMinutes")
    if so is None or eo is None:
        continue  # timelinePath / timelineMemory carry no offset: not used for stops
    st, en = local(s["startTime"], so), local(s["endTime"], eo)
    if not (a <= st.strftime("%Y-%m-%d") <= b):
        continue
    mins = (en.astimezone(timezone.utc) - st.astimezone(timezone.utc)).total_seconds() / 60
    if "visit" in s:
        v = s["visit"]; c = v["topCandidate"]
        rows.append((st, en, "VISIT", f'L{v.get("hierarchyLevel")} {c.get("semanticType")} p={c.get("probability", 0):.2f} {mins:.0f} min', ll(c["placeLocation"]["latLng"]), None))
    elif "activity" in s:
        x = s["activity"]; t = x["topCandidate"]; d = x.get("distanceMeters", 0) / 1000
        sp = d / (mins / 60) if mins else 0
        extra = f' parking@{datetime.fromisoformat(x["parking"]["startTime"]).astimezone(timezone(timedelta(minutes=eo))).strftime("%H:%M")}' if "parking" in x else ""
        rows.append((st, en, "MOVE", f'{t["type"].replace("IN_", "")} p={t.get("probability", 0):.2f} {d:.1f} km {mins:.0f} min avg {sp:.0f} km/h{extra}', ll(x["start"]["latLng"]), ll(x["end"]["latLng"])))
rows.sort(key=lambda r: (r[0], r[1]))
out, day = [f"# {name} Timeline detail ({a} to {b}), local time per segment offset\n"], None
for st, en, kind, info, p, q in rows:
    if st.strftime("%a %d %b") != day:
        day = st.strftime("%a %d %b"); out.append(f"\n## {day}\n")
    if kind == "VISIT":
        pois = near(p) if (en - st).total_seconds() >= 300 else []
        out.append(f"- {st:%H:%M}–{en:%H:%M}  **VISIT** {info}  ({p[0]:.5f},{p[1]:.5f})  {'; '.join(pois)}")
    else:
        out.append(f"- {st:%H:%M}–{en:%H:%M}  MOVE {info}  ({p[0]:.4f},{p[1]:.4f}) → ({q[0]:.4f},{q[1]:.4f})")
open(os.path.join(ROOT, "data", "timeline", f"{name}_detail.md"), "w").write("\n".join(out))
print(len(rows), "segments written")
