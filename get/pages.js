/* KAIWA SUITE: shared script of the index pages, get/*.html and the head of 1-start/first-contact*.html.
   No library, no call to the GitHub API. The only data it reads are the own files release/manifest.json
   (written when a release is made, see release/README.md) and release/sets.json.
   Each page is in one language, <html lang> says which one. */
(function () {
  "use strict";
  var REPO = "https://github.com/mentalpinG-Ops/KAIWA-SUITE";
  var root = document.documentElement;
  var base = root.getAttribute("data-base") || "";
  var TEXTS = {
    en: {
      button: "Download ZIP",
      comma: ".",
      files: function (n) { return n + " files"; },
      none: function (v) { return v ? "This file is not in release " + v + " yet." : "This file is not in a release yet."; },
      stamp: function (m) { return m ? "release " + m.version + " · commit " + m.commit : "release not published yet"; },
      any: "any",
      levels: ["No setup: chat and attach", "Configured assistant", "Files and registers", "Scripts and tests"]
    },
    pl: {
      button: "Pobierz ZIP",
      comma: ",",
      files: function (n) { return "liczba plików: " + n; },
      none: function (v) { return v ? "Tego pliku nie ma jeszcze w wydaniu " + v + "." : "Tego pliku nie ma jeszcze w żadnym wydaniu."; },
      stamp: function (m) { return m ? "wydanie " + m.version + " · commit " + m.commit : "wydanie jeszcze nieopublikowane"; },
      any: "każdy",
      levels: ["Bez konfiguracji: rozmowa w czacie", "Stały moduł: agent, Skill, Gem, projekt", "Pliki i rejestry", "Skrypty i testy"]
    },
    de: {
      button: "ZIP herunterladen",
      comma: ",",
      files: function (n) { return n + " Dateien"; },
      none: function (v) { return v ? "Diese Datei ist noch nicht im Release " + v + "." : "Diese Datei ist noch in keinem Release."; },
      stamp: function (m) { return m ? "Release " + m.version + " · Commit " + m.commit : "Release noch nicht veröffentlicht"; },
      any: "beliebig",
      levels: ["Ohne Einrichtung: chatten und anhängen", "Eingerichteter Assistent: Agent, Skill, Gem, Projekt", "Dateien und Register", "Skripte und Tests"]
    }
  };
  var lang = TEXTS[root.lang] ? root.lang : "en";
  var T = TEXTS[lang];
  var MODES = {
    sw: base + "design/design-system/assets/Logos/kaiwa-icon-dunkel.svg",
    spectrum: base + "design/design-system/assets/Modi/kaiwa-icon-spectrum.svg",
    shift: base + "design/design-system/assets/Modi/kaiwa-icon-shift.svg"
  };
  root.classList.add("js-pages");

  var modeSelect = document.querySelector("select#mode");
  function setMode(m) {
    if (!MODES[m]) m = "sw";
    root.setAttribute("data-mode", m);
    var logo = document.getElementById("logo");
    if (logo) logo.src = MODES[m];
    if (modeSelect) modeSelect.value = m;
    try { localStorage.setItem("kaiwa-mode", m); } catch (e) { /* private window */ }
  }
  var saved = null;
  try { saved = localStorage.getItem("kaiwa-mode"); } catch (e) { /* no storage */ }
  setMode(saved);
  if (modeSelect) modeSelect.addEventListener("change", function () { setMode(modeSelect.value); });

  var langSelect = document.querySelector("select#lang");
  if (langSelect) {
    langSelect.addEventListener("change", function () { window.location.href = langSelect.value; });
    /* after "back" the browser may still show the other language in the list */
    window.addEventListener("pageshow", function () {
      for (var i = 0; i < langSelect.options.length; i++) if (langSelect.options[i].defaultSelected) langSelect.selectedIndex = i;
    });
  }

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text) e.textContent = text;
    return e;
  }
  function size(b) { return b >= 1048576 ? (b / 1048576).toFixed(1).replace(".", T.comma) + " MB" : Math.round(b / 1024) + " KB"; }
  function pick(v) { return v && typeof v === "object" ? v[lang] || v.en || "" : v || ""; }

  var manifestPromise = fetch(base + "release/manifest.json", { cache: "no-cache" })
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (m) { return m && Array.isArray(m.dateien) && m.version ? m : null; })
    .catch(function () { return null; });

  /* Each <div class="dl" data-pkg="copilot"> becomes a download button with size and SHA-256 of the ZIP in the
     language of the page, or one sentence that the file is not in the release yet. */
  manifestPromise.then(function (m) {
    var boxes = document.querySelectorAll(".dl[data-pkg]");
    for (var i = 0; i < boxes.length; i++) {
      var box = boxes[i], pkg = box.getAttribute("data-pkg"), found = null;
      box.textContent = "";
      if (m) {
        var name = "KAIWA-SUITE-" + pkg + "-" + lang + "-" + m.version + ".zip";
        for (var k = 0; k < m.dateien.length; k++) if (m.dateien[k].name === name) found = m.dateien[k];
      }
      if (found) {
        var a = el("a", "btn", box.getAttribute("data-label") || T.button);
        a.href = REPO + "/releases/download/v" + m.version + "/" + found.name;
        box.appendChild(a);
        box.appendChild(el("span", null, found.name + " · " + size(found.bytes) + " · " + T.files(found.dateien)));
        box.appendChild(el("span", "sum", "SHA-256 " + found.sha256));
      } else {
        box.appendChild(el("p", "none", T.none(m && m.version)));
      }
    }
    var stamp = document.getElementById("release-stamp");
    if (stamp) stamp.textContent = T.stamp(m);
  });

  /* index pages: list of the files from release/sets.json, grouped by level */
  var inside = document.getElementById("inside");
  if (inside) {
    fetch(base + "release/sets.json").then(function (r) { return r.ok ? r.json() : null; }).then(function (s) {
      if (!s) return;
      var names = { copilot: "Microsoft 365 Copilot", gemini: "Google Gemini", chatgpt: "ChatGPT", claude: "Claude", any: T.any };
      inside.textContent = "";
      for (var lv = 1; lv <= 4; lv++) {
        inside.appendChild(el("div", "lv", lv + ". " + T.levels[lv - 1]));
        var ul = el("ul", "items");
        s.eintraege.filter(function (e) { return e.l === lv; }).forEach(function (e) {
          var li = document.createElement("li"), a = document.createElement("a"), path = e.p.split("{lang}").join(lang);
          /* guide, registers and Word template: the file of the page language is X.pl.ext or X.de.ext */
          if (e.v_sprache && lang !== "en") path = path.replace(/(\.[^./]+)$/, "." + lang + "$1");
          a.href = REPO + (e.dir ? "/tree/main/" + path.replace(/\/$/, "") : "/blob/main/" + path);
          a.appendChild(el("b", null, names[e.v] + ": "));
          a.appendChild(document.createTextNode(pick(e.t)));
          a.appendChild(el("span", "p", path));
          li.appendChild(a);
          ul.appendChild(li);
        });
        inside.appendChild(ul);
      }
    }).catch(function () { /* the page works without the list */ });
  }
})();
