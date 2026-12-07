from dec import *
import cv2,subprocess
T=[]
for t in (58.7,58.8,58.88,58.97,59.03,59.2):
    p=subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",F["DJI_0077"],"-frames:v","1","-vf","crop=2400:1200:700:600,scale=640:-1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True)
    im=np.frombuffer(p.stdout,np.uint8).reshape(-1,640,3).copy(); cv2.putText(im,str(t),(5,25),0,0.8,(255,255,0),2); T.append(im)
cv2.imwrite("fz.jpg",cv2.cvtColor(np.vstack([np.hstack(T[:3]),np.hstack(T[3:])]),cv2.COLOR_RGB2BGR))
