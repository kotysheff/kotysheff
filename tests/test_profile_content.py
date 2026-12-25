import re
from pathlib import Path
import sys
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import profile_projects

SVG = "{http://www.w3.org/2000/svg}"
CARD = re.compile(r"^(?P<project>.+)-(?P<theme>light|dark)(?P<mobile>-mobile)?\.svg$")


def texts(path):
    root = ET.parse(path).getroot()
    return ["".join(element.itertext()).strip() for element in root.iter(f"{SVG}text")]


class ProfileContentTests(unittest.TestCase):
    def test_readme_asset_references_exist(self):
        references = set(re.findall(r"assets/[A-Za-z0-9_./-]+", (ROOT / "README.md").read_text(encoding="utf-8")))
        missing = sorted(reference for reference in references if not (ROOT / reference).is_file())
        self.assertEqual(missing, [])

    def test_all_svgs_are_valid_xml(self):
        for path in sorted((ROOT / "assets").rglob("*.svg")):
            ET.parse(path)

    def test_card_theme_variants_have_same_text(self):
        variants = {}
        for path in (ROOT / "assets" / "last-train" / "cards").glob("*.svg"):
            match = CARD.match(path.name)
            self.assertIsNotNone(match, path.name)
            key = (match["theme"], bool(match["mobile"]))
            variants.setdefault(match["project"], {})[key] = path
        self.assertTrue(variants)
        for project, files in variants.items():
            self.assertEqual(
                set(files),
                {("light", False), ("dark", False), ("light", True), ("dark", True)},
                project,
            )
            for mobile in (False, True):
                self.assertEqual(texts(files[("light", mobile)]), texts(files[("dark", mobile)]), project)

    def test_project_cards_match_source_data(self):
        expected = profile_projects.render_cards()
        actual = {path.name for path in (ROOT / "assets" / "last-train" / "cards").glob("*.svg")}
        self.assertEqual(actual, set(expected))
        for name, content in expected.items():
            self.assertEqual((ROOT / "assets" / "last-train" / "cards" / name).read_text(encoding="utf-8"), content, name)


if __name__ == "__main__":
    unittest.main()
