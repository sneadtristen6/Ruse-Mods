"""The mod list page's pictures, in the look of the owner's Crossing The T channel and his R.U.S.E. 2.0 Patreon: a
navy naval chart with engraved waves, cream stencil lettering, gold and signal red. Only the banner carries a drawing
(Surigao Strait, tools/page_plans.py); the section cards are plain. Each mod's picture card is assets/cards/<id>.webp,
drawn separately to show what that mod does.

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


def words(font: Font, s: str, size: float, x: float, y: float, fill: str, anchor: str = "start",
          spacing: float = 0, edge: float = 0, extra: str = "") -> str:
    if font is STENCIL:
        s = s.replace("\u00b7", "\u2022")      # Stencil has a bullet but no middle dot
    d, _ = font.path(s, size, x, y, anchor, spacing)
    if edge:
        extra += f' stroke="{INK}" stroke-width="{edge}" stroke-linejoin="round" paint-order="stroke"'
    return f'<path d="{d}" fill="{fill}"{extra}/>'


def mods_count(n: int) -> str:
    """'1 mod', '8 mods': how the page and its pictures say a count."""
    return f"{n} mod" if n == 1 else f"{n} mods"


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


# --- the cards ---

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
    body.append(words(GILL, "TICK IT IN RUSE LAUNCHER, PRESS PLAY", 17, x, 404, CREAM_D, spacing=1.5,
                      edge=3))
    body.append(label("CROSSING THE T  ·  SURIGAO STRAIT, 25 OCTOBER 1944", w - 36, h - 24, 12, BRASS, "end"))
    body.append(border(w, h))
    return svg(w, h, defs, "".join(body), f"R.U.S.E. 2.0 community mods: {n_mods} mods")


def tile(s: dict, n: int, seed: int) -> str:
    """A section's card in "Find a mod": plain chart, how many mods, its title, what is in it (no drawing)."""
    w, h = 380, 150
    defs = chart_defs(seed, w, h) + f'<clipPath id="card"><rect width="{w}" height="{h}" rx="10"/></clipPath>'
    count = mods_count(n).upper()
    body = [f'<g clip-path="url(#card)">', sea(w, h), finish(w, h), "</g>",
            words(GILL, count, fit(GILL, count, 12, w - 36, 1.2), 18, 30, GOLD, spacing=1.2, edge=3)]
    size, lines = fit_lines(STENCIL, s["title"].upper(), 26, 17, w - 36, 2)
    y = h - 40 - (len(lines) - 1) * (size + 3)
    for line in lines:
        body.append(words(STENCIL, line, size, 18, y, CREAM, spacing=.5, edge=4))
        y += size + 3
    line = s["tile"]
    body.append(words(GILL_C, line, fit(GILL_C, line, 16, w - 36), 18, h - 16, CREAM_D, edge=2.5))
    body.append(border(w, h))
    return svg(w, h, defs, "".join(body), f"{s['title']}: {mods_count(n)}")


def strip(s: dict, n: int, seed: int) -> str:
    """The head of a section: plain chart, what is in it, its title, and its lead line (no drawing)."""
    w, h = 1000, 160
    defs = chart_defs(seed, w, h) + f'<clipPath id="card"><rect width="{w}" height="{h}" rx="10"/></clipPath>'
    body = [f'<g clip-path="url(#card)">', sea(w, h), finish(w, h), "</g>",
            words(GILL, s["tile"].upper(), fit(GILL, s["tile"].upper(), 14, 760, 2), 30, 38, GOLD, spacing=2, edge=3)]
    title = s["title"].upper()
    ts = fit(STENCIL, title, 40, 900, 1)
    tw = STENCIL.width(title, ts, 1)
    body.append('<g mask="url(#worn)">' + words(STENCIL, title, ts, 28, 86, CREAM, spacing=1, edge=5) + "</g>")
    body.append(f'<path d="M30,100 C150,96 330,104 {min(900, tw) + 26:.0f},98" stroke="{RED}" stroke-width="4" '
                f'fill="none" stroke-linecap="round"/>')
    for k, line in enumerate(wrap(TYPE, s["lead"], 13.5, 900, 2)):
        body.append(words(TYPE, line, 13.5, 30, 128 + k * 18, CREAM_D, edge=2))
    body.append(words(GILL, mods_count(n).upper(), 15, w - 30, 38, CREAM, "end", 2, edge=3))
    body.append(border(w, h))
    return svg(w, h, defs, "".join(body), f"{s['title']}: {mods_count(n)}. {s['lead']}")


def pick_card(m: dict, reason: str, hook: str, size_text: str, seed: int) -> str:
    """A pick: the same plain card for every mod (no picture made up for it): why to try it, its name, its maker,
    what it does, the download."""
    w, h = 440, 250
    defs = chart_defs(seed, w, h) + f'<clipPath id="card"><rect width="{w}" height="{h}" rx="10"/></clipPath>'
    body = [f'<g clip-path="url(#card)">', sea(w, h), finish(w, h), "</g>",
            words(GILL, reason.upper(), fit(GILL, reason.upper(), 13, w - 40, 1.5), 22, 34, GOLD, spacing=1.5,
                  edge=3)]
    size, lines = fit_lines(STENCIL, m["name"].upper(), 32, 22, w - 44, 2)
    y = 82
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


def plate(title: str, kicker: str, line: str, seed: int = 7) -> str:
    """A repository's banner: the plain chart (no drawing), a kicker line, the title, the red rule, one plain line.
    Used by the other repositories' pages (each one's .github/page/make_art.py)."""
    w, h = 1280, 240
    defs = chart_defs(seed, w, h) + f'<clipPath id="card"><rect width="{w}" height="{h}" rx="10"/></clipPath>'
    body = [f'<g clip-path="url(#card)">', sea(w, h), finish(w, h), "</g>", words(GILL, kicker.upper(), 17, 60, 62,
                                                                                  GOLD, spacing=2, edge=3)]
    ts = fit(STENCIL, title.upper(), 76, w - 140, 2)
    tw = STENCIL.width(title.upper(), ts, 2)
    body.append('<g mask="url(#worn)">' + words(STENCIL, title.upper(), ts, 56, 142, CREAM, spacing=2, edge=6)
                + "</g>")
    body.append(f'<path d="M60,162 C200,157 380,166 {min(w - 80, tw + 58):.0f},159" stroke="{RED}" '
                f'stroke-width="5" fill="none" stroke-linecap="round"/>')
    body.append(words(GILL_C, line, fit(GILL_C, line, 24, w - 130), 60, 204, CREAM_D, edge=2.5))
    body.append(border(w, h))
    return svg(w, h, defs, "".join(body), f"{title}. {line}")


def button(text: str, arrow: bool = True) -> str:
    """A big flat button for a page's top (download or support): navy, a thin brass line, cream letters."""
    size = 16
    tw = GILL.width(text.upper(), size, 1.4)
    w, h = int(tw + (62 if arrow else 40)), 42
    x = 34 if arrow else 20
    body = (f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="5" fill="{NAVY_D}" stroke="{BRASS}" '
            f'stroke-width="1.6"/>')
    if arrow:
        body += (f'<path d="M19,11 V30 M13,24 L19,30 L25,24" stroke="{GOLD}" stroke-width="2.4" fill="none" '
                 f'stroke-linecap="round" stroke-linejoin="round"/>')
    body += words(GILL, text.upper(), size, x, h / 2 + size * .36, CREAM, spacing=1.4)
    return svg(w, h, "", body, text)


def new_mark() -> str:
    w, h = 44, 20
    return svg(w, h, "", f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="3" fill="{RED}"/>'
               + words(GILL, "NEW", 11, w / 2, 14, "#ffffff", "middle", 1.5), "New")
