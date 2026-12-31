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
import math
import random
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

def funnel(x0, x1, mid, amp, c, dot_r):
    """A running average and its 95% interval closing in as evidence adds up.

    Simulated, for illustration: 260 draws with a fixed seed.
    """
    rng = random.Random(41)
    n, total, sq, pts = 260, 0.0, 0.0, []
    for i in range(1, n + 1):
        v = rng.gauss(0, 1)
        total += v
        sq += v * v
        if i >= 4:
            m = total / i
            sd = math.sqrt(max(sq / i - m * m, 0.25))
            half = 1.96 * sd / math.sqrt(i)
            t = (i - 4) / (n - 4)
            pts.append((x0 + (x1 - x0) * t ** 0.8, v, m, half))
    y = lambda v: mid - max(-1.55, min(1.55, v)) * amp
    up = " ".join(f"{x:.1f},{y(m+h):.1f}" for x, _, m, h in pts)
    dn = " ".join(f"{x:.1f},{y(m-h):.1f}" for x, _, m, h in reversed(pts))
    mean = " ".join(f"{x:.1f},{y(m):.1f}" for x, _, m, _ in pts)
    b = [f'<polygon points="{up} {dn}" fill="{c["wash"]}"/>']
    b += [dot(x, y(v * 0.62), dot_r, c["dot"], 0.55) for x, v, _, _ in pts]
    b.append(f'<polyline points="{mean}" fill="none" stroke="{c["mark"]}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>')
    x, _, m, _ = pts[-1]
    b.append(dot(x, y(m), dot_r * 2.6, c["mark"], stroke=c["bg"]))
    return b


def header(c, narrow):
    w, h = (680, 640) if narrow else (1200, 440)
    pad = 40 if narrow else 56
    b = []
    if narrow:
        b += [text(pad, 104, "Kidus Berhanu", 74, c["ink"], 600),
              text(pad, 156, "Senior Systems Engineer", 34, c["sub"]),
              text(pad, 226, "I build systems, then publish", 36, c["ink"], 500),
              text(pad, 272, "how well they hold up.", 36, c["ink"], 500)]
        chart, mid, amp, r = (pad, w - pad - 10), 460, 88, 3.6
    else:
        b += [text(pad, 118, "Kidus Berhanu", 84, c["ink"], 600),
              text(pad, 168, "Senior Systems Engineer", 32, c["sub"]),
              text(w - pad, 124, "I build systems,", 28, c["ink"], 500, "end"),
              text(w - pad, 164, "then publish how well they hold up.", 28, c["ink"], 500, "end")]
        chart, mid, amp, r = (pad, w - pad - 10), 306, 70, 3.6
    b += funnel(*chart, mid, amp, c, r)
    top = 300 if narrow else 190
    b.append(f'<svg x="2" y="{top}" width="{w-4}" height="{h-top-16}" overflow="hidden">'
             f'<rect class="wipe" width="{w}" height="{h}" fill="{c["bg"]}" transform="translate({w} 0)"/></svg>')
    style = ("<style>@keyframes wipe{from{transform:translateX(0)}to{transform:translateX(%dpx)}}"
             "@media (prefers-reduced-motion:no-preference){.wipe{animation:wipe 2.6s cubic-bezier(.3,0,.3,1) both}}</style>" % w)
    return svg(w, h, b, c, "Kidus Berhanu, Senior Systems Engineer", style)


# ---------------------------------------------------------------- TRIBE BCI

def tribe(c, narrow):
    d = DATA["tribe"]
    rows = d["rows"]
    w = 680 if narrow else 1200
    pad = 40 if narrow else 56
    b = []
    if narrow:
        b += [text(pad, 70, "Which of four words was it?", 38, c["ink"], 600),
              text(pad, 114, "Tested on a day the model never saw.", 27, c["sub"]),
              text(pad, 150, "One dot per person, 10 people.", 27, c["sub"])]
        x0, x1, y, step, h = pad + 6, w - pad - 6, 268, 138, 660
    else:
        b += [text(pad, 74, "Which of four words was it?", 36, c["ink"], 600),
              text(pad, 112, "Tested on a recording day the model never saw. One dot per person, 10 people.", 23, c["sub"])]
        x0, x1, y, step, h = 440, 1010, 200, 84, 486
    X = lambda v: x0 + (x1 - x0) * v / 100
    first, last = y, y + step * (len(rows) - 1)
    top = first - (24 if narrow else 40)
    bottom = last + (34 if narrow else 40)
    spans = [(y + i * step - 24, y + i * step + 24) for i in range(len(rows))] if narrow else [(top, bottom)]
    b += [line(X(d["chance"]), t, X(d["chance"]), u, c["sub"], 2.5, "3 6") for t, u in spans]
    small = 25 if narrow else 20
    b.append(text(X(25), bottom + small + 6, "chance, 25%", small, c["sub"], 400, "middle"))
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
        else:
            lo, hi = r["interval"]
            b.append(f'<rect x="{X(lo):.1f}" y="{yy-8}" width="{X(hi)-X(lo):.1f}" height="16" rx="8" fill="{c["dot"]}" fill-opacity=".45"/>')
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
        b += [text(pad, 70, "Phone to phone, nothing between", 38, c["ink"], 600),
              text(pad, 114, "No server, no account, no internet.", 27, c["sub"])]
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
        b += [text(pad, 74, "Phone to phone, nothing between", 36, c["ink"], 600),
              text(pad, 112, "No server, no account, no internet.", 23, c["sub"])]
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
        h = 740
        b += [text(pad, 70, "Do my forecasts beat the market?", 38, c["ink"], 600),
              text(pad, 114, "Not yet, so none of them trades.", 27, c["sub"]),
              text(pad, 150, f'Brier score, lower is better. {d["as_of"]}.', 27, c["sub"])]
        x0, x1, y, step = pad + 10, w - pad - 10, 288, 140
    else:
        h = 470
        b += [text(pad, 74, "Do my forecasts beat the market?", 36, c["ink"], 600),
              text(pad, 112, f'Not yet, so none of them trades. Brier score, lower is better. {d["as_of"]}.', 23, c["sub"])]
        x0, x1, y, step = 440, 1130, 208, 84
    X = lambda v: x0 + (x1 - x0) * v / top_v
    size = 25 if narrow else 20
    bottom = y + step * (len(rows) - 1) + (40 if narrow else 44)
    for i, r in enumerate(rows):
        yy = y + i * step
        b.append(line(x0, yy, x1, yy, c["line"], 1.5))
        if narrow:
            b.append(text(pad, yy - 56, r["name"], 28, c["ink"], 500))
            b.append(text(w - pad, yy - 56, f'{r["n"]:,} scored', 25, c["sub"], 400, "end"))
        else:
            b.append(text(pad, yy - 3, r["name"], 24, c["ink"], 500))
            b.append(text(pad, yy + 24, f'{r["n"]:,} forecasts scored', 20, c["sub"]))
        m, k = X(r["mine"]), X(r["market"])
        b += [line(k, yy, m, yy, c["mark"], 5), dot(k, yy, 10, c["ink"]), dot(m, yy, 10, c["mark"])]
        tight = abs(m - k) < 120
        b.append(text(k - (2 if tight else 0), yy - 20, f'{r["market"]:.3f}', size, c["ink"], 500, "end" if tight else "middle"))
        half = FACE[600].width("0.000", size) / 2
        b.append(text(m + 2 if tight else min(m, w - pad - half), yy - 20, f'{r["mine"]:.3f}', size, c["mark"], 600, "start" if tight else "middle"))
    ky = bottom + 22
    b += [dot(x0 + 8, ky - 7, 9, c["ink"]), text(x0 + 26, ky, "market price", size, c["sub"])]
    off = 26 + FACE[400].width("market price", size) + 34
    b += [dot(x0 + 8 + off, ky - 7, 9, c["mark"]), text(x0 + 26 + off, ky, "my forecast", size, c["sub"])]
    return svg(w, h if not narrow else int(ky + 40), b, c, "Forecast accuracy against the market price")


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
        b += [text(pad, 70, "You decide when it asks", 38, c["ink"], 600),
              text(pad, 114, "Three permission levels.", 27, c["sub"])]
        cols, head, y, step, size = [pad + 75 + i * 150 for i in range(4)], 172, 276, 142, 23
    else:
        h = 470
        b += [text(pad, 74, "You decide when it asks", 36, c["ink"], 600),
              text(pad, 112, "What happens at each kind of step, for each of the three permission levels.", 23, c["sub"])]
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
