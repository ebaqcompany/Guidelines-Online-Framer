"""Small helpers for drawing the blog's original SVG illustrations."""
from xml.sax.saxutils import escape

INK = "#1E1E1E"; MUTED = "#6B6B6B"; LINE = "#E2E2E2"; PANEL = "#F6F6F4"; WHITE = "#FFFFFF"
BLUE = "#00AFEC"; RED = "#E5484D"; GREEN = "#2E9E62"
# Demo brand used in diagrams: "Fieldnote"
FOREST = "#1F4D3A"; CLAY = "#C8643B"; SAND = "#E9DFCC"; PAPER = "#FAF8F4"; SAGE = "#8FAF9A"
FONT = "Inter"


def svg(w, h, body, bg=PANEL, radius=24):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect width="{w}" height="{h}" rx="{radius}" fill="{bg}"/>{body}</svg>')


def text(x, y, s, size=14, weight=400, fill=INK, anchor="start", ls=0, family=FONT, italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}"{st}>{escape(str(s))}</text>')


def rect(x, y, w, h, fill=WHITE, rx=14, stroke=LINE, sw=1, extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{st} {extra}/>'


def line(x1, y1, x2, y2, stroke=LINE, sw=1.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"{d}/>'


def circle(cx, cy, r, fill=WHITE, stroke=None, sw=1.5):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"{st}/>'


def arrow(x1, y1, x2, y2, color=MUTED, sw=2):
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = 9
    p1 = (x2 - L * math.cos(a - 0.45), y2 - L * math.sin(a - 0.45))
    p2 = (x2 - L * math.cos(a + 0.45), y2 - L * math.sin(a + 0.45))
    return (line(x1, y1, x2, y2, color, sw) +
            f'<path d="M{p1[0]:.1f},{p1[1]:.1f} L{x2},{y2} L{p2[0]:.1f},{p2[1]:.1f}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')


def g(body, tx=0, ty=0, extra=""):
    return f'<g transform="translate({tx},{ty})" {extra}>{body}</g>'


def mark(x, y, s, bg=FOREST, fg=PAPER, accent=CLAY):
    """Fieldnote logo mark: rounded square with a stylised f and a dot."""
    u = s / 10
    return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{2.4*u:.2f}" fill="{bg}"/>'
            f'<rect x="{x+3.2*u:.2f}" y="{y+2.4*u:.2f}" width="{1.5*u:.2f}" height="{5.4*u:.2f}" rx="{0.75*u:.2f}" fill="{fg}"/>'
            f'<rect x="{x+3.2*u:.2f}" y="{y+2.4*u:.2f}" width="{4*u:.2f}" height="{1.5*u:.2f}" rx="{0.75*u:.2f}" fill="{fg}"/>'
            f'<rect x="{x+3.2*u:.2f}" y="{y+4.7*u:.2f}" width="{2.9*u:.2f}" height="{1.4*u:.2f}" rx="{0.7*u:.2f}" fill="{fg}"/>'
            f'<circle cx="{x+6.9*u:.2f}" cy="{y+7.1*u:.2f}" r="{0.8*u:.2f}" fill="{accent}"/>')


def wordmark(x, y, size, fill=FOREST):
    return text(x, y, "fieldnote", size, 600, fill, ls=-0.02 * size)


def logo(x, y, h, mark_bg=FOREST, mark_fg=PAPER, word=FOREST, accent=CLAY):
    """Horizontal logo: mark + wordmark. (x,y) top-left, h = mark height."""
    return mark(x, y, h, mark_bg, mark_fg, accent) + wordmark(x + h * 1.28, y + h * 0.74, h * 0.82, word)


def logo_stacked(cx, y, h, mark_bg=FOREST, mark_fg=PAPER, word=FOREST, accent=CLAY):
    return mark(cx - h / 2, y, h, mark_bg, mark_fg, accent) + text(cx, y + h * 1.75, "fieldnote", h * 0.5, 600, word, "middle", -0.01 * h)


def xbadge(cx, cy, r=11):
    return circle(cx, cy, r, RED) + line(cx - 4, cy - 4, cx + 4, cy + 4, WHITE, 2.2) + line(cx + 4, cy - 4, cx - 4, cy + 4, WHITE, 2.2)


def checkbadge(cx, cy, r=11):
    return circle(cx, cy, r, GREEN) + f'<path d="M{cx-5},{cy} L{cx-1.5},{cy+3.5} L{cx+5},{cy-4}" fill="none" stroke="{WHITE}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'


def folder_icon(x, y, w=22, color=BLUE):
    h = w * 0.78
    return (f'<path d="M{x},{y+3} q0,-3 3,-3 h{w*0.32} l{w*0.1},{w*0.12} h{w*0.5} q3,0 3,3 v{h-3} q0,3 -3,3 h{-(w-0)} q-3,0 -3,-3 z" fill="{color}" opacity="0.9"/>')


def file_icon(x, y, ext, color=MUTED, w=18):
    h = w * 1.25
    return (f'<path d="M{x},{y} h{w*0.65} l{w*0.35},{w*0.35} v{h-w*0.35} h{-w} z" fill="{WHITE}" stroke="{color}" stroke-width="1.4" stroke-linejoin="round"/>'
            + text(x + w / 2, y + h - 4, ext, 6.5, 700, color, "middle"))


def wrap(s, n):
    words, lines, cur = s.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur: lines.append(cur)
    return lines


def para(x, y, s, n, size=13, lh=18, fill=MUTED, weight=400, anchor="start"):
    return "".join(text(x, y + i * lh, l, size, weight, fill, anchor) for i, l in enumerate(wrap(s, n)))
