cd "$(dirname "$0")"
# titles timing from timing.json, HyperFrames alpha render, then composite + encodes
python3 - <<'PY'
import json,re
t=json.load(open('timing.json'));T=t['T'];Te=t['Te']
s=open('titles/index.html').read()
s=re.sub(r'data-duration="[\d.]+" data-width','data-duration="%.2f" data-width'%T,s)
s=re.sub(r'<div id="t1"[^>]*>','<div id="t1" class="blk clip" data-start="0.2" data-duration="1.4" data-track-index="0">',s)
s=re.sub(r'<div id="d1"[^>]*>','<div id="d1" class="blk clip" data-start="0.4" data-duration="1.2" data-track-index="1">',s)
s=re.sub(r'<div id="t2"[^>]*>','<div id="t2" class="blk clip" data-start="%.2f" data-duration="%.2f" data-track-index="2">'%(Te+0.2,T-Te-0.2),s)
s=re.sub(r'const tl=.*?window\.__timelines','''const tl=gsap.timeline({paused:true});
tl.fromTo("#t1",{opacity:0,y:10},{opacity:1,y:0,duration:0.7,ease:"power2.out"},0.2)
  .to("#t1",{opacity:0,duration:0.5,ease:"power1.in"},1.1)
  .fromTo("#d1",{opacity:0},{opacity:.9,duration:0.7,ease:"power2.out"},0.4)
  .to("#d1",{opacity:0,duration:0.5,ease:"power1.in"},1.1)
  .fromTo("#t2",{opacity:0,y:10},{opacity:1,y:0,duration:0.7,ease:"power2.out"},%.2f)
  .to("#t2",{opacity:0,duration:0.5,ease:"power1.in"},%.2f);
window.__timelines'''%(Te+0.2,T-0.6),s,flags=re.S)
open('titles/index.html','w').write(s)
PY
(cd titles && node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs render . --format mov -f 30000/1001 -o ../v/titles.mov --quiet)
TE=$(python3 -c "import json;print(json.load(open('timing.json'))['Te'])"); TT=$(python3 -c "import json;print(json.load(open('timing.json'))['T'])")
FO=$(python3 -c "print($TT-0.6)")
comp(){ # $1=W $2=H $3=open sigma $4=end sigma
echo "[0:v]scale=$1:$2:flags=lanczos,split=3[a][b1][b2];\
[b1]gblur=sigma=$3,lutyuv=y='(val-64)*0.65+64',format=yuva420p10le,fade=t=out:st=1.2:d=0.6:alpha=1[o1];\
[b2]gblur=sigma=$4,lutyuv=y='(val-64)*0.8+64',format=yuva420p10le,fade=t=in:st=$TE:d=0.4:alpha=1[o2];\
[a][o1]overlay=format=auto[x];[x][o2]overlay=format=auto[y];\
[1:v]scale=$1:$2:flags=lanczos,format=yuva444p10le[t];\
[y][t]overlay=format=auto:shortest=1,fade=t=in:d=0.3,fade=t=out:st=$FO:d=0.6"; }
ffmpeg -y -v error -i v/base.mov -i v/titles.mov -filter_complex "$(comp 1920 1080 12 4),format=yuv420p" -c:v libx264 -profile:v high -b:v 20M -maxrate 24M -bufsize 40M -preset slow -pix_fmt yuv420p -r 30000/1001 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart -an timelapse_ig_1080p.mp4 &
ffmpeg -y -v error -i v/base.mov -i v/titles.mov -filter_complex "$(comp 3840 2160 24 8),format=yuv420p10le" -c:v libx265 -crf 14 -preset slow -tag:v hvc1 -pix_fmt yuv420p10le -r 30000/1001 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart -an timelapse_master_4k.mp4 &
wait; echo done > v/render.done
