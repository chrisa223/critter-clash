# Critter Clash

A pixel-art critter arena fighter for phones. Pick a critter (or a team of three), drag anywhere to move, and
tap the three move buttons in the bottom-left corner to attack.

**Play:** https://chrisa223.github.io/critter-clash/

## Features
- Two modes, in single player and online:
  - **1V1:** one critter each. Pick your critter, then an opponent and a difficulty (Easy, Medium, Hard).
    Beating one difficulty unlocks the next, separately for each critter against each opponent
  - **3V3:** each side brings three critters, picked in order. Your teammates' icons sit on the left side of
    the arena; tap one (or press Q / E on a computer) to switch it in, with a shared 6-second cooldown. When a
    critter faints, you choose who comes in next. Every new critter is thrown in with a ball. All difficulties
    are open in 3V3
- **RANDOM** buttons pick a critter, an opponent or a whole team for you
- One **Play** button on the home screen opens Single Player, Multiplayer or Coliseum
- Online 1V1 / 3V3: **Multiplayer → Host** opens a public or private lobby with a 5-character code. **Multiplayer →
  Play** has **Quick Join** (drops you into any public lobby) and a code box for private ones. No accounts needed.
- Coliseum: 2 to 6 players in one arena. Host a public or private lobby, or join with **Quick Join** or a code.
- 18 arenas, one for each type, plus a random option
- Full type chart, same-type bonus and three critter classes (Nimble, Average, Tank)
- Original chiptune soundtrack made in code: a title theme, a menu theme, a different battle theme for each of the
  18 arenas, and victory and defeat jingles. Every move, critter and button has its own sound. Music and Sound can be
  turned off separately in Settings

## Files
| File | What it is |
|---|---|
| `index.html` | The released game, served by GitHub Pages (built from `src/release.html`) |
| `dev.html` | The newest version. Browsers with dev mode on are sent here (built from `src/critter-clash.html`) |
| `src/critter-clash.html` | The newest version of the game. Edit this one |
| `src/release.html` | The version every player gets |
| `build.py` | Rebuilds both pages from `src/`: `python3 build.py` |
| `docs/roster.md` | Every critter, move, class, move type and status effect |

## Making changes
Edit `src/critter-clash.html`, run `python3 build.py`, then commit and push: it shows up in dev mode. To release it to
everyone, copy `src/critter-clash.html` over `src/release.html` first. GitHub Pages updates the
live site within a minute or two.

The live roster spreadsheet is at https://claude.ai/artifact/L7xTSUrGg88dZvozzvBGHY (`docs/roster.md` is a copy).
