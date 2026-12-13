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
  var BLUE = "#00afec";
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)");

  function wireScene(svg) {
    if (svg.getAttribute("data-mcp-wired")) return;
    svg.setAttribute("data-mcp-wired", "1");
    var sheet = svg.querySelector("#mcp-sheet");
    var buttons = Array.prototype.slice.call(svg.querySelectorAll(".mcp-btn"));
    if (!sheet || !buttons.length || !sheet.animate) return;
    var running = {};
    var lastUser = 0;
    var next = 0;

    // When the dot reaches the sheet, the tiles light up blue one after another, top to bottom, like a scan.
    var NS = "http://www.w3.org/2000/svg";
    var inner = sheet.firstElementChild;
    var fx = document.createElementNS(NS, "g");
    fx.setAttribute("pointer-events", "none");
    inner.appendChild(fx);
    var scan = Array.prototype.filter.call(inner.querySelectorAll("path"), function (p) {
      return /^#(dcdee7|cceffc|66cff4|00afec)$/i.test(p.getAttribute("fill") || "");
    }).map(function (t) {
      var b = t.getBBox();
      var c = document.createElementNS(NS, "path");
      c.setAttribute("d", t.getAttribute("d"));
      c.setAttribute("fill", BLUE);
      c.setAttribute("opacity", "0");
      fx.appendChild(c);
      return { c: c, y: b.y + b.height / 2 };
    }).sort(function (a, b) { return a.y - b.y; });
    var readAnims = [];
    function readSheet(delay) {
      readAnims.forEach(function (a) { a.cancel(); });
      readAnims = scan.map(function (o, i) {
        return o.c.animate([
          { opacity: 0 }, { opacity: 0.55, offset: 0.3 }, { opacity: 0 }
        ], { duration: 520, delay: delay + i * 90, easing: "ease-out", fill: "backwards" });
      });
    }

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

      // 2. A small flat dot runs along the line, hides under the sheet, the sheet reads, and the dot comes back.
      var stop = +dot.getAttribute("data-stop");
      var dx = (+dot.getAttribute("data-tx") - +dot.getAttribute("data-x")) * stop;
      var dy = (+dot.getAttribute("data-ty") - +dot.getAttribute("data-y")) * stop;
      var start = 200, travel = 1500;
      if (reduce) { readSheet(start); return; }
      var out = "cubic-bezier(.55,0,.35,1)", back = "cubic-bezier(.5,0,.4,1)";
      anims.push(dot.animate([
        { transform: "translate(0px,0px)", opacity: 1, easing: out },
        { transform: "translate(" + dx + "px," + dy + "px)", opacity: 1, offset: 0.34 },
        { transform: "translate(" + dx + "px," + dy + "px)", opacity: 1, offset: 0.52, easing: back },
        { transform: "translate(0px,0px)", opacity: 1, offset: 0.93 },
        { transform: "translate(0px,0px)", opacity: 0 }
      ], { duration: travel, delay: start, fill: "both" }));

      // 3. The sheet lights up as it is read.
      readSheet(start + travel * 0.34);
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
