import unittest
from refresh_intelligence import monthly, classify, ENDPOINTS
from urllib.parse import urlsplit
class IntelligenceTest(unittest.TestCase):
    def test_monthly_aggregation(self):
        self.assertEqual(monthly([{'date':'2026-11-01','count':2},{'date':'2026-11-02','count':3},{'date':'2026-12-01','count':1}]),[{'month':'2026-11','count':5,'observed_days':2},{'month':'2026-12','count':1,'observed_days':1}])
    def test_negative_not_accepted(self):
        with self.assertRaises(ValueError):monthly([{'date':'2026-11-01','count':-1}])
    def test_http_semantics(self):
        self.assertEqual([classify(n) for n in [200,301,403,404,500]],['responded','redirect','restricted','client_error','server_error'])
    def test_public_fixed_endpoints(self):
        self.assertEqual(len({x[1] for x in ENDPOINTS}),len(ENDPOINTS))
        for _,url in ENDPOINTS:
            p=urlsplit(url);self.assertEqual(p.scheme,'https');self.assertFalse(p.username or p.password or p.query or p.fragment)
if __name__=='__main__':unittest.main()
