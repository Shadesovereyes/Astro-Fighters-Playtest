"""KO (knockout fall into downed) and a generic cast (seal, charge, palm release) for the standing rig, E/W."""
import sys, copy, json
sys.path.insert(0, '/mnt/project-files/hex-sprites/tools')
from gen import load, build, save
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
SS = load(D + 'clinchSweepingShoulderHit.json'); HR = load(D + 'hitReact.json'); DN = load(D + 'downed.json')
band = lambda a, e: {'construction': 'band', 'angle': a, 'elbow': {'at': 8, 'angle': e}}
def tf(src=0, **k): return dict(src=src, **k)
STAT = 'E/W candidate 2026-10-16 ({}), awaiting user approval; S/N to author'
h = lambda k, side: copy.deepcopy(HR['arms'][side][k])
LIMP_N, LIMP_F = band(4, 4), band(-4, -4)

# ================= KO =================
R0 = (0, 0, 0, False); BLUR = (270, 10, -4, False); FLAT = (270, 10, 0, True); BOUNCE = (270, 10, -2, False)
ko = [tf(0, an=h(0, 'near'), af=h(0, 'far'), bob=(2, 1, 1), lean=(1, -3), ln='guard-low-rear', lf='guard-low-lead', root=(-2, 0), rot=R0),
      tf(0, an=h(1, 'near'), af=h(1, 'far'), bob=(2, 2, 2), lean=(1, -4), ln='guard-low-rear', lf='guard-low-lead', root=(-1, 0), rot=R0),
      tf(0, an=band(12, 12), af=band(6, 6), bob=(4, 4, 4), lean=(2, -5), ln='guard-low-rear', lf='guard-low-lead', root=(-1, 0), rot=R0),
      tf(0, an=band(30, 30), af=band(24, 24), bob=(6, 6, 6), lean=(3, -6), ln='guard-low-rear', lf='guard-low-lead', root=(-1, 0), rot=R0),
      tf(4, an=band(-30, -150), af=band(-26, -140), bob=(0, 0, 0), lean=(0, 0), ln='lying-near', lf='lying-far', root=(0, 0), rot=BLUR),
      tf(5, an=LIMP_N, af=LIMP_F, bob=(0, 0, 0), lean=(0, 0), ln='lying-near', lf='lying-far', root=(0, 0), rot=FLAT),
      tf(5, an=band(-8, -8), af=band(-12, -12), bob=(0, 0, 0), lean=(0, 0), ln='lying-near', lf='lying-far', root=(0, -2), rot=FLAT),
      tf(5, an=LIMP_N, af=LIMP_F, bob=(0, 0, 0), lean=(0, 0), ln='lying-near', lf='lying-far', root=(0, 2), rot=FLAT),
      tf(5, an=LIMP_N, af=LIMP_F, bob=(0, 0, 0), lean=(0, 0), ln='lying-near', lf='lying-far', root=(0, 0), rot=FLAT),
      tf(5, an=LIMP_N, af=LIMP_F, bob=(0, 0, 0), lean=(0, 0), ln='lying-near', lf='lying-far', root=(0, 0), rot=FLAT)]
kox = ['pain', 'closed', 'closed', 'closed', 'closed', 'closed', 'closed', 'closed', 'closed', 'closed']
P = SS['fx']['patterns']
fx_ko = {'rule': 'impact lines at the face on the knockout blow; a smear trails the head through the fall (blur frame); the landing throws a dust cloud that breaks into puffs and specks as the body bounces once and settles',
         'palette': SS['fx']['palette'], 'patterns': P, 'frames': [
             {'frame': 0, 'splash': [{'pattern': 'lines', 'at': [38, 6]}]},
             {'frame': 4, 'smear': {'from': 10, 'to': 80, 'radii': [30, 29, 26, 25], 'tail': 'w', 'head': 'W'}},
             {'frame': 5, 'splash': [{'pattern': 'dustBig', 'at': [18, 63]}, {'pattern': 'lines', 'at': [24, 45]}]},
             {'frame': 6, 'splash': [{'pattern': 'puff', 'at': [8, 62]}, {'pattern': 'puff', 'at': [48, 62]}]},
             {'frame': 7, 'splash': [{'pattern': 'speck', 'at': [5, 60]}, {'pattern': 'speck', 'at': [54, 60]}]}]}
s = build(SS, 'knockout', ko, status=STAT.format('knockout: the defeating hit drops the fighter into downed'),
          intent="Knockout (replay needs a KO state, 2026-10-14 notes): played on the defeating hit instead of hitReact. Frame 0 is the approved hitReact impact (head snapped back, guard broken), then the eyes close, the guard drops limp and the knees buckle as the body sags back; one blur frame already turned flat on the back (quarter turns only, user 2026-10-15) carries the fall, the back lands with a dust cloud, bounces once and settles into the downed pose (eyes closed), which then loops. No getUp.",
          clips={'rule': 'played on the defeating hit in place of hitReact; ends in the downed loop', 'knockout': {'frames': list(range(10)), 'fps': 12, 'next': 'downed'}},
          fx=fx_ko, rotRule='quarter turns only (user ruling 2026-10-15): upright through the impact and buckle; frame 4 is a blur frame already turned flat on the back (270 clockwise in E) still in the air; from frame 5 it rests on the ground as in downed, with a 2 px bounce on frame 6 (root motion up 2, down 2)',
          rmRule='per-frame step (screen px): driven 2, 1, 1, 1 px back by the blow; the bounce lifts 2 px on frame 6 and drops back on frame 7')
s.pop('pair', None)
s['expressions'] = copy.deepcopy(DN['expressions']); s['expressions']['shapes'].update({k: v for k, v in HR['expressions']['shapes'].items() if k not in s['expressions']['shapes']}); s['expressions']['frames'] = {'E': kox}
save(s, D + 'knockout.json')

# ================= Cast =================
G_N, G_F = h(6, 'near'), h(6, 'far')           # guard arms (hitReact settles into the guard)
SEAL_N, SEAL_F = band(-10, -150), band(-30, -150)   # both hands pressed together in front of the chest
PUSH_N = dict(band(-88, -88), fistKind='palm')     # near palm driven straight out, heel first
cs = [tf(6, an=G_N, af=G_F, bob=(1, 1, 2), lean=(0, 2), ln='stance-rear', lf='stance-lead', root=(0, 0)),
      tf(6, an=band(-5, -140), af=band(-25, -145), bob=(2, 2, 2), lean=(0, 1), ln='guard-low-rear', lf='guard-low-lead', root=(0, 0)),
      tf(6, an=SEAL_N, af=SEAL_F, bob=(3, 3, 3), lean=(0, 0), ln='guard-low-rear', lf='guard-low-lead', root=(0, 0)),
      tf(6, an=SEAL_N, af=SEAL_F, bob=(3, 3, 3), lean=(0, 0), ln='guard-low-rear', lf='guard-low-lead', root=(0, 0)),
      tf(6, an=dict(band(-40, -150), fistKind='palm'), af=SEAL_F, bob=(2, 2, 2), lean=(0, -1), ln='guard-low-rear', lf='guard-low-lead', root=(0, 0)),
      tf(6, an=PUSH_N, af=band(-20, 210), bob=(1, 1, 1), lean=(1, 4), ln='stance-rear', lf='stance-lead', root=(1, 0)),
      tf(6, an=PUSH_N, af=band(-20, 210), bob=(1, 1, 1), lean=(1, 4), ln='stance-rear', lf='stance-lead', root=(0, 0)),
      tf(6, an=band(-60, -120), af=G_F, bob=(1, 1, 2), lean=(0, 3), ln='stance-rear', lf='stance-lead', root=(-1, 0)),
      tf(6, an=G_N, af=G_F, bob=(1, 1, 2), lean=(0, 2), ln='stance-rear', lf='stance-lead', root=(0, 0))]
csx = [None, 'squint', 'squint', 'squint', None, None, None, None, None]
CP = {'#': '#000000', 'W': '#ffffff', 'C': '#d8fbff', 'c': '#66e6ff', 'v': '#9b84ff'}
CPAT = {'spark': ['.c.', 'cCc', '.c.'], 'orb': ['.vcv.', 'vcCcv', 'cCWCc', 'vcCcv', '.vcv.'],
        'orbBig': ['..vcv..', '.vcCcv.', 'vcCWCcv', 'cCWWWCc', 'vcCWCcv', '.vcCcv.', '..vcv..'],
        'release': ['..c....', '.cC.c..', 'cCWCCc.', '.cC.c..', '..c....']}
SEAL = [36, 28]
fx_cs = {'rule': 'chakra light (testbed cyan/violet): a spark at the sealed hands, growing to an orb while the seal charges; the palm releases a burst in front of the hand; drawn over the fighter. The projectile itself belongs to the spell, not this clip.', 'top': True,
         'palette': CP, 'patterns': CPAT, 'frames': [
             {'frame': 2, 'splash': [{'pattern': 'spark', 'at': SEAL}]},
             {'frame': 3, 'splash': [{'pattern': 'orb', 'at': [SEAL[0] - 1, SEAL[1] - 1]}]},
             {'frame': 4, 'splash': [{'pattern': 'orbBig', 'at': [SEAL[0] - 2, SEAL[1] - 2]}]},
             {'frame': 5, 'splash': [{'pattern': 'release', 'at': [50, 20]}]},
             {'frame': 6, 'splash': [{'pattern': 'spark', 'at': [56, 21]}]}]}
s = build(HR, 'cast', cs, status=STAT.format('generic spell cast: seal, charge, palm release'),
          intent='Generic cast (replay needs a cast state, 2026-10-14 notes) for spells and chakra techniques without their own clip: from the guard the fighter sinks a little and presses both hands together in a seal in front of the chest, where a chakra spark grows into an orb; the near hand opens and drives the palm straight out (open-hand palm shape, heel first), releasing a burst in front of the hand; then back to the guard. The spell\'s projectile or area effect is drawn by the spell, starting at the release frame (event release).',
          clips={'rule': 'played for any ability tagged as a spell or chakra technique that has no clip of its own; returns to guard', 'cast': {'frames': list(range(9)), 'fps': 12, 'next': 'guard'}},
          events={'rule': 'per-frame gameplay data per facing; the projectile or effect starts on the release frame from the palm', 'E': [{'frame': i, 'type': 'startup' if i < 5 else 'active' if i == 5 else 'recovery', **({'move': 'cast', 'release': [52, 22]} if i == 5 else {})} for i in range(9)],
                  'W': [{'frame': i, 'type': 'startup' if i < 5 else 'active' if i == 5 else 'recovery', **({'move': 'cast', 'release': [12, 22]} if i == 5 else {})} for i in range(9)]},
          fx=fx_cs, rmRule='per-frame step (screen px): steps 1 px into the release and back')
s['arms']['band']['palmUp'] = {'use': 'open hand, heel of the palm leading a forward thrust, fingers up and bent slightly back (palm strikes)', 'anchor': [0, 4], 'rows': ['Lm..', 'LLm.', 'LLm.', 'LLLm', 'LLLm', 'mLLs', '.sDs']}
s['arms']['band']['palmDown'] = {'use': 'open hand, heel of the palm leading a downward thrust, fingers pointing forward', 'anchor': [0, 1], 'rows': ['mLLLLm.', 'LLLLLLm', 'mLLms..', '.sDs...']}
s.pop('keyPoses', None)
s['expressions'] = copy.deepcopy(HR['expressions']); s['expressions']['frames'] = {'E': csx}
save(s, D + 'cast.json')
print('ok')
# approved by Christopher 2026-10-16: relabel after regenerating
for _st in ('knockout', 'cast'):
    _s = load(D + _st + '.json'); _s['status'] = _s['status'].replace('E/W candidate 2026-10-16', 'E/W approved by user 2026-10-16').replace(', awaiting user approval', ''); save(_s, D + _st + '.json')
