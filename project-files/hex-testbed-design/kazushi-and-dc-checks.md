# Kazushi (Jiu-Jitsu) and the current DC checks

Source: `2D Strategy Combat Slice/web/af-core.js` and `af-dc-model-v3.js` on PR #103 (d90f40d), read 2026-10-20.

## How checks work today

There are four separate kinds of roll. Kazushi only touches the third.

### 1. Hit chance (strikes)
This roll is a percentage, not a DC.

- **Formula:** hit % = base + accuracy − evasion + situational bonuses.
- **Situational bonuses:** the target is Prone, the target is grappled or mounted, or the attacker is Blind or Clumsy.
- **Roll:** one d100 against that hit %.

### 2. Status saves (Stun, Slow, Silence, Bleed and so on)
There are two models.

**Authored saves**, such as Teep Kick's "Slow, AGI DC 12":
- The target resists when its save stat + d20 is at least the DC.

**Tier model** (`af-dc-model-v3.js`), used by statuses with no authored save:
- **DC** = tier base + stat edge + mastery.
- **Tier base:**

  | Tier | Covers | Base |
  |---|---|---|
  | S | Prone, Stun, Fear, Sleep | 7 |
  | A | Blind, Root, Confusion | 8 |
  | B | Slow, Snare, Silence, Disarm | 10 |
  | C | Bleed, Burn, Poison, Cripple | 13 |

- **Stat edge:** (the attacker's control stat − the defender's save stat) ÷ 5, capped at ±6.
- **Mastery:** ability level ÷ 4.
- **Roll:** the status lands on a d20 under the DC. A natural 1 always lands; a natural 20 always resists.

**Positional modifier** (only for abilities flagged "positional DC"):
- Grappling +1, Grappled +1, Mounting (top) +2, Mounted (bottom) −2.
- It is added to the DC.

### 3. Grapple contests (opposed rolls)

**Grabs and shots** (Clinch, Single Leg Shot):
- The defender resists when defender STR+AGI + d20 is at least attacker STR+AGI + 12 + setup bonus.
- **Setup bonus:**
  - Judo Chop landing gives +1.
  - An opponent's whiffed kick gives +2 to a queued Single Leg Shot.
  - An opponent's whiffed punch gives +2 to a queued Clinch.
- The setup bonus is spent on the next attempt, win or lose.

**Grapple techniques** (Strangle, Arm bar, Cross Choke, throws, Reversal, Pull Guard):
- The defender denies the move when defence + d20 is at least attack + the move's DC.
- Attack and defence are STR+AGI. Moves marked "best" use the higher of STR+AGI and AGI+INT; Strangle and Arm bar are "best".
- **A higher DC on these moves makes them easier for the user.**
- Strangle and Arm bar are DC 13. With equal stats they are denied on 13 to 20, so they succeed 60% of the time.
- The longer a submission is held, the harder the trapped fighter's escape gets: −2 escape DC per turn held.

### 4. Stealth
- The defender spots the hider when the hider's perception + d20 falls under the spotter's perception + 8 + 4 per turn hidden after the second.

## How Kazushi fits

**Rules**, all placeholders except where Christopher set them:
- Jiu-Jitsu technique.
- Usable from the top or the bottom of the Mount only (Christopher). It is refused standing, in the clinch, and when free.
- Costs 2 action slots (Christopher). Stamina 10 and chakra 0 are placeholders.
- No damage, no roll, and nothing happens to the opponent.
- It marks the user with a one-shot "Kazushi" opening.
- The user's next Jiu-Jitsu grapple technique gets +3 DC (placeholder). The mark is spent on that attempt, like Judo Chop's.
- **Only Strangle and Arm bar benefit.** Pull Guard and Flying Triangle start from standing, so they can't be used from the Mount.

**What +3 means:** Arm bar or Strangle against an equal fighter goes from 60% to 75% success.

**Timing**, in turn-based play: a mark lasting one turn expires at the end of the turn it was gained. Two choices:
- **This turn** (recommended): Kazushi and Arm bar fit in one 5-slot turn (2 + 2 slots), and the mark is used at once. This is exactly how Judo Chop's opening works today.
- **Next turn:** the mark lasts 2 turns, so it also covers the following turn. This makes it easier to use, and the opponent sees it coming.

## Code changes (one PR on claude/testbed-full-sync)

1. **Catalogue** (`af-core.js`, the JiuJitsu kit): add Kazushi as a 2-slot, self-targeted technique with `E.selfMark("Kazushi", 1, 3)`.
2. **Positional row** (`"Martial|JiuJitsu"` table): add `"Kazushi": {access: BO, req: REQ.MOUNT}`. The existing legality check then refuses it outside the Mount and greys it out in the ability browser.
3. **Resolver** (`applyGrappleTech`): if the user has the Kazushi mark and the move is in the JiuJitsu scope, add its value to `dc`, remove the mark, and write "Kazushi +3" in the combat-log calculation.
4. **AI:** the existing wasted-setup penalty stops the AI from spamming the mark. Give the move a value only when Strangle or Arm bar can follow in the same turn.
5. **UI:** add a "Kazushi +3" tag on queued Jiu-Jitsu techniques while the mark is active, the same way the Escape DC note shows.
6. **Tests:**
   - Kazushi refused standing.
   - Legal on top and on the bottom.
   - Arm bar success shifts by exactly +3 under a fixed seed.
   - The mark is spent after one attempt.
7. **Art:** grapple-lock rule: no standing clip while mounted.
   - Until there is new art, it plays the Mount idle with a small grip-pull.
   - A dedicated top clip (`mountKazushi`) and bottom clip (`mountBottomKazushi`) would be new candidates for Christopher to approve.
8. **Records:**
   - Add a row to the AstroFighters_Abilities sheet: Jiu-Jitsu tab and Positional Rules.
   - Add a row to `/mnt/project-files/hex-sprites/mount/MOUNT_ABILITIES.md`.
   - Rebuild and republish the testbed.
