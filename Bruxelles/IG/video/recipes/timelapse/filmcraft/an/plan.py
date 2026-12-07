import csv, json
FPS=29.97
fr=lambda s: round(s*FPS)
ev=[(float(r["t_start"]),float(r["t_end"])) for r in csv.DictReader(open("events.csv")) if r["clip"]=="DJI_0077" and r["type"]=="PICKUP"]
ev.sort()
pieces=[]  # (item, src_in, src_out, speed%, kind)
# title freeze handled separately
pieces.append((1,1.2-0.3,1.2,180,"serve_head"))
pieces.append((1,1.2,2.6,100,"serve_core"))
pieces.append((1,2.6,3.2,180,"serve_tail"))
prev_end=None
for i,(a,b) in enumerate(ev):
    h0=max(0.0,a-0.5);h1=a-0.1;c1=b+0.1;t1=min(94.19,b+0.5)
    if prev_end is not None:
        gap=h0-prev_end
        if gap>0.2: pieces.append((2,prev_end,h0,round(gap/0.2*100),"skip"))
    pieces.append((2,h0,h1,180,"head"));pieces.append((2,h1,c1,70,"core"));pieces.append((2,c1,t1,180,"tail"))
    prev_end=t1
# schedule
T=fr(1.5); out=[]
for k,(it,s0,s1,sp,kind) in enumerate(pieces):
    n_src=max(1,fr(s1-s0)); n_out=max(1,round(n_src*100/sp))
    out.append(dict(k=k,item=it,s0=s0,s1=s1,sp=sp,kind=kind,T=T,n_src=n_src,n_out=n_out,track=["V1","V2","V3"][k%3]))
    T+=n_out
end=T
json.dump(dict(pieces=out,end=end,end_s=end/FPS),open("an/plan.json","w"))
print(len(out),end,end/FPS)
steps=[]
steps.append({"id":"timeline.place","params":{"item":1,"track":"V1","frame":0,"sourceIn":{"seconds":0.9},"duration":{"frame":fr(1.5)},"audio":False}})
for p in out:
    steps.append({"id":"timeline.place","params":{"item":p["item"],"track":p["track"],"frame":p["T"],"sourceIn":{"seconds":round(p["s0"],3)},"duration":{"frame":p["n_src"]},"audio":False}})
json.dump(steps,open("an/place_steps.json","w"),separators=(",",":"))
print(len(json.dumps(steps)))
