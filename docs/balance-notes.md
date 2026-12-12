# Balance notes: open decisions

## Lunar Bunny line (Lunibun → Orbithare → Eclipshare)

From the hard-bot study: every legal 3-move loadout at L5, L13 and L20, with both sides on hard (they dodge 75% of the time). Over 280,000 fights in total.

"Swap-in" means: take every loadout without the move, swap the move in for one of its other moves, and average the change in win rate (in points).

### Done (Dec 2026)
- **New Moon:** burst power 14 → 18, radius 40 → 56. Swap-in went from −13 to about −1, and hits per use from 0.35 to 0.67.
- **Moon Swap:** now hits the foe for 8 when they trade places. Swap-in went from −15 to −6 at L20, about 12 damage per use.
- **Dream Dust / Eclipse:** the hit that wakes a foe from their sleep does ×1.4 ("jolted awake"). ×1.6 pushed the L5 default kit from 42% to 63% against hard bots, so the shipped value is ×1.4.

### Done, round 2 (Dec 2026)
Every loadout was re-run against hard bots (70,560 fights).

- **Moonstep:** the next move started within 2 seconds does ×1.3 damage. The L5 default kit went from 49% to 63%. Moonstep's own move value went from −31 / −22 / −25 to −23 / −14 / −18 (L5 / L13 / L20).
- **Crescent Boomerang:** its level power grows normally up to LV 5, then 40% as fast, so L5 is unchanged and L20 is lower. Move value at L20 went from +45 to +33, and the best L20 loadout from 97% to 92%.
- **Full Moon → Moonfall:**
  - Fairy, power 26, cooldown 6. A ring follows the foe for 0.45 s, then a moon shard hits everything within 20 at 0.85 s.
  - Full moon: the ring is 30% wider, plus the usual ×1.5.
  - Move value −1, which is in line with the other moves (Full Moon was −4).
  - Saved loadouts that had Full Moon get Moonfall in that slot.
- **Eclipse:** cooldown 18 s → 10 s.

### Done, round 3 (Dec 2026)
- **Moonstep → Moonlit Path:** any foe on the line it blinks along takes a power-8 hit (×1.5 on a full moon). Bots now blink straight through a close foe instead of always stepping away. Every loadout was re-run against hard bots (70,560 fights):

| | L5 | L13 | L20 |
|---|---|---|---|
| Moonstep move value | −23 → −10 | −14 → −2 | −18 → −8 |
| Moonstep damage per use | 0.7 → 6.4 | 1.1 → 7.0 | 1.2 → 7.5 |
| Default kit win rate | 63% → 77% | 48% → 53% | 78% → 80% |
| Average of all loadouts | 56% → 64% | 39% → 43% | 56% → 59% |

- **Dream Dust → Settling Dust:** a cloud that touches no one settles for 3 seconds, and the first foe to walk in falls asleep. Against hard bots it changed nothing measurable (move value −26 / −18 / −19 → −27 / −18 / −18, sleeps per fight 2.52 / 2.10 / 2.44 → 2.56 / 2.09 / 2.44). Settling beside a foe it passed within 40 px (`settleNear`, off in the game) didn't help either: −25 / −18 / −18. Bots walk around the patch, and Dream Dust already lands about 2.5 sleeps a fight. The weak part is what a sleep is worth, not landing it. Next idea to test: putting a foe to sleep makes the next move a full-moon move.

### Still open
1. **Eclipse cooldown.** At 10 s the L20 default kit (Moonbeam / Moonfall / Eclipse) wins 78–79% against hard bots: Eclipse comes up twice as often, so Moonbeam lands its full beam on sleeping foes more often. Tested values:
   - 14 s: 65%
   - 18 s: 63%
   - Moonfall power barely matters: 16–26 power all gave 69–74%.
   - Eclipse's own move value is still −24 overall: it's only strong next to Moonbeam.
2. **Dream Dust:** still lacking, at −23 / −15 / −16.
3. **Default move sets:** revisit after 1.

Toughest foes for the line: Pyrkin / Pyrazor / Pyrrak, Tydfry / Tydrak, Patbud, Ivlet / Ivyrath, Grimshade.

## Still pending from the earlier round-robin
These are suggested, not applied: Hurricane nerf, Tydrak HP, vines slow, Tusklet HP, Voltraze buff, Lunibun HP, Kragoth speed, Close Combat cooldown.
