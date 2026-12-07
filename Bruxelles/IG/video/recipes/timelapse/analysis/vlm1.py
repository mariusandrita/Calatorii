import sys, json, base64, io, urllib.request
sys.path.insert(0, '/Users/mariusandrita/Dockers/Calatorii/Bruxelles/IG/video/recipes/timelapse/analysis')
from frames import decode, frame
P = "Timelapse of a couple at a small table. Does a hand put a glass down or lift a glass to drink in this image? Answer GLASSES_DOWN, DRINK, or NONE, then describe the hand briefly."
src = sys.argv[1]; arr = decode(src)
for t in map(float, sys.argv[2:]):
    buf = io.BytesIO(); frame(arr, t).save(buf, 'JPEG', quality=85)
    body = json.dumps({"model": "qwen3-vl:8b", "prompt": P, "images": [base64.b64encode(buf.getvalue()).decode()], "stream": False, "think": False, "options": {"temperature": 0, "num_predict": 1500}}).encode()
    r = json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/generate", data=body, headers={"Content-Type": "application/json"}), timeout=900).read())
    print(f"t={t:.2f}: {r['response'].strip()[:250]}", flush=True)
