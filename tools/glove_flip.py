"""Corkscrew wrist turn: flip the lead (far) glove top-to-bottom on given frames so the thumb reads down.
usage: python3 tools/glove_flip.py <state> <frame> [<frame> ...]   (run after smear --insert)"""
import sys
from PIL import Image
s, fr = sys.argv[1], [int(x) for x in sys.argv[2:]]
import os; p = f'production/source/characters/anim/male/{s}/' + os.environ.get('GLOVE', 'boxing-gloves-far.png')   # GLOVE=boxing-gloves.png: the near (rear) glove
im = Image.open(p).convert('RGBA')
for f in fr:
    c = im.crop((f*64, 0, f*64+64, 64)); b = c.getbbox()
    if not b: continue
    g = c.crop(b).transpose(Image.FLIP_TOP_BOTTOM); c.paste((0, 0, 0, 0), b); c.paste(g, b[:2]); im.paste(c, (f*64, 0))
im.save(p)
