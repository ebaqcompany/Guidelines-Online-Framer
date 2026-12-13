// Adds the fourth feature row (MCP connector) and a footer link to the MCP docs.
// The landing page is a static export of a Framer site, so the page markup lives in the
// Framer bundle. Instead of editing that bundle, this script clones the "Customize your
// assets" row after the page has loaded and fills it with the MCP copy.
// The left side of the row (data-rive-slot="mcp") shows /mcp-scene.svg inline: the guidelines
// sheet wired to ChatGPT, Cursor and Claude buttons. Hovering a button (or tapping it on touch)
// presses it down and flashes it black, like the button in the "Share it with anyone" card, then a
// blue dot runs along its line and slides under the sheet, the sheet gives a small shake, and the dot comes back.
// While nobody is hovering, the buttons take turns on their own every few seconds so the card is
// not static on phones. Motion runs on the Web Animations API (no runtime). Visitors who ask for
// reduced motion get the colour flash and the blue line only.
// The SVG is inlined (not an <img>) so the buttons can react; it loads when the row nears the viewport.
// The tablet rule at the top keeps the paragraph in cards 1 and 3 as narrow as in cards 2 and 4.
(function () {
  var DOCS_URL = "https://guidelines.online/mcp/docs";
  var ROW_ID = "mcp-feature";
  var FOOTER_ID = "mcp-footer-link";
  var HEADLINE = "Connect through MCP";
  var BODY =
    "Connect Claude, ChatGPT, Cursor or any other AI to read and write your guidelines, so everything they make stays on brand.";
  var LINK_TEXT = "How to connect MCP";
  var SCENE_URL = "/mcp-scene.svg";
  var BLUE = "#00afec";
  var ARRIVAL = (location.search.match(/[?&]arrival=([123])/) || [])[1] || "";

  var style = document.createElement("style");
  style.textContent =
    "#" + ROW_ID + " .mcp-slot{position:relative}" +
    "#" + ROW_ID + " .mcp-slot svg{position:absolute;inset:0;width:100%;height:100%;display:block}" +
    "#" + ROW_ID + " .mcp-link{display:block;margin-top:12px}" +
    "#" + ROW_ID + " .mcp-link a{color:rgb(0,175,236);text-decoration:none}" +
    "#" + ROW_ID + " .mcp-link a:hover{text-decoration:underline}" +
    // Tablet: cards 1 and 3 let the paragraph run the full width; match cards 2 and 4 (559px).
    "@media (min-width:810px) and (max-width:1399.98px){.framer-1vt4jcc,.framer-id16rc{flex:0 1 auto!important;width:100%!important;max-width:559px!important;margin-left:auto!important;margin-right:auto!important}}";
  document.head.appendChild(style);

  function addRow() {
    var section = document.querySelector('[data-framer-name="FEATURES"]');
    if (!section || !section.firstElementChild) return;
    var list = section.firstElementChild;
    if (list.querySelector("#" + ROW_ID)) return;
    var rows = Array.prototype.filter.call(list.children, function (el) { return el.id !== ROW_ID; });
    if (rows.length < 2) return;

    var row = rows[1].cloneNode(true);
    row.id = ROW_ID;
    var slot = row.children[0];
    var text = row.children[1];
    if (!slot || !text) return;

    slot.innerHTML = "";
    slot.classList.add("mcp-slot");
    slot.setAttribute("data-rive-slot", "mcp");

    var h2 = text.querySelector("h2");
    var p = text.querySelector("p");
    if (h2) h2.textContent = HEADLINE;
    if (p) {
      p.textContent = BODY;
      var link = document.createElement("p");
      link.className = "framer-text mcp-link";
      link.setAttribute("style", p.getAttribute("style") || "");
      link.innerHTML = '<a href="' + DOCS_URL + '" target="_blank" rel="noopener">' + LINK_TEXT + " →</a>";
      p.parentNode.appendChild(link);
    }
    Array.prototype.forEach.call(row.querySelectorAll("[data-framer-name]"), function (el) {
      el.removeAttribute("data-framer-name");
    });

    list.appendChild(row);
    list.style.height = "auto";
    section.style.height = "auto";
    watchSlot(slot);
  }

  var scene = null;
  function mountScene(slot) {
    if (slot.getAttribute("data-mcp-mounted")) return;
    slot.setAttribute("data-mcp-mounted", "1");
    scene = scene || fetch(SCENE_URL, { cache: "no-cache" }).then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.text();
    });
    scene.then(function (svg) {
      if (!slot.isConnected) return;
      slot.innerHTML = svg;
      var el = slot.querySelector("svg");
      if (el) wireScene(el);
    }).catch(function () {
      scene = null;
      slot.removeAttribute("data-mcp-mounted");
    });
  }

  // ---- Button interaction -------------------------------------------------------------------
  var BLACK = "#1e1e1e";
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)");

  function wireScene(svg) {
    if (svg.getAttribute("data-mcp-wired")) return;
    svg.setAttribute("data-mcp-wired", "1");
    var sheet = svg.querySelector("#mcp-sheet");
    var buttons = Array.prototype.slice.call(svg.querySelectorAll(".mcp-btn"));
    if (!sheet || !buttons.length || !sheet.animate) return;
    var running = {};
    var sheetAnim = null;
    var lastUser = 0;
    var next = 0;

    // Arrival options to compare (?arrival=1 read, 2 write, 3 glow). Without the parameter the sheet shakes.
    var NS = "http://www.w3.org/2000/svg";
    var inner = sheet.firstElementChild;
    function el(tag, attrs, parent) {
      var e = document.createElementNS(NS, tag);
      for (var k in attrs) e.setAttribute(k, attrs[k]);
      (parent || inner).appendChild(e);
      return e;
    }
    var fx = el("g", { "pointer-events": "none" });
    var tiles = Array.prototype.filter.call(inner.querySelectorAll("path"), function (p) {
      return /^#(dcdee7|cceffc|66cff4|00afec)$/i.test(p.getAttribute("fill") || "");
    });
    var arrivalAnims = [];
    function clearArrival() { arrivalAnims.forEach(function (a) { a.cancel(); }); arrivalAnims = []; }
    var arrivals = {
      // 1. Read: the tiles light up blue one after another, top to bottom, like a scan.
      "1": function (delay) {
        clearArrival();
        var order = tiles.map(function (t) { var b = t.getBBox(); return { t: t, y: b.y + b.height / 2 }; })
          .sort(function (a, b) { return a.y - b.y; });
        order.forEach(function (o, i) {
          if (!o.c) o.c = el("path", { d: o.t.getAttribute("d"), fill: BLUE, opacity: 0 }, fx);
          arrivalAnims.push(o.c.animate([
            { opacity: 0 }, { opacity: 0.55, offset: 0.3 }, { opacity: 0 }
          ], { duration: 520, delay: delay + i * 90, easing: "ease-out", fill: "backwards" }));
        });
      },
      // 2. Write: the type tile is cleared and two blue lines are written across it, left to right.
      "2": function (delay) {
        clearArrival();
        var aa = tiles[tiles.length - 1];
        if (!arrivals.w) {
          var b = aa.getBBox();
          var cx = b.x + b.width / 2, cy = b.y + b.height / 2;
          var u = [69.1 / 79.4, -39.1 / 79.4], v = [36.2 / 42.9, 23 / 42.9];
          var cover = el("path", { d: aa.getAttribute("d"), fill: "#e8f7fd", opacity: 0 }, fx);
          var lines = [-7, 7].map(function (s, i) {
            var half = i ? 22 : 30;
            var x0 = cx + v[0] * s - u[0] * half, y0 = cy + v[1] * s - u[1] * half;
            var x1 = cx + v[0] * s + u[0] * half, y1 = cy + v[1] * s + u[1] * half;
            var l = el("line", { x1: x0, y1: y0, x2: x1, y2: y1, stroke: BLUE, "stroke-width": 5, "stroke-linecap": "round", opacity: 0 }, fx);
            var len = Math.sqrt((x1 - x0) * (x1 - x0) + (y1 - y0) * (y1 - y0));
            l.setAttribute("stroke-dasharray", len + " " + len);
            l.setAttribute("stroke-dashoffset", len);
            return { l: l, len: len };
          });
          arrivals.w = { cover: cover, lines: lines };
        }
        var w = arrivals.w, total = 1500;
        arrivalAnims.push(w.cover.animate([
          { opacity: 0 }, { opacity: 1, offset: 0.1 }, { opacity: 1, offset: 0.8 }, { opacity: 0 }
        ], { duration: total, delay: delay, fill: "backwards" }));
        w.lines.forEach(function (o, i) {
          var a = 0.12 + i * 0.22;
          arrivalAnims.push(o.l.animate([
            { opacity: 1, strokeDashoffset: o.len },
            { opacity: 1, strokeDashoffset: o.len, offset: a },
            { opacity: 1, strokeDashoffset: 0, offset: a + 0.22, easing: "ease-out" },
            { opacity: 1, strokeDashoffset: 0, offset: 0.8 },
            { opacity: 0, strokeDashoffset: 0 }
          ], { duration: total, delay: delay, fill: "backwards" }));
        });
      },
      // 3. Glow: the sheet's edge pulses blue and a small tick appears in its corner.
      "3": function (delay) {
        clearArrival();
        if (!arrivals.g) {
          var face = Array.prototype.find.call(inner.querySelectorAll("path"), function (p) { return p.getAttribute("fill") === "#ffffff"; });
          var glow = el("path", { d: face.getAttribute("d"), fill: "none", stroke: BLUE, "stroke-width": 5, "stroke-linejoin": "round", opacity: 0, style: "filter:drop-shadow(0 0 4px " + BLUE + ")" }, fx);
          var tick = el("g", { opacity: 0 }, fx);
          el("circle", { cx: 1278, cy: 398, r: 11, fill: BLUE }, tick);
          el("path", { d: "M1272.5 398.5l4 4 7.5-8", fill: "none", stroke: "#fff", "stroke-width": 3, "stroke-linecap": "round", "stroke-linejoin": "round" }, tick);
          arrivals.g = { glow: glow, tick: tick };
        }
        var g = arrivals.g;
        arrivalAnims.push(g.glow.animate([
          { opacity: 0 }, { opacity: 0.9, offset: 0.2 }, { opacity: 0.35, offset: 0.45 }, { opacity: 0.8, offset: 0.65 }, { opacity: 0 }
        ], { duration: 1100, delay: delay, fill: "backwards" }));
        arrivalAnims.push(g.tick.animate([
          { opacity: 0, transform: "translateY(6px)" }, { opacity: 1, transform: "translateY(0)", offset: 0.2 },
          { opacity: 1, transform: "translateY(0)", offset: 0.75 }, { opacity: 0, transform: "translateY(-4px)" }
        ], { duration: 1200, delay: delay + 150, easing: "ease-out", fill: "backwards" }));
      }
    };

    function play(btn, byUser) {
      if (byUser) lastUser = Date.now();
      var id = btn.id.replace("mcp-btn-", "");
      (running[id] || []).forEach(function (a) { a.cancel(); });
      var anims = [];
      running[id] = anims;
      var reduce = reduceMotion && reduceMotion.matches;
      var h = +btn.getAttribute("data-h");
      var top = btn.querySelector(".mcp-top");
      var inks = btn.querySelectorAll(".mcp-logo-ink");
      var dot = svg.querySelector("#mcp-dot-" + id);
      var trail = svg.querySelector("#mcp-trail-" + id);

      // 1. Press: the button sinks and flashes black, then springs back.
      var flash = [
        { fill: "#ffffff" }, { fill: BLACK, offset: 0.1 }, { fill: BLACK, offset: 0.42 }, { fill: "#ffffff", offset: 0.56 }, { fill: "#ffffff" }
      ];
      var inkFlash = [
        { fill: BLACK }, { fill: "#ffffff", offset: 0.1 }, { fill: "#ffffff", offset: 0.42 }, { fill: BLACK, offset: 0.56 }, { fill: BLACK }
      ];
      anims.push(top.animate(flash, { duration: 620, easing: "linear" }));
      Array.prototype.forEach.call(inks, function (p) {
        anims.push(p.animate(inkFlash, { duration: 620, easing: "linear" }));
      });
      if (!reduce) {
        var k = 0.22, drop = h * (1 - k);
        anims.push(btn.querySelector(".mcp-side").animate([
          { transform: "scaleY(1)", easing: "cubic-bezier(.3,0,.6,1)" },
          { transform: "scaleY(" + k + ")", offset: 0.16 },
          { transform: "scaleY(" + k + ")", offset: 0.4, easing: "cubic-bezier(.2,.9,.3,1.25)" },
          { transform: "scaleY(1)" }
        ], { duration: 620 }));
        anims.push(btn.querySelector(".mcp-cap").animate([
          { transform: "translateY(0)", easing: "cubic-bezier(.3,0,.6,1)" },
          { transform: "translateY(" + drop + "px)", offset: 0.16 },
          { transform: "translateY(" + drop + "px)", offset: 0.4, easing: "cubic-bezier(.2,.9,.3,1.25)" },
          { transform: "translateY(0)" }
        ], { duration: 620 }));
      }

      // 2. The dot runs to the sheet, holds while the sheet shakes, and comes back.
      var len = +trail.getAttribute("data-len");
      var stop = +dot.getAttribute("data-stop");
      var dx = (+dot.getAttribute("data-tx") - +dot.getAttribute("data-x")) * stop;
      var dy = (+dot.getAttribute("data-ty") - +dot.getAttribute("data-y")) * stop;
      var start = 200, travel = 1500;
      if (reduce) {
        anims.push(trail.animate([
          { opacity: 0, strokeDashoffset: 0 }, { opacity: 1, strokeDashoffset: 0, offset: 0.2 },
          { opacity: 1, strokeDashoffset: 0, offset: 0.7 }, { opacity: 0, strokeDashoffset: 0 }
        ], { duration: 1400, delay: start, fill: "backwards" }));
        return;
      }
      var out = "cubic-bezier(.55,0,.35,1)", back = "cubic-bezier(.5,0,.4,1)";
      anims.push(dot.animate([
        { transform: "translate(0px,0px)", opacity: 1, easing: out },
        { transform: "translate(" + dx + "px," + dy + "px)", opacity: 1, offset: 0.34 },
        { transform: "translate(" + dx + "px," + dy + "px)", opacity: 1, offset: 0.52, easing: back },
        { transform: "translate(0px,0px)", opacity: 1, offset: 0.93 },
        { transform: "translate(0px,0px)", opacity: 0 }
      ], { duration: travel, delay: start, fill: "both" }));
      anims.push(trail.animate([
        { strokeDashoffset: len, opacity: 1, easing: out },
        { strokeDashoffset: len - len * stop, opacity: 1, offset: 0.34 },
        { strokeDashoffset: len - len * stop, opacity: 1, offset: 0.52, easing: back },
        { strokeDashoffset: len, opacity: 1, offset: 0.93 },
        { strokeDashoffset: len, opacity: 0 }
      ], { duration: travel, delay: start, fill: "both" }));

      // 3. The sheet gets tugged toward the button and wobbles back into place.
      var arrive = start + travel * 0.34;
      var n = Math.sqrt(dx * dx + dy * dy) || 1;
      var ux = -dx / n, uy = -dy / n;
      function at(d, r) { return "translate(" + (ux * d) + "px," + (uy * d) + "px) rotate(" + r + "deg)"; }
      if (ARRIVAL && arrivals[ARRIVAL]) { arrivals[ARRIVAL](arrive); return; }
      if (sheetAnim) sheetAnim.cancel();
      sheetAnim = sheet.animate([
        { transform: at(0, 0) },
        { transform: at(9, -1.6), offset: 0.18 },
        { transform: at(-6, 1.3), offset: 0.38 },
        { transform: at(4, -0.8), offset: 0.58 },
        { transform: at(-1.5, 0.3), offset: 0.78 },
        { transform: at(0, 0) }
      ], { duration: 520, delay: arrive, easing: "ease-out" });
    }

    buttons.forEach(function (btn) {
      btn.addEventListener("pointerenter", function (e) {
        if (e.pointerType !== "touch") play(btn, true);
      });
      btn.addEventListener("pointerdown", function (e) {
        if (e.pointerType === "touch") play(btn, true);
      });
    });

    // Take turns on their own while the card is on screen and nobody has hovered for a while.
    var visible = false;
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (entries) {
        visible = entries[entries.length - 1].isIntersecting;
      }, { threshold: 0.4 }).observe(svg);
    }
    setInterval(function () {
      if (!visible || document.hidden || (reduceMotion && reduceMotion.matches)) return;
      if (Date.now() - lastUser < 5000) return;
      play(buttons[next % buttons.length], false);
      next++;
    }, 3200);
  }

  function watchSlot(slot) {
    if (!("IntersectionObserver" in window)) return mountScene(slot);
    var io = new IntersectionObserver(function (entries) {
      if (entries.some(function (e) { return e.isIntersecting; })) {
        io.disconnect();
        mountScene(slot);
      }
    }, { rootMargin: "300px 0px" });
    io.observe(slot);
  }

  function addFooterLink() {
    if (document.getElementById(FOOTER_ID)) return;
    var support = Array.prototype.find.call(document.querySelectorAll("a"), function (a) {
      return a.textContent.trim() === "Support" && a.getAttribute("href").indexOf("mailto:") === 0;
    });
    if (!support) return;
    var box = support.closest('[data-framer-component-type="RichTextContainer"]') || support.parentNode;
    var copy = box.cloneNode(true);
    copy.id = FOOTER_ID;
    var a = copy.querySelector("a");
    a.textContent = "MCP Docs";
    a.setAttribute("href", DOCS_URL);
    a.setAttribute("target", "_blank");
    a.setAttribute("rel", "noopener");
    box.parentNode.insertBefore(copy, box.nextSibling);
  }

  function run() {
    addRow();
    addFooterLink();
  }

  var queued = false;
  function schedule() {
    if (queued) return;
    queued = true;
    requestAnimationFrame(function () {
      queued = false;
      run();
    });
  }

  function start() {
    run();
    // Framer re-renders on breakpoint changes; put the row back if it gets removed.
    new MutationObserver(schedule).observe(document.body, { childList: true, subtree: true });
  }

  if (document.readyState === "complete") setTimeout(start, 300);
  else window.addEventListener("load", function () { setTimeout(start, 300); });
})();
