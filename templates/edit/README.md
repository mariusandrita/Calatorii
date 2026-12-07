# Travel video edit template

Skeleton taken from the San Marino GP edit (Premiere Pro 25.6 + After Effects 2025). Facts below were read from the project files; anything marked *(inferred)* is a guess.

| File | Original | What it is |
|---|---|---|
| `travel_template.prproj` | `Premier/SanMarino GP.prproj` | Premiere project, 1 sequence, 4 bins |
| `travel_template.aep` | `AfterEffects/01_avion.aep` | AE project, GEOlayers map / plane-route intro |
| `graphics/ryan2.png` | `MiscImage/ryan2.png` | Top-down plane sprite used on the route (Ryanair livery) |
| `graphics/a-bright-red-push-pin-...png` | same | Transparent red pin |

Both project files are **unmodified copies**. They still reference San Marino media (see "Known limits").

## Folder layout the projects expect

Premiere stores paths relative to the `.prproj`, so keep this layout on the SSD (one folder per trip):

```
<trip>/
  Premier/<trip>.prproj          (Premiere project; auto-saves land in Premier/Adobe Premiere Pro Auto-Save)
  AfterEffects/<name>.aep        (AE project; linked from Premiere as ../AfterEffects/<name>.aep)
  MiscImage/                     (graphics, PSDs, logos)
  <Trip name>/                   (all camera footage + photos, flat: GoPro GX*.MP4, iPhone IMG_*.MOV/HEIC, Pixel PXL_*.mp4/jpg)
  GPS/                           (.kmz route files, e.g. Castro_Orte.kmz)
```

Premiere bins (project panel): `MiscImage`, `AfterEffects`, `<Trip>_Video`, `<Trip>_Photo` (San Marino: `SanMarino_Video` 174 items, `SanMarino_Photo` 478 items).

## Sequence (single sequence, named after the project)

- 3849 x 2160, horizontal, square pixels. Note the odd width 3849 (not 3840): looks like a typo/odd custom preset; use 3840 x 2160 for new trips unless you want to match exactly.
- 59.94 fps (ticks/frame 4237833600), audio 48 kHz, 4 audio tracks, 3 video tracks.
- Color: BT.709 8-bit display-referred output, auto tone map on, graphics white 203 nits, no max bit depth / max render quality.
- Preview codec: QuickTime preset (`SequencePreview/.../QuickTime.epr`), preview size 3849x2160.
- Layout used: V1 = main footage in chronological order; V2 = overlay/B-roll (4 clips); V3 empty. A1 = clip audio, A2 = 4 clips, A3/A4 empty. No music track.
- Timeline starts with the two AE comps (8.8 s `Comp 1`, then 10 s `bologna_coriano`), then GoPro/iPhone/Pixel clips back to back (rough assembly, ~17.9 min in total; work area ends at 60 s).
- Audio clips are tagged with Essential Sound categories (dialog 24, sfx 14, ambience 1).
- Source footage mix: GoPro 4K (GX01*.MP4, 3840x2160), iPhone vertical/horizontal (2268x4032 / 4032x2268), Pixel mp4 (1920x1080 / 3840x2160).

## Look / grade

None. No Lumetri, no LUTs (.cube/.look), no color effects, no adjustment layers, no transitions, no speed ramps or time remap, no Essential Graphics/MOGRT, no titles in Premiere. The only effect entries are Premiere's automatic "MPEG Source Settings" per clip. Grade and titles are still to be defined for the template.

## Fonts

- **MGP Display** (Bold, Light) used in AE labels (`MGPDisplay-Bold`). MotoGP brand font, installed in `~/Library/Fonts/MGPDisplay-*.otf`; not copied here (not ours to redistribute). Trip-specific, replace for non-MotoGP videos.
- **Verdana / Verdana-Bold / Verdana-Italic**: default label font from the GEOlayers label templates (system font).
- Myriad / Helvetica appear as AE defaults only.

## After Effects project (`travel_template.aep`)

All four comps are 3849 x 2160 @ 59.94 fps.

- `Comp 1`: the plane intro. Layers: `Plane Route: Bucharest-Bologna` (route), `ryan2.png` (plane sprite), `Label 'Bucharest'` pinned label, `Emilia-Romagna Mapcomp` (+ Anchor).
- `bologna_coriano`: second leg, "Directions from Bologna Guglielmo Marconi Airport to Home in Coriano": layers `Bologna`, `Bucharest`, `bologna_coriano 1` (+ Anchor), labels `Home in Coriano` / `Bologna`.
- `bologna_coriano 1` and `Emilia-Romagna Mapcomp`: GEOlayers-generated map comps (satellite tile layers `tile_*`, Esri tiles, map pivot, label templates).
- Folder `GEOlayers 3 Project Data` (512x512, "Do not remove this comp"), `defaultlabeltemplates` with ten 1000x600 label comps (`01 Place Top` ... `10 Region 2`, `11 Locator`), `LabelColors` (200x100). Each label has `Feature Name` text, `SCALE`, `Label Anchor Point`, `Textlength mask`, `LabelColors Font/Background/Pointer` with expressions (`thisComp.layer("Feature Name").text.sourceText`).
- Effects seen: Laser (route beam, ~46), Minimax, Slider/Angle/Checkbox/Point controls, Iris-type effects, masks, shape layers.
- Color settings: ACES 1.2 OCIO config string present, project saved with After Effects 2025.
- **Requires plugin: GEOlayers 3 (aescripts)**. Map tiles are cached outside the project in `~/Library/Preferences/aescripts/GEOlayers3/tiles/` (Esri provider); on a machine without that cache the tiles show offline until GEOlayers regenerates them.
- Premiere links the AE comps by Dynamic Link (names `Comp 1/01_avion.aep` and `bologna_coriano/01_avion.aep`). If you rename the .aep, relink in Premiere.
- Reuse for a new trip: duplicate `Comp 1`, use GEOlayers to set new from/to places, swap labels, keep the `ryan2.png` plane (or change vehicle) *(inferred workflow)*.

## Export settings

Not stored in the project (no `.epr` presets, no render output folder found on the SSD). Nothing to template yet. Suggested starting point *(inferred, not from the files)*: H.264, match sequence settings, 59.94 fps, 3840x2160.

## Start a new trip (checklist)

1. On the SSD create `<trip>/` with `Premier/`, `AfterEffects/`, `MiscImage/`, `GPS/` and the footage folder.
2. Copy `travel_template.prproj` to `<trip>/Premier/<trip>.prproj` and `travel_template.aep` to `<trip>/AfterEffects/<trip>.aep`; copy `graphics/*` to `<trip>/MiscImage/`.
3. Open the .prproj. It will report offline media: dismiss, then delete the San Marino bins' contents and the leftover V1/V2/A1/A2 clips, keeping the sequence and bins (or rename the bins to the new trip).
4. Import the new footage into the `<Trip>_Video` / `<Trip>_Photo` bins; check the sequence is 3840x2160 @ 59.94 (or accept 3849x2160).
5. Open the .aep (GEOlayers 3 installed), update the route and labels, Save; then in Premiere relink the AE comps (`../AfterEffects/<trip>.aep`).
6. Install/replace fonts (MGP Display only for MotoGP content), Save As in both apps, update titles.

## Known limits

- The .prproj still holds 800+ media entries pointing at `/Volumes/Marius SSD/GOPRO studio/san_marino/...` and the ~17.9 min San Marino rough cut; it is a skeleton by copy, not a cleaned template. Cleaning it needs Premiere (remove clips and unused media), which was not done here to avoid editing the project XML.
- Not copied: all raw footage and photos (28 GB), `MotoGP.2025.Round16.Italy` race videos (19 GB), Auto-Save copies, PSDs (presenter, "corrupted", kissme, Godfather poster), trip-specific images (drivers, cars, persons, logos), `GPS/Castro_Orte.kmz`.
