import subprocess, sys, json
import numpy as np
SRC = sys.argv[1]; W, H = 480, 270; FPS = 4
cmd = ["ffmpeg", "-v", "error", "-i", SRC, "-vf", f"fps={FPS},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"]
raw = subprocess.run(cmd, capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
n = len(fr)
d = np.abs(np.diff(fr, axis=0))  # n-1 diffs; diff i = change between frame i and i+1
# 4x4 grid energy (mean abs diff)
gh, gw = 3, 4
grid = d.reshape(n-1, gh, H//gh, gw, W//gw).mean(axis=(2, 4))
glob = d.mean(axis=(1, 2))
out = {"n_frames": int(n), "fps": FPS, "global": glob.round(2).tolist(), "grid_mean_per_cell": grid.mean(axis=0).round(2).tolist()}
json.dump(out, open(sys.argv[2], "w"))
print("frames", n)
for i, g in enumerate(glob):
    t = (i+1)/FPS
    print(f"{t:6.2f}s {g:6.2f} " + " ".join(f"{x:5.1f}" for x in grid[i].mean(axis=1)))
