# Changelog

## 0.2.0

- **A firefly for Sparkle.** The new icon is a firefly holding an S tile, and there's a wide picture for Kolibri
  (`game/art/wide.svg`): "Spark" in five tiles, as many as a word has, and "le" written in the firefly's light. There's a second
  wide picture too, and nine drawings of the firefly for the game to use later (docs/PICTURES.md). They aren't in the game's zip.
- **Edugame Kit 0.11.2** (was 0.8.1), which can use a wide picture of the game's own. About is tidier, with its credits folded
  under Credits.
- **The website lists Sparkle as a puzzle** (`"puzzles"` in the manifest's catalogue themes).
- **The kit's header** (Edugame Kit 0.7.0): Sparkle's icon and name, then How to play, About and Options, the same as
  the other games. How to play holds the rules, with the three coloured example letters, so there's one copy of
  them; the How to play page and the ? button are gone. Back is in the header while a word is played. Sparkle's own
  Options button is gone too: Options is ⚙ in the header. The logo stays in the middle of the home screen, and
  "Today's word" or "Practice" sits just above the grid.
- **Download and the kit's footer** at the bottom of the home screen: on the website, where to download Sparkle and
  the page's views; elsewhere, "Made with Edugame Kit". Never under the board.
- **The website opens straight into the game**, with no front page (old links to play/ still work).
- **Guessed letters stand out on the keyboard:** every guessed letter (green, yellow or grey) is a filled key,
  raised, with a solid edge; letters not guessed yet have no fill, a solid edge and lie flat. Before, the two were
  nearly the same grey in the dark theme. The keys' grey is a little lighter in the dark theme, so it shows on the page.
- The README and the colour notes call Singe Maps by its new name (togetherings-org/plans#19).
- **About** (ⓘ in the header) explains the game and credits the word lists.
- **New clue colours:** green for the right spot and yellow for the wrong spot (grey for not in the word), the
  green and yellow SINGE uses for right answers. They follow the colours most word-game players know, and stay easy
  to tell apart with colour blindness. Gold and blue meant less on their own. The header's colour (a dark green) matches. Sparkles stay gold.
- Clearer edges: buttons, and the yellow tiles and keys in the light theme, have edges that stand out against the
  page. Text grows with the kit's text size choice.
- **Made with Edugame Kit** (0.6.0). One zip now works as a Kolibri HTML5 app in a channel (added
  through Kolibri Studio, with scoreboards from Edugame Hub under "Scored Games in Learn"), a SCORM
  1.2 package for Moodle and other learning systems, and a RACHEL module, as well as on the Edugame Hub
  games page. The kit's Options button chooses light or dark, and the language.
- **French**, with its own daily words, stats and scoreboard: each language is its own board
  (`en`, `fr`), so French and English players aren't ranked together. French words are typed
  without accents, accented keys count as plain letters, and the word is shown with its accents at
  the end. The on-screen keyboard is AZERTY. The French lists are made from Grammalecte's
  dictionary and FrequencyWords (see NOTICE).
- **Scores:** each daily word now reports that day's points, and the scoreboard adds them up
  (`counts: "total"`, "Every attempt added up" on the games page), rather than reporting the running
  total with "Best attempt".
- **The save is new and small** (it fits SCORM's 4,096 characters): the latest daily word and the
  stats for each language. Progress saved by 0.1.0 on the games page isn't carried over, and 0.1.0's
  scores (on the game's single scoreboard) don't appear on the new language scoreboards.
- The English word lists and daily words are unchanged.
- Sparkle is a **Scored Game** (`"type": "scored"`), one of the three kinds of game in Kolibri
  Games 0.2.0 (Saved, Scored and Server Games), which replace Free-play Games.
- GitHub: the kit's Build and Pages workflows, at a kit release, with Dependabot; browser tests on
  the kit's test page and on the Edugame Hub games page, and a real-Kolibri test.
- Edugame Kit 0.6.5 (was 0.6.0): panels that leave the page when they close, the kit's fixes, and its addresses after the move to togetherings-org.
- Edugame Kit 0.6.6 (its games page check now opens the game a second time for real). ACCESSIBILITY.md says what Sparkle does so that everyone can play it, and its known gaps. For the website: a `catalogue` section in edugame.json (a game) and a `subtitle` word.
- Edugame Kit 0.6.7 (was 0.6.6): each zip has a picture of the icon for RACHEL's home page, the website has a tab
  icon and an icon for phones' home screens, and each release has the icon's sizes in `<game>-<version>-icons.zip` (with a
  wide picture for Kolibri Studio). The Faya Games website now builds again by itself when the game's site is published
  (`secrets: inherit` in `pages.yml`).
- **Screen readers and the keyboard** (#22): typing goes to an invisible text field, so screen readers pass every
  letter on (on a computer, they take letters as their own shortcuts anywhere else); it opens no phone keyboard and
  still takes accented letters. The end of a word (solved or not, or the time up) is read out once, after the last
  guess's clues: the result, the word and the points. Each guessed key on the on-screen keyboard says its clue ("R,
  right spot"). The on-screen keyboard is one Tab stop, with the arrow keys moving between its keys; Enter or Space
  presses the key you're on and the keyboard stays there. How to play lists the keys (#23). Nothing looks different.
- The website moved to **faya.games** (it was faya.togetherings.org, which still leads there), so links to it changed.
- **Edugame Kit 0.8.1** (was 0.7.0): each release also gets a ZIM file of the whole game, for Kiwix.
- The README starts with the icon beside the name, and links to what's next.

## 0.1.0

First version.

- One scored word a day, with points that add up on the scoreboard, and unlimited practice words.
- Coach settings for word length (4, 5 or 6 letters), number of guesses (6 or 8), a different
  daily word for each learner or the same for everyone, and turning practice off.
- Works in free play and in class challenges, each with its own daily words and scoreboard.
- Picks up a daily word where the learner left it, and records every guess for coaches.
