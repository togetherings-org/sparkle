# Accessibility

What Sparkle does so that everyone can play it, and what it doesn't do yet. If something stops you from playing,
please [open an issue](../../issues/new/choose) and say what you use (a keyboard, a screen reader, a phone ...):
we'd like to fix it.

## From Edugame Kit

- **Light, dark, and automatic themes**, **text size** (Normal, Larger, and Largest), and **the player's language**,
  in Options (⚙ in the kit's header).
- **The kit's header:** How to play (?, or the `?` key: the rules, with an example tile for each clue colour), About
  and Options, each with a name for screen readers, and Back while a word is played.
- **High contrast** on the kit's panels, in both themes, and panels that keep the keyboard inside while they're
  open (Escape closes them).

## What Sparkle does

- **Keyboard:** guesses are typed on a real keyboard, or on the on-screen one.
- **Colour:** the clue colours (green for the right spot, yellow for the wrong spot, grey for not in the word) come from the Okabe-Ito palette, chosen to stay apart with the common kinds of colour blindness.
- **Guessed letters on the on-screen keyboard** don't rest on colour alone: every guessed letter is a filled key,
  raised, with a solid edge, and a letter not guessed yet has no fill and lies flat. Its edge stands out 3:1 against
  the page, and every key's letter 4.5:1 against what's behind it, in both themes.
- **Text size:** text is sized in `rem`.
- **Motion:** the tiles' animations stop when the device asks for less motion.
- **Time:** there's no time limit.

## Known gaps

- **Screen readers:** the clues aren't read out (no `EduGame.say` yet), so a guess's result can only be seen.

## Not checked yet

- **Colour:** whether each clue also has a mark or shape, so colour isn't the only way to tell them apart.

Edugame Kit's [docs/ACCESSIBILITY.md](https://github.com/togetherings-org/edugame-kit/blob/main/docs/ACCESSIBILITY.md)
explains each of these and how to check them.
