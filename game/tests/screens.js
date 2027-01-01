/* Sparkle's screens, for the kit's screens page (Edugame Kit's docs/SCREENS.md). Never in the game's zip. */
(function () {
  "use strict";
  // Each screen of a word: the guesses made before, then what's typed, and whether it's checked. (SPARK's clues for SPEAK are the logo's.)
  var WORDS = {
    en: { word: "speak", play: ["crane slept", "spar"], wrong: ["crane slept", "spaek", 1], solved: ["crane slept spark", "speak", 1],
      quick: ["spark", "speak", 1], lost: ["crane slept spark speck spear", "sneak", 1] },
    fr: { word: "perle", play: ["salon porte", "merl"], wrong: ["salon porte", "paerl", 1], solved: ["salon porte merle", "perle", 1],
      quick: ["merle", "perle", 1], lost: ["salon porte merle pelle parle", "larme", 1] }
  };
  // 19 days played, 18 of them solved: the guesses each needed (0: not solved)
  var DAYS = [4, 3, 5, 4, 0, 4, 3, 4, 6, 5, 4, 3, 4, 2, 5, 4, 3, 4, 5];

  function save(scene) {
    return function (context) {
      var L = window.SparkleLogic, out = L.emptySave(), key = L.placeKey("free", context.language), today = new Date();
      DAYS.forEach(function (n, i) {
        var d = new Date(today.getFullYear(), today.getMonth(), today.getDate() - (DAYS.length - i));
        L.addResult(out, key, L.dateKey(d), n > 0, n || 6, L.points(n > 0, n || 6, 6));
      });
      var words = WORDS[context.language];
      if (scene) out.w[key] = { t: L.dateKey(today), w: L.hide(words.word), n: 6, g: words[scene][0].split(" "), r: "", p: 0 };
      return out;
    };
  }
  function steps(scene, end) {
    return function (context) {
      var parts = WORDS[context.language][scene];
      var keys = parts[1].split("").concat(parts[2] ? ["Enter"] : []);
      return ["#btn-daily"].concat(keys.map(function (k) { return ".key[data-key='" + k + "']"; }), end ? [{ wait: end }] : []);
    };
  }
  function word(id, name, end) { EduGameScreens.add(id, { name: name, save: save(id), steps: steps(id, end), fits: true }); }

  EduGameScreens.add("home", { name: "Home", save: save() });
  EduGameScreens.add("start", { name: "New player" });
  EduGameScreens.add("scoreboard", { name: "Scoreboard", save: save(), setup: function () {
    var rows = [["Amina", 112], ["Sample player", 91, 1], ["Ben", 87], ["Fatu", 64], ["Mohamed", 40]];
    EduGame.scoreboard = function (o) {
      return Promise.resolve({ board: o && o.board, rows: rows.map(function (r, i) {
        return { rank: i + 1, name: r[0], me: !!r[2], values: { score: r[1] } };
      }) });
    };
  } });
  word("play", "Playing");
  word("wrong", "Not a word", ".row.shake");
  word("solved", "Solved", "#result");
  word("quick", "Solved in 2", "#result");
  word("lost", "Out of guesses", "#result");
})();
