"""The battle plans drawn on the mod list page's cards, one per section and per pick, so no two cards look alike.
Each is drawn in a 400 x 200 box on page_art's navy chart: land hatched, the friendly side in cream and gold, the
enemy in signal red. They are drawings of the events named on the cards, not exact maps.

    PLANS[name]() -> the SVG for that plan (it uses the patterns and filters page_art.chart_defs() defines)"""
from __future__ import annotations

import math

from page_art import (CREAM, CREAM_D, GOLD, INK, NAVY, RED, Rand, big_arrow, fire, label, land, line_arrow, plane,
                      ship_top, smooth, stars, town, tree, unit)

PALE = "#8fa8d4"        # trees and roads drawn on the land, quieter than the cream


def poly(pts) -> str:
    return smooth(pts, closed=True)


def water(pts) -> str:
    d = poly(pts)
    return f'<path d="{d}" fill="{NAVY}"/><path d="{d}" fill="url(#waves)"/>' \
           f'<path d="{d}" fill="none" stroke="{CREAM}" stroke-width="1.2"/>'


def all_land() -> str:
    return land("M-90,-40 H490 V240 H-90 Z")


def woods(n, seed, keep_out=()) -> str:
    r = Rand(seed)
    out = []
    for _ in range(n):
        x, y = -20 + 440 * r(), -10 + 220 * r()
        if all(math.hypot(x - cx, y - cy) > rr for cx, cy, rr in keep_out):
            out.append(tree(x, y, 1.1, PALE))
    return "".join(out)


def chute(x, y, s=1.0) -> str:
    return (f'<path d="M{x - 8 * s:.1f},{y:.1f} Q{x:.1f},{y - 11 * s:.1f} {x + 8 * s:.1f},{y:.1f} Z" fill="{CREAM}" '
            f'stroke="{INK}" stroke-width="1"/><path d="M{x - 8 * s:.1f},{y:.1f} L{x:.1f},{y + 9 * s:.1f} '
            f'L{x + 8 * s:.1f},{y:.1f} M{x:.1f},{y:.1f} V{y + 9 * s:.1f}" stroke="{CREAM}" stroke-width=".8" '
            f'fill="none"/><rect x="{x - 2.5 * s:.1f}" y="{y + 9 * s:.1f}" width="{5 * s:.1f}" height="{4 * s:.1f}" '
            f'fill="{GOLD}"/>')


def factory(x, y) -> str:
    return (f'<path d="M{x - 16},{y + 8} V{y - 4} l8,-7 v7 l8,-7 v7 l8,-7 v7 l8,-7 V{y + 8} Z" fill="{CREAM}" '
            f'stroke="{INK}" stroke-width="1.2"/><rect x="{x + 11}" y="{y - 22}" width="4" height="15" fill="{CREAM}" '
            f'stroke="{INK}" stroke-width="1"/><circle cx="{x + 15}" cy="{y - 27}" r="3" fill="{CREAM_D}" '
            f'fill-opacity=".6"/><circle cx="{x + 19}" cy="{y - 33}" r="4" fill="{CREAM_D}" fill-opacity=".4"/>')


def bunker(x, y) -> str:
    return (f'<rect x="{x - 7}" y="{y - 5}" width="14" height="10" rx="2" fill="{CREAM_D}" stroke="{INK}" '
            f'stroke-width="1.2"/><path d="M{x - 7},{y - 1} h5" stroke="{INK}" stroke-width="2"/>')


def zigzag(x1, y1, x2, y2, color, n=9, amp=3.0) -> str:
    dx, dy = x2 - x1, y2 - y1
    m = math.hypot(dx, dy) or 1
    nx, ny = -dy / m, dx / m
    pts = [f"{x1 + dx * k / n + nx * amp * (k % 2 * 2 - 1) * (0 < k < n):.1f},"
           f"{y1 + dy * k / n + ny * amp * (k % 2 * 2 - 1) * (0 < k < n):.1f}" for k in range(n + 1)]
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="1.4"/>'


def node(x, y, color, r=6) -> str:
    return (f'<circle cx="{x}" cy="{y}" r="{r + 5}" fill="none" stroke="{color}" stroke-opacity=".45"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="1.2"/>')


# --- the plans ---

def surigao() -> str:
    """Surigao Strait, 25 October 1944: the US battle line crosses the T of the Japanese column coming north."""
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


def arsenal() -> str:
    """The arsenal of democracy: tanks off the lines in Detroit, out to the ships."""
    o = [land(poly([(-90, -40), (490, -40), (490, 112), (424, 124), (376, 146), (344, 184), (322, 240), (-90, 240)])),
         water([(30, 14), (44, 10), (50, 40), (44, 78), (34, 74), (32, 44)]),
         water([(64, 8), (96, 4), (112, 22), (100, 46), (80, 40), (70, 26)]),
         water([(114, 66), (150, 54), (178, 50), (172, 60), (134, 72)]),
         factory(100, 96), big_arrow([(124, 150), (200, 170), (300, 168), (366, 146)], 12, 9, GOLD)]
    for row, y in enumerate((88, 112, 136)):
        for c in range(5):
            o.append(unit(160 + 30 * c + (row % 2) * 8, y, "arm", GOLD if c == 4 else CREAM, 0.9))
    o += [ship_top(x, y, 20, a) for x, y, a in ((404, 150, 18), (432, 170, 22), (398, 180, 30))]
    o += [label("DETROIT", 100, 118, 9), label("U.S.A.", 64, 172, 13, CREAM_D),
          label("TO THE FRONT", 250, 192, 9, GOLD)]
    return "".join(o)


def bastogne() -> str:
    """Bastogne, December 1944: the town ringed, its roads cut, supplies from the air, Patton's relief from the south."""
    cx, cy = 200, 92
    o = [all_land(), woods(110, 5, ((cx, cy, 74),))]
    for k in range(7):
        a = 2 * math.pi * k / 7 + .3
        pts = [(cx, cy), (cx + 90 * math.cos(a) + 12 * math.sin(a), cy + 90 * math.sin(a)),
               (cx + 240 * math.cos(a), cy + 240 * math.sin(a))]
        o.append(f'<path d="{smooth(pts)}" stroke="{CREAM_D}" stroke-width="2.2" fill="none"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="44" fill="none" stroke="{CREAM}" stroke-width="1.6" '
             f'stroke-dasharray="5 4"/>')
    for k in range(11):
        a = 2 * math.pi * k / 11
        if 1.25 < a < 1.95:      # the gap Patton's arrow breaks through, to the south
            continue
        o.append(unit(cx + 66 * math.cos(a), cy + 60 * math.sin(a), enemy=True, s=.9))
    o += [big_arrow([(232, 240), (226, 190), (210, 142)], 16, 10, GOLD),
          unit(186, 106, "air", CREAM, .8), unit(214, 106, "air", CREAM, .8),
          chute(164, 62), chute(238, 58), chute(204, 40),
          town(cx, cy, "BASTOGNE", 10, dy=-10), label("101ST AIRBORNE", cx, 126, 8.5),
          label("PATTON · 26 DEC", 246, 186, 9, GOLD, "start")]
    return "".join(o)


def dday() -> str:
    """D-Day, 6 June 1944: the five beaches, the fleet off shore, the airborne behind."""
    o = [land(poly([(-90, 240), (-90, -40), (26, -40), (50, 14), (64, 62), (84, 100), (118, 114), (170, 120),
                    (222, 115), (270, 122), (322, 116), (380, 122), (490, 116), (490, 240)]))]
    o += [ship_top(x, y, 19, 200) for x, y in ((392, 44), (378, 72), (404, 94), (420, 60))]
    for name, x, y in (("UTAH", 82, 98), ("OMAHA", 150, 119), ("GOLD", 214, 116), ("JUNO", 266, 121),
                       ("SWORD", 320, 116)):
        o.append(big_arrow([(x + 34, 34), (x + 18, 72), (x + 4, y - 4)], 12, 8, GOLD))
        o.append(label(name, x + 34, 27, 8.5))
    o += [unit(52, 142, "air"), chute(30, 126, .8), unit(352, 150, "air"), chute(374, 136, .8),
          label("AIRBORNE", 52, 164, 8), label("AIRBORNE", 352, 172, 8), label("NORMANDY", 210, 176, 13, CREAM_D)]
    return "".join(o)


def kursk() -> str:
    """Kursk, July 1943: the bulge in the line, its belts of defences, the two German pincers."""
    front = [(340, -30), (300, 20), (220, 30), (120, 50), (78, 100), (120, 152), (220, 170), (300, 180), (340, 230)]
    o = [all_land(), woods(40, 9, ((230, 100, 120),)),
         f'<path d="{smooth(front)}" fill="none" stroke="{CREAM}" stroke-width="2.4"/>',
         f'<path d="{smooth(front)}" fill="none" stroke="{CREAM}" stroke-width="7" stroke-dasharray="1.5 6"/>']
    for f in (.82, .64):
        inner = [(240 + (x - 240) * f, 100 + (y - 100) * f) for x, y in front]
        o.append(f'<path d="{smooth(inner)}" fill="none" stroke="{CREAM_D}" stroke-width="1.2" '
                 f'stroke-dasharray="4 4"/>')
    o += [big_arrow([(262, -20), (262, 20), (258, 54)], 20, 12, RED),
          big_arrow([(318, 236), (304, 190), (284, 142)], 20, 12, RED)]
    o += [unit(x, y, k) for x, y, k in ((200, 84, "arm"), (168, 112, "inf"), (214, 128, "arm"), (150, 82, "inf"),
                                        (232, 64, "art"))]
    o += [unit(x, y, enemy=True) for x, y in ((214, 16), (180, 26), (60, 100), (250, 186), (214, 182))]
    o += [town(240, 100, "KURSK", 10), label("OREL", 300, 12, 9, RED), label("BELGOROD", 360, 196, 9, RED),
          label("PROKHOROVKA", 296, 138, 8.5, CREAM, "start")]
    return "".join(o)


def sickle() -> str:
    """Blitzkrieg, May 1940: the armour through the Ardennes, across at Sedan, to the Channel at Abbeville."""
    o = [land(poly([(-90, 240), (-90, 74), (10, 64), (56, 50), (96, 38), (132, 20), (156, -10), (170, -40),
                    (490, -40), (490, 240)])),
         f'<path d="{poly([(140, 30), (200, 14), (280, 22), (292, 60), (230, 80), (160, 74)])}" fill="{CREAM}" '
         f'fill-opacity=".08" stroke="{CREAM}" stroke-width="1.4" stroke-dasharray="5 4"/>']
    r = Rand(21)
    for _ in range(30):
        o.append(tree(330 + 90 * r(), 150 + 50 * r(), 1.1, PALE))
    o += [unit(x, y, k) for x, y, k in ((176, 46, "arm"), (208, 32, "inf"), (244, 48, "inf"), (210, 62, "arm"),
                                        (262, 32, "inf"))]
    o += [big_arrow([(392, 176), (310, 152), (214, 112), (130, 84), (54, 66)], 24, 13, RED),
          unit(330, 140, enemy=True), unit(250, 112, enemy=True), unit(170, 80, enemy=True),
          town(126, 24, "DUNKIRK", 8.5, dx=4, dy=-6, anchor="start"), town(300, 164, "SEDAN", 9, dy=18),
          label("ABBEVILLE", 46, 94, 9), label("ARDENNES", 384, 202, 9, CREAM_D)]
    return "".join(o)


def hurtgen() -> str:
    """The Hürtgen Forest, 1944: dense woods, the Kall and its trail, slow pushes against dug-in defenders."""
    kall = [(232, -20), (220, 40), (248, 90), (236, 140), (262, 220)]
    o = [all_land(), woods(220, 33, ((150, 70, 16), (304, 112, 16), (110, 152, 16))),
         f'<path d="{smooth(kall)}" fill="none" stroke="{CREAM}" stroke-width="7"/>',
         f'<path d="{smooth(kall)}" fill="none" stroke="#3a6bb0" stroke-width="4.4"/>',
         f'<path d="{smooth([(150, 70), (200, 86), (250, 98), (304, 112)])}" fill="none" stroke="{CREAM_D}" '
         f'stroke-width="1.8" stroke-dasharray="3 3"/>']
    o += [line_arrow([(20, 60), (76, 64)], GOLD, 2.2, None), line_arrow([(14, 128), (70, 136)], GOLD, 2.2, None),
          big_arrow([(160, 76), (220, 92), (284, 108)], 10, 7, GOLD)]
    o += [unit(x, y, enemy=True) for x, y in ((334, 90), (326, 140), (270, 56), (96, 100), (200, 140))]
    o += [town(150, 70, "VOSSENACK", 8.5), town(304, 112, "SCHMIDT", 8.5, dy=18), town(110, 152, "HÜRTGEN", 8.5),
          label("KALL TRAIL", 214, 120, 8.5, CREAM_D)]
    return "".join(o)


def britain() -> str:
    """The Battle of Britain, 1940: the bombers over the Channel, the radar's reach, the fighters up to meet them."""
    o = [land(poly([(-90, -40), (490, -40), (490, 58), (400, 70), (340, 64), (280, 80), (220, 72), (160, 86),
                    (100, 78), (40, 90), (-90, 86)])),
         land(poly([(-90, 240), (-90, 172), (40, 162), (120, 152), (200, 160), (260, 146), (330, 152), (490, 142),
                    (490, 240)]))]
    for sx, sy in ((110, 80), (230, 74), (330, 66)):
        for rr in (22, 36, 50):
            o.append(f'<path d="M{sx - rr},{sy} A{rr},{rr} 0 0 0 {sx + rr},{sy}" fill="none" stroke="{CREAM}" '
                     f'stroke-opacity=".55" stroke-width="1" stroke-dasharray="3 3"/>')
        o.append(f'<path d="M{sx},{sy} v-9 M{sx - 4},{sy - 6} l4,-3 l4,3" stroke="{CREAM}" stroke-width="1.4" '
                 f'fill="none"/>')
    for gx, gy in ((150, 140), (260, 132), (350, 138)):
        o.append(line_arrow([(gx, gy + 34), (gx - 4, gy + 12)], RED, 1.2))
        o += [plane(gx + dx, gy + dy, .8, 0, RED) for dx, dy in ((0, 0), (-12, 10), (12, 10))]
    for x, y, a, tail in ((120, 104, 160, (90, 70)), (236, 100, 190, (250, 64)), (318, 98, 200, (340, 60))):
        o.append(f'<path d="M{tail[0]},{tail[1]} Q{(tail[0] + x) / 2 + 20},{(tail[1] + y) / 2} {x},{y}" '
                 f'fill="none" stroke="{CREAM}" stroke-opacity=".8" stroke-width="1.4"/>')
        o.append(plane(x, y, .9, a, CREAM))
    o += [town(300, 26, "LONDON", 9), label("CHAIN HOME", 52, 60, 8.5, CREAM_D), label("RAF", 180, 42, 10, GOLD),
          label("LUFTWAFFE", 230, 190, 9, RED)]
    return "".join(o)


def atlantic_wall() -> str:
    """The Atlantic Wall, 1942-44: bunkers along the coast, their guns' reach out to sea, obstacles on the beach."""
    coast = [(196, -40), (182, 20), (198, 70), (178, 120), (194, 170), (184, 240)]
    o = [land(poly(coast + [(490, 240), (490, -40)]))]
    for k, y in enumerate(range(16, 190, 30)):
        x = 196 - 10 * math.sin(y / 32) + 10
        o.append(f'<path d="M{x},{y} L{x - 120},{y - 34} A124,124 0 0 0 {x - 120},{y + 34} Z" fill="{CREAM}" '
                 f'fill-opacity=".07" stroke="{CREAM}" stroke-opacity=".4" stroke-dasharray="3 4"/>')
        o.append(bunker(x, y))
    r = Rand(44)
    for _ in range(34):
        x, y = 150 + 22 * r(), 4 + 190 * r()
        o.append(f'<path d="M{x - 3:.1f},{y - 3:.1f} l6,6 m0,-6 l-6,6" stroke="{CREAM}" stroke-width="1.2"/>')
    trench = " ".join(f"{252 + (6 if k % 2 else -6)},{k * 12 - 6}" for k in range(19))
    o += [f'<polyline points="{trench}" fill="none" stroke="{CREAM_D}" stroke-width="1.6"/>',
          town(226, 50, "CALAIS", 8.5, dx=8, dy=3, anchor="start"),
          town(222, 136, "BOULOGNE", 8.5, dx=8, dy=3, anchor="start"),
          label("ATLANTIC WALL", 330, 96, 11, GOLD), label("FRANCE", 340, 176, 12, CREAM_D)]
    return "".join(o)


def convoy() -> str:
    """Lend-Lease, 1941: convoys across the Atlantic to Britain and on to Murmansk, U-boats waiting."""
    o = [land(poly([(-90, -40), (60, -40), (82, 20), (62, 60), (92, 100), (70, 160), (40, 240), (-90, 240)])),
         land(poly([(318, 30), (338, 36), (344, 60), (352, 90), (330, 104), (312, 96), (318, 70), (306, 50)])),
         land(poly([(280, 62), (294, 58), (298, 80), (284, 90), (276, 78)])),
         land(poly([(370, -40), (490, -40), (490, 62), (444, 46), (402, 30), (372, 10)])),
         f'<path d="{smooth([(84, 100), (180, 116), (260, 96), (312, 76)])}" fill="none" stroke="{GOLD}" '
         f'stroke-width="1.4" stroke-dasharray="5 4"/>',
         f'<path d="{smooth([(330, 30), (360, 14), (420, 26)])}" fill="none" stroke="{GOLD}" stroke-width="1.4" '
         f'stroke-dasharray="5 4"/>']
    for row in range(3):
        for c in range(4):
            o.append(ship_top(156 + 22 * c, 96 + 12 * row + c * 1.5, 15, -6))
    o += [ship_top(x, y, 12, -6, fill=GOLD) for x, y in ((140, 90), (250, 104), (196, 138))]
    for x, y, tx, ty in ((214, 160, 200, 128), (120, 140, 150, 116), (236, 70, 222, 94)):
        o.append(line_arrow([(x, y), (tx, ty)], RED, 1.1))
        o.append(ship_top(x, y, 13, math.degrees(math.atan2(ty - y, tx - x)), fill=RED))
    o += [town(84, 100, "HALIFAX", 8.5, dx=-6, dy=-8, anchor="end"), town(314, 74, "LIVERPOOL", 8.5, dy=-8),
          town(430, 40, "MURMANSK", 8.5, dy=14), label("CONVOY", 194, 82, 9, GOLD),
          label("U-BOATS", 264, 172, 9, RED)]
    return "".join(o)


def tunny() -> str:
    """Colossus, Bletchley Park 1944: the German high command's teleprinter links, heard and broken in England."""
    o = [land(poly([(60, 30), (110, 20), (140, 60), (132, 110), (150, 160), (110, 178), (78, 140), (70, 90)])),
         land(poly([(230, -40), (490, -40), (490, 240), (236, 240), (214, 180), (240, 120), (214, 70), (232, 20)]))]
    berlin, posts = (372, 96), [(296, 40), (300, 156), (262, 102), (420, 160)]
    for x, y in posts:
        o.append(zigzag(berlin[0], berlin[1], x, y, RED))
    for sx, sy in ((136, 66), (134, 128)):
        for x, y in posts[:3]:
            o.append(f'<path d="M{sx},{sy} L{(berlin[0] + x) / 2:.0f},{(berlin[1] + y) / 2:.0f}" stroke="{GOLD}" '
                     f'stroke-opacity=".7" stroke-width="1" stroke-dasharray="2 3"/>')
        o.append(node(sx, sy, CREAM, 3))
    o.append(f'<path d="M136,66 L104,100 M134,128 L104,100" stroke="{GOLD}" stroke-width="1.4"/>')
    o += [node(x, y, RED, 4) for x, y in posts] + [node(*berlin, RED, 7), node(104, 100, GOLD, 7)]
    o.append(f'<rect x="20" y="180" width="360" height="16" fill="{CREAM}" stroke="{INK}"/>')
    r = Rand(7)
    for k in range(58):
        x = 26 + k * 6.1
        o.append(f'<circle cx="{x:.1f}" cy="188" r=".9" fill="{INK}"/>')
        for dy in (-4.5, 4.5):
            if r() < .5:
                o.append(f'<circle cx="{x:.1f}" cy="{188 + dy}" r="1.8" fill="{INK}"/>')
    o += [label("BLETCHLEY PARK", 104, 82, 8.5, GOLD), label("BERLIN", 372, 78, 9, RED), label("TUNNY", 330, 132, 9, RED),
          label("COLOSSUS", 200, 172, 9)]
    return "".join(o)


def camp_show() -> str:
    """USO camp shows: a troupe's tour from base to base, a show at every stop."""
    stops = [(40, 140), (110, 70), (190, 120), (260, 54), (330, 110), (380, 40)]
    r = Rand(12)
    o = []
    for x, y in stops:
        pts = [(x + (18 + 10 * r()) * math.cos(a), y + (12 + 8 * r()) * math.sin(a))
               for a in (k * math.pi / 4 for k in range(8))]
        o.append(land(poly(pts)))
    o.append(f'<path d="{smooth(stops)}" fill="none" stroke="{GOLD}" stroke-width="1.6" stroke-dasharray="6 4"/>')
    o += [stars(x, y, 8, 3.4, GOLD) for x, y in stops]
    o.append(plane(224, 86, 1.1, 60, CREAM))
    o += [label(f"SHOW No.{k + 1}", x, y + 26, 8, CREAM) for k, (x, y) in enumerate(stops)]
    o.append(label("ON TOUR", 300, 180, 12, GOLD))
    return "".join(o)


def fortitude() -> str:
    """Operation Fortitude, 1944: a fake army in Kent aimed at Calais; the real landing goes to Normandy."""
    o = [land(poly([(-90, -40), (270, -40), (262, 10), (250, 48), (200, 64), (140, 74), (80, 84), (20, 92),
                    (-90, 96)])),
         land(poly([(70, 240), (110, 190), (150, 160), (200, 150), (250, 124), (296, 96), (320, 70), (352, 40),
                    (380, -40), (490, -40), (490, 240)]))]
    o += [unit(x, y, "arm", GOLD, .85, dashed=True) for x, y in ((196, 22), (226, 16), (212, 42), (242, 36), (182, 44))]
    o += [big_arrow([(246, 50), (276, 64), (304, 88)], 18, 12, GOLD, dash=True),
          big_arrow([(86, 92), (108, 130), (140, 168)], 14, 9, CREAM)]
    o += [town(316, 92, "CALAIS", 9, dx=8, dy=12, anchor="start"), label("NORMANDY", 156, 196, 9),
          label("FUSAG · FAKE", 214, 8, 9, GOLD), label("THE REAL LANDING", 60, 140, 8, CREAM, "end")]
    return "".join(o)


def order_of_battle() -> str:
    """An order of battle: one headquarters, its branches, its units."""
    o = [f'<rect x="176" y="22" width="48" height="26" fill="{NAVY}" stroke="{GOLD}" stroke-width="1.8"/>',
         f'<path d="M184,22 V8 M184,8 h14 v8 h-14" stroke="{GOLD}" stroke-width="1.6" fill="{GOLD}"/>',
         label("HQ", 200, 40, 11, GOLD)]
    branches = [(70, "arm"), (160, "inf"), (240, "art"), (330, "air")]
    o.append(f'<path d="M200,48 V66 M70,66 H330" stroke="{CREAM_D}" stroke-width="1.4"/>')
    for k, (x, kind) in enumerate(branches):
        o.append(f'<path d="M{x},66 V84 M{x},98 V112 M{x - 30},112 H{x + 30}" stroke="{CREAM_D}" stroke-width="1.2"/>')
        o.append(unit(x, 91, kind, CREAM, 1.0))
        for j, dx in enumerate((-30, 0, 30)):
            o.append(f'<path d="M{x + dx},112 V126" stroke="{CREAM_D}" stroke-width="1.2"/>')
            o.append(unit(x + dx, 134, kind, GOLD if (k + j) % 2 else CREAM, .85))
    o.append(label("ORDER OF BATTLE", 200, 176, 11, CREAM_D))
    return "".join(o)


def last_stand() -> str:
    """A last stand: the town held in a ring, the horde closing from every side."""
    cx, cy = 200, 96
    o = [all_land(), woods(50, 17, ((cx, cy, 90),)),
         f'<rect x="{cx - 34}" y="{cy - 26}" width="68" height="52" fill="none" stroke="{CREAM}" stroke-width="2" '
         f'stroke-dasharray="6 3"/>']
    o += [unit(cx + dx, cy + dy, k, CREAM, .8) for dx, dy, k in ((-22, -14, "inf"), (22, -14, "inf"), (-22, 14, "art"),
                                                              (22, 14, "arm"))]
    r = Rand(31)
    for k in range(26):
        a = 2 * math.pi * k / 26 + r() * .2
        d = 70 + 60 * r()
        x, y = cx + d * math.cos(a), cy + d * .7 * math.sin(a)
        o.append(line_arrow([(x, y), (cx + (d - 22) * math.cos(a), cy + (d - 22) * .7 * math.sin(a))], RED, 1.1, None))
        o.append(unit(x, y, enemy=True, s=.75))
    o.append(label("LAST STAND", cx, cy - 32, 9, GOLD))
    return "".join(o)


def map_sheets() -> str:
    """A pack of maps: six sheets laid out on the chart table, each its own ground."""
    r = Rand(52)
    o = []
    for k in range(6):
        x, y = 70 + (k % 3) * 130, 52 + (k // 3) * 86
        ang = (r() - .5) * 8
        pts = [(x + (14 + 22 * r()) * math.cos(a), y + (10 + 14 * r()) * math.sin(a))
               for a in (j * math.pi / 5 for j in range(10))]
        o.append(f'<g transform="rotate({ang:.1f} {x} {y})"><rect x="{x - 56}" y="{y - 34}" width="112" height="68" '
                 f'fill="{NAVY}" stroke="{CREAM}" stroke-width="1.6"/><rect x="{x - 56}" y="{y - 34}" width="112" '
                 f'height="68" fill="url(#waves)"/>{land(poly(pts))}'
                 f'<path d="M{x - 56},{y - 34} h14 M{x - 56},{y - 34} v10 M{x + 56},{y + 34} h-14 M{x + 56},{y + 34} '
                 f'v-10" stroke="{GOLD}" stroke-width="2.4"/>' + label(f"No.{k + 1}", x + 44, y + 28, 8, CREAM, "end")
                 + "</g>")
    return "".join(o)


def battle_line() -> str:
    """A fleet action: two battle lines side by side, trading broadsides."""
    ours = [(80 + 60 * k, 56) for k in range(5)]
    theirs = [(56 + 60 * k, 126) for k in range(5)]
    o = []
    for (x, y), (tx, ty) in zip(ours, theirs):
        o += [f'<path d="M{x - 40},{y} H{x - 14}" stroke="{CREAM}" stroke-opacity=".35" stroke-width="1"/>',
              f'<path d="M{tx - 40},{ty} H{tx - 14}" stroke="{CREAM}" stroke-opacity=".35" stroke-width="1"/>',
              fire(x + 4, y + 4, tx + 10, ty - 6), fire(tx, ty - 4, x - 6, y + 8, RED)]
    r = Rand(64)
    for _ in range(12):
        x, y = 40 + 330 * r(), (50 if r() < .5 else 120) + 22 * r() - 4
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{2 + 3 * r():.1f}" fill="none" stroke="{CREAM}" '
                 f'stroke-opacity=".7"/>')
    o += [ship_top(x, y, 40, 0) for x, y in ours] + [ship_top(x, y, 40, 0, fill=RED) for x, y in theirs]
    o += [label("BATTLE LINE", 200, 34, 9, GOLD), label("ENEMY LINE", 200, 156, 9, RED)]
    return "".join(o)


def panzer_reserve() -> str:
    """D-Day from the other side: the beachheads on the coast below, the panzer reserve sent down to meet them."""
    o = [land(poly([(-90, -40), (490, -40), (490, 150), (400, 140), (320, 146), (240, 140), (160, 148), (80, 142),
                    (-90, 150)]))]
    for x in (110, 220, 310):
        o.append(f'<path d="M{x - 22},{146} A22,18 0 0 1 {x + 22},{146}" fill="{GOLD}" fill-opacity=".2" '
                 f'stroke="{GOLD}" stroke-width="1.6" stroke-dasharray="4 3"/>')
        o += [ship_top(x + dx, 170 + dy, 12, -90, fill=CREAM) for dx, dy in ((-12, 6), (6, 14), (18, 0))]
    for (x0, y0), (x1, y1) in (((70, 8), (104, 120)), ((210, 0), (216, 112)), ((350, 14), (306, 118))):
        o.append(big_arrow([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 - 6), (x1, y1)], 18, 11, RED))
        o.append(unit(x0, y0 + 14, "arm", RED, .95))
    o += [town(262, 92, "CAEN", 9, dx=8, dy=3, anchor="start"), label("PANZER RESERVE", 136, 16, 9, RED, "start"),
          label("THE BEACHHEADS", 380, 190, 8.5, GOLD, "end")]
    return "".join(o)


def formations() -> str:
    """Move orders in three shapes: column, line and wedge."""
    o = [all_land(), woods(30, 88, ((80, 100, 50), (200, 100, 60), (320, 100, 60)))]
    groups = {"COLUMN": [(80, 54 + 20 * k) for k in range(5)],
              "LINE": [(152 + 24 * k, 112) for k in range(5)],
              "WEDGE": [(320, 64), (298, 84), (342, 84), (276, 104), (364, 104)]}
    for name, pts in groups.items():
        x = sum(p[0] for p in pts) / len(pts)
        top = min(p[1] for p in pts)
        o.append(line_arrow([(x, top - 10), (x, top - 40)], GOLD, 2.2, None))
        o += [unit(px, py, "arm", CREAM, .85) for px, py in pts]
        o.append(label(name, x, 168, 10, CREAM))
    return "".join(o)


PLANS = {"surigao": surigao, "arsenal": arsenal, "bastogne": bastogne, "dday": dday, "kursk": kursk,
         "sickle": sickle, "hurtgen": hurtgen, "britain": britain, "atlantic-wall": atlantic_wall, "convoy": convoy,
         "tunny": tunny, "camp-show": camp_show, "fortitude": fortitude, "order-of-battle": order_of_battle,
         "last-stand": last_stand, "map-sheets": map_sheets, "battle-line": battle_line,
         "panzer-reserve": panzer_reserve, "formations": formations}
