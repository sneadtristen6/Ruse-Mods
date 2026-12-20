"""The mod list's page: every mod placed once with a hook, and README.md and assets/ as make_page.py writes them."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import make_page as mp  # noqa: E402


class PageTest(unittest.TestCase):
    def setUp(self):
        self.mods, self.layout = mp.load()

    def test_layout_places_every_mod_once(self):
        self.assertEqual(mp.problems(self.mods, self.layout), [])

    def test_a_mod_missing_from_the_layout_is_named(self):
        extra = dict(self.mods[0], id="a-new-mod")
        found = mp.problems(self.mods + [extra], self.layout)
        self.assertTrue(any("`a-new-mod` is in no section" in p for p in found))
        self.assertTrue(any("`a-new-mod` has no hook" in p for p in found))

    def test_readme_and_pictures_are_up_to_date(self):
        template = (mp.ROOT / "tools" / "page_template.md").read_text(encoding="utf-8")
        readme, assets = mp.page(self.mods, self.layout, template)
        self.assertEqual((mp.ROOT / "README.md").read_text(encoding="utf-8"), readme,
                         "README.md differs from what tools/make_page.py writes: run it")
        for name, body in assets.items():
            self.assertEqual((mp.ROOT / "assets" / name).read_text(encoding="utf-8"), body, name)

    def test_every_mod_has_its_download_on_the_page(self):
        readme = (mp.ROOT / "README.md").read_text(encoding="utf-8")
        for m in self.mods:
            self.assertIn(f"]({m['download']})", readme, m["id"])

    def test_every_mod_has_a_card_that_leads_to_its_entry(self):
        readme = (mp.ROOT / "README.md").read_text(encoding="utf-8")
        for m in self.mods:
            self.assertTrue((mp.ROOT / "assets" / "cards" / f"{m['id']}.webp").is_file(), m["id"])
            self.assertIn(f'<a href="#mod-{m["id"]}"><img src="assets/cards/{m["id"]}.webp"', readme, m["id"])
            self.assertIn(f'<a id="mod-{m["id"]}"></a>', readme, m["id"])

    def test_a_renamed_section_keeps_its_old_place(self):
        readme = (mp.ROOT / "README.md").read_text(encoding="utf-8")
        for s in self.layout["section"]:
            for k in [s["key"], *s.get("old_keys", [])]:
                self.assertIn(f'<a id="{k}"></a>', readme, s["key"])

    def test_a_place_name_used_twice_is_named(self):
        layout = dict(self.layout, section=[dict(s) for s in self.layout["section"]])
        layout["section"][0]["old_keys"] = [layout["section"][1]["key"]]
        found = mp.problems(self.mods, layout)
        self.assertTrue(any(f"`{layout['section'][1]['key']}` is used by two sections" in p for p in found), found)

    def test_sizes(self):
        self.assertEqual(mp.size_text(1091), "1 KB")
        self.assertEqual(mp.size_text(19422649), "18.5 MB")


if __name__ == "__main__":
    unittest.main()
