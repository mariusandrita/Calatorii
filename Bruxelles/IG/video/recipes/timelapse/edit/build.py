# Re-edit (9s cut): A = title hold + tray arrival (0075), B = Marius drinks (0077), C = ending laugh + hold (0077)
import subprocess,json,re,os,shutil
S='/Users/mariusandrita/Dockers/Calatorii/Bruxelles/DJI_001/'
F75=S+'DJI_20261204235122_0075_D.MP4'; F77=S+'DJI_20261204235544_0077_D.MP4'
G=open('../grade/ffmpeg_filter.txt').read().strip().replace('look.cube','/Users/mariusandrita/Dockers/Calatorii/Bruxelles/IG/video/recipes/timelapse/grade/look.cube')
FPS='30000/1001'
MI='minterpolate=fps=119.88:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1'
CROP={F75:'crop=1767:993:77:0',F77:'crop=3533:1987:154:0'}   # 8% crop anchored top
UP='scale=3840:2160:flags=lanczos'
XF=0.2   # 6-frame crossfade
groups={
 'A':(F75,[('hold',1.5,1.8),('play',1.5,1.6,.35),('play',1.6,1.75,.6),('play',1.75,2.55,.7),('play',2.55,2.7,.5),('play',2.7,2.9,.4)]),
 'B':(F77,[('play',58.15,58.27,.25),('play',58.27,58.38,.3),('play',58.38,58.46,.25)]),
 'C':(F77,[('play',58.7,58.88,.25),('hold',58.88,2.6)]),
}
rows=[];glen={}
for g,(f,pcs) in groups.items():
  files=[];T=0
  for i,p in enumerate(pcs):
    out=f'v/{g}{i}.mov'; files.append(out)
    if p[0]=='hold':
      _,t,d=p; inp=['-ss',str(t),'-t','0.2','-i',f]
      flt=f'[0:v]trim=end_frame=1,setpts=PTS-STARTPTS,{CROP[f]},{UP},{G},fps={FPS},tpad=stop_mode=clone:stop_duration={d},trim=duration={d},setpts=PTS-STARTPTS[v]'
      rows.append(f'{g} HOLD {f.split("_")[-2]} src {t} {d}s'); T+=d
    else:
      _,a,b,sp=p; pad=0.07; inp=['-ss',str(round(a-pad,3)),'-t',str(round(b-a+2*pad,3)),'-i',f]
      pre='' if sp>=1 else MI+','
      post=f'setpts=(PTS-STARTPTS)/{sp},fps={FPS}' if sp<1 else f'fps={FPS}'
      flt=f'[0:v]setpts=PTS-STARTPTS,{CROP[f]},{pre}trim={pad}:{round(b-a+pad,3)},setpts=PTS-STARTPTS,{post},{UP},{G}[v]'
      rows.append(f'{g} PLAY {f.split("_")[-2]} src {a}-{b} {sp}x'); T+=(b-a)/sp
    open(f'v/{g}{i}.txt','w').write(flt)
    if os.path.exists(out) and os.path.exists(f'v/{g}{i}.old') and open(f'v/{g}{i}.old').read()==flt: continue
    subprocess.run(['ffmpeg','-y','-v','error']+inp+['-/filter_complex',f'v/{g}{i}.txt','-map','[v]','-r',FPS,'-c:v','prores_ks','-profile:v','3','-pix_fmt','yuv422p10le','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out],check=True)
    shutil.copy(f'v/{g}{i}.txt',f'v/{g}{i}.old'); print(out,flush=True)
  open(f'v/{g}.lst','w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in files))
  subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i',f'v/{g}.lst','-c','copy',f'v/{g}.mov'],check=True)
  glen[g]=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'v/{g}.mov']))
enc=['-c:v','prores_ks','-profile:v','3','-pix_fmt','yuv422p10le','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709']
subprocess.run(['ffmpeg','-y','-v','error','-i','v/A.mov','-i','v/B.mov','-filter_complex',f'xfade=transition=fade:duration={XF}:offset={glen["A"]-XF:.4f}']+enc+['v/AB.mov'],check=True)
lab=glen['A']+glen['B']-XF
subprocess.run(['ffmpeg','-y','-v','error','-i','v/AB.mov','-i','v/C.mov','-filter_complex',f'xfade=transition=fade:duration={XF}:offset={lab-XF:.4f}']+enc+['v/base.mov'],check=True)
Ttot=lab+glen['C']-XF
Te=Ttot-2.2   # dim/blur/SANTE start (freeze is sharp for the 0.4s before)
json.dump({'T':Ttot,'Te':Te},open('timing.json','w'))
open('edl_rows.txt','w').write('\n'.join(rows)+f'\nTOTAL {Ttot:.2f}  end-hold starts {Te:.2f}\n')
print(Ttot,Te)
