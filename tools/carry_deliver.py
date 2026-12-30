# Deliverables of the two carries: numbered, labelled frame sheets and one GIF (12 fps, impact held 3 ticks). Run after throws_pipeline.sh.
from PIL import Image,ImageDraw,ImageFont
import json
D='production/source/characters/anim/male/';O='/mnt/project-files/hex-sprites/martial/balance-sheet/throws/';V='v3.1'
F=ImageFont.load_default(20)
LAB={'FiremansCarry':['Clinch','Ducks under the arm','Both knees down, turns in','Man across the shoulders','Load held','Tips him off the front','IMPACT: goes down with him']+['Side Control']*5,
'KataGuruma':['Clinch','Ducks under the arm','Squats, turns in','Man across the shoulders','Load held in the squat','Stands up with him','Held standing','Rolls him off the front','Falling','IMPACT: flat on his back','Settles','Kneels down to him']+['Side Control']*4}
EN={'FiremansCarry':"Fireman's Carry",'KataGuruma':'Shoulder Wheel (Kata Guruma)'}
G={};seq={}
for r in LAB:
  s=json.load(open(D+f'throw{r}.json'));n=s['frames'];print(r,s['pair'].get('throwerOverFrames'))
  i=Image.open(f'/tmp/bx/throw{r}-E-candidate.png').convert('RGB');w=i.width//n;h=i.height
  c=G[r]=[i.crop((k*w+112,0,k*w+512,h)) for k in range(n)];assert len(LAB[r])==n
  o=Image.new('RGB',(4*404,34+-(-n//4)*(h+30)),(40,40,46));d=ImageDraw.Draw(o);d.text((8,5),EN[r]+' '+V,fill='white',font=F)
  for k,x in enumerate(c):
    X,Y=k%4*404,34+k//4*(h+30);d.text((X+6,Y+3),f'{k}  {LAB[r][k]}',fill=(255,220,80),font=F);o.paste(x,(X,Y+28))
  o.save(O+('firemans-carry' if r[0]=='F' else 'kata-guruma')+f'-{V}-frames.png')
  seq[r]=[k for k in range(n) for _ in range(3 if 'IMPACT' in LAB[r][k] else 1)]
out=[]
for t in range(max(map(len,seq.values()))+6):
  c=Image.new('RGB',(820,h+30),(40,40,46));d=ImageDraw.Draw(c)
  for j,r in enumerate(seq):
    s=seq[r];c.paste(G[r][s[min(t,len(s)-1)]],(j*420,30));d.text((j*420+8,4),EN[r]+' '+V,fill='white',font=F)
  out.append(c)
out[0].save(O+f'carries-{V}-candidate.gif',save_all=True,append_images=out[1:],duration=83,loop=0)
