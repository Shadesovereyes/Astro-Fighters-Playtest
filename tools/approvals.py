"""Approval records for the grappling batch candidates (thread "Animate new grappling escapes and transitions (part 2)").
Generators call stamp(spec) after build(); running this file patches the saved specs and rendered animation.json in place."""
import json, re, sys
D = '/home/user/astro-fighters-playtest/production/source/characters/anim/male/'
APPROVED = {  # move base name -> (time ET, version); the partner '<name>Hit' state shares it
    'clinchDisengage': ('2026-11-29 18:29 ET', 'v1'), 'clinchDuckUnder': ('2026-11-29 18:29 ET', 'v1'), 'feintJab': ('2026-11-29 18:29 ET', 'v1'),
    'backControlPeel': ('2026-11-29 18:29 ET', 'v3'),
    'sideControlReversal': ('2026-11-30 10:00 ET', 'v7'),
    'sideControlHipEscape': ('2026-11-30 10:10 ET', 'v1'),
    'sideControlMuscleOut': ('2026-11-30 12:13 ET', 'v2.1'),
    'mountTakeTheBack': ('2026-11-30 12:14 ET', 'v3.1'),
    'mountMuscleOut': ('2026-11-30 12:14 ET', 'v2.5'),
    'backControlEscapeToTop': ('2026-12-02 10:40 ET', 'v1'),
    'backControlShoulderWalk': ('2026-12-02 10:40 ET', 'v1'),
    'backControlStandUp': ('2026-12-02 10:40 ET', 'v1'),
    'backControlSitOut': ('2026-12-28 13:18 ET', 'v1'),   # 'approved wire in' after Switch v3.2; Sit-Out v1 'correct for the most part'
    'backControlSwitch': ('2026-12-28 13:18 ET', 'v3.2'),
    'backControlBackEscape': ('2026-12-02 10:40 ET', 'v1'),
    'backControlBreakFree': ('2026-12-02 10:40 ET', 'v1'),
    'mountElbowKnee': ('2026-12-02 10:40 ET', 'v1'),
    'mountUpa': ('2026-12-02 10:40 ET', 'v1'),
    'guardStackPass': ('2026-12-02 10:40 ET', 'v1'),
    'guardSitUpSingle': ('2026-12-02 10:40 ET', 'v1'),
    'guardSeatedArmDrag': ('2026-12-02 10:40 ET', 'v1'),
    'clinchStandingArmDrag': ('2026-12-02 10:40 ET', 'v1'),
    'backClinchSitToBack': ('2026-12-02 10:40 ET', 'v1'),
    'backClinchMatReturn': ('2026-12-02 10:40 ET', 'v1'),
    'backClinchSitToGuard': ('2026-12-02 10:40 ET', 'v1'),
    'backClinchShoulderSlip': ('2026-12-02 10:40 ET', 'v1'),
    'backClinchStandingSwitch': ('2026-12-02 10:40 ET', 'v1'),
    'sideControlScrambleOut': ('2026-12-02 10:40 ET', 'v1'),
    'sideControlShrimpGuard': ('2026-12-02 10:40 ET', 'v1'),
    'backClinchHold': ('2026-12-02 10:40 ET', 'v1'),
    'backClinchHeld': ('2026-12-02 10:40 ET', 'v1'),
    'backClinchTurnIn': ('2026-11-29 18:45 ET', 'v1'), 'clinchTaiSabaki': ('2026-11-29 18:45 ET', 'v1'),
    'backClinchTurnInThrow': ('2026-11-29 18:45 ET', 'v1'), 'backClinchTurningElbow': ('2026-11-29 18:45 ET', 'v1'),
}
# frames where long hair falls follow the head with no lag: the first two upright frames after lying (the lag otherwise
# drags the falls from the lying pose and they fly up above the head; Christopher 2026-11-30 long-hair note)
NOLAG = {'guardSitUpSingle': [2, 3, 4, 5], 'guardSeatedArmDrag': [2, 3, 4, 5], 'mountTakeTheBackHit': [7, 8], 'sideControlScrambleOut': [3, 4], 'sideControlScrambleOutHit': [5, 6]}
def rec(state):
    base = state[:-3] if state.endswith('Hit') and state[:-3] in APPROVED else state
    return APPROVED.get(base)
def stamp(s):
    if s['state'] in NOLAG: s.setdefault('overlays', {})['noLagFrames'] = NOLAG[s['state']]
    r = rec(s['state'])
    if not r: return s
    at, v = r
    s['status'] = re.sub(r'^E/W candidate v[\d.]+ \d{4}-\d\d-\d\d \((.*)\), awaiting user approval', r'E/W APPROVED by user %s (%s) (\1)' % (at, v), s['status'])
    s['approved'] = {'by': 'Christopher', 'at': '%s (%s)' % (at, v), 'directions': ['E', 'W']}
    return s
if __name__ == '__main__':
    for base in APPROVED:
        for st in (base, base + 'Hit'):
            try: s = json.load(open(D + st + '.json'))
            except FileNotFoundError: continue
            stamp(s); json.dump(s, open(D + st + '.json', 'w'), indent=2)
            try:
                a = json.load(open(D + st + '/animation.json')); a['status'] = s['status']; json.dump(a, open(D + st + '/animation.json', 'w'), indent=2)
            except FileNotFoundError: pass
            print(st, '|', s['status'])
