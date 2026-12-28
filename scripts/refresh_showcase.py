#!/usr/bin/env python3
"""Public project and credential evidence, bounded HTTP observations, no private data."""
import json, re, html, argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit, quote
from urllib.request import Request, urlopen
from refresh_engineering import api
from refresh_intelligence import probe
from build_blueprint import t, rect, svg, GOLD, IVORY, DIM, PANEL, LINE

ROOT=Path(__file__).resolve().parents[1]
DIR=ROOT/'assets/blueprint/showcase'
DIR.mkdir(parents=True,exist_ok=True)
OWNER='moatazsmohamed'
CERT='https://moatazsmohamed.github.io/certificates/'
REPOS={'haris':'HARIS','icpc-hub':'ICPC Hub','nexo-game':'NEXO','motrix-hub':'MOTRIX HUB','linkscope':'LinkScope','ALEXPLORE':'ALEXPLORE','arabic-intl':'arabic-intl','sanad-showcase':'SANAD public showcase','warehouse-manager-showcase':'Warehouse public showcase'}
ENDPOINTS=[
 ('BATU Talent Hub','https://batu-hub.vercel.app/'),
 ('HARIS','https://haris-bay.vercel.app/'),
 ('ICPC Hub','https://icpc-hub.vercel.app/'),
 ('SANAD','https://sanad-academic.vercel.app/'),
 ('NEXO','https://nexo.moataz.is-a.dev/'),
 ('LinkScope','https://linkscope-beryl.vercel.app/'),
 ('Personal portfolio','https://mo3taz.me/'),
 ('Certificates',CERT),
 ('Alexandria Live','https://moatazsmohamed.github.io/developer-lab/alexandria-live/'),
 ('arabic-intl docs','https://moatazsmohamed.github.io/arabic-intl/'),
 ('HARIS screenshot','https://raw.githubusercontent.com/moatazsmohamed/haris/main/docs/screenshots/report.png'),
 ('ICPC screenshot','https://raw.githubusercontent.com/moatazsmohamed/icpc-hub/main/docs/screenshots/03-solve.png'),
 ('SANAD screenshot','https://raw.githubusercontent.com/moatazsmohamed/sanad-showcase/main/02-features.jpg'),
 ('NEXO screenshot','https://raw.githubusercontent.com/moatazsmohamed/nexo-showcase/main/assets/02-bay-of-messages.jpg'),
 ('Warehouse screenshot','https://raw.githubusercontent.com/moatazsmohamed/warehouse-manager-showcase/main/assets/stock-count-step-4.png')
]
VERIFY_HOSTS={'www.credly.com','www.life-global.org','www.hackerrank.com','academy.claude.com','www.coursera.org','coursera.org','www.credly.com','verify.skilljar.com'}
def plain(s):return ' '.join(html.unescape(re.sub(r'<[^>]+>',' ',s)).split())
def parse_credentials(body):
    # Parse only public cards, not the pending section or rendered counters.
    rows=[]
    for m in re.finditer(r'<li\b[^>]*data-issuer="([^"]+)"[^>]*data-topic="([^"]+)"[^>]*>\s*<article\b(.*?)</article>',body,re.S):
        issuer,topic,part=m.groups()
        title=re.search(r'<h3 class="card__title".*?<span class="en">(.*?)</span>',part,re.S)
        date=re.search(r'<span class="card__date".*?<span class="en">(.*?)</span>',part,re.S)
        label=re.search(r'<span class="card__issuer">(.*?)</span>\s*<span class="card__date"',part,re.S)
        url=re.search(r'<a class="verify" href="([^"]+)"',part)
        if not title or not date or not label:continue
        link=html.unescape(url[1]) if url else None
        if link:
            p=urlsplit(link)
            if p.scheme!='https' or p.hostname not in VERIFY_HOSTS or p.username or p.password:link=None
        rows.append({'issuer':plain(label[1]),'title':plain(title[1]),'field':topic,'issued':plain(date[1]),'verify':link})
    if not rows or len({(r['issuer'],r['title']) for r in rows})!=len(rows):raise ValueError('missing or duplicate credentials')
    return rows
def repo_row(item,previous,checked):
    slug,label=item
    try:
        r=api(f'/repos/{OWNER}/{slug}')
        if r.get('private') is not False or r.get('owner',{}).get('login','').lower()!=OWNER:raise ValueError('not public')
        row={'slug':slug,'label':label,'pushed_at':r.get('pushed_at'),'default_branch':r.get('default_branch'),'checked_at':checked,'stale':False}
    except Exception:
        return {**previous.get(slug,{'slug':slug,'label':label,'checked_at':None}),'stale':True}
    try:
        rel=api(f'/repos/{OWNER}/{slug}/releases/latest',missing=True)
        row['release']={'state':'none'} if rel is None else {'state':'published','tag':rel['tag_name'],'date':rel.get('published_at')}
        if rel and (rel.get('draft') or rel.get('prerelease')):row['release']={'state':'unknown'}
    except Exception:row['release']={'state':'unknown'}
    return row
def load(path,default):
    try:return json.loads(path.read_text())
    except (OSError,ValueError):return default
def write_json(path,data):
    tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n');tmp.replace(path)
def md(s):return str(s or '—').replace('|','\\|').replace('\n',' ')
def render_credentials(rows,checked,stale):
    linked=sum(bool(r['verify']) for r in rows);n=len(rows)
    lines=['# Credential evidence','',f'Source: [public credential register]({CERT}). Observed {checked or "unknown"} UTC'+(' (stale snapshot).' if stale else '.'),'',
        f'**{n} listed credentials · {linked} with public issuer links · {n-linked} without a public link.**','',
        'The register is self-published; the issuer link is the evidence path. No public link is not independently verifiable here. In-progress learning is not included. Link presence does not prove validity or issuer endorsement.','',
        '| Credential | Issuer | Issue date | Public proof |','| --- | --- | --- | --- |']
    for r in rows:
        link=f"[Issuer link]({r['verify']})" if r['verify'] else 'No public link'
        lines.append(f"| {md(r['title'])} | {md(r['issuer'])} | {md(r['issued'])} | {link} |")
    (DIR/'credentials.md').write_text('\n'.join(lines)+'\n')
    b=rect(.5,.5,325,86,PANEL,LINE,9)+t(14,24,'Credential evidence',16,IVORY,700)
    b+=t(14,48,f'{n} listed  /  {linked} issuer links',17,GOLD,700)
    b+=t(14,70,('Snapshot stale' if stale else f'{n-linked} without public link · see register'),10.5,DIM)
    svg('showcase/credentials.svg',326,87,b,'Credential register: '+str(n)+' listed, '+str(linked)+' public issuer links')
def render_status(data):
    out=['# Public project and link observations','',f"Checked attempt: **{data['checked_at']} UTC**.",'','HTTP results are one observation, not uptime or vulnerability testing. Redirects, access restrictions and timeouts are distinct from failures. Public repository push dates and latest stable releases are separate; no release is not an error. BATU source is private and excluded.','','[Data sources and methodology](../../../docs/DEVELOPER-INTELLIGENCE.md) · [Real project screens](../../../docs/PROJECT-SCREENS.md)','',
        '## Public websites and sources','','| Link | HTTP observation | Checked UTC |','| --- | --- | --- |']
    for r in data['health']:
        state=r['state']+(' (stale)' if r.get('stale') else '')
        out.append(f"| [{r['label']}]({r['url']}) | {md(r.get('code'))} · {md(state)} | {md(r.get('checked_at'))} |")
    out+=['','## Project repository evidence','','| Public repository | Last push UTC | Latest stable release | Observation |','| --- | --- | --- | --- |']
    for r in data['repos']:
        rel=r.get('release',{}); state=rel.get('state','unknown')
        release=md(rel.get('tag')) if state=='published' else state
        if state=='published':release+=f" ([releases](https://github.com/{OWNER}/{r['slug']}/releases))"
        out.append(f"| [{r['label']}](https://github.com/{OWNER}/{r['slug']}) | {md(r.get('pushed_at'))} | {release} | {'Stale / unknown' if r.get('stale') else 'Observed'} |")
    (DIR/'status.md').write_text('\n'.join(out)+'\n')
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--credential-html',type=Path);a=parser.parse_args()
    now=datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M')
    previous=load(DIR/'observations.json',{})
    old={r['slug']:r for r in previous.get('repos',[])}
    prior={r['url']:r for r in previous.get('health',[])}
    with ThreadPoolExecutor(max_workers=8) as ex:
        health=list(ex.map(lambda r:probe(r,now),ENDPOINTS))
        repos=list(ex.map(lambda r:repo_row(r,old,now),REPOS.items()))
    for i,row in enumerate(health):
        if row['state']=='unknown' and prior.get(row['url'],{}).get('code') is not None:
            health[i]={**prior[row['url']],'stale':True}
        if health[i]['state'] in ('client_error','server_error'):print(f"::warning::Public link observation {health[i]['label']}: {health[i].get('code')}")
    data={'checked_at':now,'health':health,'repos':repos}
    write_json(DIR/'observations.json',data);render_status(data)
    old_cert=load(DIR/'credentials.json',{'rows':[],'checked_at':None})
    try:
        if a.credential_html:body=a.credential_html.read_text()
        else:
            with urlopen(Request(CERT,headers={'User-Agent':'Moataz-Profile-Evidence'}),timeout=12) as response:body=response.read(2_000_000).decode('utf-8')
        rows=parse_credentials(body);cert={'rows':rows,'checked_at':now,'stale':False}
    except Exception:cert={**old_cert,'stale':True}
    write_json(DIR/'credentials.json',cert);render_credentials(cert['rows'],cert['checked_at'],cert['stale'])
if __name__=='__main__':main()
