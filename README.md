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
| `/mcp/docs`, `/design-md/docs` | MCP setup and DESIGN.md export docs, each with its own directory and `index.html` |
| `/privacy`, `/terms` | `guidelines.online/privacy/index.html`, `guidelines.online/terms/index.html` |
| `/images/examples/og/*` | showcase thumbnails |
| `/mcp-feature.js` | adds the fourth feature row (MCP connector) |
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
- New MCP feature row: copy, the art loader and the button animation are in
  `guidelines.online/mcp-feature.js`. The art is `guidelines.online/mcp-scene.svg` (static
  drawing: sheet in the middle, ChatGPT, Cursor and Claude buttons around it), inlined into the
  element with `data-rive-slot="mcp"`. Hovering a button (tapping on touch) presses it and
  flashes it black, sends a blue dot to the sheet, shakes the sheet and brings the dot back; the
  buttons also take turns on their own while nobody hovers. Motion uses the Web Animations API.
  It replaced a Rive version (`mcp-card.riv`, in git history) because free-plan Rive exports
  show a splash screen.
- Tablet (810 to 1399 px): `mcp-feature.js` also caps the paragraph in feature cards 1 and 3 at
  559 px so all four cards wrap the same way.

## Shared marketing footer

Edit `site-src/footer.html` and `guidelines.online/js/site-footer.css`. Run
`python3 scripts/sync-site-footer.py` to copy the canonical footer into the static pages.
A new page can start with `<!-- GO_SITE_FOOTER -->` outside its main content. Run the
script against that file or all pages. Blog builds read the exact same template.
The footer is present in the initial HTML (no fetch or client rendering). The homepage's
legacy Framer footer stays hidden outside the common landmark, including after hydration.
Keep each page's analytics script and canonical `data-public-page`; the consent button
mounts in `data-go-analytics-slot` beneath the resource links.

## Shared inner-page navigation

Edit `site-src/nav.html` and `guidelines.online/js/site-nav.css`. Run
`python3 scripts/sync-site-nav.py` to regenerate the navbar in static inner pages.
The blog builder reads the same template. The homepage keeps its own header.
