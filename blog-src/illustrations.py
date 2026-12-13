"""Original diagrams for the blog. Each function returns (svg, alt)."""
from svgkit import *

W = 800


def title(s, sub=None):
    out = text(40, 52, s, 22, 600, INK, ls=-0.3)
    if sub: out += text(40, 76, sub, 13.5, 400, MUTED)
    return out


def anatomy():
    items = [("01", "Brand strategy", "Purpose, values, voice"), ("02", "Logos", "Every version and file"),
             ("03", "Logo don'ts", "Misuse to avoid"), ("04", "Colors", "HEX, RGB, CMYK, HSL"),
             ("05", "Typography", "Fonts, sizes, hierarchy"), ("06", "Imagery", "Photo and icon style"),
             ("07", "Voice and tone", "How the brand sounds"), ("08", "Applications", "Real-world examples")]
    b = title("What's inside a brand guide", "The eight sections most guides need, in the order people look for them")
    for i, (n, t, d) in enumerate(items):
        col, row = i % 2, i // 2
        x, y = 40 + col * 370, 104 + row * 86
        b += rect(x, y, 350, 72)
        b += text(x + 22, y + 44, n, 15, 600, BLUE)
        b += text(x + 66, y + 33, t, 16, 600)
        b += text(x + 66, y + 54, d, 13, 400, MUTED)
        # tiny icon on right
        ix = x + 300
        if t == "Colors":
            for k, c in enumerate([FOREST, CLAY, SAND]): b += circle(ix + k * 12 - 6, y + 36, 9, c, WHITE, 2)
        elif t == "Logos":
            b += mark(ix - 10, y + 22, 28)
        elif t == "Typography":
            b += text(ix + 4, y + 46, "Aa", 22, 600, INK, "middle")
        elif t == "Logo don'ts":
            b += xbadge(ix + 4, y + 36)
        else:
            b += circle(ix + 4, y + 36, 5, LINE)
    return svg(W, 460, b), "Diagram of the eight sections inside a brand guide: brand strategy, logos, logo don'ts, colors, typography, imagery, voice and tone, applications"


def static_vs_live():
    b = title("Static PDF vs live brand guide", "Same content, very different lives")
    # left panel
    b += rect(40, 100, 345, 280, WHITE)
    b += text(64, 134, "PDF brand book", 17, 600)
    for k in range(3):
        b += rect(64 + k * 14, 154 + k * 10, 120, 150, PAPER, 8)
    b += file_icon(105, 220, "PDF", RED, 34)
    b += text(64, 352, "brand-guidelines-v3-FINAL-2.pdf", 12, 500, MUTED)
    for i, s in enumerate(["Copies drift apart", "Outdated fast", "Values retyped by hand"]):
        b += xbadge(230, 176 + i * 40, 8) + text(244, 180 + i * 40, s, 12.5, 400, INK)
    # right panel
    b += rect(415, 100, 345, 280, WHITE, stroke=BLUE, sw=2)
    b += text(439, 134, "Live one-page guide", 17, 600)
    b += rect(439, 152, 140, 26, PANEL, 13, None) + text(452, 170, "yourbrand.link", 12, 500, BLUE)
    b += logo(439, 196, 26)
    for k, c in enumerate([FOREST, CLAY, SAND, INK]): b += rect(439 + k * 34, 236, 28, 28, c, 6, None)
    b += text(439, 296, "Aa  Inter", 18, 600)
    for i, s in enumerate(["One live link", "Copy HEX in a click", "Download any logo"]):
        b += checkbadge(606, 176 + i * 40, 8) + text(620, 180 + i * 40, s, 12.5, 400, INK)
    b += text(439, 352, "Edit once, everyone sees it", 12, 500, MUTED)
    return svg(W, 410, b), "Comparison of a static PDF brand book that gets outdated and emailed around versus a live one-page brand guide shared as one link"


def process():
    steps = [("Define the strategy", "Purpose, audience, personality"), ("Audit what exists", "Collect every logo and file"),
             ("Lock the logo system", "Versions, clear space, sizes"), ("Set the colors", "Roles and exact values"),
             ("Choose the type", "Fonts and hierarchy"), ("Write voice rules", "Tone, words to use and avoid"),
             ("Publish and share", "One link, kept up to date")]
    b = title("How to create brand guidelines in 7 steps")
    for i, (t, d) in enumerate(steps):
        row = 0 if i < 4 else 1
        col = i if i < 4 else i - 4
        x = 40 + col * 182 + (91 if row else 0)
        y = 96 + row * 156
        b += rect(x, y, 166, 132)
        b += circle(x + 30, y + 32, 15, BLUE) + text(x + 30, y + 37, i + 1, 14, 700, WHITE, "middle")
        tl = len(wrap(t, 17))
        b += para(x + 18, y + 72, t, 17, 14.5, 18, INK, 600)
        b += para(x + 18, y + 72 + tl * 18 + 2, d, 23, 11.5, 15, MUTED)
        if col < (3 if row == 0 else 2):
            b += arrow(x + 168, y + 60, x + 180, y + 60, LINE, 2)
    return svg(W, 410, b), "Seven steps to create brand guidelines: define the strategy, audit what exists, lock the logo system, set the colors, choose the type, write voice rules, publish and share"


def strategy_framework():
    groups = [("Brand Core", BLUE, ["Purpose", "Vision", "Values"]),
              ("Brand Positioning", CLAY, ["Target audience", "Market research", "Awareness goals"]),
              ("Brand Persona", FOREST, ["Personality", "Voice", "Tagline"])]
    b = title("The 9-step brand strategy framework", "Three sections, three exercises each. Your guide starts here.")
    n = 1
    for i, (gname, col, items) in enumerate(groups):
        x = 40 + i * 245
        b += rect(x, 100, 230, 290)
        b += rect(x, 100, 230, 54, col, 14, None) + rect(x, 130, 230, 24, col, 0, None)
        b += text(x + 20, 134, gname, 16, 600, WHITE)
        for j, it in enumerate(items):
            y = 176 + j * 70
            b += rect(x + 16, y, 198, 56, PANEL, 10, None)
            b += text(x + 34, y + 34, f"{n:02d}", 13, 700, col) + text(x + 66, y + 34, it, 15, 500)
            n += 1
    return svg(W, 420, b), "Brand strategy framework in three sections: Brand Core (purpose, vision, values), Brand Positioning (target audience, market research, awareness goals) and Brand Persona (personality, voice, tagline)"


def logo_variations():
    b = title("A complete logo system", "Four versions, each in color, one-color and reversed")
    rows = [("Primary", "horizontal"), ("Stacked", "stacked"), ("Mark", "mark"), ("Wordmark", "word")]
    bgs = [(PAPER, FOREST, PAPER, FOREST, CLAY), (WHITE, INK, WHITE, INK, INK), (FOREST, PAPER, FOREST, PAPER, CLAY)]
    labels = ["Full color", "One color", "Reversed"]
    for j, l in enumerate(labels):
        b += text(170 + j * 200 + 90, 108, l, 12.5, 600, MUTED, "middle")
    for i, (name, kind) in enumerate(rows):
        y = 122 + i * 92
        b += text(40, y + 48, name, 14.5, 600)
        for j, (bg, word, mfg, mbg, acc) in enumerate(bgs):
            x = 170 + j * 200
            b += rect(x, y, 180, 80, bg)
            if kind == "horizontal":
                b += logo(x + 22, y + 26, 28, mbg, mfg, word, acc)
            elif kind == "stacked":
                b += logo_stacked(x + 90, y + 12, 30, mbg, mfg, word, acc)
            elif kind == "mark":
                b += mark(x + 70, y + 20, 40, mbg, mfg, acc)
            else:
                b += wordmark(x + 90 - 52, y + 50, 26, word)
    return svg(W, 510, b), "Logo system grid showing primary, stacked, mark and wordmark versions in full color, one color and reversed"


def clear_space():
    b = title("Clear space and minimum size", "Measure clear space with a part of the logo itself, so it scales with it")
    b += rect(40, 100, 470, 260, WHITE)
    lx, ly, h = 150, 196, 56
    b += rect(lx - h * 0.6, ly - h * 0.6, h * 1.28 + 0.82 * h * 4.6 + h * 1.2, h * 2.2, "none", 4, BLUE, 1.5, 'stroke-dasharray="6 5"')
    b += logo(lx, ly, h)
    b += rect(lx - h * 0.6, ly + 8, h * 0.6, 40, "#CDEFFB", 2, None)
    b += text(lx - h * 0.3, ly + 32, "x", 15, 600, BLUE, "middle")
    b += text(275, 340, "x = height of the mark's top bar", 12.5, 500, MUTED, "middle")
    b += rect(530, 100, 230, 260, WHITE)
    b += text(552, 132, "Minimum size", 15, 600)
    b += logo(552, 160, 24) + text(552, 210, "Digital: 24 px tall", 12.5, 400, MUTED)
    b += logo(552, 236, 16) + text(552, 276, "Print: 8 mm tall", 12.5, 400, MUTED)
    b += mark(552, 300, 16) + text(578, 313, "Below that, use the mark", 12, 400, MUTED)
    return svg(W, 390, b), "Clear space around a logo measured in x units, plus minimum sizes for digital and print"


def color_spec():
    cols = [("Forest", FOREST, "31 / 77 / 58", "60 / 0 / 25 / 70", "155 / 43 / 21", "Primary", True),
            ("Clay", CLAY, "200 / 100 / 59", "0 / 50 / 71 / 22", "17 / 56 / 51", "Accent", True),
            ("Sand", SAND, "233 / 223 / 204", "0 / 4 / 12 / 9", "39 / 41 / 86", "Neutral", False),
            ("Paper", PAPER, "250 / 248 / 244", "0 / 1 / 2 / 2", "40 / 33 / 97", "Background", False),
            ("Ink", INK, "30 / 30 / 30", "0 / 0 / 0 / 88", "0 / 0 / 12", "Text", True)]
    b = title("Color specs everyone can copy", "One role and four values per color")
    for i, (n, hexv, rgb, cmyk, hsl, role, dark) in enumerate(cols):
        x = 40 + i * 146
        b += rect(x, 100, 134, 250, hexv, 12, LINE if not dark else None)
        fc = WHITE if dark else INK
        b += text(x + 14, 128, n, 15, 600, fc)
        b += text(x + 14, 148, role, 11.5, 500, fc)
        for k, (lab, val) in enumerate([("HEX", hexv), ("RGB", rgb), ("CMYK", cmyk), ("HSL", hsl)]):
            b += text(x + 14, 260 + k * 22, lab, 10, 700, fc) + text(x + 52, 260 + k * 22, val, 10, 400, fc)
    return svg(W, 380, b), "Five brand color swatches with role, HEX, RGB, CMYK and HSL values"


def color_ratio():
    b = title("Use colors in proportion", "A 60 / 30 / 10 split keeps layouts calm and the accent special")
    b += rect(40, 100, 720, 40, PAPER, 10, LINE) + rect(472, 100, 216, 40, FOREST, 0, None) + rect(688, 100, 72, 40, CLAY, 10, None) + rect(680, 100, 16, 40, CLAY, 0, None)
    b += text(60, 126, "60% Paper", 13, 600) + text(492, 126, "30% Forest", 13, 600, WHITE) + text(700, 126, "10%", 13, 600, WHITE)
    # mock card
    b += rect(40, 166, 340, 190, PAPER)
    b += logo(64, 190, 22) + text(64, 252, "Notes from the field", 20, 600, FOREST)
    b += para(64, 278, "Short stories about the people who grow our coffee.", 40, 12.5, 17)
    b += rect(64, 306, 110, 32, CLAY, 16, None) + text(119, 327, "Read more", 12.5, 600, WHITE, "middle")
    b += rect(400, 166, 360, 190, FOREST)
    b += mark(424, 190, 30, PAPER, FOREST, CLAY) + text(424, 262, "Inverse layouts", 20, 600, PAPER)
    b += para(424, 288, "Flip the ratio for hero sections, but keep the accent at about 10%.", 44, 12.5, 17, SAND)
    return svg(W, 386, b), "Color proportion bar showing 60 percent background, 30 percent primary and 10 percent accent, with two example layouts"


def type_scale():
    rows = [("H1", 44, 600, "Grow with intent", "Inter SemiBold 44 / 52"), ("H2", 30, 600, "Notes from the field", "Inter SemiBold 30 / 38"),
            ("H3", 22, 500, "How we source beans", "Inter Medium 22 / 30"), ("Body", 16, 400, "Body copy is set at 16 px with a 1.6 line height.", "Inter Regular 16 / 26"),
            ("Caption", 12, 500, "PHOTO: HARVEST, HUILA, 2026", "Inter Medium 12 / 16, +4% tracking")]
    b = title("A type scale people can follow", "Name each level, then give font, weight, size and line height")
    y = 116
    for tag, size, wt, sample, spec in rows:
        b += rect(40, y, 720, size + 34, WHITE)
        b += text(60, y + (size + 34) / 2 + 5, tag, 12, 700, BLUE)
        b += text(140, y + (size + 34) / 2 + size * 0.35, sample, size, wt, INK, ls=-0.01 * size)
        b += text(740, y + (size + 34) / 2 + 5, spec, 11.5, 400, MUTED, "end")
        y += size + 44
    return svg(W, y + 16, b), "Typography scale from H1 to caption, each with font, weight, size and line height"


def logo_donts():
    b = title("Logo don'ts", "Show the mistakes, not just the rules")
    tiles = ["Don't stretch", "Don't rotate", "Don't recolor", "Don't add effects", "Don't outline", "Don't use busy backgrounds"]
    for i, t in enumerate(tiles):
        col, row = i % 3, i // 3
        x, y = 40 + col * 245, 100 + row * 160
        b += rect(x, y, 230, 120, WHITE)
        cx, cy = x + 48, y + 44
        if i == 0:
            b += f'<g transform="translate({cx},{cy}) scale(1.35,0.7)">{logo(0, 0, 26)}</g>'
        elif i == 1:
            b += f'<g transform="rotate(-14 {x+115} {y+60})">{logo(cx, cy, 26)}</g>'
        elif i == 2:
            b += logo(cx, cy, 26, "#7A3FF2", PAPER, "#E0399B", "#F2C200")
        elif i == 3:
            b += f'<g opacity="0.35" transform="translate(4,5)">{logo(cx, cy, 26, INK, INK, INK, INK)}</g>' + logo(cx, cy, 26)
        elif i == 4:
            b += f'<g fill="none">{mark(cx, cy, 26, "none", "none", "none")}</g>'
            b += rect(cx, cy, 26, 26, "none", 6, FOREST, 1.4) + text(cx + 33, cy + 19, "fieldnote", 21, 600, "none").replace('fill="none"', 'fill="none" stroke="#1F4D3A" stroke-width="0.9"')
        else:
            for k in range(7):
                b += rect(x + k * 33, y, 33, 120, [CLAY, SAGE, "#F2C200", FOREST, "#7A3FF2", SAND, BLUE][k], 0, None)
            b += logo(cx, cy, 26)
        b += xbadge(x + 210, y + 20, 10)
        b += text(x, y + 144, t, 13.5, 600)
    return svg(W, 430, b), "Six logo misuse examples: stretched, rotated, recolored, with a drop shadow, outlined and placed on a busy background"


def workflow_app():
    steps = [("Drop your logo package", "SVG, PNG, PDF or a ZIP"), ("AI reads it", "Pulls colors and fonts"),
             ("Customize", "Don'ts, applications, strategy"), ("Share one link", "Live guide, .md file, MCP")]
    b = title("From logo package to live guide", "How guidelines.online builds a one-page brand guide")
    for i, (t, d) in enumerate(steps):
        x = 40 + i * 184
        b += rect(x, 104, 166, 170, WHITE, stroke=BLUE if i == 3 else LINE, sw=2 if i == 3 else 1)
        ix, iy = x + 24, 128
        if i == 0:
            b += folder_icon(ix, iy, 34) + text(ix + 17, iy + 22, "ZIP", 8, 700, WHITE, "middle")
        elif i == 1:
            for k, c in enumerate([FOREST, CLAY, SAND]): b += circle(ix + 10 + k * 16, iy + 14, 10, c, WHITE, 2)
        elif i == 2:
            b += rect(ix, iy, 38, 28, PANEL, 6, LINE) + line(ix + 8, iy + 10, ix + 30, iy + 10, MUTED, 2) + line(ix + 8, iy + 18, ix + 22, iy + 18, MUTED, 2)
        else:
            b += rect(ix, iy + 2, 92, 24, "#E6F7FD", 12, None) + text(ix + 12, iy + 19, "/yourbrand", 11.5, 600, BLUE)
        b += text(x + 24, 204, f"{i+1}", 13, 700, BLUE)
        b += para(x + 24, 226, t, 20, 14.5, 18, INK, 600)
        b += para(x + 24, 262 if len(t) > 20 else 246, d, 26, 11.5, 15)
        if i < 3: b += arrow(x + 168, 190, x + 182, 190, MUTED, 2)
    return svg(W, 300, b), "Four-step flow: drop your logo package, AI pulls colors and fonts, customize, share one live link with a markdown file and MCP"


def mcp_flow():
    b = title("Your guide, inside your AI tools", "Every guide has a DESIGN.md file and an MCP address")
    b += rect(40, 110, 210, 150, WHITE, stroke=BLUE, sw=2)
    b += text(60, 140, "Brand guide", 15, 600) + logo(60, 158, 22)
    for k, c in enumerate([FOREST, CLAY, SAND]): b += rect(60 + k * 30, 200, 24, 24, c, 5, None)
    b += text(60, 246, "guidelines.online/yourbrand", 10.5, 500, BLUE)
    for j, (t, s) in enumerate([("DESIGN.md", "/yourbrand.md"), ("MCP server", "/yourbrand/mcp")]):
        y = 104 + j * 92
        b += rect(300, y, 190, 70, PANEL, 12, LINE) + text(320, y + 31, t, 15, 600) + text(320, y + 52, s, 11.5, 500, MUTED)
        b += arrow(252, 185, 298, y + 35, MUTED, 1.8)
    for k, t in enumerate(["Claude", "ChatGPT", "Cursor"]):
        y = 104 + k * 58
        b += rect(560, y, 200, 46, WHITE) + circle(584, y + 23, 9, [CLAY, GREEN, INK][k]) + text(604, y + 28, t, 14.5, 600)
        b += arrow(492, 185, 558, y + 23, MUTED, 1.8)
    b += text(760, 290, "They read your logos, colors and voice", 11.5, 400, MUTED, "end")
    return svg(W, 310, b), "Diagram showing a brand guide exported as DESIGN.md and an MCP server that Claude, ChatGPT and Cursor can read"


def logo_package_tree():
    b = title("How to organize a logo package", "One folder per logo version, then color, then use")
    tree = [(0, "folder", "Fieldnote Logo Package"), (1, "folder", "Logo"), (2, "folder", "Full Color"),
            (3, "folder", "Web"), (4, "SVG", "fieldnote-logo-full-color-rgb.svg"), (4, "PNG", "fieldnote-logo-full-color-rgb.png"),
            (3, "folder", "Print"), (4, "PDF", "fieldnote-logo-full-color-cmyk.pdf"), (4, "EPS", "fieldnote-logo-full-color-cmyk.eps"),
            (2, "folder", "Inverted"), (2, "folder", "Black"), (2, "folder", "White"),
            (1, "folder", "Logo Horizontal"), (1, "folder", "Logo Mark"), (1, "folder", "Favicon"), (0, "PDF", "Fieldnote Brand Guidelines.pdf")]
    b += rect(40, 96, 460, 22 + len(tree) * 26, WHITE)
    for i, (d, kind, name) in enumerate(tree):
        x, y = 62 + d * 26, 112 + i * 26
        if kind == "folder":
            b += folder_icon(x, y, 18) + text(x + 26, y + 13, name, 12.5, 600 if d < 2 else 500)
        else:
            col = {"SVG": BLUE, "PNG": GREEN, "PDF": RED, "EPS": CLAY}[kind]
            b += file_icon(x + 2, y - 2, kind, col, 14) + text(x + 26, y + 13, name, 12, 400, MUTED)
    notes = [("Logo versions", "Primary, horizontal, mark, favicon"), ("Color versions", "Full color, inverted, black, white"),
             ("Use", "Web = RGB SVG and PNG. Print = CMYK PDF and EPS"), ("File names", "brand-version-color-mode.ext, no spaces")]
    for i, (t, d) in enumerate(notes):
        y = 104 + i * 96
        b += rect(520, y, 240, 82, PANEL, 12, LINE) + text(540, y + 30, t, 14, 600) + para(540, y + 52, d, 30, 12, 16)
    h = max(140 + len(tree) * 26, 500)
    return svg(W, h, b), "Folder tree of a logo package: logo versions, then color versions, then web and print files in SVG, PNG, PDF and EPS"


def file_formats():
    rows = [("SVG", BLUE, "Websites, apps, UI", "Yes", "Yes"), ("PNG", GREEN, "Social, slides, docs", "No", "Yes"),
            ("PDF", RED, "Print, sharing with printers", "Yes", "Yes"), ("EPS", CLAY, "Older print workflows", "Yes", "Yes"),
            ("JPG", MUTED, "Photos only, never logos", "No", "No")]
    b = title("Which logo file to use", "Vector files scale forever. Raster files don't.")
    hx = [60, 160, 470, 630]
    for t, x in zip(["Format", "Best for", "Scales", "Transparent"], hx):
        b += text(x, 116, t, 12, 700, MUTED)
    for i, (f, c, use, sc, tr) in enumerate(rows):
        y = 128 + i * 52
        b += rect(40, y, 720, 44, WHITE, 10)
        b += file_icon(60, y + 9, f, c, 18) + text(88, y + 28, f, 14, 600)
        b += text(160, y + 28, use, 13.5)
        for x, v in [(470, sc), (630, tr)]:
            b += (checkbadge(x + 10, y + 22, 9) if v == "Yes" else xbadge(x + 10, y + 22, 9))
    return svg(W, 410, b), "Table of logo file formats SVG, PNG, PDF, EPS and JPG, what each is best for, and whether it scales and supports transparency"


def color_modes():
    modes = [("HEX", "#1F4D3A", "Websites and code"), ("RGB", "31 / 77 / 58", "Screens and video"),
             ("CMYK", "60 / 0 / 25 / 70", "Printed materials"), ("HSL", "155 / 43 / 21", "Tints and design systems")]
    b = title("One color, four values", "Each format is for a different job")
    b += rect(40, 100, 120, 160, FOREST, 14, None) + text(56, 244, "Forest", 14, 600, WHITE)
    for i, (m, v, use) in enumerate(modes):
        x, y = 180 + (i % 2) * 292, 100 + (i // 2) * 84
        b += rect(x, y, 280, 72, WHITE) + text(x + 20, y + 30, m, 14, 700, BLUE) + text(x + 80, y + 30, v, 14, 500) + text(x + 20, y + 54, use, 12, 400, MUTED)
    return svg(W, 290, b), "One brand color shown as HEX, RGB, CMYK and HSL values with the job each format is used for"


def kit_vs_guidelines():
    b = title("Brand kit vs brand guidelines", "The kit is the files. The guidelines are the rules for using them.")
    cols = [("Brand kit", "The what", ["Logo files in every format", "Color values", "Font files or links", "Templates and icons"], CLAY),
            ("Brand guidelines", "The how", ["Which logo goes where", "Clear space and sizes", "Color roles and ratios", "Voice, tone and examples"], BLUE)]
    for i, (t, s, items, c) in enumerate(cols):
        x = 40 + i * 370
        b += rect(x, 100, 350, 250, WHITE)
        b += rect(x, 100, 6, 250, c, 3, None)
        b += text(x + 28, 136, t, 18, 600) + text(x + 28, 158, s, 13, 500, c)
        for j, it in enumerate(items):
            b += circle(x + 34, 196 + j * 38, 4, c) + text(x + 48, 201 + j * 38, it, 14)
    return svg(W, 380, b), "Side-by-side comparison of a brand kit, which holds the files, and brand guidelines, which hold the rules"


def voice_sliders():
    dims = [("Funny", "Serious", 0.62), ("Casual", "Formal", 0.3), ("Irreverent", "Respectful", 0.72), ("Enthusiastic", "Matter-of-fact", 0.45)]
    b = title("Place your voice on four scales", "Based on the four dimensions of tone used by UX writers")
    for i, (l, r, v) in enumerate(dims):
        y = 120 + i * 58
        b += text(40, y + 5, l, 14, 500) + text(760, y + 5, r, 14, 500, INK, "end")
        b += rect(200, y - 3, 400, 6, LINE, 3, None)
        b += circle(200 + 400 * v, y, 11, BLUE, WHITE, 3)
    b += text(40, 352, "Fieldnote: warm and plain-spoken, a little playful, never sarcastic.", 13, 500, MUTED)
    return svg(W, 380, b), "Four tone of voice sliders: funny to serious, casual to formal, irreverent to respectful, enthusiastic to matter-of-fact"


def voice_table():
    rows = [("Warm", "Gushing", "We'd love to help you pick a roast.", "OMG you're going to LOVE this!!!"),
            ("Plain-spoken", "Vague", "Ships in 2 days.", "Fast, seamless delivery solutions."),
            ("Confident", "Arrogant", "Our beans are traceable to the farm.", "Simply the best coffee on earth.")]
    b = title("We are / we are not", "Pair each trait with its failure mode, then show both in a sentence")
    hx = [40, 196, 352]
    for t, x in zip(["We are", "We are not", "Example"], hx): b += text(x + 8, 116, t, 12, 700, MUTED)
    for i, (a, n, good, bad) in enumerate(rows):
        y = 128 + i * 76
        b += rect(40, y, 720, 66, WHITE, 10)
        b += text(56, y + 38, a, 15, 600, GREEN) + text(212, y + 38, n, 15, 600, RED)
        b += checkbadge(368, y + 22, 8) + text(384, y + 26, good, 12.5)
        b += xbadge(368, y + 46, 8) + text(384, y + 50, bad, 12.5, 400, MUTED)
    return svg(W, 370, b), "Voice chart pairing traits with what the brand is not, with good and bad example sentences"


def template_outline():
    secs = [("Brand strategy", ["Purpose, vision, values", "Audience and positioning", "Personality, voice, tagline"]),
            ("Logo", ["Primary and alternate versions", "Clear space and minimum size", "Logo don'ts"]),
            ("Color", ["Palette with roles", "HEX, RGB, CMYK, HSL", "Proportions and contrast"]),
            ("Typography", ["Typefaces and weights", "Type scale", "Web and fallback fonts"]),
            ("Imagery and icons", ["Photo style", "Illustration and icons"]),
            ("Voice and tone", ["We are / we are not", "Words we use and avoid"]),
            ("Applications", ["Social, web, print, email", "Templates and downloads"])]
    b = title("Brand guidelines template", "Copy this outline. Each line is one block in your guide.")
    y0 = 104
    for i, (s, items) in enumerate(secs):
        col = 0 if i < 3 else 1
        idx = i if i < 3 else i - 3
        x = 40 + col * 370
        y = y0 + sum(40 + 24 * len(secs[k][1]) for k in range(0 if col == 0 else 3, i))
        b += text(x, y + 20, f"{i+1:02d}", 13, 700, BLUE) + text(x + 34, y + 20, s, 15, 600)
        for j, it in enumerate(items):
            yy = y + 44 + j * 24
            b += rect(x + 34, yy - 12, 14, 14, WHITE, 3, MUTED, 1.3) + text(x + 58, yy, it, 13, 400, INK)
    return svg(W, 500, b), "Brand guidelines template outline with seven sections and checklist items for strategy, logo, color, typography, imagery, voice and applications"


def one_page_layout():
    b = title("The one-page layout", "Everything on one scrolling page, with a section menu up top")
    b += rect(40, 96, 720, 330, WHITE)
    b += rect(40, 96, 720, 30, PANEL, 14, None) + rect(40, 112, 720, 14, PANEL, 0, None)
    for k in range(3): b += circle(62 + k * 16, 111, 5, LINE)
    b += text(64, 168, "Fieldnote", 24, 600) + text(64, 192, "Brand Guidelines", 15, 400, MUTED)
    for k, s in enumerate(["Strategy", "Logos", "Colors", "Type", "Applications"]):
        b += text(460 + (k % 3) * 100, 164 + (k // 3) * 22, s, 12.5, 500, BLUE)
    b += line(64, 214, 736, 214)
    b += text(64, 240, "Logos", 13, 600)
    b += rect(64, 252, 210, 64, PAPER, 8) + logo(84, 272, 22)
    b += rect(286, 252, 210, 64, FOREST, 8, None) + logo(306, 272, 22, PAPER, FOREST, PAPER)
    b += text(520, 240, "Colors", 13, 600)
    for k, c in enumerate([FOREST, CLAY, SAND, INK]): b += rect(520 + k * 54, 252, 46, 64, c, 6, None if c != SAND else None)
    b += text(64, 346, "Typography", 13, 600) + text(64, 392, "Aa", 38, 600) + para(130, 372, "Inter. Headlines SemiBold, body Regular.", 30, 12, 16)
    b += text(400, 346, "Applications", 13, 600)
    for k in range(3): b += rect(400 + k * 114, 358, 104, 52, [SAND, PAPER, FOREST][k], 6, LINE)
    return svg(W, 450, b), "Wireframe of a one-page brand guide with a section menu, logos, colors, typography and applications"


def brand_book_layers():
    b = title("A brand book answers three questions", "Start from the center. Visuals come last.")
    cx, cy = 260, 270
    for r, c, lab in [(170, SAND, "What"), (115, SAGE, "How"), (60, FOREST, "Why")]:
        b += circle(cx, cy, r, c)
    b += text(cx, cy + 6, "Why", 18, 600, WHITE, "middle") + text(cx, cy - 78, "How", 18, 600, WHITE, "middle") + text(cx, cy - 134, "What", 18, 600, INK, "middle")
    items = [("Why", FOREST, "Purpose, vision, values, story"), ("How", SAGE, "Personality, voice, behavior"), ("What", CLAY, "Logo, color, type, imagery")]
    for i, (t, c, d) in enumerate(items):
        y = 150 + i * 90
        b += rect(470, y, 290, 74, WHITE) + rect(470, y, 6, 74, c, 3, None) + text(494, y + 32, t, 16, 600) + text(494, y + 54, d, 12.5, 400, MUTED)
    return svg(W, 470, b), "Concentric circles showing a brand book's why (purpose, values), how (personality, voice) and what (logo, color, type)"


def asset_inventory():
    rows = [("Primary logo", "SVG, PNG, PDF", "Design", "Brand guide", "Mar 2026"), ("Color palette", "HEX, RGB, CMYK", "Design", "Brand guide", "Mar 2026"),
            ("Fonts", "OTF, WOFF2", "Design", "Brand guide", "Jan 2026"), ("Social templates", "Figma, Canva", "Marketing", "Shared drive", "Nov 2026"),
            ("Product photos", "JPG", "Marketing", "Photo library", "Oct 2026"), ("Pitch deck", "Slides", "Sales", "Shared drive", "Dec 2026")]
    hdr = ["Asset", "Formats", "Owner", "Lives in", "Updated"]
    xs = [56, 230, 400, 520, 660]
    b = title("A simple brand asset inventory", "One row per asset, one owner per row")
    b += rect(40, 96, 720, 40 + len(rows) * 42, WHITE)
    for t, x in zip(hdr, xs): b += text(x, 122, t, 12, 700, MUTED)
    for i, r in enumerate(rows):
        y = 136 + i * 42
        b += line(56, y, 744, y)
        for j, (v, x) in enumerate(zip(r, xs)):
            b += text(x, y + 26, v, 13, 600 if j == 0 else 400, INK if j != 3 or v == "Brand guide" else MUTED)
            if j == 3 and v == "Brand guide": b = b[: -len(text(x, y + 26, v, 13, 400, INK))] + text(x, y + 26, v, 13, 600, BLUE)
    return svg(W, 160 + len(rows) * 42, b), "Brand asset inventory table listing each asset, its formats, owner, where it lives and when it was last updated"


def single_source():
    b = title("Scattered files vs one source of truth")
    b += rect(40, 80, 345, 280, WHITE) + text(64, 114, "Before", 16, 600, RED)
    spots = [("Email", 80, 150), ("Shared drive", 210, 140), ("Desktop", 90, 240), ("Chat thread", 230, 230), ("Old agency", 150, 290)]
    for t, x, y in spots:
        b += rect(x, y, 120, 36, PANEL, 18, LINE) + text(x + 60, y + 23, t, 12, 500, INK, "middle")
    b += text(64, 348, "logo_final_v2 (1).png", 11, 500, MUTED)
    b += rect(415, 80, 345, 280, WHITE, stroke=BLUE, sw=2) + text(439, 114, "After", 16, 600, GREEN)
    b += rect(527, 190, 120, 60, "#E6F7FD", 30, None) + text(587, 226, "One link", 14, 700, BLUE, "middle")
    for k, (t, a) in enumerate([("Design", 0), ("Marketing", 1), ("Sales", 2), ("Agencies", 3), ("AI tools", 4)]):
        import math
        ang = -math.pi / 2 + k * 2 * math.pi / 5
        x, y = 587 + 120 * math.cos(ang), 220 + 95 * math.sin(ang)
        b += line(587, 220, x, y, LINE, 1.5) + rect(x - 44, y - 15, 88, 30, WHITE, 15, LINE) + text(x, y + 5, t, 11.5, 600, INK, "middle")
    b += rect(527, 190, 120, 60, "#E6F7FD", 30, None) + text(587, 226, "One link", 14, 700, BLUE, "middle")
    return svg(W, 390, b), "Before and after: brand files scattered across email, drives and desktops versus one link shared with design, marketing, sales, agencies and AI tools"


def touchpoints():
    import math
    b = title("Where consistency shows up", "Every touchpoint should feel like the same brand")
    cx, cy = 400, 270
    pts = ["Website", "Social posts", "Email", "Packaging", "Signage", "Business cards", "Pitch deck", "Ads"]
    for k, t in enumerate(pts):
        ang = -math.pi / 2 + k * 2 * math.pi / len(pts)
        x, y = cx + 270 * math.cos(ang), cy + 140 * math.sin(ang)
        b += line(cx, cy, x, y, LINE, 1.5, "4 5")
        b += rect(x - 64, y - 18, 128, 36, WHITE, 18) + text(x, y + 5, t, 13, 600, INK, "middle")
    b += circle(cx, cy, 56, PAPER, LINE) + mark(cx - 22, cy - 22, 44)
    return svg(W, 450, b), "Brand mark in the center connected to eight touchpoints: website, social posts, email, packaging, signage, business cards, pitch deck and ads"


def inconsistent_vs_consistent():
    b = title("Inconsistent vs consistent", "Same brand, three social posts")
    b += text(40, 112, "Without guidelines", 14, 600, RED) + text(420, 112, "With guidelines", 14, 600, GREEN)
    bad = [("#7A3FF2", "#F2C200", "Georgia"), (CLAY, WHITE, "Courier"), (SAGE, INK, "Inter")]
    for i, (bg, fg, fam) in enumerate(bad):
        x = 40 + i * 120
        b += rect(x, 124, 110, 140, bg, 10, None)
        b += text(x + 12, 160, "New", 16, 700, fg, family=fam) + text(x + 12, 180, "roast!", 16, 700, fg, family=fam)
        b += f'<g transform="rotate({(-6,4,0)[i]} {x+55} {y if False else 230})">{mark(x + 14 + i*20, 214, 20 + i * 6, ["#E0399B", INK, FOREST][i])}</g>'
    for i in range(3):
        x = 420 + i * 120
        bg = [FOREST, PAPER, SAND][i]; fg = PAPER if i == 0 else FOREST
        b += rect(x, 124, 110, 140, bg, 10, LINE if i else None)
        b += text(x + 12, 160, ["New", "Meet", "From"][i], 16, 600, fg) + text(x + 12, 180, ["roast", "Huila", "the farm"][i], 16, 600, fg)
        b += rect(x + 12, 196, 40, 4, CLAY, 2, None)
        b += mark(x + 12, 230, 20, PAPER if i == 0 else FOREST, FOREST if i == 0 else PAPER, CLAY)
    b += text(40, 300, "Different colors, fonts and logos. Reads like three companies.", 12.5, 400, MUTED)
    b += text(420, 300, "Same palette, type and logo. Recognizable at a glance.", 12.5, 400, MUTED)
    return svg(W, 330, b), "Three inconsistent social posts with random colors and fonts next to three consistent posts that share one palette, typeface and logo"


def logo_types():
    b = title("Seven types of logos")
    tiles = ["Wordmark", "Lettermark", "Pictorial mark", "Abstract mark", "Combination", "Emblem", "Mascot"]
    for i, t in enumerate(tiles):
        col, row = i % 4, i // 4
        x, y = 40 + col * 182, 80 + row * 160
        b += rect(x, y, 170, 120, WHITE)
        cx, cy = x + 85, y + 58
        if i == 0: b += text(cx, cy + 8, "fieldnote", 24, 600, FOREST, "middle")
        elif i == 1: b += text(cx, cy + 12, "FN", 34, 700, FOREST, "middle", 2)
        elif i == 2:
            b += f'<path d="M{cx},{cy-26} C{cx+26},{cy-14} {cx+24},{cy+18} {cx},{cy+26} C{cx-24},{cy+18} {cx-26},{cy-14} {cx},{cy-26} Z" fill="{FOREST}"/>' + line(cx, cy - 18, cx, cy + 20, PAPER, 2.5)
        elif i == 3:
            b += circle(cx - 10, cy, 20, FOREST) + circle(cx + 12, cy, 20, CLAY) + f'<circle cx="{cx+1}" cy="{cy}" r="9" fill="{SAND}"/>'
        elif i == 4: b += logo(x + 18, cy - 13, 26)
        elif i == 5:
            b += circle(cx, cy, 34, FOREST) + circle(cx, cy, 28, "none", PAPER, 1.5) + text(cx, cy - 2, "FIELD", 10, 700, PAPER, "middle", 1.5) + text(cx, cy + 12, "NOTE", 10, 700, PAPER, "middle", 1.5)
        else:
            b += circle(cx, cy + 4, 26, CLAY) + circle(cx - 9, cy - 2, 4, INK) + circle(cx + 9, cy - 2, 4, INK) + f'<path d="M{cx-8},{cy+12} Q{cx},{cy+19} {cx+8},{cy+12}" stroke="{INK}" stroke-width="2.5" fill="none" stroke-linecap="round"/>' + circle(cx - 18, cy - 20, 8, CLAY) + circle(cx + 18, cy - 20, 8, CLAY)
        b += text(x, y + 142, t, 13.5, 600)
    return svg(W, 410, b), "Seven types of logos: wordmark, lettermark, pictorial mark, abstract mark, combination mark, emblem and mascot"


def type_anatomy():
    b = title("Type anatomy in one picture")
    base, xh, cap, asc, desc = 250, 182, 150, 140, 292
    for y, lab, c in [(asc, "Ascender", BLUE), (cap, "Cap height", CLAY), (xh, "x-height", GREEN), (base, "Baseline", INK), (desc, "Descender", RED)]:
        dy = {"Ascender": -2, "Cap height": 14}.get(lab, 5)
        b += line(60, y, 600, y, c, 1.3, "5 4") + text(620, y + dy, lab, 13, 600, c)
    b += text(80, base, "Hxdgp", 140, 500, INK, ls=-2)
    b += text(60, 340, "Tracking = space across a word. Kerning = space between two letters. Leading = space between lines.", 12.5, 400, MUTED)
    return svg(W, 370, b), "Type anatomy showing ascender, cap height, x-height, baseline and descender on the letters Hxdgp"


def tools_matrix():
    tools = ["Guidelines.online", "Brand portal (Frontify, Standards)", "Design file (Figma, Canva)", "Slides or PDF", "Docs (Notion)"]
    crit = ["Live link", "Copy values", "Logo downloads", "Built in minutes", "AI ready (.md, MCP)"]
    score = [[2, 2, 2, 2, 2], [2, 2, 2, 0, 1], [1, 1, 1, 1, 0], [0, 0, 0, 1, 0], [2, 1, 1, 1, 1]]
    b = title("Ways to make a brand guide, compared", "Full dot = strong, half = possible with work, empty = not really")
    for j, c in enumerate(crit): b += para(330 + j * 88, 104, c, 12, 11, 13, MUTED, 600, "middle")
    for i, t in enumerate(tools):
        y = 140 + i * 50
        b += rect(40, y, 720, 42, WHITE if i else "#E6F7FD", 10, LINE if i else BLUE)
        b += text(58, y + 26, t, 13, 600 if i == 0 else 500)
        for j, s in enumerate(score[i]):
            cx = 330 + j * 88
            if s == 2: b += circle(cx, y + 21, 8, BLUE)
            elif s == 1: b += circle(cx, y + 21, 8, WHITE, BLUE, 1.6) + f'<path d="M{cx},{y+13} A8,8 0 0,1 {cx},{y+29} Z" fill="{BLUE}"/>'
            else: b += circle(cx, y + 21, 8, WHITE, LINE, 1.6)
    return svg(W, 410, b), "Comparison matrix of ways to make a brand guide, rated on live link, copyable values, logo downloads, speed and AI readiness"


def ecosystem():
    steps = [("Strategy", "Why you exist"), ("Identity", "Logo, color, type"), ("Guidelines", "Rules for using it"), ("Assets", "Files and templates"), ("Touchpoints", "Everything people see")]
    b = title("Where brand guidelines fit")
    for i, (t, d) in enumerate(steps):
        x = 40 + i * 146
        hl = t == "Guidelines"
        b += rect(x, 86, 132, 100, "#E6F7FD" if hl else WHITE, 14, BLUE if hl else LINE, 2 if hl else 1)
        b += text(x + 66, 128, t, 15, 600, BLUE if hl else INK, "middle") + text(x + 66, 152, d, 11.5, 400, MUTED, "middle")
        if i < 4: b += arrow(x + 134, 136, x + 144, 136, MUTED, 2)
    return svg(W, 216, b), "Flow from brand strategy to identity, guidelines, assets and touchpoints, with guidelines highlighted"


def who_uses():
    people = [("Designers", "Logo files, spacing, type scale"), ("Marketers", "Voice, colors, templates"), ("Developers", "HEX values, fonts, tokens"),
              ("Sales", "Decks, one-pagers, logo use"), ("Agencies", "Everything, on day one"), ("AI tools", "DESIGN.md and MCP")]
    b = title("Who uses brand guidelines", "And what each person looks for first")
    for i, (t, d) in enumerate(people):
        col, row = i % 3, i // 3
        x, y = 40 + col * 245, 100 + row * 104
        b += rect(x, y, 230, 88) + circle(x + 32, y + 44, 16, [BLUE, CLAY, FOREST, SAGE, INK, BLUE][i]) + text(x + 32, y + 50, t[0], 15, 700, WHITE, "middle")
        b += text(x + 60, y + 38, t, 14, 600) + para(x + 60, y + 58, d, 24, 11.5, 15)
    return svg(W, 330, b), "Six groups who use brand guidelines and what they look for: designers, marketers, developers, sales, agencies and AI tools"


def great_guides():
    items = [("Show, don't tell", "Real examples beat rules"), ("Explain the why", "Rules with reasons get followed"), ("Easy to copy", "Values and files one click away"),
             ("Real scenarios", "Social, email, slides, signage"), ("Designed well", "The guide is a brand touchpoint too"), ("Kept current", "Dated, owned, updated")]
    b = title("What the best brand guidelines have in common")
    for i, (t, d) in enumerate(items):
        col, row = i % 3, i // 3
        x, y = 40 + col * 245, 84 + row * 104
        b += rect(x, y, 230, 88) + text(x + 22, y + 36, f"{i+1}", 18, 700, BLUE) + text(x + 48, y + 36, t, 14.5, 600) + para(x + 48, y + 58, d, 26, 12, 16)
    return svg(W, 310, b), "Six things great brand guidelines share: they show examples, explain why, make values easy to copy, cover real scenarios, are well designed and kept current"


ALL = {f.__name__: f for f in [anatomy, static_vs_live, process, strategy_framework, logo_variations, clear_space, color_spec, color_ratio,
                               type_scale, logo_donts, workflow_app, mcp_flow, logo_package_tree, file_formats, color_modes, kit_vs_guidelines,
                               voice_sliders, voice_table, template_outline, one_page_layout, brand_book_layers, asset_inventory, single_source,
                               touchpoints, inconsistent_vs_consistent, logo_types, type_anatomy, tools_matrix, ecosystem, who_uses, great_guides]}
