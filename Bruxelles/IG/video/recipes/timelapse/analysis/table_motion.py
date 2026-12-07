import sys, subprocess, numpy as np
W,H=480,270
raw=subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-vf","fps=4,scale=480:270","-f","rawvideo","-pix_fmt","gray","-"],capture_output=True).stdout
a=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.float32)
y0,y1,x0,x1=[int(v) for v in sys.argv[2:6]]
r=a[:,y0:y1,x0:x1]
e=np.abs(np.diff(r,axis=0)).mean(axis=(1,2))
print(' '.join(f"{(i+1)/4:.2f}:{v:.1f}" for i,v in enumerate(e)))
