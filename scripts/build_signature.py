#!/usr/bin/env python3
"""Render the signature lab from public metadata; missing values stay unknown."""
from build_blueprint import OUT, svg, t, rect, path, panel, circle, icon, GOLD, IVORY, DIM, BG, PANEL, LINE
from blueprint_brand import monogram
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]
DIR=OUT/'signature'; DIR.mkdir(exist_ok=True)
W=1000
MUTED='#77878B'; GREEN='#83C9A2'
def write(name,w,h,b,title):
    svg('signature/'+name+'.svg',w,h,b,title)
def surface(w,h,title,subtitle):
    b=panel(0,0,w,h)
    b+='<defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" stroke="#333C3F" stroke-width=".55" fill="none"/></pattern></defs>'
    b+=rect(1,1,w-2,h-2,'url(#grid)','none',11,'opacity=".5"')
    b+=rect(1,1,3,h-2,GOLD,'none',2)+t(19,30,title,21,IVORY,800)+t(20,49,subtitle,12,DIM)
    b+=path(f'M{w-32} 17h13v13 m-13 0 13 -13',GOLD,width=1.4)
    return b
def center(x,y,text,size=12,col=IVORY,weight=600):
    return t(x,y,text,size,col,weight,False,'text-anchor="middle"')
def dot(x,y,delay=0):
    return circle(x,y,3,GOLD)+f'<circle cx="{x}" cy="{y}" r="3" fill="none" stroke="{GOLD}"><animate attributeName="r" values="3;11" dur="3.4s" begin="-{delay}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="3.4s" begin="-{delay}s" repeatCount="indefinite"/></circle>'
def heading():
    b=surface(1000,85,'Alexandria Signature Lab','Explore the connections, experiments and public signals behind my work.')
    b+=t(20,70,'PROJECT NETWORK  /  OPEN SOURCE  /  EXPERIMENTS  /  COLLABORATION',10,GOLD,600,True)
    b+=dot(944,62,1)
    write('heading',1000,85,b,'Alexandria Signature Lab')
    b=panel(0,0,162,47)+center(81,28,'Signature Lab',13,IVORY,700)+path('M50 36H112',GOLD,width=1.2)
    write('nav',162,47,b,'Signature Lab')
def network():
    w,h=493,305
    b=surface(w,h,'Project network','Documented library extraction + shared engineering themes')
    # Only two extraction edges represent actual dependency history.
    nodes=[(20,72,132,'Madar','Product'),(341,72,132,'Social Intelligence','Product'),(180,141,133,'arabic-intl','Extracted library'),
           (20,217,132,'HARIS','Security UX'),(180,217,133,'LinkScope','Link intelligence'),(341,217,132,'Fullstack Starter','Developer tooling')]
    b+=path('M86 124V147H180 M407 124V147H313',GOLD,width=1.5)
    b+=path('M86 217V199H407V217 M246 199V217','#717D7D',width=1.2,extra='stroke-dasharray="4 4"')
    for i,(x,y,ww,n,sub) in enumerate(nodes):
        b+=rect(x,y,ww,52,'#11171C',GOLD if i==2 else '#4D5250',7)
        b+=center(x+ww/2,y+21,n,11.5,IVORY,700)+center(x+ww/2,y+38,sub,10.5,DIM)
    b+=dot(160,147,0)+dot(331,147,1)+t(20,290,'Solid: extraction history   ·   Dashed: shared TypeScript approach',10.1,DIM)
    write('network',w,h,b,'Project network: Madar and Social Intelligence contributed to arabic-intl; related TypeScript projects')
def signals(data,eng):
    w,h=493,305
    b=surface(w,h,'Public activity radar','Selected default-branch heads · snapshot dates')
    rows=data.get('heads') or [dict(slug=p['slug'],label=p['label'],head=p['head'],date=p['head_date'],stale=p.get('stale',False)) for p in eng.get('projects',[])]
    for i,p in enumerate(rows[:7]):
        y=67+i*30
        b+=rect(19,y,455,26,'#151C20','#333D3C',5)
        b+=circle(30,y+13,3,MUTED if p.get('stale') else GREEN)
        b+=t(42,y+17,p['label'],12,IVORY,700)
        b+=t(252,y+17,(p.get('head') or '—')[:7],11,GOLD,500,True)
        b+=t(463,y+17,('stale' if p.get('stale') else p.get('date') or 'unknown'),10.8,DIM,400,True,'text-anchor="end"')
    b+=t(19,293,'Open for exact commit links · checked '+(data.get('as_of') or eng.get('as_of') or 'not yet'),10.7,DIM)
    write('radar',w,h,b,'Public activity radar with selected default branch commit snapshots')
def impact(data):
    w,h=493,210
    b=surface(w,h,'Open-source impact','Public repository metadata + npm download window')
    m=data.get('github',{}); n=data.get('npm',{})
    def value(v): return f'{v:,}' if isinstance(v,int) else '—'
    for i,(lab,val,sub) in enumerate([('Stars',m.get('stars'),'selected repos'),('Forks',m.get('forks'),'selected repos'),('Downloads',n.get('downloads'),'arabic-intl')]):
        x=19+i*152
        b+=rect(x,68,145,91,'#11171C','#4D5250',7)+t(x+11,88,lab,12,DIM,600)
        b+=t(x+11,124,value(val),26,GOLD,800)+t(x+11,145,sub,10.2,IVORY)
    gstatus=('stale: '+m.get('checked_at','unknown')) if m.get('stale') else (m.get('checked_at') or 'awaiting public API')
    nstatus=(n.get('start','')+' → '+n.get('end','')) if n.get('downloads') is not None else 'awaiting npm API'
    if n.get('stale'): nstatus+=' · stale'
    b+=t(20,180,'GitHub: '+gstatus,10.8,DIM)+t(20,196,'npm: '+nstatus,10.8,DIM)
    write('impact',w,h,b,'Stars and forks across selected public repositories; npm downloads for arabic-intl; missing metrics are not zero')
def evolution():
    w,h=493,210
    b=surface(w,h,'Project evolution','Release milestones + verification path')
    b+=path('M34 77V174',GOLD,width=1.2)
    points=[('15 DEC 2026','ICPC Hub','GitHub release v0.6.1'),('17 DEC 2026','arabic-intl','GitHub release v0.3.0'),('27 DEC 2026','Signature Lab','Public project guides & experiments')]
    for i,(date,name,desc) in enumerate(points):
        y=83+i*45
        b+=dot(34,y,i)+t(51,y-2,date,10,GOLD,600,True)
        b+=t(154,y,name,12.7,IVORY,700)+t(154,y+15,desc,10.7,DIM)
    write('evolution',w,h,b,'Release milestones: ICPC Hub v0.6.1; arabic-intl v0.3.0; Signature Lab')
def blueprints():
    w,h=493,207
    b=surface(w,h,'Engineering blueprints','Architecture patterns · diagrams and linked code')
    groups=[('HARIS','Ownership → surface review'),('LinkScope','Save → shorten → measure'),('arabic-intl','Typed input → localized output'),('Warehouse','Append movement → reconcile')]
    for i,(name,desc) in enumerate(groups):
        x=20+(i%2)*229;y=69+(i//2)*61
        b+=rect(x,y,224,54,'#11171B','#414948',6)+icon(['shield','network','code','layers'][i],x+8,y+11,27)
        b+=t(x+42,y+20,name,13,IVORY,700)+t(x+42,y+38,desc,10.4,DIM)
    write('blueprints',w,h,b,'Engineering blueprints: public design concepts for HARIS, LinkScope, arabic-intl and warehouse showcase')
def experiments():
    w,h=493,207
    b=surface(w,h,'Technical experiments','Runnable Node.js examples · isolated from production')
    for i,(name,desc) in enumerate([('Arabic locale formatting','Numbers & dates · explicit locale options'),('Stock movement ledger','Immutable records · balance invariants')]):
        y=68+i*61
        b+=rect(19,y,455,53,'#10171B','#414948',6)+icon('code' if i==0 else 'layers',30,y+11,30)
        b+=t(73,y+21,name,14,IVORY,700)+t(73,y+40,desc,11,DIM)+t(460,y+21,'NODE',10,GOLD,700,True,'text-anchor="end"')
    b+=t(20,196,'node --test experiments/*.test.mjs',11,GOLD,500,True)
    write('experiments',w,h,b,'Two runnable technical experiments, with Node.js tests')
def collaboration():
    w,h=1000,136
    b=surface(w,h,'Collaboration center','Start with a real repository, issue or engineering guide.')
    for i,(label,sub) in enumerate([('arabic-intl','Locale and packaging'),('Fullstack Starter','RTL and app scaffolding'),('HARIS','Authorized surface review'),('ICPC Hub','Training and practice')]):
        x=20+i*244
        b+=rect(x,67,235,51,'#151C20','#4D5250',6)+t(x+12,87,label,14,IVORY,700)+t(x+12,104,sub,11,DIM)
        b+=path(f'M{x+211} 79h12v12 m-12 0 12 -12',GOLD,width=1.1)
    write('collaboration',w,h,b,'Collaboration center: arabic-intl, Fullstack Starter, HARIS, ICPC Hub')
def skyline():
    w,h=1000,172
    b=panel(0,0,w,h)
    b+='<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#11212B"/><stop offset="1" stop-color="#332A1D"/></linearGradient><radialGradient id="sun"><stop stop-color="#F4C94E" stop-opacity=".45"/><stop offset="1" stop-color="#F4C94E" stop-opacity="0"/></radialGradient><linearGradient id="beam"><stop stop-color="#F4C94E" stop-opacity=".42"/><stop offset="1" stop-color="#F4C94E" stop-opacity="0"/></linearGradient><clipPath id="clip"><rect x="400" y="1" width="599" height="170" rx="10"/></clipPath></defs>'
    b+=rect(402,1,597,169,'url(#sky)','none',10,'opacity=".52"')+'<g clip-path="url(#clip)">'
    b+='<rect x="400" y="1" width="600" height="170" fill="#BC7A28" opacity=".02"><animate attributeName="opacity" values=".02;.18;.02" dur="38s" repeatCount="indefinite"/></rect>'
    b+=circle(862,60,65,'url(#sun)')+circle(862,60,28,'none','#A58D48',extra='opacity=".5"')
    for x,y in [(488,24),(620,37),(699,20),(914,29),(955,56),(770,25)]:
        b+=f'<circle cx="{x}" cy="{y}" r="1.5" fill="{IVORY}"><animate attributeName="opacity" values=".15;.8;.15" dur="5s" begin="-{x%5}s" repeatCount="indefinite"/></circle>'
    b+=path('M425 127 462 116 500 121 540 111 571 125 616 115 653 124 690 110 715 114 751 101 788 115 823 108 860 124 911 111 949 120 1003 113V150H425Z','#927C47','#1D2527',1)
    # Original, schematic shoreline architecture.
    b+=path('M690 120V98H715V86H726V98H742V120 M762 120V89H773V78H786V89H803V120 M895 120V99H910V86H925V99H941V120',GOLD,'#171C20',1.2)
    b+=path('M810 121H880V87H866L860 48H831L825 87H810Z',GOLD,'#252A2A',1.8)
    b+=path('M826 48H865L845 30Z M834 48V64H856V48 M831 67H861 M825 87H866 M820 101H871',IVORY,'none',1.1)
    b+=circle(845,48,30,'url(#sun)')+circle(845,48,3,GOLD)
    b+='<g transform="translate(845 48)"><path d="M0 -4L155 -26V26L0 4Z" fill="url(#beam)"><animateTransform attributeName="transform" type="rotate" values="-19;8;-19" dur="8s" repeatCount="indefinite"/></path></g>'
    for i in range(3):
        yy=137+i*12
        b+=f'<g opacity="{.65-i*.12}"><animateTransform attributeName="transform" type="translate" values="0 0;-22 0;0 0" dur="{7+i*3}s" repeatCount="indefinite"/>'+path(f'M376 {yy} q20 -5 40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0',GOLD,width=.8)+'</g>'
    b+='<g><animateTransform attributeName="transform" type="translate" values="0 0;75 -2;0 0" dur="22s" repeatCount="indefinite"/>'+path('M550 136H602L591 144H561Z M575 133V104 M572 107L554 133H572Z M579 114L594 133H579Z',GOLD,'#222928',1.3)+'</g></g>'
    b+=monogram(25,25,.53,animated=True)+t(26,102,'Built in Alexandria.',28,IVORY,800)+t(27,125,'Engineering from the Mediterranean coast.',13,DIM)+t(27,148,'31° N  ·  EGYPT',11,GOLD,500,True)
    write('skyline',w,h,b,'Built in Alexandria: animated lighthouse beam, sea, sailboat and day-night atmosphere')
def markdown(data,eng):
    rows=data.get('heads') or [dict(slug=p['slug'],label=p['label'],head=p['head'],date=p['head_date'],stale=p.get('stale',False)) for p in eng.get('projects',[])]
    doc=['# Signature Lab — public telemetry','',f"Snapshot: {data.get('as_of') or eng.get('as_of') or 'not yet checked'}. Metadata only; no private repository or account data.",'','## Public activity radar','','| Repository | Exact observed head | Commit date | State |','| --- | --- | --- | --- |']
    for p in rows:
        sha=p.get('head','')
        link=f"[{sha[:7]}](https://github.com/moatazsmohamed/{p['slug']}/commit/{sha})" if sha else 'Unavailable'
        doc.append(f"| [{p['label']}](https://github.com/moatazsmohamed/{p['slug']}) | {link} | {p.get('date') or 'Unknown'} | {'Stale' if p.get('stale') else 'Observed'} |")
    doc+=['','## Impact','', 'Stars and forks are totals across the seven selected public repositories (not all of Moataz’s repositories). They are not unique users.','npm downloads are requests for arabic-intl in the reported date window; they are not unique installs or developers.','']
    for label,key in [('GitHub','github'),('npm','npm')]:
        v=data.get(key,{})
        doc.append(f"- {label}: "+(('stale snapshot; ' if v.get('stale') else '')+', '.join(f'{k}: {val}' for k,val in v.items() if k!='stale') if v else 'Not yet verified.'))
    doc+=['','Data refreshes through the existing scheduled profile workflow. An API failure retains the last observation and labels it stale.','']
    (DIR/'status.md').write_text('\n'.join(doc))
def main():
    data=json.loads((DIR/'data.json').read_text()) if (DIR/'data.json').exists() else {}
    eng=json.loads((OUT/'engineering/data.json').read_text())
    heading();network();signals(data,eng);impact(data);evolution();blueprints();experiments();collaboration();skyline();markdown(data,eng)
if __name__=='__main__':main()
