# Canon amendment v3 (paste-ready): world/combat split, no real-time combat, engagement types

Status: FINAL DRAFT built from Christopher's rulings of 2026-10-26, updated 15:44: all engagement rulings are in. The connected Google Drive tools can read the doc but can't edit its text, so each block below is written to paste over the quoted original.

Interpretation, flag if wrong: "8-way movement with 4-way facing sprites" covers the world layer. Combat on the hex grid moves to the 6 adjacent hexes, and all sprites in both layers use 4 facings.

---

## A. Grid

### A1. Core Systems §7 "Movement & Spatial Grid": replace the whole "Canon Rule" paragraph

> **Canon Rule.** Astro Fighters uses two spatial layers.
> **World layer** (exploration, towns, jobs): square 32×32 tile grid. Characters use true 8-way movement (N, NE, E, SE, S, SW, W, NW) at uniform cost; a diagonal step costs exactly the same as a cardinal one. Characters render with 4 sprite facings (S, E, N, W); diagonal movement shows the nearest horizontal facing (E or W).
> **Combat layer:** all combat is instanced and turn-based on a hex grid. The hex grid is a logic layer only: arena ground is painted seamlessly in the same flat-faced 3/4 cabinet projection, and the hex underlay shows faintly during planning only. Movement, range, area shapes and adjacency in combat are measured in hexes. Fighters auto-face their target with the same 4 sprite facings.
> Both layers keep the flat-faced 3/4 cabinet projection and the 32×32 art standard.

### A2. Pixel Pipeline PART 0, Ruling 6: replace the sentence starting "The underlying tile topology remains square..." up to "...cost more than N/S/E/W."

> The world tile topology is square; characters in the world use 8-way movement at uniform cost, including diagonals. All character sprites use 4 facings (S, E, N, W). Combat is instanced and turn-based on a hex logic grid (Core Systems §7); the hex grid is never drawn as tile art and arena ground follows this projection law.

### A3. PART III.0 paragraph 1: replace from "Combat-capable characters use true 8-way movement and facing..." to the end of the paragraph

> Characters use true 8-way movement on that square grid in the world at uniform cost, and render with 4 sprite facings (S, E, N, W). **Combat exception:** turn-based combat arenas use a hex logic grid over seamless painted ground; the hex underlay is a planning overlay, not a tile asset.

### A4. IX.1 brief: replace "with 8-way character movement and facing."

> with 8-way character movement and 4-facing character sprites (S, E, N, W). Combat arenas overlay a hex planning grid on painted ground; no hex tile art.

### A5. Pipeline header version line: append

> v5.1.0: world/combat split. 8-way movement in the world, 4-facing sprites everywhere, combat instanced turn-based on a hex logic grid. Real-time combat removed. Engagement types added (Core Systems §8). No asset regeneration.

---

## B. Remove real-time combat

### B1. Core Systems §4.3 Genjutsu: replace "Real-Time Combat Effects" and its example list

> **Turn-Based Combat Effects**
> In combat, Genjutsu interferes with the victim's planning. Every effect is a status with a save and break-check like any other CC.
> - **Queue Scramble** (replaces reverse controls): two of the victim's queued actions swap order at resolution.
> - **Hesitation** (replaces input delay): the victim's first queued action fires later in the turn (initiative penalty).
> - **Sealed Slot** (replaces disabled keybind): one named technique or slot can't be queued next turn.
> - **False Intent** (replaces hidden/distorted UI): the victim's readout of enemy telegraphs or queued intent shows a false action for 1 turn.
> - **Phantom Cooldown** (replaces false cooldown info): one of the victim's ready techniques shows as unavailable, or an unavailable one shows as ready and fizzles if queued.
> - **Fogged Odds:** the victim's hit %, DC and contest odds read "?" for the turn.
> STR-check (Willpower) Genjutsu favours Hesitation and Sealed Slot; INT-check (Illusion) Genjutsu favours Queue Scramble, False Intent, Phantom Cooldown and Fogged Odds.

### B2. Pipeline IV.1: replace the "Dual-mode law" sentences

> **One-identity law:** every ability has ONE visual identity. Turn-based chrome (queue, turn UI) is added around it and never restyles the ability.

### B3. Pipeline IV.2 Stamina Pool row

> ramp 28 amber bar, shown as queue budget pips

### B4. Pipeline IX.7 L1: "dual-mode MMO" → "turn-based MMO"
### B5. Settlement & Raid doc: "dual-mode combat engine" → "turn-based combat engine"
### B6. Zodiac kits: delete every "Real-Time:" / "[RT Action]" line (30 entries in the kit sections). The [TB] line stands as the rule.

Real-time controls in job minigames (Prize Fighter Ring, Beast Tamer rope and the like) are not combat and stay.

---

## C. New Core Systems §8 "Engagement, Spectating & Joining"

> All combat runs as a turn-based instance. In the world, engaged players stay visible in place with an engagement marker overhead (placeholder: clashing swords; final design TBD). Any player can select an engaged player to open the interaction menu.
>
> **Spectating.** On entry a spectator chooses **Watch recap**, which replays every turn so far and then continues live, or **Watch live**, which starts at the current turn.
>
> **Engagement types**
>
> | Type | Where | Starts by | Fighters | Join | Spectate |
> |---|---|---|---|---|---|
> | **Sanctioned match** | Designated venues (Dojo, MMA Arena, ...) | Registration on the venue's fight card | Registered fighters only | No | Anyone; the fighter's team (Coach, Cut-man, teammates) and fighters later on the card included |
> | **Open-world spar** | Anywhere outside hostile areas | Both players agree | The two players only | No | Anyone who interacts with them |
> | **Caravan escort** | Anywhere a player wagon travels | Attacking a wagon | Defenders (wagon side) vs attackers | Anyone, on either side | Anyone |
> | **Open-world brawl** | Hostile areas | The attacker chases the target and interacts with them | Open | Anyone, as a third party (fighting everyone) or assisting either combatant (joiner's choice) | Anyone |

> **Corner team (sanctioned matches).** After a set number of turns (placeholder: every 3 turns), the fighter's Coach and Cut-man each play a short minigame. Each role is tied to a job rank, and the rank scales the buff. Success grants their fighter a small buff for the following turns; failure grants nothing. Buff sizes and durations are tuned in BalanceConfig.
> - **Coach** (Prize Fighter rank): increased crit chance or increased dodge chance. The minigame is a re-flavor of The Ring: the coach reads the opponent's tells from the turns so far and calls the right answer.
> - **Cut-man** (Field Medic rank): HP recovery or bonus stamina. The minigame is a re-flavor of Surgery (Maze Trace): the cut-man closes a cut without touching the walls.
>
> **Brawl arena.** The arena size adjusts retroactively to the number of participants: it grows outward whenever someone joins, and fighters already in it keep their hexes. A new participant spawns on a free hex away from everyone already engaged (placeholder: the free hex that maximises the distance to the nearest participant). There is no side cap.
>
> **Spectator view.** A spectator sees only what the fighter they are spectating sees, including that fighter's fog and awareness zone.
>
> **Brawl escape (world layer).** A chased target escapes if it out-speeds its chaser. Mounts out-speed travel on foot. When both travel on foot, the more agile player is faster. On a tie (equal speed), the chaser catches the target.
>
> **Mounts.** The basic mount is the horse. Breeds differ in speed and carrying capacity, and the two trade off: slower breeds carry more and faster breeds carry less. The mount roster grows as the game develops.
>
> **Wagons.** Wagons are player-built and come in several types. Attacking a wagon starts a **Caravan escort** battle instead of a brawl.
> - The defenders win by getting the caravan across the map, from its entry edge to the far edge.
> - The attackers win by defeating every defender or destroying the caravan.
> - Players may join either side.
> - Placeholders tuned in BalanceConfig: the caravan advances along a fixed lane a set number of hexes each turn, set by wagon type, and the caravan has its own HP pool.
>
> **Fleeing (brawls only).** A fighter can declare Flee. Fleeing takes up all of the fighter's action slots each turn, but the fighter can still move. The attempt succeeds after 3 consecutive turns in which the fleeing fighter takes no damage, and taking any damage cancels it. Combat announces each step:
> - Turn of declaring: "Player 1 is attempting to flee."
> - Next turn: "Player 1 will successfully flee in 1 turn."
> - Next turn: "Player 1 has successfully fled the fight." The fighter leaves the instance.
>
> **No forfeit.** Spars and sanctioned matches have no flee and no forfeit option. They are fought to a result.

### Remaining open points
None. Every rule above is ruled or carries a marked BalanceConfig placeholder.

---

## Separate conflict (not in this amendment)
Astro-engine §4 and Pipeline IV.5 say Sextile gives "absolutely no priority or speed boost". The kit sections disagree: `Priority = BaseSpeed + AGI + SpeedMod + Relationship.SextileBonus - SlotDecay` and "Relationship Check: Square (Debuff), Sextile (Priority), Trine (Amp)".
