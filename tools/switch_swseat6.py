# Switch v3 frame 6 (high kneel over his back): the outfit layers leave the back of the seat open; redraw a clean shape per layer
from PIL import Image
from collections import Counter
import os
A='/home/claude/astro-fighters-playtest/production/source/characters/anim/male/backControlSwitch/'
b=Image.open(A+'body.png').convert('RGBA'); C=b.height//2
SK={(0xf6,0xa3,0x5b),(0xc8,0x78,0x45),(0x9e,0x4a,0x31),(0x70,0x24,0x1d),(0x3f,0x05,0x05)}
T={52:{30:'O',31:'O'},53:{29:'O',30:'S',31:'M',32:'S'},54:{29:'O',30:'S',31:'M',32:'M'},55:{28:'O',29:'S',30:'M',31:'M',32:'S'},56:{28:'O',29:'S',30:'S',31:'S'}}
lum=lambda c: sum(c[:3])
for lay in ['male-gi','male-blue-armor','male-red-armor','male-scale-coat','male-lamellar','male-plate-harness','male-studded-leather','male-boxing','male-mma','male-muay-thai']:
  p=A+lay+'.png'
  if not os.path.exists(p): continue
  im=Image.open(p).convert('RGBA'); px=im.load(); done=[]
  for r in (0,1):
    X=lambda x: 6*C+(x if r==1 else 63-x); Y=lambda y: r*C+y
    skin=[(x,y) for y in range(52,57) for x in range(27,33) if b.getpixel((X(x),Y(y)))[3] and b.getpixel((X(x),Y(y)))[:3] in SK and not px[X(x),Y(y)][3]]
    if not skin: continue
    cols=Counter(px[X(x),Y(y)] for y in range(53,57) for x in range(33,37) if px[X(x),Y(y)][3] and px[X(x),Y(y)][:3]!=(0,0,0))
    if not cols: continue
    M=cols.most_common(1)[0][0]; S=min(cols,key=lum)
    cmap={'O':(0,0,0,255),'S':S,'M':M}
    for y,row in T.items():
      for x,ch in row.items():
        if x==32 and px[X(x),Y(y)][:3]!=(0,0,0): continue
        px[X(x),Y(y)]=cmap[ch]
    done.append((r,len(skin)))
  if done: im.save(p); print(lay,done)
