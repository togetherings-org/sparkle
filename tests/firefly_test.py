#!/usr/bin/env python3
"""The firefly's flight, on the kit's screens page (game/tests/screens.js): a new face doesn't start it again, it stands still when the
guesses run out, and "less motion" stops it. How each screen fits is checked by `edugame screens game --check`.

    python3 tests/firefly_test.py        needs Edugame Kit 0.11.3 or later, and Playwright for Python
"""
import os
import shutil
import sys
import tempfile

from edugame import project, screens
from playwright.sync_api import sync_playwright

GAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "game")
CLOCK = "() => { const a = document.querySelector('.before .bob').getAnimations()[0]; return a ? a.currentTime : null; }"
FACE = "document.getElementById('mascot').src"


def main():
    folder, problems = tempfile.mkdtemp(prefix="sparkle-firefly-"), []
    screens.make(project.load(GAME), folder)
    server, base = screens.serve(folder)

    def show(browser, screen, **kw):
        page = browser.new_page(**kw)
        page.goto(screens.address(base, "game", screen=screen))
        page.locator("html[data-screen=%s]" % screen).wait_for()
        return page
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = show(browser, "play")
            page.wait_for_timeout(400)
            before, face = page.evaluate(CLOCK), page.evaluate(FACE)
            page.keyboard.press("x")
            page.keyboard.press("Enter")
            page.locator(".row.shake").wait_for()
            if page.evaluate(FACE) == face:
                problems.append("the firefly's face didn't change for a word that isn't in the list")
            if not before or page.evaluate(CLOCK) < before:
                problems.append("a new face starts the firefly's flight again")
            if show(browser, "lost").evaluate(CLOCK) is not None:
                problems.append("the firefly moves when the guesses have run out")
            if show(browser, "play", reduced_motion="reduce").evaluate(CLOCK) is not None:
                problems.append("the firefly moves when the device asks for less motion")
            browser.close()
    finally:
        server.shutdown()
        shutil.rmtree(folder, ignore_errors=True)
    if problems:
        sys.exit("Problems:\n  " + "\n  ".join(problems))
    print("The firefly flies as it should")


if __name__ == "__main__":
    main()
