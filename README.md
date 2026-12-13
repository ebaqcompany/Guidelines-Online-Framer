# www.guidelines.online landing page

Static copy of the landing page that was originally built in Framer, deployed on Vercel.
The app itself (guidelines.online/<guide>, app.guidelines.online, /mcp) lives in the
Guidelines-Online-refactor repo.

## What is served

`vercel.json` serves every path from `guidelines.online/`, except files that exist at the
repo root (the `framerusercontent.com/` and `fonts.gstatic.com/` folders), which are served
as they are.

| Path on the site | File |
| --- | --- |
| `/` | `guidelines.online/index.html` (Framer page, hydrated by the bundle below) |
| `/blog/`, `/blog/<post>.html` | `guidelines.online/blog/` (hand-written HTML) |
| `/privacy`, `/terms` | `guidelines.online/privacy/index.html`, `guidelines.online/terms/index.html` |
| `/images/examples/og/*` | showcase thumbnails |
| `/mcp-feature.js` | adds the fourth feature row (MCP connector) and the footer "MCP Docs" link |
| `/framerusercontent.com/sites/...` | Framer's JavaScript bundle; the home page markup and text live in `shared-lib.*.mjs` |
| `/framerusercontent.com/images`, `/assets` | images and fonts used by the home page |

A folder needs an `index.html` to get a clean URL (`/privacy`); other pages keep `.html`.

## Still loaded from outside

- The four Rive animations (`*.riv`) and a few images still load from framerusercontent.com.
  Move them into `framerusercontent.com/assets/` and point the bundle at them, so the page
  doesn't depend on Framer.
- The Rive runtime (`rive.wasm`) loads from unpkg.com / jsdelivr.

## Editing

- Home page text: edit both `guidelines.online/index.html` (first paint) and
  `shared-lib.*.mjs` (what React renders after load). They must match.
- New MCP feature row: copy and the Rive embed are in `guidelines.online/mcp-feature.js`.
  The animation is `guidelines.online/mcp-card.riv` (Rive file "MCP Card", artboard
  "MCP Card", state machine "State Machine 1"; hovering an icon spins it and sends a dot).
  It plays in the element with `data-rive-slot="mcp"` using the Rive web runtime
  (`@rive-app/canvas` 2.59.0, MIT) self-hosted in `guidelines.online/rive/`.
