"""strikeSide frames 3-5: one open pixel in the top outline between the lamellar hip plate and the seat (E and W). Run after subs_pipeline.sh Side."""
from PIL import Image
f = '/home/user/astro-fighters-playtest/production/source/characters/anim/male/strikeSide/male-lamellar.png'
im = Image.open(f).convert('RGBA')
for k in (3, 4, 5):
    for r, x in ((0, 36), (1, 59)):
        if not im.getpixel((k * 96 + x, r * 96 + 67))[3]: im.putpixel((k * 96 + x, r * 96 + 67), (0, 0, 0, 255)); print('closed', k, 'EW'[r])
im.save(f)
