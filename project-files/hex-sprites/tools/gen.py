"""Spec generator: builds a posed-animation spec from a base spec and a per-frame table.
Each frame: {'src': base frame index, plus overrides}. Override keys:
  bob=(dy,head,arms) lean=(pelvis,head) root=(x,y) for E (W mirrored) ln/lf=leg pose name
  an/af=arm dict expr=name|None rot=(angle,dx,dy,snap)
New leg poses are appended by name."""
import json, copy

def load(p): return json.load(open(p))

def build(base, state, frames, *, status, intent, newPoses=(), pair=None, clips=None, events=None, fx=None,
          bodyRotation=True, expressions=True, extra=None, rmRule=None, bobRule=None, leanRule=None, rotRule=None, airborne=()):
    s = copy.deepcopy(base)
    s['state'] = state; s['status'] = status; s['intent'] = intent
    F = len(frames); s['frames'] = F
    poses = s['legs']['poses']
    names = [p['name'] for p in poses]
    for p in newPoses:
        if p['name'] in names: poses[names.index(p['name'])] = p
        else: poses.append(p); names.append(p['name'])
    bn, bf = base['legs']['near'], base['legs']['far']
    def idx(name): return names.index(name)
    out = {k: [] for k in ['dy', 'head', 'arms', 'pel', 'lhead', 'root', 'ln', 'lf', 'an', 'af', 'sway', 'expr', 'ang', 'rdx', 'rdy', 'snap']}
    bb, bl, br = base['bob'], base['lean']['dx'], base['rootMotion']['E']
    brot = base.get('bodyRotation') or {}
    bex = (base.get('expressions') or {}).get('frames', {}).get('E')
    for f in frames:
        k = f.get('src', 0)
        b = f.get('bob', (bb['dy'][k], bb['head'][k], bb['arms'][k]))
        out['dy'].append(b[0]); out['head'].append(b[1]); out['arms'].append(b[2])
        l = f.get('lean', (bl['pelvis'][k], bl['head'][k]))
        out['pel'].append(l[0]); out['lhead'].append(l[1])
        out['root'].append(list(f.get('root', br[k])))
        out['ln'].append(idx(f['ln']) if 'ln' in f else bn[k])
        out['lf'].append(idx(f['lf']) if 'lf' in f else bf[k])
        out['an'].append(f.get('an', base['arms']['near'][k]))
        out['af'].append(f.get('af', base['arms']['far'][k]))
        out['sway'].append(f.get('sway', -1))
        out['expr'].append(f.get('expr', bex[k] if bex else None))
        r = f.get('rot', (brot.get('angle', [0] * 99)[k], brot.get('dx', [0] * 99)[k], brot.get('dy', [0] * 99)[k], brot.get('groundSnap', [False] * 99)[k]))
        out['ang'].append(r[0]); out['rdx'].append(r[1]); out['rdy'].append(r[2]); out['snap'].append(r[3])
    s['bob'] = {'rule': bobRule or s['bob']['rule'], 'dy': out['dy'], 'head': out['head'], 'arms': out['arms']}
    s['lean'] = {'rule': leanRule or s['lean']['rule'], 'torsoShear': True, 'dx': {'pelvis': out['pel'], 'head': out['lhead']}}
    s['rootMotion'] = {'rule': rmRule or s['rootMotion']['rule'], 'E': out['root'], 'W': [[-x, y] for x, y in out['root']]}
    s['airborneFrames'] = list(airborne)
    s['legs']['near'] = out['ln']; s['legs']['far'] = out['lf']
    s['arms']['near'] = out['an']; s['arms']['far'] = out['af']
    s['clothing']['sash']['sway']['E'] = out['sway']
    if not any(out['expr']): s.pop('expressions', None)
    if any(out['expr']) and expressions:
        s.setdefault('expressions', copy.deepcopy(base.get('expressions')))
        s['expressions']['frames'] = {'E': out['expr']}
    if any(out['ang']) or any(out['rdx']) or any(out['rdy']) or any(out['snap']):
        s['bodyRotation'] = {'rule': rotRule or brot.get('rule', 'quarter turns only'), 'pivot': brot.get('pivot', [32, 44]),
                             'angle': out['ang'], 'dx': out['rdx'], 'dy': out['rdy'], 'groundSnap': out['snap']}
    else: s.pop('bodyRotation', None)
    if fx is not None: s['fx'] = fx
    elif 'fx' in s and not fx: s.pop('fx')
    if pair is not None: s['pair'] = pair
    if clips is not None: s['clips'] = clips
    if events is not None: s['events'] = events
    else: s.pop('events', None)
    for k, v in (extra or {}).items(): s[k] = v
    return s

def events_for(F, active, move, effect, tactical):
    e = [{'frame': i, 'type': 'startup' if i < active else 'active' if i == active else 'recovery'} for i in range(F)]
    e[active].update({'move': move, 'damage': 'throw', 'effect': effect})
    return {'rule': 'per-frame gameplay data per facing; the active frame is the landing (provisional)', 'E': e, 'tactical': {'rule': tactical}, 'W': copy.deepcopy(e)}

def save(spec, path):
    open(path, 'w').write(json.dumps(spec, indent=2) + '\n')
