import subprocess, numpy as np
D="/Users/mariusandrita/Dockers/Calatorii/Bruxelles/DJI_001/"
F={"DJI_0075":D+"DJI_20261204235122_0075_D.MP4","DJI_0077":D+"DJI_20261204235544_0077_D.MP4"}
W,H=640,360
def decode(clip,fps=6):
    p=subprocess.run(["ffmpeg","-v","error","-i",F[clip],"-vf",f"fps={fps},scale={W}:{H}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True)
    return np.frombuffer(p.stdout,np.uint8).reshape(-1,H,W,3)
