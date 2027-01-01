# <img src="game/icon.svg" alt="" width="32" height="32"> Sparkle

Guess the hidden word using letter clues. One new word a day, plus practice words.

**[Play it](https://faya.games/sparkle/)** · [Download Sparkle](https://github.com/togetherings-org/sparkle/releases) · [What's next](https://faya.games/plans/#sparkle)

In English or French, for anyone learning to read and spell. Each guess lights up its letters:

- **Green**: the letter is in the word, in this exact spot.
- **Yellow**: the letter is in the word, but in a different spot.
- **Grey**: the letter is not in the word (or not again).

The green and yellow are the ones [Singe Maps](https://github.com/togetherings-org/singe) uses for right answers (from the
Okabe-Ito palette), and they're easy to tell apart for people with the common kinds of colour blindness.

Sparkle is a Scored Game made with [Edugame Kit](https://github.com/togetherings-org/edugame-kit), so the
same zip works as a Kolibri HTML5 app, a SCORM 1.2 package for Moodle and other learning systems,
and a RACHEL module. On [Edugame Hub](https://github.com/togetherings-org/edugame-hub) (in Kolibri, or on
its own) it also gets scoreboards, challenges and coach settings.

## How it works

- **Today's word** counts on the scoreboard. There's one a day, and a learner can't replay it.
- **Practice words** are unlimited and never count. Coaches can turn them off.
- **Points** add up day after day. Playing earns 1 point; solving earns 3, plus 1 for every guess
  left over (8 points for one guess, 3 for six). So the scoreboard rewards coming back every day
  first, and solving well second. Missing a day costs nothing but the points you could have had.
- **Languages:** English and French, chosen in **Options** (or from Kolibri's language). Each has its
  own daily word, its own stats and **its own scoreboard**, so learners playing in French aren't
  ranked against learners playing in English. A word left half-way in one language waits there.
- **The scoreboards** on the Edugame Hub games page show everyone's all-time total for each
  language. For a weekly or monthly competition, a coach makes a class challenge there: it has its
  own scoreboards that start at zero, its own daily words, and opens and closes on its own dates.

### In French

The secret words are everyday French words (base forms: *chat*, *manger*, *petit*); guesses can be
any form of any word (*chats*, *mangeons*, *petite*). Words are typed without accents (*élève* is
typed ELEVE, *œuf* is OEUF), and accented letters typed on a keyboard count as plain ones. At the
end, the word is shown with its accents. The on-screen keyboard is AZERTY.

### Coach settings (Edugame Hub games page)

| Setting | Choices | Default |
|---|---|---|
| Daily word | A different word for each learner, or the same word for everyone | Different |
| Allow practice words | yes or no | yes |

Elsewhere (Kolibri channels, Moodle, the website) Sparkle uses the defaults. Leave the games page's
"Which attempt counts on the scoreboard" on **Every attempt added up** (the game's default): each
daily word reports that day's points, and the scoreboard adds them up.

### Fair play

- **A different word for each learner** (the default) stops learners copying the answer from the
  person next to them. Choose the same word for everyone when you'd rather they talk about it
  afterwards; that's half the fun of daily word games.
- **On the games page, the server's clock picks the day**, so changing a tablet's clock doesn't
  unlock tomorrow's word. Elsewhere the day comes from the device's clock.
- **Every guess is recorded** on the games page, so coaches can see each learner's guesses for
  each day.
- Like every game that scores itself, a determined learner with browser developer tools could find
  the word or change their score.

### Word lists

**English:** the secret words come from about 3,000 core words for learners of English, at the
most common size of the [English Speller Database](https://github.com/en-wl/wordlist) (SCOWL):
1,674 words of five letters, so no learner sees a word twice for
over four years. Guesses can be any of about 7,000 words in American, British or Canadian
spelling, except swear words and slurs.

**French:** the secret words are the words of
[Grammalecte's spelling dictionary](https://grammalecte.net/) among the 20,000 words used most in
film subtitles ([FrequencyWords](https://github.com/hermitdave/FrequencyWords)): 815 words
of five letters. Guesses can be any of about 7,000 forms of the
dictionary's words, except swear words and slurs.

In both languages the secret words leave out swear words, slurs, and words about illness, death,
violence, alcohol, drugs, religion and politics, as well as insults, slang, names and words from
other languages (see `tools/words/`).

## Accessibility

[ACCESSIBILITY.md](ACCESSIBILITY.md) says what it does so that everyone can play it (the keyboard, screen
readers, colour, text size, motion, and touch), and what it doesn't do yet.

## Making the game zip

```bash
pip install "edugame-kit @ git+https://github.com/togetherings-org/edugame-kit"
edugame check game
edugame build game          # dist/sparkle-<version>.zip
edugame preview game        # the kit's test page, to play it as Kolibri Learn or Moodle would
```

Add the zip to a channel in [Kolibri Studio](https://studio.learningequality.org/) (**Add > Upload
files**), like any HTML5 app. See the kit's docs/platforms/ for Kolibri, Moodle and the others.

Every push builds the zips on GitHub (the run's **game-zips** artifact), and publishing a release
attaches them to it. The game's GitHub workflows call the kit's own, at a kit release; Dependabot
opens a pull request when a new kit release comes out (the kit's docs/UPDATING.md).

## Working on Sparkle

```
game/                   the game (this folder is what goes in the zip)
  edugame.json          what the game is: scoring, languages, coach settings
  lang/en.json, fr.json every word the game shows
  index.html, style.css
  icon.svg              the icon
  look/, fonts/         the logos in the game, and the titles' font
  art/                  the wide pictures and the firefly (docs/PICTURES.md)
  game.js               screens, EduGame calls
  logic.js              the rules: clues, points, daily words, the save (no page code)
  words/en.json, fr.json  word lists, made by tools/build_words.py
  tests/kolibri_play.py how edugame kolibri-test plays it (not in the zip)
tools/build_words.py    rebuilds game/words/<language>.json
tools/words/<language>/ words that are never allowed, and words never picked as the answer
tests/                  unit tests (Node), and browser tests (Playwright)
  firefly_test.py       the firefly's flight
```

```bash
node --test tests/*.test.js           # unit tests
python3 tests/browser_test.py         # the kit's test page, in English and French
edugame screens game --check         # every screen fits, at every size
python3 tests/firefly_test.py        # the firefly's flight
python3 tests/games_page_test.py      # the Edugame Hub games page (needs edugame-hub)
edugame kolibri-test game             # a real Kolibri (needs kolibri)
```

**To see a change,** run `edugame screens game`. It opens a page with a button for each screen (a word in progress, solved, out of
guesses, How to play ...), both themes, both languages, and several sizes, and the game in it can be played. `--out DIR` puts the page in a
folder, to publish or share. Nothing done there is saved, and none of it is in the game.

To change the word lists, edit the files in `tools/words/`, then rebuild (`tools/build_words.py`
says where to get the sources):

```bash
python3 tools/build_words.py en scowl
python3 tools/build_words.py fr fr-src
```

## Licence

MIT (see LICENSE). The word lists are made from SCOWL, Grammalecte's dictionary and FrequencyWords;
see NOTICE.

The firefly began as a drawing made with Google's Gemini for Sparkle, then redrawn as shapes and changed. The titles, and the letters in the
pictures, are from [Nunito](https://github.com/googlefonts/nunito), and the other words are in Atkinson Hyperlegible Next, from Edugame Kit. Both are under the [SIL Open Font License 1.1](https://openfontlicense.org).

---

A resource in [Faya Games](https://faya.games/), a project by [Togetherings](https://github.com/togetherings-org).
