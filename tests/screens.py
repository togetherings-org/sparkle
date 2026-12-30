#!/usr/bin/env python3
"""Sparkle's screens, each one button away: home, a word in progress, solved, out of guesses, How to play, and so on, in both
themes, both languages, and several sizes. For looking at a change, and for trying it on a phone.

    python3 tests/screens.py                    opens it in your browser (Ctrl+C to stop)
    python3 tests/screens.py --out DIR          puts it in a folder instead, to publish or share
    python3 tests/screens.py --check            opens every screen at every size, and fails if one doesn't fit or has an error
    python3 tests/screens.py --check --screenshots DIR      and keeps a picture of each

It needs Edugame Kit, and --check needs Playwright for Python too. It builds the game, and adds tests/screens/screens.js to that copy only:
the game itself has nothing for testing in it. Nothing you do there is saved.
"""
import argparse
import functools
import glob
import http.server
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import webbrowser
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "screens")
SIZES = {"computer": (1280, 720), "laptop": (1366, 620), "phone": (390, 780), "small": (360, 560), "side": (740, 360),
         "tablet": (768, 1024)}
HOME = ("home", "new", "scoreboard", "help", "about")       # these may scroll up and down
PLAY = ("play", "wrong", "solved", "quick", "lost")         # these must fit the screen


def make(folder):
    """The test page in `folder`, with the built game in folder/game."""
    build = tempfile.mkdtemp(prefix="sparkle-screens-")
    subprocess.run([sys.executable, "-m", "edugame", "build", os.path.join(HERE, "..", "game"), "-o", build], check=True,
                   stdout=subprocess.DEVNULL)
    game = os.path.join(folder, "game")
    shutil.rmtree(game, ignore_errors=True)
    with zipfile.ZipFile(glob.glob(os.path.join(build, "*.zip"))[0]) as z:
        z.extractall(game)
    shutil.rmtree(build)
    shutil.copy(os.path.join(PAGE, "index.html"), folder)
    shutil.copy(os.path.join(PAGE, "screens.js"), game)
    index = os.path.join(game, "index.html")
    with open(index, encoding="utf-8") as f:
        html = f.read()
    here = '<script src="game.js"></script>'
    assert html.count(here) == 1, "game/index.html has changed: screens.js goes just before game.js"
    with open(index, "w", encoding="utf-8") as f:
        f.write(html.replace(here, '<script src="screens.js"></script>\n  ' + here))


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def serve(folder, port):
    server = http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(Quiet, directory=folder))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return "http://127.0.0.1:%d/" % server.server_port


def check(base, shots):
    from playwright.sync_api import sync_playwright

    problems, seen = [], 0
    if shots:
        os.makedirs(shots, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for size, (width, height) in SIZES.items():
            page = browser.new_page(viewport={"width": width, "height": height}, reduced_motion="reduce")
            what = [""]
            page.on("pageerror", lambda e: problems.append("%s: %s" % (what[0], e)))
            for theme in ("light", "dark"):
                for lang in ("en", "fr"):
                    for show in HOME + PLAY:
                        what[0] = "%s-%s-%s-%s" % (show, size, theme, lang)
                        page.goto("about:blank")
                        page.goto(base + "game/index.html#show=%s&theme=%s&lang=%s" % (show, theme, lang))
                        page.locator("html[data-shown=%s]" % show).wait_for(timeout=15000)
                        page.wait_for_timeout(60)
                        wide, tall = page.evaluate("""() => [document.documentElement.scrollWidth - innerWidth,
                                                              document.documentElement.scrollHeight - innerHeight]""")
                        if wide > 0:
                            problems.append("%s is %d pixels too wide" % (what[0], wide))
                        if tall > 0 and show in PLAY:
                            problems.append("%s is %d pixels too tall" % (what[0], tall))
                        seen += 1
                        if shots:
                            page.screenshot(path=os.path.join(shots, what[0] + ".png"))
            page.close()
        # The firefly: a new face doesn't start its flight again, it stands still when the guesses run out, and "less motion" stops it
        page = browser.new_page(viewport={"width": 1280, "height": 720})
        clock = "() => { const a = document.querySelector('.before .bob').getAnimations()[0]; return a ? a.currentTime : null; }"
        page.goto(base + "game/index.html#show=play")
        page.locator("html[data-shown=play]").wait_for()
        page.wait_for_timeout(400)
        before, face = page.evaluate(clock), page.evaluate("document.getElementById('mascot').src")
        page.keyboard.press("x")
        page.keyboard.press("Enter")
        page.locator(".row.shake").wait_for()
        if page.evaluate("document.getElementById('mascot').src") == face:
            problems.append("the firefly's face didn't change for a word that isn't in the list")
        if not before or page.evaluate(clock) < before:
            problems.append("a new face starts the firefly's flight again")
        page.goto("about:blank")
        page.goto(base + "game/index.html#show=lost")
        page.locator("html[data-shown=lost]").wait_for(timeout=15000)
        if page.evaluate(clock) is not None:
            problems.append("the firefly moves when the guesses have run out")
        page.close()
        page = browser.new_page(reduced_motion="reduce")
        page.goto(base + "game/index.html#show=play")
        page.locator("html[data-shown=play]").wait_for()
        if page.evaluate(clock) is not None:
            problems.append("the firefly moves when the device asks for less motion")
        browser.close()
    if problems:
        sys.exit("Problems:\n  " + "\n  ".join(problems))
    print("All %d screens fit" % seen)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", help="put the page in this folder, and stop")
    parser.add_argument("--check", action="store_true", help="open every screen, and fail if one doesn't fit")
    parser.add_argument("--screenshots", help="with --check: a folder for a picture of each screen")
    parser.add_argument("--port", type=int, default=0)
    args = parser.parse_args()
    folder = args.out or tempfile.mkdtemp(prefix="sparkle-screens-")
    os.makedirs(folder, exist_ok=True)
    make(folder)
    if args.out:
        print("Made %s" % os.path.join(folder, "index.html"))
        return
    base = serve(folder, args.port)
    try:
        if args.check:
            check(base, args.screenshots)
        else:
            print("Sparkle's screens: %s  (Ctrl+C to stop)" % base)
            webbrowser.open(base)
            threading.Event().wait()
    except KeyboardInterrupt:
        pass
    finally:
        shutil.rmtree(folder, ignore_errors=True)


if __name__ == "__main__":
    main()
