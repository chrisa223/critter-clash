# Critter Clash

A pixel-art, one-on-one critter arena fighter for phones. Pick a critter, drag anywhere to move, and tap
the three move buttons on the left to attack.

**Play:** https://chrisa223.github.io/critter-clash/

## Features
- Single player: pick your critter, then an opponent and a difficulty (Easy, Medium, Hard). Beating one
  difficulty unlocks the next, separately for each critter against each opponent
- Online VS: one player taps **Host** and shares a 5-character code, the other taps **Join** and types it.
  No accounts needed.
- 18 arenas, one for each type, plus a random option
- Full type chart, same-type bonus and three critter classes (Nimble, Average, Tank)
- Original chiptune soundtrack made in code: a title theme, a menu theme, a different battle theme for each of the
  18 arenas, and victory and defeat jingles. Every move, critter and button has its own sound. Music and Sound can be
  turned off separately in Settings

## Files
| File | What it is |
|---|---|
| `index.html` | The playable page served by GitHub Pages (built from `src/`) |
| `src/critter-clash.html` | The game itself. Edit this one |
| `build.py` | Rebuilds `index.html` from `src/`: `python3 build.py` |
| `docs/roster.md` | Every critter, move, class, move type and status effect |

## Making changes
Edit `src/critter-clash.html`, run `python3 build.py`, then commit and push. GitHub Pages updates the
live site within a minute or two.

The live roster spreadsheet is at https://claude.ai/artifact/L7xTSUrGg88dZvozzvBGHY (`docs/roster.md` is a copy).
