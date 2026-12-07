# EDL - Bruxelles terrace timelapse (8.5s cut)
Sources: DJI_20261204235122_0075_D.MP4 (0075), DJI_20261204235544_0077_D.MP4 (0077). 8% crop anchored top, grade ../grade/ffmpeg_filter.txt (look.cube) applied before titles. Silent (music slot open). No smoking/vaping anywhere.

| Out time | Source | Treatment |
|---|---|---|
| 0.0-1.8 | 0075 @1.5 (hold) | blur sigma 24 (4K) + 35% dim, title BRUXELLES · SABLON / 04 DEC 2026, dissolves out 1.2-1.8 |
| 1.8-~4.3 | 0075 1.5-2.9 | tray arrival, mci interpolation, ramps 0.35x-0.7x-0.4x |
| ~4.1-5.3 | 0077 58.15-58.46 | Marius drinks, 0.25-0.3x mci, 0.2s (6-frame) crossfade in, no hold |
| ~5.1-5.8 | 0077 58.7-58.88 | lead-up to the laugh, 0.25x mci, sharp, 0.2s crossfade |
| 5.8-8.5 | 0077 @58.88 (freeze, both laughing) | sharp 0.4s, then 20% dim + soft blur (sigma 8 at 4K), SANTÉ fades in, fade to black last 0.6s |

Pipeline: build.py (per-piece ProRes 422 HQ, minterpolate mci then setpts, concat, xfade) then render.sh (HyperFrames titles alpha MOV, ffmpeg composite, encodes).
Exports: timelapse_master_4k.mp4 (3840x2160 HEVC Main10 crf14 slow hvc1 BT.709), timelapse_ig_1080p.mp4 (H.264 High ~17 Mbps, BT.709, faststart). cover.jpg = 0077 @58.75 graded, both laughing, no title.
