"""strikeBottom frame 10: the seat fill leaves a 3x4 px cloth chip off the thigh; frame 3 has the same legs, so its pixels
replace the box in every trouser layer (E and W). Run after subs_pipeline.sh."""
import glob, json, sys
from PIL import Image
D = '/home/user/astro-fighters-playtest/production/source/characters/anim/male/strikeBottom/'
n = 0
for f in glob.glob(D + 'male-*.png'):
    im = Image.open(f).convert('RGBA')
    for row in range(im.height // 96):
        x0, x1 = (38, 45) if row % 2 else (51, 58)
        src = im.crop((3 * 96 + x0, row * 96 + 76, 3 * 96 + x1, row * 96 + 82)); at = (10 * 96 + x0, row * 96 + 76)
        if im.crop((*at, at[0] + 7, at[1] + 6)).tobytes() != src.tobytes(): im.paste(src, at); n += 1
    im.save(f)
print('fixed boxes', n)
