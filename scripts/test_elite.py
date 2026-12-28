"""Smoke tests for product-first discovery and responsive identity."""
import unittest, re, xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class EliteTests(unittest.TestCase):
    def setUp(self): self.r=(ROOT/'README.md').read_text()
    def test_product_first(self):
        self.assertLess(self.r.index('id="featured-projects"'),self.r.index('id="developer-intelligence"'))
        self.assertLess(self.r.index('docs/START-HERE.md'),self.r.index('id="featured-projects"'))
    def test_mobile_and_fallback(self):
        self.assertIn('media="(max-width: 600px)"',self.r)
        self.assertIn('assets/blueprint/ultimate/hero-still.svg',self.r)
        for p in (ROOT/'assets/blueprint/elite').glob('*.svg'):
            root=ET.parse(p).getroot()
            self.assertTrue(root.attrib.get('aria-label'))
            if p.name == "hero-mobile.svg": self.assertIn(p.relative_to(ROOT).as_posix(), self.r)
    def test_new_links(self):
        self.assertTrue((ROOT/'docs/START-HERE.md').exists())
        for path in ('https://github.com/moatazsmohamed/ALEXPLORE','https://github.com/moatazsmohamed/nexo-game','https://nexo.moataz.is-a.dev'):
            self.assertIn(path,self.r+(ROOT/"docs/PROJECT-GALLERY.md").read_text())
    def test_local_images(self):
        for ref in re.findall(r'(?:src|srcset)="([^"]+)"',self.r):
            self.assertTrue((ROOT/ref).is_file(),ref)
if __name__=='__main__':unittest.main()
