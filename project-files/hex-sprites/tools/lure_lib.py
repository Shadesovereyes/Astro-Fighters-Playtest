"""Astro kit scene preview with root motion and an optional flown projectile (Libra Aero Palm, Feather Step).
usage: astro_scene.py anim A out [--gap G] [--target B HITFRAME] [--proj PATTERN FROMFRAME FLYFRAMES HITPATTERN] [--solo]
  caster A at the left facing E (root motion applied, so travel clips move across a wide cell);
  --target: the target stands in its guard at the right facing W and plays B once from HITFRAME;
  --proj: from FROMFRAME the NPAT pattern flies from the caster's near hand to the target chest over FLYFRAMES, then HITPATTERN pops there;
  --solo: no target (teleports / dashes)."""
import json, sys, os
from PIL import Image
sys.path.insert(0, os.environ.get('ASTRO_TOOLS', '/home/claude/astro-fighters-playtest/tools'))
import astro
a = sys.argv[1:]; anim, A, out = a[:3]; opt = a[3:]
def arg(k, n):
    return opt[opt.index(k) + 1: opt.index(k) + 1 + n] if k in opt else None
GAP = int((arg('--gap', 1) or [66])[0]); solo = '--solo' in opt; X0 = int((arg('--x0', 1) or [4])[0])   # --x0: the caster's start x (Slide Counter slides back)
tg = arg('--target', 2)
PR = [opt[i + 1:i + 6] for i, o in enumerate(opt) if o == '--proj']   # repeatable: PATTERN FROMFRAME FLYFRAMES HITPATTERN [hand|farhand|mouth]
LAY = ['far-arm', 'body', 'skin-fx', 'male-gi', 'fade-hair', 'brown-eyes', 'arms', 'arms-fx', 'fx']
CW = GAP + 84 if not solo else max(150, GAP + 70)
def spec(s): return json.load(open(os.path.join(anim, s + '.json')))
OUT = (arg('--outfit', 1) or [None])[0]   # caster outfit, e.g. male-lamellar,lamellar-shoulders,locs-tied,purple-eyes (clothing, shoulders, hair, eyes)
def outfit(lay):
    if not OUT: return lay
    o = OUT.split(','); cl, sh, hr, ey = (o + [None] * 4)[:4]
    out = []
    for l in lay:
        if l == 'male-gi': out += [cl]
        elif l == 'fade-hair': out += []
        elif l == 'brown-eyes': out += []
        elif l == 'arms-fx': out += [l] + ([sh] if sh else [])
        else: out += [l]
        if l == 'arms' and 'arms-fx' not in lay and sh: out += [sh]
        if l == 'arms-fx' or (l == 'arms' and 'arms-fx' not in lay): out += [hr or 'fade-hair', ey or 'brown-eyes']
    return [l for l in out if l]
def runtime_aura(state, k, d, lay, x, img):   # the testbed's runtime aura (Christopher 2026-11-03 19:28: auras follow the hair outline): grown from the composited silhouette of every drawn layer but fx
    au = spec(state).get('aura'); wd = au['widths'][k] if au and k < len(au['widths']) else 0
    if not wd: return
    from PIL import ImageFilter
    row = spec(state)['directions'].index(d); m = Image.new('L', (64, 64))
    for l in lay:
        p_ = os.path.join(anim, state, l + '.png')
        if l != 'fx' and os.path.exists(p_): m.paste(255, (0, 0), Image.open(p_).convert('RGBA').crop((k * 64, row * 64, k * 64 + 64, row * 64 + 64)).getchannel('A').point(lambda v: 255 if v else 0))
    out = Image.new('RGBA', (64, 64)); op = out.load(); prev = m
    for ring in range(wd):
        g_ = prev.filter(ImageFilter.MaxFilter(3)); gp, pp = g_.load(), prev.load(); c = au['colors'][0 if ring == 0 else 1]
        for yy in range(64):
            for xx in range(64):
                if gp[xx, yy] and not pp[xx, yy] and (ring < wd - 1 or (xx + yy + k) % 2 == 0): op[xx, yy] = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
        prev = g_
    img.alpha_composite(out, (x, 0))
def cell(state, k, d, x, img, lay=None, who=None):
    row = spec(state)['directions'].index(d); lay = lay or LAY
    if who == 'caster': lay = outfit(lay)
    if 'fx' in lay: runtime_aura(state, k, d, lay, x, img)
    op_ = (spec(state).get('opacity') or {}).get((arg('--opacity', 1) or ['none'])[0]) if who == 'caster' else None   # Shadow Step: stealth fade (fx = floor fx, kept visible)
    sh = spec(state).get('iceShell') if 'fx' in lay else None   # Frost Armor v1: the testbed's runtime ice shell, grown from the composited figure like the aura
    fig = Image.new('RGBA', (64, 64))
    for l in lay:
        p = os.path.join(anim, state, l + '.png')
        if os.path.exists(p):
            im_ = Image.open(p).convert('RGBA').crop((k * 64, row * 64, k * 64 + 64, row * 64 + 64))
            if op_ and l != 'fx' and k < len(op_): im_.putalpha(im_.getchannel('A').point(lambda v, m=op_[k]: round(v * m)))
            if sh and l == 'fx': ice_shell(sh, k, fig)
            fig.alpha_composite(im_)
    img.alpha_composite(fig, (x, 0))
def ice_shell(sh, k, fig):   # v2 rule text lives in the spec (extra.iceShell)
    wd = sh['widths'][min(k, len(sh['widths']) - 1)]; wa = sh['wash'][min(k, len(sh['wash']) - 1)]
    if not wd and not wa: return
    from PIL import ImageFilter
    hx = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)); C = [hx(c) for c in sh['colors']]
    m = fig.getchannel('A').point(lambda v: 255 if v else 0); fp = fig.load(); mp = m.load()
    for yy in range(64):
        for xx in range(64):
            q = fp[xx, yy]
            if not (q[3] and wa): continue
            col, a = C[1], wa / 255
            if (xx + yy) % 7 == 0: col, a = C[0], min(0.9, a * 1.8)        # facet lines: white glints running diagonally
            elif (xx - yy) % 11 in (0, 1): col, a = C[2], min(0.8, a * 1.3)  # the other facet direction, light water
            fp[xx, yy] = tuple(round(q[i] * (1 - a) + col[i] * a) for i in range(3)) + (q[3],)
    prev = m; outer = []
    for ring in range(wd):
        g_ = prev.filter(ImageFilter.MaxFilter(3)); gp, pp = g_.load(), prev.load(); c = C[1] if ring == 0 else C[2] if ring < wd - 1 else C[3]
        for yy in range(64):
            for xx in range(64):
                if gp[xx, yy] and not pp[xx, yy]:
                    fp[xx, yy] = (C[0] if ring == 0 and (xx * 5 + yy) % 6 == 0 else c) + (255,)
                    if ring == wd - 1: outer.append((xx, yy))
        prev = g_
    if wd >= sh.get('spikeFrom', 3):   # crystal spikes: on the outer edge every so often, 2-3 px pushed straight out (away from the figure), white tip
        gp = prev.load()
        for xx, yy in outer:
            if (xx * 7 + yy * 13) % 17: continue
            vx = sum(ex for ex in (-1, 0, 1) for ey in (-1, 0, 1) if 0 <= xx + ex < 64 and 0 <= yy + ey < 64 and not gp[xx + ex, yy + ey])
            vy = sum(ey for ex in (-1, 0, 1) for ey in (-1, 0, 1) if 0 <= xx + ex < 64 and 0 <= yy + ey < 64 and not gp[xx + ex, yy + ey])
            if not (vx or vy) or yy > 58: continue
            L = 3 if (xx + yy) % 2 else 2; n_ = max(abs(vx), abs(vy))
            for t in range(1, L + 1):
                X, Y = round(xx + vx / n_ * t), round(yy + vy / n_ * t)
                if 0 <= X < 64 and 0 <= Y < 64 and not mp[X, Y]: fp[X, Y] = (C[0] if t == L else C[2]) + (255,)
def shadow_double(sd, B, kb, img, X):   # Betrayal v2.1: the target's own silhouette (its own layers, no eyes, no fx) in the source pose, flat shadow, a knife in the near fist; the target faces W here
    src, sk, dx, al, kn = sd; row = spec(src)['directions'].index('W'); m = Image.new('L', (64, 64))
    for l in [l for l in LAY if l not in ('fx', 'skin-fx', 'arms-fx', 'brown-eyes')]:
        p_ = os.path.join(anim, src, l + '.png')
        if os.path.exists(p_): m.paste(255, (0, 0), Image.open(p_).convert('RGBA').crop((sk * 64, row * 64, sk * 64 + 64, row * 64 + 64)).getchannel('A').point(lambda v: 255 if v else 0))
    mp = m.load(); out = Image.new('RGBA', (64, 64)); op = out.load()
    tg = Image.new('RGBA', (64, 64)); cell(B, kb, 'W', 0, tg, LAY[:-1]); tp = tg.load()
    def put(x, y, c):
        X_ = x - dx   # facing W: along the facing is -x, so behind (dx < 0) is +x
        if 0 <= X_ < 64 and 0 <= y < 64 and not tp[X_, y][3]: op[X_, y] = c + (al,)
    for y in range(64):
        for x in range(64):
            if mp[x, y]:
                edge = any(not (0 <= x + ex < 64 and 0 <= y + ey < 64) or not mp[x + ex, y + ey] for ex, ey in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                put(x, y, (0x3a, 0x2f, 0x40) if edge else (0x12, 0x0d, 0x16))
    if kn:
        ap = Image.open(os.path.join(anim, src, 'arms.png')).convert('RGBA').load()
        arm = [(x, y) for y in range(64) for x in range(64) if ap[sk * 64 + x, row * 64 + y][3]]
        hx, hy = min(arm, key=lambda q: (q[0], -q[1]))
        for t in (1,): put(hx - t, hy, (0x3a, 0x2f, 0x40)); put(hx - t, hy - 1, (0x3a, 0x2f, 0x40)); put(hx - t, hy + 1, (0x3a, 0x2f, 0x40))
        for t in range(2, kn + 2):
            put(hx - t, hy, (255, 255, 255) if t >= kn else (0x3a, 0x2f, 0x40))
            if t < kn: put(hx - t, hy - 1, (255, 255, 255))
            if t < kn - 2: put(hx - t, hy + 1, (0x12, 0x0d, 0x16))
    img.alpha_composite(out, (X, 0))
def hand(state, k, d, layer='arms'):
    row = spec(state)['directions'].index(d); im = Image.open(os.path.join(anim, state, layer + '.png')).convert('RGBA').load()
    pts = [(x, y) for y in range(64) for x in range(64) if im[k * 64 + x, row * 64 + y][3]]
    return max(pts, key=lambda q: (q[0], -q[1])) if pts else (40, 24)
def stamp(img, name, cx, cy, alpha=255):
    pat = astro.NPAT[name]; h, w = len(pat), len(pat[0]); x0, y0 = round(cx - (w - 1) / 2), round(cy - (h - 1) / 2); px = img.load()
    for yy, row in enumerate(pat):
        for xx, ch in enumerate(row):
            if ch != '.' and 0 <= x0 + xx < img.size[0] and 0 <= y0 + yy < img.size[1]:
                c = tuple(int(astro.NPAL[ch][i:i + 2], 16) for i in (1, 3, 5)); X, Y = x0 + xx, y0 + yy
                if alpha >= 255: px[X, Y] = c + (255,); continue
                b = px[X, Y]; t = alpha / 255   # Bubble Prison v1: see-through fx blend over what is already drawn (as the testbed's canvas does)
                px[X, Y] = tuple(round(c[i] * t + b[i] * (1 - t)) for i in range(3)) + (max(b[3], alpha),)
GUARD = os.environ.get('SCENE_GUARD', 'guard')   # 2026-11-04: the plain boxing guard (hitReact frame 0 is the recoil pose, which read as the target reacting before the impact)
