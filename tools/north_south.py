"""North-South position (RULED Christopher 2026-12-16 11:58-11:59 ET, thread "Animate balance sheet throws (part 3)"):
a new ground position, first reached by the Reverse Lift. The attacker lies on top chest to chest, a quarter turn chest-down
and head the other way (his head over the defender's hips, his legs sprawled back past the defender's head, toes on the
mat), both arms still locked round the defender's hips; the defender is supine on his shoulders and upper back, hips
trapped inside the lock, knees bent, hands framing on the attacker's hips/shoulders. Paired 4-frame idles, E/W candidates.
Pair convention as tools/positions.py: the controlling fighter faces E and is 'self'; the partner is drawn in the W row.
usage: python3 tools/north_south.py   render: node tools/character-posed.mjs male northSouthTop / northSouthBottom
       (+ cellfit, outline, despeckle, widen.py; tools/ns_pipeline.sh does all of it)"""
import sys
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
from positions import fr, F, breathe, band, P, MT, MB, D, build, save

NAMES = ('northSouthTop', 'northSouthBottom')
PDX = -18          # the defender's hips under the attacker's chest (tuned on the preview)
LAYERING = ['northSouthBottom far-arm, body, clothing, hair, eyes (flat under the attacker)',
            'northSouthTop far-arm, body, clothing, hair, eyes (chest down over the defender)',
            'northSouthBottom arms (framing on the attacker)', 'northSouthTop arms (locked round the hips)']

def specs():
    tl = [P('ns-near', 33, 42, 36, 51, 39, 59, 'pointDR'), P('ns-far', 31, 42, 34, 51, 37, 59, 'pointDR')]      # sprawled back, toes to the mat
    bl = [P('nsb-near', 32, 42, 44, 48, 36, 57, 'pointDL'), P('nsb-far', 31, 42, 42, 48, 35, 57, 'pointDL')]   # knees bent, feet planted
    t = F(fr(MT), bob=(0, 0, 0), lean=(0, 2), ln='ns-near', lf='ns-far', an=band(-105, -125), af=band(-100, -120), expr='squint',
          rot=(270, 10, NS_TOP_DY, False))
    b = F(fr(MB), ln='nsb-near', lf='nsb-far', an=band(-80, -120), af=band(-70, -110), expr='pain')
    A = breathe(t, amp=((0, 0, 0), (0, 0, 0), (0, 0, 1), (0, 0, 1)), arms=[(0, 0), (0, 0), (-2, 0), (-2, 0)])
    B = breathe(b, amp=((0, 0, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1)), arms=[(0, 0), (2, 0), (2, 2), (0, 2)])
    return tl, bl, A, B
NS_TOP_DY = -2

def run():
    tl, bl, A, B = specs()
    a, b = NAMES
    pair = {'rule': f'paired position idle: {a} (E, the controlling fighter, drawn head-first the other way: faceFlip) with {b} (W); '
                    'the partner pivot sits partnerDx px ahead along the facing', 'partner': b, 'partnerDx': PDX, 'top': 'self',
            'layering': LAYERING, 'mountLayering': {'fromFrame': 0, 'order': LAYERING}}
    ia = ('North-South, top: chest down over the defender, a quarter turn, head over his hips and legs sprawled back past his head '
          '(toes on the mat), both arms locked round his hips, chest pressure.')
    ib = ('North-South, bottom: supine on the shoulders and upper back, hips trapped in the attacker\'s lock, knees bent, both '
          'hands framing on the attacker.')
    cand = 'E/W candidate v1 2026-12-16 ({}), awaiting user approval'
    sa = build(MT, a, A, status=cand.format('North-South top'), intent=ia, newPoses=tl, pair=pair,
               clips={'rule': f'position idle loop; the partner plays {b}', a: {'frames': [0, 1, 2, 3], 'fps': 6, 'loop': True}},
               rmRule='in place', rotRule='quarter turns only: top chest-down head the other way (270 + faceFlip), held up on the defender; bottom flat on the back (270)', bobRule='a slow breath')
    sb = build(MB, b, B, status=cand.format('North-South bottom'), intent=ib, newPoses=bl, pair=dict(pair, partner=a, top='partner'),
               clips={'rule': f'position idle loop; the partner plays {a}', b: {'frames': [0, 1, 2, 3], 'fps': 6, 'loop': True}},
               rmRule='in place', rotRule='quarter turns only: flat on the back (270)', bobRule='a slow breath')
    sa['faceFlip'] = [True] * 4
    for sp in (sa, sb): sp.pop('approved', None); sp['fps'] = 6; sp['cell'] = {'size': 96}
    save(sa, D + a + '.json'); save(sb, D + b + '.json')
    return [a, b]

if __name__ == '__main__':
    print(' '.join(run()))
