"""S/N (front/back) views for older approved standing strikes whose E/W sheets were finished by later passes (smear
in-betweens, held impacts) that no generator replays (Christopher 2026-12-11: S/N for approved standing strikes).

The committed spec (E/W, as approved) gets the frontal views (boxing_sn.sn: base guard front/back + per-frame overrides)
and is rendered as a temp state zzSN<state> (outline, gloves). Its S and N rows are then stretched to the finished
sheet's columns by replaying animation.json's records: smearFrames (an inserted column copies the frame before it) and
impactHolds (the held column copies the impact frame). Every layer sheet of the state becomes S, E, N, W with the E/W
rows untouched; animation.json gets the 4-row layout and S/N root motion (y only, as E: jumps lift the body).
Run: python3 tools/late_sn.py <state> ... ; preview with /tmp/bx/sn_prev.py"""
import sys, os, json, shutil, subprocess, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import boxing_sn as B, strikes_sn, stances
from boxing_sn import L_BACK, R_BACK, R_HOOK, R_HOOKTHRU, REAR, REARBIG, LEAD
ROOT = B.R_; D = B.D
SN = {
 'hook': {1: dict(R=(55, 200, 0.95, 'up'), tw=(0, -1, -1)), 2: dict(R=R_HOOK, tw=REARBIG), 3: dict(R=R_HOOKTHRU, tw=REARBIG), 4: dict(R=R_BACK, tw=(1, 1, 1))},
 'cheapShot': {1: dict(R=(20, 170, 1, 'up'), tw=(0, -1, 0)), 2: dict(R=(30, 20, 1, 'up'), tw=(0, -1, -1)), 3: dict(R=(25, 10, 1, 'up'), tw=(0, -1, -1)),   # sinks low, rear hand dropped
               4: dict(R=(-25, None, 0.7, 'front'), pdx={'R': 1}, tw=REAR), 5: dict(R=(-25, None, 0.7, 'front'), pdx={'R': 1}, tw=REAR), 6: dict(R=R_BACK)},   # fist driven up and in at the viewer's groin
 'feintJab': {1: dict(L=(-25, 175, 0.95, 'up'), tw=(0, -1, 0)), 2: dict(L=(70, None, 0.5, 'front'), tw=(-1, -1, 0)), 3: dict(L=(70, None, 0.5, 'front'), tw=(-1, -1, 0)), 4: dict(L=L_BACK)},   # half a jab, never committed
 'kidneyShot': {1: dict(L=(75, None, 0.45, 'front'), tw=(-1, -1, 0)), 2: dict(R=(35, 20, 1, 'up'), L=(-40, 175, 1, 'up'), tw=(0, -1, -1)), 3: dict(R=(60, -20, 0.95, 'up'), L=(-40, 175, 1, 'up'), tw=(1, 1, 0)),
                4: dict(R=(70, -45, 0.85, 'up'), L=(-40, 175, 1, 'up'), tw=REARBIG), 5: dict(R=(70, -45, 0.85, 'up'), L=(-40, 175, 1, 'up'), tw=REARBIG), 6: dict(R=(40, -60, 1, 'up')), 7: dict(R=R_BACK, L=L_BACK)},
}
TUCK = dict(R=(15, 195, 1, 'up'), L=(-15, 165, 1, 'up'))                       # forearms tight in front of the face, shoulder down
PUMP_R = dict(R=(35, 160, 1, 'up'), L=(-10, 170, 1, 'up')); PUMP_L = dict(R=(10, 190, 1, 'up'), L=(-35, 200, 1, 'up'))   # running arms
SN['shoulderCharge'] = {**{k: dict(TUCK, tw=(-1, -2, -1)) for k in (1, 2, 3, 4)}, 5: dict(PUMP_R, lift=('R', 47), tw=(-2, -3, -1)), 6: dict(PUMP_L, lift=('L', 47), tw=(-2, -3, -1)),
                        7: dict(R=(-30, None, 0.5, 'up'), L=(-15, 165, 1, 'up'), tw=(-3, -4, -2)), 8: dict(R=(-30, None, 0.5, 'up'), L=(-15, 165, 1, 'up'), tw=(-3, -4, -2)),   # shoulder driven in, near arm tucked under
                        **{k: dict(TUCK, tw=(-1, -2, -1)) for k in (9, 10, 11)}, 12: dict(TUCK)}
REACH = dict(R=(-30, None, 0.55, 'front'), L=(30, None, 0.55, 'front'))         # both hands driving forward at the viewer, head down
SN['bullRush'] = {1: dict(TUCK), 2: dict(R=(20, 30, 1, 'up'), L=(-20, -30, 1, 'up')), 3: dict(R=(20, 30, 1, 'up'), L=(-20, -30, 1, 'up')),
                  **{k: dict(REACH, lift=(('R', 'L')[k % 2], 47)) for k in range(4, 10)}, 10: dict(TUCK), 11: dict(TUCK)}
OPEN = {'bullRush'}
NO_SPLASH = {'feintJab'}   # a feint never lands

def build(state):
    T = 'zzSN' + state
    spec = json.loads(subprocess.check_output(['git', '-C', ROOT, 'show', os.environ.get('LATE_BASE', 'HEAD') + ':' + os.path.relpath(D + state + '.json', ROOT)]))
    assert 'frontal' not in spec, state + ' already has S/N'
    spec['state'] = T
    json.dump(spec, open(D + T + '.json', 'w'), indent=1)
    B.sn(T, SN[state])
    if state in OPEN:
        s2 = json.load(open(D + T + '.json')); s2['arms']['band']['fistFront'] = {'use': 'open hand seen from the front, palm toward the viewer (S view)', 'anchor': [2, 4], 'rows': ['mLmL.', 'LLLLm', 'LLLLm', 'mLLLs', '.sDs.']}
        json.dump(s2, open(D + T + '.json', 'w'), indent=1)
    r = subprocess.run(['node', 'tools/character-posed.mjs', 'male', T], cwd=ROOT, capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr[-600:])
    subprocess.run(['python3', 'tools/stances.py', '--outline', T], cwd=ROOT, capture_output=True)
    sys.path.insert(0, ROOT + 'tools/fight-gear')
    from pathlib import Path
    import hand_masks, glove_states, close_seams
    hand_masks.run(T); glove_states.run(Path(D) / T); close_seams.run(Path(D) / T)
    import foreshorten; foreshorten.run(T, table=SN[state])   # v2: gloves grow toward the viewer on straights
    return T

def splash(state, T):
    """impact stars on row S at the striking hand, from the clip's anchored table when it has one (else none)"""
    from PIL import Image
    import astro, standins, boxing_sheet   # noqa: register clips
    if state in NO_SPLASH: return
    rec = astro.CLIPS.get(state); spec = json.load(open(D + T + '.json')); d = D + T + '/'
    if rec and rec[6].get('anchored'): table = rec[6]['anchored']
    else:   # no anchored record: a star on the spec's active frame and a small one after, at the striking hand (or the chest for a body charge)
        k = next(e['frame'] for e in spec['events']['E'] if e.get('type') == 'active'); o = SN[state].get(k, {})
        an = 'hand' if 'R' in o and o['R'] not in (R_BACK,) else 'farhand' if 'L' in o else 'chest'
        table = {k: [('star6', an, 0, -1)], k + 1: [('star3', an, 0, -2)]}
    lays = [Image.open(d + n).convert('RGBA') for n in ('body.png', 'arms.png') if os.path.exists(d + n)]
    out = Image.new('RGBA', lays[0].size); hexc = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
    for k, items in table.items():
        for name, an, dx, dy, *_ in items:
            if an not in ('hand', 'farhand', 'chest'): continue
            pat = astro.NPAT[name]; h, w = len(pat), len(pat[0])
            if an == 'chest':
                top = min(y for y in range(64) for x in range(64) if lays[0].getpixel((k * 64 + x, y))[3]); hx, hy = 32, top + 16
            else:
                hx, hy = B.hand(spec, 'S', k, 'L' if an == 'farhand' else 'R', lays[1:] + lays[:1]); hy += min(dy, 0)
            for yy, line in enumerate(pat):
                for xx, ch in enumerate(line):
                    X, Y = hx - (w - 1) // 2 + xx, hy - (h - 1) // 2 + yy
                    if ch != '.' and 0 <= X < 64 and 0 <= Y < 64: out.putpixel((k * 64 + X, Y), hexc(astro.NPAL[ch]))
    out.save(d + 'fx.png')

def columns(anim, F0):
    """the finished sheet's columns as indices into the spec frames: smear inserts copy the frame before, holds the impact"""
    cols = list(range(F0))
    for sf in sorted(anim.get('smearFrames') or [], key=lambda r: r['frame']): cols.insert(sf['frame'], cols[sf['frame'] - 1])
    for ih in sorted(anim.get('impactHolds') or [], key=lambda r: r['held']): cols.insert(ih['held'], cols[ih['frame']])
    assert len(cols) == anim['frames'], (len(cols), anim['frames'])
    return cols

def merge(state, T):
    from PIL import Image
    d, t = D + state + '/', D + T + '/'
    anim = json.load(open(d + 'animation.json')); tan = json.load(open(t + 'animation.json'))
    assert anim['sheetLayout']['rows'] == ['E', 'W']
    F0 = json.load(open(D + T + '.json'))['frames']; cols = columns(anim, F0); W = 64 * len(cols)
    tr = tan['sheetLayout']['rows']; files = sorted(set(list(anim['layers'].values()) + ['fx.png']))
    for f in files:
        if not os.path.exists(d + f): continue
        old = Image.open(d + f).convert('RGBA'); new = Image.new('RGBA', (W, 256))
        new.paste(old.crop((0, 0, W, 64)), (0, 64)); new.paste(old.crop((0, 64, W, 128)), (0, 192))
        if os.path.exists(t + f):
            tim = Image.open(t + f).convert('RGBA')
            for dn, row in (('S', 0), ('N', 2)):
                if tim.height < 64 * len(tr) and f != 'fx.png': continue
                src = tr.index(dn) if f != 'fx.png' else row
                if f == 'fx.png' and dn == 'N': continue
                for c, k in enumerate(cols): new.paste(tim.crop((k * 64, src * 64, k * 64 + 64, src * 64 + 64)), (c * 64, row * 64))
        new.save(d + f)
    for n, f in tan['layers'].items():   # layers the temp render has that the state lacks (none expected)
        if n not in anim['layers']: print(state, 'temp-only layer skipped', n)
    anim['sheetLayout']['rows'] = ['S', 'E', 'N', 'W']
    ey = [y for _, y in anim['rootMotion']['E']]
    for dn in ('S', 'N'): anim['rootMotion'][dn] = [[0, y] for y in ey]
    anim['status'] = anim['status'].replace('S/N to author', 'S/N CANDIDATE 2026-12-14 (v2, tools/late_sn.py)')
    json.dump(anim, open(d + 'animation.json', 'w'), indent=2)
    spec = json.load(open(D + state + '.json')); ts = json.load(open(D + T + '.json'))
    spec['frontal'] = ts['frontal']; spec['directions'] = ['S', 'E', 'N', 'W']; spec['snColumns'] = {'rule': 'S/N rows stretched to the finished columns (late_sn.py)', 'cols': cols}
    for k in ('legs', 'arms'):
        spec[k] = ts[k]   # frontal leg poses / fist shapes the S/N views use; E/W entries unchanged
    spec['status'] = spec['status'].replace('S/N to author', 'S/N CANDIDATE 2026-12-14 (v2)')
    json.dump(spec, open(D + state + '.json', 'w'), indent=1)
    shutil.rmtree(t, ignore_errors=True); os.remove(D + T + '.json')
    for p in os.listdir(ROOT + '.git/fight-gear-hand-masks') if os.path.isdir(ROOT + '.git/fight-gear-hand-masks') else []:
        if p.startswith(T): os.remove(ROOT + '.git/fight-gear-hand-masks/' + p)
    print(state, 'S/N merged', len(cols), 'columns from', F0, 'frames')

if __name__ == '__main__':
    for s in sys.argv[1:]:
        T = build(s); splash(s, T); merge(s, T)
