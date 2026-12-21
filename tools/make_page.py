"""Write the mod list's page: README.md and its pictures in assets/, from index.toml and tools/page_layout.toml.

    python tools/make_page.py          write README.md and assets/*.svg
    python tools/make_page.py --check  say what's wrong with the layout (a mod in no section, a hook missing), write nothing

The page's fixed text (how to install, adding a mod, copyright) is tools/page_template.md; {{NAME}} marks where the
made parts go. The pictures are drawn by tools/page_art.py (the look of the Crossing The T channel and
the R.U.S.E. 2.0 Patreon; the banner's battle plan is tools/page_plans.py), with their lettering from Windows' own
fonts, so this runs on Windows. The sections' cards are plain; each mod's picture card is assets/cards/<id>.webp,
drawn separately to show what that mod does."""
from __future__ import annotations

import argparse
import re
import sys
import tomllib
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/sneadtristen6/Ruse-Mods"
LAUNCHER_PAGE = "#how-to-install"  # the page's own install steps, which hold the Launcher's download



def needs(m):
    """What a player needs to play the mod: every mod on the list plays in RUSE Launcher (the mod manager); an entry
    with min_launcher names that version (the Launcher refuses it before)"""
    low = m.get("min_launcher")
    return f"Plays in [RUSE Launcher]({LAUNCHER_PAGE})" + (f" {low} or newer" if low else "")


def load(root: Path = ROOT) -> tuple[list[dict], dict]:
    index = tomllib.loads((root / "index.toml").read_text(encoding="utf-8"))
    layout = tomllib.loads((root / "tools" / "page_layout.toml").read_text(encoding="utf-8"))
    return index["mod"], layout


def problems(mods: list[dict], layout: dict) -> list[str]:
    """Everything that would make the page wrong: each mod in exactly one section, with a hook; no unknown ids."""
    ids = {m["id"] for m in mods}
    out, seen = [], {}
    places = [k for s in layout["section"] for k in [s.get("key"), *s.get("old_keys", [])]]
    for k in sorted({k for k in places if places.count(k) > 1}):
        out.append(f"the place name `{k}` is used by two sections (a key or an old_keys entry)")
    for s in layout["section"]:
        for key in ("key", "title", "tile", "lead"):
            if key not in s:
                out.append(f"section {s.get('key', '?')} has no `{key}`")
        for i in s["mods"]:
            if i in seen:
                out.append(f"`{i}` is in two sections: {seen[i]} and {s['key']}")
            seen[i] = s["key"]
            if i not in ids:
                out.append(f"`{i}` (section {s['key']}) isn't in index.toml")
    for i in sorted(ids - set(seen)):
        out.append(f"`{i}` is in no section: add it to one in tools/page_layout.toml")
    hooks = layout.get("hooks", {})
    for i in sorted(ids - set(hooks)):
        out.append(f"`{i}` has no hook: add one line for it under [hooks] in tools/page_layout.toml")
    for i, _ in layout.get("picks", []) + layout.get("new", []):
        if i not in ids:
            out.append(f"`{i}` (picks or new) isn't in index.toml")
    if len(layout.get("picks", [])) > 6:
        out.append("more than 6 picks")
    return out


def size_text(n: int) -> str:
    return f"{n / 1048576:.1f} MB" if n >= 1048576 else f"{max(1, round(n / 1024))} KB"


def release_page(m: dict) -> str:
    tag = re.search(r"/releases/download/([^/]+)/", m["download"])
    return f"{REPO}/releases/tag/{tag.group(1)}" if tag else f"{REPO}/releases"


def page(mods: list[dict], layout: dict, template: str) -> tuple[str, dict[str, str]]:
    import page_art as art
    from page_plans import surigao

    by_id = {m["id"]: m for m in mods}
    hooks = layout["hooks"]
    sections = layout["section"]
    new_ids = {i for i, _ in layout.get("new", [])}
    assets = {"banner.svg": art.banner(len(mods), len(sections), surigao()), "get.svg": art.get_button(),
              "new.svg": art.new_mark()}

    def card(i: str, width: int, why: str = "") -> str:
        """A mod's picture card (assets/cards/<id>.webp, drawn for the mod); a click goes to the mod's own entry,
        where its description and its Download button are."""
        m = by_id[i]
        if not (ROOT / "assets" / "cards" / f"{i}.webp").is_file():
            raise ValueError(f"no picture card for {i}: assets/cards/{i}.webp")
        under = f"<br><sub>{escape(why)}</sub>" if why else ""
        return (f'<td align="center" valign="top"><a href="#mod-{i}"><img src="assets/cards/{i}.webp" width="{width}" '
                f'alt="{escape(m["name"])} by {escape(m["author"])}: {escape(hooks[i])}"></a>{under}</td>')

    picks = [card(i, 400, reason) for i, reason in layout.get("picks", [])]
    picks_html = "<table>\n" + "\n".join(
        "<tr>\n" + "\n".join(picks[k:k + 2]) + "\n</tr>" for k in range(0, len(picks), 2)) + "\n</table>"

    tiles = []
    for k, s in enumerate(sections):
        n = len(s["mods"])
        assets[f"tile-{s['key']}.svg"] = art.tile(s, n, 200 + 5 * k)
        assets[f"head-{s['key']}.svg"] = art.strip(s, n, 300 + 5 * k)
        tiles.append(f'<td><a href="#{s["key"]}"><img src="assets/tile-{s["key"]}.svg" width="290" '
                     f'alt="{escape(s["title"])}: {art.mods_count(n)}"></a></td>')
    nav = "<table>\n" + "\n".join(
        "<tr>\n" + "\n".join(tiles[k:k + 3]) + "\n</tr>" for k in range(0, len(tiles), 3)) + "\n</table>"

    new_rows = ["| | Mod | What's new | |", "|:-:|:--|:--|:--|"]
    for i, line in layout.get("new", []):
        m = by_id[i]
        new_rows.append(f'| <img src="assets/new.svg" height="24" alt="New"> | [**{m["name"]} {m["version"]}**](#mod-{i})<br>'
                        f'<sub>by {m["author"]}</sub> | {line} | [Release notes]({release_page(m)}) |')

    parts = []
    for s in sections:
        rows = ["| Mod | What it does | Get it |", "|:--|:--|:-:|"]
        for i in s["mods"]:
            m = by_id[i]
            mark = ' <img src="assets/new.svg" height="20" alt="New">' if i in new_ids else ""
            # each mod has a place of its own on the page, so a link can point at one mod: ...Ruse-Mods#mod-<its id>
            rows.append(f'| <a id="mod-{i}"></a>**{m["name"]}**{mark}<br><sub>by {m["author"]} · {m["version"]}</sub> | {hooks[i]} | '
                        f'[<img src="assets/get.svg" height="30" alt="Download {escape(m["name"])}">]'
                        f'({m["download"]})<br><sub>{size_text(m["size"])}</sub><br><sub>{needs(m)}</sub> |')
        # a section that was renamed keeps its old place names too, so links made to them still land on it
        anchors = "".join(f'<a id="{k}"></a>' for k in [s["key"], *s.get("old_keys", [])])
        cards = [card(i, 260) for i in s["mods"]]
        grid = "<table>\n" + "\n".join(
            "<tr>\n" + "\n".join(cards[k:k + 3]) + "\n</tr>" for k in range(0, len(cards), 3)) + "\n</table>"
        parts.append(
            f'{anchors}\n\n'
            f'<img src="assets/head-{s["key"]}.svg" width="100%" '
            f'alt="{escape(s["title"])}: {art.mods_count(len(s["mods"]))}. {escape(s["lead"])}">\n\n'
            f'{s["lead"]} Click a picture to read what that mod does and download it.\n\n{grid}\n\n' + "\n".join(rows) +
            '\n\n<p align="right"><sub><a href="#find-a-mod">↑ Back to all sections</a></sub></p>\n')

    fill = {"COUNT": str(len(mods)), "SECTIONS_COUNT": str(len(sections)), "PICKS": picks_html, "NAV": nav,
            "NEW": "\n".join(new_rows), "SECTIONS": "\n".join(parts)}
    out = template
    for k, v in fill.items():
        out = out.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{[A-Z_]+\}\}", out)
    if left:
        raise ValueError(f"the template has marks nothing fills: {left}")
    return out, assets


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true", help="only say what's wrong with the layout")
    args = ap.parse_args(argv)
    mods, layout = load()
    bad = problems(mods, layout)
    for b in bad:
        print(b)
    if bad or args.check:
        return 1 if bad else 0
    template = (ROOT / "tools" / "page_template.md").read_text(encoding="utf-8")
    readme, assets = page(mods, layout, template)
    folder = ROOT / "assets"
    folder.mkdir(exist_ok=True)
    unused = sorted(p.name for p in folder.glob("*.svg") if p.name not in assets)
    if unused:
        print("pictures in assets/ the page no longer uses (left in place):", ", ".join(unused))
    for name, body in assets.items():
        (folder / name).write_text(body, encoding="utf-8", newline="\n")
    (ROOT / "README.md").write_text(readme, encoding="utf-8", newline="\n")
    print(f"README.md and {len(assets)} pictures in assets/: {len(mods)} mods in {len(layout['section'])} sections")
    return 0


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).parent))
    sys.exit(main())
