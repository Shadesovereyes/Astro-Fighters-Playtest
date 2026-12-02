import json, copy
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
L = lambda n: json.load(open(D + n + '.json'))
band = lambda a, e: {'construction': 'band', 'angle': a, 'elbow': {'at': 8, 'angle': e}}
CAND = 'E/W candidate 2026-10-23 (v1), awaiting user approval; S/N to author'
EXPR = [None, 'closed', 'closed', 'closed', 'closed', 'closed', None, None, 'closed', 'closed', None, None]

def make(base, state, partner, near, bob, lean, intent, nxt):
    s = copy.deepcopy(L(base)); n = len(near)
    s['state'] = state; s['frames'] = n; s['fps'] = 6; s['status'] = CAND; s['intent'] = intent
    s['arms']['near'] = near
    s['arms']['far'] = (s['arms']['far'] * n)[:n]
    s['legs']['near'] = [s['legs']['near'][0]] * n; s['legs']['far'] = [s['legs']['far'][0]] * n
    s['bob'] = {'rule': 'a long deep breath lifts the chest and head, held a beat; the slow breath out sinks the shoulders below the hold; a second, calmer breath; the hands follow a frame late on the grip',
                'dy': bob[0], 'head': bob[1], 'arms': bob[2]}
    s['clothing']['sash']['sway']['E'] = [-1] * n
    s['lean']['dx']['pelvis'], s['lean']['dx']['head'] = lean
    s['rootMotion'] = {'rule': 'in place (the pair keeps its spacing)', 'E': [[0, 0]] * n, 'W': [[0, 0]] * n}
    s['clips'] = {'rule': f'plays from {nxt} and returns to it; the partner keeps looping {partner} (no reaction clip)', state: {'frames': list(range(n)), 'fps': 6, 'next': nxt, 'ability': 'Catch Breath'}}
    s['pair']['partner'] = partner
    ex = copy.deepcopy(L('catchBreath')['expressions']); ex['frames'] = {'E': EXPR}
    ex['intent'] = 'eyes closed through the first breath in, the hold and the breath out (frames 1-5), open on 6-7, closed for the second breath (8-9)'
    s['expressions'] = ex
    s.pop('events', None); s.pop('approved', None)
    json.dump(s, open(D + state + '.json', 'w'), indent=2); open(D + state + '.json', 'a').write('\n')

G = band(-82, -118); HG = band(-62, -100)
make('clinchHold', 'clinchCatchBreath', 'clinchHeld', [G] * 12,
     ([1, 1, 0, 0, 0, 1, 2, 2, 1, 0, 1, 1], [1, 0, -1, -1, -1, 0, 2, 3, 1, 0, 1, 1], [2, 2, 1, 1, 1, 1, 3, 3, 2, 1, 2, 2]),
     ([1] * 12, [4, 4, 3, 2, 2, 3, 5, 5, 4, 3, 4, 4]),
     'Catch Breath while holding the clinch (Christopher 2026-10-23: Catch Breath needs a clinch-specific animation): both hands keep the collar tie on the held fighter\'s neck; the holder draws a long deep breath, eyes closing, chest and head rising and easing back off the held head; holds it a beat, then lets it out slowly, shoulders sinking and leaning in over the hold; a second, calmer breath; back to the clinch hold.',
     'clinchHold')
make('clinchHeld', 'clinchHeldCatchBreath', 'clinchHold', [HG] * 12,
     ([2, 2, 1, 1, 1, 2, 3, 3, 2, 1, 2, 2], [4, 4, 3, 2, 2, 4, 6, 6, 5, 4, 4, 4], [2, 2, 2, 1, 1, 2, 3, 3, 3, 2, 2, 2]),
     ([0] * 12, [5, 5, 4, 4, 4, 5, 6, 6, 5, 5, 5, 5]),
     'Catch Breath while held in the clinch (Christopher 2026-10-23): bent under the collar tie with both hands on the holder\'s chest, the held fighter draws a long deep breath, eyes closing, the rounded back and head lifting a little against the tie; holds it, then breathes out slowly, sagging lower; a second, calmer breath; back to the held posture.',
     'clinchHeld')
print('ok')
