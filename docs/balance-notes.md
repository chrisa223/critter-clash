# Balance notes: open decisions

## Lunar Bunny line (Lunibun → Orbithare → Eclipshare)

From the hard-bot study: every legal 3-move loadout at L5, L13 and L20, with both sides on hard (they dodge 75% of the time). Over 280,000 fights in total.

"Swap-in" means: take every loadout without the move, swap the move in for one of its other moves, and average the change in win rate (in points).

### Done (Dec 2026)
- **New Moon:** burst power 14 → 18, radius 40 → 56. Swap-in went from −13 to about −1, and hits per use from 0.35 to 0.67.
- **Moon Swap:** now hits the foe for 8 when they trade places. Swap-in went from −15 to −6 at L20, about 12 damage per use.
- **Dream Dust / Eclipse:** the hit that wakes a foe from their sleep does ×1.4 ("jolted awake"). ×1.6 pushed the L5 default kit from 42% to 63% against hard bots, so the shipped value is ×1.4.

### To decide

1. **Moonstep.**
   - An always-on 6-power burst did nothing: swap-in stayed at −28 / −20 / −23, and it lands only 0.3–0.4 times per use.
   - It needs a new hook, for example resetting the Crescent Boomerang cooldown, or a short damage buff after the blink.

2. **Eclipse.**
   - The weakest move in the line: swap-in −24 before the wake bonus and −26 after.
   - It sits in Eclipshare's default kit.
   - Options: shorter cooldown (currently 18 s), damage when it goes off, or merge it with Dream Dust.

3. **Full Moon (move).**
   - It doubles Lunar Blessing's heal (about 141 vs 151 HP per fight at L20), and its name clashes with the full-moon power-up state.
   - Replacing it with "Moonfall" (Fairy, power 22, cooldown 6, drops on the foe after 0.8 s) made things worse: swap-in −3 → −9.
   - Options: keep it as is, or build a stronger Moonfall that the full-moon power-up also boosts.

4. **Crescent Boomerang at L20.**
   - Loadouts with it average 80% wins at L20, and the best one wins 96%.
   - Return-trip damage ×0.6 is NOT the fix: it only cut the L20 best from 96% to 93%, but dropped the L5 default kit from 63% to 46%.
   - It needs a change that only bites at high level.

5. **Default move sets.**
   - Lunibun (Boomerang / Moonstep / Dream Dust) has only one damaging move.
   - Eclipshare (Moonbeam / Full Moon / Eclipse) relies on Moonbeam for 99% of its damage, and its default kit ranks 59th of 120 loadouts.
   - Revisit after 1–3 are settled.

Toughest foes for the line: Pyrkin / Pyrazor / Pyrrak, Tydfry / Tydrak, Patbud, Ivlet / Ivyrath, Grimshade.

## Still pending from the earlier round-robin
These are suggested, not applied: Hurricane nerf, Tydrak HP, vines slow, Tusklet HP, Voltraze buff, Lunibun HP, Kragoth speed, Close Combat cooldown.
