# DJI_0054 (Brussels, HLG) grade

Source: HEVC Main10 HLG BT.2020, 4K59.94, 20.7 s. The local ffmpeg has no zscale/libplacebo, so the conversion is baked into a 65^3 .cube by build_lut.py (applied in gbrp16le, tetrahedral).

**HLG -> SDR conversion (exact, not a crude tone map):** BT.2100 HLG inverse OETF, OOTF (1000 nit, gamma 1.2, luminance-based), diffuse white 203 nit = 0.5 linear (75% code, BT.2408), 2020->709 matrix, out-of-gamut pixels desaturated toward luma, hue-preserving luminance shoulder (knee 0.55), BT.1886 (2.4) encode. (`python3 build_lut.py neutral.cube neutral` rebuilds the conversion-only LUT used for "before".)

**Look (family look of the Bruxelles set):** exposure -0.6 stop (hot HLG exposure put the sky at ~1.5x diffuse white), clean black point (lifted HLG blacks pulled to ~0), S-curve pivot 0.48, soft highlight shoulder to keep cloud texture, sky gets a touch of cool blue, facades warmed very slightly toward cream, cool shadows / warm mids, saturation +7% with skin/leather held back, no vignette. Statue patina and stone texture intact. Two grading iterations; final renders checked at 100%, sky shows no banding at 8x contrast stretch.

**Files**
- 0054_master_4k60_709.mp4: 3840x2160 59.94 HEVC 10-bit, bt709, hvc1, audio copied
- 0054_ig_1080p30_709.mp4: 1920x1080 29.97 H.264 High 8-bit, ~20 Mbps, bt709, AAC, faststart
- 0054_youtube_hdr_hlg.mp4: 3840x2160 59.94 HEVC 10-bit HLG (bt2020nc / arib-std-b67 / bt2020, limited, hvc1), audio copied; tags verified with ffprobe
- look.cube (SDR), look_hdr.cube (HLG->HLG), build_lut.py, ffmpeg_cmd.txt, before_after.jpg (neutral | SDR grade | HDR master tone-mapped), test_3s.mp4

**HDR grade:** same look evaluated in HLG/BT.2020 without going through SDR: HLG -> linear display light -> look at 203-nit reference (gain carried above 0.9 so highlights/speculars are not compressed) -> inverse OOTF -> HLG. In the tone-mapped preview it matches the SDR grade in tone, colour and cream/blue balance; highlights are simply brighter.

**YouTube HDR upload:** upload 0054_youtube_hdr_hlg.mp4. HDR is processed after the SDR versions, so it can take hours to appear. YouTube auto-generates the SDR version. To check, look for "HDR" in the quality menu (e.g. 2160p60 HDR). Instagram gets the 1080p SDR file.
