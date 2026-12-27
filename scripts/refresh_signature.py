#!/usr/bin/env python3
"""Only allowlisted public repository metadata and public npm analytics."""
from datetime import datetime, timezone, date
from urllib.request import Request, urlopen
from urllib.parse import quote
from concurrent.futures import ThreadPoolExecutor
from refresh_engineering import api, HEX
from build_signature import DIR, main as render
import json

OWNER='moatazsmohamed'
SELECTED={'haris':'HARIS','icpc-hub':'ICPC Hub','arabic-intl':'arabic-intl','nexo-game':'NEXO','fullstack-starter':'Fullstack Starter','motrix-hub':'MOTRIX HUB','linkscope':'LinkScope'}
def positive(v):
    if type(v) is not int or v<0: raise ValueError('Invalid count')
    return v
def stale(previous): return {**previous,'stale':True} if previous else {}
def main():
    dest=DIR/'data.json'
    old=json.loads(dest.read_text()) if dest.exists() else {}
    today=datetime.now(timezone.utc).date().isoformat()
    out={'schema':1,'as_of':today,'github':stale(old.get('github',{})),'npm':stale(old.get('npm',{}))}
    prior={p['slug']:p for p in old.get('heads',[])}
    public={}
    try:
        rows=api('/users/'+OWNER+'/repos?type=owner&per_page=100')
        public={r['name']:r for r in rows if r.get('name') in SELECTED and r.get('private') is False and r.get('owner',{}).get('login','').lower()==OWNER}
        if set(public)!=set(SELECTED): raise ValueError('Incomplete public repository list')
        out['github']={'repositories':len(public),'stars':sum(positive(r['stargazers_count']) for r in public.values()),'forks':sum(positive(r['forks_count']) for r in public.values()),'checked_at':today,'stale':False}
    except Exception: pass
    def head(item):
        slug,label=item
        try:
            r=public[slug]; branch=r['default_branch']
            c=api(f'/repos/{OWNER}/{slug}/commits/'+quote(branch,safe=''))
            sha=c['sha']; dt=c['commit']['committer']['date'][:10]
            if not HEX.fullmatch(sha): raise ValueError('Bad SHA')
            date.fromisoformat(dt)
            return {'slug':slug,'label':label,'head':sha,'date':dt,'stale':False}
        except Exception:
            return stale(prior.get(slug,{})) or {'slug':slug,'label':label,'head':'','date':'','stale':True}
    with ThreadPoolExecutor(max_workers=4) as pool: out['heads']=list(pool.map(head,SELECTED.items()))
    try:
        req=Request('https://api.npmjs.org/downloads/point/last-month/arabic-intl',headers={'User-Agent':'moataz-signature-lab'})
        with urlopen(req,timeout=12) as res: n=json.load(res)
        if n.get('package')!='arabic-intl': raise ValueError('Wrong package')
        start=date.fromisoformat(n['start']); end=date.fromisoformat(n['end'])
        if start>end: raise ValueError('Invalid window')
        out['npm']={'downloads':positive(n['downloads']),'start':str(start),'end':str(end),'checked_at':today,'stale':False}
    except Exception: pass
    tmp=dest.with_suffix('.tmp');tmp.write_text(json.dumps(out,indent=2)+'\n');tmp.replace(dest)
    render()
if __name__=='__main__':main()
