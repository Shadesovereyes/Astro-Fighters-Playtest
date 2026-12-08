"""Balance sheet v1 Boxing strikes (Geoffrey's sheet, 2026-12-06; thread "Animate balance sheet moves", 2026-12-07):
own clips for the sheet's Boxing moves that borrowed jab+cross / boxUppercut / boxHaymaker / boxBodyShot.
Same builder as standins.py (astro.py spec over universal.py). From and back to the approved boxing guard; W mirrors E;
E/W first, S/N after approval. Effects white/neutral. Targets hold their guard until the impact frame. Impact frames carry
no smear, are held (the impact pose is repeated on the next frame) and show a white star at the contact point.
Power Jab/Cross/Hook/Uppercut reuse their base clip (sheet power tier, not a new motion); Loma/Peek-a-Boo Step wait for
the tile-step rider.

Run: python3 tools/boxing_sheet.py [state] ; node tools/character-posed.mjs male <state> ; python3 tools/stances.py --outline <state> ;
     python3 tools/boxing_sheet.py --fx <state>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import standins   # registers the stand-in leg poses (sp-drive, sp-load, ml-dip, im-step)
import astro
from universal import band, g, LOW

STAT = 'CANDIDATE 2026-12-07 v1 (balance sheet Boxing; E/W; W mirrors E; S/N to author after approval)'
DRIVE = dict(ln='sp-drive-rear', lf='sp-drive-lead')
LOAD = dict(ln='sp-load-rear', lf='sp-load-lead')
STEP = dict(ln='im-step-rear', lf='im-step-lead')
DIP = dict(ln='ml-dip-rear', lf='ml-dip-lead')
GN, GF = band(-20, 212), band(-45, 222)    # guard arms: near = rear hand, far = lead hand
RN, RF = band(-55, 230), band(-50, 235)    # coming back to the guard
JAB = band(-93, -93)                       # lead arm fully out at chin height
CROSS = band(-92, -92)
STR = ['strain']

def tgt(ab, act, state='hitReact'):
    return {'targetState': {'rule': '%s: on the impact frame (%d) and not before, the target plays %s once, then its idle; before it the target holds its plain guard' % (ab, act, state), 'state': state}}

def clip(ab, act, intent, frames, faces, hitbox, dmg, star, rm, fps=12):
    """star: {frame: [(pattern, hand|farhand, dx, dy)]}; the impact pose is frame act and act+1 (the hold)"""
    return (ab, act, intent, frames, faces, None,
            dict(fps=fps, hitbox=hitbox, damage=dmg, rm=rm, extra=tgt(ab, act), anchored=star))

HEAD, BODY = [42, 22, 12, 8], [42, 30, 12, 8]
S = lambda k, hand, dx=4, dy=-1, big='star6': {k: [(big, hand, dx, dy)], k + 1: [('star3', hand, dx + 1, dy - 1)]}

CLIPS = {
 # ---- straights -------------------------------------------------------------------------------------------------
 'boxJab': clip('Jab', 2,
  'Jab (Boxing, sheet Straight family): the lead hand alone. From the guard the lead shoulder rolls forward and the lead fist snaps straight out at chin height, the rear glove staying on the chin; it lands (white snap at the lead fist), holds a beat and snaps straight back to the guard.',
  [g(), g(af=band(-75, -120), lean=(0, 3)), g(af=JAB, lean=(1, 4), root=(1, 0)), g(af=JAB, lean=(1, 4)),
   g(af=RF, lean=(0, 3), root=(-1, 0)), g()],
  [None, None, 'squint', 'squint', None, None], HEAD, 'light', S(2, 'farhand'), 'E: +1 in, -1 back (net 0)'),
 'boxCross': clip('Cross', 2,
  'Cross (Boxing, sheet Straight family): the rear hand alone. From the guard the rear heel lifts and the hips turn through as the rear fist drives straight down the centre line at chin height, the lead glove pulling back to the chin; it lands (white burst), holds and returns to the guard.',
  [g(), g(an=band(-8, 205), lean=(0, 3), **DRIVE), g(an=CROSS, af=GF, bob=(2, 2, 2), lean=(1, 5), root=(1, 0), **DRIVE),
   g(an=CROSS, af=GF, bob=(2, 2, 2), lean=(1, 5), **DRIVE), g(an=RN, lean=(0, 3), root=(-1, 0)), g()],
  [None, 'squint', 'strain', 'strain', 'squint', None], HEAD, 'medium', S(2, 'hand'), 'E: +1 in, -1 back (net 0)'),
 'boxDoubleJab': clip('Double Jab', 4,
  'Double Jab (Boxing): two lead jabs on one step. The first jab goes out half length (a range-finder, a small tick at the fist), comes back only to the cheek, and the second snaps out full length as the lead foot slides in; the second lands (white snap), holds and both feet slide back into the guard.',
  [g(), g(af=band(-88, -105), lean=(0, 3)), g(af=band(-60, 230), lean=(0, 3)),
   g(af=band(-80, -115), lean=(1, 3), **STEP), g(af=JAB, lean=(1, 5), root=(2, 0), **STEP), g(af=JAB, lean=(1, 5), **STEP),
   g(af=RF, lean=(0, 3), root=(-2, 0)), g()],
  [None, None, 'squint', 'squint', 'strain', 'strain', None, None], HEAD, 'light',
  {1: [('star3', 'farhand', 1, -1)], **S(4, 'farhand')}, 'E: +2 the slide in, -2 back (net 0)'),
 'boxStepInJab': clip('Step-In Jab', 3,
  'Step-In Jab (Boxing): the lead foot stamps a long stride in as the jab fires, closing distance; the whole body travels behind the fist, lands (white snap), holds and pushes back off the lead foot into the guard.',
  [g(), g(af=band(-70, -125), bob=(2, 2, 2), lean=(1, 3), **DIP), g(af=band(-88, -100), lean=(1, 4), root=(3, 0), **STEP),
   g(af=JAB, bob=(2, 2, 2), lean=(2, 6), root=(2, 0), **STEP), g(af=JAB, bob=(2, 2, 2), lean=(2, 6), **STEP),
   g(af=RF, lean=(0, 3), root=(-3, 0)), g(root=(-2, 0))],
  [None, 'squint', 'strain', 'strain', 'strain', None, None], HEAD, 'light', S(3, 'farhand'), 'E: +3 +2 the stride, -3 -2 back (net 0)'),
 'boxUpJab': clip('Up Jab', 3,
  'Up Jab (Boxing): thrown from a crouch. The fighter dips low behind the rear glove, then the lead fist shoots up and out on a rising line under the opponent\'s guard to the chin as the knees straighten; it lands (white snap), holds and settles back into the guard.',
  [g(), g(af=band(-45, -150), bob=(4, 4, 4), lean=(2, 6), **LOW), g(af=band(-95, -120), bob=(3, 3, 3), lean=(2, 5), root=(1, 0), **LOW),
   g(af=band(-118, -118), bob=(1, 1, 1), lean=(1, 3)), g(af=band(-118, -118), bob=(1, 1, 1), lean=(1, 3)),
   g(af=RF, root=(-1, 0)), g()],
  [None, 'squint', 'strain', 'strain', 'squint', None, None], [42, 16, 12, 8], 'light', S(3, 'farhand'), 'E: +1 in, -1 back (net 0)'),
 'boxLongJab': clip('Long Jab', 2,
  'Long Jab (Boxing): a range jab. The fighter leans its weight over the lead leg, rear heel up, lead shoulder hiding the chin, and the jab goes out to full reach a pixel past an ordinary jab; it lands (white snap), holds and the fighter rocks back onto the rear leg into the guard.',
  [g(), g(af=band(-80, -112), lean=(1, 4), **DRIVE), g(af=band(-96, -96), bob=(2, 2, 2), lean=(2, 7), root=(2, 0), **DRIVE),
   g(af=band(-96, -96), bob=(2, 2, 2), lean=(2, 7), **DRIVE), g(af=RF, lean=(0, 2), root=(-2, 0)), g()],
  [None, None, 'squint', 'squint', None, None], [44, 22, 12, 8], 'light', S(2, 'farhand'), 'E: +2 lean in, -2 back (net 0)'),
 'boxBodyJab': clip('Body Jab', 2,
  'Body Jab (Boxing, drains stamina): the fighter drops its level, knees bending and head behind the rear glove, and spears the lead fist straight into the solar plexus; it lands (white thud low), holds and comes back up into the guard.',
  [g(), g(af=band(-65, -100), bob=(4, 4, 4), lean=(2, 6), **LOW), g(af=band(-82, -82), bob=(5, 5, 5), lean=(2, 8), root=(1, 0), **LOW),
   g(af=band(-82, -82), bob=(5, 5, 5), lean=(2, 8), **LOW), g(af=RF, bob=(2, 2, 3), lean=(1, 4), root=(-1, 0)), g()],
  [None, 'squint', 'strain', 'strain', 'squint', None], BODY, 'light', S(2, 'farhand', 4, 0), 'E: +1 in, -1 back (net 0)'),
 'boxPullCounter': clip('Pull Counter', 3,
  'Pull Counter (Boxing): the fighter sways its upper body back over the rear leg, out of reach, lead hand low, then fires the rear cross straight back down the line as it rocks forward; it lands (white burst), holds and settles into the guard.',
  [g(), g(af=band(-30, -60), bob=(1, 1, 1), lean=(-2, -3), root=(-1, 0), **LOAD), g(af=band(-30, -60), bob=(1, 1, 1), lean=(-2, -4), **LOAD),
   g(an=CROSS, af=GF, bob=(2, 2, 2), lean=(1, 5), root=(2, 0), **DRIVE), g(an=CROSS, af=GF, bob=(2, 2, 2), lean=(1, 5), **DRIVE),
   g(an=RN, lean=(0, 3), root=(-1, 0)), g()],
  [None, None, 'squint', 'strain', 'strain', None, None], HEAD, 'medium', S(3, 'hand'), 'E: -1 sway back, +2 rock in, -1 back (net 0)'),
 'boxCrossCounter': clip('Cross Counter', 2,
  'Cross Counter (Boxing): the fighter slips its head off the line to the outside, lead arm extended low as if parrying a jab, and the rear cross comes over the top of that arm on a slight downward line to the jaw; it lands (white burst), holds and returns to the guard.',
  [g(), g(af=band(-80, -95), bob=(2, 2, 2), lean=(2, 4), **DRIVE), g(an=band(-108, -82), af=band(-70, -85), bob=(3, 3, 3), lean=(2, 7), root=(1, 0), **DRIVE),
   g(an=band(-108, -82), af=band(-70, -85), bob=(3, 3, 3), lean=(2, 7), **DRIVE), g(an=RN, af=RF, lean=(0, 3), root=(-1, 0)), g()],
  [None, 'squint', 'strain', 'strain', 'squint', None], HEAD, 'medium', S(2, 'hand'), 'E: +1 in, -1 back (net 0)'),
 # ---- hooks -----------------------------------------------------------------------------------------------------
 'boxLeadHook': clip('Lead Hook', 2,
  'Lead Hook (Boxing, sheet Curve family): the lead hip and shoulder turn in and the lead arm comes round level at chin height, elbow up and bent square, fist knuckles forward; it lands (white burst), holds and unwinds into the guard.',
  [g(), g(af=band(-55, -150), lean=(0, 3), **LOAD), g(af=band(-92, -118), bob=(2, 2, 2), lean=(1, 5), root=(1, 0), **DRIVE),
   g(af=band(-94, -128), bob=(2, 2, 2), lean=(1, 5), **DRIVE), g(af=RF, lean=(0, 3), root=(-1, 0)), g()],
  [None, 'squint', 'strain', 'strain', None, None], HEAD, 'medium', S(2, 'farhand'), 'E: +1 in, -1 back (net 0)'),
 'boxRearHook': clip('Rear Hook', 3,
  'Rear Hook (Boxing): the rear fist dips back as the hips coil, then swings round level at chin height, elbow up and bent, the rear heel lifting as the hips turn through; it lands (white burst), holds and returns to the guard.',
  [g(), g(an=band(-5, 215), lean=(0, 1), **LOAD), g(an=band(-75, -140), bob=(2, 2, 2), lean=(1, 4), **DRIVE),
   g(an=band(-93, -118), bob=(2, 2, 2), lean=(1, 6), root=(1, 0), **DRIVE), g(an=band(-95, -126), bob=(2, 2, 2), lean=(1, 6), **DRIVE),
   g(an=RN, lean=(0, 3), root=(-1, 0)), g()],
  [None, 'squint', 'strain', 'strain', 'strain', None, None], HEAD, 'medium', S(3, 'hand'), 'E: +1 in, -1 back (net 0)'),
 'boxShovelHook': clip('Shovel Hook', 2,
  'Shovel Hook (Boxing): half hook, half uppercut. The fighter sinks onto the lead side and the lead fist digs in on a 45-degree upward angle, elbow tucked against the hip, under the ribs; it lands (white thud), holds and rises into the guard.',
  [g(), g(af=band(-30, -100), bob=(3, 3, 3), lean=(1, 5), **LOW), g(af=band(-68, -128), bob=(4, 4, 4), lean=(2, 7), root=(1, 0), **LOW),
   g(af=band(-68, -128), bob=(4, 4, 4), lean=(2, 7), **LOW), g(af=RF, bob=(2, 2, 2), lean=(1, 3), root=(-1, 0)), g()],
  [None, 'squint', 'strain', 'strain', 'squint', None], [42, 28, 12, 8], 'medium', S(2, 'farhand', 4, 0), 'E: +1 in, -1 back (net 0)'),
 'boxCheckHook': clip('Check Hook', 2,
  'Check Hook (Boxing, counter): as the opponent rushes in the fighter throws the lead hook while pivoting back and away on the lead foot, the body turning out of the line; it lands (white burst) as the fighter is already moving back, holds and settles a step back into the guard, then steps back to its tile.',
  [g(), g(af=band(-60, -150), bob=(1, 1, 1), lean=(0, 2), **LOAD), g(af=band(-92, -120), bob=(2, 2, 2), lean=(0, 3), root=(-1, 0), **LOAD),
   g(af=band(-94, -130), bob=(2, 2, 2), lean=(-1, 2), root=(-1, 0), **LOAD), g(af=RF, root=(1, 0)), g(root=(1, 0))],
  [None, 'squint', 'strain', 'strain', None, None], HEAD, 'medium', S(2, 'farhand'), 'E: -1 -1 pivoting away, +1 +1 back to the tile (net 0)'),
 'boxPivotHook': clip('Pivot Hook', 3,
  'Pivot Hook (Boxing): the fighter steps the lead foot across and swings its whole body round behind a wide lead hook, rear foot dragging, so the hook arrives from an angle; it lands (white burst), holds and the fighter steps back into the guard.',
  [g(), g(af=band(-50, -150), bob=(2, 2, 2), lean=(0, 2), **STEP), g(af=band(-80, -150), bob=(2, 2, 2), lean=(1, 4), root=(2, 0), **STEP),
   g(af=band(-96, -112), bob=(3, 3, 3), lean=(2, 7), root=(1, 0), **DRIVE), g(af=band(-98, -120), bob=(3, 3, 3), lean=(2, 7), **DRIVE),
   g(af=RF, lean=(0, 3), root=(-2, 0)), g(root=(-1, 0))],
  [None, 'squint', 'strain', 'strain', 'strain', None, None], HEAD, 'medium', S(3, 'farhand'), 'E: +2 +1 the step and swing, -2 -1 back (net 0)'),
 'boxBodyRip': clip('Body Rip', 3,
  'Body Rip (Boxing, drains stamina): the fighter bends at the knees to the opponent\'s rib height and rips the rear hook into the liver side, elbow tight to the hip, rear heel turning out; it lands (white thud), holds and comes back up into the guard.',
  [g(), g(an=band(-10, 205), bob=(3, 3, 3), lean=(1, 4), **LOW), g(an=band(-62, -110), bob=(5, 5, 5), lean=(2, 8), **LOW),
   g(an=band(-80, -112), bob=(5, 5, 5), lean=(2, 9), root=(1, 0), **LOW), g(an=band(-80, -112), bob=(5, 5, 5), lean=(2, 9), **LOW),
   g(an=RN, bob=(2, 2, 2), lean=(1, 4), root=(-1, 0)), g()],
  [None, 'squint', 'strain', 'strain', 'strain', 'squint', None], BODY, 'medium', S(3, 'hand', 4, 0), 'E: +1 in, -1 back (net 0)'),
 # ---- curve / power shots --------------------------------------------------------------------------------------
 'boxOverhand': clip('Overhand', 3,
  'Overhand (Boxing): the fighter dips its head forward and off the line, and the rear fist loops up and over the top, travelling down onto the side of the head on a falling arc; it lands (white burst), holds and returns to the guard.',
  [g(), g(an=band(10, -160), bob=(2, 2, 2), lean=(1, 4), **LOAD), g(an=band(-150, -100), bob=(3, 3, 3), lean=(2, 6), **DRIVE),
   g(an=band(-118, -70), bob=(4, 4, 4), lean=(2, 8), root=(1, 0), **DRIVE), g(an=band(-112, -62), bob=(4, 4, 4), lean=(2, 8), **DRIVE),
   g(an=RN, lean=(0, 3), root=(-1, 0)), g()],
  [None, 'squint', 'strain', 'strain', 'strain', None, None], HEAD, 'heavy', S(3, 'hand', 4, 0, 'star9'), 'E: +1 in, -1 back (net 0)'),
 'boxLoopingHook': clip('Looping Hook', 3,
  'Looping Hook (Boxing): a wide, almost straight-armed rear hook. The rear arm swings far back at shoulder height, then sweeps round in a long flat arc to the jaw; it lands (white burst), holds and the fighter pulls back into the guard.',
  [g(), g(an=band(50, -110), bob=(1, 1, 1), lean=(-1, -1), **LOAD), g(an=band(-40, -120), bob=(2, 2, 2), lean=(1, 3), **DRIVE),
   g(an=band(-98, -108), bob=(2, 2, 2), lean=(2, 6), root=(1, 0), **DRIVE), g(an=band(-100, -114), bob=(2, 2, 2), lean=(2, 6), **DRIVE),
   g(an=RN, lean=(0, 3), root=(-1, 0)), g()],
  [None, 'squint', 'strain', 'strain', 'strain', None, None], HEAD, 'heavy', S(3, 'hand', 4, -1, 'star9'), 'E: +1 in, -1 back (net 0)'),
 'boxCorkscrewHook': clip('Corkscrew Hook', 3,
  'Corkscrew Hook v5 (Christopher 2026-12-07 16:41 ET brief: a hook path with an inward forearm twist; in profile it reads by hip and torso rotation, elbow elevation and the wrist turn): from the guard the fighter coils, lead shoulder rolling in and hips loading back; the lead elbow flares up and out to shoulder height, arm bent in a sharp L; the hips and chest then whip round toward the camera (the torso turned to the viewer on the impact frames, tools/shoulder_twist.py) as the lead fist snaps in across the fighter\'s own centreline in front of the chin, forearm turned over thumb-down; it lands (white burst), holds and unwinds back into the guard side-on.',
  [g(), g(af=band(-40, -140), bob=(1, 1, 1), lean=(-1, 1), **LOAD), g(af=band(-100, -160), bob=(2, 2, 2), lean=(0, 3), **LOAD),
   g(af=band(-100, 110), bob=(2, 2, 2), lean=(1, 5), root=(1, 0), **DRIVE), g(af=band(-100, 110), bob=(2, 2, 2), lean=(1, 5), **DRIVE),
   g(af=RF, lean=(0, 3), root=(-1, 0)), g()],
  [None, 'squint', 'strain', 'strain', 'strain', None, None], HEAD, 'heavy', S(3, 'farhand', 2, -1, 'star9'), 'E: +1 in, -1 back (net 0); then tools/glove_flip.py boxCorkscrewHook 4 5 (thumb-down turn)'),
 'boxGazellePunch': clip('Gazelle Punch', 3,
  'Gazelle Punch (Boxing): the fighter sinks deep into its knees, then springs up and forward off both feet behind a rising lead hook that travels from the hip up to the chin; it lands (white burst) at the top of the spring, holds, and drops back into the guard.',
  [g(), g(af=band(-20, -80), bob=(6, 6, 6), lean=(2, 7), **DIP), g(af=band(-60, -150), bob=(1, 1, 1), lean=(2, 6), root=(2, 0), **STEP),
   g(af=band(-108, -135), bob=(-1, -1, -1), lean=(2, 5), root=(2, 0), **STEP), g(af=band(-108, -135), bob=(-1, -1, -1), lean=(2, 5), **STEP),
   g(af=RF, bob=(2, 2, 2), lean=(1, 3), root=(-2, 0)), g(root=(-2, 0))],
  [None, 'strain', 'strain', 'strain', 'strain', None, None], [42, 14, 12, 10], 'heavy', S(3, 'farhand', 4, -1, 'star9'), 'E: +2 +2 the spring, -2 -2 back (net 0)'),
}

# ---- intent fx v2 (Christopher 2026-12-07 15:45 ET: similar clips need subtle extra fx that show the intention of the
# attack, not a change to the impact fx). Drawn on the caster before the impact frame, 'behind' the figure, white/grey.
B = {'behind': True}
astro.NPAT.update({
 'iJab':    ['..FWWW', '......', '......', '......', '......', '......', 'FFWWW.'],                       # two short straight speed lines: a quick snap
 'iCross':  ['FFFWWWWW', '........', '........', '........', '........', '........', '..FFWWWW'],                 # longer, heavier lines: the full-weight straight
 'iTwist':  ['.FWWF.', 'W....W', '.F..F.'],                       # heel pivot under the hips
 'iDbl':    ['W..W.', '.W..W', 'W..W.'],                          # >> : two shots
 'iDust':   ['..w...', '.wFw.w', 'wFFFwF'],
 'iUp':     ['....W', '...W.', '..W..', '.F...', 'F....'],        # rising line under the guard
 'iReach':  ['W.W.W.W'],                                          # dashed reach line out ahead of the fist
 'iDip':    ['F.F', 'W.W', '.W.'],                                # level drop: down chevron over the head
 'iSway':   ['..WF', '.W..', 'W...', '.W..', '..WF'],             # sway back arc behind the head
 'iOver':   ['.FWWWF.', 'W.....W', '.......'],                    # arc over the top of the lead arm
 'iHook':   ['.FWW', 'W...', 'W...', '.FWW'],                     # C arc: the fist comes round
 'iHookL':  ['..FWWW', '.W....', 'W.....', 'W.....', '.W....', '..FWWW'],   # wide C arc
 'iShovel': ['...WW', '..W..', '.W...', 'W....', 'F....'],        # 45-degree rising scoop
 'iPivot':  ['.FWWWF.', 'W.....W', '.FWWWF.'],                    # pivot ellipse round the lead foot
 'iFall':   ['.FWWF..', 'W....W.', '......W', '......F'],         # falling arc over the top
 'iLoop':   ['..FWWWWF..', '.W......W.', 'W........F'],           # long flat looping arc
 'iSpiral': ['.WW.', 'W..W', 'W.W.', '.W..'],                     # corkscrew turn at the fist
 'iRise':   ['W.W.W', 'W.W.W', 'F.F.F'],                          # spring lines under the body
})
def _x2(pat):   # v2.1: drawn at twice the size so the cue reads at game zoom (v2 at 1x was too faint)
    return [r for row in pat for r in (''.join(c * 2 for c in row),) * 2]
for _k in [k for k in astro.NPAT if k.startswith('i') and k[1:2].isupper()]: astro.NPAT[_k] = _x2(astro.NPAT[_k])
def intent(st, items):
    c = CLIPS[st]; o = dict(c[6]); an = {k: list(v) for k, v in o['anchored'].items()}
    for k, lst in items.items(): an.setdefault(k, []).extend(lst)
    o['anchored'] = an; CLIPS[st] = c[:6] + (o,)
INTENT = {
 'boxJab':         {1: [('iJab', 'farhand', -6, 0)]},
 'boxCross':       {1: [('iTwist', 'feet', -6, -2), ('iCross', 'hand', -8, 0)]},
 'boxDoubleJab':   {1: [('iJab', 'farhand', -6, 0)], 3: [('iDbl', 'farhand', -8, 0)]},
 'boxStepInJab':   {1: [('iDust', 'feet', 6, -1)], 2: [('iDust', 'feet', 8, -1), ('iJab', 'farhand', -7, 0)]},
 'boxUpJab':       {1: [('iDip', 'head', 0, -16)], 2: [('iUp', 'farhand', -4, 3)]},
 'boxLongJab':     {1: [('iReach', 'farhand', 6, 0)]},
 'boxBodyJab':     {1: [('iDip', 'head', 0, -16)]},
 'boxPullCounter': {1: [('iSway', 'head', -11, 0)], 2: [('iSway', 'head', -12, 0)]},
 'boxCrossCounter':{1: [('iOver', 'farhand', -2, -5)]},
 'boxLeadHook':    {1: [('iHook', 'farhand', -2, 0)]},
 'boxRearHook':    {2: [('iHookL', 'hand', -3, 0)]},
 'boxShovelHook':  {1: [('iShovel', 'farhand', -3, 2), ('iDip', 'head', 0, -16)]},
 'boxCheckHook':   {1: [('iPivot', 'feet', 4, -1)], 2: [('iPivot', 'feet', 4, -1)]},
 'boxPivotHook':   {1: [('iPivot', 'feet', 3, -1)], 2: [('iPivot', 'feet', 5, -1), ('iHook', 'farhand', -2, 0)]},
 'boxBodyRip':     {1: [('iDip', 'head', 0, -16)], 2: [('iHook', 'hand', -2, 0)]},
 'boxOverhand':    {2: [('iFall', 'hand', -4, -3)]},
 'boxLoopingHook': {1: [('iLoop', 'hand', 2, 0)], 2: [('iLoop', 'hand', 0, 0)]},
 'boxCorkscrewHook': {1: [('iSpiral', 'farhand', -3, 0)]},
 'boxGazellePunch': {1: [('iDust', 'feet', 0, -1)], 2: [('iRise', 'feet', -2, -4), ('iUp', 'farhand', -4, 3)]},
}
# v3 (Christopher 2026-12-07 16:12 ET: no basic glyph/arrow cues; subtle motion lines that grow along the movement or motion blur):
# the glyph cues are withdrawn; tools/smear.py --insert adds a smear in-between frame before each impact (see SMEAR)
INTENT = {}
for _s, _i in INTENT.items(): intent(_s, {k: v for k, v in _i.items() if isinstance(k, int)})
STAT = 'CANDIDATE 2026-12-07 v3 (balance sheet Boxing; smear in-between frame before impact: fist streak (straights) or swept arc + fist trail (curves); E/W; W mirrors E; S/N to author after approval)'

SMEAR = {   # state: (limb, swing?)  far = lead arm, near = rear arm
 'boxJab': ('far', 0), 'boxDoubleJab': ('far', 0), 'boxStepInJab': ('far', 0), 'boxUpJab': ('far', 1), 'boxLongJab': ('far', 0), 'boxBodyJab': ('far', 0),
 'boxCross': ('near', 0), 'boxPullCounter': ('near', 0), 'boxCrossCounter': ('near', 0),
 'boxLeadHook': ('far', 1), 'boxShovelHook': ('far', 1), 'boxCheckHook': ('far', 1), 'boxPivotHook': ('far', 1), 'boxCorkscrewHook': ('far', 1), 'boxGazellePunch': ('far', 1),
 'boxRearHook': ('near', 1), 'boxBodyRip': ('near', 1), 'boxOverhand': ('near', 1), 'boxLoopingHook': ('near', 1)}
CURVE = {   # motion_lines.py --arc S C (start and control point relative to the impact fist, E facing, px); kept in the open
            # air above / below the arm and in front of the face, where the fighter's own body does not hide them
 'boxLeadHook': (-10, -9, -1, -11), 'boxRearHook': (-14, -11, -3, -14), 'boxCheckHook': (-8, -8, 0, -10), 'boxPivotHook': (-14, -10, -2, -14),
 'boxCorkscrewHook': (-6, -12, 2, -10), 'boxShovelHook': (-6, 13, 3, 8), 'boxBodyRip': (-8, 12, 2, 9), 'boxGazellePunch': (-4, 20, 3, 10),
 'boxOverhand': (-14, -6, -4, -16), 'boxLoopingHook': (-18, -14, -4, -18)}
# v4 (Christopher 2026-12-07 16:23 ET): limb fx stay synced to the limb (the rig-rendered smear of the arm itself; the v3
# CURVE lines floated off the arm and are withdrawn); moves that carry the whole body get a whole-body onion trail
# (tools/onion.py) on their travel frames before impact. Up Jab: its rising arm takes the swept smear (the horizontal
# fist streak ran back across the face).
CURVE = {}
ONION = {'boxStepInJab': [2], 'boxGazellePunch': [2], 'boxPivotHook': [2], 'boxPullCounter': [1], 'boxLongJab': [1], 'boxDoubleJab': [3]}
STAT = 'CANDIDATE 2026-12-07 v5 (Corkscrew Hook rework) / v4 (balance sheet Boxing; smear in-between before impact synced to the striking arm; whole-body onion trail on travel frames; E/W; W mirrors E; S/N after approval)'
APPROVED_V5 = {'boxCorkscrewHook'}   # reworked after approval (v5 candidate)
APPROVED = {k: 'E/W approved by user 2026-12-07 16:38 ET (v4: limb-synced smear in-between before impact, whole-body onion on travel frames; W mirrors E); S/N to author' for k in SMEAR if k not in APPROVED_V5}
astro.CLIPS.update(CLIPS)
astro.APPROVED.update({k: APPROVED.get(k, STAT) for k in CLIPS})

FAMILIES = {'straights': ['boxJab', 'boxCross', 'boxDoubleJab', 'boxStepInJab', 'boxUpJab', 'boxLongJab', 'boxBodyJab', 'boxPullCounter', 'boxCrossCounter'],
            'hooks': ['boxLeadHook', 'boxRearHook', 'boxShovelHook', 'boxCheckHook', 'boxPivotHook', 'boxBodyRip'],
            'power': ['boxOverhand', 'boxLoopingHook', 'boxCorkscrewHook', 'boxGazellePunch']}

if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == '--scene':
        import runpy; sys.argv = ['astro_scene.py'] + a[1:]; runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'astro_scene.py'), run_name='__main__'); sys.exit()
    if '--fx' in a: astro.fx(a[a.index('--fx') + 1]); sys.exit()
    for st in (a or CLIPS): astro.spec(st)
