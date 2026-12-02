"""hitReact S/N: adds frontal S and N views (from the approved guard's frontal views) to the approved E/W hitReact."""
import json, copy
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
h = json.load(open(D + 'hitReact.json')); g = json.load(open(D + 'guard.json'))
F = h['frames']
fr = copy.deepcopy(g['frontal'])
def per(v, n=F): return [copy.deepcopy(v[0] if isinstance(v, list) else v) for _ in range(n)]
# guard broken: upper arms flung out, forearms knocked out and down from the face, closing back into the guard
RS = [(38, 122), (32, 136), (26, 152), (20, 168), (15, 180), (12, 188), (10, 192)]
RN = [-38, -32, -26, -20, -16, -13, -12]
for d in ('S', 'N'):
    v = fr['views'][d]
    v['legPose'] = {s: ['plant'] * F for s in 'RL'}
    v['handDy'] = {s: [0] * F for s in 'RL'}
    v['twist'] = {k: [0] * F for k in ('pelvis', 'shoulders', 'head')}
    v['hipDx'] = {s: [0] * F for s in 'RL'}; v['footDx'] = {s: [0] * F for s in 'RL'}
    for s in 'RL':
        b = v['armBand'][s]; sg = 1 if s == 'R' else -1
        b['scale'] = [1] * F; b['pivotDx'] = [0] * F
        if d == 'S':
            b['angle'] = [sg * a for a, e in RS]; b['elbow'] = [{'at': 7, 'angle': e if sg > 0 else 360 - e} for a, e in RS]
            b['fist'] = [None, None, None, 'up', 'up', 'up', 'up']
        else:
            # from behind the broken guard throws the whole arm out past the body's edge (user 2026-10-16: like S), so
            # N draws the full bent arms behind the body: what is out wide shows, what swings in front is hidden again
            # frames 0-3 full bent arms flung out; frames 4-6 settle into the guard's N arms (straight, cut at 7 px)
            b['angle'] = [-sg * a for a, e in RS[:4]] + [-sg * RN[k] * -1 * -1 for k in range(4, F)]
            b['angle'] = [-sg * a for a, e in RS[:4]] + [sg * RN[k] for k in range(4, F)]
            b['elbow'] = [{'at': 7, 'angle': 360 - e if sg > 0 else e} for a, e in RS[:4]] + [None] * (F - 4)
            b['showTo'] = [None] * 4 + [7] * (F - 4); b['z'] = -1
    v['armRule'] = ('struck in the face from the front: the guard is broken, both upper arms flung out from the sides and the forearms knocked out and down, fists wide of the shoulders; the arms close back into the guard over the recovery frames' if d == 'S'
                    else 'from behind: the broken guard flings both arms out wide past the body edge, fists knocked out, then they close back in behind the body into the guard')
    v['twistRule'] = 'no twist: the blow lands square on the facing'
fr['rule'] = 'S and N reuse the approved guard frontal views (reference frames, leg rows, arm bands) with per-frame arm angles for the broken guard; the body sinks with the E bob and is driven 2 px then 1 px straight back from the facing'
fr['legLift'] = {s: [0] * F for s in 'RL'}
h['frontal'] = fr
h['directions'] = ['S', 'E', 'N', 'W']
h['rootMotion']['S'] = [[0, -2], [0, -1]] + [[0, 0]] * (F - 2)
h['rootMotion']['N'] = [[0, 2], [0, 1]] + [[0, 0]] * (F - 2)
h['status'] = 'approved by user (E/W 2026-10-14; S/N frontal hit recoil 2026-10-19, N arms flung outward like S)'
json.dump(h, open(D + 'hitReact.json', 'w'), indent=2); open(D + 'hitReact.json', 'a').write('\n')
print('ok')
# S face: eyes squeezed shut (pain with a grimace, then squint) and the impact burst over the face centre
h = json.load(open(D + 'hitReact.json'))
EYE_SHUT = [[0, 1, '#000000'], [1, 1, '#000000'], [5, 1, '#000000'], [6, 1, '#000000']]
h['expressions']['shapes']['pain']['S'] = EYE_SHUT + [[2, 5, '#000000'], [3, 5, '#70241d'], [4, 5, '#000000']]
h['expressions']['shapes']['squint']['S'] = EYE_SHUT
h['expressions']['frames']['S'] = list(h['expressions']['frames']['E'])
fx = h['fx']
fx['shapes']['burstS'] = [[x - 3, y + 1, c] for x, y, c in fx['shapes']['burst']]
fx['shapes']['sparksS'] = [[x - 3, y + 1, c] for x, y, c in fx['shapes']['sparks']]
fx['frames']['S'] = ['burstS', 'sparksS'] + [None] * (F - 2)
json.dump(h, open(D + 'hitReact.json', 'w'), indent=2); open(D + 'hitReact.json', 'a').write('\n')
print('face ok')
