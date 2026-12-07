import sys,csv,json,base64,subprocess,urllib.request,numpy as np,cv2
sys.path.insert(0,'.')
D="/Users/mariusandrita/Dockers/Calatorii/Bruxelles/DJI_001/"
F={"DJI_0075":D+"DJI_20261204235122_0075_D.MP4","DJI_0077":D+"DJI_20261204235544_0077_D.MP4"}
def fr(c,t):
    sc=3 if c=="DJI_0075" else 6
    x0,y0,x1,y1=[int(v*sc) for v in (205,170,430,300)]
    p=subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",F[c],"-frames:v","1","-vf",f"crop={x1-x0}:{y1-y0}:{x0}:{y0},scale=640:-1","-f","image2pipe","-vcodec","mjpeg","-"],capture_output=True)
    return p.stdout
for r in csv.DictReader(open("events.csv")):
    if r["type"]=="PUTDOWN": continue
    a,b=float(r["t_start"]),float(r["t_end"])
    imgs=[base64.b64encode(fr(r["clip"],t)).decode() for t in (a,(a+b)/2,b)]
    P="Three consecutive frames of a cafe table with two champagne flutes. Is a person lifting, holding up, drinking from, or putting down a flute, or is a waiter placing glasses? Answer YES or NO, then in one sentence say who (man in black jacket or woman in brown jacket) and what happens."
    body=json.dumps({"model":"qwen3-vl:8b","prompt":P,"images":imgs,"stream":False,"think":False,"options":{"temperature":0,"num_predict":120}}).encode()
    o=json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/generate",data=body,headers={"Content-Type":"application/json"}),timeout=900).read())
    print(r["clip"],r["who"],a,b,"|",o["response"].strip().replace("\n"," "),flush=True)
