import json,re,unittest,xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch
from datetime import datetime
from urllib.parse import urlsplit
from refresh_showcase import DIR,ENDPOINTS,REPOS,parse_credentials,repo_row
from build_ultimate import phase
from build_gallery import PROJECTS,NAV_WIDTH,NAV_HEIGHT
ROOT=Path(__file__).resolve().parents[1]
class ShowcaseTests(unittest.TestCase):
    def test_screenshot_budget_and_provenance(self):
        files=('batu-public','haris','sanad','icpc','nexo','warehouse','preview')
        paths=[DIR/(f+'.jpg') for f in files]
        for p in paths:
            self.assertTrue(p.read_bytes().startswith(b'\xff\xd8'),p)
            self.assertLess(p.stat().st_size,150_000,p)
        self.assertLess(sum(p.stat().st_size for p in paths),500_000)
        doc=(ROOT/'docs/PROJECT-SCREENS.md').read_text()
        for f in files[:-1]:self.assertIn(f'{f}.jpg',doc)
        self.assertIn('independent academic student project',doc.lower())
    def test_credentials(self):
        c=json.loads((DIR/'credentials.json').read_text())
        self.assertEqual(len(c['rows']),len({(x['issuer'],x['title']) for x in c['rows']}))
        for r in c['rows']:
            if r['verify']:self.assertEqual(urlsplit(r['verify']).scheme,'https')
        self.assertIn(f"{sum(bool(r['verify']) for r in c['rows'])} with public issuer links",(DIR/'credentials.md').read_text())
        fixture='<li data-issuer="example" data-topic="web"><article><span class="card__issuer">Example</span><span class="card__date"><span class="en">Jan 1, 2026</span></span><h3 class="card__title"><span class="en">Example &amp; test</span></h3><a class="verify" href="https://evil.invalid/x">Verify</a></article></li>'
        self.assertEqual(parse_credentials(fixture)[0]['title'],'Example & test')
        self.assertIsNone(parse_credentials(fixture)[0]['verify'])
    def test_allowlist_and_private(self):
        self.assertEqual(len(ENDPOINTS),len({u for _,u in ENDPOINTS}))
        for _,u in ENDPOINTS:
            p=urlsplit(u);self.assertEqual(p.scheme,'https');self.assertFalse(p.username or p.password or p.query or p.fragment)
        self.assertNotIn('batu-talent-hub',REPOS)
        with patch('refresh_showcase.api',return_value={'private':True}):
            self.assertTrue(repo_row(('test','Test'),{},'now')['stale'])
        with patch('refresh_showcase.api',side_effect=OSError('offline')):
            self.assertTrue(repo_row(('test','Test'),{'test':{'slug':'test','checked_at':'before'}},'now')['stale'])
    def test_mobile_and_motion(self):
        r=(ROOT/'README.md').read_text()
        for project in PROJECTS:
            name='assets/blueprint/gallery-mobile/project-'+project[0]+'.svg'
            self.assertIn(name,r);self.assertTrue((ROOT/name).is_file())
        for prefix in ('scene-still','scene-light-still'):
            p=ROOT/'assets/blueprint/ultimate'/(prefix+'.svg')
            s=p.read_text();ET.fromstring(s);self.assertNotIn('@keyframes',s);self.assertIn(prefix+'.svg',r)
        self.assertTrue(phase(datetime.fromisoformat('2026-12-28T14:00:00+02:00'))[1])
        self.assertFalse(phase(datetime.fromisoformat('2026-12-28T02:00:00+02:00'))[1])
    def test_shared_brand_and_status(self):
        b=json.loads((ROOT/'docs/BRAND-TOKENS.json').read_text())
        self.assertEqual((b['navigation']['width'],b['navigation']['height']),(NAV_WIDTH,NAV_HEIGHT))
        self.assertEqual(b['timeZone'],'Africa/Cairo')
        d=json.loads((DIR/'observations.json').read_text());self.assertEqual({x['url'] for x in d['health']},{u for _,u in ENDPOINTS})
        self.assertEqual({x['slug'] for x in d['repos']},set(REPOS))
if __name__=='__main__':unittest.main()
