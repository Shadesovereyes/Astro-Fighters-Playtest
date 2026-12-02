"""Held-side throws: the held fighter reverses the collar tie (3-frame pummel swap), then plays the approved
holder throw. The original holder plays a 3-frame swap into the held posture, then the approved thrown side.
Writes <thrower> and <victim> specs; also writes the standalone reversal pair clinchReverse / clinchReverseHit."""
import json, copy, sys
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
L = lambda n: json.load(open(D + n + '.json'))
CAND = 'E/W candidate 2026-10-16 ({}), awaiting user approval; S/N to author'
K = 3  # swap frames
T = [0.3, 0.65, 1.0]

def band(a, e): return {'construction': 'band', 'angle': a, 'elbow': {'at': 8, 'angle': e}}
def lerp(a, b, t): return a + (b - a) * t
def larm(a, b, t, dip=0):
    if a.get('construction') != 'band' or b.get('construction') != 'band': return copy.deepcopy(b if t >= .5 else a)
    return band(round(lerp(a['angle'], b['angle'], t) + dip), round(lerp(a['elbow']['angle'], b['elbow']['angle'], t) - dip))

def pose(s, k):
    g = lambda arr: arr[k] if isinstance(arr, list) else arr
    return dict(dy=s['bob']['dy'][k], head=s['bob']['head'][k], arms=s['bob']['arms'][k], pel=s['lean']['dx']['pelvis'][k],
                hd=s['lean']['dx']['head'][k], ln=s['legs']['near'][k], lf=s['legs']['far'][k],
                an=s['arms']['near'][k], af=g(s['arms']['far']))

def swap_frames(frm, to, near_dip, expr):
    """K frames from pose frm to pose to; legs switch at the middle frame; the near arm dips inside on the way."""
    out = []
    for i, t in enumerate(T):
        d = near_dip[i]
        out.append(dict(dy=round(lerp(frm['dy'], to['dy'], t)), head=round(lerp(frm['head'], to['head'], t)), arms=round(lerp(frm['arms'], to['arms'], t)),
                        pel=round(lerp(frm['pel'], to['pel'], t)), hd=round(lerp(frm['hd'], to['hd'], t)),
                        ln=to['ln'] if t >= .5 else frm['ln'], lf=to['lf'] if t >= .5 else frm['lf'],
                        an=larm(frm['an'], to['an'], t, d), af=larm(frm['af'], to['af'], t), ex=expr[i]))
    return out

PER = [('bob', 'dy', 'dy'), ('bob', 'head', 'head'), ('bob', 'arms', 'arms'), ('lean.dx', 'pelvis', 'pel'), ('lean.dx', 'head', 'hd'),
       ('legs', 'near', 'ln'), ('legs', 'far', 'lf'), ('arms', 'near', 'an')]

def getp(s, path):
    for p in path.split('.'): s = s[p]
    return s

def prefix(s, pre, swapped_holder):
    """Prepend frames `pre` to spec s, shifting every frame-indexed field."""
    s = copy.deepcopy(s); n = s['frames']; m = len(pre); s['frames'] = n + m
    if n + m > 16: raise SystemExit('over 16 frames')
    for grp, key, src in PER:
        o = getp(s, grp); o[key] = [p[src] for p in pre] + o[key]
    if isinstance(s['arms']['far'], list): s['arms']['far'] = [p['af'] for p in pre] + s['arms']['far']
    for d in [k for k in s['rootMotion'] if k != 'rule']: s['rootMotion'][d] = [[0, 0]] * m + s['rootMotion'][d]
    sw = s.get('clothing', {}).get('sash', {}).get('sway', {})
    for d in list(sw):
        if isinstance(sw[d], list) and len(sw[d]) == n: sw[d] = [sw[d][0]] * m + sw[d]
    if isinstance(s.get('faceFlip'), list): s['faceFlip'] = [False] * m + s['faceFlip']
    if 'bodyRotation' in s:
        br = s['bodyRotation']
        for k in ('angle', 'dx', 'dy'): br[k] = [0] * m + br[k]
        if 'groundSnap' in br: br['groundSnap'] = [False] * m + br['groundSnap']
    ex = [p.get('ex') for p in pre]
    if 'expressions' in s: s['expressions']['frames']['E'] = ex + s['expressions']['frames']['E']
    elif any(ex):
        s['expressions'] = copy.deepcopy(L('clinchHipTossHit')['expressions']); s['expressions']['frames'] = {'E': ex + [None] * n}
    s['airborneFrames'] = [f + m for f in s.get('airborneFrames', [])]
    if 'fx' in s and 'frames' in s['fx']:
        for f in s['fx']['frames']: f['frame'] += m
    if 'events' in s:
        for d in ('E', 'W'):
            s['events'][d] = [dict(frame=k, type='startup') for k in range(m)] + [dict(e, frame=e['frame'] + m) for e in s['events'][d]]
    ml = s['pair'].get('mountLayering')
    if ml:
        ml['fromFrame'] += m
        if 'bottomOverFrom' in ml: ml['bottomOverFrom'] += m
    for name, c in s['clips'].items():
        if name == 'rule': continue
        c['frames'] = list(range(m)) + [f + m for f in c['frames']] if c['frames'][0] == 0 else [f + m for f in c['frames']]
    s['pair']['heldLayeringUntil'] = swapped_holder
    s['pair']['heldLayeringRule'] = ('before this frame the clinch layering roles are reversed: this pair starts with the thrower held (its body in front of the '
                                     'holder\'s chest) and the collar tie changes hands on the swap frames')
    return s

def rename_clips(s, old, new, start_from, rule):
    c = s['clips'].pop(old); s['clips'] = {'rule': rule, new: c, **{k: v for k, v in s['clips'].items() if k != 'rule'}}

HELD, HOLD = pose(L('clinchHeld'), 0), pose(L('clinchHold'), 0)
DIP = [18, 10, 0]   # the near hand swims down inside the holder's arm before it rises to the neck

def make(src_thrower, src_victim, new_thrower, new_victim, label, extra):
    th, vi = L(src_thrower), L(src_victim)
    pre_t = swap_frames(HELD, pose(th, 0), DIP, [None, None, None])
    pre_v = swap_frames(HOLD, pose(vi, 0), [0, 0, 0], [None, 'squint', 'squint'])
    a, b = prefix(th, pre_t, 2), prefix(vi, pre_v, 2)
    for s, new, old, partner, role in ((a, new_thrower, src_thrower, new_victim, 'thrower'), (b, new_victim, src_victim, new_thrower, 'thrown')):
        s['state'] = new; s['pair']['partner'] = partner
        s['status'] = CAND.format(f'held-side {label}, {role}; frames {K}.. reuse approved {old}')
        s.pop('approved', None)
        s['intent'] = (f'{label} thrown from the held side of the clinch (grapple ruling 2026-10-16: Judo and Jiu-Jitsu are never banned while held). '
                       f'Frames 0-{K-1}: the collar tie changes hands (the held fighter straightens, swims the near arm inside and takes the neck; the holder is bent into the held posture). '
                       f'Frames {K}-: the approved {old} unchanged. {extra}')
        first = [k for k in s['clips'] if k != 'rule'][0]
        c = s['clips'].pop(first); rule = s['clips'].pop('rule')
        s['clips'] = {'rule': (f'plays from {"clinchHeld" if role == "thrower" else "clinchHold"}; ' + rule.split(';', 1)[-1].strip()).replace(old, new),
                      new: c, **s['clips']}
        if s['pair'].get('top') == 'partner': pass
        json.dump(s, open(D + new + '.json', 'w'), indent=2); open(D + new + '.json', 'a').write('\n')
    print('wrote', new_thrower, new_victim, a['frames'])

def reverse_pair():
    """Standalone Clinch from the held side (Judo/Jiu-Jitsu Clinch while held): the swap only, ending in the reversed clinch."""
    hold, held = L('clinchHold'), L('clinchHeld')
    pre_t = swap_frames(HELD, HOLD, DIP, [None] * 3); pre_v = swap_frames(HOLD, HELD, [0] * 3, [None, 'squint', 'squint'])
    for base, pre, new, partner, nxt, intent in (
        (hold, pre_t, 'clinchReverse', 'clinchReverseHit', 'clinchHold', 'Clinch used while held (Judo or Jiu-Jitsu, ruling 2026-10-16): the held fighter straightens, swims the near arm inside the holder\'s arm and takes the collar tie; ends holding.'),
        (held, pre_v, 'clinchReverseHit', 'clinchReverse', 'clinchHeld', 'Partner side of clinchReverse: the holder loses the collar tie and is bent into the held posture; ends held.')):
        s = copy.deepcopy(base); n = K + 1
        s['frames'] = n; s['state'] = new
        end = pose(base, 0); end['ex'] = None
        frames = pre + [end]
        for grp, key, srcf in PER: getp(s, grp)[key] = [p[srcf] for p in frames]
        s['arms']['far'] = [p['af'] for p in frames]
        s['rootMotion'] = {'rule': 'in place (the pair keeps its spacing)', 'E': [[0, 0]] * n, 'W': [[0, 0]] * n}
        s['clothing']['sash']['sway']['E'] = [-1] * n
        if any(p['ex'] for p in frames):
            s['expressions'] = copy.deepcopy(L('clinchHipTossHit')['expressions']); s['expressions']['frames'] = {'E': [p['ex'] for p in frames]}
        s['clips'] = {'rule': f'plays from {"clinchHeld" if new == "clinchReverse" else "clinchHold"}; the partner plays {partner} on the same frames; the roles swap (next: {nxt})',
                      new: {'frames': list(range(n)), 'fps': 12, 'next': nxt}}
        s['pair']['partner'] = partner; s['pair']['heldLayeringUntil'] = 2
        s['pair']['heldLayeringRule'] = 'before this frame the clinch layering roles are reversed (this fighter starts held)' if new == 'clinchReverse' else 'before this frame the clinch layering roles are reversed (this fighter starts holding)'
        s['status'] = CAND.format('held-side Clinch reversal'); s['intent'] = intent; s.pop('approved', None)
        json.dump(s, open(D + new + '.json', 'w'), indent=2); open(D + new + '.json', 'a').write('\n')
    print('wrote clinchReverse pair')

reverse_pair()
make('clinchHipToss', 'clinchHipTossHit', 'clinchHeldHipToss', 'clinchHoldHipTossHit', 'Hip Toss', 'The thrown fighter lands one tile behind the thrower, as in the holder version.')
make('clinchSweepingShoulder', 'clinchSweepingShoulderHit', 'clinchHeldSweepingShoulder', 'clinchHoldSweepingShoulderHit', 'Sweeping Shoulder', 'Ends Mounting, as in the holder version.')
make('clinchPullGuard', 'clinchPullGuardHit', 'clinchHeldPullGuard', 'clinchHoldPullGuardHit', 'Pull Guard', 'Ends Mounted with the opponent on top, as in the holder version.')
make('clinchFlyingTriangle', 'clinchFlyingTriangleHit', 'clinchHeldFlyingTriangle', 'clinchHoldFlyingTriangleHit', 'Flying Triangle', 'Ends Mounted holding the triangle, as in the holder version.')
