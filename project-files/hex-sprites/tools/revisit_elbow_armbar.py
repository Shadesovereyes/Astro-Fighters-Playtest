"""Revisit of mountBottomElbow/Hit and mountArmbar/Hit (Christopher flagged both 2026-10-16 to revisit)."""
import sys, copy, json
sys.path.insert(0, '/mnt/project-files/hex-sprites/tools')
from mmlib import load, save, make, events, tf, band, T, Bt, H, LAY, D
ORDER_BA = ['mountBottom body, clothing, hair, eyes', 'mountTop body, clothing, hair, eyes, far arm', 'mountTop arms', 'mountBottom arms (highest: the striking or trapped arm reads over the rider)']
Tx = copy.deepcopy(T); Tx['expressions'] = copy.deepcopy(Bt['expressions'])
IDLE_B = band(-70, -150)
A = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {}

if A.get('elbow'):
    # ===== Elbow Strike from the bottom: 12-to-6 (REJECTED 2026-10-16: user kept the old approved version; only runs with {"elbow": true}) =====
    CH = band(-92, 112)      # elbow at 12 o'clock, fist folded down by the ear
    PK = band(-96, 118)
    HIT = band(-40, 170)     # elbow driven down onto the rider's thigh, fist trailing back by the chest
    bu = [tf(0), tf(1, an=band(-85, 150)), tf(2, an=CH, lean=(0, 4)), tf(3, an=PK, lean=(0, 5)),
          tf(0, an=HIT, lean=(1, 3)), tf(1, an=band(-38, 172), lean=(1, 2)), tf(2, an=band(-55, -175), lean=(0, 1)), tf(3, an=band(-65, -155)), tf(0), tf(1)]
    bux = [None, 'squint', 'squint', 'squint', None, None, None, None, None, None]
    UP = dict(an=band(-125, -175))
    tu = [tf(0), tf(1, **UP), tf(2, **UP), tf(3, **UP), tf(0, bob=(12, 13, 12), lean=(1, 3), an=band(-135, -178)), tf(1, bob=(12, 13, 12), lean=(1, 3), an=band(-135, -178)),
          tf(2, bob=(11, 12, 11), lean=(0, 2), an=band(-80, -160)), tf(3), tf(0), tf(1)]
    tux = [None, None, None, None, 'pain', 'pain', 'squint', None, None, None]
    HX = A.get('hx', [36, 45])
    fx_u = {'rule': "a hit star at the rider's thigh as the elbow lands", 'top': True, 'frames': [
        {'frame': 4, 'splash': [{'pattern': 'hitStar', 'at': HX}]}, {'frame': 5, 'splash': [{'pattern': 'strain', 'at': [HX[0] + 1, HX[1] - 2]}]}]}
    make('mountBottomElbow', Bt, bu, partner='mountBottomElbowHit', status='Elbow Strike from the bottom of Mount, paired with mountBottomElbowHit; revisit 2026-10-16',
         intent="Muay Thai Elbow Strike from under Mount (Positional Rules: Both), a 12-to-6 elbow (user ruling 2026-10-15; revisited 2026-10-16): from the mountBottom idle the mounted fighter raises the near upper arm straight up so the elbow points at 12 o'clock with the fist folded down by the ear, holds the chamber, then chops the elbow straight down onto the rider's thigh with the fist trailing; the striking arm is drawn over the rider so it reads the whole way.",
         clips={'rule': 'plays from mountBottom; the top fighter plays mountBottomElbowHit; returns to mountBottom', 'mountBottomElbow': {'frames': list(range(10)), 'fps': 12, 'next': 'mountBottom'}},
         ev=events(10, [4], 'Elbow Strike', 'Accuracy-based Bleed DoT'), expr=bux, order=ORDER_BA,
         rule='paired Mount move: bottom (W) chops the elbow down 12-to-6 over the rider, top (E) takes it on the thigh')
    make('mountBottomElbowHit', Tx, tu, partner='mountBottomElbow', status='top side of the bottom Elbow Strike, paired with mountBottomElbow; revisit 2026-10-16',
         intent="The top fighter's side of the 12-to-6 bottom Elbow Strike: holds the Mount while the elbow chambers, then the thigh is hit and the body dips and flinches (pain eyes, hit star drawn over both fighters), then settles into the mountTop idle.",
         clips={'rule': 'plays on the top fighter when the mounted fighter plays mountBottomElbow; returns to mountTop', 'mountBottomElbowHit': {'frames': list(range(10)), 'fps': 12, 'next': 'mountTop'}},
         fx=fx_u, expr=tux, order=ORDER_BA, rule='paired Mount move: bottom (W) chops the elbow down 12-to-6, top (E) takes it')
print("ok")

# ===== Arm bar from the top =====
BA = A.get('ba', -120); AN, AE = A.get('an', [-60, -80]); FN, FE = A.get('af', [-56, -76])
BOB = tuple(A.get('bob', [14, 14, 15])); LN = tuple(A.get('lean', [2, 12]))
G = dict(bob=BOB, lean=LN, an=band(AN, AE), af=band(FN, FE))
G2 = dict(bob=BOB, lean=(LN[0], LN[1] - 2), an=band(AN + 6, AE + 6), af=band(FN + 6, FE + 6))   # crank: pulls the wrist back toward himself
at = [tf(0), tf(1, bob=(11, 11, 12), lean=(1, 4), an=band(-50, -70), af=band(-45, -65)),
      tf(2, bob=A.get('bob2', [10, 10, 11]), lean=tuple(A.get('lean2', [1, 2])), an=band(AN - 10, AE - 10), af=band(FN - 10, FE - 10)),
      tf(3, **G), tf(0, **G), tf(1, **G2), tf(2, **G), tf(3, **G2), tf(0, **G), tf(1, **G2)]
TR = band(BA, BA); TR2 = band(BA + 4, BA + 4)
ab = [tf(0), tf(1, an=band(-95, -150), af=band(-70, -150)), tf(2, an=band(BA - 15, BA - 25), af=band(-80, -140)),
      tf(3, an=TR, af=band(-40, -60)), tf(0, an=TR, af=band(-38, -58)), tf(1, an=TR2, af=band(-42, -62)), tf(2, an=TR, af=band(-38, -58)),
      tf(3, an=TR2, af=band(-42, -62)), tf(0, an=TR, af=band(-38, -58)), tf(1, an=TR2, af=band(-42, -62))]
abx = [None, 'squint', 'pain', 'pain', 'pain', 'pain', 'squint', 'pain', 'squint', 'pain']
SX = A.get('sx', [14, 44])
fx_ab = {'rule': 'strain marks at the locked elbow while the arm bar is cranked', 'top': True, 'frames': [{'frame': k, 'splash': [{'pattern': 'strain', 'at': SX}]} for k in (5, 7, 9)]}
make('mountArmbar', T, at, partner='mountArmbarHit', status='Arm bar from the top of Mount, paired with mountArmbarHit; revisit 2026-10-16',
     intent="Jiu-Jitsu Arm bar from the top of Mount (Positional Rules: Both; Maintained Submission; Cripple), per user ruling 2026-10-15 (revisited 2026-10-16): the top fighter stays mounted, catches the near wrist with both hands and sits back, pulling the straightened arm up toward his chest (user 2026-10-16: pull backward on the arm instead of leaning forward), cranking it with pulses of leaning further back; frames 6-9 loop while the submission is maintained, then the pair returns to the Mount idles.",
     clips={'rule': 'plays from mountTop; the mounted fighter plays mountArmbarHit; loops armbarHold while the Maintained Submission holds, then mountTop',
            'mountArmbar': {'frames': [0, 1, 2, 3, 4, 5], 'fps': 12, 'next': 'armbarHold'}, 'armbarHold': {'frames': [6, 7, 8, 9], 'fps': 6, 'loop': True, 'next': 'mountTop'}},
     ev=events(10, [5], 'Arm bar', 'Cripple 2 rounds (DC13); Maintained Submission'),
     rule="paired Mount move: top (E) sits back and pulls the straight arm up toward himself, bottom (W) has the arm trapped")
make('mountArmbarHit', Bt, ab, partner='mountArmbar', status='mounted side of the top Arm bar, paired with mountArmbar; revisit 2026-10-16',
     intent="The mounted fighter's side of the top Arm bar: the near arm is caught at the wrist and pulled straight up toward the rider while the far hand pushes at the rider's hip to defend, pain eyes and strain marks at the elbow on each crank; frames 6-9 loop (armbarTrapped) while the submission is maintained.",
     clips={'rule': 'plays on the mounted fighter when the top plays mountArmbar; loops armbarTrapped, then mountBottom',
            'mountArmbarHit': {'frames': [0, 1, 2, 3, 4, 5], 'fps': 12, 'next': 'armbarTrapped'}, 'armbarTrapped': {'frames': [6, 7, 8, 9], 'fps': 6, 'loop': True, 'next': 'mountBottom'}},
     fx=fx_ab, expr=abx, rule='paired Mount move: top (E) sits back pulling the arm, bottom (W) has the arm trapped')
# run: python3 revisit_elbow_armbar.py '{"ba":-78,"an":[-62,-62],"af":[-58,-58],"bob":[10,10,11],"lean":[-1,-4],"lean2":[0,0],"sx":[23,45]}'
# approved 2026-10-16 (pull-back arm bar): relabel after regenerating
for _st in ('mountArmbar', 'mountArmbarHit'):
    _s = load(D + _st + '.json'); _s['status'] = _s['status'].replace('E/W candidate 2026-10-15', 'E/W approved by user 2026-10-16').replace(', awaiting user approval', '').replace('; revisit 2026-10-16', '; pull-back redesign approved by user 2026-10-16'); save(_s, D + _st + '.json')
