# Animation development rules

These are the standing rules for every character animation. Christopher set them; the date of each ruling is given in brackets.

## Every fighter's own look (2026-11-03)

Anything that traces or copies the fighter must follow the fighter as it is actually dressed: its hairstyle, helmet, armour, shoulders and weapons. It must never follow the base body and gi.

- **Auras follow the outline of the hair (19:28).** Auras are never baked into `fx.png`. The clip's spec json and `animation.json` carry an `aura` record (`widths` per frame, `colors`), and the testbed grows it at runtime from the fighter's own composited silhouette. `tools/grstrikes.aura` does this by default; `AURA_BAKE=1` brings back the old baking for comparison only. Clips baked before this rule are cleaned with `tools/unbake_aura.py`.
- **Baked silhouette fx root outside every look.** Spiked eruptions, rays and glows (`burst`, `flare`, `rays`, `gather`, `nova` in `tools/astro.py`) start outside the union of every hair, helmet and armour layer (`OUTFIT_LAYERS`), so they never paint over a hairstyle.
- **Copies of the caster wear what the caster wears (19:22).** Clones, decoys and illusory copies are never baked. The spec carries `clones` (copies on the caster's own clip) or `legion` (copies round a target), and the testbed draws them from the caster's composited sprite.
- **Preview against other looks.** Before posting a candidate that has an aura or copies, check it with `astro_scene.py --outfit <clothing>,<shoulders>,<hair>,<eyes>`, which draws runtime auras and copies the way the testbed does.

## Targets react on the impact frame (2026-11-04)

Christopher made this a standing rule on 2026-11-04 16:51.

- **No reaction before the hit lands.** A target holds its plain guard until the caster's impact frame. That impact frame is the clip's active frame, or the frame a projectile, stream or zone actually reaches the target. The target state's frame 0 is the moment of impact, never anticipation: no flinch, no fx on the target, nothing closing in on it beforehand.
- **Fx that travels to the target stays with the caster until impact.** Up to the impact frame it belongs to the caster's clip or its spec record (projectile, stream, zone). It moves onto the target state only from the impact frame on.
- **Previews show the real guard before impact (2026-11-04 19:19).** Two-fighter previews (astro_scene.py) draw the target in the plain boxing guard (`guard`, overridable with SCENE_GUARD) on every frame before the impact. Before this date they drew hitReact frame 0, which is the recoil pose, so every target looked hit from the first frame; earlier previews should be judged with that in mind.
- **Older clips need checking.** Clips approved before this rule have not been audited against it; review them when asked.

## Smears and impact frames (2026-11-17)

Christopher made these standing rules on 2026-11-17 (10:50 and 11:02).

- **Impact frames carry no smear.** A fast strike's smear goes on its own in-between frame inserted just before the impact (`tools/smear.py --insert`). The impact frame keeps the clean approved pose.
- **Impact frames last longer.** The impact frame is held longer than the clip's other frames (per-frame duration in the clip data, honoured by the testbed), on top of the replay's hit-stop.
- **Impact frames show impact fx.** A hit spark at the contact point (the hitbox front), white/neutral per the effects rule unless the ability has an element.

## Grappled fighters face their partner (2026-11-27, standing)

Christopher 2026-11-27 00:17 UTC, after a multi-opponent test where a clinched fighter turned to face whoever hit it.

- **The grapple holds the facing.** While in any grapple (clinch, Mount, chain snare, a submission) both fighters face their grapple partner for the whole grapple. This overrides the auto-facing rule below: nobody turns toward a third party, a hitter or a main target until the grapple ends.
- **Reactions stay inside the hold.** A third party's blow still plays a reaction, but the hold's own recoil for that side (clinch: `clinchUppercutHit` held / `clinchHoldHit` holder; Mount: `mountGroundPoundHit` bottom / `mountBottomHeadbuttHit` top), started on its impact frame. A guarded hit, check, glance, dodge or parry keeps the hold's loop through a short hit-stop. No standing clip (hitReact, block, weave, guardBreak) plays on a grappled fighter, and nothing nudges it out of the pair.
- **No mechanical separation either.** In the engine a third party's knockback, takedown, throw, shadow mirror, fear flight or vertigo never moves a grappled fighter; only its own partner's techniques (and the grapple ending) can. Smoke test `af-grapple-anchor.smoke.js`.
- **Open:** bespoke in-hold dodge/block clips and new-position recoils (Guard, Side Control, Back Control, Back Clinch) do not exist yet; those positions fall back to the hold loop.

## Carried rules

- One state per ability. Every clip starts from and returns to the approved boxing guard.
- Rotations are quarter turns only. Fighters face their target automatically, except in a grapple, where they face their grapple partner (2026-11-27).
- Hands and wrists over the body get a 1 px outline.
- S/N is drafted against E/W using projection lines, which are never shown in candidates.
- Effects use the element's colours. Air is white and pale silver with a light touch of the System Crash green (#39e75f) so it reads on every terrain (2026-11-03).
- Every genjutsu marks its target with `genjutsuAfflicted`, recoloured for the element.
- Candidates are posted as attached file cards, each under a new versioned filename.

## Clipping and anatomy (2026-11-20)

Christopher 2026-11-20 18:22 ET ("lets ensure our lesson learned about clipping and anatomical accuracy are retained"), after the Shell Delve mining and gathering candidates.

- **No torso shear or split.** Above the hips the torso moves as one rigid piece (approved hip-bend rule, 2026-11-19). A derived pose never shifts the upper body against the hips by row offsets; that is what split campPluck v1.
- **Move a limb from its joint.** A new reach, tug or lift moves only the limb that does it, bent at its joint (elbow, shoulder, knee), with the rest of the figure untouched (campPluck v2: forearm and fist only, bent at the elbow).
- **Weapons do not clip through the head or body.** A weapon swapped onto an approved clip (pickaxe on Club Smash) keeps the source weapon's depth split along its own axis: past the top fist it takes the blade's slot. A longer haft or blade never crosses in front of the face, hair or helmet unless the pose really holds it there.
- **Check every candidate on two looks.** Gi with big hair (afro) and plate armour with a helmet, both facings, before posting.

## Scale (2026-11-24, standing)

Christopher 2026-11-24 15:56 ET: "everything should be scaled based on the player models this rule need to be recorded and always checked when generating assets."

- **The fighter is the unit.** Every asset (props, buildings, animals, vehicles, effects, terrain dressing) is sized in fighter heights. The standing rig figure measures about 50 viewBox px from feet to the top of the hair, whatever the hex step.
- **Reference proportions** (person 1.8 m = 1 fighter): door opening 1.2-1.3, single-storey wall to the eave 1.8, two storeys about 3, hung lantern 1.4-1.5 up, drum or barrel 0.5, crate 0.4-0.5, lamp post 1.75, fence 0.4-0.7, trees 3.5-4 (2026-10-16 ruling), ox withers about 0.8, wagon bed at the waist.
- **Check before posting.** Every candidate gets a scale check: a fighter composited next to the asset (in a doorway, beside the cart, under the lantern) at the same zoom. If the space a scaled asset needs does not fit, let it run off the frame edge (like tree crowns) or add headroom. Never shrink the asset below fighter scale.

## Motion fx: limb vs whole body (2026-12-07, standing)

Christopher 2026-12-07 15:45-16:23 ET, on the balance sheet Boxing clips.

- **Similar clips get intent fx, not new impact fx.** Where clips look alike, extra fx before the impact show what the attack intends. Impact fx stay as they are.
- **No basic glyphs.** Arrows, chevrons and icon-like marks pointing the way the fighter moves are not used. Use subtle motion lines that grow in the direction of movement, or motion blur.
- **Whole-body movement:** when the fx expresses the whole body moving (a step-in, a spring, a pivot, a sway), motion trails, onion skins (`tools/onion.py`, a dithered ghost of the previous frame on every layer) or blur may cover the whole body.
- **One limb:** when the fx belongs to one limb, it stays synced to that limb (the rig-rendered smear of the limb itself, `tools/smear.py --insert`, `--swing` for curved paths). It never floats off into space away from the limb.
