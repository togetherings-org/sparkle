# Pictures

Sparkle's mascot is a firefly. Its pictures are SVGs, drawn by hand from here on: there's no script that makes them, so
edit the files themselves. `game/art/` isn't in the game's zip (the firefly's faces go in `edugame.js`: `look.mascot` in
`game/edugame.json`), and `game/look/` is.

| File | What it is |
|---|---|
| `game/icon.svg` | the icon: the firefly holding its S tile, with its light glowing below |
| `game/art/wide.svg` | the wide (16:9) picture for Kolibri (`icon_wide` in `game/edugame.json`): "Spark" in five tiles, as many as a word has, and "le" written in the firefly's light |
| `game/art/wide-tiles.svg` | a second wide picture, with the firefly standing on the tiles |
| `game/look/name.svg` | the logo on the home screen: the firefly at the left, so it fits beside a phone's header buttons, and its light looping above the R into "le" |
| `game/look/name-slim.svg` | the logo without the firefly, in the header's row while playing |
| `game/art/firefly/`, `game/look/holding.svg` | the firefly alone, nine ways |

## The firefly

Every one is on the same 1024 by 1024 canvas, so one can be swapped for another.

| File | Its light | Where the game shows it |
|---|---|---|
| `smiling.svg` | on | playing |
| `excited.svg` | bright | the word is solved |
| `surprised.svg` | on | nowhere yet |
| `confused.svg` | on | that word isn't in the list |
| `winking.svg` | on | nowhere yet: for a hint |
| `worried.svg` | off | out of guesses |
| `holding.svg` (in `game/look/`) | on | How to play: holding the S tile, like the icon |
| `peeking.svg` | on | nowhere yet: peeking over the S tile, for a hint |
| `cheering.svg` | bright | solved in one or two guesses |

In How to play, the firefly's S, the example tiles P, A, and R, and a K under Keyboard spell SPARK.

- **Its parts are named groups** (`wings`, `feeler-l`, `arm-l`, `light`, `eyes`, `brows`, `mouth`, and so on) in the first six, so a
  part can be recoloured or changed by itself.
- **The glow isn't in these files.** The game adds it, behind the firefly and gently over it (`.glow` in `game/style.css`), brighter with more
  letters in the right spot.
- **It's drawn as fireflies are:** a pair of brown wing covers above a larger pair of clear wings, six limbs, and a light
  only at the end of its body.

## Rules

- **Tiles** are square with rounded corners, with a slight gradient and a darker edge at the bottom. Their colours are the clues'
  colours in `game/style.css`.
- **SPARK's clues are for a real word:** SPEAK. S, P, and K are green, A is yellow, and R is grey.
- **Letters are shapes,** never `<text>`, so they look the same everywhere. They're from Nunito (see NOTICE).
- The owner approved how these look: show changes before making them.
