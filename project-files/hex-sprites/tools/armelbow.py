import sys, os, copy
sys.path.insert(0, os.path.dirname(__file__))
from mountmoves import load, save, make, events, tf, band, T, Bt, Bt2, H, LAY, D
import mountmoves as MM

def mk(state, base, frames, **kw):
    mlx = kw.pop('ml', None)
    make(state, base, frames, **kw)
    if mlx:
        s = load(D + state + '.json'); s['pair']['mountLayering'].update(mlx); save(s, D + state + '.json')

LYING = [p for p in Bt['legs']['poses'] if p['name'].startswith('lying')]
TRI = [{'name': 'armbar-over', 'construction': 'band', 'hipX': 32, 'hipRow': 42, 'kneeX': 44, 'kneeRow': 37, 'ankle': [51, 29], 'foot': 'pointDL'},
       {'name': 'armbar-under', 'construction': 'band', 'hipX': 31, 'hipRow': 42, 'kneeX': 43, 'kneeRow': 40, 'ankle': [49, 33], 'foot': 'pointDL'},
       {'name': 'bridge-near', 'construction': 'band', 'hipX': 32, 'hipRow': 42, 'kneeX': 39, 'kneeRow': 47, 'ankle': [36, 55], 'foot': 'pointDL'},
       {'name': 'bridge-far', 'construction': 'band', 'hipX': 31, 'hipRow': 42, 'kneeX': 37, 'kneeRow': 48, 'ankle': [34, 56], 'foot': 'pointDL'}]
import os as _o
AN, AE, FN, FE, BA = -55, -68, -52, -65, -135
fxp = {'palette': H['fx']['palette']}

# ============ Elbow Strike from the top (Muay Thai, Both) ============
et = [tf(0), tf(1, bob=(9, 9, 8), lean=(0, 2), an=band(-170, 45)), tf(2, bob=(9, 9, 8), lean=(0, 1), an=band(-175, 40)),
      tf(3, bob=(12, 12, 13), lean=(2, 10), an=band(-45, 170), root=(2, 0)), tf(0, bob=(12, 12, 13), lean=(2, 10), an=band(-48, 167)),
      tf(1, bob=(11, 11, 12), lean=(1, 7), an=band(-30, -140), root=(-2, 0)), tf(2), tf(3)]
eb = [tf(0), tf(1, an=band(-80, -165), af=band(-70, -160)), tf(2, an=band(-80, -165), af=band(-70, -160)),
      tf(3, lean=(0, -1), an=band(-45, -120), af=band(-50, -120)), tf(0, an=band(-50, -130), af=band(-55, -130)),
      tf(1, an=band(-65, -145), af=band(-58, -138)), tf(2), tf(3)]
ex = [None, 'squint', 'squint', 'pain', 'pain', 'squint', None, None]
fx_e = {'rule': 'a hit star at the mounted fighter\'s face as the elbow lands', 'frames': [
    {'frame': 3, 'splash': [{'pattern': 'hitStar', 'at': [6, 52]}, {'pattern': 'strain', 'at': [12, 48]}]}, {'frame': 4, 'splash': [{'pattern': 'strain', 'at': [7, 50]}]}]}
mk('mountElbow', T, et, partner='mountElbowHit', status='Elbow Strike from the top of Mount, paired with mountElbowHit',
   intent='Muay Thai Elbow Strike from the top of Mount (Positional Rules: Both; compact ground strike; Bleed): from the mountTop idle the top fighter raises the near elbow high, fist folded by the ear (the approved clinchElbow fold, turned to strike downward), and drives the point of the elbow down into the mounted fighter\'s face, then settles into mountTop.',
   clips={'rule': 'plays from mountTop; the mounted fighter plays mountElbowHit; returns to mountTop', 'mountElbow': {'frames': list(range(8)), 'fps': 12, 'next': 'mountTop'}},
   ev=events(8, [3], 'Elbow Strike', 'Accuracy-based Bleed DoT'), rule='paired Mount move: top (E) strikes with the elbow, bottom (W) takes it',
   rm='per-frame step (screen px): rocks 2 px forward into the elbow and back')
mk('mountElbowHit', Bt, eb, partner='mountElbow', status='mounted side of Elbow Strike (top), paired with mountElbow',
   intent="The mounted fighter's side of the top Elbow Strike: the forearm frame tightens as the elbow rises, is knocked open by the strike (pain eyes, head driven into the ground, hit star), then closes into the mountBottom idle.",
   clips={'rule': 'plays on the mounted fighter when the top plays mountElbow; returns to mountBottom', 'mountElbowHit': {'frames': list(range(8)), 'fps': 12, 'next': 'mountBottom'}},
   fx=fx_e, expr=ex, rule='paired Mount move: top (E) strikes with the elbow, bottom (W) takes it')

# ============ Elbow Strike from the bottom (Muay Thai, Both) ============
# the mounted fighter (W) strikes up; built on mountBottom: forward in the standing frame is up once laid down
bu = [tf(0), tf(1, an=band(-80, -140), af=band(-60, -140)), tf(2, lean=(0, -1), an=band(-92, -128), af=band(-62, -140)),
      tf(3, lean=(1, 1), an=band(-25, -175), af=band(-70, -150)), tf(0, lean=(1, 1), an=band(-22, -172), af=band(-70, -150)),
      tf(1, an=band(-60, -150), af=band(-62, -140)), tf(2), tf(3)]
bux = [None, 'squint', 'squint', None, None, None, None, None]
tu = [tf(0), tf(1), tf(2), tf(3, bob=(12, 13, 12), lean=(1, 3)), tf(0, bob=(12, 13, 12), lean=(1, 3)),
      tf(1, bob=(11, 12, 11), lean=(0, 2)), tf(2), tf(3)]
tux = [None, None, None, 'pain', 'pain', 'squint', None, None]
fx_u = {'rule': 'a hit star at the top fighter\'s thigh as the elbow lands', 'frames': [
    {'frame': 3, 'splash': [{'pattern': 'hitStar', 'at': [38, 52]}]}, {'frame': 4, 'splash': [{'pattern': 'strain', 'at': [39, 50]}]}]}
Tx = copy.deepcopy(T); Tx['expressions'] = copy.deepcopy(Bt['expressions'])
mk('mountBottomElbow', Bt, bu, partner='mountBottomElbowHit', status='Elbow Strike from the bottom of Mount, paired with mountBottomElbowHit',
   intent="Muay Thai Elbow Strike from under Mount (Positional Rules: Both), a 12-to-6 elbow (user ruling 2026-10-15): from the mountBottom idle the mounted fighter raises the near elbow straight up to 12 o'clock, fist folded back by the ear, then chops it straight down into the top fighter's thigh beside the ribs, then frames again.",
   clips={'rule': 'plays from mountBottom; the top fighter plays mountBottomElbowHit; returns to mountBottom', 'mountBottomElbow': {'frames': list(range(8)), 'fps': 12, 'next': 'mountBottom'}},
   ev=events(8, [3], 'Elbow Strike', 'Accuracy-based Bleed DoT'), expr=bux,
   rule='paired Mount move: bottom (W) chops the elbow down 12-to-6, top (E) takes it')
mk('mountBottomElbowHit', Tx, tu, partner='mountBottomElbow', status='top side of the bottom Elbow Strike, paired with mountBottomElbow',
   intent="The top fighter's side of the 12-to-6 bottom Elbow Strike: the thigh is hit, the body dips and flinches with pain eyes and a hit star at the thigh, then settles into the mountTop idle.",
   clips={'rule': 'plays on the top fighter when the mounted fighter plays mountBottomElbow; returns to mountTop', 'mountBottomElbowHit': {'frames': list(range(8)), 'fps': 12, 'next': 'mountTop'}},
   fx=fx_u, expr=tux, rule='paired Mount move: bottom (W) chops the elbow down 12-to-6, top (E) takes it')

# ============ Arm bar from the top (Jiu-Jitsu, Both, Maintained Submission) ============
at = [tf(0), tf(1, bob=(12, 12, 13), lean=(1, 8), an=band(-50, -70), af=band(-45, -65)),
      tf(2, bob=(13, 13, 14), lean=(2, 11), an=band(AN, AE), af=band(FN, FE)),
      tf(3, bob=(14, 14, 15), lean=(2, 13), an=band(AN, AE), af=band(FN, FE)),
      tf(0, bob=(15, 15, 16), lean=(2, 14), an=band(AN, AE), af=band(FN, FE)), tf(1, bob=(15, 15, 16), lean=(2, 14), an=band(AN, AE), af=band(FN, FE)),
      tf(2, bob=(15, 15, 16), lean=(2, 14), an=band(AN, AE), af=band(FN, FE)), tf(3, bob=(15, 15, 16), lean=(2, 15), an=band(AN + 2, AE + 2), af=band(FN + 2, FE + 2)),
      tf(0, bob=(15, 15, 16), lean=(2, 14), an=band(AN, AE), af=band(FN, FE)), tf(1, bob=(15, 15, 16), lean=(2, 15), an=band(AN + 2, AE + 2), af=band(FN + 2, FE + 2))]
ab = [tf(0), tf(1, an=band(-110, -140), af=band(-70, -160)), tf(2, an=band(-140, -150), af=band(-80, -150)),
      tf(3, an=band(BA, BA - 4), af=band(-90, -150)), tf(0, an=band(BA, BA - 4), af=band(-95, -150)),
      tf(1, an=band(BA, BA - 6), af=band(-100, -150)), tf(2, an=band(BA, BA - 4), af=band(-95, -150)),
      tf(3, an=band(BA, BA - 6), af=band(-100, -150)), tf(0, an=band(BA, BA - 4), af=band(-95, -150)), tf(1, an=band(BA, BA - 6), af=band(-100, -150))]
abx = [None, 'squint', 'squint', 'pain', 'pain', 'pain', 'squint', 'pain', 'squint', 'pain']
fx_ab = {'rule': 'strain marks at the locked elbow while the arm bar is held', 'frames': [{'frame': k, 'splash': [{'pattern': 'strain', 'at': [18, 52]}]} for k in (5, 7, 9)]}
mk('mountArmbar', T, at, partner='mountArmbarHit', status='Arm bar from the top of Mount, paired with mountArmbarHit',
   intent="Jiu-Jitsu Arm bar from the top of Mount (Positional Rules: Both; Maintained Submission; Cripple), redesigned per user ruling 2026-10-15: the top fighter stays mounted, leans forward over the mounted fighter, catches the near wrist with both hands and pins the straightened arm above the mounted fighter's head, cranking it; frames 6-9 loop while the submission is maintained, then the pair returns to the Mount idles.",
   clips={'rule': 'plays from mountTop; the mounted fighter plays mountArmbarHit; loops armbarHold while the Maintained Submission holds, then mountTop',
          'mountArmbar': {'frames': [0, 1, 2, 3, 4, 5], 'fps': 12, 'next': 'armbarHold'}, 'armbarHold': {'frames': [6, 7, 8, 9], 'fps': 6, 'loop': True, 'next': 'mountTop'}},
   ev=events(10, [5], 'Arm bar', 'Cripple 2 rounds (DC13); Maintained Submission'),
   rule='paired Mount move: top (E) leans over and pins the arm above the bottom fighter\'s head, bottom (W) has the arm trapped')
mk('mountArmbarHit', Bt, ab, partner='mountArmbar', status='mounted side of the top Arm bar, paired with mountArmbar',
   intent="The mounted fighter's side of the top Arm bar: the near arm is caught at the wrist and forced straight above the head while the far hand pushes at the top fighter's hip to defend, pain eyes; frames 6-9 loop (armbarTrapped) while the submission is maintained.",
   clips={'rule': 'plays on the mounted fighter when the top plays mountArmbar; loops armbarTrapped, then mountBottom',
          'mountArmbarHit': {'frames': [0, 1, 2, 3, 4, 5], 'fps': 12, 'next': 'armbarTrapped'}, 'armbarTrapped': {'frames': [6, 7, 8, 9], 'fps': 6, 'loop': True, 'next': 'mountBottom'}},
   fx=fx_ab, expr=abx, rule='paired Mount move: top (E) leans over and pins the arm, bottom (W) has the arm trapped')

# ============ Arm bar from the bottom (Jiu-Jitsu, Both, Maintained Submission) ============
Bb = copy.deepcopy(Bt2); Bb['legs']['poses'] = Bt2['legs']['poses'] + TRI
bb = [tf(0), tf(1, an=band(-110, -130), af=band(-105, -125)), tf(2, ln='bridge-near', lf='bridge-far', lean=(2, 1), an=band(-105, -120), af=band(-100, -118)),
      tf(3, ln='armbar-over', lf='armbar-under', lean=(3, 1), an=band(-90, -110), af=band(-86, -106)),
      tf(0, ln='armbar-over', lf='armbar-under', lean=(3, 1), an=band(-80, -100), af=band(-76, -96)),
      tf(1, ln='armbar-over', lf='armbar-under', lean=(4, 1), an=band(-78, -96), af=band(-74, -92)),
      tf(2, ln='armbar-over', lf='armbar-under', lean=(3, 1), an=band(-80, -100), af=band(-76, -96)),
      tf(3, ln='armbar-over', lf='armbar-under', lean=(4, 1), an=band(-78, -96), af=band(-74, -92)),
      tf(0, ln='armbar-over', lf='armbar-under', lean=(3, 1), an=band(-80, -100), af=band(-76, -96)),
      tf(1, ln='armbar-over', lf='armbar-under', lean=(4, 1), an=band(-78, -96), af=band(-74, -92))]
tb = [tf(0), tf(1, bob=(11, 11, 12), lean=(1, 6), an=band(-40, -40)), tf(2, bob=(12, 12, 13), lean=(2, 9), an=band(-35, -35)),
      tf(3, bob=(13, 13, 14), lean=(2, 11), an=band(-30, -30), af=band(-60, -20)),
      tf(0, bob=(13, 13, 14), lean=(2, 12), an=band(-28, -28), af=band(-60, -20)), tf(1, bob=(13, 13, 14), lean=(2, 12), an=band(-28, -28), af=band(-62, -22)),
      tf(2, bob=(13, 13, 14), lean=(2, 12), an=band(-28, -28), af=band(-60, -20)), tf(3, bob=(13, 13, 14), lean=(2, 12), an=band(-28, -28), af=band(-62, -22)),
      tf(0, bob=(13, 13, 14), lean=(2, 12), an=band(-28, -28), af=band(-60, -20)), tf(1, bob=(13, 13, 14), lean=(2, 12), an=band(-28, -28), af=band(-62, -22))]
tbx = [None, 'squint', 'squint', 'pain', 'pain', 'pain', 'squint', 'pain', 'squint', 'pain']
mk('mountBottomArmbar', Bb, bb, partner='mountBottomArmbarHit', status='Arm bar from the bottom of Mount, paired with mountBottomArmbarHit',
   intent='Jiu-Jitsu Arm bar from under Mount (Positional Rules: Both; Maintained Submission; Cripple): from the mountBottom idle the mounted fighter traps the top fighter\'s posted arm at the wrist with both hands, bridges, swings both legs up over the shoulder and head and lifts the hips into the straight arm; frames 6-9 loop while the submission is maintained, then the pair returns to the Mount idles.',
   clips={'rule': 'plays from mountBottom; the top fighter plays mountBottomArmbarHit; loops bottomArmbarHold while the Maintained Submission holds, then mountBottom',
          'mountBottomArmbar': {'frames': [0, 1, 2, 3, 4, 5], 'fps': 12, 'next': 'bottomArmbarHold'}, 'bottomArmbarHold': {'frames': [6, 7, 8, 9], 'fps': 6, 'loop': True, 'next': 'mountBottom'}},
   ev=events(10, [5], 'Arm bar', 'Cripple 2 rounds (DC13); Maintained Submission'), expr=[None] * 10,
   rule='paired Mount move: bottom (W) locks the arm bar from underneath, top (E) has the arm trapped; from frame 2 the bottom fighter is drawn over the top fighter so the legs cross in front', ml={'bottomOverFrom': 2})
mk('mountBottomArmbarHit', Tx, tb, partner='mountBottomArmbar', status='top side of the bottom Arm bar, paired with mountBottomArmbar',
   intent="The top fighter's side of the bottom Arm bar: the posted near arm is caught and pulled straight, the body is dragged forward and down over the mounted fighter, the far hand posts on the ground, pain eyes; frames 6-9 loop (bottomArmbarTrapped) while the submission is maintained.",
   clips={'rule': 'plays on the top fighter when the mounted fighter plays mountBottomArmbar; loops bottomArmbarTrapped, then mountTop',
          'mountBottomArmbarHit': {'frames': [0, 1, 2, 3, 4, 5], 'fps': 12, 'next': 'bottomArmbarTrapped'}, 'bottomArmbarTrapped': {'frames': [6, 7, 8, 9], 'fps': 6, 'loop': True, 'next': 'mountTop'}},
   expr=tbx, rule='paired Mount move: bottom (W) locks the arm bar from underneath, top (E) has the arm trapped')
print('ok')
