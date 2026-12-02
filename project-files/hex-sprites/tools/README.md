# Grappling animation tools

These scripts come from the "Hex testbed: grappling animations" thread and were saved on 2026-10-16.

**Where things are**

- Playtest repo: `/home/claude/astro-fighters-playtest`, branch `claude/busy-dirac-ejzeh7`.
- The scripts write specs to `production/source/characters/anim/male/<state>.json`.

**Making a new animation pair**

1. Run the generator for the pair:
   - `clinchstrikes.py` makes the clinch jab and hook (holder and held).
   - `mountmoves.py`, `armelbow.py` and `headbutt.py` make the Mount moves.
   - `suplex.py`, `pullguard.py` and `triangle.py` make the clinch-to-Mount transitions.
   - `dirtyboxing.py` cuts clinch Dirty Boxing (jab, hook, hook) from the approved jab and hook.
   - `heldthrows.py` makes the held-side throws (a 3-frame collar-tie swap, then the approved holder throw) and the standalone `clinchReverse` pair.
   - `gen.py` holds `build()`, which the Mount and transition generators use.
2. Render each state: `node tools/character-posed.mjs male <state>`.
3. Make the preview GIF and strip:
   - `python3 -I pairpreview.py <animDir> <holderState> <partnerState> <outPrefix> --cell N --x0 N`.
   - Clinch moves use `--cell 91 --x0 4`.
   - Mount moves use `--cell 80 --x0 4`, with the top fighter's spec as the holder.
   - Held-side throw pairs: pass the thrower as the holder; `pair.heldLayeringUntil` reverses the clinch layering on the swap frames. Hip Toss uses `--cell 150 --x0 46`, the Mount transitions `--cell 110 --x0 4`.
   - `fr.py` zooms chosen frames of a strip.
4. Register the states in `production/asset-manifest.json` under `canonical.characterAnimationPlan.outputs`.
5. Run `node tools/export-character-runtime.mjs male`.

**Testbed checks**

- `t.mjs` is a Playwright check. It forces a grapple against an NPC and flags any paired fighter that plays a standing animation.
- To run it, the test copy of the page needs two hooks:
  - `window.__S` and `window.__render`;
  - `API._sprites` exposed through a getter.
- `audit.mjs` dumps each NPC move's positional legality per role.

**Rules**

- The rules Christopher has set are in `../grapple-move-audit.md`.
- Earlier rulings are in project memory, in `mount-grappling-animations`.

**Auras and copies (Christopher 2026-11-03)**

- Auras follow the outline of the hair: never bake them. `grstrikes.aura` writes an `aura` record for the testbed by default; `AURA_BAKE=1` is for comparison only. `unbake_aura.py` cleans old clips.
- Clones and copies of the caster are drawn by the testbed from the caster's own sprite (spec `clones` / `legion`).
- Preview other looks with `astro_scene.py --outfit clothing,shoulders,hair,eyes`.
- The full rules are in `../ANIMATION_RULES.md`.
