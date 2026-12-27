/* Shows one of Sparkle's screens, for tests/screens.py. It's added to a copy of the built game, just before game.js: it's never in the
 * game's folder or its zip.
 *
 * It plays the real game from outside: it hands it a sample save and a sample scoreboard, then presses the game's own buttons and
 * keys. Nothing is saved, so opening a screen never changes anyone's progress. The page around it says what to show, in this
 * page's address: #show=play&theme=dark&lang=fr */
(function () {
  "use strict";
  var E = window.EduGame, L = window.SparkleLogic;
  var asked = {};
  location.hash.slice(1).split("&").forEach(function (p) { var kv = p.split("="); asked[kv[0]] = kv[1]; });
  var lang = asked.lang === "fr" ? "fr" : "en";
  var show = asked.show || "home";

  // Each screen of a word: the guesses made before, then what's typed, and whether it's checked. (SPARK's clues for SPEAK
  // are the logo's.)
  var WORD = {
    en: { word: "speak", play: ["crane slept", "spar"], wrong: ["crane slept", "spaek", 1], solved: ["crane slept spark", "speak", 1],
      quick: ["spark", "speak", 1], lost: ["crane slept spark speck spear", "sneak", 1] },
    fr: { word: "perle", play: ["salon porte", "merl"], wrong: ["salon porte", "paerl", 1], solved: ["salon porte merle", "perle", 1],
      quick: ["merle", "perle", 1], lost: ["salon porte merle pelle parle", "larme", 1] }
  }[lang];
  var scene = WORD[show];

  // 19 days played, 18 of them solved: the guesses each needed (0: not solved)
  var DAYS = [4, 3, 5, 4, 0, 4, 3, 4, 6, 5, 4, 3, 4, 2, 5, 4, 3, 4, 5];
  function sampleSave() {
    var save = L.emptySave(), key = L.placeKey("free", lang), today = new Date();
    if (show !== "new") DAYS.forEach(function (n, i) {
      var d = new Date(today.getFullYear(), today.getMonth(), today.getDate() - (DAYS.length - i));
      L.addResult(save, key, L.dateKey(d), n > 0, n || 6, L.points(n > 0, n || 6, 6));
    });
    if (scene) save.w[key] = { t: L.dateKey(today), w: L.hide(WORD.word), n: 6, g: scene[0].split(" "), r: "", p: 0 };
    return save;
  }

  var ready = E.ready.bind(E);
  E.ready = function () {
    return ready().then(function (info) {
      E.setLanguage(lang);
      var sample = {};
      for (var k in info) sample[k] = info[k];
      sample.save = sampleSave();
      sample.language = lang;
      return sample;
    });
  };
  E.save = E.move = E.abandon = E.start = E.finish = function () { return Promise.resolve({}); };
  E.scoreboard = function (o) {
    var rows = [["Amina", 112], ["Sample player", 91, 1], ["Ben", 87], ["Fatu", 64], ["Mohamed", 40]];
    return Promise.resolve(show !== "scoreboard" ? null : { board: o && o.board, rows: rows.map(function (r, i) {
      return { rank: i + 1, name: r[0], me: !!r[2], values: { score: r[1] } };
    }) });
  };

  function press(key) { document.querySelector(".key[data-key='" + key + "']").click(); }
  function when(test, then) { var t = setInterval(function () { if (test()) { clearInterval(t); then(); } }, 40); }
  function done() { document.documentElement.dataset.shown = show; }   // screens.py --check waits for this

  document.addEventListener("DOMContentLoaded", function () {
    if (asked.theme) document.documentElement.dataset.theme = asked.theme === "dark" ? "dark" : "light";
    var button = document.getElementById("btn-daily");
    when(function () { return !button.disabled && E.language() === lang; }, function () {
      if (asked.theme) document.documentElement.dataset.theme = asked.theme === "dark" ? "dark" : "light";
      if (show === "help" || show === "about") { document.querySelector(show === "help" ? ".eg-how-button" : ".eg-about-button").click(); return done(); }
      if (!scene) return done();
      button.click();
      when(function () { return document.querySelector(".key"); }, function () {
        scene[1].split("").forEach(press);
        if (!scene[2]) return done();
        press("Enter");
        when(function () { return show === "wrong" ? document.querySelector(".row.shake") : !document.getElementById("result").hidden; }, done);
      });
    });
  });
  window.addEventListener("hashchange", function () { location.reload(); });
})();
