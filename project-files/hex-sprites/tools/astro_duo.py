"""Caster + target scene: caster (state A) at the left facing E, target at the right facing W; the target stands in the caster's
first frame (guard) until the active frame, then plays state B (intro once, then the loop frames). usage: duo.py anim A B active loopFrom loops out [C]  (C: a state the target plays once after the loops, e.g. sandBreakFree)"""
import json, sys, os
from PIL import Image
anim, A, B, act, lf, loops, out = sys.argv[1:8]; act, lf, loops = int(act), int(lf), int(loops)
LAY = ['far-arm', 'body', 'skin-fx', 'male-gi', 'fade-hair', 'brown-eyes', 'arms', 'arms-fx', 'fx']
CW, GAP = 150, int(os.environ.get('DUO_GAP', 66))   # DUO_GAP: wider for gap closers (Lightning Cutter)
def cell(state, k, d, x, img):
    s = json.load(open(os.path.join(anim, state + '.json'))); row = s['directions'].index(d)
    for l in LAY:
        p = os.path.join(anim, state, l + '.png')
        if os.path.exists(p): img.alpha_composite(Image.open(p).convert('RGBA').crop((k * 64, row * 64, k * 64 + 64, row * 64 + 64)), (x, 0))
sa = json.load(open(os.path.join(anim, A + '.json'))); sb = json.load(open(os.path.join(anim, B + '.json')))
na, nb = sa['frames'], sb['frames']
bseq = [(B, k) for k in list(range(nb)) + list(range(lf, nb)) * loops]
if len(sys.argv) > 8:
    C = sys.argv[8]
    if ':' in C:   # a played-out sequence after the loops: 'state:0-9,2-9;other:3-4' (Burdened Walk: rise, walk loops, sink back to the kneel)
        for part in C.split(';'):
            st_, rng = part.split(':')
            for r_ in rng.split(','):
                lo, hi = map(int, r_.split('-')); bseq += [(st_, k) for k in range(lo, hi + 1)]
    else: bseq += [(C, k) for k in range(json.load(open(os.path.join(anim, C + '.json')))['frames'])]
n = max(na, act + len(bseq))
frames = []
cx = 0
for t in range(n):
    c = Image.new('RGBA', (CW, 64), (0xc8, 0xcd, 0xd7, 255))
    ka = min(t, na - 1)
    xa = 4 + sum(sa['rootMotion']['E'][q][0] for q in range(ka + 1))
    cell(A, ka, 'E', xa, c)
    if t < act: cell(A, 0, 'W', 4 + GAP, c)
    else:
        st, kb = bseq[t - act]   # target root motion (rootMotion W), summed over every target frame played so far (Burdened by the World v2 walks)
        rmw = lambda st_: (json.load(open(os.path.join(anim, st_ + '.json'))).get('rootMotion') or {}).get('W') or []
        dxb = sum((rmw(q_st)[q_k][0] if q_k < len(rmw(q_st)) else 0) for q_st, q_k in bseq[:t - act + 1])
        cell(st, kb, 'W', 4 + GAP + dxb, c)
    frames.append(c.resize((CW * 4, 256), Image.NEAREST))
strip = Image.new('RGBA', (CW * 4, 256 * ((len(frames) + 3) // 4)), 'white')
fps = sa.get('fps', 10)
frames[0].save(out + '-candidate.gif', save_all=True, append_images=frames[1:], duration=int(1000 / fps), loop=0, disposal=2)
KEY = [0, 3, act, act + 2, act + 3, act + 5] + list(range(n - 8, n, 2)) if len(sys.argv) > 8 else list(range(min(n, 12)))
sheet = Image.new('RGBA', (CW * 4 * 2 + 16, 264 * ((len(KEY) + 1) // 2)), 'white')
for i, f in enumerate(frames[q] for q in KEY): sheet.paste(f, ((i % 2) * (CW * 4 + 16), (i // 2) * 264))
sheet.save(out + '-E-candidate.png'); print('wrote', out, n)
