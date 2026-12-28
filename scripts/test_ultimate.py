import unittest, re, xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path
from build_ultimate import phase, aggregate, DIR, OUT
ROOT=OUT.parents[1]
class UltimateTests(unittest.TestCase):
    def test_cairo_day_night(self):
        self.assertTrue(phase(datetime.fromisoformat('2026-12-28T12:00:00+02:00'))[1])
        self.assertFalse(phase(datetime.fromisoformat('2026-12-28T01:00:00+02:00'))[1])
    def test_language_evidence(self):
        c,n=aggregate([{'languages':{'Python':2}}, {'languages':{'Python':80},'stale':True}, {'languages':{'TypeScript':3}}])
        self.assertEqual((dict(c),n),({'Python':2,'TypeScript':3},2))
    def test_referenced_assets(self):
        txt=(ROOT/'README.md').read_text()
        for ref in re.findall(r'(?:src|srcset|href)="([^"]+)"',txt):
            if ref.startswith(('http','mailto:','#')):continue
            self.assertTrue((ROOT/ref.split('#')[0]).exists(),ref)
    def test_stills(self):
        for p in DIR.glob('*-still.svg'):
            d=ET.parse(p)
            self.assertFalse(any(e.tag.rsplit('}',1)[-1] in ('animate','animateMotion','animateTransform','set') for e in d.iter()),p)
    def test_assets_parse(self):
        for p in OUT.rglob('*.svg'): ET.parse(p)
if __name__=='__main__':unittest.main()
