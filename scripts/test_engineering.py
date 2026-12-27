"""Network-free tests for the public telemetry classification and fallback."""
import unittest
from unittest.mock import patch
import refresh_engineering as r

class EngineeringSignalsTest(unittest.TestCase):
    def test_empty_not_failure(self):
        self.assertEqual(r.classify([]),'no_run')
    def test_all_success(self):
        self.assertEqual(r.classify([{'status':'completed','conclusion':'success'}]),'passed')
    def test_pending_never_green(self):
        self.assertEqual(r.classify([{'status':'in_progress','conclusion':None}]),'pending')
    def test_failure_wins(self):
        self.assertEqual(r.classify([{'status':'completed','conclusion':'failure'},{'status':'in_progress'}]),'failed')
    def test_cancelled_never_green(self):
        self.assertEqual(r.classify([{'status':'completed','conclusion':'cancelled'}]),'mixed')
    @patch('refresh_engineering.api',side_effect=OSError('offline'))
    def test_network_failure_retains_stale(self,_):
        previous={'slug':'haris','checked_at':'2026-12-27','ci':{'state':'passed'}}
        self.assertEqual(r.refresh_one('haris','HARIS',previous),{**previous,'stale':True})
    @patch('refresh_engineering.api')
    def test_checks_match_head_and_manifest_separate(self,api):
        sha='a'*40
        api.side_effect=[
            {'private':False,'visibility':'public','default_branch':'main'},
            {'sha':sha,'commit':{'committer':{'date':'2026-12-27T00:00:00Z'}}},
            {'total_count':2,'workflow_runs':[
                {'head_sha':sha,'event':'push','status':'completed','conclusion':'success','id':1},
                {'head_sha':'b'*40,'event':'push','status':'completed','conclusion':'failure','id':2}]},
            {'tag_name':'v1.2.3','published_at':'2026-12-26T00:00:00Z'},
            {'encoding':'base64','content':'eyJ2ZXJzaW9uIjoiMS4yLjQifQ=='},
        ]
        row=r.refresh_one('haris','HARIS',None)
        self.assertEqual(row['ci']['state'],'mixed') # incomplete filtered API result cannot claim all pass
        self.assertEqual(row['release']['tag'],'v1.2.3')
        self.assertEqual(row['manifest'],'1.2.4')

if __name__=='__main__': unittest.main()
