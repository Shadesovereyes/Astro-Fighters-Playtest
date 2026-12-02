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

# ---------------- clinch jab (holder): two short jabs with the near hand into the lowered face ----------------
make('clinchUppercut', 'clinchJab', 'clinchJabHit',
     [G, CH, JB, JB, CH, JB, band(-60, -140), G],
     ([1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 0, 1, 1, 0, 1, 1], [2, 1, 1, 1, 1, 1, 2, 2]),
     ([1, 1, 2, 1, 1, 2, 1, 1], [4, 4, 6, 5, 4, 6, 5, 4]),
     'Jab-Cross in the clinch, paired with clinchJabHit',
     'Jab-Cross thrown from the clinch hold (grapple ruling 2026-10-16: legal while Grappling): the far hand keeps the collar tie; the near hand lets go of the neck, chambers by the chin and snaps two short straight punches into the held fighter\'s lowered face, then returns to the neck.',
     'clinchHold', events=ev(8, [2, 5], 'clinchJab', [38, 12, 10, 10], 'light'))
make('clinchUppercutHit', 'clinchJabHit', 'clinchJab',
     [HG] * 8,
     ([2] * 8, [4, 4, 2, 3, 4, 2, 3, 4], [2] * 8),
     ([0, 0, 0, 0, 0, 0, 0, 0], [5, 5, 2, 3, 5, 2, 3, 5]),
     'held side of the clinch jab, paired with clinchJab',
     "The held fighter's side of the clinch jab: hands stay on the holder's chest (ruling 2026-10-14); the lowered head snaps back on each jab with pain eyes and is pulled forward again.",
     'clinchHeld', expr=[None, None, 'pain', 'squint', None, 'pain', 'squint', None])

# ---------------- clinch hook (holder): one short looping hook to the side of the head ----------------
make('clinchUppercut', 'clinchHook', 'clinchHookHit',
     [G, HK1, band(10, -100), HK2, HK2, band(-60, -150), band(-70, -130), G],
     ([1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 0, 0, 1, 1, 1], [2, 2, 1, 1, 1, 2, 2, 2]),
     ([1, 0, 1, 2, 2, 1, 1, 1], [4, 2, 3, 7, 7, 5, 4, 4]),
     'Haymaker in the clinch (short hook), paired with clinchHookHit',
     'Haymaker thrown from the clinch hold as a short hook (grapple ruling 2026-10-16: legal while Grappling): the far hand keeps the collar tie; the shoulders turn away as the near hand draws back past the ear, then whip round so the bent arm lands on the side of the held fighter\'s head, and the hand returns to the neck.',
     'clinchHold', events=ev(8, [3], 'clinchHook', [36, 10, 12, 12], 'medium'))
make('clinchUppercutHit', 'clinchHookHit', 'clinchHook',
     [HG] * 8,
     ([2] * 8, [4, 4, 4, 2, 2, 3, 4, 4], [2] * 8),
     ([0, 0, 0, 1, 1, 0, 0, 0], [5, 5, 5, 1, 0, 3, 4, 5]),
     'held side of the clinch hook, paired with clinchHook',
     "The held fighter's side of the clinch hook: hands stay on the holder's chest; the head is knocked back and sideways by the hook with pain eyes, then pulled forward again.",
     'clinchHeld', expr=[None, None, None, 'pain', 'pain', 'squint', None, None])

# ---------------- held jab / hook: the held fighter strikes up at the holder's chin ----------------
HCH = band(-40, 210)
HJB = band(*P.get('hjab', (-112, -116)))
make('clinchHeldUppercut', 'clinchHeldJab', 'clinchHoldJabHit',
     [HG, HCH, HJB, HJB, HCH, HJB, band(-66, -120), HG],
     ([2] * 8, [4, 4, 3, 3, 4, 3, 4, 4], [2, 2, 1, 1, 2, 1, 2, 2]),
     ([0, 0, 1, 1, 0, 1, 0, 0], [5, 5, 4, 4, 5, 4, 5, 5]),
     'Jab-Cross from the held side of the clinch, paired with clinchHoldJabHit',
     'Jab-Cross thrown while Grappled (grapple ruling 2026-10-16: legal while held): bent under the collar tie, the held fighter keeps the far hand on the holder\'s chest and fires two short punches up into the holder\'s chin with the near hand.',
     'clinchHeld', events=ev(8, [2, 5], 'clinchHeldJab', [18, 8, 10, 10], 'light'))
make('clinchHoldHit', 'clinchHoldJabHit', 'clinchHeldJab',
     [G, G, band(-76, -110), G, G, band(-76, -110), G, G],
     ([1] * 8, [1, 1, 0, 1, 1, 0, 1, 1], [2] * 8),
     ([1, 1, 2, 1, 1, 2, 1, 1], [4, 4, 1, 3, 4, 1, 3, 4]),
     'holder side of the held jab, paired with clinchHeldJab',
     "The holder's side of the held jab: the chin snaps up and back on each punch with pain eyes, the collar tie holds.",
     'clinchHold', expr=[None, None, 'pain', 'squint', None, 'pain', 'squint', None])
make('clinchHeldUppercut', 'clinchHeldHook', 'clinchHoldHookHit',
     [HG, band(30, -140), band(-80, -160), band(*P.get('hhook', (-100, -140))), band(*P.get('hhook', (-100, -140))), band(-70, -130), band(-66, -120), HG],
     ([2] * 8, [4, 5, 4, 3, 3, 4, 4, 4], [2, 3, 2, 1, 1, 2, 2, 2]),
     ([0, 0, 0, 1, 1, 0, 0, 0], [5, 6, 5, 3, 3, 4, 5, 5]),
     'Haymaker from the held side of the clinch (short hook), paired with clinchHoldHookHit',
     'Haymaker thrown while Grappled as a short hook: the held fighter draws the near hand back, then whips the bent arm round and up into the side of the holder\'s jaw, then returns the hand to the chest.',
     'clinchHeld', events=ev(8, [3], 'clinchHeldHook', [18, 6, 12, 12], 'medium'))
make('clinchHoldHit', 'clinchHoldHookHit', 'clinchHeldHook',
     [G, G, G, band(-70, -100), band(-72, -104), band(-78, -112), G, G],
     ([1] * 8, [1, 1, 1, 0, 0, 1, 1, 1], [2, 2, 2, 1, 1, 2, 2, 2]),
     ([1, 1, 1, 2, 2, 1, 1, 1], [4, 4, 4, 0, -1, 2, 4, 4]),
     'holder side of the held hook, paired with clinchHeldHook',
     "The holder's side of the held hook: the head is knocked back by the hook with pain eyes, then leans in again; the collar tie holds.",
     'clinchHold', expr=[None, None, None, 'pain', 'pain', 'squint', None, None])
print('ok')
