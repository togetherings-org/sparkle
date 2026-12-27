# Pictures

Sparkle's mascot is a firefly. Its pictures are SVGs, drawn by hand from here on: there's no script that makes them, so
edit the files themselves. They're in `game/art/`, which isn't in the game's zip.

| File | What it is |
|---|---|
| `game/icon.svg` | the icon: the firefly holding its S tile, with its light glowing below |
| `game/art/wide.svg` | the wide (16:9) picture for Kolibri (`icon_wide` in `game/edugame.json`): "Spark" in five tiles, as many as a word has, and "le" written in the firefly's light |
| `game/art/wide-tiles.svg` | a second wide picture, with the firefly standing on the tiles |
| `game/art/firefly/` | the firefly alone, nine ways |

## The firefly

Every one is on the same 1024 by 1024 canvas, so one can be swapped for another.

| File | Its light | For |
|---|---|---|
| `smiling.svg` | on | playing |
| `excited.svg` | bright | the word is solved |
| `surprised.svg` | on | solved in one or two guesses |
| `confused.svg` | on | that word isn't in the list |
| `winking.svg` | on | how to play, or a hint |
| `worried.svg` | off | out of guesses |
| `holding.svg` | on | holding the S tile (the one in the icon) |
| `peeking.svg` | on | peeking over the S tile |
| `cheering.svg` | bright | cheering with the S tile |

The game doesn't show them yet.

- **Its parts are named groups** (`wings`, `feeler-l`, `arm-l`, `light`, `eyes`, `brows`, `mouth`, and so on) in the first six, so a
  part can be recoloured or changed by itself.
- **The glow isn't in these files.** The game can add it, behind the firefly and gently over it: steady, bright, or none.
- **It's drawn as fireflies are:** a pair of brown wing covers above a larger pair of clear wings, six limbs, and a light
  only at the end of its body.

## Rules

- **Tiles** are square with rounded corners, with a slight gradient and a darker edge at the bottom. Their colours are the clues'
  colours in `game/style.css`.
- **SPARK's clues are for a real word:** SPEAK. S, P, and K are green, A is yellow, and R is grey.
- **Letters are shapes,** never `<text>`, so they look the same everywhere. They're from Nunito (see NOTICE).
- The owner approved how these look: show changes before making them.
