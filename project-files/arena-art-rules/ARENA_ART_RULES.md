# Arena art rules (DRAFT, awaiting Christopher's approval)

Christopher 2026-11-30: "a cohesive map improvement ruleset that gets the maps to appear like they belong to the same game."

This doc sets one art direction for every arena: the outdoor wilds and its biomes (forest, desert, swamp, urban), the trade road, the gang hideout, the Shell Delve chambers, the boxing/tag ring, the dojo, the zen garden and the octagon. It sits beside `ART_RULES.md` (scale) and the project's `hex-sprites/ANIMATION_RULES.md`. **No arena gets restyled until these rules are approved.** Approved art stays as it is until then.

Audit base: testbed v192, branch `claude/rect-wilds-live` 14ef70a5, 1440x900 desktop, PC layout. Scripts and how to re-run them: `tools/arena-audit/`.

---

## 1. Standing rules this folds in

| Rule | Source |
|---|---|
| Size every asset in fighter heights (rig ~50 px = 1.8 m), and composite a fighter beside each candidate before posting | Christopher 2026-11-24, `ART_RULES.md` |
| One sun from the east: standing props are authored lit from the west and drawn mirrored | Christopher 2026-10-16 |
| Props take the arena's own lighting, with a warm/cool grade (hideout lanterns warm, the alley cool) | hideout v2-v7 |
| Art must not look copy-pasted or repetitive: vary the spacing, size, tone and motif of repeated elements | Christopher 2026-11-24 |
| Painted ground over a faint hex underlay that shows only while planning | Christopher 2026-10-15 |
| The grid must not be prominent or readable. Map edges are seamless, and the playable area sits inside a landscape that carries on past it | Christopher 2026-11-26/27 (wilds v182-v188) |

## 2. What the audit found

### 2.1 The arenas as they open

![Every arena as it opens, with on-screen fighter height](docs/arena-art/arenas-as-opened-v192.png)

![Every arena at the same fighter scale](docs/arena-art/arenas-same-fighter-scale-v192.png)

### 2.2 Measurements

Every arena is measured in the same window: 330x190 viewBox px around the player, which is the same fighter scale everywhere. The page background is left out. L is relative luminance (0 is black, 1 is white). Tex is the mean absolute Laplacian, a rough measure of how busy the texture is.

| Arena | Fighter on screen | Floor L | L p5-p95 | Saturation | Warm(+)/cool(-) | Tex | Cell outlines at rest | Edge |
|---|---|---|---|---|---|---|---|---|
| Wilds forest | 39 px | 0.25 | 0.11-0.41 | **0.50** | +0.02 | 0.091 | hidden | seamless, haze |
| Wilds desert | 39 px | 0.39 | 0.21-0.50 | 0.48 | +0.21 | 0.100 | hidden | seamless, haze |
| Wilds swamp | 39 px | 0.19 | 0.08-0.37 | 0.41 | +0.02 | 0.106 | hidden | seamless, haze |
| Wilds urban | 39 px | 0.26 | 0.11-0.39 | 0.22 | +0.01 | **0.150** | hidden | seamless, terraces |
| Trade road | 39 px | 0.26 | 0.11-0.44 | 0.49 | +0.09 | 0.099 | hidden | seamless, haze |
| Gang hideout | 48 px | **0.14** | 0.02-0.28 | 0.40 | -0.05 | 0.096 | **shown** | **boxed on page navy** |
| Delve hall | 59 px | **0.12** | 0.02-0.24 | 0.28 | -0.02 | **0.041** | hidden | **boxed on page navy** |
| Delve cistern | 57 px | **0.08** | 0.02-0.14 | 0.38 | -0.03 | **0.034** | hidden | **boxed on page navy** |
| Delve Warden | 57 px | **0.12** | 0.02-0.25 | 0.28 | -0.04 | **0.039** | hidden | **boxed on page navy** |
| Ring | 62 px | 0.37 | 0.05-0.52 | **0.48** (blue) | **-0.21** | 0.077 | **shown** | **boxed on page navy** |
| Dojo | 72 px | 0.44 | 0.06-0.59 | 0.35 | +0.13 | 0.118 | **shown** | **boxed on page navy** |
| Zen garden | 69 px | **0.66** | 0.07-0.88 | 0.16 | +0.02 | 0.141 | **shown** | **boxed on page navy** |
| Octagon | 66 px | **0.68** | 0.05-0.85 | 0.13 | +0.01 | 0.088 | **shown** | **boxed on page navy** |

### 2.3 Where they diverge

1. **Edge treatment.** This is the biggest split. The five outdoor maps fill the window and carry on past the playable area. The hideout, all Delve chambers and all four venues are drawn as a box floating on the page's navy UI colour. That is the "map on a webpage" look the wilds were changed to get rid of.
2. **Camera and pixel scale.** The fighter opens anywhere from 39 px tall (wilds) to 72 px tall (dojo), so one art pixel is 0.79 screen px in the wilds and 1.44 px in the dojo. The same sprites look crisp and chunky in the venues and fine and busy outdoors. This is the second strongest "different games" signal.
3. **Value.** The floors run from very dark (Delve 0.08-0.12, hideout 0.14) to near white (garden 0.66, octagon 0.68). A white gi has almost no contrast against the octagon canvas or the raked gravel. In the Delve, the fighter's black outline disappears into the floor.
4. **Saturation and hue.** Forest, desert and road grounds are saturated (about 0.5). The ring canvas is a saturated cool blue (R-B -0.21) that no other floor shares. Urban, garden and octagon are nearly grey. Nothing ties them together, such as a shared shadow hue.
5. **Light direction.** Most code follows the east sun. Two places break it: the ring posts (`ringPost`, `af-props-v3.js:895`) and the octagon posts (`post`, `:833`) put their light stripe on the west side.
6. **Shading technique.** The wilds, hideout props and garden use ramp-and-dither pixel shading. The ring and octagon mats use soft airbrushed clouds. The garden lantern (`:1159`) and hideout glows (`:1819`) are smooth canvas radial gradients. The Delve light pools are soft flat discs. Smooth gradients read as a different renderer next to the dithered props.
7. **Outline weight.** Fighters and props have a 1 px black outline (`Pix.outline`, `OUT=#000`). Venue structures have none: ring posts and ropes, octagon cage posts, ringside tables, the dojo wall and racks, the garden pavilion. On the other side, painted ground features get near-black seams: the dojo's tatami borders (`heri`) are 2 px dark lines, and the urban cobble mortar is high-contrast. So the ground can be outlined harder than the props.
8. **Texture density.** Urban cobbles are the busiest (0.150). The ring canvas and the Delve floors are the flattest (0.03-0.04): large areas with almost no surface detail at fighter scale, which reads as unfinished next to the wilds.
9. **The grid shows through the art.** Lakes, swamp bog pools and the urban pond are drawn as hex-shaped blobs with a bright rim, so the grid is plain to see even with outlines hidden. The hideout draws dark hex pads under cover props. The hideout and the four venues also show cell outlines at rest, because `body.soft-grid` is only switched on for the wilds and the Delve (`af-page-v3.js:1046`).
10. **Haze and depth.** The wilds have a distance haze per biome (`HAZE_BIOME`, `HAZE_MAX` 0.42). The other arenas have no depth cue past the playable area. Their art just stops.
11. **Prop scale.** The fighter-height rule is followed in the wilds, hideout and caravan. The venue furniture was built before the rule and hasn't been checked against it: ringside tables, the octagon judges' table, dojo racks, the garden lantern and pavilion.

## 3. The rules

Each rule comes with a check that can be measured with `tools/arena-audit/`. The numbers are proposals for Christopher to accept or adjust.

**A1. One camera.** Every arena opens at the same art-pixel scale, so a fighter is the same height on screen in every arena (proposed: desktop 1 art px = 1.2 CSS px, fighter about 60 px; mobile keeps one fixed value of its own). The zoom buttons still work. A small venue fills the window with its surroundings (A9) instead of zooming in.
*Check:* fighter height on opening varies by no more than ±5% between arenas.

**A2. One sun.** The key light comes from the east and high (about 45°) in every arena, indoors too, for all form shading: props, posts, ropes, furniture, walls. Local lights (lanterns, braziers, arena spots, torches) only add warm or cool pools of light. They never shade a form from another side. Cast shadows fall to the west, all drawn the same way: a flat ellipse in the arena's shadow tone (not black) at 0.30-0.35 alpha.
*Check:* the highlight stripe on every standing object is on its east side. Fix the ring and octagon posts.

**A3. One value band for the floor.** Across the playable area, mean floor L is between 0.22 and 0.42, p95 is at most 0.58 and p5 is at least 0.06. Bright materials (canvas, raked gravel, tatami) are painted as light mid-tones, not near white. Darkness (the Delve, night) is shown by grading and light pools within the band, never by crushing the floor to black.
*Check:* the `metrics.py` L columns. Today the garden, octagon, Delve and hideout are outside the band.

**A4. Colour lives on objects, not floors.** Mean floor saturation is at most 0.35. Strong colour is kept for fighters, effects, props and small accents (corner pads, banners, stall awnings, the octagon logo ring), which together cover at most about 10% of the playable area.
*Check:* the `metrics.py` saturation column.

**A5. Shared palette backbone.** Every arena builds its ramps between the same two ends: a shared shadow tone (a cool blue-violet near #1b1a2a, used for cast shadows, ambient occlusion and the far falloff) and a shared highlight (warm cream near #f3ead2). Material ramps are 5-6 steps between them, as `RAMP` already does. No pure black except outlines, and no pure white except effect highlights. Biomes and venues change the material ramps, not the two ends.

**A6. One outline language.** Everything that stands has a 1 px black outline, the same as the fighters: props, venue posts, ropes' posts, tables, stalls, lanterns, seated spectators, cage posts, walls seen in elevation. Nothing painted on the ground is outlined. Ground seams (tatami borders, mortar, canvas seams, kerbs) are one ramp step darker and 1 px wide at most.

**A7. One shading technique.** Shading is ramp plus ordered 4x4 Bayer dither (`bay()`), the same as the props and fighters. No smooth canvas gradients, airbrushed clouds or soft radial discs. Light pools and glows are quantised to 3-4 ramp steps with a dithered edge.

**A8. Texture density at fighter scale.** The playable floor's texture energy sits between 0.06 and 0.12 on the `metrics.py` tex column. The smallest repeating detail is at least 2 art px, and no ground motif is bigger than one fighter. Repeating textures don't tile in periods shorter than two fighters (see A12).
*Check:* urban (0.150) comes down, and the ring and Delve (0.03-0.04) go up.

**A9. No arena shows the page.** The art fills the map window in every arena.
- Outdoor maps carry on past the playable area as a seamless landscape, as they do now.
- Every other arena carries on its own surroundings: more crowd and arena floor round the ring and octagon, the dojo hall, the garden grounds, the alley and warehouses round the hideout, more masonry round a Delve chamber. These darken toward the shared shadow tone (A5) on the same curve as the wilds haze.
- **Spectator venues (octagon, boxing/tag ring): the crowd goes all the way round** on all four sides, south included, with sporadic camera flashes across the whole crowd (Christopher 2026-11-30 12:08 ET). This replaces the octagon's v35 "no stands south of the cage". Today the ring and octagon both fire about one flash every 0.45 s (`crowdFlashes`), but only from the stands they have, which stop short of the south side. Near rows are at full contrast and the outer rows fade into the dark. The south rows are drawn so they never hide a fighter on the south edge (lower or seated rows, or faded where they overlap). Ringside tables, the judges' table and the commentators' table sit between the crowd and the ring or cage.
- The playable area is marked by its real boundary (ropes, cage, tatami edge, kerb, chamber wall), never by the end of the picture.

**A10. The grid never shows in the art.**
- Cell outlines are hidden at rest in every arena (`soft-grid` everywhere, not just the wilds and the Delve).
- The hex underlay appears only while planning (reachable cells, aiming), with a fill of 0.12 or less.
- No art follows cell edges: water, bog pools, light pools and cover pads all have organic outlines.
- Water rules stay as ruled (whole tiles, lakes of 7+). Only the drawing changes: the shoreline and bank can wander up to about a quarter tile either side of the cell edge, as long as every water cell still looks like water at its centre and every dry cell looks dry at its centre. **Needs Christopher's yes**, because it touches the 2026-10-15 water ruling.

- **Urban biome (Christopher 2026-11-30 12:09 ET):** no water tiles. A fountain feature is allowed. It is not deep water, and it can't be walked through: it is a non-traversable obstacle. Claude's reading, not yet confirmed: it blocks movement but not sight. It is drawn as a stone basin with an organic outline.

**A11. One depth recipe.** Anything outside the playable area is hazed toward the arena's haze or shadow tone, starting about one tile past the boundary and reaching full strength (`HAZE_MAX` 0.42) by about eight tiles. Inside the playable area there's no haze, so fighters are always full contrast.

**A12. Scale and variety (existing, restated).**
- Every asset is sized in fighter heights and checked with a fighter composited beside it (`ART_RULES.md`).
- Repeated elements vary their spacing, size, tone and motif. No two neighbours are identical.
- Venue furniture made before the scale rule gets audited against it when its arena is restyled.

**A13. Fighter readability.** In every arena, the fighter must stand out from the floor under them: the gi (L about 0.85) is at least 0.35 brighter than the floor mean, and the black outline at least 0.15 darker. This is the test that A3 and A4 exist to pass.

**A14. Review checklist for every new or restyled arena.** Post these with the candidate:
1. The arena at opening scale and at the same fighter scale, beside one wilds shot.
2. The `metrics.py` row, with every value inside its band (A3, A4, A8).
3. A fighter composited beside the largest prop.
4. An east-light check on the standing objects.
5. A planning-state shot showing the underlay and a rest-state shot showing no grid.

## 4. Examples

### 4.1 Value band and hidden grid (A3, A4, A10)

Left: now. Right: the same live build with cell outlines hidden and only the ground layer re-graded by a CSS filter. Fighters and props are untouched. This is a preview of the direction, not the finished art. The real fix repaints the ramps (A5) instead of filtering them.

![Value and grid, before and after](docs/arena-art/value-grid-before-after.png)

### 4.2 Edges (A9)

Left: now. Right: a mockup where the venue's own outer art carries on to the window edge and darkens. It's an image edit, so the repeats are crude. The real version paints more crowd, hall and floor, following A12.

![Venue edges mockup](docs/arena-art/venue-edges-mockup.png)

## 5. What approval would mean per arena

Listed by how far each arena is from the rules. Nothing starts until Christopher approves the rules. Each arena is then restyled and approved on its own.

| Arena | Main changes under these rules |
|---|---|
| Octagon | Mat down to a light mid-tone with dithered canvas texture instead of clouds. Posts lit from the east and outlined. Crowd all the way round, south included, with flashes from the whole crowd, filling the window. Grid hidden. Furniture scale check. |
| Zen garden | Gravel down to a light mid-tone. Lantern glow quantised. Grounds carry on past the walls. Grid hidden. |
| Ring | Canvas desaturated toward the shared ramp, with more weave texture. Posts lit from the east and outlined. Crowd all the way round, south included, with flashes from the whole crowd, filling the window. Grid hidden. |
| Shell Delve | Floor lifted into the band, with dark corners only. Light pools quantised. More masonry texture. Masonry carries on into darkness. |
| Gang hideout | Floor lifted. Hex cover pads removed. Glows quantised. Alley and warehouses fill the window. Grid hidden. |
| Dojo | Tatami borders down to one ramp step. Wall and racks outlined. Hall carries on. Grid hidden. |
| Wilds (all biomes), trade road | Organic shorelines (if A10 is approved). Forest and road ground saturation down a little. Urban cobble contrast down. |
| All | One camera scale (A1). |

## 6. Open decisions for Christopher

1. Approve, change or reject the rules as a set.
2. A1: one camera scale for every arena, with small venues surrounded rather than zoomed in?
3. A10: organic shorelines drawn over whole-tile water cells?
4. A3: does the Delve darkness keep a readable floor (L 0.06 or more), or is pitch black wanted there?
