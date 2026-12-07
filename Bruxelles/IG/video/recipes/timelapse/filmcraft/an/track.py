from dec import *
import cv2, sys
clip=sys.argv[1]; tref=float(sys.argv[2]); a=decode(clip,6)
np.save(f"{clip}_6fps.npy",a) if False else None
g=[cv2.cvtColor(f,cv2.COLOR_RGB2GRAY) for f in a]
r=int(tref*6)
# rest boxes (x0,y0,w,h)
boxes={"M":(288,234,24,56),"S":(350,236,24,56)}
res={}
for k,(x,y,w,h) in boxes.items():
    T=g[r][y:y+h,x:x+w]
    out=[]
    for i,f in enumerate(g):
        win=f[y-60:y+h+20, x-70:x+w+70]
        m=cv2.matchTemplate(win,T,cv2.TM_CCOEFF_NORMED)
        _,mx,_,loc=cv2.minMaxLoc(m)
        fix=m[60,70]
        out.append((i/6,fix,mx,loc[0]-70,loc[1]-60))
    res[k]=out
for i in range(len(g)):
    m=res["M"][i];s=res["S"][i]
    print(f"{i/6:6.2f} M fix{m[1]:+.2f} best{m[2]:+.2f} d({m[3]:+d},{m[4]:+d}) | S fix{s[1]:+.2f} best{s[2]:+.2f} d({s[3]:+d},{s[4]:+d})")
