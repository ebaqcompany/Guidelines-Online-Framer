"""Render blog images: diagrams, screenshot crops, covers. Run: python3 build_images.py"""
import io, os, sys
import cairosvg
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from illustrations import ALL
from svgkit import INK, MUTED, BLUE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "guidelines.online", "blog", "images")
SHOTS = "/mnt/project-files/screenshots"
os.makedirs(OUT, exist_ok=True)

def diagram_png(name, scale=2):
    s, alt = ALL[name]()
    im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), scale=scale))).convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    return Image.alpha_composite(bg, im).convert("RGB"), alt

def save_webp(im, name, q=84):
    p = os.path.join(OUT, name + ".webp")
    im.save(p, "WEBP", quality=q, method=6)
    return p

SHOT_CROPS = {
    "shot-savory-overview": ("22-37-43-415Z", (0, 0, 1372, 770)),
    "shot-savory-colors": ("22-38-07-771Z", (0, 0, 1372, 600)),
    "shot-savory-type": ("22-38-17-972Z", (0, 0, 1372, 700)),
    "shot-savory-donts": ("22-38-24-052Z", (0, 0, 1372, 440)),
    "shot-savory-merch": ("22-38-30-326Z", (700, 112, 1345, 475)),
    "shot-savory-social": ("22-38-30-326Z", (30, 498, 676, 862)),
    "shot-nextdim-overview": ("22-38-47-320Z", (0, 0, 1372, 820)),
    "shot-nextdim-colors": ("22-38-53-655Z", (0, 0, 1372, 560)),
    "shot-nextdim-apps": ("22-39-00-247Z", (0, 0, 1372, 868)),
    "shot-nextdim-donts": ("22-39-08-653Z", (0, 0, 1372, 470)),
    "shot-ventur-logos": ("22-39-18-488Z", (0, 0, 1372, 760)),
    "shot-ventur-apps": ("22-39-24-425Z", (0, 500, 1372, 868)),
    "shot-landing": ("22-39-36-276Z", (0, 0, 1372, 868)),
    "shot-savory-md": ("22-39-44-708Z", (0, 0, 1372, 740)),
    "shot-wingnut-logos": ("22-41-59-055Z", (0, 0, 1372, 740)),
    "shot-wingnut-colors": ("22-42-08-819Z", (0, 0, 1372, 610)),
    "shot-wingnut-brochure": ("22-42-11-018Z", (700, 112, 1345, 541)),
    "shot-mcp-docs": ("22-42-20-773Z", (250, 130, 1125, 868)),
}

COVERS = {
    "what-are-brand-guidelines": ("Basics", "What are brand guidelines?", "anatomy"),
    "how-to-create-brand-guidelines": ("Guide", "How to create brand guidelines in 7 steps", "process"),
    "brand-guidelines-template": ("Template", "Brand guidelines template", "template_outline"),
    "brand-guidelines-examples": ("Examples", "Brand guidelines examples worth studying", "great_guides"),
    "brand-guidelines": ("Complete guide", "Brand guidelines: the complete guide", "ecosystem"),
    "brand-identity-guidelines": ("Visual identity", "Brand identity guidelines", "logo_variations"),
    "brand-kit": ("Brand kit", "What is a brand kit?", "logo_package_tree"),
    "brand-style-guide": ("Style guide", "How to write a brand style guide", "voice_sliders"),
    "brand-book": ("Brand book", "What is a brand book?", "brand_book_layers"),
    "brand-assets": ("Brand assets", "Brand assets and how to manage them", "asset_inventory"),
    "brand-consistency": ("Consistency", "Brand consistency: how to keep it", "inconsistent_vs_consistent"),
    "branding-glossary": ("Glossary", "Branding glossary: terms explained", "logo_types"),
    "style-guide-generator": ("Tools", "Style guide generator", "workflow_app"),
    "brand-guide-creator": ("Tools", "Brand guide creator tools compared", "tools_matrix"),
}

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def wrap_title(t, size, maxw):
    # rough width estimate for Inter semibold
    words, lines, cur = t.split(), [], ""
    for w in words:
        nxt = (cur + " " + w).strip()
        if len(nxt) * size * 0.56 > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = nxt
    lines.append(cur)
    return lines

LOGO = None
def site_logo(height=40):
    global LOGO
    if LOGO is None:
        p = os.path.join(ROOT, "framerusercontent.com", "images", "CLSoe4YF8B6FgXmFjLcXJPxNSf0.svg")
        png = cairosvg.svg2png(url=p, output_height=height * 2)
        LOGO = Image.open(io.BytesIO(png)).convert("RGBA")
    return LOGO

def cover(slug):
    cat, title, diag = COVERS[slug]
    W, H = 1200, 630
    size = 60
    lines = wrap_title(title, size, 560)
    if len(lines) > 3:
        size = 50; lines = wrap_title(title, size, 560)
    lh = size * 1.12
    block = len(lines) * lh
    y0 = (H - block) / 2 + 20
    tspans = "".join(f'<text x="72" y="{y0 + i * lh + size * 0.8:.0f}" font-family="Inter" font-size="{size}" font-weight="600" fill="{INK}" letter-spacing="-1.5">{esc(l)}</text>' for i, l in enumerate(lines))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">
<rect width="{W}" height="{H}" fill="#F1F1F1"/>
<circle cx="1120" cy="-40" r="260" fill="#E3F6FD"/>
<rect x="72" y="{y0 - 56:.0f}" width="{len(cat) * 10.5 + 32:.0f}" height="34" rx="17" fill="#FFFFFF" stroke="#E2E2E2"/>
<circle cx="90" cy="{y0 - 39:.0f}" r="5" fill="{BLUE}"/>
<text x="102" y="{y0 - 33:.0f}" font-family="Inter" font-size="16" font-weight="600" fill="{INK}">{esc(cat)}</text>
{tspans}
<text x="72" y="{H - 52}" font-family="Inter" font-size="18" font-weight="500" fill="{MUTED}">guidelines.online/blog</text>
</svg>'''
    base = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert("RGB")
    # diagram card on the right
    d, _ = diagram_png(diag, scale=1)
    tw = 470
    th = int(d.height * tw / d.width)
    if th > 470:
        th = 470; tw = int(d.width * th / d.height)
    d = d.resize((tw, th), Image.LANCZOS)
    pad = 14
    card = Image.new("RGB", (tw + pad * 2, th + pad * 2), "white")
    card.paste(d, (pad, pad))
    mask = Image.new("L", card.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, card.width - 1, card.height - 1), 22, fill=255)
    x = W - card.width - 64; y = (H - card.height) // 2
    shadow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shadow).rounded_rectangle((x, y + 10, x + card.width, y + card.height + 10), 22, fill=60)
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    base = Image.composite(Image.new("RGB", (W, H), (190, 190, 190)), base, shadow)
    base.paste(card, (x, y), mask)
    ImageDraw.Draw(base).rounded_rectangle((x, y, x + card.width - 1, y + card.height - 1), 22, outline=(226, 226, 226), width=2)
    # site logo top-left
    lg = site_logo(30)
    base.paste(lg, (72, 56), lg)
    save_webp(base, slug + "-cover", 86)
    base.save(os.path.join(OUT, slug + "-cover.jpg"), "JPEG", quality=86, optimize=True, progressive=True)

if __name__ == "__main__":
    what = sys.argv[1:] or ["diagrams", "shots", "covers"]
    if "diagrams" in what:
        for n in ALL:
            im, _ = diagram_png(n)
            save_webp(im, n)
        print("diagrams", len(ALL))
    if "shots" in what:
        for name, (stamp, box) in SHOT_CROPS.items():
            im = Image.open(os.path.join(SHOTS, f"page-2026-12-13T{stamp}.png")).convert("RGB").crop(box)
            save_webp(im, name, 82)
        print("shots", len(SHOT_CROPS))
    if "covers" in what:
        for s in COVERS:
            cover(s)
        print("covers", len(COVERS))
