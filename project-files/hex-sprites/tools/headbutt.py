import sys, os, copy
sys.path.insert(0, os.path.dirname(__file__))
from mountmoves import make, events, tf, band, T, Bt, D
P = [int(v) for v in os.environ.get('HBP', '15 22 16 16 6').split()]  # top bob dy/head/arms, top head lean, bottom head lift
TB, TH, TA, TL, BL = P
# ============ Headbutt from the bottom of Mount ============
hb = [tf(0), tf(1, an=band(-100, -150), af=band(-95, -145)), tf(2, lean=(0, -1), an=band(-85, -125), af=band(-80, -120)),
      tf(3, lean=(0, BL), an=band(-75, -110), af=band(-70, -105)), tf(0, lean=(0, BL - 1), an=band(-75, -110), af=band(-70, -105)),
      tf(1, lean=(0, 2), an=band(-85, -150), af=band(-80, -145)), tf(2), tf(3)]
hbx = [None, None, 'squint', 'squint', 'squint', None, None, None]
ht = [tf(0), tf(1, bob=(11, 12, 11), lean=(1, 5)), tf(2, bob=(TB - 2, TH - 4, TA - 2), lean=(2, TL - 4)),
      tf(3, bob=(TB, TH, TA), lean=(2, TL)), tf(0, bob=(11, 11, 12), lean=(0, -2)),
      tf(1, bob=(10, 10, 11), lean=(0, 1)), tf(2), tf(3)]
htx = [None, 'squint', 'squint', 'pain', 'pain', 'squint', None, None]
HX, HY = [int(v) for v in os.environ.get('HBF', '54 38').split()]
fx_h = {'rule': 'a hit star where the heads meet', 'frames': [
    {'frame': 3, 'splash': [{'pattern': 'hitStar', 'at': [HX, HY]}]}, {'frame': 4, 'splash': [{'pattern': 'strain', 'at': [HX - 2, HY - 6]}]}]}
R = 'paired Mount move: bottom (W) grabs the collar, pulls the top fighter down and lifts the head into the face; top (E) takes it'
make('mountBottomHeadbutt', Bt, hb, partner='mountBottomHeadbuttHit', status='Headbutt from the bottom of Mount, paired with mountBottomHeadbuttHit',
     intent='Headbutt from under Mount (user request 2026-10-16: thrown by the bottom fighter): from the mountBottom idle the mounted fighter grabs the top fighter\'s collar with both hands, yanks the top fighter down and lifts the head off the ground into the top fighter\'s face, then lies back and frames again.',
     clips={'rule': 'plays from mountBottom; the top fighter plays mountBottomHeadbuttHit; returns to mountBottom', 'mountBottomHeadbutt': {'frames': list(range(8)), 'fps': 12, 'next': 'mountBottom'}},
     ev=events(8, [3], 'Headbutt', 'per the abilities sheet'), expr=hbx, rule=R)
make('mountBottomHeadbuttHit', T, ht, partner='mountBottomHeadbutt', status='top side of the bottom Headbutt, paired with mountBottomHeadbutt',
     intent="The top fighter's side of the bottom Headbutt: dragged forward and down by the collar, the face meets the rising head (pain eyes, hit star), the head snaps back up, then settles into the mountTop idle.",
     clips={'rule': 'plays on the top fighter when the mounted fighter plays mountBottomHeadbutt; returns to mountTop', 'mountBottomHeadbuttHit': {'frames': list(range(8)), 'fps': 12, 'next': 'mountTop'}},
     fx=fx_h, expr=htx, rule=R)
print('ok')
