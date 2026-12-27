#!/usr/bin/env python3
"""Render the engineering observatory: SVG artwork plus native Markdown evidence."""
from build_blueprint import OUT, svg, t, rect, path, panel, circle, icon, GOLD, IVORY, DIM, BG, PANEL, LINE
from blueprint_brand import monogram
from datetime import date, timedelta
import json, re, xml.etree.ElementTree as ET

DIR=OUT/'engineering'; DIR.mkdir(exist_ok=True)
GREEN='#70C19A'; RED='#E68479'; AMBER='#F4C94E'; MUTED='#AAAFAF'; GRID='#283138'
OWNER='https://github.com/moatazsmohamed'
LABELS={'passed':('PASS',GREEN),'failed':('FAIL',RED),'pending':('RUNNING',AMBER),
        'mixed':('MIXED',AMBER),'no_run':('NO RUN',MUTED),'unknown':('UNKNOWN',MUTED)}
def write(name,w,h,body,label):
    svg('engineering/'+name+'.svg',w,h,body,label)
def surface(w,h):
    return panel(0,0,w,h)+f'<defs><pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" stroke="{GRID}" stroke-width=".6" fill="none"/></pattern></defs>'+rect(1,1,w-2,h-2,'url(#grid)','none',11,'opacity=".45"')
def header(w,h,name,sub):
    return surface(w,h)+rect(1,1,4,h-2,GOLD,'none',2)+t(17,27,name,21,IVORY,800)+t(18,46,sub,12,DIM)
def arrow(x,y,col=GOLD):
    return path(f'M{x-10} {y}h10v10 M{x} {y}l-12 12',col,width=1.2)
def truncate(s,n):
    s=str(s or '')
    return s if len(s)<=n else s[:n-1]+'…'
def heading():
    b=rect(0,0,1000,63,BG,LINE,9)+rect(15,12,3,39,GOLD,'none',1)
    b+=t(28,28,'Engineering Observatory',24,IVORY,800)+t(29,48,'Code, architecture, delivery signals and engineering notes.',13,DIM)
    b+=circle(966,28,5,GOLD)+f'<circle cx="966" cy="28" r="5" fill="none" stroke="{GOLD}"><animate attributeName="r" values="5;14" dur="2.8s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="2.8s" repeatCount="indefinite"/></circle>'
    write('heading',1000,63,b,'Engineering Observatory')
    b=panel(0,0,162,47)+t(81,28,'Engineering',13,IVORY,700,False,'text-anchor="middle"')+path('M58 36H104',GOLD,width=1.2,extra='opacity=".6"')
    write('nav',162,47,b,'Engineering')
def dna():
    w,h=493,270
    b=header(w,h,'Developer DNA','Evidence-based strengths · no invented skill scores')+arrow(473,17)
    items=[('RTL / product UI','arabic-intl · NEXO','code'),('Data & permissions','SANAD · Warehouse','layers'),('Security & reliability','HARIS · MOTRIX HUB','shield'),('APIs & execution','ICPC Hub · Fullstack Starter','network'),('AI-assisted workflows','SANAD · MOTRIX HUB','bolt')]
    for i,(name,proof,k) in enumerate(items):
        yy=61+i*40
        b+=rect(15,yy,462,34,'#141B20','#3C443E',6)+icon(k,24,yy+6,22)
        b+=t(53,yy+15,name,13.2,IVORY,700)+t(53,yy+28,proof,10.8,DIM)
        b+=circle(463,yy+17,2,GOLD)
    write('dna',w,h,b,'Developer DNA: RTL, data, security, APIs and AI workflows')
def architecture():
    w,h=493,270
    b=header(w,h,'Architecture map','Selected flows · separate products, not one system')+arrow(473,17)
    tracks=[('HARIS','Verify owner','Scan surface','Report'),('ICPC','Submit code','Judge','Progress'),('SANAD','Student UI','Typed API','Role checks'),('MOTRIX','Platform APIs','Inventory','Approval')]
    for i,(name,a,c,d) in enumerate(tracks):
        yy=64+i*49
        b+=t(16,yy+11,name,11.5,GOLD,750,True)
        for j,lab in enumerate([a,c,d]):
            xx=100+j*126
            b+=rect(xx,yy-3,115,29,'#11171B','#494B3F',5)+t(xx+57.5,yy+15,lab,11.5,IVORY,600,False,'text-anchor="middle"')
            if j<2:
                b+=path(f'M{xx+115} {yy+11}h10 m-3 -3 3 3 -3 3',GOLD,width=1.1)
                b+=f'<circle cx="{xx+116}" cy="{yy+11}" r="1.6" fill="{GOLD}"><animate attributeName="cx" values="{xx+116};{xx+124};{xx+116}" dur="3.5s" begin="-{i*.45+j*.7}s" repeatCount="indefinite"/></circle>'
    b+=t(17,261,'Open the architecture dossiers and source references.',11.6,DIM)
    write('architecture',w,h,b,'Architecture map: HARIS, ICPC Hub, SANAD and MOTRIX HUB')
MILESTONES=[
 ('26 NOV','MOTRIX HUB','Operations center'),
 ('01 DEC','NEXO','Offline PWA'),
 ('08 DEC','ICPC Hub','Judge safeguards'),
 ('17 DEC','arabic-intl','0.3.0 change set'),
 ('18 DEC','HARIS','Ownership flow'),
 ('27 DEC','Quality','CI / package QA'),
]
def timeline():
    w,h=1000,145
    b=header(w,h,'Engineering timeline','Selected dated commits · not project launch dates')+arrow(979,17)
    b+=path('M76 86H923',GOLD,width=1.5,extra='opacity=".66"')
    for i,(dt,name,desc) in enumerate(MILESTONES):
        x=76+i*(847/5)
        b+=circle(x,86,6,PANEL,GOLD,extra='stroke-width="1.7"')+circle(x,86,2,GOLD)
        b+=t(x,70,dt+' 2026',10.4,GOLD,600,True,'text-anchor="middle"')
        b+=t(x,109,name,13.2,IVORY,700,False,'text-anchor="middle"')+t(x,128,desc,10.7,DIM,400,False,'text-anchor="middle"')
    write('timeline',w,h,b,'Timeline of six documented November and December 2026 commit milestones')
def ci_label(p):
    state=p.get('ci',{}).get('state','unknown')
    label,col=LABELS.get(state,LABELS['unknown'])
    if p.get('stale'): return 'STALE',MUTED
    return label,col
def release_label(p):
    if p.get('stale'): return 'STALE',MUTED
    r=p.get('release',{})
    if r.get('state')=='published': return truncate(r.get('tag'),18),GOLD
    if p.get('npm',{}).get('state')=='published': return 'npm '+truncate(p['npm']['version'],13),GOLD
    if r.get('state')=='none': return 'No release',MUTED
    return 'Not verified',MUTED
def telemetry(data):
    for kind,title,sub in [('quality','Quality dashboard','Selected default-branch push workflows'),('releases','Release radar','GitHub releases / npm · manifest version separate')]:
        w,h=493,282
        b=header(w,h,title,sub)+arrow(473,17)
        for i,p in enumerate(data['projects']):
            y=62+i*32
            b+=rect(15,y,462,29,'#141B20','#353E41',5)
            b+=t(25,y+18,p['label'],12.7,IVORY,650)
            if kind=='quality':
                label,col=ci_label(p)
                b+=t(247,y+18,(p.get('head') or '—')[:7],10.8,DIM,400,True)
                b+=circle(380,y+14,3,col)+t(468,y+18,label,11.2,col,700,True,'text-anchor="end"')
            else:
                label,col=release_label(p)
                mv=p.get('manifest')
                b+=t(244,y+18,('pkg '+truncate(mv,10)) if mv else 'pkg —',10.6,DIM,400,True)
                b+=t(468,y+18,label,11.2,col,700,True,'text-anchor="end"')
        b+=t(17,270,'Snapshot '+str(data.get('as_of','—'))+' · open detailed evidence',10.7,DIM,400,True)
        write(kind,w,h,b,title)
def achievements(d):
    w,h=1000,135
    b=header(w,h,'GitHub activity & achievements','Actual contribution calendar · linked to native GitHub profile')+arrow(979,17)
    days=d.get('days',[])
    end=date.fromisoformat(d['as_of'])
    active=sum(int(q['count'])>0 for q in days)
    last30=sum(int(q['count']) for q in days if date.fromisoformat(q['date'])>end-timedelta(days=30))
    best=max((int(q['count']) for q in days),default=0)
    values=[('Active days',f'{active:,}'),('Last 30 days',f'{last30:,}'),('Peak day',f'{best:,}'),('Public repos',f"{d['public_repos']:,}")]
    for i,(label,v) in enumerate(values):
        x=16+i*247
        b+=rect(x,60,235,58,'#131A20','#414940',6)+t(x+12,80,label,12,DIM)+t(x+12,107,v,24,GOLD,800,True)
    write('achievements',w,h,b,'GitHub activity: active days, last 30 days, peak daily contributions and public repositories')
AWARDS=[
 ('pull-shark','Pull Shark ×4','network'),
 ('pair-extraordinaire','Pair Extraordinaire','layers'),
 ('yolo','YOLO','bolt'),
 ('quickdraw','Quickdraw','code'),
]
def awards():
    for slug,name,k in AWARDS:
        w,h=245,56
        b=surface(w,h)+icon(k,12,16,25)+t(44,25,name,14,IVORY,700)+t(45,42,'GitHub achievement',10.5,DIM)+arrow(230,15)
        write('award-'+slug,w,h,b,name+' — verified on GitHub')
JOURNAL=[
 ('trust','Trust boundaries','HARIS · ICPC Hub','Evidence before action','shield'),
 ('data','Data contracts','SANAD · Warehouse','Roles and stock ledgers','layers'),
 ('shipping','Reliable delivery','arabic-intl · MOTRIX','Package QA and approvals','bolt'),
]
def journal():
    w,h=1000,52
    b=rect(0,0,w,h,BG,LINE,9)+t(17,25,'Engineering journal',21,IVORY,800)+t(18,43,'Documented decisions and tradeoffs from real repositories.',12,DIM)
    write('journal-heading',w,h,b,'Engineering journal')
    for slug,name,repos,desc,k in JOURNAL:
        w,h=326,105
        b=surface(w,h)+icon(k,16,15,32)+t(58,27,name,16.5,IVORY,750)+t(58,47,repos,11.7,GOLD,600)+t(17,78,desc,13,DIM)+arrow(307,16)
        write('journal-'+slug,w,h,b,name)
def skyline():
    w,h=1000,184
    b=surface(w,h)+monogram(26,55,.85,True)+path('M137 31V150',LINE,width=1)
    b+=t(156,64,'Built in Alexandria.',29,IVORY,800)
    b+=t(157,91,'Engineering from the Mediterranean.',15,DIM)+t(157,118,'MOATAZ MOHAMED',12,GOLD,700,True)
    b+='<defs><radialGradient id="skyglow"><stop stop-color="#F4C94E" stop-opacity=".30"/><stop offset="1" stop-color="#F4C94E" stop-opacity="0"/></radialGradient><linearGradient id="beam" x1="0" y1=".5" x2="1" y2=".5"><stop stop-color="#F4C94E" stop-opacity=".45"/><stop offset="1" stop-color="#F4C94E" stop-opacity="0"/></linearGradient></defs>'
    b+=circle(723,60,67,'url(#skyglow)')
    b+=path('M531 149H972',GOLD,width=1.1,extra='opacity=".62"')
    b+=path('M560 149V117H574V106H586V117H602V106H614V117H630V149 M630 149V102H646V88H658V102H674V149 M674 149V118H688V108H700V118H714V149 M714 149V102H730V93H742V102H756V149',GOLD,width=1.2)
    b+=path('M678 102L691 50H714L728 102Z M688 50V37H718V50 M684 37L703 23 722 37Z M698 29V21 M691 51H715 M687 71H719 M683 91H724',GOLD,'#24241D',1.5)
    b+=rect(694,39,21,10,GOLD,'none',1)+f'<g transform="translate(706 43)"><g><path d="M0 0 155 -20 155 20Z" fill="url(#beam)"/><animateTransform attributeName="transform" type="scale" values="1 1;.15 1;1 1" dur="8s" repeatCount="indefinite"/></g></g>'
    b+=path('M647 88V59 L669 67 647 75',GOLD,width=1.3)
    b+=f'<g><animateTransform attributeName="transform" type="translate" values="0 0;16 -2;0 0;-12 2;0 0" dur="12s" repeatCount="indefinite"/>'+path('M835 144h59l-11 11h-39z M862 144V99 M866 103L889 138H866Z M858 104L839 137H858Z',GOLD,width=1.3)+'</g>'
    for i,y in enumerate([159,169,178]):
        d='M525 '+str(y)+' '+''.join('q10 -4 20 0 t20 0 ' for _ in range(11))
        b+=f'<g opacity="{.6-.15*i}">{path(d,GOLD,width=.8)}<animateTransform attributeName="transform" type="translate" values="0 0;10 0;0 0;-10 0;0 0" dur="{7+i*2}s" repeatCount="indefinite"/></g>'
    b+=path('M890 36q10 -12 21 0 9 -7 19 3h-42z',GOLD,width=.9,extra='opacity=".5"')
    b+=path('M959 19a12 12 0 1 0 0 24 10 10 0 1 1 0 -24z',GOLD,width=1,extra='opacity=".65"')
    write('skyline',w,h,b,'Animated Alexandria skyline with lighthouse beam, ship and waves')
def mdesc(v):
    return str(v or '—').replace('|','\\|').replace('\n',' ').replace('[','(').replace(']',')').replace('<','&lt;').replace('>','&gt;').replace(chr(96),'')
def markdown(data,d):
    out=['# Live engineering signals','',f"**Snapshot date:** {data.get('as_of','unknown')} (UTC). Generated daily by GitHub Actions.",
         '','Only the six selected public repositories are monitored. Results describe GitHub Actions push workflow runs for the exact latest default-branch commit, not a new audit or independent code-quality score. No run is not a failure. When access is unavailable, the value is unknown or stale.','',
         '## Quality dashboard','','| Repository | Default-branch commit | Push workflow result | Checked | Evidence |','| --- | --- | --- | --- | --- |']
    for p in data['projects']:
        slug=p['slug']; head=p.get('head',''); branch=mdesc(p.get('branch'))
        commit=f'[{head[:7]}]({OWNER}/{slug}/commit/{head})' if re.fullmatch(r'[0-9a-f]{40}',head) else '—'
        label,_=ci_label(p); url=p.get('ci',{}).get('url',f'{OWNER}/{slug}/actions')
        out.append(f"| [{p['label']}]({OWNER}/{slug}) | {branch} · {commit} | {label} · {p.get('ci',{}).get('count',0)} run(s) | {mdesc(p.get('checked_at'))} | [Actions]({url}) |")
    out+=['','## Release radar','','A package manifest version is **not** a published release. Latest stable GitHub releases are shown only when verified by the release endpoint. npm publication is a separate signal.','',
          '| Repository | Manifest version | Latest stable GitHub release | npm published | Evidence |','| --- | --- | --- | --- | --- |']
    for p in data['projects']:
        slug=p['slug']; r=p.get('release',{}); state=r.get('state','unknown')
        label='Stale snapshot' if p.get('stale') else (mdesc(r.get('tag')) if state=='published' else 'No stable GitHub release' if state=='none' else 'Not verified')
        url=r.get('url',f'{OWNER}/{slug}/releases')
        npm=p.get("npm",{}); npm_label=mdesc(npm.get("version")) if npm.get("state")=="published" and not p.get("stale") else ("Not verified" if slug=="arabic-intl" else "—")
        out.append(f"| [{p['label']}]({OWNER}/{slug}) | {mdesc(p.get('manifest'))} | {label} | {npm_label} | [Releases]({url}) |")
    out+=['','[arabic-intl on npm](https://www.npmjs.com/package/arabic-intl) · [GitHub release history](https://github.com/moatazsmohamed/arabic-intl/releases)','','## Activity and achievements','',
          f"Contribution calendar snapshot: {d['as_of']}. {d['total']:,} contributions in the recorded yearly calendar.",
          '',f'[Native contribution history]({OWNER}#js-contribution-activity-description) · [Native achievements]({OWNER}?tab=achievements) · [Public repositories]({OWNER}?tab=repositories)',
          '', 'Public achievement names observed on 27 Dec 2026 (manual snapshot, not daily award refresh): '+', '.join(f'[{name}]({OWNER}?achievement={slug}&tab=achievements)' for slug,name,_ in AWARDS)+'.',
          '','[Return to profile]('+OWNER+')','']
    (DIR/'status.md').write_text('\n'.join(out),encoding='utf-8')
def main():
    data=json.loads((DIR/'data.json').read_text())
    d=json.loads((OUT/'data.json').read_text())
    assert len(data['projects'])==6
    heading();dna();architecture();timeline();telemetry(data);achievements(d);awards();journal();skyline();markdown(data,d)
    for p in DIR.glob('*.svg'): ET.parse(p)
    print('Validated',len(list(DIR.glob('*.svg'))),'engineering panels')
if __name__=='__main__': main()
