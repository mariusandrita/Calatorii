# Brussels timelapse grade (DJI_0075 + DJI_0077)

Source (ffprobe, verified): both HEVC Main10, yuv420p10le, colour_space/transfer/primaries = bt709/bt709/bt709, TV range, 29.97 fps. 0075 = 1080p 118f (3.9s); 0077 = 4K 2823f (94s). They are standard SDR Rec.709: NOT HLG (arib-std-b67), NOT BT.2020, NOT D-Log/flat. Unlike sibling DJI_0054 (HLG HDR), no HDR->SDR tone map is needed (so no zscale/libplacebo; none installed). Grade is applied directly on Rec.709. Measured code values span ~0.03..0.90 (real blacks). If a future clip is HLG, it needs a front-end HLG->709 conversion before this LUT.

Clips already match each other (skin, wall, lamp within ~1%), so one LUT serves both.

Look (build_lut.py, numpy, 65^3, Rec.709 encoded in/out, full-range RGB):
- WB: linear-light gain, 45% toward neutral on the white floor lamp (measured warm R.74 G.66 B.58): removes the orange cast, keeps cosiness.
- +0.12 stop exposure, gentle S-curve (pivot 0.36), soft highlight roll-off (lamp 99th pct 0.90 -> 0.95, no clipping), black point 0.004.
- Split tone: cool blue shadows (zero at pure black), warm amber mids/highlights.
- Sat +10% global; saturated reds/oranges/greens (drinks, wreath, snacks) up to +40%; skin hue band protected and nudged golden. Skin 0.59,0.49,0.41 -> 0.63,0.53,0.45 in both clips.
- LUT vs analytic function through ffmpeg: mean err 2.3 / p99 7 8-bit levels (steep saturation masks); visually clean.

Flicker: none real. Baseline luma stable (residual sd ~0.3% in 0077). Big dips (up to -25% YAVG) are waiters walking past camera. Do NOT deflicker (it would fight those). If global drift shows in other clips: `deflicker=size=15:mode=am`.

Use: `ffmpeg -i in.MP4 -vf "$(cat ffmpeg_filter.txt)" -c:v prores_ks -profile:v 3 out.mov`. No unsharp (sources clean).
Samples: sample_0075_graded.mov, sample_0077_graded.mov (3s ProRes HQ). before_after.jpg: rows 0075 x3 then 0077 x3, left original / right graded.
Rebuild: python3 build_lut.py look.cube
