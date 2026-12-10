"""Words as SVG outlines, read from a TrueType font (glyf outlines only; no hinting). The page's pictures carry their
lettering as shapes, so GitHub shows them the same on every computer, with no font to load.

    f = Font("C:/Windows/Fonts/STENCIL.TTF")
    d, width = f.path("COMMUNITY MODS", size=72, x=80, y=180)   # y is the baseline

Reads the tables head, maxp, cmap (format 4), hhea, hmtx, loca, glyf and kern (format 0). Composite glyphs are put
together from their parts (offsets and a simple scale)."""
from __future__ import annotations

import struct


class Font:
    def __init__(self, file: str):
        self.data = d = open(file, "rb").read()
        n = struct.unpack(">H", d[4:6])[0]
        self.tables = {d[12 + 16 * i:16 + 16 * i].decode("latin-1"): struct.unpack(">II", d[20 + 16 * i:28 + 16 * i])
                       for i in range(n)}
        head = self.table("head")
        self.units = struct.unpack(">H", head[18:20])[0]
        self.long_loca = struct.unpack(">h", head[50:52])[0] == 1
        self.glyph_count = struct.unpack(">H", self.table("maxp")[4:6])[0]
        n_metrics = struct.unpack(">H", self.table("hhea")[34:36])[0]
        hmtx = self.table("hmtx")
        adv = [struct.unpack(">H", hmtx[4 * i:4 * i + 2])[0] for i in range(n_metrics)]
        self.advance = adv + [adv[-1]] * (self.glyph_count - n_metrics)
        loca = self.table("loca")
        if self.long_loca:
            self.loca = list(struct.unpack(f">{self.glyph_count + 1}I", loca[:4 * (self.glyph_count + 1)]))
        else:
            self.loca = [2 * v for v in struct.unpack(f">{self.glyph_count + 1}H", loca[:2 * (self.glyph_count + 1)])]
        self.glyf = self.table("glyf")
        self.cmap = self._cmap()
        self.kern = self._kern()
        self._outlines: dict[int, list] = {}

    def table(self, tag: str) -> bytes:
        off, length = self.tables[tag]
        return self.data[off:off + length]

    def _cmap(self) -> dict[int, int]:
        t = self.table("cmap")
        n = struct.unpack(">H", t[2:4])[0]
        for i in range(n):
            plat, enc, off = struct.unpack(">HHI", t[4 + 8 * i:12 + 8 * i])
            if plat == 3 and enc in (1, 0) and struct.unpack(">H", t[off:off + 2])[0] == 4:
                return self._cmap4(t[off:])
        raise ValueError("no Windows Unicode (format 4) character map")

    @staticmethod
    def _cmap4(t: bytes) -> dict[int, int]:
        segs = struct.unpack(">H", t[6:8])[0] // 2
        ends = struct.unpack(f">{segs}H", t[14:14 + 2 * segs])
        p = 16 + 2 * segs
        starts = struct.unpack(f">{segs}H", t[p:p + 2 * segs])
        deltas = struct.unpack(f">{segs}h", t[p + 2 * segs:p + 4 * segs])
        ro_at = p + 4 * segs
        ranges = struct.unpack(f">{segs}H", t[ro_at:ro_at + 2 * segs])
        out = {}
        for k in range(segs):
            for c in range(starts[k], ends[k] + 1):
                if c == 0xFFFF:
                    continue
                if ranges[k] == 0:
                    g = (c + deltas[k]) & 0xFFFF
                else:
                    at = ro_at + 2 * k + ranges[k] + 2 * (c - starts[k])
                    g = struct.unpack(">H", t[at:at + 2])[0]
                    g = (g + deltas[k]) & 0xFFFF if g else 0
                out[c] = g
        return out

    def _kern(self) -> dict[tuple[int, int], int]:
        if "kern" not in self.tables:
            return {}
        t = self.table("kern")
        out, p = {}, 4
        for _ in range(struct.unpack(">H", t[2:4])[0]):
            length, coverage = struct.unpack(">HH", t[p + 2:p + 6])
            if coverage >> 8 == 0:
                n = struct.unpack(">H", t[p + 6:p + 8])[0]
                for i in range(n):
                    a, b, v = struct.unpack(">HHh", t[p + 14 + 6 * i:p + 20 + 6 * i])
                    out[(a, b)] = v
            p += length
        return out

    def outline(self, g: int) -> list[list[tuple[float, float, bool]]]:
        """The glyph's contours: lists of (x, y, on_curve) in font units."""
        if g in self._outlines:
            return self._outlines[g]
        start, end = self.loca[g], self.loca[g + 1]
        if start == end:
            self._outlines[g] = []
            return []
        b = self.glyf[start:end]
        n = struct.unpack(">h", b[:2])[0]
        contours = self._simple(b, n) if n >= 0 else self._composite(b)
        self._outlines[g] = contours
        return contours

    @staticmethod
    def _simple(b: bytes, n: int) -> list:
        ends = struct.unpack(f">{n}H", b[10:10 + 2 * n])
        p = 10 + 2 * n
        p += 2 + struct.unpack(">H", b[p:p + 2])[0]
        count = ends[-1] + 1 if n else 0
        flags = []
        while len(flags) < count:
            f = b[p]
            p += 1
            flags.append(f)
            if f & 8:
                r = b[p]
                p += 1
                flags += [f] * r
        xs, ys = [], []
        for coords, short, same in ((xs, 2, 16), (ys, 4, 32)):
            v = 0
            for f in flags:
                if f & short:
                    dv = b[p]
                    p += 1
                    v += dv if f & same else -dv
                elif not f & same:
                    v += struct.unpack(">h", b[p:p + 2])[0]
                    p += 2
                coords.append(v)
        out, s = [], 0
        for e in ends:
            out.append([(xs[i], ys[i], bool(flags[i] & 1)) for i in range(s, e + 1)])
            s = e + 1
        return out

    def _composite(self, b: bytes) -> list:
        p, out = 10, []
        while True:
            flags, glyph = struct.unpack(">HH", b[p:p + 4])
            p += 4
            if flags & 1:
                dx, dy = struct.unpack(">hh", b[p:p + 4])
                p += 4
            else:
                dx, dy = struct.unpack(">bb", b[p:p + 2])
                p += 2
            sx = sy = 1.0
            if flags & 8:
                sx = sy = struct.unpack(">h", b[p:p + 2])[0] / 16384
                p += 2
            elif flags & 0x40:
                sx, sy = (v / 16384 for v in struct.unpack(">hh", b[p:p + 4]))
                p += 4
            elif flags & 0x80:
                sx, _, _, sy = (v / 16384 for v in struct.unpack(">hhhh", b[p:p + 8]))
                p += 8
            for c in self.outline(glyph):
                out.append([(x * sx + dx, y * sy + dy, on) for x, y, on in c])
            if not flags & 0x20:
                return out

    def glyph(self, ch: str) -> int:
        return self.cmap.get(ord(ch), 0)

    def width(self, s: str, size: float, spacing: float = 0) -> float:
        k = size / self.units
        gs = [self.glyph(c) for c in s]
        w = sum(self.advance[g] for g in gs) + sum(self.kern.get((a, b), 0) for a, b in zip(gs, gs[1:]))
        return w * k + spacing * max(0, len(s) - 1)

    def path(self, s: str, size: float, x: float, y: float, anchor: str = "start",
             spacing: float = 0) -> tuple[str, float]:
        """An SVG path's d for `s` with its baseline at y; x is its start, middle or end by `anchor`."""
        k = size / self.units
        w = self.width(s, size, spacing)
        x0 = x - (w / 2 if anchor == "middle" else w if anchor == "end" else 0)
        parts, pen = [], x0
        gs = [self.glyph(c) for c in s]
        for i, g in enumerate(gs):
            for c in self.outline(g):
                parts.append(_contour(c, lambda px, py: (pen + px * k, y - py * k)))
            pen += self.advance[g] * k + spacing
            if i + 1 < len(gs):
                pen += self.kern.get((g, gs[i + 1]), 0) * k
        return "".join(parts), w


def _contour(c, at) -> str:
    """One closed contour (TrueType quadratic points, some implied) as path commands."""
    pts = [(*at(x, y), on) for x, y, on in c]
    if not pts:
        return ""
    # start on an on-curve point (or the midpoint of the first two off-curve ones)
    if not pts[0][2]:
        if pts[-1][2]:
            pts = [pts[-1]] + pts[:-1]
        else:
            m = ((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2, True)
            pts = [m] + pts
    f = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
    out = [f"M{f(pts[0][0])} {f(pts[0][1])}"]
    n = len(pts)
    i = 1
    while i <= n:
        p = pts[i % n]
        if p[2]:
            out.append(f"L{f(p[0])} {f(p[1])}")
            i += 1
            continue
        nxt = pts[(i + 1) % n]
        if nxt[2]:
            out.append(f"Q{f(p[0])} {f(p[1])} {f(nxt[0])} {f(nxt[1])}")
            i += 2
        else:
            mx, my = (p[0] + nxt[0]) / 2, (p[1] + nxt[1]) / 2
            out.append(f"Q{f(p[0])} {f(p[1])} {f(mx)} {f(my)}")
            i += 1
    out.append("Z")
    return "".join(out)
