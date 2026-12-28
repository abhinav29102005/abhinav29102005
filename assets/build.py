"""Draws the README artwork. Text becomes outlines, so it looks the same on every device.

    pip install fonttools uharfbuzz
    python assets/build.py

Uses Bahnschrift and Cascadia Mono, which ship with Windows.
"""
import io
from html import escape
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUT = Path(__file__).parent
FONTS = Path("C:/Windows/Fonts")

INK = "#14171F"
YELLOW = "#FFC531"
RED = "#BF2F17"
SKY = "#9CC3FF"
CORAL = "#FF9A7D"
MINT = "#86D9B4"
SAND = "#E9DFC7"


class Face:
    def __init__(self, file, **axes):
        font = instantiateVariableFont(TTFont(FONTS / file), axes)
        buf = io.BytesIO()
        font.save(buf)
        self.font = font
        self.glyphs = font.getGlyphSet()
        self.order = font.getGlyphOrder()
        self.upem = font["head"].unitsPerEm
        self.shaper = hb.Font(hb.Face(buf.getvalue()))

    def shape(self, s):
        buf = hb.Buffer()
        buf.add_str(s)
        buf.guess_segment_properties()
        hb.shape(self.shaper, buf, {"liga": False, "calt": False})
        return buf

    def width(self, s, size):
        return sum(p.x_advance for p in self.shape(s).glyph_positions) * size / self.upem


HEAD = Face("bahnschrift.ttf", wght=700, wdth=75)
BODY = Face("bahnschrift.ttf", wght=400, wdth=100)
BOLD = Face("bahnschrift.ttf", wght=600, wdth=100)
MONO = Face("CascadiaMono.ttf", wght=500)


def text(x, y, s, size, face=BODY, fill=INK, anchor="start"):
    k = size / face.upem
    if anchor != "start":
        x -= face.width(s, size) * (0.5 if anchor == "middle" else 1)
    pen = SVGPathPen(face.glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    buf = face.shape(s)
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        t = (k, 0, 0, -k, x + pos.x_offset * k, y - pos.y_offset * k)
        face.glyphs[face.order[info.codepoint]].draw(TransformPen(pen, t))
        x += pos.x_advance * k
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def rect(x, y, w, h, fill=INK, rx=4, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'


def outline(x, y, w, h, rx=4, extra=""):
    return rect(x + 1.5, y + 1.5, w - 3, h - 3, "none", rx, f'stroke="{INK}" stroke-width="3" {extra}')


def line(x1, y1, x2, y2, stroke=INK, w=3, extra=""):
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{stroke}" stroke-width="{w}" fill="none" {extra}/>'


def arrow(x1, y, x2):
    return line(x1, y, x2 - 4, y) + f'<path d="M{x2 - 13} {y - 9}L{x2 - 2} {y}L{x2 - 13} {y + 9}" stroke="{INK}" stroke-width="3" fill="none"/>'


def save(name, w, h, bg, title, body, css=""):
    style = f"<style>{css}</style>" if css else ""
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">'
        f"<title>{escape(title)}</title>{style}"
        f'<rect width="{w}" height="{h}" rx="12" fill="{bg}"/>{"".join(body)}</svg>\n'
    )
    (OUT / name).write_text(svg, encoding="utf-8", newline="\n")
    print(f"{name}  {len(svg) / 1024:.0f} KB")


# ── Header: a replicated log that loses a node and recovers ──────────────────
def hero():
    entries, killed_after, back_at = 14, 6, 11
    x0, pitch, tile, y0, lane = 212, 53, 45, 238, 60
    step, start = 0.42, 0.5
    body = [
        text(46, 116, "Abhinav Kumar Singh", 104, HEAD),
        text(48, 168, "I build backends and distributed systems,", 30),
        text(48, 204, "and I like finding out how they fail.", 30),
    ]
    delays = []

    def cell(col, row, at, fill=INK):
        x, y = x0 + col * pitch, y0 + row * lane
        delays.append(at)
        n = str(col + 1)
        return (f'<g class="t" style="animation-delay:{at:.2f}s">{rect(x, y, tile, tile, fill)}'
                f'{text(x + tile / 2, y + 31, n, 23, BOLD, YELLOW if fill == INK else "#FFFFFF", "middle")}</g>')

    for row, name in enumerate(("leader", "replica", "replica")):
        body.append(text(48, y0 + row * lane + 32, name, 28, BOLD))
        for col in range(entries):
            body.append(rect(x0 + col * pitch, y0 + row * lane, tile, tile, INK, 4, 'fill-opacity=".1"'))

    back = start + back_at * step
    for col in range(entries):
        at = start + col * step
        body.append(cell(col, 0, at))
        body.append(cell(col, 1, at + 0.14))
        if col < killed_after:
            body.append(cell(col, 2, at + 0.2))
        elif col < back_at:
            body.append(cell(col, 2, back + 0.3 + (col - killed_after) * 0.12, RED))
        else:
            body.append(cell(col, 2, max(at + 0.2, back + 1.0 + (col - back_at) * 0.14)))

    # "kill -9" sits over the gap while the node is down
    kx, ky = x0 + killed_after * pitch, y0 + 2 * lane
    kw = (back_at - killed_after) * pitch - (pitch - tile)
    dead = start + killed_after * step
    body.append(f'<g class="k" style="animation-delay:{dead:.2f}s;animation-duration:{back - dead + 0.2:.2f}s">'
                f'{outline(kx, ky, kw, tile)}{text(kx + kw / 2, ky + 31, "kill -9", 25, MONO, INK, "middle")}</g>')

    cy = y0 + 3 * lane + 24
    body.append(rect(48, cy - 18, 20, 20, RED, 3))
    body.append(text(80, cy, "Killed after entry 6. It restarted and replayed what it missed.", 25))

    css = (
        ".t{animation:in .2s ease-out both}.k{opacity:0;animation:hold 1s linear}"
        "@keyframes in{from{opacity:0}to{opacity:1}}"
        "@keyframes hold{0%{opacity:0}6%,94%{opacity:1}100%{opacity:0}}"
        "@media (prefers-reduced-motion:reduce){.t,.k{animation:none}}"
    )
    save("hero.svg", 1000, 470, YELLOW,
         "Abhinav Kumar Singh. I build backends and distributed systems, and I like finding out how they fail. "
         "Illustration: three copies of a log. One replica is killed after entry 6, restarts, and replays what it missed.",
         body, css)


# ── Project banners: name on the left, how it works on the right ─────────────
def banner(slug, bg, name, lines, alt, art):
    body = [text(44, 118, name, 92, HEAD)]
    body += [text(46, 168 + i * 36, s, 28) for i, s in enumerate(lines)]
    save(f"{slug}.svg", 1000, 250, bg, f"{name}. {alt}", body + art)


def kamish():
    art = []

    def region(x, y, name):
        art.append(outline(x, y, 150, 78))
        art.append(text(x + 75, y + 32, name, 25, BOLD, INK, "middle"))
        for i in range(3):
            art.append(rect(x + 41 + i * 25, y + 46, 18, 18, INK, 3))

    region(470, 86, "India")
    region(804, 32, "EU")
    region(804, 140, "US")
    art.append(f'<path d="M620 125H662V71H792" stroke="{INK}" stroke-width="3" fill="none"/>')
    art.append(f'<path d="M781 62L793 71L781 80" stroke="{INK}" stroke-width="3" fill="none"/>')
    art.append(f'<path d="M662 125V179H766" stroke="{INK}" stroke-width="3" fill="none" stroke-dasharray="7 6"/>')
    art.append(rect(766, 157, 8, 44, RED, 2))
    art.append(text(676, 57, "allowed", 23))
    art.append(text(676, 212, "refused", 23))
    banner("kamish", SKY, "Kamish", ["Event streaming that obeys", "data residency rules"],
           "An event from India is replicated to the EU and refused for the US by policy.", art)


def rewind():
    art = []
    rows = [("docker ps", "runs", None), ("docker stop api", "snapshot, runs", None), ("docker rm -f db", "needs approval", RED)]
    for i, (cmd, verdict, col) in enumerate(rows):
        y = 38 + i * 62
        art.append(rect(476, y, 254, 48))
        art.append(text(492, y + 32, cmd, 24, MONO, CORAL))
        if col:
            art.append(line(730, y + 24, 752, y + 24))
            art.append(rect(752, y + 4, 8, 40, INK, 2))
        else:
            art.append(arrow(730, y + 24, 768))
        art.append(text(780, y + 33, verdict, 25, BOLD if col else BODY))
    banner("rewind", CORAL, "Rewind", ["Approval and undo", "for AI agents"],
           "docker ps runs, docker stop is snapshotted and then runs, docker rm -f waits for approval.", art)


def ripple():
    art = []

    def node(x, y, w, name, done=True):
        art.append(rect(x, y, w, 46) if done else outline(x, y, w, 46))
        art.append(text(x + w / 2, y + 31, name, 24, BOLD, MINT if done else INK, "middle"))

    for y in (61, 125, 189):
        art.append(f'<path d="M674 125H694V{y}H714M838 {y}H858V125H878" stroke="{INK}" stroke-width="3" fill="none"/>')
    art.append(line(538, 125, 570, 125))
    node(440, 102, 98, "ingest")
    node(570, 102, 104, "trace")
    node(714, 38, 124, "quantify")
    node(714, 102, 124, "quantify")
    node(714, 166, 124, "quantify", False)
    node(878, 102, 76, "brief", False)
    banner("ripple", MINT, "Ripple", ["A task queue for agents,", "stored in a graph"],
           "Tasks depend on each other: ingest, trace, three quantify tasks in parallel, then brief.", art)


def aegis():
    art = []
    x, y = 490, 52
    art += [rect(x, y, 190, 50, INK, 4), rect(x + 190, y, 110, 50, RED, 0), outline(x, y, 464, 50)]
    art += [text(x + 95, y + 34, "spent", 25, BOLD, SAND, "middle"),
            text(x + 245, y + 34, "held", 25, BOLD, "#FFFFFF", "middle"),
            text(x + 382, y + 34, "available", 25, BOLD, INK, "middle")]
    for i, label in enumerate(("reserve", "capture", "settle")):
        bx = x + i * 166
        art.append(outline(bx, 144, 132, 56))
        art.append(text(bx + 66, 180, label, 25, BODY, INK, "middle"))
        if i:
            art.append(line(bx - 34, 172, bx, 172))
            art.append(f'<circle cx="{bx - 17}" cy="172" r="7" fill="{INK}"/>')
    banner("aegis", SAND, "Aegis", ["Spending limits", "for AI agents"],
           "A budget split into spent, held and available, above a chain of ledger entries: reserve, capture, settle.", art)


def tezz():
    art = []
    for i, (a, b) in enumerate((("rakho", "let"), ("agar", "if"), ("warna", "else"))):
        y = 38 + i * 62
        art.append(rect(560, y, 150, 48))
        art.append(text(635, y + 33, a, 27, MONO, YELLOW, "middle"))
        art.append(arrow(722, y + 24, 786))
        art.append(outline(798, y, 150, 48))
        art.append(text(873, y + 33, b, 27, MONO, INK, "middle"))
    banner("tezz", YELLOW, "Tezz", ["A backend language you can", "write in Hinglish"],
           "Hinglish keywords and their English equivalents: rakho is let, agar is if, warna is else.", art)


for draw in (hero, kamish, rewind, ripple, aegis, tezz):
    draw()
