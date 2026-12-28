"""Guard the black-and-gold profile and unique public project collection."""
import re
import unittest
from pathlib import Path
from html.parser import HTMLParser
import xml.etree.ElementTree as ET
from build_gallery import PROJECTS, BUTTONS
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
        for slug in ('start','portfolio','linkedin','all-projects','intelligence','casebook','notes'):
            self.assertIn(f'gallery/cta-{slug}.svg',self.r)
        first=self.r.split('## Selected work')[0]
        self.assertEqual(len(re.findall(r'gallery/cta-[a-z-]+\.svg',first)),3)
        for width in re.findall(r'gallery/cta-[^"]+"[^>]*width="([^"]+)"',self.r):
            self.assertTrue(width.isdigit() and int(width)<=240,width)
        self.assertNotIn('gallery/cta-live-clock.svg',self.r)
    def test_public_batu(self):
        self.assertIn('href="https://batu-hub.vercel.app/"',self.r)
        self.assertNotIn('github.com/moatazsmohamed/batu-talent-hub',self.r)
        self.assertIn('source private',(ROOT/'docs/PROJECT-GALLERY.md').read_text())
    def test_svg_assets(self):
        for p in (ROOT/'assets/blueprint/gallery').glob('*.svg'):
            self.assertTrue(ET.parse(p).getroot().attrib.get('aria-label'),p)
            if p.name.startswith('project-'):
                self.assertIn(p.relative_to(ROOT).as_posix(),self.r)
    def test_progressive_disclosure(self):
        start=self.r.index('## Selected work')
        end=self.r.index('<details>',start)
        self.assertEqual(len(re.findall(r'gallery/project-[a-z]+\.svg', self.r[start:end])),6)
        m=re.search(r'<summary><strong>More projects.*?</details>', self.r,re.S)
        self.assertIsNotNone(m)
        self.assertEqual(len(re.findall(r'gallery/project-[a-z]+\.svg',m.group())),6)
        self.assertEqual(self.r.count('<details>'),self.r.count('</details>'))
if __name__=='__main__': unittest.main()
