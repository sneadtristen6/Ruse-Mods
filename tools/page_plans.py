"""The battle plan on the mod list page's banner: Surigao Strait, the Crossing The T channel's own battle. It is the
only drawing on the page; the section and mod cards are plain.

Drawn in a 400 x 200 box on page_art's navy chart: land hatched, the US side in cream and gold, the Japanese in
signal red. A drawing of the battle, not an exact map.

    surigao() -> the SVG (it uses the patterns and filters page_art.chart_defs() defines)"""
from __future__ import annotations

from page_art import CREAM, GOLD, RED, fire, label, land, line_arrow, ship_top, smooth


def poly(pts) -> str:
    return smooth(pts, closed=True)


def surigao() -> str:
    """Surigao Strait, 25 October 1944: the US battle line crosses the T of the Japanese column coming up the
    strait."""
    o = [land(poly([(-90, -40), (112, -40), (124, 14), (104, 60), (120, 106), (98, 152), (82, 240), (-90, 240)])),
         land(poly([(300, -40), (490, -40), (490, 240), (320, 240), (302, 182), (318, 124), (296, 74), (310, 20)]))]
    us = [(128 + 31 * k, 40) for k in range(6)]
    jp = [(211, 108), (207, 140), (212, 172)]
    for k, (x, y) in enumerate(us):
        tx, ty = jp[k % 2]
        o.append(fire(x, y + 3, tx + (k - 2.5) * 2, ty - 8))
    o += [ship_top(x, y, 29, 0) for x, y in us]
    o += [ship_top(x, y, 28, -90, fill=RED) for x, y in jp]
    o.append(line_arrow([(128, 150), (160, 140), (192, 128)], CREAM, 1.3))
    o.append(line_arrow([(292, 158), (262, 146), (230, 132)], CREAM, 1.3))
    o += [label("LEYTE", 60, 186, 12), label("DINAGAT", 352, 196, 11), label("OLDENDORF", 205, 22, 9, GOLD),
          label("NISHIMURA", 230, 160, 9, RED, "start")]
    return "".join(o)
