"""Guard the black-and-gold profile and unique public project collection."""
import re
import unittest
from pathlib import Path
from html.parser import HTMLParser
import xml.etree.ElementTree as ET
from build_gallery import PROJECTS, BUTTONS, NAV_WIDTH, NAV_HEIGHT
ROOT=Path(__file__).resolve().parents[1]
class GalleryTests(unittest.TestCase):
    def setUp(self): self.r=(ROOT/'README.md').read_text()
    def test_unique_cards(self):
        slugs=re.findall(r'src="assets/blueprint/gallery/project-([a-z]+)\.svg"', self.r)
        self.assertCountEqual(slugs,[p[0] for p in PROJECTS])
        self.assertEqual(len(slugs),len(set(slugs)))
        self.assertNotRegex(self.r,r'src="assets/blueprint/(?:elite/project-|v3/(?:flag-|project-))')
    def test_gold_navigation(self):
        self.assertNotRegex(self.r,r'(?<!\!)\[[^\]]+\]\([^)]*\)')
        for link in re.findall(r'<a\s+href="[^"]+"[^>]*>(.*?)</a>',self.r,re.S):
            self.assertIn('<img ',link)
            self.assertFalse(re.sub(r'<[^>]+>','',link).strip())
        for slug in BUTTONS:
            self.assertIn(f'navigation-v14/cta-{slug}.svg',self.r)
    def test_public_batu(self):
        self.assertIn('href="https://batu-hub.vercel.app/"',self.r)
        self.assertNotIn('github.com/moatazsmohamed/batu-talent-hub',self.r)
        self.assertIn('source private',(ROOT/'docs/PROJECT-GALLERY.md').read_text())
    def test_svg_assets(self):
        for p in (ROOT/'assets/blueprint/gallery').glob('*.svg'):
            self.assertTrue(ET.parse(p).getroot().attrib.get('aria-label'),p)
            if not p.name.startswith("cta-"): self.assertIn(p.relative_to(ROOT).as_posix(),self.r)
    def test_matching_navigation(self):
        pattern=r'src="assets/blueprint/navigation-v14/(cta-[a-z-]+\.svg)" width="(\d+)" height="(\d+)"'
        links=re.findall(pattern,self.r)
        self.assertCountEqual([name for name,_,_ in links], [f'cta-{slug}.svg' for slug in BUTTONS])
        self.assertNotIn('src="assets/blueprint/gallery/cta-',self.r)
        for name,width,height in links:
            self.assertEqual((int(width),int(height)),(NAV_WIDTH,NAV_HEIGHT))
            svg=ET.parse(ROOT/'assets/blueprint/navigation-v14'/name).getroot()
            self.assertEqual(svg.attrib['viewBox'],f'0 0 {NAV_WIDTH} {NAV_HEIGHT}')
            self.assertEqual((svg.attrib['width'],svg.attrib['height']),(width,height))
if __name__=='__main__': unittest.main()
