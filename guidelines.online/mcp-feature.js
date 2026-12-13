// Adds the fourth feature row (MCP connector) and a footer link to the MCP docs.
// The landing page is a static export of a Framer site, so the page markup lives in the
// Framer bundle. Instead of editing that bundle, this script clones the "Customize your
// assets" row after the page has loaded and fills it with the MCP copy.
// The left side of the row (data-rive-slot="mcp") plays the MCP Card Rive animation
// (mcp-card.riv). The Rive web runtime is self-hosted in /rive and loaded only when the row
// comes near the viewport. Hovering an AI tool icon spins it and sends a dot to the sheet.
(function () {
  var DOCS_URL = "https://guidelines.online/mcp/docs";
  var ROW_ID = "mcp-feature";
  var FOOTER_ID = "mcp-footer-link";
  var HEADLINE = "Build and pull with MCP";
  var BODY =
    "Connect Claude, ChatGPT, Cursor or any MCP app to read and write your guidelines. " +
    "Pull your brand into anything you make with AI, or push new work back to your guide.";
  var LINK_TEXT = "See how to connect";
  var RIVE_JS = "/rive/rive.js";
  var RIVE_WASM = "/rive/rive.wasm";
  var RIVE_FILE = "/mcp-card.riv";

  var style = document.createElement("style");
  style.textContent =
    "#" + ROW_ID + " .mcp-slot{position:relative}" +
    "#" + ROW_ID + " .mcp-slot canvas{position:absolute;inset:0;width:100%;height:100%;display:block}" +
    "#" + ROW_ID + " .mcp-link{display:block;margin-top:12px}" +
    "#" + ROW_ID + " .mcp-link a{color:rgb(0,175,236);text-decoration:none}" +
    "#" + ROW_ID + " .mcp-link a:hover{text-decoration:underline}";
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

    slot.innerHTML = '<canvas aria-label="Claude, ChatGPT and Cursor connected to a brand guidelines sheet" role="img"></canvas>';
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

  var runtime = null;
  function loadRuntime() {
    if (runtime) return runtime;
    runtime = new Promise(function (resolve, reject) {
      if (window.rive) return resolve(window.rive);
      var s = document.createElement("script");
      s.src = RIVE_JS;
      s.async = true;
      s.onload = function () { resolve(window.rive); };
      s.onerror = reject;
      document.head.appendChild(s);
    }).then(function (rive) {
      rive.RuntimeLoader.setWasmUrl(RIVE_WASM);
      return rive;
    });
    return runtime;
  }

  function mountRive(slot) {
    var canvas = slot.querySelector("canvas");
    if (!canvas || canvas.getAttribute("data-rive-mounted")) return;
    canvas.setAttribute("data-rive-mounted", "1");
    loadRuntime().then(function (rive) {
      if (!canvas.isConnected) return;
      var r = new rive.Rive({
        src: RIVE_FILE,
        canvas: canvas,
        artboard: "MCP Card",
        stateMachines: "State Machine 1",
        autoplay: true,
        autoBind: true,
        layout: new rive.Layout({ fit: rive.Fit.Contain, alignment: rive.Alignment.Center }),
        onLoad: function () { r.resizeDrawingSurfaceToCanvas(); }
      });
      var onResize = function () {
        if (!canvas.isConnected) { window.removeEventListener("resize", onResize); r.cleanup(); return; }
        r.resizeDrawingSurfaceToCanvas();
      };
      window.addEventListener("resize", onResize);
    }).catch(function () {
      canvas.removeAttribute("data-rive-mounted");
    });
  }

  function watchSlot(slot) {
    if (!("IntersectionObserver" in window)) return mountRive(slot);
    var io = new IntersectionObserver(function (entries) {
      if (entries.some(function (e) { return e.isIntersecting; })) {
        io.disconnect();
        mountRive(slot);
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
