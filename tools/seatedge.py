# seatedge.py DIR STATE... : body skin poking past the seat cloth's back outline (rows 46-54, E/W rows): the cloth is carried
# out over it (skin and the old outline pixel take the cloth colour just inside), so the body's own outline becomes the edge
import sys,json,os
from PIL import Image
P='/home/user/astro-fighters-playtest/production/source/characters/anim/male/'
skin=lambda c: c[3] and sum(c[:3])>=60 and c[0]>c[2]+30
root=sys.argv[1]
for st in sys.argv[2:]:
  d=os.path.join(root,st)
  if not os.path.exists(d+'/body.png'): print('skip',st); continue
  spec=json.load(open(P+st+'.json')); n=spec['frames']; ROT=(spec.get('bodyRotation') or {}).get('angle') or []
  B=Image.open(d+'/body.png').convert('RGBA'); A=Image.open(d+'/arms.png').convert('RGBA')
  cw=64 if (B.width%64==0 and B.width//64>=n and B.height%64==0) else 96; n=B.width//cw; oy=cw-64
  names=[x for x in ['male-blue-armor','male-gi','male-lamellar','male-plate-harness','male-red-armor','male-scale-coat','male-studded-leather','bandit-armor'] if os.path.exists(f'{d}/{x}.png')]
  L={x:Image.open(f'{d}/{x}.png').convert('RGBA') for x in names}; G=L['male-gi']; k=0
  for f in range(n):
    if f<len(ROT) and ROT[f]: continue
    for r in (0,1):
      s=1 if r==0 else -1
      for y in range(oy+46,oy+55):
        for x in range(2,cw-4):
          X=f*cw+x; Y=r*cw+y
          if not skin(B.getpixel((X,Y))) or G.getpixel((X,Y))[3] or A.getpixel((X,Y))[3]: continue
          if not G.getpixel((X+s,Y))[3]: continue
          for im in L.values():
            o=im.getpixel((X+s,Y)); c=im.getpixel((X+2*s,Y))
            if o[3] and c[3] and sum(c[:3])>=90: im.putpixel((X,Y),c); im.putpixel((X+s,Y),c)
          k+=1
  for nm,im in L.items(): im.save(f'{d}/{nm}.png')
  print(st,k)
