import numpy as np, sys
N=65
G=2.4
def smooth(x,a,b):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def grade(rgb):
    """rgb: (...,3) Rec.709 encoded 0..1 -> graded, same encoding."""
    c=np.clip(rgb,0,None)
    lin=c**G
    # 1. white balance, 55% toward neutral lamp (measured lamp R.74 G.66 B.58 encoded)
    lamp=np.array([.74,.66,.58])**G
    full=lamp[1]/lamp
    gain=full**0.45
    lin=lin*gain
    # 2. exposure +0.2 stop
    lin=lin*2**0.12
    e=lin**(1/G)
    e=np.clip(e,0,1.5)
    Y=(e*[.2126,.7152,.0722]).sum(-1,keepdims=True)
    # 3. tone: gentle S-curve around 0.42, clean blacks via toe, highlight roll-off
    def S(x,k=0.12,p=0.36):
        # blend identity with smoothstep-like contrast about pivot
        lo=p*(x/p)**(1+k)
        hi=1-(1-p)*((1-x)/(1-p))**(1+k*1.6)
        return np.where(x<p,lo,hi)
    xs=np.clip(e,0,1)
    t=S(xs)
    # black point: 0.012 -> 0 with soft toe, white roll-off
    t=np.clip((t-0.004)/(1-0.004),0,1)
    t=np.where(e>1,1.0,t)
    # apply curve on luma ratio-preserving + partial per-channel (keeps colour richness)
    Yt=S(np.clip(Y,0,1)); Yt=np.clip((Yt-0.004)/(0.996),0,1)
    out=0.5*t+0.5*(e*(Yt/np.maximum(Y,1e-4)))
    out=np.clip(out,0,1)
    Y=(out*[.2126,.7152,.0722]).sum(-1,keepdims=True)
    # 4. split tone: cool shadows, warm highlights/mids
    sh=(1-smooth(Y,0.0,0.38))*smooth(Y,0.0,0.10); hi=smooth(Y,0.40,0.90)
    out=out+sh*np.array([-.010,.002,.018])+hi*np.array([.016,.006,-.016])
    out=np.clip(out,0,1)
    # 5. saturation: global +10%, extra for saturated warm/red/green/yellow (drinks), skin protected
    Y=(out*[.2126,.7152,.0722]).sum(-1,keepdims=True)
    mx=out.max(-1,keepdims=True); mn=out.min(-1,keepdims=True)
    sat=(mx-mn)/np.maximum(mx,1e-4)
    r,g,b=out[...,0:1],out[...,1:2],out[...,2:3]
    d=np.maximum(mx-mn,1e-6)
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
    # skin: hue 8..38 deg and sat 0.2..0.55 and not dark
    skin=smooth(h,4,14)*(1-smooth(h,34,46))*smooth(sat,0.12,0.25)*(1-smooth(sat,0.5,0.68))
    drink=smooth(sat,0.50,0.75)*np.clip(smooth(Y,0.12,0.3),0,1)
    boost=1.10+0.30*drink-0.07*skin
    # keep deep shadows from going colourful
    boost=1+(boost-1)*smooth(Y,0.02,0.15)
    out=Y+(out-Y)*boost
    # skin: nudge hue slightly warm-golden, lift luma a touch
    out=out+skin*np.array([.010,.004,-.004])
    out=np.clip(out,0,1)
    # soft clip highlights
    return out
def write(path,n=N):
    ax=np.linspace(0,1,n)
    # cube: R fastest
    B,Gg,R=np.meshgrid(ax,ax,ax,indexing='ij')
    grid=np.stack([R,Gg,B],-1).reshape(-1,3)
    o=grade(grid.astype(np.float64))
    with open(path,'w') as f:
        f.write('TITLE "Brussels Winter Warm"\nLUT_3D_SIZE %d\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n'%n)
        for v in o: f.write('%.6f %.6f %.6f\n'%tuple(v))
if __name__=='__main__': write(sys.argv[1] if len(sys.argv)>1 else 'look.cube')
