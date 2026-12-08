"""Leg anatomy check (Christopher 2026-12-08: no knee bending the wrong way). For every kick-construction leg pose
(hip, knee, ankle) in universal.POSES, seen facing E, the shin must fold toward the hamstring side of the thigh line:
cross(thigh, shin) >= -TOL (a near-straight leg may sit a pixel past the line). Prints the poses that fail.
Run: python3 tools/leg_anatomy.py [pose ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mt_sheet, universal as U   # mt_sheet registers its poses
TOL = 20
bad = []
for p in U.POSES:
    if 'ankle' not in p or (sys.argv[1:] and p['name'] not in sys.argv[1:]): continue
    tx, ty = p['kneeX'] - p['hipX'], p['kneeRow'] - p['hipRow']; sx, sy = p['ankle'][0] - p['kneeX'], p['ankle'][1] - p['kneeRow']
    cr = tx * sy - ty * sx
    if cr < -TOL: bad.append((p['name'], cr))
for n, cr in bad: print('KNEE BENDS THE WRONG WAY', n, cr)
sys.exit(1 if bad else 0)
