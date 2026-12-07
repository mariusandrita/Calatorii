from dec import *
import cv2, subprocess, sys
clip=sys.argv[1]; fps=float(sys.argv[2]); t0=float(sys.argv[3]); t1=float(sys.argv[4]); tag=sys.argv[5]
sc=6 if clip=="DJI_0077" else 3
x0,y0,x1,y1=[int(v*sc) for v in (183,150,483,300)]
w,h=x1-x0,y1-y0
p=subprocess.run(["ffmpeg","-v","error","-ss",str(t0),"-t",str(t1-t0),"-i",F[clip],"-vf",f"fps={fps},crop={w}:{h}:{x0}:{y0},scale=420:210","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True)
a=np.frombuffer(p.stdout,np.uint8).reshape(-1,210,420,3).copy()
for i,f in enumerate(a): cv2.putText(f,f"{t0+i/fps:.1f}",(5,25),0,0.8,(255,255,0),2)
cols=4; 
while len(a)%cols: a=np.concatenate([a,a[:1]*0])
rows=[np.hstack(a[i:i+cols]) for i in range(0,len(a),cols)]
cv2.imwrite(f"sh_{tag}.jpg",cv2.cvtColor(np.vstack(rows),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,85])
