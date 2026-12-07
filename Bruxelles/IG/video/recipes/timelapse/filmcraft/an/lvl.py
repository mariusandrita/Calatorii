from dec import *
import cv2
a=decode("DJI_0077",6)
# liquid: bright pixels in bowl region
boxes={"M":(290,236,20,34),"S":(352,236,20,34)}
for k,(x,y,w,h) in boxes.items():
    v=[]
    for f in a:
        c=f[y:y+h,x:x+w].astype(int)
        v.append(float(((c[...,0]>150)&(c[...,1]>130)).sum()))
    v=np.array(v); np.save(f"lvl_{k}.npy",v)
    from scipy.signal import medfilt
    m=medfilt(v,7)
    print(k,[int(m[i]) for i in range(0,len(m),6)])
