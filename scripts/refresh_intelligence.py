#!/usr/bin/env python3
"""Refresh only allowlisted, public profile information. No Vercel or application tokens."""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError
from urllib.parse import quote
from refresh_engineering import api
import json, base64
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/blueprint'; DIR=OUT/'intelligence'
OWNER='moatazsmohamed'
TECH={'next':'Next.js','react':'React','typescript':'TypeScript','vite':'Vite','three':'Three.js','@supabase/supabase-js':'Supabase','@prisma/client':'Prisma','tailwindcss':'Tailwind CSS','vitest':'Vitest','zod':'Zod','eslint':'ESLint'}
ENDPOINTS=[('BATU Talent Hub','https://batu-hub.vercel.app/'),('HARIS','https://haris-bay.vercel.app/'),('NEXO','https://nexo.moataz.is-a.dev/'),('Portfolio','https://portfolio-moataz.vercel.app'),('ICPC Hub','https://icpc-hub.vercel.app'),('SANAD','https://sanad-academic.vercel.app'),('LinkScope','https://linkscope-beryl.vercel.app'),('arabic-intl docs','https://moatazsmohamed.github.io/arabic-intl/'),('Certificates','https://moatazsmohamed.github.io/certificates/'),('Personal domain','https://mo3taz.me')]
class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*a,**k): return None

def read(p, fallback=None):
    try: return json.loads(p.read_text())
    except (OSError,ValueError): return fallback

def today(): return datetime.now(timezone.utc).date().isoformat()
def monthly(days):
    out=defaultdict(lambda:[0,0])
    for row in days:
        count=row.get('count')
        if type(count)!=int or count<0: raise ValueError('invalid contribution count')
        m=row['date'][:7];out[m][0]+=count;out[m][1]+=1
    return [{'month':m,'count':n,'observed_days':d} for m,(n,d) in sorted(out.items())]
def classify(code):
    if 200<=code<300:return 'responded'
    if 300<=code<400:return 'redirect'
    if code in (401,403,429):return 'restricted'
    if 400<=code<500:return 'client_error'
    if code>=500:return 'server_error'
    return 'unknown'
def probe(row,checked):
    label,url=row
    try:
        req=Request(url,headers={'User-Agent':'Moataz-Public-Profile-Health/1.0'},method='GET')
        with build_opener(NoRedirect).open(req,timeout=8) as r: code=r.status
    except HTTPError as e: code=e.code
    except Exception: return {'label':label,'url':url,'state':'unknown','checked_at':checked}
    return {'label':label,'url':url,'state':classify(code),'code':code,'checked_at':checked}
def project_metadata(c,previous,seed,checked,refresh):
    slug=c['slug']
    prior=previous.get(slug,{})
    if not refresh:
        return {'slug':slug,'dependencies':seed.get(slug,[]),'languages':{},'checked_at':checked,'stale':True}
    base='/repos/'+OWNER+'/'+slug
    try:
        repo=api(base)
        if repo.get('private') is not False or repo.get('owner',{}).get('login','').lower()!=OWNER: raise ValueError('visibility')
        branch=repo['default_branch']
        lang=api(base+'/languages')
        if not isinstance(lang,dict) or any(type(x)!=int or x<0 for x in lang.values()): raise ValueError('language bytes')
        deps=[]
        pkg=api(base+'/contents/package.json?ref='+quote(branch,safe=''),missing=True)
        if pkg is not None:
            if pkg.get('encoding')!='base64': raise ValueError('manifest encoding')
            m=json.loads(base64.b64decode(pkg['content']))
            names=set(m.get('dependencies',{}))|set(m.get('devDependencies',{}))
            deps=[v for k,v in TECH.items() if k in names]
        return {'slug':slug,'dependencies':deps,'languages':lang,'checked_at':checked,'stale':False}
    except Exception:
        return {**(prior or {'slug':slug,'dependencies':seed.get(slug,[]),'languages':{},'checked_at':checked}),'stale':True}
def build(refresh=True):
    checked=today(); old=read(DIR/'data.json',{}) or {}
    catalog=read(DIR/'catalog.json',[]); seed=read(DIR/'dependency-seed.json',{})
    previous={p['slug']:p for p in old.get('metadata',[])}
    contrib=read(OUT/'data.json',{}); eng=read(OUT/'engineering/data.json',{}); sign=read(OUT/'signature/data.json',{})
    with ThreadPoolExecutor(max_workers=8) as pool:
        meta=list(pool.map(lambda c:project_metadata(c,previous,seed,checked,refresh),catalog))
        health=list(pool.map(lambda r:probe(r,checked),ENDPOINTS)) if refresh else [{'label':a,'url':b,'state':'unknown','checked_at':None} for a,b in ENDPOINTS]
    # Preserve prior observation on network failure, but never pretend it was freshly checked.
    last={p['url']:p for p in old.get('health',[])}
    for i,row in enumerate(health):
        if refresh and row['state']=='unknown' and last.get(row['url'],{}).get('code') is not None:
            health[i]={**last[row['url']],'stale':True}
    d={'schema':1,'as_of':checked,'catalog':catalog,'metadata':meta,'health':health,
       'activity':{'as_of':contrib.get('as_of'),'months':monthly(contrib.get('days',[])),'total':contrib.get('total')},
       'engineering':{'as_of':eng.get('as_of'),'projects':eng.get('projects',[])},
       'impact':{'github':sign.get('github',{}),'npm':sign.get('npm',{})},
       'heads':sign.get('heads',[])}
    tmp=DIR/'data.tmp';tmp.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');tmp.replace(DIR/'data.json')
    return d
def main():
    build()
if __name__=='__main__':main()
