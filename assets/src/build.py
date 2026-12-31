"""Draws the pictures in the profile README.

Every picture comes in four versions: light and dark, wide and narrow (phone).
Text is drawn as outlines, so it looks the same on every device.

    pip install fonttools uharfbuzz
    python assets/src/build.py path/to/fonts

The fonts folder holds IBM Plex Sans (SIL Open Font License) as
plex-sans-400.ttf, plex-sans-500.ttf and plex-sans-600.ttf.
Numbers come from data.json, which names the source of each one.
"""
import json
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).parent
OUT = HERE.parent
FONTS = Path(sys.argv[1])
DATA = json.loads((HERE / "data.json").read_text())

THEMES = {
    "light": dict(bg="#ffffff", ink="#1b1f24", sub="#59636e", line="#d1d9e0",
                  dot="#8c959f", mark="#c2410c", wash="#fbeee7"),
    "dark": dict(bg="#0d1117", ink="#f0f6fc", sub="#9aa4af", line="#3d444d",
                 dot="#7d8590", mark="#ff8a4c", wash="#2a1a12"),
}


class Face:
    def __init__(self, weight):
        path = FONTS / f"plex-sans-{weight}.ttf"
        self.tt = TTFont(path)
        self.glyphs = self.tt.getGlyphSet()
        self.order = self.tt.getGlyphOrder()
        self.upm = self.tt["head"].unitsPerEm
        self.hb = hb.Font(hb.Face(path.read_bytes()))

    def shape(self, s):
        buf = hb.Buffer()
        buf.add_str(s)
        buf.guess_segment_properties()
        hb.shape(self.hb, buf, {"kern": True, "liga": True})
        return list(zip(buf.glyph_infos, buf.glyph_positions))

    def width(self, s, size):
        return sum(p.x_advance for _, p in self.shape(s)) * size / self.upm


FACE = {w: Face(w) for w in (400, 500, 600)}


def text(x, y, s, size, fill, weight=400, anchor="start"):
    face = FACE[weight]
    k = size / face.upm
    if anchor != "start":
        w = face.width(s, size)
        x -= w if anchor == "end" else w / 2
    pen = SVGPathPen(face.glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for info, pos in face.shape(s):
        t = TransformPen(pen, (k, 0, 0, -k, x + pos.x_offset * k, y - pos.y_offset * k))
        face.glyphs[face.order[info.codepoint]].draw(t)
        x += pos.x_advance * k
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def line(x1, y1, x2, y2, stroke, w=1.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}"{d}/>'


def dot(x, y, r, fill, opacity=1, stroke=None):
    s = f' stroke="{stroke}" stroke-width="2.5"' if stroke else ""
    o = f' fill-opacity="{opacity}"' if opacity != 1 else ""
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"{o}{s}/>'


def svg(w, h, body, c, title, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
            f'<title>{title}</title>{style}'
            f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="1.5"/>'
            + "".join(body) + "</svg>\n")


# ---------------------------------------------------------------- header

def header(c, narrow):
    facts = DATA["header"]["facts"]
    w = 680 if narrow else 1200
    pad = 40 if narrow else 56
    b = []
    if narrow:
        h = 1118
        b += [text(pad, 104, "Kidus Berhanu", 74, c["ink"], 600),
              text(pad, 154, "Senior Systems Engineer", 34, c["sub"]),
              text(pad, 222, "I build AI, iPhone and trading", 34, c["ink"], 500),
              text(pad, 266, "software, and publish how well", 34, c["ink"], 500),
              text(pad, 310, "it works.", 34, c["ink"], 500)]
        y = 352
        for f in facts:
            b += [line(pad, y, w - pad, y, c["line"]),
                  text(pad, y + 78, f["figure"], 60, c["mark"], 600),
                  *[text(pad, y + 120 + k * 34, t, 26, c["ink"]) for k, t in enumerate(f["label"])],
                  text(pad, y + 226, f["project"], 25, c["sub"])]
            y += 252
    else:
        h = 498
        b += [text(pad, 118, "Kidus Berhanu", 84, c["ink"], 600),
              text(pad, 166, "Senior Systems Engineer", 32, c["sub"]),
              text(pad, 226, "I build AI, iPhone and trading software, and publish how well it works.", 28, c["ink"], 500)]
        gap = 40
        cw = (w - 2 * pad - 2 * gap) / 3
        for i, f in enumerate(facts):
            x = pad + i * (cw + gap)
            b += [line(x, 266, x + cw, 266, c["line"]),
                  text(x, 330, f["figure"], 56, c["mark"], 600)]
            b += [text(x, 364 + k * 27, t, 20, c["ink"]) for k, t in enumerate(f["label"])]
            b.append(text(x, 455, f["project"], 20, c["sub"]))
    return svg(w, h, b, c, "Kidus Berhanu, Senior Systems Engineer")


# ---------------------------------------------------------------- TRIBE BCI

def tribe(c, narrow):
    d = DATA["tribe"]
    rows = d["rows"]
    w = 680 if narrow else 1200
    pad = 40 if narrow else 56
    b = []
    if narrow:
        b += [text(pad, 70, "It picks the right word 95% of", 38, c["ink"], 600),
              text(pad, 116, "the time", 38, c["ink"], 600),
              text(pad, 160, "Four possible words, so guessing gets 25%.", 27, c["sub"]),
              text(pad, 196, "Each dot is a person, the line the average.", 27, c["sub"])]
        x0, x1, y, step, h = pad + 6, w - pad - 6, 316, 138, 706
    else:
        b += [text(pad, 74, "It picks the right word 95% of the time", 36, c["ink"], 600),
              text(pad, 112, "How often it picked the right one of four words. Each dot is one person, the short line the average.", 23, c["sub"])]
        x0, x1, y, step, h = 440, 1010, 200, 84, 486
    X = lambda v: x0 + (x1 - x0) * v / 100
    first, last = y, y + step * (len(rows) - 1)
    top = first - (24 if narrow else 40)
    bottom = last + (34 if narrow else 40)
    spans = [(y + i * step - 24, y + i * step + 24) for i in range(len(rows))] if narrow else [(top, bottom)]
    b += [line(X(d["chance"]), t, X(d["chance"]), u, c["sub"], 2.5, "3 6") for t, u in spans]
    small = 25 if narrow else 20
    b.append(text(X(25), bottom + small + 6, "guessing gets 25%", small, c["sub"], 400, "middle"))
    b.append(text(X(100), bottom + small + 6, "100%", small, c["sub"], 400, "end" if narrow else "middle"))
    for i, r in enumerate(rows):
        yy = y + i * step
        hot = r.get("lead")
        col = c["mark"] if hot else c["ink"]
        b.append(line(x0, yy, x1, yy, c["line"], 1.5))
        if narrow:
            b.append(text(pad, yy - 38, r["name"], 28, c["ink"], 500))
            b.append(text(w - pad, yy - 36, f'{r["mean"]:.1f}%', 38, col, 600, "end"))
        else:
            b.append(text(pad, yy - 3, r["name"], 24, c["ink"], 500))
            b.append(text(pad, yy + 24, r["how"], 20, c["sub"]))
            b.append(text(w - pad, yy + 13, f'{r["mean"]:.1f}%', 36, col, 600, "end"))
        if "people" in r:
            b += [dot(X(v), yy, 8, c["mark"] if hot else c["dot"], 0.45) for v in r["people"]]
        b.append(line(X(r["mean"]), yy - 17, X(r["mean"]), yy + 17, col, 5))
    return svg(w, h, b, c, "TRIBE BCI results")


# ---------------------------------------------------------------- OMNI MESH

def phone(x, y, w, h, c, lines):
    b = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="{c["bg"]}" stroke="{c["ink"]}" stroke-width="3.5"/>',
         f'<rect x="{x+w/2-22}" y="{y+16}" width="44" height="9" rx="4.5" fill="{c["ink"]}"/>']
    for kind, dy, ww in lines:
        bw = (w - 44) * ww
        bx = x + 22 if kind == "in" else x + w - 22 - bw
        fill = c["line"] if kind == "in" else c["mark"]
        b.append(f'<rect x="{bx:.1f}" y="{y+dy}" width="{bw:.1f}" height="26" rx="13" fill="{fill}"/>')
    return b


def omni(c, narrow):
    layers = DATA["omni"]["layers"]
    w = 680 if narrow else 1200
    pad = 40 if narrow else 56
    b = []
    left = [("out", 52, .72), ("in", 90, .6), ("out", 128, .5), ("in", 166, .78)]
    right = [("in", 52, .72), ("out", 90, .6), ("in", 128, .5), ("out", 166, .78)]
    if narrow:
        h = 740
        b += [text(pad, 70, "Straight from phone to phone", 38, c["ink"], 600),
              text(pad, 114, "No internet and no account needed.", 27, c["sub"])]
        pw, ph, py = 150, 232, 156
        b += phone(pad + 20, py, pw, ph, c, left) + phone(w - pad - 20 - pw, py, pw, ph, c, right)
        a, z, my = pad + 20 + pw + 16, w - pad - 20 - pw - 16, py + ph / 2
        for k in (-1, 0, 1):
            b.append(line(a, my + k * 22, z, my + k * 22, c["mark"], 4, "2 11" if k else None))
        b.append(text(w / 2, my - 52, "Bluetooth", 25, c["sub"], 400, "middle"))
        b.append(text(w / 2, my + 68, "and Wi-Fi", 25, c["sub"], 400, "middle"))
        y = 458
        for name, how in layers:
            b += [line(pad, y - 34, w - pad, y - 34, c["line"]),
                  text(pad, y + 4, name, 29, c["ink"], 500), text(pad, y + 40, how, 25, c["sub"])]
            y += 98
    else:
        h = 440
        b += [text(pad, 74, "Messages go straight from phone to phone, with no internet", 36, c["ink"], 600),
              text(pad, 112, "You don't need an account either. This is how each thing you send is protected:", 23, c["sub"])]
        pw, ph, py = 150, 232, 160
        lx, rx = pad, w - pad - pw
        b += phone(lx, py, pw, ph, c, left) + phone(rx, py, pw, ph, c, right)
        a, z = lx + pw + 22, rx - 22
        for i, (name, how) in enumerate(layers):
            yy = py + 48 + i * 76
            b += [text(a + 6, yy - 12, name, 24, c["ink"], 500), text(z - 6, yy - 12, how, 21, c["sub"], 400, "end"),
                  line(a, yy + 4, z, yy + 4, c["mark"], 3.5), dot(a, yy + 4, 6, c["mark"]), dot(z, yy + 4, 6, c["mark"])]
    return svg(w, h, b, c, "How OMNI MESH connects two phones")


# ---------------------------------------------------------------- Kalshi

def kalshi(c, narrow):
    d = DATA["kalshi"]
    rows = d["rows"]
    w = 680 if narrow else 1200
    pad = 40 if narrow else 56
    top_v = 0.25
    b = []
    if narrow:
        h = 836
        b += [text(pad, 70, "Market prices still predict", 38, c["ink"], 600),
              text(pad, 116, "better than my AI models", 38, c["ink"], 600),
              text(pad, 160, "So they only practice, with no real money.", 27, c["sub"]),
              text(pad, 196, "Shorter bars mean better predictions.", 27, c["sub"])]
        x0, x1, y, step, size, ky = pad, w - pad - 90, 310, 164, 25, 250
    else:
        h = 560
        b += [text(pad, 74, "Market prices still predict better than my AI models", 36, c["ink"], 600),
              text(pad, 112, "So they only practice, and other strategies place the real trades. Shorter bars are better.", 23, c["sub"])]
        x0, x1, y, step, size, ky = 440, 1060, 218, 104, 20, 160
    X = lambda v: x0 + (x1 - x0) * v / top_v
    kx = x0
    for word, col in (("market's error", c["dot"]), ("my model's error", c["mark"])):
        b += [f'<rect x="{kx:.1f}" y="{ky-size*.75:.1f}" width="{size:.1f}" height="{size*.8:.1f}" rx="3" fill="{col}"/>',
              text(kx + size * 1.45, ky, word, size, c["sub"])]
        kx += size * 1.45 + FACE[400].width(word, size) + 34
    for i, r in enumerate(rows):
        yy = y + i * step
        if narrow:
            b += [text(pad, yy, r["name"], 28, c["ink"], 500), text(w - pad, yy, f'{r["n"]:,} predictions', 25, c["sub"], 400, "end")]
            t, bh = yy + 20, 34
        else:
            b += [text(pad, yy - 2, r["name"], 24, c["ink"], 500), text(pad, yy + 23, r["how"], 20, c["sub"]),
                  text(pad, yy + 47, f'{r["n"]:,} predictions', 20, c["sub"])]
            t, bh = yy - 20, 28
        for k, (v, col, wt, ink) in enumerate(((r["market"], c["dot"], 500, c["ink"]), (r["mine"], c["mark"], 600, c["mark"]))):
            top = t + k * (bh + 4)
            b += [f'<rect x="{x0}" y="{top}" width="{X(v)-x0:.1f}" height="{bh}" rx="4" fill="{col}"/>',
                  text(X(v) + 12, top + bh / 2 + size * .36, f"{v:.3f}", size, ink, wt)]
    b.append(text(pad, h - 34, f'An error of 0 would mean every prediction was perfect. Scores on {d["as_of"]}.' if not narrow else f'An error of 0 is perfect. {d["as_of"]}.', 25 if narrow else 20, c["sub"]))
    return svg(w, h, b, c, "Forecast error of the market price and of my models")


# ---------------------------------------------------------------- thrifthand

def cell(cx, cy, kind, size, c):
    word = {"go": "goes ahead", "ask": "asks you", "you": "only you"}[kind]
    w = FACE[500].width(word, size) + size * 1.3
    h = size * 1.9
    if kind == "go":
        return [text(cx, cy + size * .35, word, size, c["sub"], 400, "middle")]
    fill, stroke, ink = (c["mark"], c["mark"], c["bg"]) if kind == "ask" else ("none", c["ink"], c["ink"])
    return [f'<rect x="{cx-w/2:.1f}" y="{cy-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h/2:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>',
            text(cx, cy + size * .35, word, size, ink, 500, "middle")]


def thrifthand(c, narrow):
    d = DATA["thrifthand"]
    w = 680 if narrow else 1200
    pad = 40 if narrow else 56
    b = []
    if narrow:
        h = 672
        b += [text(pad, 70, "You choose when it asks you", 38, c["ink"], 600),
              text(pad, 114, "Three settings, from careful to hands-off.", 27, c["sub"])]
        cols, head, y, step, size = [pad + 75 + i * 150 for i in range(4)], 172, 276, 142, 23
    else:
        h = 470
        b += [text(pad, 74, "You choose when it has to ask you first", 36, c["ink"], 600),
              text(pad, 112, "There are three settings. Each row shows what it may do on its own, and when it stops to ask.", 23, c["sub"])]
        cols, head, y, step, size = [500 + i * 194 for i in range(4)], 170, 254, 78, 21
    for x, (one, two) in zip(cols, d["steps"]):
        b += [text(x, head, one, size, c["ink"], 500, "middle"), text(x, head + size * 1.25, two, size, c["ink"], 500, "middle")]
    for i, r in enumerate(d["levels"]):
        yy = y + i * step
        if narrow:
            b += [line(pad, yy - 36, w - pad, yy - 36, c["line"]),
                  text(pad, yy + 4, r["name"], 28, c["ink"], 500), text(w - pad, yy + 3, r["how"], 23, c["sub"], 400, "end")]
            cy = yy + 54
        else:
            b += [line(pad, yy - 38, w - pad, yy - 38, c["line"]),
                  text(pad, yy - 3, r["name"], 24, c["ink"], 500), text(pad, yy + 24, r["how"], 20, c["sub"])]
            cy = yy + 3
        for x, kind in zip(cols, r["cells"]):
            b += cell(x, cy, kind, size, c)
    return svg(w, h, b, c, "thrifthand permission levels")


for name, draw in dict(header=header, tribe=tribe, omni=omni, kalshi=kalshi, thrifthand=thrifthand).items():
    for theme, colours in THEMES.items():
        for narrow in (False, True):
            f = OUT / f'{name}-{theme}{"-phone" if narrow else ""}.svg'
            f.write_text(draw(colours, narrow))
            print(f.name, f.stat().st_size)
