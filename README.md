# Calatorii

Static travel site. Public pages live at the repo root (`index.html`, `travels.html`, `marrakech.html`, `puglia.html`, `puglia-journal.html`); serve with `python3 -m http.server`.

| Folder | Contents |
|---|---|
| `assets/<trip>/` | page media (`puglia/food`, `puglia/journal`) |
| `data/` | `trips.js` (generated), `journal/<trip>/` (journal JSON), `timeline/` (raw Timeline exports and caches, gitignored) |
| `scripts/journal/` | `build_journal.py <trip>` builds `<slug>.html` from `data/journal/<trip>/` |
| `scripts/timeline/` | `timeline_trips.py` (writes `data/trips.js`), `timeline_detail.py` |
| `scripts/ig/` | Instagram tooling, see `IG_SOCIAL.md` |
| `stamps/` | canonical stamp SVGs (`alt/` for alternates) |
| `tools/stamp-app/` | Next.js stamp album (mounts `stamps/`) |
| `trips/<trip>/` | per-trip research and working notes |
| `IG/` | Instagram template, concepts, carousels |
| `Bruxelles/` | Brussels trip (self-contained) |
| `_archive/` | dated archive of removed material |
