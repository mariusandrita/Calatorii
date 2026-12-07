import csv,subprocess,numpy as np,cv2
D="/Users/mariusandrita/Dockers/Calatorii/Bruxelles/DJI_001/"
F={"DJI_0075":D+"DJI_20261204235122_0075_D.MP4","DJI_0077":D+"DJI_20261204235544_0077_D.MP4"}
T=[]
for r in csv.DictReader(open("events.csv")):
    if r["type"]=="PUTDOWN": continue
    c=r["clip"];a=float(r["t_start"]);b=float(r["t_end"]);t=(a+b)/2
    sc=3 if c=="DJI_0075" else 6
    x0,y0,x1,y1=[int(v*sc) for v in (205,170,430,300)]
    p=subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",F[c],"-frames:v","1","-vf",f"crop={x1-x0}:{y1-y0}:{x0}:{y0},scale=300:-1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True)
    im=np.frombuffer(p.stdout,np.uint8).reshape(-1,300,3).copy()
    cv2.putText(im,f"{r['who']} {c[-4:]} {a:.2f}-{b:.2f}",(4,18),0,0.5,(255,255,0),1)
    T.append(im)
h=max(i.shape[0] for i in T); T=[cv2.copyMakeBorder(i,0,h-i.shape[0],0,0,0) for i in T]
while len(T)%5: T.append(T[0]*0)
cv2.imwrite("events_contact.jpg",cv2.cvtColor(np.vstack([np.hstack(T[i:i+5]) for i in range(0,len(T),5)]),cv2.COLOR_RGB2BGR))
