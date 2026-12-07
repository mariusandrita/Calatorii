import subprocess, sys
import numpy as np
from PIL import Image
W, H, FPS = 480, 270, 4
def decode(src):
    raw = subprocess.run(["ffmpeg","-v","error","-i",src,"-vf",f"fps={FPS},scale={W}:{H}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,H,W,3)
def frame(arr, t):
    i = min(max(int(round(t*FPS)),0), len(arr)-1)
    return Image.fromarray(arr[i])
