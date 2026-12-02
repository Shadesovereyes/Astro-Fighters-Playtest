# Moves NPCs can use while grappled or mounted

This audit covers testbed version 23, as of 2026-10-16.

**Scope**

- It covers the humanoid NPCs only. Animals, the zombie and the wraith never pair up in the testbed.
- Focus, Recompose and stances are left out. They play no body clip, so they look right while held.
- "Legal now" is what the engine allows today, read from `positionalLegality`.
  - The clinch roles are Grappling (holder) and Grappled (held).
  - The Mount roles are Mounting (top) and Mounted (bottom).
- "Clip today" shows what the testbed draws when the move hits the partner.
  - **standing** means a standing attack clip plays. That is the bug Christopher saw.

**Why NPCs break it most often**

- NPC moves are renamed copies of player moves. For example, "Thug Jab" is a copy of Jab-Cross.
- The testbed looks up paired clips by move name, so an NPC never finds one, even for an approved move such as Uppercut.
- The fix is to look up paired clips by the source move. The "Name fix" rows below need only that fix, with no new art.
- The approved Mount animations are not wired into the testbed yet. Inside the Mount, both fighters hold the Mount idle for every move.

**How to read the Recommendation column**

- **Keep** means the move stays legal in that role and needs a paired animation.
- **Ban** means the move becomes illegal in that role, so the AI stops picking it there.
- The column holds Claude's recommendation; Christopher makes the call.

## Rulings (Christopher, 2026-10-16)

**Clinch strikes and weapons**

All recommendations are accepted.

**Clinch grabs, throws and defence**

- **Judo and Jiu-Jitsu:** no ability is banned while grappled, because these styles are both offensive and defensive.
  - Every one of them needs a holder animation and a held animation.
  - That covers Hip Toss, Sweeping Shoulder, Rolling Throw, Pull Guard, Flying Triangle, Judo Chop and the Judo and Jiu-Jitsu Clinch.
- **Wrestling:** it is mostly offensive.
  - Suplex is banned while held.
  - Choke Slam is banned while held. This applies the same ruling and still needs Christopher's confirmation.
- **Single Leg Shot:** legal while held. It needs three animations: from standing, from the holder and from the held fighter.
  - Outcome (Christopher, 2026-10-16): on success it takes the target to the Mount (shooter Mounting). When the target passes the DC, the shooter still catches the leg but the exchange ends in the clinch with the shooter holding (the `*Defended` clips).
- **Shield Block and Bob and Weave:** banned while held, as recommended.
- **Shield Bash and shields (Christopher, 2026-10-16):** Shield Bash gets no clinch animation. A fighter carrying a shield cannot be clinched until disarmed, because the clinch would only grab the shield. The full shield system will be developed later, once shield assets exist.

**Ranged and thrown moves**

- Nothing ranged or thrown can be used from the clinch.
- This includes all Kyudo abilities and the ranged or thrown Kyoketsu-Shoge abilities.
- Ranged spells (Sorcerer, Hypnotist, Cultist) and Smoke Escape are banned from the clinch too. Christopher confirmed this.

**Mount**

- All recommendations are accepted except Knee Strikes.
- Knee Strikes are illegal in the Mount.
- Reversal (Wrestler) stays, not removed. It is a move from the Mounted (bottom) side and needs a bottom animation.

## Clinch: strikes and weapons

| Move (NPCs using it) | Source move | Legal now | Clip today | Recommendation | Animation needed |
|---|---|---|---|---|---|
| Street Jab, Thug Jab, Jab-Cross (Street Thug, Bandit Thug, Boxer, Muay Thai) | Jab-Cross | Grappling, Grappled | standing | Keep both | New short clinch punches, holder and held |
| Wild Swing, Knuckle Haymaker, Cheap Shot, Haymaker (Street Thug, Bandit Thug, Bandit, Boxer) | Haymaker | Grappling, Grappled | standing | Keep both | New clinch hook, holder and held |
| Uppercut (Boxer, Muay Thai) | Uppercut | Grappling, Grappled | approved | Keep | None |
| Body Shot (Boxer) | Body Shot | Grappling, Grappled | approved as holder; standing as held | Keep both | New held-side Body Shot |
| Elbow Strike, Knee Strikes (Muay Thai) | same | Grappling, Grappled | approved | Keep | None |
| Dirty Boxing (Boxer) | Dirty Boxing | Grappling, Grappled | standing | Keep both | New clinch flurry (the draft discarded on 2026-10-14 needs redoing) |
| Judo Chop (Judoka), Hammer Fist (Karateka) | Judo Chop, Hammer Fist | Grappling, Grappled | standing | Keep both | One shared clinch chop, holder and held |
| Headbutt (Street Thug) | Iron Mountain | everywhere | standing | Keep in the clinch | New clinch headbutt, holder and held |
| Shoulder Charge (Bandit Thug) | Iron Mountain | everywhere | standing | Ban in the clinch and the Mount (it needs a run-up) | None |
| Rusty Shiv (Street Thug) | Viper Strike | everywhere | standing | Keep in the clinch | New clinch knife stab, holder and held |
| Machete Slash, Blade Strike (Bandit, Bandit Thug, Guard) | Kenjutsu Slash | Grappling, Grappled | standing | Ban (no room to swing a blade) | None |
| Spear Thrust (Guard) | Precision Thrust | Grappling, Grappled | standing | Ban | None |
| Shield Bash (Guard) | Hilt Bash | Grappling, Grappled | standing | Keep both | New clinch hilt or shield bash (it could reuse the clinch elbow motion) |
| Sumo Palm (Wrestler) | Sumo Palm | Grappling, Grappled, Mounting | standing | Keep everywhere legal now | New clinch palm strike; Mounting is covered under Mount below |

## Clinch: grabs, throws and defence

| Move (NPCs using it) | Source move | Legal now | Clip today | Recommendation | Animation needed |
|---|---|---|---|---|---|
| Grab, Clinch (Street Thug, Bandit Thug, Boxer, Muay Thai, Judoka, Jiu-Jitsu, Wrestler) | Clinch | Grappling, Grappled | no body clip | Ban while already held | None |
| Hip Toss, Sweeping Shoulder (Judoka) | same | Grappling (approved), Grappled | standing when Grappled | Ban when Grappled (only the holder throws) | None |
| Rolling Throw (Judoka) | same | Grappling, Grappled | approved for both | Keep | None |
| Suplex, Pull Guard, Flying Triangle (Wrestler, Jiu-Jitsu) | same | Grappling, Grappled | approved as holder; standing as held | Ban when Grappled | None |
| Choke Slam (Wrestler) | Choke Slam | Grappling, Grappled | standing | Keep as holder, ban when Grappled | New paired Choke Slam (it is on the clinch to-do list) |
| Single Leg Shot (Wrestler) | Single Leg Shot | Grappling, Grappled | no body clip | Ban in the clinch (it is a takedown from range) | None |
| Shield Block (Guard) | Parry | Grappling, Grappled | standing block | Ban while held | None |
| Bob and Weave, Defensive Stance (Boxer) | same | Grappling, Grappled | standing weave | Ban while held | None |

## Clinch and Mount: thrown and ranged moves

| Move (NPCs using it) | Legal now | Clip today | Recommendation | Animation needed |
|---|---|---|---|---|
| Thrown Knife (Bandit) | Grappling, Grappled | standing throw | Ban while held | None |
| Scatter Nails (Bandit) | everywhere | no body clip | Ban while held | None |
| Smoke Escape (Bandit) | everywhere | no body clip | Keep: it is an escape tool, and the smoke is an effect only | None |
| Sorcerer, Hypnotist and Cultist spells | everywhere | projectile only, so the body keeps the paired idle | Keep (casting needs no footwork) | None |

## Mount

| Move (NPCs using it) | Legal now | Approved clip | Recommendation | Animation needed |
|---|---|---|---|---|
| Ground and Pound (Wrestler) | Mounting | yes | Keep | Wire into the testbed |
| Cross Choke (Judoka), Strangle (Jiu-Jitsu) | Mounting (Cross Choke); both roles (Strangle) | top only | Keep the top; Strangle from the bottom needs a ruling | Wire into the testbed; bottom Strangle needs a clip if kept |
| Arm bar (Jiu-Jitsu) | Mounting, Mounted | yes, both | Keep | Wire into the testbed |
| Elbow Strike (Muay Thai) | Mounting, Mounted | yes, both | Keep | Wire into the testbed |
| Hip Escape (Judoka) | Mounted | yes | Keep | Wire into the testbed |
| Headbutt (Street Thug) | Mounting, Mounted | bottom only | Keep the bottom, ban the top | Wire into the testbed |
| Knee Strikes (Muay Thai) | Mounting, Mounted | no | Keep both (the sheet says "Explicit Mount override") | New Mount knees, top and bottom |
| Sumo Palm (Wrestler) | Mounting | no | Keep (the sheet says "Top-control strike") | New top palm strike |
| Rusty Shiv (Street Thug) | Mounting, Mounted | no | Keep the top, ban the bottom | New top knife stab |
| Reversal (Wrestler) | Mounted | no | Remove: the sheet has no canonical Reversal | None |

## If every recommendation is taken

- **New animation pairs:** 13.
  - Clinch: punches, hook, flurry, chop, headbutt, knife stab, shield bash, palm, held-side Body Shot and Choke Slam (10).
  - Mount: knees, top palm and top knife (3).
- **Engine work:** about 14 legality changes in the engine.
- **Testbed work:**
  - Look up paired clips by the source move, so renamed NPC moves find their animations.
  - Wire the approved Mount animations into the testbed.
