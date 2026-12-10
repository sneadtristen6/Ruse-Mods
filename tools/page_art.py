"""The mod list page's pictures, in the look of the owner's Crossing The T channel and his R.U.S.E. 2.0 Patreon: a
navy naval chart with engraved waves and hatched land, the plans of real Second World War battles drawn on it in cream,
gold and signal red, and cream stencil lettering. Each section and each pick has its own plan (tools/page_plans.py),
so no two cards look alike.

Everything is plain SVG drawn here; the lettering is drawn as outlines from Windows' own fonts (Stencil, Gill Sans MT,
Courier New: tools/fontpath.py), so GitHub shows it the same everywhere. The same inputs always give the same files."""
from __future__ import annotations

import math
from html import escape
from pathlib import Path

from fontpath import Font

FONTS = Path("C:/Windows/Fonts")
STENCIL = Font(str(FONTS / "STENCIL.TTF"))
GILL = Font(str(FONTS / "GILB____.TTF"))          # Gill Sans MT Bold
GILL_C = Font(str(FONTS / "GILC____.TTF"))        # Gill Sans MT Condensed
TYPE = Font(str(FONTS / "courbd.ttf"))            # Courier New Bold: the typewriter

NAVY_D = "#0c1a36"
NAVY = "#15305e"
WAVE = "#2b5190"
LAND = "#2b4f88"
HATCH = "#6587c0"
INK = "#081125"
CREAM = "#efe3c2"
CREAM_D = "#c9bc98"
BRASS = "#d29a48"
GOLD = "#f4b63e"
RED = "#e2583a"


class Rand:
    """A small fixed random series, so a picture comes out the same every time."""

    def __init__(self, seed: int):
        self.s = seed * 2654435761 % 2 ** 32 or 1

    def __call__(self) -> float:
        self.s = (1103515245 * self.s + 12345) % 2 ** 31
        return self.s / 2 ** 31


def words(font: Font, s: str, size: float, x: float, y: float, fill: str, anchor: str = "start",
          spacing: float = 0, edge: float = 0, extra: str = "") -> str:
    if font is STENCIL:
        s = s.replace("\u00b7", "\u2022")      # Stencil has a bullet but no middle dot
    d, _ = font.path(s, size, x, y, anchor, spacing)
    if edge:
        extra += f' stroke="{INK}" stroke-width="{edge}" stroke-linejoin="round" paint-order="stroke"'
    return f'<path d="{d}" fill="{fill}"{extra}/>'


def fit(font: Font, s: str, size: float, width: float, spacing: float = 0) -> float:
    w = font.width(s, size, spacing)
    return size if w <= width else size * width / w


def wrap(font: Font, s: str, size: float, width: float, lines: int) -> list[str]:
    out, cur = [], ""
    for w in s.split():
        trial = f"{cur} {w}".strip()
        if font.width(trial, size) > width and cur:
            out.append(cur)
            cur = w
            if len(out) == lines:
                out[-1] = out[-1].rstrip(".,;:") + "…"
                return out
        else:
            cur = trial
    if cur:
        out.append(cur)
    return out[:lines]


def fit_lines(font: Font, s: str, big: float, small: float, width: float, lines: int) -> tuple[float, list[str]]:
    """The biggest size from `big` down to `small` at which `s` fits in `lines` lines without being cut."""
    size = big
    while size >= small:
        got = wrap(font, s, size, width, lines)
        if not got[-1].endswith("…") and all(font.width(g, size) <= width for g in got):
            return size, got
        size -= 1
    return small, wrap(font, s, small, width, lines)


def svg(w: int, h: int, defs: str, body: str, title: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
            f'aria-label="{escape(title)}"><title>{escape(title)}</title><defs>{defs}</defs>{body}</svg>\n')


# --- the chart: its patterns and filters ---

def chart_defs(seed: int, w: int, h: int) -> str:
    return (
        f'<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NAVY}"/>'
        f'<stop offset="1" stop-color="{NAVY_D}"/></linearGradient>'
        f'<pattern id="waves" width="48" height="9" patternUnits="userSpaceOnUse">'
        f'<path d="M0,5 q6,-3 12,0 t12,0 t12,0 t12,0" stroke="{WAVE}" stroke-width=".9" fill="none"/></pattern>'
        f'<pattern id="hatch" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        f'<path d="M0,0 V5" stroke="{HATCH}" stroke-width="1"/></pattern>'
        f'<pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">'
        f'<path d="M50,0 H0 V50" stroke="#4a6eaa" stroke-opacity=".35" stroke-width=".8" fill="none"/></pattern>'
        f'<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="{NAVY_D}" '
        f'stop-opacity="0"/><stop offset="1" stop-color="{NAVY_D}" stop-opacity=".85"/></radialGradient>'
        f'<filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2" '
        f'result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
        f'<filter id="grain" x="0" y="0" width="100%" height="100%">'
        f'<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="{seed}"/>'
        f'<feColorMatrix type="matrix" values="0 0 0 0 0.02 0 0 0 0 0.05 0 0 0 0 0.12 0.6 0 0 0 -0.22"/></filter>'
        f'<filter id="speck" x="0" y="0" width="100%" height="100%">'
        f'<feTurbulence type="fractalNoise" baseFrequency="0.7" numOctaves="1" seed="{seed + 13}"/>'
        f'<feColorMatrix type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 16 0 0 0 -10.8"/></filter>'
        f'<mask id="worn" maskUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{h}">'
        f'<rect width="{w}" height="{h}" fill="#fff"/><rect width="{w}" height="{h}" filter="url(#speck)"/></mask>'
    )


def sea(w, h) -> str:
    return (f'<rect width="{w}" height="{h}" fill="url(#sea)"/><rect width="{w}" height="{h}" fill="url(#waves)"/>'
            f'<rect width="{w}" height="{h}" fill="url(#grid)"/>')


def finish(w, h) -> str:
    """Grain and the dark edges, over everything but the lettering."""
    return f'<rect width="{w}" height="{h}" filter="url(#grain)"/><rect width="{w}" height="{h}" fill="url(#vig)"/>'


def border(w, h) -> str:
    return (f'<rect x="1.5" y="1.5" width="{w - 3}" height="{h - 3}" rx="10" fill="none" stroke="{INK}" '
            f'stroke-width="3"/><rect x="5.5" y="5.5" width="{w - 11}" height="{h - 11}" rx="7" fill="none" '
            f'stroke="{BRASS}" stroke-width="1.6"/>')


# --- drawing on the chart ---

def smooth(pts, closed=False) -> str:
    """A smooth path through the points (Catmull-Rom made into Bézier curves)."""
    n = len(pts)
    if n < 2:
        return ""
    at = (lambda i: pts[i % n]) if closed else (lambda i: pts[max(0, min(n - 1, i))])
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = at(i - 1), at(i), at(i + 1), at(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d + (" Z" if closed else "")


def curve_points(pts, per=14):
    n = len(pts)
    at = lambda i: pts[max(0, min(n - 1, i))]
    out = []
    for i in range(n - 1):
        p0, p1, p2, p3 = at(i - 1), at(i), at(i + 1), at(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        for k in range(per):
            t = k / per
            a, b, c, e = (1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3
            out.append((a * p1[0] + b * c1[0] + c * c2[0] + e * p2[0], a * p1[1] + b * c1[1] + c * c2[1] + e * p2[1]))
    out.append(pts[-1])
    return out


def big_arrow(pts, w0, w1, fill, edge=INK, dash=False) -> str:
    """A thick operations arrow along the points, narrowing from w0 to w1, with its head at the last point."""
    s = curve_points(pts)
    lens = [0.0]
    for a, b in zip(s, s[1:]):
        lens.append(lens[-1] + math.dist(a, b))
    total = lens[-1]
    head = w1 * 2.6
    k = max(1, next((i for i, l in enumerate(lens) if l > total - head), len(s) - 1))
    left, right = [], []
    for i in range(k + 1):
        a, b = s[max(0, i - 1)], s[min(len(s) - 1, i + 1)]
        nx, ny = -(b[1] - a[1]), b[0] - a[0]
        m = math.hypot(nx, ny) or 1
        nx, ny = nx / m, ny / m
        wid = (w0 + (w1 - w0) * lens[i] / total) / 2
        left.append((s[i][0] + nx * wid, s[i][1] + ny * wid))
        right.append((s[i][0] - nx * wid, s[i][1] - ny * wid))
    base, tip = s[k], s[-1]
    nx, ny = -(tip[1] - base[1]), tip[0] - base[0]
    m = math.hypot(nx, ny) or 1
    hw = w1 * 1.35
    hl, hr = (base[0] + nx / m * hw, base[1] + ny / m * hw), (base[0] - nx / m * hw, base[1] - ny / m * hw)
    poly = left + [hl, tip, hr] + right[::-1]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in poly) + " Z"
    if dash:
        return f'<path d="{d}" fill="{fill}" fill-opacity=".18" stroke="{fill}" stroke-width="1.6" ' \
               f'stroke-dasharray="6 4"/>'
    return f'<path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="1.6"/>'


def line_arrow(pts, color, width=1.6, dash="5 4") -> str:
    s = curve_points(pts)
    tip, base = s[-1], s[-4] if len(s) > 4 else s[0]
    ang = math.atan2(tip[1] - base[1], tip[0] - base[0])
    l = (tip[0] - 9 * math.cos(ang) + 4.5 * math.sin(ang), tip[1] - 9 * math.sin(ang) - 4.5 * math.cos(ang))
    r = (tip[0] - 9 * math.cos(ang) - 4.5 * math.sin(ang), tip[1] - 9 * math.sin(ang) + 4.5 * math.cos(ang))
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="{smooth(pts)}" fill="none" stroke="{color}" stroke-width="{width}"{da}/>'
            f'<path d="M{tip[0]:.1f},{tip[1]:.1f} L{l[0]:.1f},{l[1]:.1f} L{r[0]:.1f},{r[1]:.1f} Z" fill="{color}"/>')


def land(d: str) -> str:
    """A piece of land: hatched, with a cream coastline and the engraver's ripple off its shore."""
    return (f'<path d="{d}" fill="none" stroke="#6d93cc" stroke-opacity=".35" stroke-width="9"/>'
            f'<path d="{d}" fill="{LAND}"/><path d="{d}" fill="url(#hatch)"/>'
            f'<path d="{d}" fill="none" stroke="{CREAM}" stroke-width="1.5"/>')


def label(s, x, y, size=9, color=CREAM, anchor="middle", font=None) -> str:
    return words(font or TYPE, s, size, x, y, color, anchor, 0.6, edge=2.6)


def town(x, y, name, size=8.5, dx=0, dy=-7, anchor="middle") -> str:
    return (f'<circle cx="{x}" cy="{y}" r="3.2" fill="{CREAM}" stroke="{INK}" stroke-width="1.2"/>'
            + label(name, x + dx, y + dy, size, CREAM, anchor))


def unit(x, y, kind="inf", color=CREAM, s=1.0, dashed=False, enemy=False) -> str:
    """A unit marker: a NATO-style box for friends, a diamond for the enemy."""
    if enemy:
        return (f'<g transform="translate({x:.1f},{y:.1f}) scale({s})"><rect x="-6" y="-6" width="12" height="12" '
                f'transform="rotate(45)" fill="{RED}" stroke="{INK}" stroke-width="1.3"/></g>')
    dash = ' stroke-dasharray="3 2"' if dashed else ""
    sign = {"inf": '<path d="M-9,-6 L9,6 M9,-6 L-9,6"/>',
            "arm": '<ellipse rx="5.8" ry="3.2"/>',
            "air": '<path d="M-9,-6 L9,6 M9,-6 L-9,6"/><path d="M-4,5.5 Q0,2 4,5.5"/>',
            "art": f'<circle r="2" fill="{color}"/>'}[kind]
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({s})">'
            f'<rect x="-10" y="-7" width="20" height="14" fill="{NAVY_D}" fill-opacity=".85" stroke="{color}" '
            f'stroke-width="1.5"{dash}/><g fill="none" stroke="{color}" stroke-width="1.3">{sign}</g></g>')


def ship_top(x, y, length, ang, fill=CREAM, edge=INK) -> str:
    """A warship seen from above, its bow along `ang` degrees."""
    L, B = length, length * 0.15
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})">'
            f'<path d="M{L / 2:.1f},0 Q{L * .3:.1f},{-B:.1f} {L * .08:.1f},{-B:.1f} L{-L * .44:.1f},{-B * .85:.1f} '
            f'Q{-L / 2:.1f},0 {-L * .44:.1f},{B * .85:.1f} L{L * .08:.1f},{B:.1f} Q{L * .3:.1f},{B:.1f} {L / 2:.1f},0Z" '
            f'fill="{fill}" stroke="{edge}" stroke-width="1"/>'
            f'<rect x="{-L * .1:.1f}" y="{-B * .5:.1f}" width="{L * .2:.1f}" height="{B:.1f}" fill="{edge}" '
            f'fill-opacity=".55"/>'
            + "".join(f'<circle cx="{L * p:.1f}" cy="0" r="{B * .42:.1f}" fill="{edge}" fill-opacity=".7"/>'
                      for p in (.3, .18, -.25, -.36)) + "</g>")


def fire(x1, y1, x2, y2, color=GOLD) -> str:
    return (f'<g filter="url(#glow)"><path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{color}" '
            f'stroke-width="1.4"/><circle cx="{x1:.1f}" cy="{y1:.1f}" r="2.4" fill="#fff2c4"/>'
            f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="3" fill="{color}" fill-opacity=".85"/></g>')


def plane(x, y, s=1.0, ang=0, fill=INK) -> str:
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang}) scale({s})" fill="{fill}">'
            f'<rect x="-1.4" y="-8" width="2.8" height="16" rx="1.4"/><rect x="-10" y="-2.5" width="20" height="3.6" '
            f'rx="1.5"/><rect x="-4.5" y="5" width="9" height="2.2" rx="1"/></g>')


def tree(x, y, s=1.0, color=CREAM) -> str:
    return (f'<path d="M{x:.1f},{y - 7 * s:.1f} L{x - 4 * s:.1f},{y:.1f} H{x + 4 * s:.1f} Z M{x:.1f},{y:.1f} '
            f'V{y + 2.5 * s:.1f}" fill="none" stroke="{color}" stroke-width=".9"/>')


def stars(cx, cy, r1, r2, fill) -> str:
    pts = []
    for k in range(10):
        r = r1 if k % 2 == 0 else r2
        a = -math.pi / 2 + k * math.pi / 5
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'


# --- the cards ---

def head_fade(stop: float) -> str:
    """A dark band down from the top, so the line of words there reads over the plan."""
    return (f'<linearGradient id="head" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NAVY_D}" '
            f'stop-opacity=".88"/><stop offset="{stop}" stop-color="{NAVY_D}" stop-opacity="0"/></linearGradient>')


def place(plan_body: str, x, y, w, h, scale) -> str:
    """A plan (drawn in a 400 x 200 box) placed with its centre at the middle of (x, y, w, h)."""
    return (f'<g transform="translate({x + w / 2 - 200 * scale:.1f},{y + h / 2 - 100 * scale:.1f}) '
            f'scale({scale:.3f})">{plan_body}</g>')


def banner(n_mods: int, n_sections: int, plan_body: str) -> str:
    w, h = 1280, 440
    defs = chart_defs(41, w, h) + \
        f'<linearGradient id="left" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{NAVY_D}" ' \
        f'stop-opacity=".92"/><stop offset=".45" stop-color="{NAVY_D}" stop-opacity=".72"/><stop offset=".62" ' \
        f'stop-color="{NAVY_D}" stop-opacity="0"/></linearGradient>' + \
        f'<clipPath id="card"><rect width="{w}" height="{h}" rx="10"/></clipPath>'
    body = [f'<g clip-path="url(#card)">', sea(w, h), place(plan_body, 600, 0, 680, h, 1.75),
            f'<rect width="{w}" height="{h}" fill="url(#left)"/>', finish(w, h), "</g>"]
    x = 70
    ruse, two = "R.U.S.E. ", "2.0"
    wr = STENCIL.width(ruse, 52, 3)
    body.append('<g mask="url(#worn)">' + words(STENCIL, ruse, 52, x, 110, CREAM, spacing=3, edge=4)
                + words(STENCIL, two, 52, x + wr + 3, 110, "#9fbf4a", spacing=3, edge=4) + "</g>")
    s2 = fit(STENCIL, "COMMUNITY", 104, 620, 2)
    body.append('<g mask="url(#worn)">' + words(STENCIL, "COMMUNITY", s2, x - 4, 212, CREAM, spacing=2, edge=6)
                + words(STENCIL, "MODS", s2, x - 4, 312, CREAM, spacing=2, edge=6) + "</g>")
    body.append(f'<path d="M{x},332 C{x + 160},326 {x + 360},338 {x + 560},330" stroke="{RED}" stroke-width="7" '
                f'fill="none" stroke-linecap="round"/>')
    body.append(words(GILL, f"{n_mods} MODS  ·  {n_sections} SECTIONS  ·  FREE", 24, x, 372, GOLD, spacing=2,
                      edge=3))
    body.append(words(GILL, "PICK ONE, PRESS INSTALL IN RUSE LAUNCHER, PLAY", 17, x, 404, CREAM_D, spacing=1.5,
                      edge=3))
    body.append(label("CROSSING THE T  ·  SURIGAO STRAIT, 25 OCTOBER 1944", w - 36, h - 24, 12, BRASS, "end"))
    body.append(border(w, h))
    return svg(w, h, defs, "".join(body), f"R.U.S.E. 2.0 community mods: {n_mods} mods")


def tile(s: dict, n: int, seed: int, plan_body: str) -> str:
    w, h = 380, 224
    defs = chart_defs(seed, w, h) + head_fade(.2) + \
        f'<linearGradient id="foot" x1="0" y1="0" x2="0" y2="1"><stop offset=".45" stop-color="{NAVY_D}" ' \
        f'stop-opacity="0"/><stop offset=".72" stop-color="{NAVY_D}" stop-opacity=".88"/><stop offset="1" ' \
        f'stop-color="{NAVY_D}" stop-opacity=".96"/></linearGradient>' + \
        f'<clipPath id="card"><rect width="{w}" height="{h}" rx="10"/></clipPath>'
    body = [f'<g clip-path="url(#card)">', sea(w, h), place(plan_body, 0, 6, w, 200, 0.95),
            f'<rect width="{w}" height="{h}" fill="url(#foot)"/><rect width="{w}" height="{h}" fill="url(#head)"/>',
            finish(w, h), "</g>",
            words(GILL, s["event"].upper(), fit(GILL, s["event"].upper(), 12, w - 36, 1.2), 18, 28, GOLD,
                  spacing=1.2, edge=3)]
    size, lines = fit_lines(STENCIL, s["title"].upper(), 26, 17, w - 36, 2)
    y = h - 40 - (len(lines) - 1) * (size + 3)
    for line in lines:
        body.append(words(STENCIL, line, size, 18, y, CREAM, spacing=.5, edge=4))
        y += size + 3
    line = f"{n} mods  ·  {s['tile']}"
    body.append(words(GILL_C, line, fit(GILL_C, line, 16, w - 36), 18, h - 16, CREAM_D, edge=2.5))
    body.append(border(w, h))
    return svg(w, h, defs, "".join(body), f"{s['title']}: {n} mods")


def strip(s: dict, n: int, seed: int, plan_body: str) -> str:
    """The head of a section: its battle's plan, its title, and a line of history."""
    w, h = 1000, 176
    defs = chart_defs(seed, w, h) + \
        f'<linearGradient id="left" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{NAVY_D}" ' \
        f'stop-opacity=".95"/><stop offset=".45" stop-color="{NAVY_D}" stop-opacity=".9"/><stop offset=".62" ' \
        f'stop-color="{NAVY_D}" stop-opacity="0"/></linearGradient>' + \
        f'<clipPath id="card"><rect width="{w}" height="{h}" rx="10"/></clipPath>'
    body = [f'<g clip-path="url(#card)">', sea(w, h), place(plan_body, 560, 0, 440, h, 1.05),
            f'<rect width="{w}" height="{h}" fill="url(#left)"/>', finish(w, h), "</g>",
            words(GILL, s["event"].upper(), 14, 30, 38, GOLD, spacing=2, edge=3)]
    title = s["title"].upper()
    ts = fit(STENCIL, title, 40, 520, 1)
    tw = STENCIL.width(title, ts, 1)
    body.append('<g mask="url(#worn)">' + words(STENCIL, title, ts, 28, 86, CREAM, spacing=1, edge=5) + "</g>")
    body.append(f'<path d="M30,100 C150,96 330,104 {min(520, tw) + 26:.0f},98" stroke="{RED}" stroke-width="4" '
                f'fill="none" stroke-linecap="round"/>')
    for k, line in enumerate(wrap(TYPE, s["fact"], 13.5, 520, 2)):
        body.append(words(TYPE, line, 13.5, 30, 128 + k * 18, CREAM_D, edge=2))
    body.append(words(GILL, f"{n} MODS", 15, 548, 38, CREAM, "end", 2, edge=3))
    body.append(border(w, h))
    return svg(w, h, defs, "".join(body), f"{s['title']}: {n} mods. {s['event']}. {s['fact']}")


def pick_card(m: dict, reason: str, hook: str, size_text: str, seed: int, plan_body: str) -> str:
    w, h = 440, 360
    defs = chart_defs(seed, w, h) + head_fade(.13) + \
        f'<linearGradient id="foot" x1="0" y1="0" x2="0" y2="1"><stop offset=".5" stop-color="{NAVY_D}" ' \
        f'stop-opacity="0"/><stop offset=".64" stop-color="{NAVY_D}" stop-opacity=".9"/><stop offset="1" ' \
        f'stop-color="{NAVY_D}" stop-opacity=".97"/></linearGradient>' + \
        f'<clipPath id="card"><rect width="{w}" height="{h}" rx="10"/></clipPath>'
    body = [f'<g clip-path="url(#card)">', sea(w, h), place(plan_body, 0, 14, w, 200, 1.0),
            f'<rect width="{w}" height="{h}" fill="url(#foot)"/><rect width="{w}" height="{h}" fill="url(#head)"/>',
            finish(w, h), "</g>",
            words(GILL, reason.upper(), fit(GILL, reason.upper(), 13, w - 40, 1.5), 22, 30, GOLD, spacing=1.5,
                  edge=3)]
    size, lines = fit_lines(STENCIL, m["name"].upper(), 32, 22, w - 44, 2)
    y = 238 - (len(lines) - 1) * (size + 2)
    for line in lines:
        body.append(words(STENCIL, line, size, 22, y, CREAM, spacing=1, edge=5))
        y += size + 2
    body.append(words(GILL_C, f"by {m['author']}", 17, 22, y - 4, BRASS, edge=2.5))
    y += 18
    for line in wrap(GILL_C, hook, 18, w - 44, 2):
        body.append(words(GILL_C, line, 18, 22, y, CREAM, edge=2.5))
        y += 20
    body.append(tag_shape(22, h - 46, f"DOWNLOAD  ·  {size_text}", 14))
    body.append(border(w, h))
    return svg(w, h, defs, "".join(body), f"{m['name']} by {m['author']}")


def tag_shape(x, y, text, size) -> str:
    """The flat download tag: navy, a thin brass line, plain cream letters."""
    tw = GILL.width(text, size, 1.2)
    w, h = tw + 46, size + 16
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h:.0f}" rx="4" fill="{NAVY_D}" stroke="{BRASS}" '
            f'stroke-width="1.5"/>'
            f'<path d="M{x + 16},{y + 6} V{y + h - 7} M{x + 11},{y + h - 12} L{x + 16},{y + h - 7} '
            f'L{x + 21},{y + h - 12}" stroke="{GOLD}" stroke-width="2" fill="none" stroke-linecap="round" '
            f'stroke-linejoin="round"/>'
            + words(GILL, text, size, x + 30, y + h / 2 + size * .36, CREAM, spacing=1.2))


def get_button() -> str:
    text = "DOWNLOAD"
    tw = GILL.width(text, 14, 1.2)
    w, h = int(tw + 50), 32
    return svg(w, h, "", tag_shape(2, 1, text, 14), "Download")


def new_mark() -> str:
    w, h = 44, 20
    return svg(w, h, "", f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="3" fill="{RED}"/>'
               + words(GILL, "NEW", 11, w / 2, 14, "#ffffff", "middle", 1.5), "New")
