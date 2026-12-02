"""Siren's Lure v3 preview: caster sirensLure at the left facing E; target at the right facing W holds its guard until the impact,
plays sirenLured 0-4 + loop, then walks toward the caster (sirenLuredWalk, root motion toward the caster), then back to the lured loop.
usage: lure_scene.py anim out GAP [--outfit ...]"""
import sys, os
anim, out, gap = sys.argv[1], sys.argv[2], int(sys.argv[3])
sys.argv = [sys.argv[0], anim, 'sirensLure', out, '--gap', str(gap)] + sys.argv[4:]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lure_lib.py')).read())
from PIL import Image
sa = spec('sirensLure'); na = sa['frames']; HIT = 7
L, W_ = spec('sirenLured'), spec('sirenLuredWalk'); wrm = W_['rootMotion']['E']; lrm = L['rootMotion']['E']
seq = [('guard', 0, 0)] * HIT                       # (state, frame, dx toward the caster accumulated)
seq += [('sirenLured', k, 0) for k in range(12)]    # intro 0-4 + one pass of the loop 5-11
for c_ in range(3): seq += [('sirenLuredWalk', k, 0) for k in range(8)]   # three walk cycles
seq += [('sirenLured', k, 0) for k in range(5, 12)]
frames = []; tx = 0
for t, (st, k, _) in enumerate(seq):
    c = Image.new('RGBA', (CW, 64), (0xc8, 0xcd, 0xd7, 255)); ka = min(t, na - 1)
    xa = X0 + sum(sa['rootMotion']['E'][q][0] for q in range(ka + 1))
    cell('sirensLure', ka, 'E', xa, c, who='caster')
    if st == 'sirenLuredWalk': tx += wrm[k][0]
    off = (lrm[k][0] if st == 'sirenLured' else 0)
    X = 4 + GAP - tx - sum(lrm[q][0] for q in range(k + 1)) * (st == 'sirenLured')
    if st == 'guard': cell(GUARD, 0, 'W', X, c, LAY[:-1])
    else: cell(st, k, 'W', X, c)
    if t >= HIT:   # the genjutsu mark, water recolour
        gs = spec('genjutsuAfflicted'); rc = {tuple(int(a[i:i + 2], 16) for i in (1, 3, 5)): tuple(int(b[i:i + 2], 16) for i in (1, 3, 5)) for a, b in gs['genjutsuMark']['recolor']['water'].items() if a.startswith('#')}
        row = gs['directions'].index('W'); kk = (t - HIT) % gs['frames']
        for l in ('fx', 'skin-fx'):
            pth = os.path.join(anim, 'genjutsuAfflicted', l + '.png')
            if not os.path.exists(pth): continue
            m = Image.open(pth).convert('RGBA').crop((kk * 64, row * 64, kk * 64 + 64, row * 64 + 64)); mp = m.load()
            for yy in range(64):
                for xx in range(64):
                    q = mp[xx, yy]
                    if q[3] and q[:3] in rc: mp[xx, yy] = rc[q[:3]] + (q[3],)
            c.alpha_composite(m, (X, 0))
    for pr in sa['projectile']['volley']:   # the note volley from the palm
        f0, nf = pr['frame'], pr['flyFrames']; hx, hy = hand('sirensLure', f0, 'E')
        sx, sy = xa + hx + 6, hy; ex, ey = 4 + GAP + 26, 24
        if f0 <= t < f0 + nf: u = (t - f0 + 1) / nf; stamp(c, pr['pattern'], sx + (ex - sx) * u, sy + (ey - sy) * u)
    frames.append(c.resize((CW * 4, 256), Image.NEAREST))
dur = [100] * HIT + [125] * 12 + [167] * 24 + [125] * 7
frames[0].save(out + '-candidate.gif', save_all=True, append_images=frames[1:], duration=dur, loop=0, disposal=2)
KEY = list(range(HIT - 1, HIT + 12)) + list(range(HIT + 12, HIT + 20, 2))
sheet = Image.new('RGBA', (CW * 4 * 2 + 16, 264 * ((len(KEY) + 1) // 2)), 'white')
for i, q in enumerate(KEY): sheet.paste(frames[q], ((i % 2) * (CW * 4 + 16), (i // 2) * 264))
sheet.save(out + '-E-candidate.png'); print('wrote', out, len(frames))
