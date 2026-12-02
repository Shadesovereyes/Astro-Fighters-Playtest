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


# ---------------- clinch chop (Judo Chop, Hammer Fist), holder: the near hand rises high and chops down onto the back of the lowered neck ----------------
UP1, UP2 = band(-150, 150), band(-165, 135)
DN1, DN2 = band(-110, -40), band(-95, -20)
make('clinchUppercut', 'clinchChop', 'clinchChopHit',
     [G, band(-120, -170), UP1, UP2, DN1, DN2, DN2, band(-90, -110), G],
     ([1] * 9, [1, 1, 0, 0, 1, 2, 2, 1, 1], [2, 1, 0, 0, 2, 3, 3, 2, 2]),
     ([1, 1, 1, 1, 2, 2, 2, 1, 1], [4, 3, 2, 2, 6, 7, 7, 5, 4]),
     'Judo Chop / Hammer Fist in the clinch, paired with clinchChopHit',
     'Judo Chop or Hammer Fist from the clinch hold (grapple ruling 2026-10-16: legal while Grappling): the far hand keeps the collar tie; the near hand lets go of the neck, rises high above the head and chops straight down onto the back of the held fighter\'s lowered neck, then returns to the neck.',
     'clinchHold', events=ev(9, [5], 'clinchChop', [36, 18, 12, 10], 'medium'))
make('clinchUppercutHit', 'clinchChopHit', 'clinchChop',
     [HG] * 9,
     ([2] * 9, [4, 4, 4, 4, 5, 7, 7, 5, 4], [2] * 9),
     ([0] * 9, [5, 5, 5, 5, 6, 6, 6, 6, 5]),
     'held side of the clinch chop, paired with clinchChop',
     "The held fighter's side of the clinch chop: hands stay on the holder's chest (ruling 2026-10-14); the lowered head is driven further down by the chop with pain eyes, then comes back up to the held posture.",
     'clinchHeld', expr=[None, None, None, None, 'squint', 'pain', 'pain', 'squint', None])
# ---------------- held chop: the held fighter chops down onto the holder's collarbone ----------------
make('clinchHeldUppercut', 'clinchHeldChop', 'clinchHoldChopHit',
     [HG, band(-130, -180), band(-160, 140), band(-170, 130), band(-125, -60), band(-115, -45), band(-115, -45), band(-80, -110), HG],
     ([2] * 9, [4, 4, 3, 3, 4, 5, 5, 4, 4], [2, 2, 1, 1, 2, 3, 3, 2, 2]),
     ([0, 0, 0, 0, 1, 1, 1, 0, 0], [5, 5, 4, 4, 6, 6, 6, 5, 5]),
     'Judo Chop / Hammer Fist from the held side of the clinch, paired with clinchHoldChopHit',
     'Judo Chop or Hammer Fist while Grappled: bent under the collar tie, the held fighter keeps the far hand on the holder\'s chest, raises the near hand high and chops down onto the holder\'s collarbone, then returns the hand to the chest.',
     'clinchHeld', events=ev(9, [5], 'clinchHeldChop', [20, 14, 10, 10], 'medium'))
make('clinchHoldHit', 'clinchHoldChopHit', 'clinchHeldChop',
     [G, G, G, G, band(-78, -112), band(-72, -106), band(-72, -106), band(-78, -114), G],
     ([1] * 9, [1, 1, 1, 1, 2, 3, 3, 2, 1], [2, 2, 2, 2, 3, 3, 3, 2, 2]),
     ([1] * 9, [4, 4, 4, 4, 3, 2, 2, 3, 4]),
     'holder side of the held chop, paired with clinchHeldChop',
     "The holder's side of the held chop: the shoulder sinks under the chop and the head dips with pain eyes; the collar tie holds.",
     'clinchHold', expr=[None, None, None, None, 'squint', 'pain', 'pain', 'squint', None])

# ---------------- clinch headbutt (Iron Mountain headbutt), holder: pulls the head down into a short forward headbutt ----------------
make('clinchUppercut', 'clinchHeadbutt', 'clinchHeadbuttHit',
     [G, band(-75, -110), band(-70, -100), band(-62, -92), band(-62, -92), band(-72, -108), G, G],
     ([1, 0, 0, 2, 2, 1, 1, 1], [1, -1, -1, 3, 3, 2, 1, 1], [2, 1, 1, 3, 3, 2, 2, 2]),
     ([1, 0, 0, 2, 2, 1, 1, 1], [4, 1, 0, 9, 9, 6, 4, 4]),
     'Headbutt in the clinch, paired with clinchHeadbuttHit',
     'Headbutt from the clinch hold (grapple ruling 2026-10-16: kept in the clinch): both hands keep the collar tie and yank the held fighter\'s head in as the holder draws the head back and snaps it forward and down into the held fighter\'s forehead, then settles back.',
     'clinchHold', events=ev(8, [3], 'clinchHeadbutt', [36, 12, 12, 10], 'medium'))
make('clinchUppercutHit', 'clinchHeadbuttHit', 'clinchHeadbutt',
     [HG] * 8,
     ([2] * 8, [4, 3, 3, 2, 2, 3, 4, 4], [2] * 8),
     ([0, 1, 1, 0, 0, 0, 0, 0], [5, 6, 6, 2, 1, 3, 4, 5]),
     'held side of the clinch headbutt, paired with clinchHeadbutt',
     "The held fighter's side of the clinch headbutt: hands stay on the holder's chest; the head is yanked in, then snaps back from the headbutt with pain eyes and is pulled forward again.",
     'clinchHeld', expr=[None, None, 'squint', 'pain', 'pain', 'squint', None, None])
# ---------------- held headbutt: the held fighter drives the top of the head up into the holder's chin ----------------
make('clinchHeldUppercut', 'clinchHeldHeadbutt', 'clinchHoldHeadbuttHit',
     [HG, band(-58, -96), band(-55, -92), band(-66, -104), band(-66, -104), HG, HG, HG],
     ([2, 3, 3, 1, 1, 2, 2, 2], [4, 6, 6, 1, 1, 3, 4, 4], [2, 3, 3, 1, 1, 2, 2, 2]),
     ([0, 0, 0, 1, 1, 0, 0, 0], [5, 4, 4, 7, 7, 6, 5, 5]),
     'Headbutt from the held side of the clinch, paired with clinchHoldHeadbuttHit',
     'Headbutt while Grappled: bent under the collar tie, the held fighter dips lower, then drives up off the legs so the top of the head smashes into the holder\'s chin, then sinks back into the held posture.',
     'clinchHeld', events=ev(8, [3], 'clinchHeldHeadbutt', [20, 6, 12, 10], 'medium'))
make('clinchHoldHit', 'clinchHoldHeadbuttHit', 'clinchHeldHeadbutt',
     [G, G, G, band(-74, -106), band(-74, -106), band(-78, -112), G, G],
     ([1] * 8, [1, 1, 1, -1, -1, 0, 1, 1], [2] * 8),
     ([1, 1, 1, 2, 2, 1, 1, 1], [4, 4, 4, 0, -1, 2, 4, 4]),
     'holder side of the held headbutt, paired with clinchHeldHeadbutt',
     "The holder's side of the held headbutt: the chin snaps up and the head is knocked back with pain eyes, then leans in again; the collar tie holds.",
     'clinchHold', expr=[None, None, None, 'pain', 'pain', 'squint', None, None])
print('ok')

# ---------------- impact flash on the headbutts (Christopher 2026-10-16) ----------------
FLASH = {'flash': ['.....#.....', '.#...W...#.', '..W..W..W..', '...wWWWw...', '...WWWWW...', '#WWWWWWWWW#', '...WWWWW...', '...wWWWw...', '..W..W..W..', '.#...W...#.', '.....#.....'],
         'flashSmall': ['..#..', '.#W#.', '#WWW#', '.#W#.', '..#..'], 'speck': ['#w#', '.#.']}
def flash(state, f0, at):
    s = L(state)
    s['fx'] = {'rule': 'impact flash where the heads meet (Christopher 2026-10-16): a white burst with rays on contact, a small star the next frame, specks after; top: drawn over both fighters', 'top': True,
               'palette': {'W': '#ffffff', 'w': '#e3e3e3', '#': '#000000'}, 'patterns': FLASH,
               'frames': [{'frame': f0, 'splash': [{'pattern': 'flash', 'at': at}]}, {'frame': f0 + 1, 'splash': [{'pattern': 'flashSmall', 'at': [at[0] + 2, at[1] + 2]}]},
                          {'frame': f0 + 2, 'splash': [{'pattern': 'speck', 'at': [at[0] - 1, at[1] + 1]}, {'pattern': 'speck', 'at': [at[0] + 6, at[1] + 4]}]}]}
    json.dump(s, open(D + state + '.json', 'w'), indent=2); open(D + state + '.json', 'a').write('\n')
FH = json.loads(os.environ.get('FH', '[41, 19]')); FHH = json.loads(os.environ.get('FHH', '[46, 16]'))
flash('clinchHeadbutt', 3, FH)
flash('clinchHeldHeadbutt', 3, FHH)
