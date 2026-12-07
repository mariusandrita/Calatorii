"""HLG (BT.2020) -> SDR Rec.709 conversion + Brussels winter look, baked in one 65^3 .cube.
Input/output: full-range RGB triplets. Input = HLG-encoded BT.2020, output = BT.709 gamma 2.4 (BT.1886).
usage: build_lut.py out.cube [neutral]   (neutral = conversion only, for before/after)"""
import numpy as np, sys
N=65
A,B,C=0.17883277,0.28466892,0.55991073
M2020_709=np.array([[1.660491,-0.587641,-0.072850],[-0.124550,1.132900,-0.008349],[-0.018151,-0.100579,1.118730]])
W709=np.array([.2126,.7152,.0722])
def smooth(x,a,b):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def lum(c): return (c*W709).sum(-1,keepdims=True)

def hlg_to_sdr(e):
    """exact BT.2100 HLG inverse OETF + OOTF (1000 nit, gamma 1.2), 2020->709, soft roll-off. Returns linear 709, 0..1, 0.5 = 203 nit diffuse white."""
    e=np.clip(e,0,1)
    sc=np.where(e<=0.5,e*e/3,(np.exp((e-C)/A)+B)/12)           # scene linear, 2020
    ys=(sc*[.2627,.6780,.0593]).sum(-1,keepdims=True)
    nits=1000*np.power(ys,0.2)*sc                                  # display light, 2020 primaries
    rel=nits/203*0.5                                               # 203 nit -> 0.5 linear (= 75% code, BT.2408)
    l=rel@M2020_709.T
    y=lum(l)
    mn=l.min(-1,keepdims=True)                                     # gamut map: desaturate toward luma until >=0
    t=np.where(mn<0,y/np.maximum(y-mn,1e-9),1.0)
    l=y+(l-y)*t
    y=np.maximum(lum(l),1e-9)
    k=0.55                                                         # luminance shoulder, hue preserving
    ty=np.where(y<k,y,k+(1-k)*(1-np.exp(-(y-k)/(1-k))))
    l=l*(ty/y)
    mx=l.max(-1,keepdims=True); y=lum(l)                           # any channel still >1: desaturate toward luma
    t=np.where(mx>1,(1-y)/np.maximum(mx-y,1e-9),1.0)
    return np.clip(y+(l-y)*t,0,1)

def look(enc,P):
    """creative grade on 709 gamma-2.4 encoded values"""
    lin=np.clip(enc,0,1)**2.4*2**P['exp']
    e=np.clip(lin,0,1.2)**(1/2.4)
    # levels: clean black point, white point
    v=np.clip((e-P['bp'])/(P['wp']-P['bp']),0,None)
    # S-curve about pivot (blend), soft shoulder above sh
    def S(x,p=P['piv'],k=P['k']):
        x=np.clip(x,0,1)
        lo=p*(x/p)**(1+k); hi=1-(1-p)*((1-x)/(1-p))**(1+k*1.4)
        return np.where(x<p,lo,hi)
    Y=lum(v); Yt=S(Y); Yt=np.where(Y>1,1.0,Yt)
    tone=np.clip(0.55*(v*(Yt/np.maximum(Y,1e-4)))+0.45*S(v),0,1)   # luma ratio + per-channel mix keeps colour
    # sky/highlight shoulder: gentle compression above sh to keep cloud texture
    sh=P['sh']; tone=np.where(tone>sh,sh+(1-sh)*np.tanh((tone-sh)/(1-sh)*P['shg']),tone)
    out=tone
    Y=lum(out)
    mx=out.max(-1,keepdims=True); mn=out.min(-1,keepdims=True)
    sat=(mx-mn)/np.maximum(mx,1e-4)
    r,g,b=out[...,0:1],out[...,1:2],out[...,2:3]
    d=np.maximum(mx-mn,1e-6)
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
    # masks: skin (hue ~8-40, moderate sat), neutral (very low sat), blue-ish neutral = sky
    skin=smooth(h,4,14)*(1-smooth(h,38,50))*smooth(sat,0.10,0.2)*(1-smooth(sat,0.55,0.7))
    neutral=1-smooth(sat,0.04,0.14)
    skyish=neutral*smooth(Y,0.5,0.8)*(b>=r-0.002)               # cool-leaning light neutrals (sky)
    facade=neutral*smooth(Y,0.35,0.7)*(1-skyish)
    # split tone: cool shadows, warm mids/highlights, cream facades, cool-blue sky
    sh_m=(1-smooth(Y,0.0,0.40))*smooth(Y,0.0,0.10)
    hi_m=smooth(Y,0.40,0.9)
    out=out+sh_m*np.array([-.008,.001,.016])+hi_m*np.array([.006,.003,-.008])
    out=out+facade*smooth(Y,0.4,0.8)*np.array([P['fw'],P['fw']*0.55,-P['fw']*1.1])
    out=out+skyish*np.array([-P['sk']*0.8,-P['sk']*0.1,P['sk']])
    out=np.clip(out,0,1)
    # saturation: mild global, skin held back, deep shadows quiet
    Y=lum(out); sb=1+P['sat']-0.17*skin
    sb=1+(sb-1)*smooth(Y,0.02,0.15)
    out=np.clip(Y+(out-Y)*sb,0,1)
    out=out+skin*np.array([.006,.003,-.003])
    return np.clip(out,0,1)

PARAMS=dict(exp=-0.60,bp=0.40,wp=0.98,piv=0.48,k=0.32,sh=0.78,shg=1.15,fw=0.003,sk=0.016,sat=0.07)
def full(enc,neutral=False,P=PARAMS):
    lin=hlg_to_sdr(enc)
    n=lin**(1/2.4)
    return n if neutral else look(n,P)
def write(path,neutral=False,n=N):
    ax=np.linspace(0,1,n)
    Bb,Gg,R=np.meshgrid(ax,ax,ax,indexing='ij')
    o=full(np.stack([R,Gg,Bb],-1).reshape(-1,3),neutral)
    with open(path,'w') as f:
        f.write('TITLE "%s"\nLUT_3D_SIZE %d\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n'%('HLG to 709 neutral' if neutral else 'Brussels HLG to 709 winter look',n))
        np.savetxt(f,o,fmt='%.6f')
if __name__=='__main__': write(sys.argv[1],len(sys.argv)>2 and sys.argv[2]=='neutral')

# ---- HDR (HLG in -> HLG out, BT.2020 kept): same look, no tone-map down, speculars kept ----
def hlg_oetf(s):
    s=np.clip(s,0,1)
    return np.where(s<=1/12,np.sqrt(3*s),A*np.log(np.maximum(12*s-B,1e-9))+C)
def hdr_full(enc,P=PARAMS):
    e=np.clip(enc,0,1)
    sc=np.where(e<=0.5,e*e/3,(np.exp((e-C)/A)+B)/12)
    ys=(sc*[.2627,.6780,.0593]).sum(-1,keepdims=True)
    rel=1000*np.power(ys,0.2)*sc/203*0.5                       # 0.5 = 203 nit diffuse white
    y=np.maximum((rel*[.2627,.6780,.0593]).sum(-1,keepdims=True),1e-9)
    s=np.minimum(1.0,0.9/y)                                    # evaluate look at <=0.9, then carry gain upward
    P2=dict(P,sh=1.0)
    o=look(np.clip(rel*s,0,1)**(1/2.4),P2)**2.4/s
    yd=np.maximum((o*[.2627,.6780,.0593]).sum(-1,keepdims=True)*203/0.5/1000,1e-9)
    ys2=yd**(1/1.2)
    sc2=o*203/0.5/1000/np.power(ys2,0.2)
    return hlg_oetf(np.clip(sc2,0,1))
def write_hdr(path,n=N):
    ax=np.linspace(0,1,n); Bb,Gg,R=np.meshgrid(ax,ax,ax,indexing='ij')
    o=hdr_full(np.stack([R,Gg,Bb],-1).reshape(-1,3))
    with open(path,'w') as f:
        f.write('TITLE "Brussels HLG to HLG winter look"\nLUT_3D_SIZE %d\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n'%n)
        np.savetxt(f,o,fmt='%.6f')
