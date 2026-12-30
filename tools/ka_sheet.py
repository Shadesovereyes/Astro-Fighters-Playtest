"""Balance sheet v1 Karate strikes (group 11, the last; thread "Animate balance sheet Karate strikes", 2026-12-30).
Built from the per-move breakdowns in /mnt/project-files/balance-sheet/karate-breakdowns-v1.md. Same builder as
boxing_sheet.py / mt_sheet.py, but every clip starts and ends in the approved karateGuard frame. What reads as Karate:
upright torso, both feet flat on hand strikes, the other fist snapped to the hip as the strike lands (hikite), straight
strikes fired from the hip, kicks folded back to the chamber before the foot comes down.
near arm / near leg = rear hand / rear leg; far = lead.
Reused: Hammer Fist, Side Kick, Whirlwind Kick, Karate Blitz (own approved clips), Foot Sweep -> karateSweepingLow,
Seoi Otoshi -> no clip yet (a pair; Judo row of the same name was never built either), Power rows -> their base move's clip (the Boxing Power rule).
Run: bash tools/ka_pipeline.sh <state> [...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import boxing_sheet as B
import mt_sheet as M      # shared kick poses (lift, chamber, round-fold, lead-pivot, axe-*, hk-*, fk-tuck, knee-*)
import gen_sheet          # gen-stomp*
import kastrikes as KA    # ka-* stance poses
import astro, universal as U
from universal import band, g, kleg, leg

U.HR['arms']['band'].update({
    'kaSpear':   {'use': 'spear hand (nukite): fingers straight along the arm', 'anchor': [0, 1], 'rows': ['LLLLLLL', 'mLLLLm.', 'sDDs...']},
    'kaKnife':   {'use': 'knife hand (shuto): open hand, little-finger edge leading', 'anchor': [0, 1], 'rows': ['..LLLLm', 'LLLLLL.', 'mLLms..', '.Ds....']},
    'kaRidge':   {'use': 'ridge hand (haito): open hand, thumb tucked under, thumb edge leading', 'anchor': [0, 1], 'rows': ['mLLLL..', 'LLLLLLm', '.sDms..']},
    'kaKnuckle': {'use': 'fore-knuckle fist: the middle knuckle jutting past the fist', 'anchor': [0, 1], 'rows': ['mLLm..', 'LLLLLL', 'mLms..', '.sDs..']}})
flat = lambda name, hip, knee, foot, wrap=56, kind='flat': leg(name, hip, knee, foot, wrap, kind)
for p_ in [KA.pose(KA.BASE, n) for n in ('ka-lead', 'ka-rear')] + KA.POSES + [
        flat('kx-front', (33, 45), (40, 51), 42), flat('kx-back', (31, 45), (25, 51), 19),              # deep long stance (Reverse Punch, Lunge Punch)
        flat('kx-pass', (32, 43), (36, 50), 34),                                                       # the stepping leg passing the other
        flat('kx-deep-front', (33, 47), (41, 51), 42), flat('kx-deep-back', (31, 47), (25, 52), 18),      # Tsukkomi: the lowest stance
        flat('kx-high-front', (32, 42), (35, 50), 36), flat('kx-high-back', (31, 42), (29, 50), 26),     # Shorin-ryu natural stance: high, narrow
        flat('kx-horse-front', (33, 46), (40, 51), 40), flat('kx-horse-back', (31, 46), (25, 51), 22),   # kiba dachi
        kleg('kx-front-ch', (34, 40), (42, 34), (39, 43), 'toe30k'),
        kleg('kx-maegeri', (34, 40), (43, 36), (52, 34), 'pointUR'),          # Front Kick: ball of the foot, toes pulled up
        kleg('kx-round', (34, 40), (42, 31), (51, 25), 'pointFwd'),         # Roundhouse: instep to the head
        kleg('kx-gedan', (34, 40), (43, 39), (49, 47), 'pointDR'),          # Gedan Mawashi: shin chopped down on the thigh
        kleg('kx-bandal', (34, 41), (42, 37), (51, 33), 'pointFwd'),        # Bandal Chagi: half chamber, instep to the ribs
        kleg('kx-bandal-lo', (34, 40), (41, 43), (39, 51), 'toe30k'),
        kleg('kx-cres-lo', (34, 40), (41, 41), (49, 40), 'pointUR'),        # Crescent: leg swinging up, then upright foot across, then down the far side
        kleg('kx-cres-hi', (34, 40), (42, 30), (49, 21), 'blade'), kleg('kx-cres-dn', (34, 41), (41, 40), (48, 42), 'blade'),
        kleg('kx-joint', (34, 41), (42, 44), (50, 49), 'blade'),            # Joint Kick: edge of the foot into the knee
        kleg('kx-jump', (34, 40), (43, 31), (51, 26), 'pointUR'),          # Jumping Front Kick
        kleg('kx-fly', (34, 40), (43, 36), (52, 34), 'blade'),             # Flying Side Kick
        kleg('kx-fly-tuck', (32, 41), (38, 44), (31, 46), 'toe30k'),
        kleg('kx-knee-l', (33, 41), (41, 37), (39, 46), 'toe30k'),         # lead knee thrown up for the jump
        kleg('kx-jtuck', (31, 41), (35, 47), (30, 53), 'toe30k'), kleg('kx-trail', (31, 41), (27, 47), (20, 51), 'pointDL'),
        kleg('kx-hang', (31, 42), (30, 49), (26, 54), 'toe30k'),            # legs trailing in the air
        kleg('kx-knee', (35, 40), (45, 32), (40, 42), 'toe30k'),
        # turned round (faceFlip): the leg is authored behind the figure, so it points at the target after the flip
        kleg('kx-back-ch', (31, 40), (36, 47), (28, 47), 'toe30k'),
        kleg('kx-back-kick', (31, 41), (22, 39), (13, 38), 'bladeL'), kleg('kx-back-hi', (31, 41), (22, 36), (13, 33), 'bladeL')]:
    if not any(q['name'] == p_['name'] for q in U.POSES): U.POSES.append(p_)

HIP, LEAD = KA.HIP, KA.LEAD
def k(**kw): return g(**{**dict(an=HIP, af=LEAD, bob=(2, 2, 2), lean=(0, 1), ln='ka-rear', lf='ka-lead', root=(0, 0)), **kw})
clip, S = B.clip, B.S
HEAD, BODY, LEGT, FOOT = [42, 22, 12, 8], [42, 30, 12, 8], [44, 44, 12, 8], [42, 52, 12, 8]
def ST(f, dx, dy, big='star6'): return {f: [(big, 'head', dx, dy)], f + 1: [('star3', 'head', dx + 1, dy - 1)]}
DEEP = dict(ln='kx-back', lf='kx-front', bob=(4, 4, 4))
XDEEP = dict(ln='kx-deep-back', lf='kx-deep-front', bob=(6, 6, 6))
HIGH = dict(ln='kx-high-back', lf='kx-high-front', bob=(1, 1, 1))
HORSE = dict(ln='kx-horse-back', lf='kx-horse-front', bob=(5, 5, 5))
UP = dict(lf='lead-pivot', bob=(0, 0, 1))          # on the straight front leg
def h2(f): return [f, {**f, 'root': (0, 0)}]           # the held impact
def h3(f): return h2(f) + [{**f, 'root': (0, 0)}]
P = lambda a, e: band(a, e, fistKind='palm')
KN, SP, RG, KK = (lambda kind: (lambda a, e: band(a, e, fistKind=kind)))('Knife'), (lambda a, e: band(a, e, fistKind='Spear')), (lambda a, e: band(a, e, fistKind='Ridge')), (lambda a, e: band(a, e, fistKind='Knuckle'))
def F(n, act, hold=2): return ['squint' if 0 < i < act else 'strain' if act <= i < act + hold else None for i in range(n)]

def mk(ab, act, intent, fr, hb, dmg, star, rm, hold=2): return clip(ab, act, intent, fr, F(len(fr), act, hold), hb, dmg, star, rm)

CLIPS = {
 # ---- straight hand strikes ---------------------------------------------------------------------------------------
 'kaLeadPunch': mk('Lead Punch (Kizami-zuki)', 2, 'Lead Punch (Kizami-zuki): the lead elbow draws back to the ribs, then the lead fist snaps straight out at chin height, body side-on, the rear fist staying chambered at the hip; held, back to the stance.',
  [k(), k(af=band(-15, -110), lean=(0, 0))] + h2(k(af=band(-93, -93), lean=(1, 4), lf='ka-lead-low', root=(2, 0))) + [k(af=band(-60, -110), root=(-2, 0)), k()],
  HEAD, 'light', ST(2, 18, 8), 'E: +2 in, -2 back (net 0)'),
 'kaReversePunch': mk('Reverse Punch (Gyaku-zuki)', 2, 'Reverse Punch (Gyaku-zuki): the stance sinks and the lead hand reaches out, then the hips turn square, the rear fist drives from the hip straight down the centre line and the lead fist snaps back to the hip; both feet flat, torso upright; held 3.',
  [k(), k(af=band(-88, -92), an=band(62, -50), lean=(0, 0), bob=(3, 3, 3), lf='ka-lead-low')] + h3(k(an=band(-91, -91), af=HIP, lean=(1, 3), root=(1, 0), **DEEP)) + [k(an=band(0, -80), af=band(-40, -90), bob=(3, 3, 3), root=(-1, 0)), k()],
  HEAD, 'medium', S(2, 'hand'), 'E: +1 in, -1 back (net 0)', 3),
 'kaLungePunch': mk('Lunge Punch (Oi-zuki)', 3, 'Lunge Punch (Oi-zuki): the rear leg passes the front one and lands as the new front leg (body ghost on the pass) while the fist on that same side drives out and the lead fist pulls to the hip; held 3, then the leg steps back through.',
  [k(), k(ln='kx-pass', lf='kx-high-front', bob=(2, 2, 2), lean=(0, 2), root=(4, 0)), k(an=band(40, -60), ln='sm-load-rear', lf='kx-high-back', bob=(2, 2, 2), lean=(1, 3), root=(3, 0))]
  + h3(k(an=band(-91, -91), af=HIP, ln='kx-front', lf='kx-back', bob=(4, 4, 4), lean=(1, 3), root=(3, 0))) + [k(an=band(0, -70), af=band(-40, -90), ln='kx-pass', lf='kx-high-front', root=(-5, 0)), k(root=(-5, 0))],
  HEAD, 'medium', S(3, 'hand'), 'E: +4 +3 +3 the step through, -5 -5 back (net 0)', 3),
 'kaPalmHeel': mk('Palm Heel (Teisho-uchi)', 2, 'Palm Heel (Teisho-uchi): the rear hand opens at the hip, then the heel of the palm drives up under the chin, wrist bent back, fingers up, the body pushing in a pixel further on the hold.',
  [k(), k(an=P(40, -70), lean=(0, 0), bob=(3, 3, 3), lf='ka-lead-low'), k(an=band(-106, -106, fistKind='heel'), af=HIP, lean=(1, 4), root=(2, 0)), k(an=band(-106, -106, fistKind='heel'), af=HIP, lean=(1, 5), root=(1, 0)), k(an=band(0, -80), root=(-3, 0)), k()],
  [42, 18, 12, 10], 'medium', S(2, 'hand'), 'E: +2 +1 the push, -3 back (net 0)'),
 'kaSpearHand': mk('Spear Hand (Nukite)', 3, 'Spear Hand (Nukite): the lead palm presses down in front, then the rear hand, fingers straight, spears over it into the solar plexus; the pressing hand stays under the elbow; held.',
  [k(), k(af=P(-70, -100), an=SP(50, -65), lean=(0, 0)), k(af=P(-35, -80), an=SP(30, -75), bob=(3, 3, 3), lf='ka-lead-low')] + h2(k(an=SP(-84, -84), af=P(-30, -95), lean=(1, 4), root=(2, 0), **DEEP)) + [k(an=band(0, -80), root=(-2, 0)), k()],
  BODY, 'medium', S(3, 'hand', 3, 0), 'E: +2 in, -2 back (net 0)'),
 'kaForeKnuckle': mk('Fore-Knuckle Fist', 3, 'Fore-Knuckle Fist: the fighter rises into the high, narrow Shorin-ryu stance, the lead hand grabs and pulls back to the hip while the rear fist, middle knuckle out, climbs on a short line into the throat; held.',
  [k(), k(af=P(-92, -92), lean=(1, 3), root=(1, 0)), k(af=band(-40, -80), an=KK(20, -90), lean=(0, 1), **HIGH)] + h2(k(an=KK(-100, -96), af=HIP, lean=(1, 3), root=(2, 0), **HIGH)) + [k(an=band(0, -80), root=(-3, 0)), k()],
  [42, 20, 12, 8], 'medium', S(3, 'hand'), 'E: +1 the grab, +2 in, -3 back (net 0)'),
 'kaShortBody': mk('Short Body Punch (Shita-tsuki)', 3, 'Short Body Punch (Shita-tsuki): a slide in to close range, knees deep, then a palm-up punch into the stomach with the elbow still on the ribs and only the forearm level; the lead hand pulls to the hip; held.',
  [k(), k(af=band(-55, 215), lean=(1, 3), root=(5, 0)), k(an=band(50, -40), af=band(-55, 215), lean=(0, 2), root=(3, 0), **DEEP)] + h2(k(an=band(-28, -96, fistKind='up'), af=HIP, lean=(1, 5), root=(4, 0), **DEEP)) + [k(an=band(20, -70), root=(-6, 0)), k(root=(-6, 0))],
  BODY, 'light', S(3, 'hand', 3, 0), 'E: +5 +3 the slide, +4 in, -6 -6 back (net 0)'),
 'kaNagashi': mk('Flowing Evade-Punch (Nagashi-zuki)', 2, 'Flowing Evade-Punch (Nagashi-zuki): the body turns side-on and the head slips back off the line (body ghost) while the rear palm sweeps past the cheek to the ear, and in the same beat the lead fist goes out; the punch lands with the torso still tilted away; held.',
  [k(), k(an=P(-60, -140), af=band(-20, -110), lean=(0, -2), ln='kx-high-back', lf='kx-high-front', bob=(1, 1, 1))] + h2(k(an=P(35, -178), af=band(-93, -93), lean=(0, -4), ln='kx-high-back', lf='kx-high-front', bob=(2, 2, 2), root=(6, 0))) + [k(af=band(-60, -110), root=(-6, 0)), k()],
  HEAD, 'light', ST(2, 20, 8), 'E: +6 the slip in, -6 back (net 0)'),
 'kaTobikomi': mk('Leaping Lunge Punch (Tobikomi-zuki)', 3, 'Leaping Lunge Punch (Tobikomi-zuki): the fighter sinks, then throws the whole body forward off both feet (body ghost) behind the lead fist, the rear fist on the hip; it lands in the air at full reach; the feet touch down a long step further on.',
  [k(), k(af=band(-10, -100), lean=(1, 4), root=(1, 0), **DEEP), k(af=band(-50, -120), lean=(1, 5), root=(6, -4), bob=(0, 0, 0), ln='kx-trail', lf='sm-air-lead')]
  + h2(k(af=band(-93, -93), lean=(2, 7), root=(7, -2), bob=(0, 0, 0), ln='kx-trail', lf='sm-air-lead')) + [k(af=band(-88, -92), lean=(1, 4), root=(3, 6), ln='ka-rear', lf='kx-front', bob=(4, 4, 4)), k(root=(1, 0))],
  HEAD, 'heavy', ST(3, 17, 8, 'star9'), 'E: +18 px in total: the fighter ends beside the target (travel, as Karate Blitz)'),
 'kaTsukkomi': mk('Dropping Lunge Punch (Tsukkomi)', 2, 'Dropping Lunge Punch (Tsukkomi): the weight drops forward into the lowest stance, torso over the front knee, and the rear fist drives straight out at belt height, lead fist to the hip; held 3.',
  [k(), k(an=band(62, -45), lean=(0, 2), bob=(1, 1, 1), ln='ka-rear', lf='ka-lead-hi')] + h3(k(an=band(-78, -78), af=HIP, lean=(1, 7), root=(5, 0), **XDEEP)) + [k(an=band(0, -80), lean=(1, 4), root=(-2, 0), **DEEP), k(root=(-3, 0))],
  [42, 34, 12, 8], 'heavy', S(2, 'hand', 2, 0), 'E: +5 the drop, -2 -3 back (net 0)', 3),
 'kaEmpi': mk('Empi Elbow', 3, 'Empi Elbow: the lead hand reaches and grabs, then a step in and the rear elbow drives forward point-first, forearm folded flat to the chest, the grabbing hand pulled to the hip; held.',
  [k(), k(af=P(-92, -92), lean=(0, 2), root=(3, 0)), k(af=band(-50, -80), an=band(20, 160), lean=(1, 3), root=(3, 0), **DEEP)] + h2(k(an=band(-88, 88), af=HIP, lean=(1, 6), root=(4, 0), **DEEP)) + [k(an=band(0, -80), root=(-5, 0)), k(root=(-5, 0))],
  HEAD, 'medium', S(3, 'hand', 1, -1), 'E: +3 +3 +4 the step in, -5 -5 back (net 0)'),
 # ---- curved hand strikes -----------------------------------------------------------------------------------------
 'kaRisingPunch': mk('Rising Punch (Age-zuki)', 3, 'Rising Punch (Age-zuki): the fighter sinks with the fist low by the hip, then the knees straighten and the fist climbs in an arc to finish under the chin on a steep line, lead fist to the hip; held.',
  [k(), k(an=band(30, -10), lean=(0, 2), **DEEP), k(an=band(-35, -60), af=band(-40, -80), lean=(1, 4), **DEEP)] + h2(k(an=band(-122, -132), af=HIP, lean=(1, 2), root=(3, 0), **HIGH)) + [k(an=band(-20, -90), root=(-3, 0)), k()],
  [42, 14, 12, 10], 'medium', S(3, 'hand', 3, -2), 'E: +3 on the rise, -3 back (net 0)'),
 'kaHookPunch': mk('Hook Punch (Kagi-zuki)', 3, 'Hook Punch (Kagi-zuki): the fighter steps in and drops into a wide horse stance, back upright, and the rear arm hooks across in front of the body with a square elbow, the fist short and level into the ribs, lead fist to the hip; held.',
  [k(), k(an=band(65, -30), lean=(0, 1), root=(4, 0)), k(an=band(30, -60), af=band(-30, -70), lean=(0, 0), root=(3, 0), **HORSE)] + h2(k(an=band(-62, -112), af=HIP, lean=(0, 0), root=(3, 0), **HORSE)) + [k(an=band(10, -80), root=(-5, 0)), k(root=(-5, 0))],
  BODY, 'medium', S(3, 'hand', 2, 0), 'E: +4 +3 +3 the step in, -5 -5 back (net 0)'),
 'kaKnifeHand': mk('Knife Hand (Shuto-uchi)', 3, 'Knife Hand (Shuto-uchi): the rear hand opens and loads beside the ear, elbow high behind, lead hand out (held 2), then the edge of the hand cuts out level into the neck, lead fist to the hip; held.',
  [k(), k(an=KN(100, -165), af=LEAD, lean=(0, -1)), k(an=KN(100, -165), af=LEAD, lean=(0, -1))] + h2(k(an=KN(-98, -90), af=HIP, lean=(1, 3), root=(2, 0), lf='ka-lead-low', bob=(3, 3, 3))) + [k(an=band(0, -80), root=(-2, 0)), k()],
  HEAD, 'medium', S(3, 'hand'), 'E: +2 in, -2 back (net 0)'),
 'kaRidgeHand': mk('Ridge Hand (Haito-uchi)', 3, 'Ridge Hand (Haito-uchi): the open rear hand drops behind the hip, then swings round and up on a nearly straight arm so the thumb edge lands on the temple, the head leaning off the other way; held.',
  [k(), k(an=RG(55, 45), lean=(0, 2), bob=(3, 3, 3), lf='ka-lead-low'), k(an=RG(-40, -50), af=band(-50, -85), lean=(0, 1))] + h2(k(an=RG(-112, -104), af=HIP, lean=(0, -3), root=(3, 0))) + [k(an=band(0, -60), root=(-3, 0)), k()],
  [42, 17, 12, 10], 'medium', S(3, 'hand', 3, -1), 'E: +3 in, -3 back (net 0)'),
 'kaBackfist': mk('Backfist (Uraken-uchi)', 2, 'Backfist (Uraken-uchi): the lead arm folds across the chest, elbow pointing at the target, then the forearm whips out and the back of the fist flicks the temple; it snaps straight back to the fold before returning to the stance.',
  [k(), k(af=band(-82, 100), lean=(0, 1))] + h2(k(af=band(-96, -108, fistKind='up'), lean=(1, 4), root=(5, 0))) + [k(af=band(-82, 100), lean=(0, 2)), k(root=(-5, 0))],
  HEAD, 'light', ST(2, 15, 4), 'E: +5 in, -5 back (net 0)'),
 # ---- kicks -------------------------------------------------------------------------------------------------------
 'kaFrontKick': mk('Front Kick (Mae-geri)', 3, 'Front Kick (Mae-geri): the rear knee comes up to the chest, the hips push and the ball of the foot snaps into the solar plexus, torso upright; held, the leg folds back to the same chamber, then steps down.',
  [k(), k(ln='lift', **UP), k(ln='kx-front-ch', lean=(0, 1), **UP)] + h2(k(ln='kx-maegeri', lean=(1, -1), root=(2, 0), **UP)) + [k(ln='kx-front-ch', lean=(0, 0), **UP), k(ln='lift', **UP, root=(-2, 0)), k()],
  [46, 32, 12, 10], 'medium', ST(3, 25, 17), 'E: +2 the hip push, -2 back (net 0)'),
 'kaRoundhouse': mk('Roundhouse Kick', 3, 'Roundhouse Kick (Karate): the knee folds up level beside the body, the support foot pivots and the shin whips up so the instep snaps into the head, torso tipping away; held, refolded, stepped down.',
  [k(), k(ln='lift', **UP), k(ln='round-fold', lean=(0, -2), af=band(-60, -80), **UP)] + h2(k(ln='kx-round', lf='mt-pivot', bob=(0, 0, 1), lean=(1, -6), an=band(30, 10), af=band(-55, 215), root=(2, 0))) + [k(ln='round-fold', lean=(0, -3), **UP), k(ln='lift', **UP, root=(-2, 0)), k()],
  [44, 18, 14, 10], 'heavy', ST(3, 29, 10), 'E: +2 on the pivot, -2 back (net 0)'),
 'kaGedanMawashi': mk('Gedan Mawashi-geri', 3, 'Gedan Mawashi-geri (Kyokushin low roundhouse): the knee lifts high (held 2), the hip turns over and the shin chops down on a diagonal into the thigh, hands high by the head; held.',
  [k(), k(ln='round-fold', lean=(0, 0), af=band(-55, 215), an=band(-20, 212), **UP), k(ln='round-fold', lean=(0, 0), af=band(-55, 215), an=band(-20, 212), **UP)] + h2(k(ln='kx-gedan', lf='mt-pivot', bob=(1, 1, 1), lean=(1, 2), an=band(35, 20), af=band(-55, 215), root=(3, 0))) + [k(ln='lift', **UP, root=(-3, 0)), k()],
  LEGT, 'heavy', ST(3, 16, 33), 'E: +3 in, -3 back (net 0)'),
 'kaBackKick': mk('Back Kick (Ushiro-geri)', 3, 'Back Kick (Ushiro-geri): the fighter pivots until its back is to the target, knee tucked, then the heel drives straight back into the belly as the torso tips away; held, retracted, pivoted back.',
  [k(), k(ln='kx-pass', lf='kx-high-front', an=band(-20, 212), af=band(-45, 222), lean=(0, 0)), k(flip=1, ln='kx-back-ch', lean=(0, 3), an=band(-20, 212), af=band(-45, 222), **UP)]
  + h2(k(flip=1, ln='kx-back-kick', lean=(1, 8), an=band(-20, 212), af=band(-45, 222), root=(3, 0), **UP)) + [k(flip=1, ln='kx-back-ch', lean=(0, 3), an=band(-20, 212), af=band(-45, 222), **UP), k(ln='kx-pass', lf='kx-high-front', an=band(-20, 212), root=(-3, 0)), k()],
  [46, 34, 12, 10], 'heavy', ST(3, 32, 21), 'E: +3 on the thrust, -3 back (net 0)'),
 'kaSpinBackKick': mk('Spinning Back Kick (Dwi chagi)', 4, 'Spinning Back Kick (Dwi chagi): the lead foot steps across (held), one frame with the back to the camera (body ghost), a small hop with the knee tucked, then the heel drives back into the chest, higher than the Back Kick; held 3 and landed.',
  [k(), k(lf='im-step-lead', ln='cross-rear', an=band(-20, 212), af=band(-45, 222), lean=(0, 2), root=(3, 0)), k(ln='cross-rear', lf='im-step-lead', an=band(-20, 212), af=band(-45, 222), lean=(0, 0)),
   k(flip=1, ln='kx-back-ch', lean=(0, 4), an=band(-20, 212), af=band(-45, 222), root=(1, -3), **UP)] + h3(k(flip=1, ln='kx-back-hi', lean=(1, 9), an=band(-20, 212), af=band(-45, 222), root=(3, 0), **UP))
  + [k(flip=1, ln='kx-back-ch', lean=(0, 3), an=band(-20, 212), af=band(-45, 222), root=(-3, 3), **UP), k(root=(-4, 0))],
  [46, 28, 12, 10], 'heavy', ST(4, 33, 16), 'E: +3 the step across, +1 the hop (dy -3), +3 the thrust, -3 -4 back (net 0)', 3),
 'kaCrescent': mk('Crescent Kick (Mikazuki-geri)', 3, 'Crescent Kick (Mikazuki-geri): the rear leg swings up nearly straight, the foot turns upright and the sole slaps across the head, then the leg travels on down the far side; hands stay chambered.',
  [k(), k(ln='lift', **UP), k(ln='kx-cres-lo', lean=(0, -1), **UP)] + h2(k(ln='kx-cres-hi', lean=(1, -4), root=(2, 0), **UP)) + [k(ln='kx-cres-dn', lean=(0, -1), **UP), k(ln='lift', **UP, root=(-2, 0)), k()],
  [44, 14, 12, 12], 'medium', ST(3, 16, 5), 'E: +2 in, -2 back (net 0)'),
 'kaBandal': mk('Bandal Chagi', 2, 'Bandal Chagi: the fastest kick. From low arms the rear leg comes straight off the floor on a 45-degree line, no full chamber, and the instep slaps the ribs; held 2, dropped back at once.',
  [k(), k(ln='kx-bandal-lo', lean=(0, 0), an=band(10, -25), af=band(-35, -60), **UP)] + h2(k(ln='kx-bandal', lf='mt-pivot', bob=(0, 0, 1), lean=(1, -4), an=band(35, 25), af=band(-35, -60), root=(3, 0))) + [k(ln='lift', **UP, root=(-3, 0)), k()],
  [46, 30, 12, 10], 'light', ST(2, 29, 19), 'E: +3 the slide, -3 back (net 0)'),
 'kaAxeKick': mk('Axe Kick', 4, 'Axe Kick (Karate): the leg swings up past the head and hangs (held 2), torso upright, then the heel drops onto the collarbone and the body follows it down; the foot lands in front and steps back.',
  [k(), k(ln='kx-cres-lo', lean=(0, -1), **UP), k(ln='axe-up', lean=(0, -3), **UP), k(ln='axe-up', lean=(0, -3), **UP)] + h2(k(ln='axe-down', lean=(1, 2), root=(2, 0), **UP)) + [k(ln='lk-axe-down', lean=(1, 2), bob=(1, 1, 1), lf='ka-lead-hi'), k(root=(-2, 0))],
  [44, 18, 12, 10], 'heavy', ST(4, 15, 11), 'E: +2 on the drop, -2 back (net 0)'),
 'kaStompKick': mk('Stomp Kick (Fumikomi)', 3, 'Stomp Kick (Fumikomi): the knee is pulled high (held 2), then the heel drives straight down onto the opponent\'s foot and the whole body sinks with it (dust); held.',
  [k(), k(ln='gen-stomp-chamber', lean=(0, 0), root=(3, 0), **UP), k(ln='gen-stomp-chamber', lean=(0, 0), **UP)] + h2(k(ln='gen-stomp', lf='ka-lead-low', bob=(3, 3, 3), lean=(1, 3), root=(4, 0))) + [k(ln='lift', **UP, root=(-4, 0)), k(root=(-3, 0))],
  FOOT, 'light', {3: [('star6', 'head', 13, 41), ('dust', 'head', 13, 45)], 4: [('star3', 'head', 14, 41)]}, 'E: +3 +4 the step in, -4 -3 back (net 0)'),
 'kaJointKick': mk('Joint Kick (Kansetsu-geri)', 3, 'Joint Kick (Kansetsu-geri): the knee folds across into the side chamber, then the edge of the foot drives down on a slant into the side of the knee, torso leaning away; held, refolded.',
  [k(), k(ln='lift', **UP), k(ln='side-chamber', lean=(0, -2), af=band(-60, -80), **UP)] + h2(k(ln='kx-joint', lean=(1, -5), af=band(-55, -70), root=(3, 0), **UP)) + [k(ln='side-chamber', lean=(0, -2), af=band(-60, -80), root=(-3, 0), **UP), k()],
  LEGT, 'medium', ST(3, 26, 34), 'E: +3 on the thrust, -3 back (net 0)'),
 'kaJumpFront': mk('Jumping Front Kick', 3, 'Jumping Front Kick: the lead knee is thrown up to start the jump (body ghost), the legs switch in the air and the rear foot snaps up into the face at the top, lead leg tucked; lands and settles.',
  [k(), k(bob=(5, 5, 5), lean=(1, 3), ln='kx-back', lf='kx-front'), k(ln='kx-hang', lf='kx-knee-l', bob=(0, 0, 0), lean=(0, 1), root=(3, -7))] + h2(k(ln='kx-jump', lf='kx-jtuck', bob=(0, 0, 0), lean=(1, -3), root=(3, -3))) + [k(bob=(4, 4, 4), ln='kx-back', lf='kx-front', lean=(1, 2), root=(-3, 10)), k(root=(-3, 0))],
  [46, 20, 12, 12], 'heavy', ST(3, 26, 11), 'E: +3 +3 the jump (dy -7 -3, whole body), -3 -3 back (net 0)'),
 'kaFlyingSide': mk('Flying Side Kick', 3, 'Flying Side Kick: a deep load, then the fighter leaps (body ghost) and turns side-on, one leg folded under it, the other thrust out level heel first, torso back; it lands in the air, held 3, and the feet drop to the floor.',
  [k(), k(bob=(5, 5, 5), lean=(1, 4), ln='kx-back', lf='kx-front'), k(ln='side-chamber', lf='kx-fly-tuck', bob=(0, 0, 0), lean=(0, -1), root=(5, -8))] + h3(k(ln='kx-fly', lf='kx-fly-tuck', bob=(0, 0, 0), lean=(1, -6), af=band(-55, -70), root=(4, -2))) + [k(bob=(4, 4, 4), ln='kx-back', lf='kx-front', lean=(1, 2), root=(-4, 10)), k(root=(-5, 0))],
  [46, 24, 12, 12], 'heavy', ST(3, 29, 19), 'E: +5 +4 the leap (dy -8 -2, whole body), -4 -5 back (net 0)', 3),
 'kaKnee': mk('Knee Strike (Hiza-geri)', 3, 'Knee Strike (Hiza-geri, Kyokushin): both hands reach up for the head and shoulders, then drag straight down past the hips as the rear knee drives up into the body, support leg straight; held.',
  [k(), k(an=P(-95, -115), af=P(-90, -110), lean=(1, 3), root=(4, 0)), k(an=P(-95, -115), af=P(-90, -110), ln='lift', **UP, lean=(1, 4), root=(2, 0))] + h2(k(an=band(40, 5), af=band(-20, -30), ln='kx-knee', lean=(2, 3), root=(2, 0), **UP)) + [k(ln='lift', **UP, root=(-4, 0)), k(root=(-4, 0))],
  [44, 30, 10, 10], 'heavy', ST(3, 12, 17), 'E: +4 +2 +2 in, -4 -4 back (net 0)'),
}
def _spinhook():
    ab, act, intent, fr, faces, _, x = M.CLIPS['mtSpinHookKick']; fr = [dict(f) for f in fr]; fr[0] = k(); fr[-1] = k()
    fr[-2] = k(ln='lift', root=(-2, 0), **UP)
    return (ab, act, 'Spinning Hook Kick (Karate): the approved Spinning Hook Kick body, entered from and returned to the Karate stance. ' + intent, fr, faces, _, dict(x, extra=B.tgt(ab, act), anchored=ST(act, 17, 4)))
CLIPS['kaSpinHookKick'] = _spinhook()

# ---- defence: no target, no hitbox ------------------------------------------------------------------------------------
def dfn(ab, act, intent, fr, rm, fps=12):
    return (ab, act, intent, fr, ['squint' if 0 < i < len(fr) - 1 else None for i in range(len(fr))], None, dict(fps=fps, rm=rm))
CLIPS.update({
 'kaTaiSabaki': dfn('Karate Tai Sabaki', 2, 'Karate Tai Sabaki: the fighter pivots on the front foot, the body turning and sliding back off the line (body ghost) with the open lead hand guiding the attack past; held 2, then back on the line.',
  [k(), k(af=P(-70, -130), lean=(0, -1), ln='kx-pass', lf='kx-high-front', root=(-3, 0))] + h2(k(af=P(-55, -165), an=band(35, -70), lean=(0, -5), ln='kx-high-back', lf='kx-high-front', bob=(2, 2, 2), root=(-4, 0))) + [k(af=band(-60, -120), root=(4, 0)), k(root=(3, 0))], 'E: -3 -4 off the line, +4 +3 back (net 0)'),
 'kaIrimi': dfn('Irimi Step', 2, 'Irimi Step: a long low slide in past the attack (body ghost), the rear palm clearing beside the cheek and the lead hand already reaching past the opponent; held 2, then out again.',
  [k(), k(an=P(-60, 215), af=band(-50, -90), lean=(1, 3), root=(4, 0), **DEEP)] + h2(k(an=P(-65, 200), af=P(-80, -88), lean=(1, 7), root=(6, 0), **XDEEP)) + [k(an=band(0, -70), root=(-5, 0)), k(root=(-5, 0))], 'E: +4 +6 in, -5 -5 back (net 0)'),
 'kaBlocks': dfn('Blocks', 2, 'Blocks: three receiving techniques in a row, each held, the other fist at the hip: rising block (rear forearm slanted up over the brow), inside forearm block (rear forearm upright in front of the chest), downward block (rear arm swept down over the front knee).',
  [k(), k(an=band(-20, -100), af=band(-80, -110), lean=(0, 1))] + h2(k(an=band(-118, -168), af=HIP, lean=(0, -1))) + [k(an=band(-10, -150), af=band(-50, -80), lean=(0, 1))] + h2(k(an=band(-52, -170), af=HIP, lean=(0, 0), bob=(3, 3, 3), lf='ka-lead-low'))
  + [k(an=band(-60, 150), af=band(-70, -80), lean=(0, 1))] + h2(k(an=band(-50, -46), af=HIP, lean=(1, 3), **DEEP)) + [k()], 'in place', 10),
 'kaCrescentParry': dfn('Crescent Parry', 4, 'Crescent Parry (Shorin-ryu): both open hands turn a full circle in front of the body, one rising as the other falls, catch the attack and close on it, one palm high and one low; held 2, then back to the stance.',
  [k(), k(an=P(-30, -60), af=P(-125, -160), lean=(0, 0), bob=(3, 3, 3), lf='ka-lead-low'), k(an=P(-75, -120), af=P(-80, -70), lean=(0, -1), bob=(3, 3, 3), lf='ka-lead-low'), k(an=P(-110, -165), af=P(-35, -60), lean=(0, -1), bob=(3, 3, 3), lf='ka-lead-low')]
  + h2(k(an=band(-100, -100, fistKind='heel'), af=P(-55, -58), lean=(1, 3), root=(1, 0), **DEEP)) + [k(root=(-1, 0))], 'E: +1 on the catch, -1 back (net 0)'),
})

SMEAR = {'kaLeadPunch': ('far', 0), 'kaReversePunch': ('near+arm-far', 0, 0.78), 'kaLungePunch': ('near+arm-far', 0, 0.78), 'kaPalmHeel': ('near+arm-far', 1, 0.7), 'kaSpearHand': ('near+arm-far', 0, 0.78), 'kaForeKnuckle': ('near+arm-far', 0, 0.78),
         'kaShortBody': ('near', 1), 'kaNagashi': ('far+arm-near', 1), 'kaTobikomi': ('far', 0), 'kaTsukkomi': ('near', 1), 'kaEmpi': ('near', 1),
         'kaRisingPunch': ('near', 1), 'kaHookPunch': ('near', 1), 'kaKnifeHand': ('near+arm-far', 1, 0.85), 'kaRidgeHand': ('near', 1), 'kaBackfist': ('far', 1),
         'kaFrontKick': ('leg-near', 0), 'kaRoundhouse': ('leg-near', 1), 'kaGedanMawashi': ('leg-near', 1), 'kaBackKick': ('leg-near', 0), 'kaSpinBackKick': ('leg-near', 0), 'kaCrescent': ('leg-near', 1),
         'kaBandal': ('leg-near', 1), 'kaAxeKick': ('leg-near', 1), 'kaStompKick': ('leg-near', 0), 'kaJointKick': ('leg-near', 0), 'kaSpinHookKick': ('leg-near', 1), 'kaJumpFront': ('leg-near', 0), 'kaFlyingSide': ('leg-near', 0), 'kaKnee': ('leg-near', 0)}
ONION = {'kaLungePunch': [2], 'kaNagashi': [1], 'kaTobikomi': [2], 'kaSpinBackKick': [2], 'kaSpinHookKick': [3], 'kaJumpFront': [2], 'kaFlyingSide': [2], 'kaTaiSabaki': [1], 'kaIrimi': [1]}
BACK = {'kaSpinBackKick': [2], 'kaSpinHookKick': [3]}      # back-to-camera turn frames (mt_sheet's N-figure path)
M.BACK.update(BACK)
for s_, fr_ in BACK.items():
    c_ = list(CLIPS[s_]); c_[6] = dict(c_[6], front={q: {} for q in fr_}); CLIPS[s_] = tuple(c_)
FLIP = {}
for s_, c_ in CLIPS.items():
    fl = [bool(f.pop('flip', 0)) for f in c_[3]]
    if any(fl): FLIP[s_] = fl
CLIPS['kaTobikomi'][6]['extra'] = dict(CLIPS['kaTobikomi'][6]['extra'], travel={'rule': 'gap closer (sheet reach 2): the fighter ends the clip 18 px further forward (sum of rootMotion); the game moves the fighter by that distance', 'E': 18})
STAT = 'E/W approved by user 2026-12-30 11:47 ET (v1, balance sheet Karate; from and back to karateGuard; limb-synced smear before impact, whole-body onion on travel; E/W; W mirrors E; S/N after approval)'
APPROVED = {}
astro.CLIPS.update(CLIPS)
astro.APPROVED.update({q: APPROVED.get(q, STAT) for q in CLIPS})
FAMILIES = {'straights': ['kaLeadPunch', 'kaReversePunch', 'kaLungePunch', 'kaPalmHeel', 'kaSpearHand', 'kaForeKnuckle', 'kaShortBody', 'kaNagashi', 'kaTobikomi', 'kaTsukkomi', 'kaEmpi'],
            'curves': ['kaRisingPunch', 'kaHookPunch', 'kaKnifeHand', 'kaRidgeHand', 'kaBackfist'],
            'kicks': ['kaFrontKick', 'kaRoundhouse', 'kaGedanMawashi', 'kaCrescent', 'kaBandal', 'kaAxeKick', 'kaStompKick', 'kaJointKick', 'kaKnee'],
            'spins-jumps': ['kaBackKick', 'kaSpinBackKick', 'kaSpinHookKick', 'kaJumpFront', 'kaFlyingSide'],
            'defence': ['kaTaiSabaki', 'kaIrimi', 'kaBlocks', 'kaCrescentParry']}

WIDE = ('kaTobikomi', 'kaJumpFront', 'kaFlyingSide', 'kaSpinBackKick', 'kaSpinHookKick')   # gap closer, jumps and turned clips draw in the 96 px cell (ruling 2026-12-15)

def spec(st):
    f_ = astro.D + st + '.json'
    os.makedirs(astro.D + st, exist_ok=True)
    astro.spec(st)
    s = astro.load(f_)
    if st in FLIP: s['faceFlip'] = FLIP[st]
    if st in BACK: s['facingOverride']['to'] = 'N'
    for c in s['clips'].values():
        if isinstance(c, dict): c['next'] = 'karateGuard'
    s['clips']['rule'] = 'starts and ends in the approved karateGuard frame and returns to that idle (next: karateGuard)'; s['stance'] = 'Karate Stance'
    if st in WIDE: s['cell'] = {'size': 96}
    astro.save(s, f_)

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--fx' in a: astro.fx(a[a.index('--fx') + 1]); sys.exit()
    for st in (a or CLIPS): spec(st)
