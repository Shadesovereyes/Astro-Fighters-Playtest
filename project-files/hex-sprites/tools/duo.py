"""Two-fighter preview for an attacker clip (E) and its target's clip (W) on one stage: each sheet's rootMotion applied,
the target starting `gap` px ahead, layers gi/fade hair/brown eyes (attacker) and red armour/long hair (target), 4x nearest.
usage: duo.py <animDir> <attacker> <target> <out> [--gap N]"""
import json, sys, os
from PIL import Image
anim, A, T, out = sys.argv[1:5]; a = sys.argv[5:]
GAP = int(a[a.index('--gap') + 1]) if '--gap' in a else 33
LA = ['far-arm', 'body', 'male-gi', 'fade-hair', 'brown-eyes', 'arms', 'fx']
LT = ['far-arm', 'body', 'male-red-armor', 'red-armor-shoulders', 'long-hair', 'brown-eyes', 'arms', 'fx']
def seq(st, d, lay):
    s = json.load(open(os.path.join(anim, st + '.json'))); row = s['directions'].index(d); rm = s['rootMotion'][d]; x = 0; res = []
    for k in range(s['frames']):
        x += rm[k][0]; c = Image.new('RGBA', (64, 64))
        for l in lay:
            p = os.path.join(anim, st, l + '.png')
            if os.path.exists(p): c.alpha_composite(Image.open(p).convert('RGBA').crop((k * 64, row * 64, k * 64 + 64, row * 64 + 64)))
        res.append((x, c))
    return res, s.get('fps', 10)
SA, fps = seq(A, 'E', LA); ST, _ = seq(T, 'W', LT)
W = 64 + GAP + 24; frames = []
for k in range(len(SA)):
    f = Image.new('RGBA', (W, 72), (0xc8, 0xcd, 0xd7, 255))
    xa, ca = SA[k]; xt, ct = ST[min(k, len(ST) - 1)]
    f.alpha_composite(ct, (4 + GAP + xt, 4)); f.alpha_composite(ca, (4 + xa, 4))   # attacker in front
    frames.append(f.resize((W * 4, 288), Image.NEAREST))
strip = Image.new('RGBA', (len(frames) * (W * 4 + 5) - 5, 288), 'white')
for k, f in enumerate(frames): strip.paste(f, (k * (W * 4 + 5), 0))
strip.save(out + '-E-candidate.png')
frames[0].save(out + '-candidate.gif', save_all=True, append_images=frames[1:] + [frames[-1]] * 4, duration=int(1000 / fps), loop=0, disposal=2)
print('wrote', out)
