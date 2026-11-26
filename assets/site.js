(function () {
  "use strict";
  var doc = document.documentElement, body = document.body;
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var fine = matchMedia("(hover: hover) and (pointer: fine)").matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var clamp = function (v, a, b) { return Math.min(b, Math.max(a, v)); };
  var pad = function (n) { return (n < 10 ? "0" : "") + n; };
  var store = {
    get: function (k) { try { return sessionStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { sessionStorage.setItem(k, v); } catch (e) {} }
  };

  /* ---------- Intro (home, once per visit) ---------- */
  var intro = $(".intro");
  if (intro && doc.classList.contains("intro-on")) {
    var endIntro = function () { intro.classList.add("done"); };
    intro.addEventListener("click", endIntro);
    addEventListener("keydown", function k(e) { if (e.key === "Escape" || e.key === "Enter") { endIntro(); removeEventListener("keydown", k); } });
    setTimeout(endIntro, 4000);
  }

  /* ---------- Button label roll ---------- */
  $$(".btn .lbl, .link-roll .lbl").forEach(function (l) {
    var t = l.textContent; l.textContent = "";
    var r = document.createElement("span"); r.className = "roll";
    r.innerHTML = "<span></span><span aria-hidden=\"true\"></span>";
    r.children[0].textContent = t; r.children[1].textContent = t;
    l.appendChild(r);
  });

  /* ---------- Smooth scroll ---------- */
  var lenis = null;
  if (!reduce && window.Lenis) {
    try {
      lenis = new window.Lenis({ duration: 1.15, easing: function (t) { return Math.min(1, 1.001 - Math.pow(2, -10 * t)); }, smoothWheel: true });
      var raf = function (t) { lenis.raf(t); requestAnimationFrame(raf); };
      requestAnimationFrame(raf);
    } catch (e) { lenis = null; }
  }
  var scrollToY = function (y) { if (lenis) lenis.scrollTo(y); else scrollTo({ top: y, behavior: reduce ? "auto" : "smooth" }); };
  $$('a[href^="#"]').forEach(function (a) {
    a.addEventListener("click", function (e) {
      var id = a.getAttribute("href").slice(1); if (!id) return;
      var t = document.getElementById(id); if (!t) return;
      e.preventDefault(); closeMenu();
      scrollToY(t.getBoundingClientRect().top + scrollY - 70);
    });
  });

  /* ---------- Menu ---------- */
  var menuBtn = $(".menu-btn");
  function closeMenu() { body.classList.remove("menu-open"); if (menuBtn) menuBtn.setAttribute("aria-expanded", "false"); if (lenis) lenis.start(); }
  if (menuBtn) {
    menuBtn.addEventListener("click", function () {
      var open = !body.classList.contains("menu-open");
      body.classList.toggle("menu-open", open); menuBtn.setAttribute("aria-expanded", String(open));
      if (lenis) { open ? lenis.stop() : lenis.start(); }
    });
    addEventListener("keydown", function (e) { if (e.key === "Escape") closeMenu(); });
  }

  /* ---------- Page transitions ---------- */
  var curtain = $(".curtain");
  $$("a[href]").forEach(function (a) {
    var href = a.getAttribute("href");
    if (!href || href.charAt(0) === "#" || a.target === "_blank" || /^(mailto|tel|https?):/i.test(href)) return;
    a.addEventListener("click", function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
      if (reduce || !curtain) return;
      e.preventDefault(); closeMenu();
      store.set("cc-nav", "1");
      curtain.classList.add("cover");
      setTimeout(function () { location.href = a.href; }, 620);
    });
  });
  addEventListener("pageshow", function (e) { if (e.persisted && curtain) curtain.classList.remove("cover"); });

  /* ---------- Cursor, hover preview, spotlight, magnetic ---------- */
  var mx = innerWidth / 2, my = innerHeight / 2;
  if (fine && !reduce) {
    var ring = document.createElement("div"); ring.className = "cursor"; ring.innerHTML = "<span></span>";
    var dot = document.createElement("div"); dot.className = "cursor-dot";
    body.appendChild(ring); body.appendChild(dot);
    var rx = mx, ry = my, label = ring.firstChild;
    addEventListener("pointermove", function (e) {
      mx = e.clientX; my = e.clientY;
      ring.classList.add("on"); dot.classList.add("on");
      dot.style.transform = "translate3d(" + mx + "px," + my + "px,0)";
    }, { passive: true });
    document.addEventListener("pointerleave", function () { ring.classList.remove("on"); dot.classList.remove("on"); });
    document.addEventListener("pointerover", function (e) {
      var c = e.target.closest("[data-cursor]");
      if (c) { ring.className = "cursor on label"; label.textContent = c.getAttribute("data-cursor"); return; }
      var l = e.target.closest("a, button, summary, label, input[type=range]");
      ring.className = "cursor on" + (l ? " link" : "");
    });
    (function loop() {
      rx += (mx - rx) * .18; ry += (my - ry) * .18;
      ring.style.transform = "translate3d(" + rx.toFixed(1) + "px," + ry.toFixed(1) + "px,0)";
      requestAnimationFrame(loop);
    })();

    var prevEls = $$("[data-preview]");
    if (prevEls.length) {
      var hp = document.createElement("div"); hp.className = "hover-preview"; hp.setAttribute("aria-hidden", "true");
      var hpImg = new Image(); hpImg.alt = ""; hp.appendChild(hpImg); body.appendChild(hp);
      var px = mx, py = my;
      prevEls.forEach(function (el) {
        el.addEventListener("pointerenter", function () { hpImg.src = el.getAttribute("data-preview"); hp.classList.add("on"); });
        el.addEventListener("pointerleave", function () { hp.classList.remove("on"); });
      });
      (function ploop() {
        px += (mx + 170 - px) * .12; py += (my - py) * .12;
        hp.style.left = px.toFixed(1) + "px"; hp.style.top = py.toFixed(1) + "px";
        requestAnimationFrame(ploop);
      })();
    }

    $$(".spot, .foot-mark, .project-visual").forEach(function (el) {
      el.addEventListener("pointermove", function (e) {
        var r = el.getBoundingClientRect();
        el.style.setProperty("--mx", (e.clientX - r.left) + "px");
        el.style.setProperty("--my", (e.clientY - r.top) + "px");
        el.style.setProperty("--ox", ((e.clientX - r.left) / r.width - .5).toFixed(3));
        el.style.setProperty("--oy", ((e.clientY - r.top) / r.height - .5).toFixed(3));
      });
    });

    $$(".magnetic").forEach(function (el) {
      el.style.transition = "transform .7s cubic-bezier(.16,1,.3,1)";
      el.addEventListener("pointermove", function (e) {
        var r = el.getBoundingClientRect();
        var x = (e.clientX - r.left - r.width / 2) * .28, y = (e.clientY - r.top - r.height / 2) * .38;
        el.style.transform = "translate3d(" + x.toFixed(1) + "px," + y.toFixed(1) + "px,0)";
      });
      el.addEventListener("pointerleave", function () { el.style.transform = ""; });
    });
  }

  /* ---------- Scroll-lit paragraph ---------- */
  var lit = $$(".big-text");
  lit.forEach(function (el) {
    var words = el.textContent.trim().split(/\s+/);
    el.innerHTML = words.map(function (w) { return '<span class="w">' + w.replace(/&/g, "&amp;").replace(/</g, "&lt;") + "</span>"; }).join(" ");
  });

  /* ---------- Reveals, counters ---------- */
  function countUp(el) {
    var target = +el.getAttribute("data-count"), t0 = performance.now(), suffix = el.getAttribute("data-suffix") || "";
    (function tick(now) {
      var t = reduce ? 1 : Math.min(1, (now - t0) / 1400);
      el.firstChild.nodeValue = String(Math.round(target * (1 - Math.pow(1 - t, 4))));
      if (t < 1) requestAnimationFrame(tick);
    })(t0);
  }
  var onVisible = [];
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        var el = e.target; io.unobserve(el);
        el.classList.add("in");
        if (el.hasAttribute("data-count")) countUp(el);
        onVisible.forEach(function (h) { if (h.el === el) h.fn(); });
      });
    }, { threshold: .12, rootMargin: "0px 0px -6% 0px" });
    $$(".rv, [data-count], [data-watch]").forEach(function (el) { io.observe(el); });
  } else {
    $$(".rv").forEach(function (el) { el.classList.add("in"); });
  }
  function whenVisible(el, fn) {
    if (!el) return;
    if ("IntersectionObserver" in window) { el.setAttribute("data-watch", ""); onVisible.push({ el: el, fn: fn }); io.observe(el); } else fn();
  }

  /* ---------- Data: PREVIS sample ---------- */
  var SHOTS = [
    ["2A", "24mm", "Wide establishing", "Leela sits upright on the cot, eyes closed, as villagers crowd the room.", "p09-00"],
    ["2B", "35mm", "Slow track", "The Priest enters with his Assistant; the villagers part to let him through.", "p09-01"],
    ["2C", "50mm", "Over the shoulder", "Over the Priest's shoulder, Leela sits blank and still.", "p09-02"],
    ["2D", "75mm", "Static MCU", "The Priest studies her. His confidence hides a growing fear.", "p09-03"],
    ["2E", "40mm", "Gentle follow", "He sets down the brass puja plate and the ritual vessels.", "p09-04"],
    ["2F", "85mm", "Ritual inserts", "Holy water, lamp flame, incense, and Leela's unmoving feet.", "p09-05"],
    ["2G", "50mm", "Slow push-in", "The invocation begins. Smoke gathers around him.", "p10-00"],
    ["2H", "35mm", "Subtle handheld", "The Assistant starts the udukkai; the chanting builds.", "p10-01"],
    ["2I", "75mm", "Slow push", "Eyes closed, the Priest calls out as the sound peaks.", "p10-02"],
    ["2J", "28mm", "Locked camera", "VFX master: every vessel shoots upward, hangs in the air, then crashes.", "p10-03"],
    ["2K", "35mm", "Static reaction", "Absolute silence. Terrified faces turn toward Leela.", "p10-04"],
    ["2L", "65–85mm", "Very slow push-in", "Through the scattered vessels, Leela remains unchanged.", "p10-05"],
    ["2N", "24–35mm", "Slow follow", "Night. The Priest walks alone to the wrapped idol on the riverbed.", "p11-00"],
    ["2O", "50mm", "Slow push-in", "He kneels before the idol. The prayer goes unanswered.", "p11-01"]
  ];
  var esc = function (s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;"); };

  var track = $("#reelTrack");
  if (track) {
    track.innerHTML = SHOTS.map(function (s) {
      return '<figure class="frame"><div class="shot" data-cursor="Shot ' + s[0] + '"><img loading="lazy" src="/assets/previs/still-' + s[4] + '.jpg" alt="Storyboard shot ' + s[0] + ": " + esc(s[3]) + '">' +
        '<span class="id">' + s[0] + '</span><span class="lens">' + s[1] + '</span></div><figcaption><b>' + esc(s[2]) + "</b>" + esc(s[3]) + "</figcaption></figure>";
    }).join("");
  }
  var shotTable = $("#shotTable");
  if (shotTable) {
    shotTable.innerHTML = '<div class="tr th"><span>Shot</span><span>Lens</span><span>Camera</span><span>Action</span></div>' + SHOTS.map(function (s) {
      return '<div class="tr" data-preview="/assets/previs/still-' + s[4] + '.jpg"><span class="id">' + s[0] + '</span><span class="mono">' + s[1] + '</span><span class="mono">' + esc(s[2]) + "</span><span>" + esc(s[3]) + (s[0] === "2J" ? '<span class="vfx">VFX</span>' : "") + "</span></div>";
    }).join("");
    if (fine && !reduce) { /* re-bind hover preview for rows created after load */
      var hp2 = $(".hover-preview");
      if (!hp2) { hp2 = document.createElement("div"); hp2.className = "hover-preview"; hp2.innerHTML = '<img alt="">'; body.appendChild(hp2);
        var qx = mx, qy = my; (function q() { qx += (mx + 170 - qx) * .12; qy += (my - qy) * .12; hp2.style.left = qx + "px"; hp2.style.top = qy + "px"; requestAnimationFrame(q); })(); }
      $$(".tr[data-preview]", shotTable).forEach(function (el) {
        el.addEventListener("pointerenter", function () { hp2.firstChild.src = el.getAttribute("data-preview"); hp2.classList.add("on"); });
        el.addEventListener("pointerleave", function () { hp2.classList.remove("on"); });
      });
    }
  }

  /* ---------- Flipbook ---------- */
  var view = $("#bookView");
  if (view) {
    var PAGES = ["Cover", "Contents", "Executive summary", "Screenplay", "Scene index", "Scene knowledge graph", "Character breakdown",
      "Character lookbook", "Storyboard I", "Storyboard II", "Storyboard III", "Location breakdown", "Location lookbook", "Props and set dressing",
      "Costume and HMU", "Scene beat breakdown", "Shot plan", "Shot continuity I", "Shot continuity II", "Shot continuity III", "Shot continuity IV"];
    var src = function (i) { return "/assets/previs/page-" + pad(i + 1) + ".jpg"; };
    var page = 0, img = $("img", view), prev = $("#prevPage"), next = $("#nextPage");
    var chapterBtns = $$(".chapters button");
    var go = function (i) {
      i = clamp(i, 0, PAGES.length - 1);
      if (i !== page) {
        var dir = i > page ? "out-next" : "out-prev", old = img;
        var fresh = new Image(); fresh.alt = "PREVIS sample book, page " + (i + 1) + ": " + PAGES[i]; fresh.src = src(i);
        fresh.className = dir === "out-next" ? "out-prev" : "out-next";
        view.appendChild(fresh);
        requestAnimationFrame(function () { requestAnimationFrame(function () { fresh.className = ""; old.className = dir; }); });
        setTimeout(function () { if (old.parentNode) old.parentNode.removeChild(old); }, reduce ? 0 : 800);
        img = fresh; page = i;
      }
      $("#pageTitle").textContent = PAGES[page];
      $("#pageCount").textContent = pad(page + 1) + " / " + PAGES.length;
      $(".book-progress").style.setProperty("--bp", ((page + 1) / PAGES.length).toFixed(3));
      prev.disabled = page === 0; next.disabled = page === PAGES.length - 1;
      chapterBtns.forEach(function (b) {
        var from = +b.getAttribute("data-page") - 1, to = +(b.getAttribute("data-to") || b.getAttribute("data-page")) - 1;
        b.setAttribute("aria-current", page >= from && page <= to ? "true" : "false");
      });
    };
    prev.addEventListener("click", function () { go(page - 1); });
    next.addEventListener("click", function () { go(page + 1); });
    chapterBtns.forEach(function (b) { b.addEventListener("click", function () { go(+b.getAttribute("data-page") - 1); }); });
    view.addEventListener("click", function (e) { var r = view.getBoundingClientRect(); go(page + (e.clientX - r.left > r.width / 2 ? 1 : -1)); });
    addEventListener("keydown", function (e) {
      if (e.target.closest("input, textarea")) return;
      var r = view.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return;
      if (e.key === "ArrowRight") { go(page + 1); e.preventDefault(); }
      if (e.key === "ArrowLeft") { go(page - 1); e.preventDefault(); }
    });
    var tx = null;
    view.addEventListener("touchstart", function (e) { tx = e.touches[0].clientX; }, { passive: true });
    view.addEventListener("touchend", function (e) { if (tx === null) return; var dx = e.changedTouches[0].clientX - tx; tx = null; if (Math.abs(dx) > 40) go(page + (dx < 0 ? 1 : -1)); });
    go(0);
  }

  /* ---------- Tabs ---------- */
  /* ---------- PREVIS services filter ---------- */
  (function () {
    var bar = $(".svc-filter"), grid = $("#svcGrid");
    if (!bar || !grid) return;
    var btns = $$("button", bar), ink = $(".ink", bar), cards = $$(".svc[data-group]", grid);
    var place = function (b) { if (!ink) return; ink.style.width = b.offsetWidth + "px"; ink.style.transform = "translateX(" + b.offsetLeft + "px)"; };
    var pick = function (b) {
      var f = b.getAttribute("data-f");
      btns.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      grid.classList.toggle("filtering", f !== "all");
      cards.forEach(function (c) { c.classList.toggle("match", f === "all" || c.getAttribute("data-group") === f); });
      place(b);
    };
    btns.forEach(function (b) { b.addEventListener("click", function () { pick(b); }); });
    var on = function () { place($('button[aria-pressed="true"]', bar)); };
    on(); addEventListener("resize", on);
    if (document.fonts) document.fonts.ready.then(on);
  })();

  $$("[data-tabs]").forEach(function (box) {
    var btns = $$(".tabs-nav button", box), ink = $(".tabs-ink", box), panels = $$(".tab-panel", box);
    var moveInk = function (b) { if (!ink) return; ink.style.width = b.offsetWidth + "px"; ink.style.transform = "translateX(" + b.offsetLeft + "px)"; };
    var select = function (i, focus) {
      btns.forEach(function (b, j) { b.setAttribute("aria-selected", String(i === j)); b.tabIndex = i === j ? 0 : -1; });
      panels.forEach(function (p, j) { p.hidden = i !== j; p.classList.toggle("enter", i === j); });
      moveInk(btns[i]); if (focus) btns[i].focus();
    };
    btns.forEach(function (b, i) {
      b.addEventListener("click", function () { select(i); });
      b.addEventListener("keydown", function (e) {
        if (e.key === "ArrowRight") select((i + 1) % btns.length, true);
        if (e.key === "ArrowLeft") select((i - 1 + btns.length) % btns.length, true);
      });
    });
    select(0); addEventListener("resize", function () { moveInk(btns.filter(function (b) { return b.getAttribute("aria-selected") === "true"; })[0]); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { select(btns.findIndex(function (b) { return b.getAttribute("aria-selected") === "true"; })); });
  });

  /* ---------- Film player and frame strip ---------- */
  var video = $("#filmVideo");
  if (video) {
    var stripBtns = $$(".strip button");
    stripBtns.forEach(function (b) {
      b.addEventListener("click", function () { video.currentTime = +b.getAttribute("data-t"); video.play(); });
    });
    video.addEventListener("timeupdate", function () {
      var t = video.currentTime, cur = null;
      stripBtns.forEach(function (b) { if (+b.getAttribute("data-t") <= t + .3) cur = b; });
      stripBtns.forEach(function (b) { b.classList.toggle("on", b === cur); });
    });
  }

  /* ---------- Compare slider ---------- */
  $$(".compare").forEach(function (c) {
    var r = $("input", c); if (!r) return;
    r.addEventListener("input", function () { c.style.setProperty("--cut", r.value + "%"); });
    var auto = true;
    r.addEventListener("pointerdown", function () { auto = false; });
    whenVisible(c, function () {
      if (reduce) return; var t0 = performance.now();
      (function sweep(now) {
        if (!auto) return; var t = Math.min(1, (now - t0) / 2200);
        var v = 50 + Math.sin(t * Math.PI * 2) * 28; c.style.setProperty("--cut", v + "%"); r.value = v;
        if (t < 1) requestAnimationFrame(sweep);
      })(t0);
    });
  });

  /* ---------- Knowledge graph ---------- */
  var graph = $("#graph");
  if (graph) {
    var N = [
      ["leela", "Leela", 50, 50, "c", "Possessed girl at the centre of the ritual. Appears in every interior shot."],
      ["priest", "Priest", 30, 30, "c", "Leads the ritual, then walks alone to the riverbed at night."],
      ["asst", "Assistant", 22, 62, "c", "Plays the udukkai and supports the Priest."],
      ["vill", "Villagers", 74, 26, "c", "Crowd in the room; react in shot 2K."],
      ["room", "Leela's room", 52, 16, "l", "Interior, lamp-lit. Shots 2A to 2L."],
      ["river", "Riverbed", 14, 86, "l", "Exterior, night. Shots 2N and 2O."],
      ["plate", "Brass plate", 70, 70, "p", "Puja plate; lifts in the VFX master 2J."],
      ["vessels", "Ritual vessels", 86, 52, "p", "Shoot upward and crash in 2J."],
      ["udukkai", "Udukkai", 34, 84, "p", "Hand drum; builds the chant in 2H."],
      ["lamp", "Lamp and incense", 82, 82, "p", "Ritual inserts in 2F; smoke in 2G."],
      ["idol", "Wrapped idol", 40, 96, "p", "On the riverbed; the unanswered prayer in 2O."],
      ["cot", "Cot", 64, 40, "p", "Leela sits on it; stays grounded in 2J."]
    ];
    var E = [["leela", "room"], ["leela", "cot"], ["priest", "room"], ["priest", "leela"], ["priest", "plate"], ["priest", "river"], ["priest", "idol"], ["priest", "lamp"], ["asst", "priest"], ["asst", "udukkai"], ["asst", "room"], ["vill", "room"], ["vill", "leela"], ["plate", "vessels"], ["vessels", "room"], ["lamp", "room"], ["idol", "river"], ["cot", "room"]];
    var W = 1000, H = 620, pos = {};
    N.forEach(function (n) { pos[n[0]] = [60 + n[2] / 100 * (W - 120), 40 + n[3] / 100 * (H - 80)]; });
    var svg = '<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="Scene 2 knowledge graph: characters, locations and props, and how they connect">';
    E.forEach(function (e, i) { var a = pos[e[0]], b = pos[e[1]]; svg += '<line data-e="' + i + '" x1="' + a[0] + '" y1="' + a[1] + '" x2="' + b[0] + '" y2="' + b[1] + '"/>'; });
    N.forEach(function (n) {
      var p = pos[n[0]], r = n[4] === "c" ? 10 : n[4] === "l" ? 8 : 6;
      svg += '<g class="node ' + n[4] + '" data-n="' + n[0] + '" tabindex="0"><circle cx="' + p[0] + '" cy="' + p[1] + '" r="' + r + '"/><text x="' + (p[0] + r + 8) + '" y="' + (p[1] + 4) + '">' + n[1] + "</text></g>";
    });
    graph.insertAdjacentHTML("afterbegin", svg + "</svg>");
    var info = $(".graph-info", graph), lines = $$("line", graph), nodes = $$("g.node", graph);
    var focusNode = function (id) {
      var near = {}; near[id] = 1;
      E.forEach(function (e, i) { var hot = e[0] === id || e[1] === id; lines[i].classList.toggle("hot", hot); if (hot) { near[e[0]] = 1; near[e[1]] = 1; } });
      nodes.forEach(function (g) { var k = g.getAttribute("data-n"); g.classList.toggle("hot", k === id); g.classList.toggle("near", k !== id && !!near[k]); g.classList.toggle("dim", !near[k]); });
      var n = N.filter(function (x) { return x[0] === id; })[0]; info.textContent = n[1] + ": " + n[5];
    };
    nodes.forEach(function (g) {
      var id = g.getAttribute("data-n");
      g.addEventListener("pointerenter", function () { focusNode(id); });
      g.addEventListener("focus", function () { focusNode(id); });
      g.addEventListener("click", function () { focusNode(id); });
    });
    focusNode("priest");
  }

  /* ---------- Application counter demo ---------- */
  var counter = $("#appCounter");
  if (counter) {
    var bar = $(".daybar", counter), num = $(".counter-num b", counter), clock = $("#clock"), feed = $(".feed", counter);
    for (var i = 0; i < 25; i++) bar.appendChild(document.createElement("i"));
    var ROLES = ["Frontend developer · Remote", "Data analyst · Hyderabad", "QA engineer · Bengaluru", "Product designer · Hybrid", "Backend engineer · Pune", "Business analyst · Remote", "Android developer · Chennai", "Support engineer · Hyderabad", "Cloud engineer · Remote", "UI developer · Noida"];
    var BOARDS = ["LinkedIn", "Naukri", "Indeed", "Company site", "Instahyre", "Foundit"];
    whenVisible(counter, function () {
      var n = 0;
      (function step() {
        n = Math.min(100, n + (reduce ? 100 : 1));
        num.textContent = n;
        $$("i", bar).forEach(function (c, j) { c.classList.toggle("on", j < Math.ceil(n / 4)); });
        var mins = Math.round(n / 100 * 540); clock.textContent = pad(9 + Math.floor(mins / 60)) + ":" + pad(mins % 60);
        if (n % 4 === 0 && !reduce) {
          var li = document.createElement("li");
          li.innerHTML = "<span>" + clock.textContent + "</span><span></span><span></span>";
          li.children[1].textContent = ROLES[(n / 4) % ROLES.length]; li.children[2].textContent = BOARDS[(n / 4) % BOARDS.length];
          feed.insertBefore(li, feed.firstChild); if (feed.children.length > 6) feed.removeChild(feed.lastChild);
        }
        if (n < 100) setTimeout(step, 70);
      })();
    });
  }

  /* ---------- Contact form → email ---------- */
  var form = $("#contactForm");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var f = new FormData(form), type = f.get("type") || "General";
      var bodyText = "Name: " + (f.get("name") || "") + "\nEmail: " + (f.get("email") || "") + "\nCompany: " + (f.get("company") || "") + "\n\n" + (f.get("message") || "");
      location.href = "mailto:support@cclabs.space?subject=" + encodeURIComponent("Enquiry: " + type) + "&body=" + encodeURIComponent(bodyText);
      $(".form-note", form).textContent = "Your email app should open with the message ready. If it does not, write to support@cclabs.space.";
    });
  }

  /* ---------- Hero video: pause off-screen ---------- */
  $$("video[data-bg]").forEach(function (v) {
    if (reduce) { v.removeAttribute("autoplay"); v.pause(); return; }
    if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else v.pause(); }); }).observe(v);
  });

  /* ---------- Scroll-driven state ---------- */
  var nav = $(".nav"), hero = $(".hero"), pmedia = $(".phero-media"), film = $(".film");
  var pipeline = $("#pipeline"), steps = $$("#pipeSteps li"), cards = $$(".pipe-card"), reel = $(".reel"), reelNow = $("#reelNow");
  var timelines = $$(".timeline"), lastY = 0, lastStep = -1, ticking = false;
  var narrow = matchMedia("(max-width: 860px)"), reelNarrow = matchMedia("(max-width: 760px)");
  var prog = function (el) { var r = el.getBoundingClientRect(), span = el.offsetHeight - innerHeight; return span > 0 ? clamp(-r.top / span, 0, 1) : 0; };
  var through = function (el, a, b) { var r = el.getBoundingClientRect(); return clamp((innerHeight * a - r.top) / (r.height + innerHeight * (a - b)), 0, 1); };

  if (pipeline) steps.forEach(function (li, i) {
    li.addEventListener("click", function () {
      if (narrow.matches) return;
      var top = pipeline.getBoundingClientRect().top + scrollY, span = pipeline.offsetHeight - innerHeight;
      scrollToY(top + span * (i + .5) / steps.length);
    });
  });

  function update() {
    ticking = false;
    var y = scrollY, max = doc.scrollHeight - innerHeight;
    doc.style.setProperty("--scroll", max > 0 ? (y / max).toFixed(4) : "0");
    body.classList.toggle("scrolled", y > 30);
    if (nav && !body.classList.contains("menu-open")) nav.classList.toggle("hide", y > 500 && y > lastY + 2);
    if (y < lastY - 2 && nav) nav.classList.remove("hide");
    lastY = y;
    if (reduce) return;

    if (hero) hero.style.setProperty("--hp", clamp(y / hero.offsetHeight, 0, 1).toFixed(4));
    if (pmedia) pmedia.style.setProperty("--pm", through(pmedia, 1, 0).toFixed(4));
    if (film) film.style.setProperty("--fv", through(film, 1, .5).toFixed(3));

    lit.forEach(function (el) {
      var p = through(el, .85, .45), ws = el.children, k = Math.round(p * ws.length);
      for (var i = 0; i < ws.length; i++) ws[i].classList.toggle("lit", i < k);
    });

    if (pipeline && !narrow.matches) {
      var pp = prog(pipeline); pipeline.style.setProperty("--pp", pp.toFixed(4));
      var s = Math.min(steps.length - 1, Math.floor(pp * steps.length));
      if (s !== lastStep) {
        lastStep = s;
        steps.forEach(function (li, i) { li.classList.toggle("on", i === s); });
        cards.forEach(function (c, i) { c.classList.toggle("on", i === s); c.classList.toggle("past", i < s); });
      }
    }

    if (reel && track && !reelNarrow.matches) {
      var rp = prog(reel), travel = Math.max(0, track.scrollWidth - innerWidth * .8);
      track.style.setProperty("--rx", (rp * travel).toFixed(1));
      reel.style.setProperty("--rp", rp.toFixed(4));
      if (reelNow) reelNow.textContent = pad(Math.min(SHOTS.length, 1 + Math.floor(rp * (SHOTS.length - .001))));
    }

    timelines.forEach(function (tl) {
      var p = through(tl, .6, .6); tl.style.setProperty("--tp", p.toFixed(4));
      var lis = $$("li", tl), r0 = tl.getBoundingClientRect();
      lis.forEach(function (li) { li.classList.toggle("on", li.getBoundingClientRect().top - r0.top <= p * r0.height + 4); });
    });
  }
  var request = function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
  addEventListener("scroll", request, { passive: true });
  addEventListener("resize", request);
  if (lenis) lenis.on("scroll", request);
  if (reduce) { steps.forEach(function (li, i) { li.classList.toggle("on", i === 0); }); }
  if (pipeline && cards.length && cards.every(function (c) { return !c.classList.contains("on"); })) cards[0].classList.add("on");
  update();

  /* ---------- Cookie consent ---------- */
  (function () {
    var box = $("#cookie"); if (!box) return;
    var KEY = "cc-consent", prefs = $("#cookiePrefs", box);
    var read = function () { try { var v = JSON.parse(localStorage.getItem(KEY) || "null"); return v && v.t && Date.now() - v.t < 365 * 864e5 ? v : null; } catch (e) { return null; } };
    var apply = function (v) {
      window.ccConsent = v;
      document.documentElement.dataset.consent = v ? ((v.analytics ? "analytics " : "") + (v.marketing ? "marketing" : "")).trim() || "necessary" : "";
      try { dispatchEvent(new CustomEvent("cc:consent", { detail: v })); } catch (e) {}
    };
    var btn = function (k) { return $('[data-c="' + k + '"]', box); };
    var customize = function (on) {
      prefs.hidden = !on; btn("customize").hidden = on; btn("save").hidden = !on; btn("all").hidden = on;
    };
    var open = function (custom) {
      var v = read();
      $('input[name="analytics"]', box).checked = !!(v && v.analytics);
      $('input[name="marketing"]', box).checked = !!(v && v.marketing);
      customize(!!custom);
      box.hidden = false; void box.offsetWidth; box.classList.add("show");
    };
    var close = function () { box.classList.remove("show"); setTimeout(function () { box.hidden = true; }, reduce ? 0 : 700); };
    var save = function (a, m) {
      var v = { necessary: true, analytics: a, marketing: m, t: Date.now() };
      try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) {}
      apply(v); close();
    };
    box.addEventListener("click", function (e) {
      var b = e.target.closest("[data-c]"); if (!b) return;
      var c = b.getAttribute("data-c");
      if (c === "customize") customize(true);
      else if (c === "all") save(true, true);
      else if (c === "necessary") save(false, false);
      else if (c === "save") save($('input[name="analytics"]', box).checked, $('input[name="marketing"]', box).checked);
    });
    document.addEventListener("click", function (e) { if (e.target.closest("[data-cookie-settings]")) { e.preventDefault(); open(true); } });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !box.hidden && read()) close(); });
    var v = read(); apply(v);
    if (!v) setTimeout(function () { open(false); }, document.documentElement.classList.contains("intro-on") ? 3200 : 900);
  })();

  /* ---------- Legal table of contents ---------- */
  (function () {
    var links = $$(".legal-toc a"); if (!links.length || !("IntersectionObserver" in window)) return;
    var map = {}; links.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { links.forEach(function (a) { a.classList.remove("on"); }); var a = map[en.target.id]; if (a) a.classList.add("on"); } });
    }, { rootMargin: "-30% 0px -60% 0px" });
    $$(".legal-sec").forEach(function (s) { io.observe(s); });
  })();
})();
