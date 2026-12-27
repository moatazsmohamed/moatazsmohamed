#!/usr/bin/env python3
"""Fetch public GitHub profile statistics; retain the last valid data on failure."""
import json, os, urllib.request
from pathlib import Path
from datetime import date
from build_blueprint import main as render

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'assets'/'blueprint'/'data.json'
LOGIN='moatazsmohamed'
QUERY="""query($login: String!) {
 user(login: $login) {
  login
  followers { totalCount }
  publicRepos: repositories(privacy: PUBLIC, ownerAffiliations: OWNER) { totalCount }
  contributionsCollection {
   contributionCalendar {
    totalContributions
    weeks { contributionDays { date contributionCount } }
   }
  }
 }
}"""

def normalize(user):
    if user['login'].lower()!=LOGIN:
        raise ValueError('Unexpected GitHub account')
    cal=user['contributionsCollection']['contributionCalendar']
    days=sorted(({'date': q['date'], 'count':q['contributionCount']} for w in cal['weeks'] for q in w['contributionDays']),key=lambda d:d['date'])
    if not days or len({q['date'] for q in days})!=len(days):
        raise ValueError('Invalid contribution calendar')
    for q in days:
        date.fromisoformat(q['date'])
        if not isinstance(q['count'],int) or q['count']<0:
            raise ValueError('Invalid contribution count')
    total=cal['totalContributions']
    if total!=sum(q['count'] for q in days):
        raise ValueError('Contribution count did not reconcile')
    public_repos=user['publicRepos']['totalCount']
    followers=user['followers']['totalCount']
    if min(total,public_repos,followers)<0:
        raise ValueError('Unexpected negative count')
    return {'login':LOGIN,'public_repos':public_repos,'followers':followers,
            'total':total,'days':days,'as_of':days[-1]['date']}

def main():
    token=os.environ.get('GITHUB_TOKEN')
    if not token: raise SystemExit('GITHUB_TOKEN is required')
    req=urllib.request.Request('https://api.github.com/graphql',
        data=json.dumps({'query':QUERY,'variables':{'login':LOGIN}}).encode(),
        headers={'Authorization':'Bearer '+token,'Content-Type':'application/json','User-Agent':'moataz-blueprint'})
    with urllib.request.urlopen(req,timeout=45) as res: payload=json.load(res)
    if payload.get('errors'): raise RuntimeError('GitHub GraphQL returned errors')
    d=normalize(payload['data']['user'])
    tmp=DEST.with_suffix('.tmp')
    tmp.write_text(json.dumps(d,indent=2)+'\n')
    tmp.replace(DEST)
    render()
    try:
        from refresh_engineering import main as refresh_engineering
        refresh_engineering()
    except Exception as exc:
        # Keep the previous engineering snapshot; contribution data still refreshes.
        print("Engineering refresh unavailable:", type(exc).__name__)

    try:
        from refresh_signature import main as refresh_signature
        refresh_signature()
    except Exception as exc:
        print("Signature refresh unavailable:", type(exc).__name__)

    try:
        from refresh_intelligence import main as refresh_intelligence
        refresh_intelligence()
    except Exception as exc:
        print("Intelligence refresh unavailable:", type(exc).__name__)

if __name__=='__main__': main()


