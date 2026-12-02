# Armor & Talismans: design draft

Status: RULED 2026-10-26 17:00 except two points marked open. Numbers are still placeholders. Numbers are placeholders for BalanceConfig.
Requested 2026-10-26: heavier armor is STR-gated and gives more poise and physical mitigation while the wearer is not poise-broken. Talismans are a separate slot, INT-gated, and give elemental mitigation while not poise-broken. Higher-tier or enchanted armor adds some elemental mitigation; higher-tier talismans add some physical mitigation.

## What canon already says (doc TAB 2/3, "POISE_AND_MITIGATION")

- Max Poise = FORT×10 + CHA×5.
- Mitigation is active only while current_poise > 0. At 0 the fighter staggers: the next action is cancelled and poise resets next turn.
- Physical mitigation = damage × (1 − STR×0.002). Elemental mitigation = damage × (1 − INT×0.002).
- True Damage ignores mitigation and doesn't reduce poise.
- Many kit entries already reference an "Armor" value that has no definition yet:
  - ignore it: Solar Lance and Water Cutter "Ignore 50% Armor", the Breaker trait "Ignore 20% Armor";
  - shred it: Corrosive Spit, Erosion, Fracture "−5% Armor", Oppressive Heat "−10% Armor".
  - **This design gives that value its definition.**
- Supply chain: armor comes from the Capricorn Industrialist (forging) and the Taurus Tailor (padding, leather; custom armor at the Boutique). Talismans come from Gemini (the Exorcism Agency's input list). Aquarius Engineers do enchantments. Gear has Durability and degrades with use.

The fit is clean. Gear adds to the same two mitigation channels and the same poise pool, behind the same gate (poise > 0). The poise break becomes the moment all of that protection falls away.

## Slots

| Slot | Gate | Primary | Secondary (tier 3+ or enchanted) |
|---|---|---|---|
| **Armor** (body) | STR | +Max Poise, +Physical mitigation | +Elemental mitigation |
| **Talisman** (separate slot) | INT | +Max Poise, +Elemental mitigation | +Physical mitigation |

A fighter can wear one of each, so a STR+INT build can stack both.

## Armor weight classes (placeholder numbers)

Stats start at 6, with 14 points to spend at level 1.

| Class | STR req | +Max Poise | Phys mit | Elem mit (tier 3+ / enchanted) | Cost of wearing (ruled: AGI reduction) |
|---|---|---|---|---|---|
| Unarmored / Gi | none | 0 | 0% | 0% | none |
| Light | 8 | +10 | 6% | 0–3% | none |
| Medium | 11 | +25 | 12% | 2–6% | −1 AGI |
| Heavy | 14 | +45 | 20% | 4–10% | −3 AGI |

The AGI reduction flows through everything AGI drives: accuracy, evasion, initiative and movement. It replaces both the separate evasion penalty and the move-credit cost from the first draft.

Tiers (1–5) within each class raise poise and mitigation by about 15% per tier, and the STR requirement rises +1 every other tier.

## Talisman grades (placeholder numbers)

| Grade | INT req | +Max Poise | Elem mit | Phys mit (tier 3+) | Cost of wearing (ruled) |
|---|---|---|---|---|---|
| Charm | 8 | +5 | 6% | 0–3% | none |
| Seal | 11 | +15 | 12% | 2–6% | −5% chakra regen |
| Ward | 14 | +30 | 20% | 4–10% | −10% chakra regen, Charge Chakra restores less |

## Stacking

- Physical taken = dmg × (1 − STR×0.002) × (1 − armorPhys − talismanPhys + shred/ignore adjustments).
- Elemental is the same with INT, talismanElem and armorElem. A typed enchantment's mitigation applies only to its own element.
- Gear mitigation per channel is capped at 40%, and total mitigation per channel at 60% (placeholders).
- Max Poise = FORT×10 + CHA×5 + armorPoise + talismanPoise.
- Everything above is off while poise is 0. A broken guard takes full damage until poise resets next turn.

## How existing kit text maps

- **"Ignore X% Armor"** ignores X% of the gear mitigation (armor and talisman) in the matching channel. Stat-based mitigation still applies.
- **"−X% Armor" (shred)** lowers the target's gear mitigation by X points for the battle. It can't push mitigation below 0.
- **True Damage** ignores everything, as now.
- **Poise damage** isn't reduced by gear. Gear adds to the poise pool, not to poise damage reduction, so heavy armor means a bigger bar, not a harder one.

## Testbed fit

- The testbed already draws armor layers (blue and red armor, shoulders) and Bandit Armor. Those become cosmetic skins on top of a weight class.
- Octagon lockouts already ban weapons and traps. Proposal: sanctioned MMA bouts also ban armor and talismans, so they are fought in a gi or shorts.

## Tuning (Christopher adopted 2026-10-26 17:15)

- **Requirements by level band.** Tiers 1-5 target levels 1, 10, 20, 35 and 50. Each ladder tracks what a build committing a given share of its points to STR (armor) or INT (talismans) has at that level:

  | Class | Share of points | T1 | T2 | T3 | T4 | T5 |
  |---|---|---|---|---|---|---|
  | Heavy / Ward | ~40% | 14 | 20 | 30 | 40 | 50 |
  | Medium / Seal | ~25% | 11 | 15 | 22 | 30 | 38 |
  | Light / Charm | ~15% | 8 | 11 | 15 | 20 | 25 |

- **AGI cost is a share of the wearer's AGI**, rounded up: Medium −10%, Heavy −20%. This replaces the flat −1 and −3 in the tables above, so at AGI 30 Heavy costs 6.

## Rulings (Christopher, 2026-10-26 17:00)

1. **Wearing cost:** heavy gear has a cost. Armor's cost is an **AGI reduction** instead of a move-credit cost. Talismans cost chakra regen.
2. **Unmet requirement:** this is a hard block. The equip attempt shows "You do not have enough STR to equip this item" or "You do not have enough INT to equip this item".
3. **Enchantments** can be typed: specialized protection against one element costs less general elemental reduction, or none. Placeholder: a typed enchant gives 2× the general value against its element and 0–½× the general value against the others.
4. **Arenas and Dojo ban armor**, and talismans with it (Claude's reading, flagged). Clothing such as a Gi and other non-armor outfits are allowed.

## Still open

- **Talisman poise:** the draft gives up to +30, against up to +45 for armor. This stands unless overruled.
- **Armor AGI reduction and skill gates:** does the reduced AGI count against AGI skill requirements while worn (stricter), or only against combat stats (default)?
- **Talisman visual:** a sprite layer (a paper seal on the chest or belt), or a HUD and character-sheet item only?
- **Talismans in Arenas and Dojo:** banned along with armor?
