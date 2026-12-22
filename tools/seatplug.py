# seatplug.py DIR STATE... : plug seat holes = body skin (no arm, no seat cloth) in seat rows 44-54 with seat cloth
# within 3 px above AND below in the same column; each seat layer takes its own nearest pixel in that column.
import sys,json,os
from PIL import Image
P='/home/user/astro-fighters-playtest/production/source/characters/anim/male/'
root=sys.argv[1]; tot=0
skin=lambda c: c[3] and sum(c[:3])>=60 and c[0]>c[2]+30
for st in sys.argv[2:]:
  d=os.path.join(root,st)
  if not os.path.exists(d+'/body.png'): print('skip',st); continue
  spec=json.load(open(P+st+'.json')); n=spec['frames']
  ROT=(spec.get('bodyRotation') or {}).get('angle') or []
  B=Image.open(d+'/body.png').convert('RGBA'); A=Image.open(d+'/arms.png').convert('RGBA')
  cw=64 if (B.width%64==0 and B.width//64>=n and B.height%64==0) else 96; n=B.width//cw; rows=B.height//cw; oy=cw-64; ox=(cw-64)//2
  names=[x for x in ['male-blue-armor','male-gi','male-lamellar','male-plate-harness','male-red-armor','male-scale-coat','male-studded-leather','bandit-armor'] if os.path.exists(f'{d}/{x}.png')]
  L={x:Image.open(f'{d}/{x}.png').convert('RGBA') for x in names}; G=L['male-gi']
  fixed=0
  for f in range(n):
    if f<len(ROT) and ROT[f]: continue
    for r in range(rows):
      for y in range(oy+44,oy+55):
        for x in range(cw):
          X=f*cw+x; Y=r*cw+y
          if not skin(B.getpixel((X,Y))) or G.getpixel((X,Y))[3] or A.getpixel((X,Y))[3]: continue
          g=lambda dy: 0<=y+dy<cw and G.getpixel((X,Y+dy))[3]>0
          h=lambda dx: 0<=x+dx<cw and G.getpixel((X+dx,Y))[3]>0
          V=any(g(-k) for k in (1,2,3)) and any(g(k) for k in (1,2,3)); H=any(h(-k) for k in (1,2)) and any(h(k) for k in (1,2))
          fr_=1 if r==0 else -1
          Ed=r<2 and y>=oy+46 and any(g(-k) for k in (1,2,3)) and any(h(fr_*k) for k in (1,2)) and not h(-fr_)
          if not (V or H or Ed): continue
          for nm,im in L.items():
            if im.getpixel((X,Y))[3]: continue
            for dx,dy in ((0,-1),(0,1),(0,-2),(0,2),(0,-3),(0,3),(-1,0),(1,0),(-2,0),(2,0)):
              if 0<=y+dy<cw and 0<=x+dx<cw:
                c=im.getpixel((X+dx,Y+dy))
                if c[3] and sum(c[:3])>=90: im.putpixel((X,Y),c); break
          fixed+=1
  if fixed:
    for nm,im in L.items(): im.save(f'{d}/{nm}.png')
  tot+=fixed; print(st,fixed)
print('total',tot)
