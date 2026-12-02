# Ability animation coverage

Updated 2026-11-06 for testbed v98 (yellowlotuscg/astro-fighters `claude/astro-all-signs` b56d70de, PR #151). Rig `web/characters/male.json`, 351 states.

This revision was derived by reading `web/af-anim-map-v3.js`, `web/af-sprites-v3.js` and `web/af-core.js` at that commit, not by running `tools/report-ability-animations.mjs` (running repo code was blocked in this session). It also counts techniques that `af-sprites-v3.js` wires outside the anim map (trap clips, clinch and Mount pair clips, Single Leg Shot, Pull Guard, Flying Triangle, Struggle), which the script reports as missing.

259 abilities can be used by a rigged fighter. The 25 beast and undead abilities stay glyph tokens and are not counted.

| Fit | Abilities | Meaning |
| --- | ---: | --- |
| exact | 195 | the technique plays its own clip (10 of these are unapproved candidates) |
| stand-in | 16 | a nearby clip plays until the technique's own frames exist |
| missing | 48 | no clip of its own; chakra techniques play the generic cast, the rest play no motion |

Sign kit clips are E/W only (W mirrors E): the fighter turns E/W to play them. S/N are still to author.

## Wired but not approved

Flow Parry, Feather Step, Gale Slicer, Pressure Blast, Singularity Sphere, Indecision, Vertigo (Libra, v1 2026-11-03), Mach Dash, Phantom Legion (Gemini), Soulfire Bomb v2 (Sagittarius Ultimate). Each rig state's status says CANDIDATE.

## Reskins blocked by a stale anim-map entry

These NPC moves are renames of a technique that has an approved clip, but `BY_NAME` still lists them as `no(...)`, which wins over the source clip. Deleting the entry makes each play its source's clip.

| Ability | Source with a clip |
| --- | --- |
| Focus | Charge Chakra |
| Conjure Barrier | Earth Wall |
| Warding Sigil | Guardian Barrier |
| Grab | Clinch |


## Missing and stand-in, by frame set

| Frame set | Abilities |
| --- | --- |
| hand seals / ninjutsu cast | Abyss Release: Drowning Dark, Blaze Release: Kagutsuchi, Boil Release: Corrosive Vapor, Corrosion Release: Rust Plague, Explosion Release: Landmine Fist, Flux Release: Ebb Tide, Ice Release: Absolute Zero, Lava Release: Molten Field, Magnet Release: Iron Verdict, Sand Release: Desert Shroud, Scorch Release: Solar Mummification, Storm Release: Laser Circus, Typhoon Release: Skysplitter |
| eye technique (dojutsu) | Death Line, Grand Cross, Gravity Well, Lag Spike, Lunar Bind, Polarity Switch, Red String, Sleep Walk, Soul Rip, Yata Beam |
| eye awakening | Open Amaterasu, Open Benzaiten, Open Daikokuten, Open Hachiman, Open Izanami, Open Omoikane, Open Raijin, Open Ryujin, Open Taizan, Open Tsukuyomi |
| hook / uppercut | Body Shot (stand-in), Cheap Shot (stand-in), Dirty Boxing (stand-in), Haymaker (stand-in), Knuckle Haymaker (stand-in), Uppercut (stand-in), Wild Swing (stand-in) |
| medical healing | Wood Release: World Tree, Cellular Activation, Dark Communion, Palm Healing |
| power-up / aura | Crystal Release: Jade Bulwark, Steel Release: Impervious |
| barrier cast | Conjure Barrier, Warding Sigil |
| genjutsu cast | Phantom Haunt, Waking Nightmare |
| clinch, throws and ground grappling | Grab, Kazushi |
| kusarigama chain throw / snare | Blade Throw, Cord Garrote |
| headbutt | Headbutt (stand-in) |
| elbow strike | Shoulder Charge (stand-in) |
| open-palm strike | Viper Strike (stand-in) |
| clinch entry (grab) | Clinch (stand-in) |
| kusarigama sickle | Kyoketsu-Shoge Stance (stand-in) |
| machete chop | Machete Slash (stand-in) |
| katana hilt strike | Shield Bash (stand-in) |
| katana parry | Shield Block (stand-in) |
| katana thrust | Spear Thrust (stand-in) |
| chakra charge / focus | Focus |

## Every rigged ability not yet on its own approved clip

| Ability | Kit | Fit | Plays now | Needs |
| --- | --- | --- | --- | --- |
| Abyss Release: Drowning Dark | Bloodline | missing | generic cast (temporary stand-in) | hand seals / ninjutsu cast |
| Blaze Release: Kagutsuchi | Bloodline | missing | generic cast (temporary stand-in) | hand seals / ninjutsu cast |
| Boil Release: Corrosive Vapor | Bloodline | missing | generic cast (temporary stand-in) | hand seals / ninjutsu cast |
| Corrosion Release: Rust Plague | Bloodline | missing | generic cast (temporary stand-in) | hand seals / ninjutsu cast |
| Crystal Release: Jade Bulwark | Bloodline | missing | generic cast (temporary stand-in) | power-up / aura |
| Explosion Release: Landmine Fist | Bloodline | missing | generic cast (temporary stand-in) | hand seals / ninjutsu cast |
| Flux Release: Ebb Tide | Bloodline | missing | generic cast (temporary stand-in) | hand seals / ninjutsu cast |
| Ice Release: Absolute Zero | Bloodline | missing | generic cast (temporary stand-in) | hand seals / ninjutsu cast |
| Lava Release: Molten Field | Bloodline | missing | generic cast (temporary stand-in) | hand seals / ninjutsu cast |
| Magnet Release: Iron Verdict | Bloodline | missing | generic cast (temporary stand-in) | hand seals / ninjutsu cast |
| Sand Release: Desert Shroud | Bloodline | missing | generic cast (temporary stand-in) | hand seals / ninjutsu cast |
| Scorch Release: Solar Mummification | Bloodline | missing | generic cast (temporary stand-in) | hand seals / ninjutsu cast |
| Steel Release: Impervious | Bloodline | missing | generic cast (temporary stand-in) | power-up / aura |
| Storm Release: Laser Circus | Bloodline | missing | generic cast (temporary stand-in) | hand seals / ninjutsu cast |
| Typhoon Release: Skysplitter | Bloodline | missing | generic cast (temporary stand-in) | hand seals / ninjutsu cast |
| Wood Release: World Tree | Bloodline | missing | generic cast (temporary stand-in) | medical healing |
| Death Line | Dojutsu | missing | generic cast (temporary stand-in) | eye technique (dojutsu) |
| Grand Cross | Dojutsu | missing | generic cast (temporary stand-in) | eye technique (dojutsu) |
| Gravity Well | Dojutsu | missing | generic cast (temporary stand-in) | eye technique (dojutsu) |
| Lag Spike | Dojutsu | missing | generic cast (temporary stand-in) | eye technique (dojutsu) |
| Lunar Bind | Dojutsu | missing | generic cast (temporary stand-in) | eye technique (dojutsu) |
| Open Amaterasu | Dojutsu | missing | generic cast (temporary stand-in) | eye awakening |
| Open Benzaiten | Dojutsu | missing | generic cast (temporary stand-in) | eye awakening |
| Open Daikokuten | Dojutsu | missing | generic cast (temporary stand-in) | eye awakening |
| Open Hachiman | Dojutsu | missing | generic cast (temporary stand-in) | eye awakening |
| Open Izanami | Dojutsu | missing | generic cast (temporary stand-in) | eye awakening |
| Open Omoikane | Dojutsu | missing | generic cast (temporary stand-in) | eye awakening |
| Open Raijin | Dojutsu | missing | generic cast (temporary stand-in) | eye awakening |
| Open Ryujin | Dojutsu | missing | generic cast (temporary stand-in) | eye awakening |
| Open Taizan | Dojutsu | missing | generic cast (temporary stand-in) | eye awakening |
| Open Tsukuyomi | Dojutsu | missing | generic cast (temporary stand-in) | eye awakening |
| Polarity Switch | Dojutsu | missing | generic cast (temporary stand-in) | eye technique (dojutsu) |
| Red String | Dojutsu | missing | generic cast (temporary stand-in) | eye technique (dojutsu) |
| Sleep Walk | Dojutsu | missing | generic cast (temporary stand-in) | eye technique (dojutsu) |
| Soul Rip | Dojutsu | missing | generic cast (temporary stand-in) | eye technique (dojutsu) |
| Yata Beam | Dojutsu | missing | generic cast (temporary stand-in) | eye technique (dojutsu) |
| Conjure Barrier | General | missing | generic cast (temporary stand-in) | barrier cast |
| Focus | General | missing | nothing | chakra charge / focus |
| Headbutt | General | stand-in | nearby clip; own clinch/Mount clip when grappling | headbutt |
| Shoulder Charge | General | stand-in | nearby clip | elbow strike |
| Viper Strike | General | stand-in | nearby clip; own clinch/Mount clip when grappling | open-palm strike |
| Warding Sigil | General | missing | generic cast (temporary stand-in) | barrier cast |
| Indecision | Genjutsu | exact | own clip (CANDIDATE, not approved) | genjutsu cast |
| Phantom Haunt | Genjutsu | missing | generic cast (temporary stand-in) | genjutsu cast |
| Phantom Legion | Genjutsu | exact | own clip (CANDIDATE, not approved) | genjutsu cast |
| Vertigo | Genjutsu | exact | own clip (CANDIDATE, not approved) | genjutsu cast |
| Waking Nightmare | Genjutsu | missing | generic cast (temporary stand-in) | genjutsu cast |
| Body Shot | Martial: Boxing | stand-in | nearby clip; own clinch/Mount clip when grappling | hook / uppercut |
| Cheap Shot | Martial: Boxing | stand-in | nearby clip; own clinch/Mount clip when grappling | hook / uppercut |
| Dirty Boxing | Martial: Boxing | stand-in | nearby clip; own clinch/Mount clip when grappling | hook / uppercut |
| Haymaker | Martial: Boxing | stand-in | nearby clip; own clinch/Mount clip when grappling | hook / uppercut |
| Knuckle Haymaker | Martial: Boxing | stand-in | nearby clip; own clinch/Mount clip when grappling | hook / uppercut |
| Uppercut | Martial: Boxing | stand-in | nearby clip; own clinch/Mount clip when grappling | hook / uppercut |
| Wild Swing | Martial: Boxing | stand-in | nearby clip; own clinch/Mount clip when grappling | hook / uppercut |
| Kazushi | Martial: JiuJitsu | missing | nothing | clinch, throws and ground grappling |
| Clinch | Martial: Shared | stand-in | nearby clip | clinch entry (grab) |
| Grab | Martial: Shared | missing | nothing | clinch, throws and ground grappling |
| Cellular Activation | Medical | missing | generic cast (temporary stand-in) | medical healing |
| Dark Communion | Medical | missing | generic cast (temporary stand-in) | medical healing |
| Palm Healing | Medical | missing | generic cast (temporary stand-in) | medical healing |
| Gale Slicer | Ninjutsu | exact | own clip (CANDIDATE, not approved) | hand seals / ninjutsu cast |
| Pressure Blast | Ninjutsu | exact | own clip (CANDIDATE, not approved) | hand seals / ninjutsu cast |
| Singularity Sphere | Ninjutsu | exact | own clip (CANDIDATE, not approved) | hand seals / ninjutsu cast |
| Soulfire Bomb | Ninjutsu (Sagittarius) | exact | own clip (CANDIDATE, not approved) |  |
| Feather Step | Taijutsu | exact | own clip (CANDIDATE, not approved) |  |
| Flow Parry | Taijutsu | exact | own clip (CANDIDATE, not approved) | open-hand parry |
| Mach Dash | Taijutsu | exact | own clip (CANDIDATE, not approved) |  |
| Machete Slash | Weapon: Kenjutsu | stand-in | nearby clip | machete chop |
| Shield Bash | Weapon: Kenjutsu | stand-in | nearby clip | katana hilt strike |
| Shield Block | Weapon: Kenjutsu | stand-in | nearby clip | katana parry |
| Spear Thrust | Weapon: Kenjutsu | stand-in | nearby clip | katana thrust |
| Blade Throw | Weapon: KyoketsuShoge | missing | nothing | kusarigama chain throw / snare |
| Cord Garrote | Weapon: KyoketsuShoge | missing | nothing | kusarigama chain throw / snare |
| Kyoketsu-Shoge Stance | Weapon: KyoketsuShoge | stand-in | nearby clip | kusarigama sickle |

## Abilities on their own clip

Achilles Shot, Adamantine Shin, Aero Palm, Arcane Bolt, Arm bar, Arrow Rain, Atlas's Regret, Battle Roar, Betrayal, Binding Curse, Blade Pass, Blade Strike, Blast Wave, Blind Rage, Blizzard, Bob and Weave, Boxing Stance, Bubble Prison, Bull Rush, Calf Kick, Called Shot, Caltrops, Cataclysm, Catch Breath, Cauterize, Chain Yank, Chakra Bullet, Chakra Drain, Charge Chakra, Choke Slam, Club Smash, Coffin Syndrome, Cross Choke, Defang, Defensive Stance, Diamond Cutter, Dogma, Double Nock, Dread Gaze, EMP Field, Earth Wall, Echo Fist, Elbow Hook, Elbow Strike, Escapism, Evasive Sway, Explosive Runes, Explosive Tag, Feather Step (candidate), Fire Lance, Flash Bomb, Flow Dodge, Flow Parry (candidate), Flow Strike, Flowing Sand Parry, Flying Triangle, Force Nova, Forward Grip Stance, Fracture Mind, Frost Armor, Gale Slicer (candidate), Geode Blast, Gloom Shroud, Ground and Pound, Guardian Barrier, Hammer Fist, Hidden Mist, Hilt Bash, Hip Escape, Hip Toss, Hold the Line, Horse Stance, Howling Blast, Hydro Cannon Palm, Ice Shard, Indecision (candidate), Inner Gate: Adrenaline, Iron Fist, Ironwood Kanabo, Jab-Cross, Jab-Cross, Jiu-Jitsu Stance, Judo Chop, Judo Stance, Kanabo Shockwave, Karate Blitz, Karate Stance, Kenjutsu Slash, Kenjutsu Stance, Kidney Shot, Killing Intent, King's Posture, Knee Strikes, Kneel, Knife Throw, Kusari Chain Snare, Kyudo Shot, Kyudo Stance, Lag Switch, Leash Kick, Lightning Cutter, Lull to Sleep, Mach Dash (candidate), Mach Lunge, Material Fixation, Mausoleum, Mesmerize, Meteor, Mirage Clone, Mountain Stance, Muay Thai Stance, Nerve Disruptor, Numbing Strikes, Oak Flesh, Pacification, Paranoia, Parry, Phantom Legion (candidate), Phantom Plague, Planetary Pressure, Precision Thrust, Pressure Blast (candidate), Prismatic Skin, Pull Guard, Radiance, Recompose, Regression, Resonance Chamber, Reversal, Reverse Grip Stance, Rolling Throw, Root Sanctuary, Roundhouse Kick, Rusty Shiv, Sand Burial, Sandstorm, Scatter Nails, Scissors, Shadow Possession, Shadow Step, Shatter Punch, Shock Palm, Sickle Strike, Side Kick, Silica Strike, Single Leg Shot, Singularity Sphere (candidate), Siphon Rite, Siren's Lure, Slide Counter, Smoke Bomb, Smoke Escape, Smoke Screen, Solar Flare, Solar Lance, Sonic Sweep, Soul Pressure, Soulfire Bomb (candidate), Spike Pit, Spinning Top, Spotlight, Stalactite Rain, Static Shell, Strangle, Street Jab, Struggle, Summon Companion, Summon Familiar, Sumo Palm, Sun Palm, Supernova, Suplex, Sweeping Low, Sweeping Shoulder, System Crash, Teep Kick, Thrown Knife, Thrust Cut, Thug Jab, Tidal Slam, Tinnitus, Titan's Gaze, Tsunami, Uppercut, Vertigo (candidate), Vice Grip, Voltaic Orb, Water Cutter, Water Dragon, Whirlpool, Whirlwind Kick, Wisp Fire, Wither Palm, Wrestler's Prowess, Wrestling Stance
