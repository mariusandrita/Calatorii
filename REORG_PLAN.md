# REORG_PLAN (2026-12-06)

Untouched: `Bruxelles/`, `.git/`, `_archive/` contents, `.claude/`, `IG/` internals (already arranged), public HTML URLs.

## Target tree
```
index.html travels.html marrakech.html puglia.html puglia-journal.html   public pages (URLs unchanged)
README.md IG_SOCIAL.md CLEANUP_LOG.md REORG_PLAN.md .gitignore
assets/puglia/{food,journal}/     page media per trip
data/trips.js  data/journal/<trip>/  data/timeline/ (gitignored raw exports + caches)
scripts/{journal,ig,timeline}/    tools
stamps/ (+ stamps/alt/)           canonical stamp SVGs
tools/stamp-app/                  Next.js stamp album
trips/puglia-2026/ trips/marrakech/   per-trip research / working notes
IG/                               unchanged
```

## Moves (old -> new, reason)
- Puglia_2026-06-11_to_2026-06-18/ -> trips/puglia-2026/ : trip material under trips/, slug matches data/journal/puglia-2026; filenames lowercased (index links rewritten)
- data/marrakech_*.md -> trips/marrakech/*.md : research notes, not site data
- timeline/ -> data/timeline/ : raw exports and caches are data (still gitignored); 3 scripts updated
- assets/puglia-food/ -> assets/puglia/food/ ; assets/puglia-journal/ -> assets/puglia/journal/ : assets/<trip>/; build_journal.py reads optional `assets` key from meta.json
- assets/matera-stamp.svg -> stamps/alt/matera_round.svg : not a byte duplicate (alternate round design), so kept, merged into the stamp folder; subfolder so the stamp app never lists it
- scripts/build_journal.py, journal.css, journal.js -> scripts/journal/
- scripts/ig_*.py, photo_ai.py, make_bruxelles_stamp.py -> scripts/ig/
- scripts/timeline_trips.py, timeline_detail.py -> scripts/timeline/
- stamp-app/ -> tools/stamp-app/ : docker-compose mount ../stamps -> ../../stamps

## Deliberately NOT renamed
- stamps/Marina_Serra.svg, Marina_di_Felloniche.svg : filenames are keys in stamp-app's stamps.db, travels.html and IG spec.json
- public .html pages, IG/, .claude/

## Junk
No .DS_Store, __pycache__ or temp outputs found outside excluded dirs.
