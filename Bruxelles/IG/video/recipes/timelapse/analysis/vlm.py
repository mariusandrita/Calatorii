import sys, json, base64, io, urllib.request
sys.path.insert(0, '/Users/mariusandrita/Dockers/Calatorii/Bruxelles/IG/video/recipes/timelapse/analysis')
from frames import decode, frame, FPS
from PIL import Image
PROMPT = ("These 3 frames are from one timelapse of a couple sitting at a table (Marius and Stefi). "
          "Is a glass being placed on the table / lifted to drink? Answer with exactly one word: "
          "GLASSES_DOWN, DRINK, CHEERS, or NONE. Then one short sentence describing what moves (who, which hand).")
def ask(src_arr, t, n=600):
    imgs = []
    for dt in (-0.5, 0.0, 0.5):
        im = frame(src_arr, max(0.0, t + dt)); buf = io.BytesIO(); im.save(buf, 'JPEG', quality=85)
        imgs.append(base64.b64encode(buf.getvalue()).decode())
    body = json.dumps({"model": "qwen3-vl:8b", "prompt": PROMPT, "images": imgs, "stream": False,
                       "think": False, "options": {"temperature": 0, "num_predict": n}}).encode()
    req = urllib.request.Request("http://localhost:11434/api/generate", data=body, headers={"Content-Type": "application/json"})
    r = json.loads(urllib.request.urlopen(req, timeout=600).read())
    if not r["response"].strip() and n < 2400:
        return ask(src_arr, t, n * 2)
    return r["response"].strip()
if __name__ == "__main__":
    src = sys.argv[1]; arr = decode(src)
    for t in map(float, sys.argv[2:]):
        print(f"t={t:.2f}: {ask(arr, t)}", flush=True)
