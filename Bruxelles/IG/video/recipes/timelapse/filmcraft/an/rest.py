from dec import *
import cv2, sys
clip=sys.argv[1]; a=decode(clip,6)
g=np.array([cv2.cvtColor(f,cv2.COLOR_RGB2GRAY) for f in a]).astype(np.float32)
boxes={"M":(290,234,20,56),"S":(352,236,20,56)}
N=len(g); hw=48
for k,(x,y,w,h) in boxes.items():
    B=g[:,y:y+h,x:x+w]
    sc=[]
    for i in range(N):
        lo,hi=max(0,i-hw),min(N,i+hw+1)
        med=np.median(B[lo:hi],axis=0)
        v=B[i]-B[i].mean(); m=med-med.mean()
        sc.append((v*m).sum()/np.sqrt((v*v).sum()*(m*m).sum()+1e-6))
    sc=np.array(sc); np.save(f"rest_{clip}_{k}.npy",sc)
    low=[i for i in range(N) if sc[i]<0.8]
    segs=[]
    for i in low:
        if segs and i-segs[-1][1]<=4: segs[-1][1]=i
        else: segs.append([i,i])
    print(k,[(round(s/6,2),round((e+1)/6,2),round(float(sc[s:e+1].min()),2)) for s,e in segs])
