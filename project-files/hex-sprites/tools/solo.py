"""Solo preview: composites one rendered posed state (gi, fade hair, brown eyes, fx) facing E and W side by side,
applies rootMotion, scales 4x nearest, writes <out>-E-candidate.png (E strip) and <out>-candidate.gif.
usage: solo.py <animDir> <state> <out> [--cell W] [--x0 N] [--clips a,b] [--then state:frames:repeats]
--clips plays only those clips of the state (by animation.json clip frames), so a multi-clip state previews one ability at a time"""
import json, sys, os
from PIL import Image
anim, st, out = sys.argv[1:4]; a = sys.argv[4:]
CW = int(a[a.index('--cell') + 1]) if '--cell' in a else 80; X0 = int(a[a.index('--x0') + 1]) if '--x0' in a else 8
LAY = ['far-arm', 'body', 'skin-fx', 'male-gi', 'fade-hair', 'brown-eyes', 'arms', 'arms-fx', 'fx']   # skin-fx / arms-fx: optional skin tint layers (astro.py flush)
def frames(state, ks=None):
    s = json.load(open(os.path.join(anim, state + '.json'))); res = []
    for d, sign in (('E', 1), ('W', -1)):
        row = s['directions'].index(d); rm = s['rootMotion'][d]; x = y = 0; seq = []
        for k in (ks if ks is not None else range(s['frames'])):
            x += rm[k][0]; y += rm[k][1]
            c = Image.new('RGBA', (CW, 64), (0xc8, 0xcd, 0xd7, 255))
            for l in LAY:
                p = os.path.join(anim, state, l + '.png')
                if os.path.exists(p): c.alpha_composite(Image.open(p).convert('RGBA').crop((k * 64, row * 64, k * 64 + 64, row * 64 + 64)), ((X0 if sign > 0 else CW - 64 - X0) + x, y))
            seq.append(c)
        res.append(seq)
    return res
KS = None
if '--clips' in a:
    cl = json.load(open(os.path.join(anim, st + '.json')))['clips']; KS = [k for c in a[a.index('--clips') + 1].split(',') for k in cl[c]['frames']]
E, W = frames(st, KS)
if '--then' in a:
    t, ks, rep = a[a.index('--then') + 1].split(':'); ks = [int(v) for v in ks.split(',')] * int(rep)
    e2, w2 = frames(t, ks); E += e2; W += w2
big = [Image.new('RGBA', (CW * 8 + 5, 256), 'white') for _ in E]
for i, (e, w) in enumerate(zip(E, W)): big[i].paste(e.resize((CW * 4, 256), Image.NEAREST), (0, 0)); big[i].paste(w.resize((CW * 4, 256), Image.NEAREST), (CW * 4 + 5, 0))
n = len(KS) if KS is not None else json.load(open(os.path.join(anim, st + '.json')))['frames']
strip = Image.new('RGBA', (n * (CW * 4 + 5) - 5, 256), 'white')
for i in range(n): strip.paste(E[i].resize((CW * 4, 256), Image.NEAREST), (i * (CW * 4 + 5), 0))
strip.save(out + '-E-candidate.png')
big[0].save(out + '-candidate.gif', save_all=True, append_images=big[1:], duration=83, loop=0, disposal=2)
print('wrote', out)
