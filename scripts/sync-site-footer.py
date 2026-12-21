#!/usr/bin/env python3
"""Render the canonical static marketing footer into HTML exports.

Usage: python3 scripts/sync-site-footer.py [page.html ...]
With no paths, update all marketing HTML under guidelines.online that has a footer.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "guidelines.online"
TEMPLATE = (ROOT / "site-src/footer.html").read_text(encoding="utf-8").strip()
STYLE = '<link rel="stylesheet" href="/js/site-footer.css">'
BLOCK = re.compile(r"<!-- GO_SITE_FOOTER:START -->[\s\S]*?<!-- GO_SITE_FOOTER:END -->")
LEGACY = re.compile(r'<footer class="footer">[\s\S]*?</footer>')
PLACEHOLDER = "<!-- GO_SITE_FOOTER -->"


def render(path, required=False):
    page = path.read_text(encoding="utf-8")
    home = path.resolve() == (SITE / "index.html").resolve()
    if BLOCK.search(page):
        updated = BLOCK.sub(lambda _: TEMPLATE, page, count=1)
    elif PLACEHOLDER in page:
        updated = page.replace(PLACEHOLDER, TEMPLATE, 1)
    elif LEGACY.search(page):
        updated = LEGACY.sub(lambda _: TEMPLATE, page, count=1)
    elif home:
        updated = page.replace("</body>", TEMPLATE + "\n</body>", 1)
    elif required:
        raise ValueError(f"No shared footer marker or legacy footer: {path}")
    else:
        return False
    if home and 'class="go-marketing-home"' not in updated:
        updated = updated.replace("<body>", '<body class="go-marketing-home">', 1)
    if STYLE not in updated:
        updated = updated.replace("</head>", STYLE + "\n</head>", 1)
    if updated != page:
        path.write_text(updated, encoding="utf-8")
        return True
    return False


def main(args):
    paths = [Path(p) for p in args] if args else sorted(SITE.rglob("*.html"))
    for path in paths:
        if render(path, required=bool(args)):
            print(path.relative_to(ROOT) if path.is_absolute() else path)


if __name__ == "__main__":
    main(sys.argv[1:])
