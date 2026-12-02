# Astrological (Sign) kit animations: plan

Source: the "Sign Kits" tab of AstroFighters_Abilities (live canonical, V3.4). It has 12 signs with 8 abilities each, 96 in total: 36 Taijutsu, 36 Ninjutsu and 24 Genjutsu.

Testbed status (af-anim-map-v3.js on claude/armor-class-sprites, 9bd6269): none of the 96 has its own clip.
- Generic "exact": 9 abilities. Iron Fist, Shatter Punch and Echo Fist borrow the jab or cross. Spinning Top borrows the spin roundhouse and Adamantine Shin the low kick. Flow Dodge and Evasive Sway borrow the weave, and Mach Dash, Feather Step and Slide Counter borrow the sprint.
- Stand-in: 18 Taijutsu play the cross, jab, snap kick, low kick, block or sprint. Mach Lunge, Bull Rush and Tidal Slam play sprint → cross.
- Missing: 9 Taijutsu (Inner Gate, King's Posture, Battle Roar, Mountain Stance, Prismatic Skin, Static Shell, and others) and all 60 Ninjutsu and Genjutsu, which play no motion or a bolt.

## Order

The work goes in sheet order, sign by sign, so each sign's kit is finished as one set.
1. Fire: Aries, Leo, Sagittarius
2. Earth: Taurus, Virgo, Capricorn
3. Air: Aquarius, Libra, Gemini
4. Water: Cancer, Scorpio, Pisces

Within each sign the order is Taijutsu, then Ninjutsu, then Genjutsu.
- The first Genjutsu clip (Blind Rage) sets the look of the genjutsu cast. Later Genjutsu clips change the gesture and the fx for each ability, but keep one state per ability.
- The first Ninjutsu clip (Blast Wave) sets the look of the element seal-and-release, the same way.
- S/N for a sign is drafted once that sign's E/W clips are approved.

## Rules carried over

- One state per ability.
- Every clip starts from and returns to the approved boxing guard (hitReact frame 6).
- Effects use the sign's element colours (Christopher 2026-10-27). Fire is reds, oranges and yellows, and Sagittarius adds select black and purple flames. Earth is earth and crystal tones, and water is water and ice tones. Air stays white/pale until ruled.
- Every genjutsu marks its target (Christopher 2026-10-27): the shared looping state genjutsuAfflicted (sagging guard, slow sway, glowing eyes, thin aura, three motes and a dotted ring circling over the head) plays on the target while the genjutsu holds; drawn in fire colours, with a recolour table for Sagittarius, earth, water and air in its spec.
- Hands over the body get a 1px outline.
- Rotations are quarter turns only.
- S/N is drafted against E/W using projection lines, which are never shown in candidates.
- Auras follow the outline of the hair, and copies of the caster wear what it wears (Christopher 2026-11-03): never baked, drawn by the testbed from the fighter's own look. Full rules in /mnt/project-files/hex-sprites/ANIMATION_RULES.md.
- Air is white/pale silver with a light touch of the System Crash green #39e75f (2026-11-03).

## Done so far

| Ability | State | Status |
| --- | --- | --- |
| Mach Lunge | machLunge | E/W v5 APPROVED 2026-10-27: approved sprint stride with flaming feet, fire wake and four afterimages, then shoulder check with a flame flare; 40 px travel |
| Shatter Punch | shatterPunch | E/W v3 APPROVED 2026-10-27: flame swirl round the cocked arm, white-hot flash, fire shock ring, cracks and shards |
| Blast Wave | blastWave | v3 APPROVED 2026-10-27, all four rows: turns to face S, crouch gathering embers, roar release with fists driven down and out, spiked fire aura, sonic-boom rings |
| Explosive Runes | explosiveRunes | E/W v1 APPROVED 2026-10-27: seal with a spark, low sowing sweep of the palm, fire falls and burns rune circles into the floor, then they smoulder |
| Meteor | meteor | E/W v2 APPROVED 2026-10-27 (ultimate, 16 frames, the cap): deep seal with rising embers and a growing spiked fire aura, palm raised as the fireball swells to radius 11, white flash, hurled up and away with a thick fire tail and falling embers, glow fades back to guard (testbed drops it next turn) |
| Blind Rage | blindRage | E/W v1 APPROVED 2026-10-27 (genjutsu template): one-hand seal at the chest, eyes kindle then flare, dark crimson aura and rage wisps, widening red rage waves pulse from the eyes toward the target |
| Killing Intent | killingIntent | E/W v3 APPROVED 2026-10-27 (illusory demon mask over the head, clawed crouch); v2 notes (Christopher: more menacing): horned demon face looms up behind (outline, solid, eyes, fangs), near-black blood-red aura, dread pooling at the feet, creeping 2 px step; hands fall loose, head lifts, eyes flare, jagged killing-intent waves roll toward the target; target takes genjutsuAfflicted |
| Under Genjutsu (target mark) | genjutsuAfflicted | E/W v1 APPROVED 2026-10-27: looping target state for every genjutsu, fire colours |
| Inner Gate: Adrenaline | innerGateAdrenaline | E/W v3 APPROVED 2026-10-27 (canon A5: toggle, active until 0 HP or deactivated; look persists while active): strain, gate burst, orange-red aura that lingers, red skin flush and veins (skin-fx / arms-fx layers), self-burn flames; testbed keeps the look while the buff lasts (spec "linger") |
| King's Posture (Leo) | kingsPosture | E/W v4 APPROVED 2026-10-27 (Christopher asked to see it E facing; 4bdacc1): keeps its facing, double biceps in profile (near arm forward, far arm back, fists by the head), same aura and mane. Previous: v3 candidate (Christopher: double biceps flex, same aura and fx): turns S, front double biceps with a squeeze on the peak frame, golden aura and symmetric flame mane |
| Sun Palm (Leo) | sunPalm | E/W v2 APPROVED 2026-10-27; was candidate (Christopher: more fx): flame swirl round the drawn-back arm, bigger sun, white-hot flash, fire shock ring with cracks, starburst, flame licks and embers on contact |
| Battle Roar (Leo) | battleRoar | E/W v1 APPROVED 2026-10-27: big breath, lunging roar with hands flung back, flame mane bursts, golden roar waves |
| Solar Lance (Leo) | solarLance | E/W v2 APPROVED 2026-10-27: arm swirl and bigger sun on the charge, thicker beam with spitting sparks, starburst, shoulder backblast, gold aura; spec extra.beam has the testbed draw the beam on to the target |
| Radiance (Leo) | radiance | E/W v4 APPROVED 2026-10-27 (Christopher asked to see it E facing; 4bdacc1): keeps its facing, fists driven down at the sides, same erupting aura drawn per row (flare 'every'). Previous: v3 candidate (Christopher: like a power-up reference image): turns S, fists clenched low at the sides, towering gold aura erupting from the ground (translucent body, jagged spikes fanning up and out, floor ring), turns back with 2 px gold aura and motes; spec extra.linger keeps that look until the buff ends |
| Supernova (Leo) | supernova | E/W v2 APPROVED 2026-10-27 (50c8b58; Christopher: more build-up, longer apex): 16 frames at 8 fps, five-frame trembling seal with gathering light, star swells over two frames (core, core2), flash held three frames with a pulse (flash2), rings, drain. v1 (14 frames): deep seal while light motes stream inward, turns S with a star at the heart, arms thrown wide, white flash swallowing the cell, rings of light (white to red) and sun rays blasting out, glow drains, turns back |
| Spotlight (Leo) | spotlight | E/W v3 APPROVED 2026-10-27 (50c8b58; Christopher: lean forward a little). v2 (Christopher: lower the arms, cone from the eyes; 8343c46): arms dropped to the sides, chin lifted, gold eyes blaze and the cone pours from the eyes (cone 'from': 'eye'). v1: palm raised beside the face toward the target, eyes kindle gold, small sun in the palm, translucent gold cone of light pours toward the target; target takes genjutsuAfflicted |
| Kneel (Leo) | kneel | E/W v1 APPROVED 2026-10-27; was candidate: rises tall, hand raised high then brought down palm-out commanding; gold eyes, illusory crown of light over the head with the flame mane behind, dome-shaped gold pressure waves sinking toward the target; target takes genjutsuAfflicted |
| Spinning Top (Sagittarius) | spinningTop | E/W v1 APPROVED 2026-10-28 (68b2808): crouch, tuck onto the head with hands braced either side, legs flung into a wide V and spun (V open, edge-on, open from behind, edge-on), fire bursting off the feet, a ring of fire with purple/black licks whirling at foot height, sparks on the floor; tucks and rolls back to the guard. The rig has no upside-down pose: those frames are posed upright and every layer turned 180 degrees after the render (astro.py invert()) |
| Leash Kick (Sagittarius) | leashKick | E/W v2 APPROVED 2026-10-28 (fea7941; Christopher: more of an axe kick): same double pirouette, then straight leg swung high over the head and heel chopped down onto the target, fire streak and burst on the way down. v1 (7fcc99c): two pirouettes on the lead foot (spinPivot borrow, twice) inside a growing ring of fire with purple/black licks (astro.py spinFire), side chamber, heel thrust with flame burst and purple licks along the leg |
| Flow Dodge (Sagittarius) | flowDodge | E/W v1 APPROVED 2026-10-28 (4d565a4): arms shaken loose into a low easy guard, eyes closed, sways back and forward on the beat (2 px, lean +-6), loose hands swinging, fire aura pulsing on the beat, purple/black wisps off the shoulders; 8 fps |
| Wisp Fire (Sagittarius) | wispFire | E/W v1 APPROVED 2026-10-28: seal with a purple spark, small purple/black flames kindle and circle the open near hand, dim purple aura; palms pushed out near, far, near, far, a purple wisp (white-hot head, black tail) leaving with each push; spec extra.projectile has the testbed fly four wisps to the target (frames 4-7) and pull chakra motes on hit |
| Cauterize (Sagittarius) | cauterize | E/W v1 APPROVED 2026-10-27 (d84e1d7): seal, open near palm pressed to the ribs, teeth gritted; fire with purple/black licks flares from under the hand, warm aura, embers, heat shimmer; hand comes away, smoke curls off the sealed wound, warm motes rise |
| Dogma (Sagittarius) | dogma | E/W v1 APPROVED 2026-10-28: two fingers to the temple, purple motes looping round over the head on a dotted ring, eyes kindle purple then flare; fingers thrust at the target and purple belief waves (white core, purple/black rim) roll out from the eyes, widening; target takes genjutsuAfflicted in Sagittarius colours |
| Soul Pressure (Sagittarius) | soulPressure | E/W v1 APPROVED 2026-10-28: hands lowered, eyes closed, dark purple/black spirit-flame aura with wisps; eyes snap open purple, open palm extended and pressed slowly down, dome-shaped spirit pressure waves sink toward the target; target takes genjutsuAfflicted in Sagittarius colours |
| Soulfire Bomb (Sagittarius, new Ultimate ninjutsu, canon A12) | soulfireBomb + soulfireBombStuck + soulfireBombDetonate | v1 candidate 2026-11-05 16:40 (77a95270; Christopher 16:35): a small will-o'-wisp darts from the fingertips (projectile from frame 4) and sticks to the target's chest on frame 7; it grows on the target (stuck frames 0-11, loop 12-15) and at the start of turn two swells white-hot and explodes, radius 2 centred on the bearer (runtime extra.zone centre bearer, frame 3). Replaces the overhead-orb v0. v2 candidate 16:45 (Christopher 16:39: the ultimate treatment): 16-frame cast with a long build-up (floor flames, blazing aura, wisp kindling and swelling on the fingertips), white flash and ring on the flick, flame-tailed wisp lands frame 13; bomb pulses rings in the loop; detonate 16 frames, explosion frame 5 (soul_blast2: flash, core, dome with black flame tongues, two floor rings, smoke). Awaiting verdict |
| Mountain Stance (Taurus) | mountainStance | E/W v1 APPROVED 2026-10-28 (a651ae52): hands drop, lead knee lifted high and stamped (sumo shiko), cracks, dust and stones; rear knee lifted and stamped; sinks into a deep wide stance, fists at the hips, earth aura (brown) with crystal flecks and teal crystal shards pushing up from the cracks; rises to the guard |
| Iron Fist (Taurus) | ironFist | E/W v1 APPROVED 2026-10-28 (5d11ccb0): Shatter Punch body (weight back, rear fist cocked by the ear, straight drive), earth/crystal arm swirl (soil brown tail, teal crystal head, glints on the knuckles), crystal-white flash, teal/brown shock ring and cracks, stone chips and dust on contact (fire helpers recoloured via recolor=EARTH_RECOLOR) |
| Bull Rush (Taurus) | bullRush | E/W v2 APPROVED 2026-10-28 (Christopher 2026-10-28: arms pointed forward, not swept back, during the sprint; both arms reaching forward ahead, alternating slightly, e1f5ef2). v1: low sprinter set, rear foot paws grit back; approved sprint head down, dust and stones at every stride, dust cloud behind, dust-brown motion streak; arms tucked, head dropped, shoulder ram with rock chips, dust and crystal shards; 40 px travel (extra.travel) |
| Oak Flesh (Taurus) | oakFlesh | E/W v6 APPROVED 2026-10-28 14:25 (6d538de; v6, Christopher 2026-10-28: grain streaks over the face too; every hair style turns to moss from frame 4, hairTo + hair_to(), linger hair map). v5 (Christopher 2026-10-28: v3 grey read as zombie skin; three options A honey oak / B mossy / C walnut in oak-flesh-v4-colour-options; he asked for all three combined: honey oak base #d8a248, walnut grain streaks #4a2c18, 2 px moss patches #7d863c, face clear; linger matches). v3 (v3, Christopher 2026-10-28, v2 did not read on Tone 4: lighter greyer oak #b89e74 with wavy grain streaks #6e5538 off the face; comparison oak-flesh-v3-skin-tones). v2 (Christopher 2026-10-28: bark more opaque, alpha 225 from 170, linger 225; skin-tone comparison oak-flesh-v2-skin-tones). v1: seal at the chin, sinks into the knees, eyes closed, earth aura; fists driven down by the hips and the skin hardens to oak (bark-brown tint, dark wood grain down arms and neck via flush() tintColors), chips, dust, crystal glints; returns to guard still in bark; spec extra.linger keeps the bark look while the buff lasts (proposal, not yet ruled) |
| Ironwood Kanabo (Taurus) | ironwoodKanabo | E/W v2 APPROVED 2026-10-28 (Christopher 2026-10-28: rises from the earth, better design after his reference in taurus/references/kanabo-reference.png): seal, palms swept down low, floor cracks in front; palms draw up and the club rises out of the crack head first (dark iron, spike rows both sides, studs, rounded cap, tapered cone, cord grip, ring pommel; astro.py kanaboRise()); near fist grips it as it clears the floor, lifts it free; back to guard. extra.weapon: kanabo weapon layer + Kanabo idle still to build |
| Root Sanctuary (Taurus) | rootSanctuary | E/W v2 APPROVED 2026-10-28 (Christopher 2026-10-28: more root hairs; 1 px hairs fray off both edges of the roots and rootlet tips). v1 (6ce4904): seal, sink, fists driven down; two gnarled roots burst from floor cracks either side, climb and arch into a dome over the head (drawn behind the fighter), teal crystal buds, runners along the floor; roots sink back, back to guard; spec extra.linger proposes a faint root/crack ring at the feet while FORT +20% lasts (proposal) |
| Material Fixation (Taurus) | materialFixation | E/W v1 APPROVED 2026-10-28 (6ce4904): near palm up at the chest, an illusory teal crystal gem forms and sparkles, eyes kindle teal; palm offered out, the gem drifts toward the target trailing glitter while teal fascination waves roll from the eyes; target takes genjutsuAfflicted in earth colours (Disarm) |
| Planetary Pressure (Taurus) | planetaryPressure | E/W v1 APPROVED 2026-10-28 (6ce4904): near hand raised palm up, an illusory planet (soil brown, teal crystal ring) swells in front of it, eyes kindle teal; fist hauled down while sinking into the knees, planet collapses into dome-shaped gravity waves sinking toward the target with falling gravity dashes; target takes genjutsuAfflicted in earth colours (Slow) |

Tool: tools/astro.py on Shadesovereyes/Astro-Fighters-Playtest claude/busy-dirac-ejzeh7 (a copy is in hex-sprites/tools/). Previews are in hex-sprites/astro/<sign>/.

## Virgo (part 6, 2026-10-28)

| Ability | State | Status |
| --- | --- | --- |
| Silica Strike (Virgo) | silicaStrike | E/W v1 candidate (1c1566f): drops low and scoops sand, fist cocked by the ear with sand trickling, strike at the face that opens and sprays sand, burst and drifting sand cloud (_sandcloud(); sand palette S/s/Z) |
| Flowing Sand Parry (Virgo) | flowingSandParry | E/W v1 candidate (1c1566f): arms shaken loose, eyes closed, sand trickling from the fingers, sand aura, illusory hourglass beside the head, grains hanging still in the air; eyes snap open teal and the lead open hand sweeps up across in a parry trailing a sand arc |
| Wither Palm (Virgo) | witherPalm | E/W v1 candidate (1c1566f): five quick alternating open-palm strikes (chest, throat, ribs, solar plexus, chest), teal flash on each vital point and dull dust draining off; new anchored() anchor 'farhand' |
| Sand Burial (Virgo) | sandBurial + sandBuried | E/W v1 candidate (492b821): seal and sink, palms swept low send sand streaming along the floor, palm raised then clenched to crush, trembling. Target state sandBuried (extra.targetState, loopFrom 4): sand heaps round the legs, swells into a rounded coffin over the chest (arms flung up, pain), falls back to a waist mound that loops while rooted |
| Sandstorm (Virgo) | sandstorm + sandstormCaught | E/W v1 candidate (492b821): seal, near hand raised and circled with a sand whirl spinning up round it, palm thrust at the target. Target state sandstormCaught (loop): sand tornado (_whirl(), front half over the fighter, back half behind) with crystal and grit shrapnel, fighter shielding its eyes |
| Phantom Plague (Virgo) | phantomPlague | E/W v1 candidate: two fingers up, teal eyes, the caster's shadow pools out, a hunched shadow creature (wraith, teal eyes) claws up behind it, then glides forward past the pointing hand and fades; extra.summon has the testbed draw the wraith following the target (ignores stealth); target genjutsuAfflicted earth |
| Coffin Syndrome (Virgo) | coffinSyndrome | E/W v1 candidate: palm down at the chest, teal eyes, an illusory teal-outlined sand coffin stands up in front, palm pressed down and the coffin slams flat, sand puffs, dome-shaped sand pressure waves bear down toward the target; target genjutsuAfflicted earth |
| Sand Burial v2 target (Virgo) | sandBuried + sandBreakFree | v2 candidate (e32d553; Christopher 2026-10-28 14:35: sand up to the target's neck, show it squeezing, a break-free animation): sand climbs to the neck pinning the arms, the column squeezes (pinch + winding dark bands, frames 4-7 loop); sandBreakFree plays once when the Root ends (cracks, arms burst up and out, chunks blown out in a ring, heap slumps, back to guard; extra.breakFree). Scene preview virgo/sand-burial-scene-v2-* |

**Virgo E/W COMPLETE (2026-10-28 19:30, fb252def):** Silica Strike v5, Flowing Sand Parry v2, Wither Palm v2, Sand Burial v1 + sandBuried v2 + sandBreakFree, Sandstorm v2 + sandstormCaught, Phantom Plague v1 + phantomHaunted v2, Coffin Syndrome v2 + coffinEntombed + coffinBreakOut all APPROVED.

**Capricorn taijutsu APPROVED E/W 2026-10-29 (7579a76d):** Adamantine Shin, Diamond Cutter, Prismatic Skin v1.


## Aquarius genjutsu (part 10, 2026-11-03)

| Ability | State | Status |
| --- | --- | --- |
| System Crash | systemCrash + systemCrashed | E/W v2 candidate (7f38dd1b): target arms held out front groping, no arm over the face |
| Lag Switch | lagSwitch + lagSwitched | APPROVED E/W 2026-11-03 18:29 (v2; 39ea3ef) |

## Libra (part 10, 2026-11-03)

Wind colours (air unruled): white / pale silver with a slate rim. Scenes via hex-sprites/tools/astro_scene.py.

| Ability | State | Status |
| --- | --- | --- |
| Aero Palm | aeroPalm | APPROVED E/W 2026-11-03 18:29 (v2: an airPuck projectile per palm, airSlug on the last; 39ea3ef) |
| Flow Parry | flowParry | E/W v1 candidate (485e0c20): eyes closed, palms float up, air currents curl round the body, feathers rise; eyes open, soft parry sweep with a wind trail |
| Feather Step | featherStep | E/W v1 candidate (485e0c20): blink dash, two long strides of silver afterimages, soft landing, feathers drift down; travel 40 |
| Gale Slicer | galeSlicer | E/W v1 candidate (a97ad965): seal, wind spins round the knife hand behind the head, chop flings a crescent wind blade (extra.projectile galeBlade, hit galeCut) |
| Pressure Blast | pressureBlast + pressureBlasted | E/W v1 candidate (a97ad965): curled palm pushed out, fingers snap open; target: air crushed to a white point then sonic-boom rings, slammed back a step |
| Singularity Sphere | singularitySphere + singularityCaught + singularityRelease | E/W v1 candidate (a97ad965): black speck between the palms crushed into a fist; target swallowed by a vacuum sphere (dark behind, translucent veil over, white rim, inward spiral), hunched trembling loop, pops on release |
| Indecision | indecision + indecisive | E/W v1 candidate: balance scale tips on the palm, wind thought-waves; target torn two ways with an afterimage, scale beside its head tipping; genjutsu mark air |
| Vertigo | vertigo + vertigoSpun | E/W v1 candidate: fingertip traces a growing spiral, flung at the target; target reels in a circle, arms out for balance, spiral and motes over the head; genjutsu mark air |


## Gemini notes (2026-11-03 18:29, part 11)
- Howling Blast v2: ")" sound shockwaves from the mouth toward each target (projectile volley hw3 from the mouth, frames 4-6); AoE/Silence unchanged. Preview gemini/howling-blast-scene-v2.
- Mirage Clone v2 (Christopher ruling): indistinguishable full-colour clone; hostiles currently targeting the caster retarget it; it copies all the caster's movements and attacks, deals no damage, vanishes on first damage (mirageCloneDispel v1). Canon amendment needed. Previews gemini/mirage-clone-scene-v2, mirage-clone-dispel-v1.
## Cancer (Water) — part 11, 2026-11-03
Water colours: W white glint, I #dff6ff ice white-blue, a #7cc8ff light water, A #2f7fe0 deep water, n #1b4f99 deep edge (WATER_RECOLOR / WATER_TRAIL in tools/astro.py). Previews in cancer/.

| Ability | State | Status |
| --- | --- | --- |
| Tidal Slam | tidalSlam | E/W v1 candidate (2897ef3): Bull Rush body; water pools at the feet, wake off the heels, a breaking wave builds behind the sprint (wCrest10-52, drawn behind the fighter), crashes in a crown splash on the shoulder slam; travel 40; preview tidal-slam-scene-v1 |
| Vice Grip | viceGrip | E/W v1 candidate (2897ef3): crab-like low slip-in on a water slick, both hands shoot in high and low wrapped in water pincers, snap shut with a splash; extra.grapple: clinch with the caster holding; preview vice-grip-scene-v1 |
| Hydro Cannon Palm | hydroCannonPalm + hydroWaved | E/W v1 candidate (2897ef3): Shock Palm body; water orb swells in the drawn palm with water swirl, palm slam bursts in a splash and pressure ring, pressure arcs roll forward; target: ripples cross its body, spray bursts out of its back, doubles over, drips; preview hydro-cannon-palm-scene-v1 |
| Water Cutter | waterCutter | E/W v1 candidate (c432151): seal, water gathers along the drawn-back knife hand into a thin blade, level slash flings it (extra.projectile wBladeL from frame 5, hit wCut, target hitReact); preview water-cutter-scene-v1 |
| Whirlpool | whirlpool + whirlpoolCaught + whirlpoolRelease | E/W v1 candidate (c432151): seal, low palm circles over the ground, fist wrench; target: puddle churns into a whirlpool (wVortex, back half behind, near rim over the feet), water spirals up the legs (wHelix), arms out for balance, loop from 4 while Rooted, release drains to a puddle; preview whirlpool-scene-v1 |
| Tsunami | tsunami + tsunamiStruck | E/W v1 candidate (c432151): 16-frame ultimate; seal, water wells up, palms down raise a wave behind the caster (wCrest10-56, thick curling lip), arms up hold it, palms thrust and it rolls forward and crashes; target: wave rears in front, forearms up, crash, engulfed (wEngulf veil over the body), swept back 8 px, drains, doubled over, recovers; previews tsunami-scene-v1, tsunami-outfit-v1 (runtime aura on locs + lamellar) |
| Regression | regression + regressed | E/W v1 candidate (e427e00): palm up, eyes glow water blue, a drop falls into the palm and ripples out, dashed water thought waves; target: guard melts into a knock-kneed toddler stance, arms out stiff, rocking/grabbing loop from 4, bubbles; genjutsu mark water; preview regression-scene-v1 |
| Pacification | pacification + pacified | E/W v1 candidate (e427e00): eyes closed, palms press down calming, ripple at the feet, eyes glow, lullaby lines off the palms; target: eyelids droop, hands open and arms go slack (testbed drops the weapon on frame 2, extra.targetState.dropFrame), drowsy sway loop from 4 at 6 fps, lull lines, bubbles, ripples; genjutsu mark water; preview pacification-scene-v1 |

## Scorpio (Water) — parts 14-15, E/W COMPLETE 2026-11-05

Colours: water and ice (W, I, a, A, n), with Scorpio's shadow (X near-black, x smoky edge) for the stealth work. Cancer is complete (all 8 approved 2026-11-04).

| Ability | State | Status |
| --- | --- | --- |
| Numbing Strikes | numbingStrike + numbed | v2 APPROVED 2026-11-04 (four alternating strikes; renamed, canon A9) |
| Shadow Step | shadowStep | v1 APPROVED 2026-11-04: crouch, shadow pool spreads, sinks into it (bodyRotation dy, opacity fade), pool slides 40 px, rises out and fades into Stealth; extra.floorFx keeps the pool visible while the fighter is invisible |
| Kidney Shot | kidneyShot + kidneyStruck | v2 APPROVED 2026-11-04 (exaggerated water fx); v1 was: half-jab feint at the face, dip and step in, rear hook to the flank, water splash on impact frame 4; target buckles clutching its side |
| Ice Shard | iceShard + iceShardStruck | v1 APPROVED 2026-11-04 21:03 (2b76e70): seal, two-finger point; three ice darts freeze out of the air behind the target (extra.targetFx, frames 3-4) and shoot into its back, impact frame 6; target jolted forward, ice shatters off its back |
| Frost Armor | frostArmor | v1 APPROVED 2026-11-04 21:03 (2b76e70): seal, braced flex, frost over the floor; runtime ice shell (extra.iceShell: ice glaze with facet lines over the figure, 3 px shell round its outline with crystal spikes, linger while the buff lasts), cracks into place with an ice flash on frame 6 |
| Blizzard | blizzard + blizzardStruck | v3.2 APPROVED 2026-11-04 22:29 (lingers 2 turns, diamond-dust flashes, 72a2f7d); v3 (Christopher 21:10: caster-centred AoE radius 3): arms flung wide on frame 10, the testbed storm (extra.zone selfCentered radius 3) races out ring by ring (frames 10/11/12) and rages round the calm eye; preview tool hex-sprites/tools/astro_storm.py, scorpio/blizzard-radius3-v3. v2 was (Christopher 21:03: ultimate, more frames, exaggerated fx): 16 frames, charge inside a body-wide snow vortex (iHelix), white flash frame 9, snow cone from both palms, storm whiteout (iHaze + iSnowXL) over the AoE, impact frame 11. v1 was: seal, palms circle a whirling snow charge before the chest, drive forward; storm rolled over the AoE (extra.zone), impact frame 7; target shields its face, driven back, then a shivering loop from 4 while Slowed |
| Paranoia | paranoia + paranoid | v1 APPROVED 2026-11-04 21:11: fingers to temple, ice-blue eyes, shadow wisps, palm sweeps out, shadow-water waves volley frames 5-6, impact 7; target flinches and darts its guard side to side while pairs of shadow eyes open and close round it (loop from 4); genjutsu mark water |
| Betrayal | betrayal + betrayed | APPROVED 2026-11-05 14:59 (betrayed v2.1: the target's own eyeless silhouette drawn at runtime, extra.shadowDouble; three knife stabs; turns round through S and back). v1 was: palm over heart, eyes kindle, shadow in the palm, waves volley frames 5-6, impact 7; target: a faceless shadow figure (silhouette cut from approved Mausoleum poses, ice-white eyes) rises behind it, raises a knife two-handed and stabs down at its back with a cold flash, melts away; trembling loop from 6 with the figure flickering back; genjutsu mark water |

## Pisces (Water) — parts 15-16, E/W COMPLETE 2026-11-05

Colours: water and ice (W, I, a, A, n); the sign's two fish appear as koi of water (pKoi). Scorpio is complete (all 8 approved 2026-11-05).

| Ability | State | Status |
| --- | --- | --- |
| Evasive Sway | evasiveSway + evasiveSwayIdle | APPROVED E/W 2026-11-05 15:06 (v2 cloud-hands wave, koi orbit, ribbons). Buff idle evasiveSwayIdle (eyes open, looping sway) plays while the buff lasts: v1 candidate d71ba4b |
| Slide Counter | slideCounter | APPROVED E/W 2026-11-05 15:04 (v1) |
| Flow Strike | flowStrike + flowStruck | APPROVED E/W 2026-11-05 15:07 (v2 dramatic impact) |
| Bubble Prison | bubblePrison + bubblePrisoned + bubblePrisonRelease | APPROVED E/W 2026-11-05 15:22 (v1.2: water rises round the target, sphere seals on impact frame 6, kneeling cough release) |
| Hidden Mist | hiddenMist | APPROVED E/W 2026-11-05 15:22 (v1.1: opacity fade, mist disperses completely by frame 12, no linger) |
| Water Dragon | waterDragon + waterDragonSwallowed | APPROVED E/W 2026-11-05 16:21 (v3: dragon coils 1.5 turns round the caster then arcs onto the target, runtime extra.serpent coil record, impact 13; target engulfed, tumbles, bursts free, kneeling cough). Ultimate at 30 chakra proposed, canon decision pending |
| Siren's Lure | sirensLure + sirenLured | APPROVED E/W 2026-11-05 15:57 (v2: ethereal siren rises behind the target, hands over ears, sinks to one knee, loop 5-11) |
| Escapism | escapism + escapismSlept | APPROVED E/W 2026-11-05 16:09 (v2.2: kneel, sit back on the heel, two-step recline, sleeps on its back legs together, loop 10-13, release 14 then getUp) |
