"""Open hand for Sumo Palm: adds the palmUp / palmDown hand shapes to the arm band and sets fistKind 'palm' on the
striking hand's chamber and strike frames (character-posed.mjs picks palmDown for a downward thrust, else palmUp)."""
import json, sys
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
PALM_UP = {'use': 'open hand, heel of the palm leading a forward thrust, fingers up and bent slightly back (palm strikes)',
           'anchor': [0, 4], 'rows': ['Lm..', 'LLm.', 'LLm.', 'LLLm', 'LLLm', 'mLLs', '.sDs']}
PALM_DOWN = {'use': 'open hand, heel of the palm leading a downward thrust, fingers pointing forward (palm strikes from Mount)',
             'anchor': [0, 1], 'rows': ['mLLLLm.', 'LLLLLLm', 'mLLms..', '.sDs...']}
PLAN = {'mountPalm': {'near': [1, 2, 3, 4, 5], 'far': [5, 6, 7, 8, 9]},
        'clinchPalm': {'near': [1, 2, 3, 4, 5, 6]},
        'clinchHeldPalm': {'near': [1, 2, 3, 4, 5, 6]}}
for st, sides in PLAN.items():
    s = json.load(open(D + st + '.json'))
    s['arms']['band']['palmUp'] = PALM_UP; s['arms']['band']['palmDown'] = PALM_DOWN
    for side, ks in sides.items():
        for k, a in enumerate(s['arms'][side]):
            if k in ks: a['fistKind'] = 'palm'
            else: a.pop('fistKind', None) if a.get('fistKind') == 'palm' else None
    s['intent'] = s['intent'].replace(' The rig has no open-hand shape yet, so the hands read as fists.', '')
    if 'open hand' not in s['intent']: s['intent'] += ' The striking hand is open (palmUp/palmDown hand shapes, user 2026-10-16) from the chamber through the strike.'
    open(D + st + '.json', 'w').write(json.dumps(s, indent=2) + '\n')
print('ok')
