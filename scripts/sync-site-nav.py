#!/usr/bin/env python3
"""Synchronize the canonical inner-page navbar (no client-side rendering)."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BLOCK = re.compile(r"<!-- GO_SITE_NAV:START -->[\s\S]*?<!-- GO_SITE_NAV:END -->")
TEMPLATE = (ROOT / "site-src/nav.html").read_text(encoding="utf-8").strip()

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true", help="fail if a generated navbar differs")
args = parser.parse_args()
stale = []
for path in sorted((ROOT / "guidelines.online").rglob("*.html")):
    original = path.read_text(encoding="utf-8")
    updated = BLOCK.sub(lambda _: TEMPLATE, original)
    if original != updated:
        stale.append(str(path.relative_to(ROOT)))
        if not args.check:
            path.write_text(updated, encoding="utf-8")
if args.check and stale:
    parser.exit(1, "Outdated navigation: " + ", ".join(stale) + "\n")
