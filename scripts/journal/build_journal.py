#!/usr/bin/env python3
"""Build a bilingual (EN/RO) trip journal -> <slug>.html, same look as puglia.html.

    python3 scripts/build_journal.py puglia-2026

Reads data/journal/<name>/: meta.json, day-NN.json, dials.json. Any text may be a plain string (same in both
languages) or {"en": ..., "ro": ...}. Paragraph lists are {"en": [...], "ro": [...]}. Photos live in assets/<meta.assets>/<file>.jpg (default assets/<slug>).
Styles are in scripts/journal.css and behaviour in scripts/journal.js.
"""
import glob, html, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
E = html.escape


def L(x):
    """inline bilingual text"""
    if isinstance(x, dict):
        return f'<span data-l="en">{E(x["en"])}</span><span data-l="ro">{E(x["ro"])}</span>'
    return E(str(x))


def en(x):
    return x["en"] if isinstance(x, dict) else str(x)


def ro(x):
    return x["ro"] if isinstance(x, dict) else str(x)


def paras(x):
    if isinstance(x, dict):
        return "".join(f'<p data-l="{k}">{E(p)}</p>' for k in ("en", "ro") for p in x[k])
    return "".join(f"<p>{E(p)}</p>" for p in x)


CSS = open(os.path.join(ROOT, "scripts", "journal", "journal.css")).read()
JS = open(os.path.join(ROOT, "scripts", "journal", "journal.js")).read()
DIAL = {
    "road": ("km by road", "km cu mașina"), "walk": ("km on foot", "km pe jos"), "fly": ("km by air", "km cu avionul"),
    "sea": ("km by boat", "km cu barca"), "photos": ("photos & clips", "poze și clipuri"),
}


def main(name):
    base = os.path.join(ROOT, "data", "journal", name)
    m = json.load(open(os.path.join(base, "meta.json")))
    dials = json.load(open(os.path.join(base, "dials.json")))
    days = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(base, "day-*.json")))]
    slug, A = m["slug"], "assets/" + m.get("assets", m["slug"])
    img = lambda f: f"{A}/{f}.jpg"

    chapters, dishes = [], []
    for c in days:
        dl = dials.get(str(c["day"]), {})
        dial = "".join(
            f'<div><b>{dl[k]:g}</b><span>{L({"en": DIAL[k][0], "ro": DIAL[k][1]})}</span></div>'
            for k in ("road", "walk", "fly", "sea", "photos") if dl.get(k, 0) >= 1
        )
        stops = "".join(f'<li><time>{E(t)}</time><span>{L(p)}<small>{L(n)}</small></span></li>' for t, p, n in c["stops"])
        figs = ""
        for ph in c["photos"]:
            f, cap, dish = ph[0], ph[1], len(ph) > 2 and ph[2]
            figs += (f'<figure class="ph{" dish" if dish else ""}" data-en="{E(en(cap))}" data-ro="{E(ro(cap))}">'
                     f'<img loading="lazy" src="{img(f)}" alt="{E(en(cap))}"><figcaption>{L(cap)}</figcaption></figure>')
            if dish:
                dishes.append((c["date"], cap, f))
        src = "".join(f'<li><a href="{E(u)}" rel="noreferrer" target="_blank">{E(t)}</a></li>' for t, u in c.get("sources", []))
        n = c["day"] - 10
        chapters.append(f'''<section class="day-sec" id="day-{n:02d}"><div class="wrap"><article class="full-day {c["kind"]}">
<div class="full-day-head"><div class="big-date">{L({"en": f"Day {n}", "ro": f"Ziua {n}"})}<strong>{L(c["date"])}</strong></div><h3>{L(c["title"])}</h3><span class="day-badge">{L(c["badge"])}</span></div>
<div class="dials">{dial}</div>
<div class="chapter-body"><div class="story">{paras(c["story"])}</div><aside class="stops"><h4>{L({"en": "From our Timeline", "ro": "Din Timeline-ul nostru"})}</h4><ol>{stops}</ol></aside></div>
{f'<div class="gallery">{figs}</div>' if figs else '<div style="height:26px"></div>'}
{f'<details class="src"><summary>{L({"en": "Sources", "ro": "Surse"})}</summary><ul>{src}</ul></details>' if src else ''}
</article></div></section>''')

    dish_cards = "".join(
        f'<figure class="dish-card" data-en="{E(en(cap))}" data-ro="{E(ro(cap))}"><img loading="lazy" src="{img(f)}" alt="{E(en(cap))}"><figcaption><b>{L(d)}</b>{L(cap)}</figcaption></figure>'
        for d, cap, f in dishes)
    lands = "".join(
        f'<article class="land"><img loading="lazy" src="{img(l["photo"])}" alt="{E(en(l["name"]))}"><div><small>{L(l["where"])}</small><h3>{L(l["name"])}</h3>'
        f'{paras(l["text"])}</div></article>' for l in m["landmarks"])
    pv = m["plan_vs"]
    badge = {"planned": ("as planned", "ca planificat"), "swapped": ("swapped", "inversat"), "extended": ("extended", "extins")}
    rows = "".join(
        f'<div class="pv-row {r["v"]}"><div class="pv-day">{L(r["day"])}</div><div><small>{L({"en": "Planned", "ro": "Planificat"})}</small>{L(r["plan"])}</div>'
        f'<div><small>{L({"en": "What happened", "ro": "Ce s-a întâmplat"})}</small>{L(r["real"])}</div>'
        f'<div class="pv-v">{L({"en": badge[r["v"]][0], "ro": badge[r["v"]][1]})}</div></div>' for r in pv["rows"])
    stats = "".join(f'<div class="stat"><b>{E(a)}</b><span>{L(b)}</span></div>' for a, b in m["stats"])
    stamp = m["stamp"]
    meta = "".join(f'<div><small>{L(k)}</small><strong>{L(v)}</strong></div>' for k, v in stamp["meta"])
    route = "<i> → </i>".join(L(x) for x in stamp["route"])
    nav = "".join(f'<a href="#{a}">{L(t)}</a>' for a, t in m["nav"])
    js = JS.replace("%TRIP%", json.dumps(m["map"]["trip"])).replace("%STOPS%", json.dumps(m["map"]["stops"]))
    page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<meta name="description" content="{E(en(m["meta"]))}"/><title>{E(en(m["title"]))}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"/><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="anonymous"/>
<link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&amp;family=DM+Sans:wght@400;500;600&amp;family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,600;1,6..72,500&amp;display=swap" rel="stylesheet"/>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css"/>
<style>{CSS}</style></head><body>
<header class="topbar"><a class="brand" href="index.html">Calatorii<span>.</span></a><nav>{nav}<a href="travels.html">{L({"en": "All travels", "ro": "Toate călătoriile"})}</a></nav>
<div class="lang"><button type="button" data-set-lang="en">EN</button><button type="button" data-set-lang="ro">RO</button></div></header>
<section class="hero"><img class="hero-img" src="{img(m["hero"])}" alt=""/><div class="wrap hero-grid"><div><div class="kicker">{L(m["kicker"])}</div><h1>{L(m["h1"][0])}<span>{L(m["h1"][1])}</span></h1><p class="hero-copy">{L(m["hero_copy"])}</p></div>
<div class="hero-stamp"><div class="stamp-head"><span>{L({"en": "Journal", "ro": "Jurnal"})}</span><span>2026</span></div><div class="stamp-body"><div class="route-big">{route}</div><div class="stamp-meta">{meta}</div></div></div></div></section>
<section class="section"><div class="wrap intro"><div>{paras(m["intro"])}<p class="guide-link"><a href="{E(m["guide"]["href"])}">{L(m["guide"]["label"])} →</a></p></div><div class="stats">{stats}</div></div></section>
<section class="section" id="route" style="padding-top:0"><div class="wrap"><div class="section-head"><span class="section-no">{L({"en": "The route", "ro": "Traseul"})}</span><h2>{L(m["route_h"])}</h2><p class="section-note">{L(m["route_note"])}</p></div><div id="map"></div></div></section>
{"".join(chapters)}
<section class="section pv-sec" id="plan"><div class="wrap"><div class="section-head"><span class="section-no">{L({"en": "Plan vs real", "ro": "Plan vs realitate"})}</span><h2>{L(pv["h"])}</h2><p class="section-note">{L(pv["note"])}</p></div>{rows}<p class="pv-score">{L(pv["score"])}</p></div></section>
<section class="section table-sec" id="table"><div class="wrap"><div class="section-head"><span class="section-no">{L({"en": "Food", "ro": "Mâncare"})}</span><h2>{L({"en": "On the table", "ro": "Pe masă"})}</h2><p class="section-note">{L(m["table_note"])}</p></div><div class="dishes">{dish_cards}</div></div></section>
<section class="section land-sec" id="landmarks"><div class="wrap"><div class="section-head"><span class="section-no">{L({"en": "Landmarks", "ro": "Locuri"})}</span><h2>{L(m["land_h"])}</h2><p class="section-note">{L(m["land_note"])}</p></div><div class="lands">{lands}</div></div></section>
<footer><div class="wrap"><div class="foot-note">{paras(m["footnote"])}</div><span>Calatorii · {L({"en": "Journal", "ro": "Jurnal"})}</span></div></footer>
<div class="lb" id="lb"><figure><img alt=""/><figcaption></figcaption></figure></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script><script src="data/trips.js"></script><script>{js}</script></body></html>'''
    open(os.path.join(ROOT, slug + ".html"), "w").write(page)
    missing = [p[0] for c in days for p in c["photos"] if not os.path.exists(os.path.join(ROOT, A, p[0] + ".jpg"))]
    print(f"{slug}.html: {len(days)} days, {len(dishes)} dishes, {len(m['landmarks'])} landmarks; missing images: {missing or 'none'}")


if __name__ == "__main__":
    main(sys.argv[1])
