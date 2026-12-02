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


