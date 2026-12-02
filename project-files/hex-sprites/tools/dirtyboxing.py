"""Dirty Boxing in the clinch = jab, hook, hook, cut from the approved clinch jab and hook frames (Christopher 2026-10-16)."""
import json, copy
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
L = lambda n: json.load(open(D + n + '.json'))
CAND = 'E/W candidate 2026-10-16 ({}), awaiting user approval; S/N to author'
# (clip, frame): jab 0-3 (one jab), hook 1-4, re-chamber, hook 1-3, recover
SEQ = [('J', 0), ('J', 1), ('J', 2), ('J', 3), ('H', 1), ('H', 2), ('H', 3), ('H', 4), ('H', 5), ('H', 1), ('H', 2), ('H', 3), ('H', 5), ('H', 6), ('H', 7)]
ACTIVE = {2: 'light', 6: 'medium', 11: 'medium'}

def pick(srcs, seq):
    S = {k: L(v) for k, v in srcs.items()}
    base = copy.deepcopy(S['J']); n = len(seq); base['frames'] = n
    def col(path):
        out = []
        for c, k in seq:
            o = S[c]
            for p in path: o = o[p]
            out.append(o[k] if isinstance(o, list) else o)
        return out
    for path in [('bob', 'dy'), ('bob', 'head'), ('bob', 'arms'), ('lean', 'dx', 'pelvis'), ('lean', 'dx', 'head'), ('legs', 'near'), ('legs', 'far'), ('arms', 'near'), ('arms', 'far')]:
        o = base
        for p in path[:-1]: o = o[p]
        o[path[-1]] = col(path)
    base['clothing']['sash']['sway']['E'] = [-1] * n
    base['rootMotion'] = {'rule': 'in place (the pair keeps its spacing)', 'E': [[0, 0]] * n, 'W': [[0, 0]] * n}
    ex = [S[c].get('expressions', {}).get('frames', {}).get('E', [None] * 16)[k] for c, k in seq]
    if any(ex):
        base['expressions'] = copy.deepcopy(next(s['expressions'] for s in S.values() if 'expressions' in s)); base['expressions']['frames'] = {'E': ex}
    else: base.pop('expressions', None)
    base.pop('approved', None); base.pop('events', None)
    return base

def ev(n, move, hitbox):
    x, y, w, h = hitbox
    row = lambda hb: [dict(frame=k, type='active', move=move, hitbox=hb, damage=ACTIVE[k]) if k in ACTIVE else dict(frame=k, type='startup' if k < 2 else 'recovery') for k in range(n)]
    return {'rule': 'per-frame gameplay data per facing (W mirrors E: x -> 64 - x - w) (provisional); jab, hook, hook', 'E': row([x, y, w, h]), 'W': row([64 - x - w, y, w, h])}

def write(s, state, partner, start, status, intent, events=None):
    n = s['frames']; s['state'] = state; s['pair']['partner'] = partner; s['status'] = CAND.format(status); s['intent'] = intent
    s['clips'] = {'rule': f'plays from {start} and returns to it; the partner plays {partner} on the same frames', state: {'frames': list(range(n)), 'fps': 12, 'next': start}}
    if events: s['events'] = events
    json.dump(s, open(D + state + '.json', 'w'), indent=2); open(D + state + '.json', 'a').write('\n')

n = len(SEQ)
write(pick({'J': 'clinchJab', 'H': 'clinchHook'}, SEQ), 'clinchDirtyBoxing', 'clinchDirtyBoxingHit', 'clinchHold',
      'Dirty Boxing in the clinch, holder; jab, hook, hook from the approved clinch jab and hook',
      'Dirty Boxing from the clinch hold (Christopher 2026-10-16: jab, hook, hook built from the approved clinch jab and hook): the far hand keeps the collar tie; the near hand snaps one short jab into the lowered face, then whips two short hooks into the side of the head, re-chambering between them, and returns to the neck.',
      ev(n, 'clinchDirtyBoxing', [38, 10, 12, 12]))
write(pick({'J': 'clinchJabHit', 'H': 'clinchHookHit'}, SEQ), 'clinchDirtyBoxingHit', 'clinchDirtyBoxing', 'clinchHeld',
      'held side of clinch Dirty Boxing', "The held fighter's side of Dirty Boxing: hands stay on the holder's chest; the head snaps back on the jab and is knocked sideways by each hook with pain eyes.")
write(pick({'J': 'clinchHeldJab', 'H': 'clinchHeldHook'}, SEQ), 'clinchHeldDirtyBoxing', 'clinchHoldDirtyBoxingHit', 'clinchHeld',
      'Dirty Boxing from the held side; jab, hook, hook from the approved held jab and hook',
      'Dirty Boxing thrown while Grappled: bent under the collar tie, the held fighter keeps the far hand on the holder\'s chest and fires one short jab and two short hooks up into the holder\'s chin and jaw with the near hand.',
      ev(n, 'clinchHeldDirtyBoxing', [18, 6, 12, 12]))
write(pick({'J': 'clinchHoldJabHit', 'H': 'clinchHoldHookHit'}, SEQ), 'clinchHoldDirtyBoxingHit', 'clinchHeldDirtyBoxing', 'clinchHold',
      'holder side of held Dirty Boxing', "The holder's side of the held Dirty Boxing: the chin snaps up on the jab and the head is knocked back by each hook with pain eyes; the collar tie holds.")
print('ok', n)
