from dec import *
import cv2, sys
clip=sys.argv[1]; a=decode(clip,6)
g=[cv2.GaussianBlur(cv2.cvtColor(f,cv2.COLOR_RGB2GRAY),(3,3),0).astype(np.float32) for f in a]
boxes={"M":(284,228,36,66),"S":(344,228,36,66)}
th=float(sys.argv[2]) if len(sys.argv)>2 else 4
for k,(x,y,w,h) in boxes.items():
    m=[0]+[np.abs(g[i][y:y+h,x:x+w]-g[i-1][y:y+h,x:x+w]).mean() for i in range(1,len(g))]
    act=[i for i,v in enumerate(m) if v>th]
    segs=[];
    for i in act:
        if segs and i-segs[-1][1]<=3: segs[-1][1]=i
        else: segs.append([i,i])
    print(k,[(round(s/6,2),round(e/6,2),round(max(m[s:e+1]),1)) for s,e in segs])
