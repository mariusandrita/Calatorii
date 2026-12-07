# Instagram: Stefi and Marius

How we turn trip photos into Instagram posts, and how the work gets split up.

## Who posts what

| | Stefi | Marius |
|---|---|---|
| Template | `IG/template/ig_template_1440_mask.psd` | same |
| Country flag (top right) | **no** | yes |
| City stamp (bottom right) | **no** | yes (`stamps/<city>.svg`) |
| Output | `NN.jpg` | `NNa.jpg` |

Reference posts from Italy summer 2026: `~/Pictures/Italia_summer/IG/01–05(.a).jpg`.

## Template spec (1440 × 1440, sRGB)

The layout is a vertical photo in a white-bordered, rounded portrait window (about 800 × 1413 px, x 323–1118). It sits centred on a blurred, enlarged copy of the same photo.

| Layer | Role | Stefi | Marius |
|---|---|---|---|
| `blur background` (smart object) | blurred backdrop, the same photo enlarged | on | on |
| `PXL_…HEIC` (smart object) | **main photo slot**; replace its contents | on | on |
| `Watermark` | Italian flag, top right (x 1212–1355, y 0–137) | **off** | on; swap the flag per country |
| `Marina_di_Felloniche` (smart object) | city stamp, bottom right (x 1011–1225, y 1250–1426), slightly tilted | **off** | on; swap in the city's SVG |
| `timp` / `km` / `elevation` | Strava-style overlays (time, km, elevation profile) | off | off, except for hikes and runs |
| `Villefranche-sur-Mer` (text) | leftover caption | off | off |

`IG/template/ig_template.prproj` is a 1440 × 1440 Premiere sequence linked to the PSD, for animated or reel versions.

**Look:** clean and punchy. Saturated blue and teal water and sky, warm sand, no fade.

**Open question:** in the current examples the flag also appears on the stamp-free `NN.jpg`. Going forward, Stefi's version drops the flag as well.

## Stamps we have

Most are Puglia 2026: `Marina_Serra`, `Marina_di_Felloniche`, `alberobello`, `castro_marina`, `matera`, `ostuni`, `sm_leuca` (in `stamps/`), plus `stamps/alt/matera_round.svg`. Any new city gets a stamp in the same style: a landscape postage stamp with perforated edges, a stencil title like "REGION / CITY" and a line drawing.

## Pipeline

1. **Pick.** Choose photos from the trip, using only the trip's dates. Read the Timeline first, as in `travel-journal-workflow`. Vertical photos only, since the window is portrait.
2. **Grade.** Use LightCraft (`set_develop`). Copy one look per trip to every photo for consistency, then render to check.
3. **Compose.** Do the layer swap with a psd-tools or ImageMagick script, or in PhotoCraft:
   - put the photo into the main slot, and reuse it blurred and enlarged for the backdrop;
   - Stefi: flag off, stamp off, export `NN.jpg`;
   - Marius: flag on, city stamp on, export `NNa.jpg`.
4. **Export.** 1440 × 1440 JPG, sRGB, quality 92. Strip GPS and EXIF with `exiftool -all= -tagsfromfile @ -icc_profile`.
5. **Caption.** Write a short EN caption (RO optional), a location tag and 5–10 hashtags: niche ones plus place ones, no spam.
6. **Review.** Show us a contact sheet before anything goes to Instagram. We post ourselves.

**Scripts** (measured from the PSD and `02a.jpg`; flag asset `IG/template/assets/flag_it.png`):

- `python3 scripts/ig/ig_compose.py PHOTO --who stefi|marius [--stamp stamps/ostuni.svg] [--flag IG/template/assets/flag_it.png] [--focus 0.5,0.3] -o OUT.jpg`. Applies EXIF orientation, accepts HEIC (via `sips`), cover-crops into the window around `--focus`, outputs a 1440 sRGB JPG (q92, ICC only). Stefi gets no flag or stamp; Marius gets both (the flag only if `--flag` exists; a stamp only if `--stamp` is given). Grade the photo first; the script does no grading.
- `python3 scripts/ig/ig_compose.py PHOTO --who stefi|marius --layout landscape [--focus 0.5,0.5] -o OUT.jpg`. Horizontal photo, measured from the real San Marino post (1440x1440): photo window x 14.9-1426.7, y 322.8-1116.2 (1412x793), white rounded frame x 2.0-1439.8, y 310.0-1130.4 (about 13px border on all four sides, radius 13, side borders inset 2-3px, no drop shadow). Backdrop = the photo scaled to cover 1440 tall, centred, gaussian sigma 20 (same as portrait; sigma 20-24 fits equally). Black gradient on the top edge, alpha 0.5 at y=0 fading to 0 over 32px. The flag stays top-right and the stamp moves onto the window bottom-right corner. Round-trip MAD vs the real post is 4.3/255 (photo area 2.8; the rest is backdrop, whose original source is unknown). Default `--layout portrait` is unchanged.
- `python3 scripts/ig/ig_frames.py VIDEO [-n 8] -o DIR`. Scene-change plus 1/s-grid candidates, ranked by Laplacian sharpness, near-duplicates dropped, full-res q95 JPGs named `<video>_<vert|horiz>_<t>s.jpg`. Run it on vertical videos first.

## Repo layout

- `IG/template/` PSD, Premiere project, `assets/` (flags). `IG/concepts/` design concepts (`FAVOURITE_c01_thumbs_wall130.png` is the keeper; `concepts.py` regenerates). `IG/carousel/` carousel specs and finals.
- `Bruxelles/IG/posts/{stefi,marius}/` final posts (`winners/` = top graded Stefi posts), `masters/stefi/` 16-bit TIF and JPG masters, `recipes/stefi_grade/` grade scripts, `video/recipes/` LUTs, project files, EDLs and ffmpeg commands to re-render deleted videos. `picks.md` has captions.
- `_archive/2026-12-06/` things moved aside, not deleted. `CLEANUP_LOG.md` lists what was deleted.
- Raw camera folders (`Bruxelles/Pixel`, `iPhone`, `DJI_001`) are never touched.

## Tools

- **Installed:** exiftool, ImageMagick 7, sips, ffmpeg 9, python3 psd-tools 1.11, librsvg (`rsvg-convert`). LightCraft and PhotoCraft are available through MCP.
- **Skills (installed globally):**
  - `social` (coreyhaines31/marketingskills) for captions;
  - `ig-hashtag-strategist` for 3–5 sized tags;
  - `instagram-marketing` for caption hooks.
  The Publora, Apify and Pixfaro clients in that bundle stay **unconfigured**, so nothing gets auto-posted.
- No Reels. Photo posts only; videos are just a source of stills.

## How we work

- Opus coordinates and reviews.
- All hands-on work goes to Sonnet and Haiku agents:
  - Haiku: file sorting, exports, EXIF, lookups;
  - Sonnet: grading, compositing, captions.
- Nothing is posted or committed without your OK.
- Output folder per trip: `~/Pictures/<Trip>/IG/`.

## Log

- **2026-12-05.** Analysed the template and the Italy examples. Found that `NNa` = `NN` plus a stamp. Searched for skills and wrote this plan.
- **2026-12-06.** Repo cleanup: non-raw videos deleted (recipes kept under `Bruxelles/IG/video/recipes/`), IG template and flags moved to `IG/template/`, Bruxelles posts moved to `Bruxelles/IG/posts/`. See `CLEANUP_LOG.md`.
- **2026-12-05.** Built `scripts/ig/ig_compose.py` and `scripts/ig/ig_frames.py`. Validated on `IMG_4814` vs `02a.jpg` (mean abs diff 3.2/255, only resampling and noise differ). Test outputs in `~/Pictures/Italia_summer/IG/_pipeline_test/`.

## Local AI

Venv `~/.venvs/photoai` (py3.12, ~1.2 GB). Script: `scripts/ig/photo_ai.py` (run with `~/.venvs/photoai/bin/python`). Everything is on-device (M4 Pro, 48 GB).

| Need | Tool | Size |
|---|---|---|
| Person ID | InsightFace `buffalo_l` (ArcFace), CoreML; DB in `~/.cache/photoai/faces.npz` (not in git) | 0.7 GB |
| Aesthetic, eyes, masks | Apple Vision (pyobjc): `VNCalculateImageAestheticsScores`, face landmarks, person segmentation | built in |
| Search and dedup | SigLIP2 B/16-256 via open_clip, MPS | ~0.4 GB |
| Captions, "is this X?" | `qwen3-vl:8b` via Ollama | 6.2 GB |

- `photo_ai.py faces enroll Stefi IMG... [--face N]`, then `faces scan DIR` gives file, people, n_faces, best_sim.
- `score DIR` gives file, sharpness, eyes_open, aesthetic, people, dup_group. Sharpness is relative within a set. Eyes: below about 0.18 means closed, but sunglasses make it unreliable. Aesthetic is -1 to 1.
- `search DIR "Stefi at sunset by the sea" [-k 5]`, `describe IMG... [-q "is this the Atomium?"]`, `mask IMG -o OUT.png` (grey alpha matte).
- Limits: profile or sunglasses faces can be missed (kiss selfie gave only Stefi). The VLM can guess the wrong place, so check it against the Timeline and GPS.
- Test set and outputs: `~/Pictures/Italia_summer/IG/_ai_test/`.
