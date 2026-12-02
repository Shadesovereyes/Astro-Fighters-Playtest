"""Stealth preview: one state facing E, drawn twice per frame: own player's view (opacity.self) and an opponent's view
(opacity.others); the last frame is held for --hold frames to show the Stealth state."""
import json, sys, os
from PIL import Image, ImageDraw
anim, st, out = sys.argv[1:4]; HOLD = 6
LAY = ['far-arm', 'body', 'male-gi', 'fade-hair', 'brown-eyes', 'arms', 'fx']
BG = (0xc8, 0xcd, 0xd7, 255); CW = 80
s = json.load(open(os.path.join(anim, st, 'animation.json'))); op = s['opacity']; n = s['frames']
row = s['sheetLayout']['rows'].index('E')
sheets = {l: Image.open(os.path.join(anim, st, l + '.png')).convert('RGBA') for l in LAY if os.path.exists(os.path.join(anim, st, l + '.png'))}
def cell(k, a):
    fig = Image.new('RGBA', (CW, 64), (0, 0, 0, 0))
    for l, im in sheets.items(): fig.alpha_composite(im.crop((k * 64, row * 64, k * 64 + 64, row * 64 + 64)), (8, 0))
    fig.putalpha(fig.getchannel('A').point(lambda v: round(v * a)))
    c = Image.new('RGBA', (CW, 64), BG); c.alpha_composite(fig); return c.resize((CW * 4, 256), Image.NEAREST)
seq = list(range(n)) + [n - 1] * HOLD
def frame(i, k):
    im = Image.new('RGBA', (CW * 8 + 5, 256 + 28), 'white'); d = ImageDraw.Draw(im)
    d.text((6, 6), "YOUR VIEW (own player)", fill='black'); d.text((CW * 4 + 11, 6), "OPPONENT VIEW", fill='black')
    im.paste(cell(k, op['self'][k]), (0, 28)); im.paste(cell(k, op['others'][k]), (CW * 4 + 5, 28)); return im
big = [frame(i, k) for i, k in enumerate(seq)]
big[0].save(out + '-candidate.gif', save_all=True, append_images=big[1:], duration=[100] * n + [150] * HOLD, loop=0, disposal=2)
strip = Image.new('RGBA', (n * (CW * 4 + 5) - 5, 512 + 5), 'white')
for k in range(n):
    strip.paste(cell(k, op['self'][k]), (k * (CW * 4 + 5), 0)); strip.paste(cell(k, op['others'][k]), (k * (CW * 4 + 5), 261))
strip.save(out + '-E-candidate.png'); print('wrote', out)
