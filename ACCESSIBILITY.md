# Accessibility

What Sparkle does so that everyone can play it, and what it doesn't do yet. If something stops you from playing,
please [open an issue](../../issues/new/choose) and say what you use (a keyboard, a screen reader, a phone ...):
we'd like to fix it.

## From Edugame Kit

- **Light, dark, and automatic themes**, **text size** (Normal, Larger, and Largest), and **the player's language**,
  in Options (⚙ in the kit's header).
- **The kit's header:** How to play (?, or the `?` key: the rules, with an example tile for each clue colour, and the keys, folded under Keyboard), About
  and Options, each with a name for screen readers, and Back while a word is played.
- **High contrast** on the kit's panels, in both themes, and panels that keep the keyboard inside while they're
  open (Escape closes them).

## What Sparkle does

- **Keyboard:** guesses are typed on a real keyboard, or on the on-screen one. The on-screen keyboard is one Tab
  stop after the typing field: once there, the arrow keys move between its keys, and Enter or Space presses the key you're on (Enter on a letter types
  it; the Enter key checks the guess). The keyboard stays on the key you pressed. How to play lists the keys.
- **Screen readers:** typing goes to a real text field, named "Type your guess", so screen readers pass every letter
  on instead of taking letters as their own shortcuts. `?` and `/` still open How to play from it. It holds the guess being typed, so it can be read back. It's
  invisible and doesn't open a phone's keyboard. After each guess, each letter's clue is read out ("R right spot"),
  and each tile is named with its letter and clue. At the end, the result, the word and the points are read once,
  after the last guess's clues. Each guessed key on the on-screen keyboard says its clue too ("R, right spot").
- **Colour:** the clue colours (green for the right spot, yellow for the wrong spot, grey for not in the word) come from the Okabe-Ito palette, chosen to stay apart with the common kinds of colour blindness.
- **Guessed letters on the on-screen keyboard** don't rest on colour alone: every guessed letter is a filled key,
  raised, with a solid edge, and a letter not guessed yet lies flat. Every key's letter stands out 4.5:1 against what's
  behind it, in both themes.
- **Text size:** text is sized in `rem`.
- **Fonts:** everything to read is in Atkinson Hyperlegible Next. The logo's font is only for titles, the tiles, the same
  letters on the keys, and the results' numbers.
- **The firefly and the meadow** are decoration, and screen readers pass over them. What the firefly's light and face show is also in
  words: the guesses left, why a word isn't taken, and the result. So is the number of lights in the meadow ("Words solved").
- **Motion:** while playing, the firefly bobs and tilts slightly, and the lights in the meadow fade in and out. All of it, and the
  tiles' animations, stop when the device asks for less motion.
- **Sizes:** the whole board and keyboard fit without scrolling on phones from 360 by 560 pixels, upright or on their side, and on
  computers (checked on GitHub, `tests/screens.py`). With the largest text on a small screen, the page may scroll.
- **Time:** there's no time limit.

## Known gaps

None known yet.

## Not checked yet

- **Screen readers:** the above is checked in the browser test, but not yet with a real screen reader (NVDA, JAWS,
  VoiceOver or TalkBack).
- **Colour:** whether each clue also has a mark or shape, so colour isn't the only way to tell them apart.

Edugame Kit's [docs/ACCESSIBILITY.md](https://github.com/togetherings-org/edugame-kit/blob/main/docs/ACCESSIBILITY.md)
explains each of these and how to check them.
