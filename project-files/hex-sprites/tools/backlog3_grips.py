"""run after rendering mountTopTantoGuard and mountKnife (needs their arms.png); then node tools/character-weapon.mjs male <state>"""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
exec(open(os.path.join(os.path.dirname(__file__), 'griplib.py')).read())
from fistsnap import fists
# Christopher 2026-10-16: seat the tanto in the stance fist (the forward fist's centre, following the arm bob); blade down at the mounted fighter
grips('mountTopTantoGuard', [-55] * 4)
_s = json.load(open(D + 'mountTopTantoGuard.json'))
GUARD = [[48, 42], [48, 41], [48, 42], [48, 43]]
for k, g in enumerate(GUARD): _s['weapons'][0]['E'][k]['grip'] = g
json.dump(_s, open(D + 'mountTopTantoGuard.json', 'w'), indent=2); open(D + 'mountTopTantoGuard.json', 'a').write('\n')
# the strike keeps the stance's blade line (-55, forward and down at the mounted fighter) through the raise and turns straight down (-85) on each stab;
# frames 0 and 10 are the stance frame 0 exactly; the rest snap to the rendered fist
grips('mountKnife', [-55, -55, -55, -55, -82, -85, -55, -82, -85, -60, -55])
_s = json.load(open(D + 'mountKnife.json')); F = fists('mountKnife')
for k, w in enumerate(_s['weapons'][0]['E']):
    if k in (0, 10): w['grip'] = GUARD[0]
    elif k not in (4, 5, 7, 8): w['grip'] = F[k]   # stab frames keep the wrist-snapped grip: the arm points straight down, so the fist centre is off the band
json.dump(_s, open(D + 'mountKnife.json', 'w'), indent=2); open(D + 'mountKnife.json', 'a').write('\n')
