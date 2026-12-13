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
- New MCP feature row: copy and the art loader are in `guidelines.online/mcp-feature.js`.
  The art is `guidelines.online/mcp-scene.svg`, inlined into the element with
  `data-rive-slot="mcp"`. It animates with CSS only: the bubbles float, and hovering
  Claude, ChatGPT or Cursor spins it and sends a dot to the sheet and back. It replaced a
  Rive version (`mcp-card.riv`, in git history) because free-plan Rive exports show a splash
  screen; swap back once the Rive plan is upgraded.
