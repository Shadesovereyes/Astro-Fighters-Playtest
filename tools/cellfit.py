"""Keep turned (lying / flying) fighters inside the 64 px frame cell (Christopher 2026-12-15, Yoko Wakare frame 3:
"clipping of the head ... strange cloth coloured rectangle near head").

A quarter-turned fighter is about 56 px long, so turned about the hip pivot (32, 44) with bodyRotation dx 0 the head (or
the feet) runs past column 0 / 63 and the renderer cuts it flat. The approved mountBottom/guardBottom/prone use dx 10.

Usage: python3 tools/cellfit.py STATE [--start N]      (run on a freshly emitted spec; it renders the state itself)
       python3 tools/cellfit.py STATE --check           (0 when no frame is cut)
Renders STATE, finds E-row frames with body/clothing/armour/arm pixels on column 0 or 63, and moves each such frame's
turned fighter inward by bodyRotation dx (4 px a pass, up to 5 passes), re-rendering until nothing is cut. The frame's
root step is compensated by the same amount and undone on the next frame, so on screen the fighter stays exactly where
it was; only the cut pixels come back. --start = the dx offset inherited from the clip this one opens from (a chain clip
that starts on the previous clip's last lying frame).
Big hair styles (afro, locs, top knot; long hair is checked) are left out of the test: lying, they overrun the cell in the approved
mountBottom/guardBottom/prone too (the cell is 64 px), so they cannot be the gate here."""
import json, sys, glob, subprocess, copy
import numpy as np
from PIL import Image

D = 'production/source/characters/anim/male/'
STEP, PASSES = 4, 5
SKIP = ('afro-hair', 'afro-puff', 'locs-', 'modern-topknot', 'fx', 'onion')


def cuts(state):
    a = None
    for p in glob.glob(D + state + '/*.png'):
        if any(s in p.rsplit('/', 1)[1] for s in SKIP): continue
        m = np.array(Image.open(p).convert('RGBA'))[:64, :, 3] > 0   # row 0 = E
        a = m if a is None else (a | m)
    return [(int(a[:, k * 64].sum()), int(a[:, k * 64 + 63].sum())) for k in range(a.shape[1] // 64)]


def apply(orig, delta, start):
    s = copy.deepcopy(orig); n = s['frames']
    br = s.setdefault('bodyRotation', {'rule': 'quarter turns only', 'pivot': [32, 44]})
    for key, dv in (('angle', 0), ('dx', 0), ('dy', 0), ('groundSnap', False)): br.setdefault(key, [dv] * n)
    rm = s['rootMotion']; prev = start
    for k in range(n):
        br['dx'][k] += delta[k]
        d = delta[k] - prev                     # what the dx change adds on screen relative to the frame before
        if d:
            rm['E'][k] = [rm['E'][k][0] - d, rm['E'][k][1]]
            rm['W'][k] = [rm['W'][k][0] + d, rm['W'][k][1]]
        prev = delta[k]
    s['cellFit'] = {'rule': 'turned frames moved inside the 64 px cell by bodyRotation dx; the root step compensates (tools/cellfit.py)', 'dx': delta, 'start': start}
    return s


def render(st):
    r = subprocess.run(['node', 'tools/character-posed.mjs', 'male', st], capture_output=True, text=True)
    if r.returncode: print(r.stdout[-500:], r.stderr[-500:]); raise SystemExit(2)


def main():
    st = sys.argv[1]
    if '--check' in sys.argv:
        bad = [k for k, (l, r) in enumerate(cuts(st)) if l or r]
        if bad: print(st, 'still cut on frames', bad)
        return 1 if bad else 0
    start = int(sys.argv[sys.argv.index('--start') + 1]) if '--start' in sys.argv else 0
    p = D + st + '.json'; orig = json.load(open(p)); orig.pop('cellFit', None); n = orig['frames']
    ang = (orig.get('bodyRotation') or {}).get('angle') or [0] * n
    delta = [0] * n
    if start and ang[0] % 180: delta[0] = start      # the chain clip opens on the lying frame it inherits
    changed = bool(start)
    if changed: json.dump(apply(orig, delta, start), open(p, 'w'), indent=2); render(st)
    done = set()
    for _ in range(PASSES):
        c = cuts(st); moved = False
        for k, (l, r) in enumerate(c):
            if k in done or not (l or r): continue
            if l and r: print(f'{st} frame {k}: cut on both sides ({l}/{r} px)'); done.add(k); continue
            want = delta[k] + (STEP if l else -STEP)
            if delta[k] and (want > 0) != (delta[k] > 0) and abs(delta[k]) <= STEP:
                done.add(k); continue      # it flipped sides from a small offset: keep it
            if delta[k] and abs(want) < abs(delta[k]):   # overshot to the other edge: half a step back, then stop
                delta[k] += (-STEP // 2) if delta[k] > 0 else STEP // 2; done.add(k); moved = True; continue
            delta[k] = want; moved = True
        if not moved: break
        changed = True
        json.dump(apply(orig, delta, start), open(p, 'w'), indent=2); render(st)
    left = [k for k, (l, r) in enumerate(cuts(st)) if l or r]
    print(st, 'dx', delta, 'end offset', delta[-1], ('still cut ' + str(left)) if left else 'fits')
    return 0 if changed else 1


if __name__ == '__main__':
    sys.exit(main())
