#!/usr/bin/env python3
"""Refresh public, selected repositories' default branch push checks and releases.

No private repositories, credentials, check logs or user secrets are published.
A missing/blocked check never becomes a success. Network failures retain a
clearly labelled stale snapshot; optional public telemetry cannot break the
existing contribution refresh.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen
import base64, json, os, re

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'assets/blueprint/engineering/data.json'
OWNER='moatazsmohamed'
SELECTED={'haris':'HARIS','icpc-hub':'ICPC Hub','arabic-intl':'arabic-intl',
          'nexo-game':'NEXO','fullstack-starter':'Fullstack Starter','motrix-hub':'MOTRIX HUB'}
HEX=re.compile(r'^[0-9a-f]{40}$')
def today():
    return datetime.now(timezone.utc).date().isoformat()

def api(path, missing=False):
    """Use only api.github.com; fall back to public unauthenticated endpoints."""
    base='https://api.github.com'
    token=os.environ.get('GITHUB_TOKEN')
    headers={'Accept':'application/vnd.github+json','User-Agent':'moataz-engineering-observatory',
             'X-GitHub-Api-Version':'2022-11-28'}
    for authenticated in ([True, False] if token else [False]):
        h=headers.copy()
        if authenticated: h['Authorization']='Bearer '+token
        try:
            with urlopen(Request(base+path,headers=h),timeout=12) as r:
                return json.load(r)
        except HTTPError as e:
            if authenticated and e.code in (401,403,404):
                continue
            if e.code==404 and missing: return None
            raise
    raise RuntimeError('Public GitHub API unavailable')

def classify(runs):
    if not runs: return 'no_run'
    states=[r.get('conclusion') for r in runs]
    if any(c in ('failure','timed_out','action_required','startup_failure') for c in states): return 'failed'
    if any(r.get('status')!='completed' for r in runs): return 'pending'
    if all(c=='success' for c in states): return 'passed'
    return 'mixed'

def run_url(slug,run):
    rid=run.get('id')
    return f'https://github.com/{OWNER}/{slug}/actions/runs/{rid}' if isinstance(rid,int) else f'https://github.com/{OWNER}/{slug}/actions'

def refresh_one(slug,label,previous):
    base=f'/repos/{OWNER}/{slug}'
    try:
        repo=api(base)
        if repo.get('private') or repo.get('visibility') not in ('public',None):
            raise ValueError('Not a public repository')
        branch=repo['default_branch']
        commit=api(base+'/commits/'+quote(branch,safe=''))
        sha=commit['sha']
        if not HEX.fullmatch(sha): raise ValueError('Invalid head SHA')
        head_date=commit['commit']['committer']['date'][:10]
        row={'slug':slug,'label':label,'branch':branch,'head':sha,'head_date':head_date,
             'checked_at':today(),'manifest':None,'stale':False}
    except Exception:
        if previous:
            return {**previous,'stale':True}
        return {'slug':slug,'label':label,'branch':'','head':'','head_date':'','checked_at':'','stale':True,
                'ci':{'state':'unknown','count':0},'release':{'state':'unknown'},'manifest':None}
    # Every query below is independent. Missing data stays unknown.
    try:
        query=urlencode({'branch':branch,'head_sha':sha,'event':'push','per_page':100})
        result=api(base+'/actions/runs?'+query)
        runs=[r for r in result['workflow_runs'] if r.get('head_sha')==sha and r.get('event')=='push']
        state=classify(runs)
        # Avoid a misleading green aggregate when the result was truncated.
        if result.get('total_count',len(runs))>len(runs) and state=='passed': state='mixed'
        row['ci']={'state':state,'count':len(runs),'url':run_url(slug,runs[0]) if runs else f'https://github.com/{OWNER}/{slug}/actions'}
    except Exception:
        row['ci']={'state':'unknown','count':0,'url':f'https://github.com/{OWNER}/{slug}/actions'}
    try:
        release=api(base+'/releases/latest',missing=True)
        if release is None:
            row['release']={'state':'none'}
        elif release.get('draft') or release.get('prerelease'):
            row['release']={'state':'unknown'}
        else:
            tag=release['tag_name']
            row['release']={'state':'published','tag':tag,'date':(release.get('published_at') or '')[:10],
                            'url':f'https://github.com/{OWNER}/{slug}/releases/tag/'+quote(tag,safe='')}
    except Exception:
        row['release']={'state':'unknown'}
    try:
        pkg=api(base+'/contents/package.json?'+urlencode({'ref':sha}),missing=True)
        if pkg and pkg.get('encoding')=='base64':
            raw=json.loads(base64.b64decode(pkg['content']))
            v=raw.get('version')
            if isinstance(v,str): row['manifest']=v[:48]
    except Exception:
        pass
    if slug=='arabic-intl':
        # npm is a separate public registry. Never send GitHub credentials.
        try:
            request=Request('https://registry.npmjs.org/arabic-intl/latest',
                            headers={'Accept':'application/json','User-Agent':'moataz-engineering-observatory'})
            with urlopen(request,timeout=12) as res:
                latest=json.load(res)
            if latest.get('name')!='arabic-intl' or not isinstance(latest.get('version'),str):
                raise ValueError('Invalid package metadata')
            row['npm']={'state':'published','version':latest['version'][:48]}
        except Exception:
            row['npm']={'state':'unknown'}
    return row

def main():
    old=json.loads(DEST.read_text()) if DEST.exists() else {'projects':[]}
    prior={p['slug']:p for p in old.get('projects',[])}
    with ThreadPoolExecutor(max_workers=4) as ex:
        results=list(ex.map(lambda p:refresh_one(p[0],p[1],prior.get(p[0])),SELECTED.items()))
    data={'schema':1,'as_of':today(),'source':'Public GitHub REST: default-branch commit, push Actions runs, latest stable GitHub release, package manifest','projects':results}
    temp=DEST.with_suffix('.tmp')
    temp.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
    temp.replace(DEST)
    print('Engineering snapshot:',len(results),'public repositories; stale:',sum(bool(p.get('stale')) for p in results))
if __name__=='__main__': main()
