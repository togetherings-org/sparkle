"""Plays Sparkle in Edugame Kit's test page, in Chromium.

    python3 tests/browser_test.py [--kit path/to/edugame-kit] [--screenshots out/]

Needs Edugame Kit (installed, or a copy given with --kit) and Playwright for Python.
The test page pretends to be a learning system (SCORM 1.2, with Kolibri's rules), the way
Kolibri Learn runs the game. It checks that:

  * a learner can solve today's English word, with a made-up word refused on the way;
  * the save stays small, keeps the English points on the "en" scoreboard, and no score is sent;
  * coming back shows today's word as done;
  * French, chosen in Options, has its own daily word, AZERTY keyboard, stats and scoreboard ("fr"),
    takes accented letters typed on a keyboard, and shows the word with its accents at the end;
  * practice words don't count, and the keyboard fits a phone;
  * the kit's header has How to play (the rules, with an example tile for each clue colour), About and Options, and
    Back while a word is played; on a phone the header, grid and keyboard fit, in both themes and every text size;
  * with the keyboard and screen readers: typing goes to a real text field (no phone keyboard), the on-screen keys say
    their clues, the arrows move between them, Enter on a key types it, and the ending is read out once;
  * the meadow has a light for each word solved;
  * the page shows no errors.

How each screen looks and fits is checked by edugame screens game --check.
"""
import argparse
import json
import os
import subprocess
import sys
import time
import urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
GAME = os.path.join(ROOT, "game")
SAVE_KEY = "edugame-test-scorm:org.togetherings.sparkle"


def start_preview(kit, port):
    env = dict(os.environ)
    if kit:
        env["PYTHONPATH"] = os.path.abspath(kit) + os.pathsep + env.get("PYTHONPATH", "")
    proc = subprocess.Popen([sys.executable, "-m", "edugame", "preview", GAME, "--no-browser", "--port", str(port)],
                            env=env, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
    for _ in range(50):
        try:
            urllib.request.urlopen("http://127.0.0.1:%d/" % port, timeout=1)
            return proc
        except Exception:
            time.sleep(0.2)
    proc.kill()
    sys.exit("The kit's preview didn't start")


def unhide(text):
    """logic.js's unhide(): the secret word kept in the save."""
    return "".join(chr(97 + (ord(ch) - 97 - 7 - i * 3) % 26) for i, ch in enumerate(text))


def wrong_words(secret, words, n):
    return [w for w in words if w != secret][:n]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--kit", default=None, help="folder with the edugame-kit source")
    parser.add_argument("--port", type=int, default=8813)
    parser.add_argument("--screenshots", default=None)
    args = parser.parse_args()
    from playwright.sync_api import sync_playwright, expect

    shots = args.screenshots
    if shots:
        os.makedirs(shots, exist_ok=True)

    def shot(page, name):
        if shots:
            page.screenshot(path=os.path.join(shots, name))

    proc = start_preview(args.kit, args.port)
    base = "http://127.0.0.1:%d/" % args.port
    errors = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()

            def new_page(width=1100, height=900, **kw):
                page = browser.new_context(viewport={"width": width, "height": height}, **kw).new_page()
                page.on("pageerror", lambda e: errors.append("page: %s" % e))
                page.on("console", lambda m: m.type == "error" and errors.append("console: %s" % m.text))
                return page

            def open_game(page):
                page.goto(base)
                page.locator("#game").wait_for()
                page.select_option("#mode", "scorm")
                if not page.is_checked("#as-kolibri"):
                    page.check("#as-kolibri")
                frame = page.frame_locator("#game")
                frame.locator("#btn-daily:not([disabled])").wait_for()
                return frame

            def cmi(page):
                return page.evaluate("(k) => JSON.parse(localStorage.getItem(k) || '{}')", SAVE_KEY)

            def record(page):
                return json.loads(cmi(page).get("cmi.suspend_data") or "{}")

            def secret(page, lang):
                return unhide(record(page)["_save"]["w"]["free|" + lang]["w"])

            def type_word(frame, word):
                for ch in word:
                    frame.locator(".key[data-key='%s']" % ch).click()
                frame.locator(".key[data-key='Enter']").click()

            def revealed(page, frame, row):
                cell = frame.locator(".row").nth(row).locator(".cell").last
                expect(cell).to_have_class(__import__("re").compile(r"\b(hit|near|miss)\b"))
                page.wait_for_timeout(400)

            # 1. Today's English word: a wrong guess, a made-up word, then the answer
            page = new_page()
            frame = open_game(page)
            assert frame.locator("#logo").get_attribute("aria-label") == "Sparkle"
            assert frame.locator("#logo img").evaluate("i => i.naturalWidth") > 0
            # The kit's header: the icon and name, then How to play, About and Options; no Back on the home screen
            assert frame.locator(".eg-header .eg-icon").count() == 1
            assert [b.get_attribute("aria-label") for b in frame.locator(".eg-header .eg-buttons button").all()] == \
                ["How to play", "About", "Options"]
            assert frame.locator(".eg-back").count() == 0
            assert "Edugame Kit" not in frame.locator("body").inner_text(), "that's in About"
            shot(page, "1-home.png")
            # How to play: the rules, with an example tile for each clue colour
            frame.locator(".eg-how-button").click()
            how = frame.locator(".eg-how .eg-card")
            how.wait_for()
            assert how.locator(".legend .t").all_inner_texts() == ["P", "A", "R"]
            # The keys are folded away; opening them shows the K that finishes SPARK
            keys = how.locator("details")
            assert not keys.locator("dl").is_visible()
            keys.locator("summary").click()
            assert keys.locator("dl").is_visible() and keys.locator(".t.hit").inner_text() == "K"
            shot(page, "1-how-to-play.png")
            frame.locator(".eg-keys-close").click()
            frame.locator("#btn-daily").click()
            frame.locator("#play:not([hidden])").wait_for()
            assert frame.locator(".eg-header > .eg-back").inner_text() == "Back"   # Back while a word is played
            assert frame.locator("#mode").inner_text() == "Today's word"
            assert frame.locator("#left").inner_text() == "6 guesses left"
            word = secret(page, "en")
            assert len(word) == 5, word
            assert frame.locator(".krow").first.locator(".key").first.get_attribute("data-key") == "q", "QWERTY in English"
            type_word(frame, wrong_words(word, ["crane", "plumb", "fight"], 1)[0])
            revealed(page, frame, 0)
            type_word(frame, "zzzzz")
            frame.locator("#toast:has-text('word list')").wait_for()
            for _ in range(5):
                frame.locator(".key[data-key='Backspace']").click()
            shot(page, "2-playing.png")
            type_word(frame, word)
            frame.locator("#result:not([hidden])").wait_for(timeout=10000)
            text = frame.locator("#result-points").inner_text()
            assert "+7 points" in text and "7 points in total" in text, text
            shot(page, "3-solved.png")

            # 2. What the learning system keeps: the day's points on the "en" board, a small save, no score
            data = cmi(page)
            rec = record(page)
            assert rec.get("en") == [7, 1], rec
            assert "fr" not in rec, rec
            assert len(data.get("cmi.suspend_data", "")) < 1000, len(data["cmi.suspend_data"])
            assert not data.get("cmi.core.score.raw"), data
            assert data.get("cmi.core.lesson_status") in ("incomplete", "not attempted"), data     # Sparkle never finishes

            # 3. Coming back: today's word is done
            page.click("#reload")
            frame = page.frame_locator("#game")
            frame.locator("#st-points:has-text('7')").wait_for()
            assert frame.locator("#btn-daily").is_disabled()
            assert "7 points" in frame.locator("#daily-text").inner_text()
            assert frame.locator("#st-solved").inner_text() == "1"
            assert frame.locator("#lights i").count() == 1, "one light in the meadow for each word solved"

            # 4. French, chosen in Options: its own word, keyboard, stats and scoreboard
            frame.locator(".eg-options-button").click()
            frame.locator("input[name=eg-language][value=fr]").check()
            frame.locator(".eg-primary").click()
            frame.locator("#btn-daily:has-text('Jouer le mot du jour'):not([disabled])").wait_for()
            assert frame.locator("#st-points").inner_text() == "0", "French has its own points"
            shot(page, "4-home-fr.png")
            frame.locator("#btn-daily").click()
            frame.locator("#play:not([hidden])").wait_for()
            assert frame.locator(".krow").first.locator(".key").first.get_attribute("data-key") == "a", "AZERTY in French"
            mot = secret(page, "fr")
            assert len(mot) == 5 and mot.isalpha(), mot
            # Accented letters typed on a keyboard count as plain ones: "élève" is typed ELEVE.
            guess = wrong_words(mot, ["élève", "forêt", "bâton"], 1)[0]
            # (French keyboards send "é" as the key; Playwright would type it as text, so send the key.)
            for ch in guess:
                frame.locator("body").dispatch_event("keydown", {"key": ch, "bubbles": True})
            frame.locator("body").press("Enter")
            revealed(page, frame, 0)
            type_word(frame, mot)
            frame.locator("#result:not([hidden])").wait_for(timeout=10000)
            text = frame.locator("#result-points").inner_text()
            assert "+7 points aujourd'hui" in text, text
            shown = frame.locator("#result-word b").inner_text()
            assert len(shown) == 5, shown
            shot(page, "5-solved-fr.png")
            rec = record(page)
            assert rec.get("en") == [7, 1] and rec.get("fr") == [7, 1], rec
            assert rec.get("_lang") == "fr", rec

            # 5. Practice doesn't count, on a phone, in French
            frame.locator("#btn-more").click()
            frame.locator("#mode:has-text('Entraînement')").wait_for()
            page.set_viewport_size({"width": 390, "height": 760})
            for ch in "ab":
                frame.locator(".key[data-key='%s']" % ch).click()
            box = frame.locator(".krow").nth(1).bounding_box()
            assert box and box["width"] <= 390, box
            shot(page, "6-phone-practice-fr.png")
            frame.locator(".eg-back").click()
            frame.locator("#home:not([hidden])").wait_for()
            assert frame.locator(".eg-back").count() == 0
            assert frame.locator("#st-points").inner_text() == "7"

            # 6. On a phone, opened on its own (as on the website): the kit's header, the grid and the keyboard fit
            # the screen without scrolling, in both themes; nothing is wider than the screen at any text size; Back
            # goes home, where Download and the footer are
            for scheme in ("light", "dark"):
                for size in ("normal", "larger", "largest"):
                    phone = new_page(390, 760, color_scheme=scheme, is_mobile=True, has_touch=True)   # a touch screen: pointer coarse
                    phone.add_init_script("localStorage.setItem('edugame:org.togetherings.sparkle:text-size', '%s')" % size)
                    phone.goto(base + "game/")
                    phone.locator("#btn-practice:not([disabled])").click()
                    phone.locator("#play:not([hidden])").wait_for()
                    # A phone's own keyboard stays closed: the typing field doesn't take the keyboard on a touch screen
                    assert phone.evaluate("document.activeElement.id") != "typing"
                    last = phone.locator(".krow").last.bounding_box()
                    if size == "normal":
                        header = phone.locator(".eg-header").bounding_box()
                        parts = phone.evaluate("() => [...document.querySelector('.eg-header').children].map("
                                               "e => [e.className, Math.round(e.getBoundingClientRect().width), "
                                               "Math.round(e.getBoundingClientRect().top)])")
                        assert header["height"] < 72, ("the header wraps", scheme, header, parts)   # one line, Back and all
                        assert last["y"] + last["height"] <= 760, (scheme, size, last)
                    assert phone.evaluate("document.documentElement.scrollWidth") <= 390, (scheme, size)
                    shot(phone, "8-phone-%s-%s.png" % (scheme, size))
                    phone.locator(".eg-back").click()
                    phone.locator("#home:not([hidden])").wait_for()
                    if size == "normal":
                        shot(phone, "8-phone-home-%s.png" % scheme)
                    phone.close()

            # 7. The keyboard and screen readers (#22): typing goes to a real text field, the on-screen keys say their
            # clues, the keyboard is one Tab stop with the arrows moving between keys, Enter on a key types it, and
            # the ending is read out once, after the last guess's clues
            page = new_page()
            frame = open_game(page)
            frame.locator(".eg-how-button").click()
            how = frame.locator(".eg-how .eg-card")
            how.wait_for()
            how.locator("summary").click()
            for words in ("Type a letter", "Check your guess", "Move around the on-screen keyboard",
                          "Press the on-screen key you're on"):
                assert words in how.inner_text(), words
            frame.locator(".eg-keys-close").click()
            frame.locator("#btn-daily").click()
            frame.locator("#play:not([hidden])").wait_for()
            assert frame.locator(":focus").get_attribute("id") == "typing", "the keyboard goes to the typing field"
            assert frame.locator("#typing").get_attribute("aria-label") == "Type your guess"
            assert frame.locator("#spoken").count() == 0
            # ? and / open How to play from the typing field, type nothing, and Escape gives the keyboard back to it
            for key in ("?", "/"):
                page.keyboard.press(key)
                how.wait_for()
                assert frame.locator(":focus").get_attribute("id") != "typing"
                page.keyboard.press("Escape")
                how.wait_for(state="hidden")
                assert frame.locator(":focus").get_attribute("id") == "typing", key
                assert frame.locator("#typing").input_value() == "", key
            word = secret(page, "en")
            wrong = wrong_words(word, ["crane", "plumb", "fight"], 1)[0]
            page.keyboard.type(wrong[:4])
            page.keyboard.insert_text("\u00e9")                     # an accented letter counts as the plain one
            assert frame.locator("#typing").input_value() == wrong[:4] + "e"
            assert "".join(frame.locator(".row").first.locator(".cell").all_inner_texts()).lower() == wrong[:4] + "e"
            page.keyboard.press("Backspace")
            page.keyboard.type(wrong[4])
            assert "".join(frame.locator(".row").first.locator(".cell").all_inner_texts()).lower() == wrong, \
                "each letter typed once"
            page.keyboard.press("Enter")
            revealed(page, frame, 0)
            spoken = frame.locator(".eg-say[aria-live=polite]")
            expect(spoken).to_contain_text(wrong.upper() + ":")
            # The keys say their clues; a letter not guessed is just the letter
            clues = {"hit": "right spot", "near": "wrong spot", "miss": "not in the word"}
            for ch in set(wrong):
                key = frame.locator(".key[data-key='%s']" % ch)
                state = [c for c in key.get_attribute("class").split() if c in clues][0]
                assert key.get_attribute("aria-label") == "%s, %s" % (ch.upper(), clues[state]), ch
            untried = [ch for ch in "abcdefghijklmnopqrstuvwxyz" if ch not in wrong + word][0]
            assert frame.locator(".key[data-key='%s']" % untried).get_attribute("aria-label") is None
            # One Tab stop; the arrows move between the keys
            assert frame.locator(".key[tabindex='0']").count() == 1
            page.keyboard.press("Tab")
            assert frame.locator(":focus").get_attribute("data-key") == "q"
            page.keyboard.press("ArrowRight")
            assert frame.locator(":focus").get_attribute("data-key") == "w"
            page.keyboard.press("ArrowDown")
            down = frame.locator(":focus").get_attribute("data-key")
            assert down in ("a", "s", "d"), down
            page.keyboard.press("ArrowUp")
            assert frame.locator(":focus").get_attribute("data-key") in ("q", "w", "e")
            for _ in range(3):
                if frame.locator(":focus").get_attribute("data-key") == "e":
                    break
                page.keyboard.press("ArrowRight")
            assert frame.locator(":focus").get_attribute("data-key") == "e"
            assert frame.locator(".key[tabindex='0']").get_attribute("data-key") == "e"
            # Enter on a focused letter types it, and the keyboard stays on the key; so does Space
            page.keyboard.press("Enter")
            page.keyboard.press(" ")
            assert frame.locator(":focus").get_attribute("data-key") == "e", "the keyboard stays on the key"
            assert "".join(frame.locator(".row").nth(1).locator(".cell").all_inner_texts()).lower() == "ee"
            assert frame.locator("#typing").input_value() == "ee"
            shot(page, "9-keyboard-focus.png")
            page.keyboard.press("Backspace")
            page.keyboard.press("Backspace")
            # The answer, typed in the field: the ending is read after the clues, once
            frame.locator("#typing").focus()
            page.keyboard.type(word)
            page.keyboard.press("Enter")
            frame.locator("#result:not([hidden])").wait_for(timeout=10000)
            expect(spoken).to_contain_text("The word was")
            said = spoken.inner_text()
            assert said.index(word.upper() + ":") < said.index("The word was"), said
            assert said.count("The word was") == 1 and said.count("today") == 1, said
            assert frame.locator("#result-title").inner_text() in said, said
            page.close()
            browser.close()
    finally:
        proc.kill()

    if errors:
        print("Errors:\n  " + "\n  ".join(errors))
        sys.exit(1)
    print("All passed")


if __name__ == "__main__":
    main()
