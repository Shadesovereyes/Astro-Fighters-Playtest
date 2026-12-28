# seatrim.py STATE...: uncovered body skin at the seat (rows 44-57, x 20-44; arms excluded) is closed with the layer's own
# cloth: a pixel touching empty background becomes the layer's outline, an inner one takes the nearest cloth tone
import sys, os
from PIL import Image
A='/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
SK={(0xf6,0xa3,0x5b),(0xc8,0x78,0x45),(0x9e,0x4a,0x31),(0x70,0x24,0x1d),(0x3f,0x05,0x05)}
OUT=['male-gi','male-blue-armor','male-red-armor','male-scale-coat','male-lamellar','male-plate-harness','male-studded-leather','male-boxing','male-mma','male-muay-thai']
for s in sys.argv[1:]:
  b=Image.open(A+s+'/body.png').convert('RGBA'); bp=b.load(); ap=Image.open(A+s+'/arms.png').convert('RGBA').load(); C=b.height//2
  for lay in OUT:
    p=A+s+'/'+lay+'.png'
    if not os.path.exists(p): continue
    im=Image.open(p).convert('RGBA'); px=im.load(); n=0
    for k in range(b.width//C):
      for r in (0,1):
        for _ in range(3):
          hits=[(X,Y) for Y in range(r*C+44,r*C+58) for X in range(k*C+20,k*C+45) if bp[X,Y][3] and bp[X,Y][:3] in SK and not px[X,Y][3] and not ap[X,Y][3]]
          if not hits: break
          for X,Y in hits:
            nb=[(dx,dy) for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))]
            open_bg=any(not bp[X+dx,Y+dy][3] and not px[X+dx,Y+dy][3] for dx,dy in nb)
            cloth=[px[X+dx,Y+dy] for dx,dy in nb+[(2,0),(-2,0),(0,2),(0,-2)] if px[X+dx,Y+dy][3] and px[X+dx,Y+dy][:3] not in ((0,0,0),(3,1,1))]
            if open_bg: px[X,Y]=(0,0,0,255); n+=1
            elif cloth: px[X,Y]=cloth[0]; n+=1
    if n: im.save(p); print(s,lay,n)
