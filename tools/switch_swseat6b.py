# Switch frame 6 (chest-down over his back, head W): the sc_seat_patch clean seat template, mirrored, 18 rows up
from PIL import Image
from collections import Counter
import os
A='/home/claude/astro-fighters-playtest/production/source/characters/anim/male/backControlSwitch/'
T={41:'..000000',42:'.0555555',43:'03555552',44:'03222222'}
b=Image.open(A+'body.png').convert('RGBA'); bp=b.load(); C=64
lum=lambda c: sum(c[:3])
for lay in ['male-gi','male-blue-armor','male-red-armor','male-scale-coat','male-lamellar','male-plate-harness','male-studded-leather','male-boxing','male-mma','male-muay-thai']:
  p=A+lay+'.png'
  if not os.path.exists(p): continue
  im=Image.open(p).convert('RGBA'); px=im.load()
  for r in (0,1):
    X=lambda x: 6*C+(63-x if r==1 else x); Y=lambda y: r*C+y-18
    tones=Counter(px[X(x),Y(y)] for x in range(21,27) for y in (45,46) if px[X(x),Y(y)][3] and px[X(x),Y(y)][:3] not in ((0,0,0),(3,1,1)))
    if not tones: print(lay,r,'no tones'); continue
    mid=tones.most_common(1)[0][0]; hi=max(tones,key=lum); sh=min(tones,key=lum)
    col={'0':(0,0,0,255),'5':hi,'2':mid,'3':sh}
    for y,row in T.items():
      for i,ch in enumerate(row):
        if ch!='.' and bp[X(20+i),Y(y)][3]: px[X(20+i),Y(y)]=col[ch]
  im.save(p)
print('done')
