from dec import *
import cv2, subprocess, sys
clip=sys.argv[1]; fps=float(__import__("os").environ.get("FPS","6")); tag=sys.argv[2]; wins=[tuple(map(float,w.split("-"))) for w in sys.argv[3:]]
sc=6 if clip=="DJI_0077" else 3
x0,y0,x1,y1=[int(v*sc) for v in (205,185,405,300)]
w,h=x1-x0,y1-y0
tiles=[]
for t0,t1 in wins:
    p=subprocess.run(["ffmpeg","-v","error","-ss",str(t0),"-t",str(t1-t0),"-i",F[clip],"-vf",f"fps={fps},crop={w}:{h}:{x0}:{y0},scale=300:172","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True)
    a=np.frombuffer(p.stdout,np.uint8).reshape(-1,172,300,3).copy()
    for i,f in enumerate(a): cv2.putText(f,f"{t0+i/fps:.2f}",(5,25),0,0.8,(255,255,0),2); tiles.append(f)
cols=6
while len(tiles)%cols: tiles.append(tiles[0]*0)
rows=[np.hstack(tiles[i:i+cols]) for i in range(0,len(tiles),cols)]
cv2.imwrite(f"w_{tag}.jpg",cv2.cvtColor(np.vstack(rows),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,85])
