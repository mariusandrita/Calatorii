import subprocess,numpy as np,cv2
f="../filmcraft_ig_1080p.mp4"
p=subprocess.run(["ffmpeg","-v","error","-i",f,"-vf","fps=2,scale=320:-1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True)
a=np.frombuffer(p.stdout,np.uint8).reshape(-1,180,320,3).copy()
print(len(a))
for i,x in enumerate(a): cv2.putText(x,f"{i/2:.1f}",(4,16),0,0.5,(255,255,0),1)
cols=8
while len(a)%cols: a=np.concatenate([a,a[:1]*0])
img=np.vstack([np.hstack(a[i:i+cols]) for i in range(0,len(a),cols)])
cv2.imwrite("ver.jpg",cv2.cvtColor(img,cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,88])
print(img.shape)
