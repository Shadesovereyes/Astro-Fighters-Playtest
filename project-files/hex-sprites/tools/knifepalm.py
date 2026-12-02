import json, copy, os
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
L = lambda n: json.load(open(D + n + '.json'))
band = lambda a, e: {'construction': 'band', 'angle': a, 'elbow': {'at': 8, 'angle': e}}
CAND = 'E/W candidate 2026-10-16 ({}), awaiting user approval; S/N to author'
P = json.loads(os.environ.get('CSP', '{}'))

def ev(n, active, move, hitbox, dmg):
    def row(hb):
        return [dict(frame=k, type='active', move=move, hitbox=hb, damage=dmg) if k in active else dict(frame=k, type='startup' if k < min(active) else 'recovery') for k in range(n)]
    x, y, w, h = hitbox
    return {'rule': 'per-frame gameplay data per facing (W mirrors E: x -> 64 - x - w) (provisional)', 'E': row([x, y, w, h]), 'W': row([64 - x - w, y, w, h])}

def make(base, state, partner, near, bob, lean, status, intent, nxt, expr=None, events=None):
    s = copy.deepcopy(L(base)); n = len(near)
    s['state'] = state; s['frames'] = n; s['status'] = CAND.format(status); s['intent'] = intent
    s['arms']['near'] = near
    s['legs']['near'] = [s['legs']['near'][0]] * n; s['legs']['far'] = [s['legs']['far'][0]] * n
    if 'far' in s['arms'] and isinstance(s['arms']['far'], list): s['arms']['far'] = (s['arms']['far'] * n)[:n] if len(s['arms']['far']) != n else s['arms']['far']
    s['bob']['dy'], s['bob']['head'], s['bob']['arms'] = bob
    s['clothing']['sash']['sway']['E'] = [-1] * n
    s['lean']['dx']['pelvis'], s['lean']['dx']['head'] = lean
    s['rootMotion'] = {'rule': 'in place (the pair keeps its spacing)', 'E': [[0, 0]] * n, 'W': [[0, 0]] * n}
    s['clips'] = {'rule': f'plays from {nxt} and returns to it; the partner plays {partner} on the same frames', state: {'frames': list(range(n)), 'fps': 12, 'next': nxt}}
    s['pair']['partner'] = partner
    if expr is not None: s['expressions']['frames'] = {'E': expr}
    if events: s['events'] = events
    elif 'events' in s: s.pop('events')
    s.pop('approved', None)
    json.dump(s, open(D + state + '.json', 'w'), indent=2); open(D + state + '.json', 'a').write('\n')

G = band(-82, -118)          # holder near hand on the neck (clinchHold)
HG = band(-62, -100)         # held near hand on the holder's chest (clinchHeld)
CH = band(-30, 215)          # holder chamber, fist by the chin (approved Body Shot frame 1)
JB = band(*P.get('jab', (-84, -88)))
HK1, HK2 = band(100, -70), band(*P.get('hook', (-95, -152)))


# ---------------- clinch knife stab (Viper Strike / Rusty Shiv), holder: tanto in the near hand, two short stabs into the body ----------------
KCH, KST = band(-15, 200), band(-70, -78)
make('clinchUppercut', 'clinchKnife', 'clinchKnifeHit',
     [G, band(-30, 210), KCH, KST, KST, KCH, KST, band(-40, -120), G],
     ([1] * 9, [1, 1, 1, 2, 2, 1, 2, 1, 1], [2, 2, 3, 3, 3, 3, 3, 2, 2]),
     ([1, 1, 1, 2, 2, 1, 2, 1, 1], [4, 4, 3, 6, 6, 4, 6, 5, 4]),
     'Viper Strike (knife) in the clinch, paired with clinchKnifeHit',
     'Knife stab from the clinch hold (grapple ruling 2026-10-16: kept in the clinch): the far hand keeps the collar tie; the near hand drops from the neck to the hip with the tanto, then drives it twice into the held fighter\'s body under the arms and returns to the neck.',
     'clinchHold', events=ev(9, [3, 6], 'clinchKnife', [36, 30, 12, 10], 'medium'))
make('clinchUppercutHit', 'clinchKnifeHit', 'clinchKnife',
     [HG] * 9,
     ([2, 2, 2, 3, 3, 2, 3, 2, 2], [4, 4, 4, 6, 6, 5, 6, 5, 4], [2, 2, 2, 3, 3, 2, 3, 2, 2]),
     ([0, 0, 0, 0, 0, 0, 0, 0, 0], [5, 5, 5, 6, 6, 5, 6, 5, 5]),
     'held side of the clinch knife stab, paired with clinchKnife',
     "The held fighter's side of the clinch knife stab: hands stay on the holder's chest; the body folds a pixel around each stab, the hips flinch back and the head sinks with pain eyes.",
     'clinchHeld', expr=[None, None, None, 'pain', 'pain', 'squint', 'pain', 'squint', None])
HKCH, HKST = band(-20, 195), band(-60, -55)
make('clinchHeldUppercut', 'clinchHeldKnife', 'clinchHoldKnifeHit',
     [HG, band(-35, 205), HKCH, HKST, HKST, HKCH, HKST, band(-50, -90), HG],
     ([2] * 9, [4, 4, 4, 3, 3, 4, 3, 4, 4], [2, 2, 3, 2, 2, 3, 2, 2, 2]),
     ([0, 0, 0, 1, 1, 0, 1, 0, 0], [5, 5, 5, 5, 5, 5, 5, 5, 5]),
     'Viper Strike (knife) from the held side of the clinch, paired with clinchHoldKnifeHit',
     'Knife stab while Grappled: bent under the collar tie, the held fighter keeps the far hand on the holder\'s chest, drops the near hand to the hip with the tanto and drives it twice up into the holder\'s ribs.',
     'clinchHeld', events=ev(9, [3, 6], 'clinchHeldKnife', [20, 26, 12, 10], 'medium'))
make('clinchHoldHit', 'clinchHoldKnifeHit', 'clinchHeldKnife',
     [G, G, G, band(-78, -112), band(-78, -112), G, band(-78, -112), G, G],
     ([1, 1, 1, 2, 2, 1, 2, 1, 1], [1, 1, 1, 3, 3, 2, 3, 2, 1], [2] * 9),
     ([1, 1, 1, 0, 0, 1, 0, 1, 1], [4, 4, 4, 5, 5, 4, 5, 4, 4]),
     'holder side of the held knife stab, paired with clinchHeldKnife',
     "The holder's side of the held knife stab: the body folds over each stab with pain eyes; the collar tie holds.",
     'clinchHold', expr=[None, None, None, 'pain', 'pain', 'squint', 'pain', 'squint', None])

# ---------------- clinch Sumo Palm, holder: a heavy straight thrust of the heel of the hand into the face, shoving the head back ----------------
PCH, PST = band(-60, 215), band(-92, -92)
make('clinchUppercut', 'clinchPalm', 'clinchPalmHit',
     [G, band(-70, 230), PCH, PST, PST, PST, band(-85, -110), G],
     ([1, 1, 1, 2, 2, 2, 1, 1], [1, 1, 1, 2, 2, 2, 1, 1], [2, 2, 2, 3, 3, 3, 2, 2]),
     ([1, 0, 0, 3, 3, 2, 1, 1], [4, 2, 1, 8, 8, 7, 5, 4]),
     'Sumo Palm in the clinch, paired with clinchPalmHit',
     'Sumo Palm from the clinch hold (grapple ruling 2026-10-16: kept in the clinch): the far hand keeps the collar tie; the near hand pulls back to the shoulder, then the whole body drives a straight thrust of the heel of the hand into the held fighter\'s face, shoving the head up and back, and the hand returns to the neck. The rig has no open-hand shape yet, so the hand reads as a fist.',
     'clinchHold', events=ev(8, [3], 'clinchPalm', [38, 12, 12, 12], 'heavy'))
make('clinchUppercutHit', 'clinchPalmHit', 'clinchPalm',
     [HG, HG, HG, band(-50, -90), band(-48, -88), band(-55, -95), HG, HG],
     ([2, 2, 2, 1, 1, 1, 2, 2], [4, 4, 4, 0, -1, 1, 3, 4], [2, 2, 2, 2, 2, 2, 2, 2]),
     ([0, 0, 0, 0, 1, 1, 0, 0], [5, 5, 5, 0, -1, 2, 4, 5]),
     'held side of the clinch Sumo Palm, paired with clinchPalm',
     "The held fighter's side of the Sumo Palm: the head is shoved up and back hard with pain eyes, the body rocks back a pixel, then is pulled down into the held posture again.",
     'clinchHeld', expr=[None, None, 'squint', 'pain', 'pain', 'squint', None, None])
HPCH, HPST = band(-50, 210), band(-118, -118)
make('clinchHeldUppercut', 'clinchHeldPalm', 'clinchHoldPalmHit',
     [HG, band(-55, 220), HPCH, HPST, HPST, HPST, band(-80, -110), HG],
     ([2, 2, 3, 1, 1, 1, 2, 2], [4, 4, 5, 2, 2, 2, 3, 4], [2, 2, 3, 1, 1, 1, 2, 2]),
     ([0, 0, 0, 1, 1, 1, 0, 0], [5, 5, 4, 5, 5, 5, 5, 5]),
     'Sumo Palm from the held side of the clinch, paired with clinchHoldPalmHit',
     'Sumo Palm while Grappled: the held fighter sinks, then drives up off the legs with a straight thrust of the heel of the hand under the holder\'s chin, shoving the head back; the far hand stays on the chest.',
     'clinchHeld', events=ev(8, [3], 'clinchHeldPalm', [18, 4, 12, 12], 'heavy'))
make('clinchHoldHit', 'clinchHoldPalmHit', 'clinchHeldPalm',
     [G, G, G, band(-70, -100), band(-68, -98), band(-74, -106), G, G],
     ([1] * 8, [1, 1, 1, -1, -1, 0, 0, 1], [2] * 8),
     ([1, 1, 1, 0, 0, 0, 1, 1], [4, 4, 4, -1, -2, 1, 3, 4]),
     'holder side of the held Sumo Palm, paired with clinchHeldPalm',
     "The holder's side of the held Sumo Palm: the chin is shoved up and the head driven back with pain eyes, then leans in again; the collar tie holds.",
     'clinchHold', expr=[None, None, None, 'pain', 'pain', 'squint', None, None])
print('ok')

# approved by Christopher 2026-10-16 (playtest 875e1c9): re-runs keep the approval (run knifegrip.py after rendering, as before)
import re
for _n in ['clinchKnife', 'clinchKnifeHit', 'clinchHeldKnife', 'clinchHoldKnifeHit', 'clinchPalm', 'clinchPalmHit', 'clinchHeldPalm', 'clinchHoldPalmHit']:
    _s = L(_n); _s['status'] = re.sub(r'^E/W candidate 2026-10-16 \((.*)\), awaiting user approval', r'E/W approved by user 2026-10-16 (\1)', _s['status'])
    json.dump(_s, open(D + _n + '.json', 'w'), indent=2); open(D + _n + '.json', 'a').write('\n')
