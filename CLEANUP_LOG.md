# CLEANUP_LOG (2026-12-06)

## Integrity BEFORE (file count, du -s 512B blocks)
- Pixel: 28 files, 312360
- iPhone: 36 files, 367064
- DJI_001: 137 files, 106167848
- df -h /: /dev/disk3s3s1   460Gi    13Gi   100Gi    12%    487k  1.1G    0%   /

## Task 1: non-raw videos deleted (path, size)
- `./Bruxelles/IG/video/0054/test_3s.mp4`  22M
- `./Bruxelles/IG/video/0054/0054_master_4k60_709.mp4` 202M
- `./Bruxelles/IG/video/0054/0054_ig_1080p30_709.mp4`  49M
- `./Bruxelles/IG/video/0054/0054_youtube_hdr_hlg.mp4` 208M
- `./Bruxelles/IG/timelapse/filmcraft/filmcraft_master_4k.mp4` 298M
- `./Bruxelles/IG/timelapse/filmcraft/filmcraft_ig_1080p.mp4`  51M
- `./Bruxelles/IG/timelapse/grade/sample_0077_graded.mov` 336M
- `./Bruxelles/IG/timelapse/grade/sample_0075_graded.mov`  96M
- `./Bruxelles/IG/timelapse/edit/timelapse_ig_1080p.mp4`  15M
- `./Bruxelles/IG/timelapse/edit/timelapse_master_4k.mp4`  34M

## Task 2: photo outputs / clutter deleted
- `Bruxelles/IG/stefi/round1/` (17 files, 7.8M); files:
    - 01_couple_dinner.jpg
    - 03_stefi_cafe_smile.jpg
    - 04_sablon_church_snow.jpg
    - 05_stefi_terrace.jpg
    - 06_cinquantenaire.jpg
    - 07_amadeo_lights.jpg
    - 10_art_nouveau.jpg
    - 11_ghent_belfry.jpg
    - 12_ghent_guild_house.jpg
    - 13_ghent_nila_facade.jpg
    - 15_ghent_ferris_wheel.jpg
    - 16_ghent_market_dusk.jpg
    - 17_ghent_graffiti_lane.jpg
    - 18_couple_ghent_night.jpg
    - 19_ghent_church_night.jpg
    - 20_stefi_ghent_night.jpg
    - contact_sheet.jpg
- `Bruxelles/IG/stefi/_rejected/` (3 files, 1.1M); files:
    - 02_stefi_cafe_sablon.jpg
    - 08_stefi_xmas_market.jpg
    - 14_stefi_ghent_hotdog.jpg
- `Bruxelles/IG/stefi/final/` (9 files, 3.8M); files:
    - 01_umbrella.jpg
    - 02_ghentnight.jpg
    - 03_hands.jpg
    - 04_couple.jpg
    - 05_candid.jpg
    - 06_couple.jpg
    - 07_cocoa.jpg
    - 08_bridge.jpg
    - contact_sheet.jpg
- `Bruxelles/IG/marius/_rejected/` (3 files, 1.1M); files:
    - 02_stefi_cafe_sablon_a.jpg
    - 08_stefi_xmas_market_a.jpg
    - 14_stefi_ghent_hotdog_a.jpg
- `IG/carousel/puglia/_cache/` (28 files, 8.8M); files:
    - Marina_Serra.svg
    - Marina_Serra_520.png
    - Marina_Serra_640.png
    - Marina_Serra_720.png
    - Marina_di_Felloniche.svg
    - Marina_di_Felloniche_520.png
    - Marina_di_Felloniche_640.png
    - Marina_di_Felloniche_720.png
    - alberobello.svg
    - alberobello_520.png
    - alberobello_640.png
    - alberobello_720.png
    - castro_marina.svg
    - castro_marina_520.png
    - castro_marina_640.png
    - castro_marina_720.png
    - matera.svg
    - matera_520.png
    - matera_640.png
    - matera_720.png
    - ostuni.svg
    - ostuni_520.png
    - ostuni_640.png
    - ostuni_720.png
    - sm_leuca.svg
    - sm_leuca_520.png
    - sm_leuca_640.png
    - sm_leuca_720.png
- `Bruxelles/IG/timelapse/filmcraft/an/` only the jpg/png frames and sheets deleted; scripts/json/npy kept as recipes (54 files,  15M); files:
    - b2.json
    - b3.json
    - batch1.json
    - c20.png
    - crop.py
    - cs.py
    - dec.py
    - fz.jpg
    - fz.py
    - lvl.py
    - lvl_M.npy
    - lvl_S.npy
    - mkev.py
    - mot.py
    - place_steps.json
    - plan.json
    - plan.py
    - plan_ids.json
    - rest.py
    - rest_DJI_0077_M.npy
    - rest_DJI_0077_S.npy
    - s0.jpg
    - sh_a75.jpg
    - sh_b0.jpg
    - sh_b1.jpg
    - sh_b2.jpg
    - sh_b3.jpg
    - sh_b4.jpg
    - sh_b5.jpg
    - sh_b6.jpg
    - sh_b7.jpg
    - sh_b8.jpg
    - sheet0.py
    - sheets.py
    - t77.txt
    - track.py
    - v1.jpg
    - v2.jpg
    - ver.jpg
    - ver.py
    - vlm.py
    - vlm.txt
    - w_chk.jpg
    - w_m1.jpg
    - w_m2.jpg
    - w_m3.jpg
    - w_m4.jpg
    - w_s1.jpg
    - w_s2.jpg
    - w_s3.jpg
    - w_s4.jpg
    - win.py
    - win2.py
    - win3.py
- `Bruxelles/IG/timelapse/analysis/thumbs/` (8 files, 408K); files:
    - DJI_0075_DRINK_3.25s.jpg
    - DJI_0075_GLASSES_DOWN_1.75s.jpg
    - DJI_0077_DRINK_82.50s.jpg
    - DJI_0077_DRINK_94.00s.jpg
    - DJI_0077_GLASSES_DOWN_58.75s.jpg
    - DJI_0077_GLASSES_DOWN_60.25s.jpg
    - peaks_sheet.jpg
    - sheet_0075.jpg

- Also deleted (scratch): `__pycache__`, `.DS_Store` (root, stamps, stamp-app, Bruxelles), `stamp-app/tsconfig.tsbuildinfo`, empty `IG/concepts/out`, `scripts/ig_compose.py.bak.20261206_000639`, work/ scratch (cs_*.jpg contact sheets, *.log, *.done, err*.txt, scan.time, runframes.out).

## Archived (_archive/2026-12-06/)
- Bruxelles_IG/candidates (20 jpg, 62M), Bruxelles_IG/work (remaining scripts/csv, incl. v2), Bruxelles_IG/obsidian, scripts/ig_compose.py.bak.20261206_000837 (newest), ig_template.prproj.orig

## Moves
- IG/IG template 1440 mask.psd -> IG/template/ig_template_1440_mask.psd; IG/template IG.prproj -> IG/template/ig_template.prproj (internal PSD link patched); IG/assets -> IG/template/assets; Bruxelles/IG/assets/flag_be.png deleted (identical duplicate)
- IG/concepts/c01_thumbs_wall130.png -> FAVOURITE_c01_thumbs_wall130.png
- Bruxelles/IG/stefi/final_v2 -> posts/stefi; stefi/winners posts -> posts/stefi/winners; winners masters -> masters/stefi; winners/scripts -> recipes/stefi_grade; marius -> posts/marius; video/0054 and timelapse -> video/recipes/
- Path fixes: IG_SOCIAL.md, picks.md, scripts/ig_compose.py defaults, recipes (build.py, vlm*.py, export.py, faces.py, base.py). `ig_compose.py --help` and `ig_carousel.py --help` run OK.

## Integrity AFTER
- Pixel: 28 files, 312360
- iPhone: 36 files, 367064
- DJI_001: 137 files, 106167848
- df -h /: /dev/disk3s3s1   460Gi    13Gi   102Gi    12%    487k  1.1G    0%   /

## Final tree (raw folders excluded)
```
.
./.claude
./Bruxelles
./Bruxelles/IG
./Bruxelles/IG/masters
./Bruxelles/IG/masters/stefi
./Bruxelles/IG/posts
./Bruxelles/IG/posts/marius
./Bruxelles/IG/posts/stefi
./Bruxelles/IG/recipes
./Bruxelles/IG/recipes/stefi_grade
./Bruxelles/IG/video
./Bruxelles/IG/video/recipes
./IG
./IG/carousel
./IG/carousel/puglia
./IG/carousel/puglia/marius
./IG/carousel/puglia/src
./IG/carousel/puglia/stefi
./IG/concepts
./IG/concepts/fonts
./IG/concepts/thumbs
./IG/template
./IG/template/assets
./Puglia_2026-06-11_to_2026-06-18
./Puglia_2026-06-11_to_2026-06-18/stops
./_archive
./_archive/2026-12-06
./_archive/2026-12-06/Bruxelles_IG
./_archive/2026-12-06/Bruxelles_IG/candidates
./_archive/2026-12-06/Bruxelles_IG/obsidian
./_archive/2026-12-06/Bruxelles_IG/work
./_archive/2026-12-06/scripts
./assets
./assets/puglia-food
./assets/puglia-journal
./data
./data/journal
./data/journal/puglia-2026
./scripts
./stamps
```

## Repo reorg 2026-12-06

Earlier sections of this log use the pre-reorg paths. Full plan: `REORG_PLAN.md`.

### Moves
- `Puglia_2026-06-11_to_2026-06-18/` -> `trips/puglia-2026/` (10 notes renamed lowercase, `stops/` kept; index links rewritten)
- `data/marrakech_*.md` (5) -> `trips/marrakech/`
- `timeline/` -> `data/timeline/` (gitignored, 3 scripts updated)
- `assets/puglia-food/` -> `assets/puglia/food/` (4 files); `assets/puglia-journal/` -> `assets/puglia/journal/` (70+ files); `meta.json` gained `"assets": "puglia/journal"`, `build_journal.py` honours it
- `assets/matera-stamp.svg` -> `stamps/alt/matera_round.svg` (not a duplicate of `stamps/matera.svg`)
- `scripts/` split into `journal/` (3), `ig/` (6), `timeline/` (2); ROOT depth, sys.path and path defaults fixed
- `stamp-app/` -> `tools/stamp-app/` (compose mount now `../../stamps`)
- Added `README.md`, `REORG_PLAN.md`; `.gitignore` now `data/timeline/`
- Docs and memory notes updated to the new paths

### Junk
None found outside excluded dirs (no .DS_Store, caches or temp outputs); nothing archived or deleted.

### Left alone
`stamps/Marina_Serra.svg`, `Marina_di_Felloniche.svg` (names are keys in stamp-app DB, travels.html, IG spec); public HTML names; `IG/`; `.claude/`; `stamp-app` runtime DB.

### Verification
Crawl of 5 pages, 90 local targets: 0 404. `build_journal.py puglia-2026` output identical to previous page except asset paths. `--help` OK for ig_compose, ig_carousel, ig_frames, photo_ai (needs `~/.venvs/photoai` python 3.12). `timeline_trips.py` takes no `--help` (treats arg as a file).

### Final tree (-L 2)
```
.
./.claude
./.claude/settings.json
./.claude/settings.local.json
./Bruxelles
./CLEANUP_LOG.md
./IG
./IG/carousel
./IG/concepts
./IG/template
./IG_SOCIAL.md
./README.md
./REORG_PLAN.md
./_archive
./assets
./assets/puglia
./data
./data/journal
./data/timeline
./data/trips.js
./index.html
./marrakech.html
./puglia-journal.html
./puglia.html
./scripts
./scripts/ig
./scripts/journal
./scripts/timeline
./stamps
./stamps/Marina_Serra.svg
./stamps/Marina_di_Felloniche.svg
./stamps/alberobello.svg
./stamps/alt
./stamps/bruxelles.svg
./stamps/castro_marina.svg
./stamps/gent.svg
./stamps/matera.svg
./stamps/ostuni.svg
./stamps/sm_leuca.svg
./tools
./tools/stamp-app
./travels.html
./trips
./trips/marrakech
./trips/puglia-2026
```
