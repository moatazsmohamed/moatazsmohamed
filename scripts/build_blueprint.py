#!/usr/bin/env python3
"""Render the GitHub profile blueprint using only Python's standard library."""
from pathlib import Path
from html import escape
from datetime import date,timedelta
import json, math

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets'/'blueprint'
OUT.mkdir(parents=True,exist_ok=True)
GOLD='#FFD400'; IVORY='#F5F0DE'; DIM='#B5B2A6'; BG='#0A0A0C'; PANEL='#0F1114'; LINE='#3B3E40'
MONO="ui-monospace, SFMono-Regular, Consolas, Liberation Mono, monospace"
SANS="DejaVu Sans, Arial, Helvetica, sans-serif"
def t(x,y,txt,size=16,fill=IVORY,weight=400,mono=False,extra=''):
    return f'<text x="{x}" y="{y}" font-family="{MONO if mono else SANS}" font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{escape(str(txt))}</text>'
def rect(x,y,w,h,fill='none',stroke='none',rx=0,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" {extra}/>'
def path(d,stroke=GOLD,fill='none',width=1.4,extra=''):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def circle(x,y,r,fill='none',stroke='none',extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" {extra}/>'
def panel(x,y,w,h):
    return rect(x+.5,y+.5,w-1,h-1,PANEL,LINE,12)
def svg(name,w,h,body,title):
    (OUT/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title,quote=True)}"><title>{escape(title)}</title>{body}</svg>\n')
def icon(kind,x,y,s=36):
    p={
     'layers':'M4 10 20 2 36 10 20 18Z M4 18 20 26 36 18 M4 26 20 34 36 26',
     'leaf':'M20 34V18 M20 25C3 25 1 9 5 5 16 5 20 14 20 25 M20 25C37 25 39 9 35 5 24 5 20 14 20 25 M20 18C11 8 20 1 20 1 29 8 20 18 20 18',
     'network':'M8 30 19 8 33 28 M8 30 33 28 M19 8 19 24',
     'x':'M3 4H12L36 34H27Z M36 4H27L3 34H12Z',
     'code':'M13 9 3 19 13 29 M27 9 37 19 27 29 M23 5 17 33',
     'shield':'M20 2 35 8V20C35 29 20 37 20 37S5 29 5 20V8Z M12 19 18 25 29 13',
     'bolt':'M22 2 7 22H18L16 37 34 15H23Z',
     'cube':'M20 2 36 11V28L20 37 4 28V11Z M4 11 20 20 36 11 M20 20V37'
    }[kind]
    result=path(p,GOLD,width=2.1)
    if kind=='network':
        result+=''.join(circle(a,b,4,PANEL,GOLD) for a,b in [(8,30),(19,8),(33,28),(19,24)])
    return f'<g transform="translate({x} {y}) scale({s/40})">{result}</g>'

def hero():
    b=rect(0,0,1000,272,BG,LINE,14)
    b+='<defs><pattern id="grid" width="19" height="19" patternUnits="userSpaceOnUse"><path d="M19 0H0V19" fill="none" stroke="#343A3C" stroke-width=".65"/></pattern><radialGradient id="halo"><stop offset="0" stop-color="#F5C842" stop-opacity=".22"/><stop offset="1" stop-color="#F5C842" stop-opacity="0"/></radialGradient><linearGradient id="beam"><stop stop-color="#F5C842" stop-opacity=".05"/><stop offset="1" stop-color="#F5C842" stop-opacity=".30"/></linearGradient><linearGradient id="beamL" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="-210" y2="0"><stop stop-color="#FFD400" stop-opacity=".30"/><stop offset=".55" stop-color="#FFD400" stop-opacity=".08"/><stop offset="1" stop-color="#FFD400" stop-opacity="0"/></linearGradient><linearGradient id="beamR" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="210" y2="0"><stop stop-color="#FFD400" stop-opacity=".30"/><stop offset=".55" stop-color="#FFD400" stop-opacity=".08"/><stop offset="1" stop-color="#FFD400" stop-opacity="0"/></linearGradient><radialGradient id="lampglow"><stop stop-color="#FFD400" stop-opacity=".55"/><stop offset="1" stop-color="#FFD400" stop-opacity="0"/></radialGradient><linearGradient id="shimmer" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F5F0DE"/><stop offset=".45" stop-color="#FFF6C8"/><stop offset=".5" stop-color="#FFD400"/><stop offset=".56" stop-color="#FFF6C8"/><stop offset="1" stop-color="#F5F0DE"/><animateTransform attributeName="gradientTransform" type="translate" values="-1 0;-1 0;1 0;1 0" keyTimes="0;.55;.9;1" dur="10s" repeatCount="indefinite"/></linearGradient><linearGradient id="shimmer2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFD400"/><stop offset=".5" stop-color="#FFF3B0"/><stop offset="1" stop-color="#FFD400"/><animateTransform attributeName="gradientTransform" type="translate" values="-1 0;-1 0;1 0;1 0" keyTimes="0;.55;.9;1" dur="10s" repeatCount="indefinite"/></linearGradient></defs>'
    b+=rect(12,12,976,248,'url(#grid)', '#252B30',10)
    for k,seg in enumerate(['M14 43V14H43','M957 14H986V43','M957 258H986V229','M14 229V258H43']):
        b+=f'<g opacity=".5">{path(seg,GOLD,width=1.6)}<animate attributeName="opacity" values=".45;1;.45" keyTimes="0;.5;1" dur="8s" begin="-{k*2}s" repeatCount="indefinite"/></g>'
    b+=path('M32 59L53 34 62 50 79 34 90 34 70 65 60 65 54 53 42 65 31 65Z',GOLD,GOLD,1)
    b+=path('M69 59L89 34 99 50 116 34 127 34 107 65 97 65 91 53 79 65 68 65Z',GOLD,GOLD,1)
    b+=t(34,104,'Moataz',45,'url(#shimmer)',800)+t(34,153,'Mohamed',45,'url(#shimmer2)',800)
    b+=t(37,180,'Full-stack & AI developer',17,IVORY,600)+t(37,202,'Building Arabic-first products',15,DIM)+t(37,226,'Next.js  /  TypeScript  /  Supabase',13,GOLD,400,True)
    b+=rect(35,239,260,1,GOLD,extra='opacity=".45"')+t(37,252,'ALEXANDRIA, EGYPT',10,DIM,400,True)
    # Architectural elevation: original lighthouse drawing and construction lines.
    for k,(dx,dy) in enumerate([(120,58),(160,120),(205,72),(250,150),(300,95),(345,60),(392,130),(120,170),(180,205),(240,120),(300,190),(355,215),(415,80),(430,150)]):
        b+=f'<circle cx="{dx}" cy="{dy}" r="1.6" fill="{GOLD}" opacity=".08"><animate attributeName="opacity" values=".05;.30;.05" keyTimes="0;.5;1" dur="9s" begin="-{k*0.65}s" repeatCount="indefinite"/></circle>'
    b+=circle(676,99,117,'url(#halo)')+circle(676,143,105,'none','#88723C',extra='stroke-dasharray="3 5"')+circle(676,143,112,'none','#52534A')
    b+=path('M365 221H820 M676 18V253 M420 173H835 M448 97H815', '#65665B',width=.8,extra='stroke-dasharray="4 5"')
    b+='<g><animateTransform attributeName="transform" type="translate" values="0 0;-7 0;0 0" keyTimes="0;.5;1" dur="15s" repeatCount="indefinite"/>'
    b+=path('M434 232 452 221 475 224 499 211 527 213 540 226 560 218 584 226 609 210 630 217 652 208 682 218 706 212 727 228 750 215 772 223 800 216 829 235 846 239H417Z','#C2C0AF','#15191B',1)
    b+='</g>'
    b+='<g opacity=".9"><animateTransform attributeName="transform" type="translate" values="0 0;6 0;0 0" keyTimes="0;.5;1" dur="19s" repeatCount="indefinite"/>'+path('M449 235 468 226 485 234 504 217 518 231 544 226 564 235 587 226 607 233 624 218 649 232 668 222 687 235 706 220 728 237 750 224 774 234 799 223 827 236',DIM,width=.9)+'</g>'
    # Fort and stepped shaft
    b+=path('M492 213V180H508V169H520V180H534V169H546V180H559V169H573V180H588V213Z','#D4D0B9','#202425',1.4)
    b+=path('M738 213V178H750V169H762V178H775V169H787V178H800V213Z','#D4D0B9','#202425',1.4)
    b+=path('M573 214V160H594V151H607V160H620V151H633V160H733V151H746V160H758V214Z',IVORY,'#25282A',1.5)
    for x in range(503,795,15):
        b+=path(f'M{x} 185v25','#847F6B',width=.6)
    for yy in [192,201,210]: b+=path(f'M493 {yy}H800','#817C69',width=.55)
    b+=path('M631 161L641 104H711L721 161Z',IVORY,'#26292A',1.8)
    b+=path('M645 104L652 59H700L707 104Z',IVORY,'#26292A',1.8)
    b+=rect(648,54,56,6,'#B2AC90',IVORY,1)
    b+='<circle cx="676" cy="43" r="34" fill="url(#lampglow)" opacity=".35"><animate attributeName="opacity" values=".22;.55;.22" keyTimes="0;.5;1" dur="6s" repeatCount="indefinite"/></circle>'
    b+=rect(657,32,38,22,'#E4D9A9',IVORY,1)
    b+=path('M654 32 676 16 698 32Z',GOLD,'#292829',1.2)
    b+=rect(672,9,8,8,GOLD,'none',2)
    for x in [661,670,680,690]: b+=rect(x,35,3,15,'#544C32')
    b+='<g transform="translate(676 43)"><g opacity=".9"><animateTransform attributeName="transform" type="scale" values="1 1;.18 1;1 1" keyTimes="0;.5;1" dur="12s" repeatCount="indefinite"/><animate attributeName="opacity" values=".95;.25;.95" keyTimes="0;.5;1" dur="12s" repeatCount="indefinite"/><path d="M0 0 L-210 -25 L-210 25 Z" fill="url(#beamL)"/></g><g opacity=".9"><animateTransform attributeName="transform" type="scale" values="1 1;.18 1;1 1" keyTimes="0;.5;1" dur="12s" begin="-6s" repeatCount="indefinite"/><animate attributeName="opacity" values=".95;.25;.95" keyTimes="0;.5;1" dur="12s" begin="-6s" repeatCount="indefinite"/><path d="M0 0 L210 -25 L210 25 Z" fill="url(#beamR)"/></g></g>'
    b+=path('M649 62H702 M647 76H704 M644 90H708 M640 115H714 M637 132H716 M634 148H719','#85816A',width=.85)
    for y in [70,84,119,139]:
        for x in [663,684]: b+=rect(x,y,7,9,'#3F4140',DIM,1)
    b+=path('M661 161V210H691V161Q676 143 661 161Z','#8C856A','#363936',1.3)
    for x in [601,618,727,744]: b+=rect(x,181,6,13,'#525651',DIM,1)
    b+=path('M631 160H721 M644 104H707 M657 54H695',GOLD,width=1.1)
    # Insets and annotations
    b+=t(833,37,'PHAROS',12,GOLD,700,True)+t(833,53,'Alexandria',11,IVORY,400,True)
    b+=rect(846,65,116,82,'#10151A','#72653E',4)+circle(904,106,30,'none',DIM)+circle(904,106,21,'none','#69685C')+circle(904,106,11,'none',GOLD)+path('M856 106H952 M904 72V140',DIM,width=.8)
    for k,r in enumerate([30,21,11]):
        b+=f'<circle cx="904" cy="106" r="{r}" fill="none" stroke="{GOLD}" stroke-width="1.1" opacity="0"><animate attributeName="opacity" values="0;.5;0" keyTimes="0;.35;1" dur="8s" begin="-{k*2.6}s" repeatCount="indefinite"/></circle>'
    b+='<g><path d="M904 106H931" stroke="'+GOLD+'" stroke-width="1.4" opacity=".8"/><circle cx="904" cy="106" r="3" fill="'+GOLD+'"/><animateTransform attributeName="transform" type="rotate" from="0 904 106" to="360 904 106" dur="8s" repeatCount="indefinite"/></g>'
    b+=rect(846,155,116,82,'#10151A','#72653E',4)+path('M859 226H949 M867 226V212H888V194H897L901 174H907L911 194H920V212H941V226Z M898 174H910L904 164Z M861 216H948 M904 160V232',IVORY,width=.7)+t(854,249,'ELEVATION / STUDY',9,DIM,400,True)
    svg('hero.svg',1000,272,b,'Moataz Mohamed — original Alexandria lighthouse blueprint')

def status(d):
    b=panel(0,0,580,166)+panel(590,0,410,166)
    for a,c in enumerate(['#E66A5E',GOLD,'#62BC7A']): b+=circle(18+a*15,17,4,c)
    b+=t(77,21,'moataz@dev:~',13,DIM,400,True)+path('M1 32H579',LINE,width=1)
    for i,(cmd,val) in enumerate([('whoami','Moataz Mohamed'),('focus','Arabic-first web & mobile products'),('stack','Next.js · TypeScript · React · Supabase')]):
        y=49+33*i
        b+=t(16,y,'> '+cmd,12,GOLD,700,True)+t(27,y+15,val,13,IVORY,400,True)
    b+=t(26,143,'> building...',12,GOLD,400,True)+rect(129,132,7,12,GOLD,extra='opacity=".9"')
    b+=icon('bolt',605,9,20)+t(631,23,'GitHub telemetry',15,IVORY,700)+path('M591 32H999',LINE,width=1)
    metrics=[('Public repositories',d['public_repos']),('Followers',d['followers']),('Yearly contributions',f"{d['total']:,}")]
    for i,(label,v) in enumerate(metrics):
        y=54+i*28
        b+=circle(608,y-4,3,GOLD)+t(619,y,label,13,DIM)+t(982,y,str(v),16,GOLD,700,True,'text-anchor="end"')
    b+=t(605,142,'GitHub API snapshot  ·  '+d['as_of'],10,DIM,400,True)
    svg('status.svg',1000,166,b,'Developer terminal and GitHub telemetry')

PROJECTS=[
 ('madar','Madar','Team operations platform','Expo · Supabase · PostgreSQL','layers'),
 ('saffron','Saffron House','Restaurant, store & staff platform','React · Hono · tRPC','leaf'),
 ('sanad','SANAD','Arabic academic platform','React · tRPC · PostgreSQL','layers'),
 ('social','Social Intelligence','Social media analytics dashboard','React · Supabase · Recharts','network'),
 ('nexo','NEXO','3D game teaching digital safety','Three.js · TypeScript','x'),
 ('arabic-intl','arabic-intl','Arabic formatting utilities','TypeScript · npm · zero deps','code'),
 ('icpc','ICPC Hub','Arabic-first contest training','React · Express · Supabase','cube'),
 ('haris','Haris','Arabic web-security surface scanner','Next.js · TypeScript','shield'),
 ('linkscope','LinkScope','Link management & analytics','TypeScript','network'),
]
def cards():
    for slug,name,desc,stack,k in PROJECTS:
        b=panel(0,0,326,98)+icon(k,13,16,38)
        b+=t(61,27,name,17,IVORY,700)+t(61,48,desc,12,DIM)+t(61,72,stack,10.4,GOLD,400,True)
        b+=path('M301 13H314V26 M314 13 301 26',DIM,width=1.1)
        svg('card-'+slug+'.svg',326,98,b,name+' — '+desc)


LINKS=[
 ('portfolio','Portfolio','https://mo3taz.me','screen'),
 ('linkedin','LinkedIn','https://www.linkedin.com/in/moataz-mohamed-342b32399','in'),
 ('email','Email','mailto:mtzm2225@gmail.com','mail'),
 ('certificates','Certificates','https://moatazsmohamed.github.io/certificates/','seal'),
]
def link_icon(kind,x,y,s=18):
    g=f'<g transform="translate({x} {y}) scale({s/24})" stroke="{GOLD}" stroke-width="1.7" fill="none" stroke-linecap="round" stroke-linejoin="round">'
    if kind=='screen':
        g+='<rect x="2" y="4" width="20" height="14" rx="2"/><path d="M8 22h8M12 18v4"/>'
    elif kind=='in':
        g+='<rect x="2" y="2" width="20" height="20" rx="4"/><path d="M7 10v7M7 7v.6M12 17v-4a2.5 2.5 0 0 1 5 0v4"/>'
    elif kind=='mail':
        g+='<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'
    else:
        g+='<circle cx="12" cy="10" r="6"/><path d="M9 15l-2 7 5-3 5 3-2-7"/>'
    return g+'</g>'

def links():
    for slug,label,url,kind in LINKS:
        w,h=208,44
        b=f'<defs><linearGradient id="sh" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity=".14"/><stop offset=".5" stop-color="{GOLD}" stop-opacity="0"/></linearGradient></defs>'
        b+=rect(.5,.5,w-1,h-1,BG,GOLD,10,extra='stroke-opacity=".45"')
        b+=f'<rect class="anim" x=".5" y=".5" width="{w-1}" height="{h-1}" rx="10" fill="url(#sh)"><animate attributeName="opacity" values=".3;1;.3" dur="6s" repeatCount="indefinite" begin="-{LINKS.index((slug,label,url,kind))*1.1}s"/></rect>'
        b+=link_icon(kind,16,13)
        b+=t(46,27,label,13.5,IVORY,600)
        b+=path('M188 17h7v7 M195 17l-7 7',DIM,width=1)
        svg('link-'+slug+'.svg',w,h,b,label+' link')


def pulse_keys(g):
    a=max(0.0,g-0.004); b=max(a+0.001,g)
    c=min(1.0,b+0.30); e=min(1.0,c+0.20)
    kt=[0.0,a,b,c,e,1.0]; out=[]
    for k in kt:
        if not out or k>out[-1]: out.append(k)
    if out[-1]<1.0: out.append(1.0)
    vals=['0','0','.42','.42','0','0']
    return ';'.join(f'{k:.4f}' for k in out),';'.join(vals[:len(out)])

def snake_layer(d,x0=455,y0=53,cw=20,ch=13,cs=11,dur=24):
    """Gold snake crawling the real contribution cells. SMIL only, closed circuit."""
    data={date.fromisoformat(q['date']):q['count'] for q in d['days']}
    end=date.fromisoformat(d['as_of']); sunday=end-timedelta(days=(end.weekday()+1)%7)
    start=sunday-timedelta(weeks=25)
    cells=[]
    for i in range(26):
        col=[]
        for j in range(7):
            n=data.get(start+timedelta(weeks=i,days=j))
            if n: col.append((i,j))
        if i%2: col.reverse()
        cells+=col
    if len(cells)<4: return ''
    cx=lambda i: x0+i*cw+cs/2
    cy=lambda j: y0+j*ch+cs/2
    pts=[(cx(i),cy(j)) for i,j in cells]
    # return leg along the bottom row closes the circuit
    pts.append((pts[-1][0],cy(6))); pts.append((pts[0][0],cy(6)))
    dist=[0.0]
    for k in range(1,len(pts)):
        dist.append(dist[-1]+math.dist(pts[k-1],pts[k]))
    total=dist[-1]+math.dist(pts[-1],pts[0])
    dpath='M'+' L'.join(f'{round(a,1)} {round(b,1)}' for a,b in pts)+' Z'
    body=9*13                      # 9 body segments, 13px pitch
    if total<=body+40: return ''
    dash=' '.join(['7 6']*9)+f' 0 {round(total-body,1)}'
    anim=f'<animate attributeName="stroke-dashoffset" values="0;-{round(total,1)}" dur="{dur}s" repeatCount="indefinite"/>'
    b=''
    # trail: cells the snake has passed glow for a while
    for k,(i,j) in enumerate(cells):
        g=(dist[k]-body)%total/total
        kt,vals=pulse_keys(g)
        b+=f'<rect x="{x0+i*cw}" y="{y0+j*ch}" width="{cs}" height="{cs}" rx="2" fill="#FFE97A" opacity="0"><animate attributeName="opacity" values="{vals}" keyTimes="{kt}" dur="{dur}s" repeatCount="indefinite"/></rect>'
    b+=f'<g opacity=".9">'
    b+=f'<path d="{dpath}" fill="none" stroke="#08090B" stroke-opacity=".55" stroke-width="11" stroke-dasharray="{dash}" stroke-linecap="round" stroke-linejoin="round">{anim}</path>'
    b+=f'<path d="{dpath}" fill="none" stroke="{GOLD}" stroke-opacity=".22" stroke-width="12" stroke-dasharray="{dash}" stroke-linecap="round" stroke-linejoin="round">{anim}</path>'
    b+=f'<path d="{dpath}" fill="none" stroke="#FFFDF5" stroke-width="7" stroke-dasharray="{dash}" stroke-linecap="round" stroke-linejoin="round">{anim}</path>'
    b+='</g>'
    head=f'<g><circle cx="0" cy="0" r="11" fill="{GOLD}" opacity=".18"/><rect x="-6" y="-5" width="12" height="10" rx="3.5" fill="#FFFDF5" stroke="{GOLD}" stroke-width="1.2"/><circle cx="2.4" cy="-2" r="1.5" fill="{BG}"/><circle cx="2.4" cy="2" r="1.5" fill="{BG}"/><animateMotion dur="{dur}s" begin="-{round(body/total*dur,2)}s" repeatCount="indefinite" rotate="auto" path="{dpath}"/></g>'
    return b+head

def activity(d):
    b=panel(0,0,396,175)+panel(406,0,594,175)
    b+=icon('layers',15,13,22)+t(43,28,'Tech stack',16,IVORY,700)
    chips=['Next.js','React','TypeScript','Node.js','Tailwind CSS','Supabase','PostgreSQL','Linux','Git / GitHub','Vercel']
    x,y=15,43
    for c in chips:
        w=len(c)*7.5+28
        if x+w>382: x=15;y+=35
        b+=rect(x,y,w,27,'#171B20','#50504B',6)+circle(x+10,y+13,2.8,GOLD)+t(x+18,y+18,c,11.5,IVORY,600)
        x+=w+7
    b+=icon('network',420,12,22)+t(447,28,'Contribution activity',16,IVORY,700)
    b+=t(981,28,'LAST 26 WEEKS',10,DIM,400,True,'text-anchor="end"')
    data={date.fromisoformat(q['date']):q['count'] for q in d['days']}
    end=date.fromisoformat(d['as_of']); sunday=end-timedelta(days=(end.weekday()+1)%7)
    start=sunday-timedelta(weeks=25); values=sorted(c for dt,c in data.items() if dt>=start and c>0)
    cuts=[values[int((len(values)-1)*p)] for p in (.25,.5,.75)] if values else [1,2,3]
    palette=['#252B31','#5C4D20','#987828','#D2A637',GOLD]
    for i in range(26):
        dt=start+timedelta(weeks=i)
        if i==0 or dt.day<=7: b+=t(455+i*20,47,dt.strftime('%b'),9,DIM,400,True)
        for j in range(7):
            day=dt+timedelta(days=j); n=data.get(day)
            if n is None: continue
            color=palette[0 if n==0 else 1+sum(n>c for c in cuts)]
            b+=f'<rect x="{455+i*20}" y="{53+j*13}" width="11" height="11" rx="2" fill="{color}"><title>{day}: {n} contributions</title></rect>'
    for j,label in [(1,'Mon'),(3,'Wed'),(5,'Fri')]: b+=t(425,62+j*13,label,9,DIM,400,True)
    b+=t(425,162,'Less',10,DIM)
    for i,col in enumerate(palette): b+=rect(455+i*15,151,11,11,col,'none',2)
    b+=t(535,162,'More',10,DIM)+t(981,162,'Updated '+d['as_of'],10,DIM,400,True,'text-anchor="end"')
    b+=snake_layer(d)
    svg('activity.svg',1000,175,b,'Tech stack and real GitHub contribution activity')


def _pulse(dur=9,k=0,lo='.35',hi='1'):
    return f'<animate attributeName="opacity" values="{lo};{hi};{lo}" keyTimes="0;.5;1" dur="{dur}s" begin="-{round(k*0.9,2)}s" repeatCount="indefinite"/>'

def experience():
    b=panel(0,0,1000,268)
    b+=icon('cube',14,12,22)+t(42,27,'Experience & education',16,IVORY,700)
    b+=t(981,27,'ALEXANDRIA  ·  2026',10,DIM,400,True,'text-anchor="end"')
    rows=[
     ('Software Team Lead','Wasla Tech','Jul 2026 - present','Leads the software team and the drone delivery concept'),
     ('Freelance Full-Stack Developer','Self-employed','Dec 2024 - present','Arabic-first web and mobile products, end to end'),
     ('Branch & Warehouse Manager','Samir El-Eskandarani','2024 - present','Branch operations and warehouse responsibility'),
     ('B.Sc. Information Technology','Borg El Arab Technological University','Expected 2028','Second year - industry and energy faculty, IT track'),
    ]
    top,bot=62,252
    b+=f'<path d="M58 {top}V{bot}" stroke="{GOLD}" stroke-width="1.6" stroke-dasharray="{bot-top}" stroke-dashoffset="{bot-top}" opacity=".85"><animate attributeName="stroke-dashoffset" values="{bot-top};0;0" keyTimes="0;.3;1" dur="16s" repeatCount="indefinite"/></path>'
    for k,(role,org,when,note) in enumerate(rows):
        y=top+16+k*48
        b+=f'<g><circle cx="58" cy="{y-4}" r="5.5" fill="{BG}" stroke="{GOLD}" stroke-width="1.6"/><circle cx="58" cy="{y-4}" r="2.4" fill="{GOLD}" opacity=".8">{_pulse(8,k)}</circle><circle cx="58" cy="{y-4}" r="11" fill="none" stroke="{GOLD}" stroke-width="1" opacity=".18">{_pulse(8,k+1,".08",".38")}</circle></g>'
        b+=t(84,y,role,14.5,IVORY,700)+t(84,y+17,org,11.5,GOLD,600)+t(84,y+32,note,10.5,DIM)
        b+=t(981,y,when,10.5,DIM,400,True,'text-anchor="end"')
    svg('experience.svg',1000,268,b,'Experience and education timeline')

def certificates():
    b=panel(0,0,1000,176)
    b+=icon('shield',14,12,22)+t(42,27,'Certificates',16,IVORY,700)
    b+=t(981,27,'VERIFIED RECORD',10,DIM,400,True,'text-anchor="end"')
    b+=f'<circle cx="70" cy="98" r="34" fill="none" stroke="{GOLD}" stroke-width="1.4" opacity=".35"><animate attributeName="opacity" values=".2;.6;.2" keyTimes="0;.5;1" dur="9s" repeatCount="indefinite"/></circle>'
    b+=f'<circle cx="70" cy="98" r="34" fill="none" stroke="{GOLD}" stroke-width="2.4" stroke-dasharray="60 154" stroke-linecap="round"><animateTransform attributeName="transform" type="rotate" from="0 70 98" to="360 70 98" dur="18s" repeatCount="indefinite"/></circle>'
    b+=t(70,92,'14',30,GOLD,800,'text-anchor="middle"')+t(70,110,'verified',9.5,DIM,400,True,'text-anchor="middle"')
    issuers=['Cisco','Fortinet','IBM SkillsBuild','Coursera','HP LIFE','Postman','HackerRank','Anthropic','Google Skills']
    x,y=140,58
    for k,name in enumerate(issuers):
        w=len(name)*7.9+34
        if x+w>860: x=140;y+=38
        b+=f'<g><rect x="{x}" y="{y}" width="{w}" height="28" rx="14" fill="#171B20" stroke="#4A4A42"/><circle cx="{x+13}" cy="{y+14}" r="3" fill="{GOLD}"/>{t(x+23,y+19,name,11.5,IVORY,600)}<animate attributeName="opacity" values=".72;1;.72" keyTimes="0;.5;1" dur="11s" begin="-{round(k*0.7,2)}s" repeatCount="indefinite"/></g>'
        x+=w+8
    b+=t(140,146,"Each credential carries the issuer's own verification link.",10.5,DIM)
    b+=path('M952 150h14v-14 M966 150l-14-14',GOLD,width=1.2)
    b+=t(930,168,'moatazsmohamed.github.io/certificates',10,GOLD,400,True,'text-anchor="end"')
    svg('certificates.svg',1000,176,b,'Verified certificates by issuer')

def achievements():
    b=panel(0,0,1000,176)
    b+=icon('bolt',14,12,22)+t(42,27,'Highlights',16,IVORY,700)
    b+=t(981,27,'GITHUB  ·  2026',10,DIM,400,True,'text-anchor="end"')
    items=[
     ('ICPC JudgeCraft Hackathon','2026 participant','bolt'),
     ('GitHub Student Pack','verified Dec 2026','shield'),
     ('141 repositories','27 public · mostly private','cube'),
     ('Pull Shark x3','YOLO · Quickdraw','network'),
    ]
    for k,(title,sub,kind) in enumerate(items):
        x=20+k*245
        b+=f'<g><rect x="{x}" y="48" width="228" height="108" rx="10" fill="#10141A" stroke="#3F423F"/>{icon(kind,x+16,62,24)}'
        b+=t(x+16,110,title,12.5,IVORY,700)+t(x+16,130,sub,10.5,GOLD if k<3 else DIM,400)
        b+=f'<animate attributeName="opacity" values=".78;1;.78" keyTimes="0;.5;1" dur="10s" begin="-{round(k*1.3,2)}s" repeatCount="indefinite"/></g>'
    svg('achievements.svg',1000,176,b,'Highlights: hackathon, student pack, repositories, badges')

def contact():
    b=panel(0,0,1000,150)
    b+=f'<rect x="1" y="1" width="998" height="148" rx="12" fill="none" stroke="{GOLD}" stroke-opacity=".35"/>'
    b+=t(40,58,"Let's build something",27,IVORY,800)
    b+=t(40,86,'Arabic-first products, from database to interface.',13,DIM)
    for k,(label,val,x) in enumerate([('EMAIL','mtzm2225@gmail.com',40),('PORTFOLIO','mo3taz.me',360),('LINKEDIN','in/moataz-mohamed-342b32399',640)]):
        b+=f'<g><rect x="{x}" y="102" width="300" height="30" rx="8" fill="#14171B" stroke="#3F423F"/>'+t(x+12,121,label,9,DIM,400,True)+t(x+70,122,val,11,GOLD,600)+f'<animate attributeName="opacity" values=".8;1;.8" keyTimes="0;.5;1" dur="12s" begin="-{round(k*1.1,2)}s" repeatCount="indefinite"/></g>'
    svg('contact.svg',1000,150,b,'Contact and links')

# ---------- lower sections ----------
def _hdr(title,desc,y=26,size=19):
    return (t(14,y,'//',size,GOLD,800)+t(40,y,title,size,IVORY,800)
            +t(330,y+1,desc,11,DIM))

def wrap(text,maxw,size,factor=.53):
    out=[];cur=''
    for word in text.split():
        trial=(cur+' '+word).strip()
        if len(trial)*size*factor>maxw and cur:
            out.append(cur); cur=word
        else: cur=trial
    if cur: out.append(cur)
    return out

def _chip(x,y,label,w=None):
    w=w or (len(label)*6.2+24)
    return (rect(x,y,w,20,'#15191E','#4A4A42',10)+circle(x+10,y+10,2.2,GOLD)
            +t(x+18,y+14,label,9.6,IVORY,600)), w

def _mini(kind,x,y,s):
    p={'compass':'M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20 M16 8l-3 6-5 2 3-6z',
       'layers':'M12 2 22 8 12 14 2 8z M2 14l10 6 10-6',
       'code':'M9 6 3 12l6 6 M15 6l6 6-6 6',
       'flask':'M9 2h6v6l5 11a2 2 0 0 1-2 3H6a2 2 0 0 1-2-3L9 8z M7 16h10',
       'rocket':'M12 2c4 3 5 8 5 12l-5 4-5-4c0-4 1-9 5-12z M9 18l-3 4 M15 18l3 4',
       'globe':'M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20 M2 12h20 M12 2c3 4 3 16 0 20',
       'db':'M4 6c0-2 4-3 8-3s8 1 8 3-4 3-8 3-8-1-8-3 M4 6v12c0 2 4 3 8 3s8-1 8-3V6 M4 12c0 2 4 3 8 3s8-1 8-3',
       'chip':'M8 8h8v8H8z M4 9h4 M4 15h4 M16 9h4 M16 15h4 M9 4v4 M15 4v4 M9 16v4 M15 16v4',
       'gear':'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8 M12 2v3 M12 19v3 M2 12h3 M19 12h3 M5 5l2 2 M17 17l2 2 M19 5l-2 2 M7 17l-2 2',
       'link':'M9 15l6-6 M8 12l-3 3a4 4 0 0 0 6 6l3-3 M16 12l3-3a4 4 0 0 0-6-6l-3 3',
       'mail':'M3 6h18v12H3z M3 7l9 6 9-6',
       'in':'M4 4h16v16H4z M8 10v7 M8 7v.5 M12 17v-4a2 2 0 0 1 4 0v4',
       'gh':'M9 19c-4 1-4-2-6-2 M15 21v-3a3 3 0 0 0-1-2c3 0 5-2 5-5a4 4 0 0 0-1-3 3 4 0 0 0 0-3s-2 0-3 1a9 9 0 0 0-6 0C8 3 6 3 6 3a3 4 0 0 0 0 3 4 4 0 0 0-1 3c0 3 2 5 5 5a3 3 0 0 0-1 2v3',
       'bolt':'M13 2 4 14h6l-1 8 9-12h-6z'}[kind]
    return f'<g transform="translate({x} {y}) scale({s/24})" fill="none" stroke="{GOLD}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></g>'

def _mock(x,y,w,h,title):
    b=rect(x,y,w,h,'#0B0D10','#4A4438',6)
    b+=path(f'M{x} {y+18}H{x+w}',GOLD,width=.9,extra='opacity=".55"')
    for k in range(3): b+=circle(x+9+k*8,y+9,2,GOLD,extra='opacity=".8"')
    b+=rect(x+40,y+4.5,84,9,'#1A1E22','#5A5340',3)
    b+=t(x+46,y+11.4,title,6.2,GOLD,700)
    b+=rect(x+14,y+30,w-28,26,'#11151A','#3E423C',4)
    b+=t(x+22,y+47,title+' / overview',7,IVORY,700)
    for k in range(3):
        b+=rect(x+14,y+64+k*11,w-28-(k*22),5,'#2A2F33','none',2)
    b+=rect(x+14,y+h-30,64,16,'#2A2410','#6A5A28',4)+t(x+22,y+h-19,'open  ->',6.6,GOLD,700)
    b+=rect(x+w-92,y+h-30,78,16,'#11151A','#3E423C',4)+t(x+w-84,y+h-19,'view live',6.6,DIM,600)
    return b

def case_studies():
    b=_hdr('Selected case studies','A closer look at selected projects - problem, solution and impact.')
    cases=[('HARIS','Arabic-first web security surface scanner.','A security tool that helps Arabic-speaking developers and organizations analyze a website security surface and identify potential risks.',['Web Security','TypeScript','Arabic-first'],'haris'),
           ('ICPC HUB','Programming contest training and practice.','A focused platform for competitive programming with curated problems, contests and progress tracking, built for ICPC preparation.',['Competitive Programming','Full-Stack','ICPC'],'icpc-hub'),
           ('SANAD','Academic platform for students and faculty.','A university-focused platform that streamlines academic workflows, including course resources, announcements and student services.',['Academic Platform','Students & Faculty','Full-Stack'],'sanad-showcase')]
    for k,(name,sub,desc,chips,repo) in enumerate(cases):
        y=44+k*168
        b+=rect(8,y,984,156,'#0C0E11','#3B3E40',10)
        b+=_mock(24,y+18,300,120,name)
        b+=t(348,y+34,name,17,IVORY,800)
        nx=348+len(name)*10.6+10
        b+=path(f'M{nx} {y+22}h11v11 M{nx+11} {y+22}l-11 11',GOLD,width=1.2)
        b+=t(348,y+58,sub,11.5,IVORY,700)
        for i,line in enumerate(wrap(desc,600,10.5)[:2]):
            b+=t(348,y+78+i*14,line,10.5,DIM)
        x=348
        for c in chips:
            cc,w=_chip(x,y+118,c); b+=cc; x+=w+7
    svg('case-studies.svg',1000,556,b,'Selected case studies')

def approach():
    b=_hdr('Engineering approach','A practical, end-to-end approach to building reliable and maintainable products.')
    steps=[('Discover','Understand the problem, users and real needs.','compass'),
           ('Design','Shape a clear solution and a pragmatic architecture.','layers'),
           ('Build','Turn the design into clean, maintainable code.','code'),
           ('Test','Validate quality, security and user experience.','flask'),
           ('Ship','Deliver, monitor and iterate with feedback.','rocket')]
    xs=[104,300,496,692,888]; y=104
    b+=f'<path d="M{xs[0]} {y}H{xs[-1]}" stroke="{GOLD}" stroke-width="1.4" stroke-dasharray="{xs[-1]-xs[0]}" stroke-dashoffset="{xs[-1]-xs[0]}" opacity=".5"><animate attributeName="stroke-dashoffset" values="{xs[-1]-xs[0]};0;0" keyTimes="0;.35;1" dur="14s" repeatCount="indefinite"/></path>'
    for k in range(len(xs)-1):
        ax=(xs[k]+xs[k+1])//2
        b+=path(f'M{ax-6} {y-4}L{ax} {y}L{ax-6} {y+4}',GOLD,width=1.3)
    for k,(name,desc,kind) in enumerate(steps):
        x=xs[k]
        b+=f'<g><circle cx="{x}" cy="{y}" r="30" fill="#0B0D10" stroke="{GOLD}" stroke-width="1.6"/>'
        b+=f'<circle cx="{x}" cy="{y}" r="30" fill="none" stroke="{GOLD}" stroke-width="1" opacity=".2">{_pulse(9,k,".1",".45")}</circle>'
        b+=_mini(kind,x-12,y-12,24)
        b+=rect(x-46,y+40,92,22,'#12161A','#4A4A42',6)+t(x,y+55,name,11,IVORY,700,'text-anchor="middle"')
        for i,line in enumerate(wrap(desc,150,8.6)):
            b+=t(x,y+76+i*11,line,8.6,DIM,400,False,'text-anchor="middle"')
        b+='</g>'
    svg('approach.svg',1000,196,b,'Engineering approach: discover, design, build, test, ship')

def open_source():
    b=_hdr('Open source','Tools and libraries I build and maintain for the developer community.')
    b+=rect(8,44,984,104,'#0C0E11','#3B3E40',10)
    b+=icon('cube',26,62,30)
    b+=t(66,80,'arabic-intl',15,IVORY,800)
    b+=path('M186 66h11v11 M197 66l-11 11',GOLD,width=1.1)
    for i,line in enumerate(wrap('A lightweight TypeScript library for Arabic-friendly internationalization: numbers, currency and text-to-words.',240,10)):
        b+=t(66,100+i*14,line,10,DIM)
    b+=rect(330,58,644,76,'#07080A','#3A3D3F',8)
    for k,(line,col) in enumerate([('import { formatNumber, toWords } from "arabic-intl";',GOLD),
                             ('formatNumber(1234567.89, "ar"); // "١,٢٣٤,٥٦٧٫٨٩"',IVORY),
                             ('toWords(1234, "ar"); // "ألف ومئتان وأربعة وثلاثون"',IVORY)]):
        b+=t(344,78+k*20,line,9.6,col,400,True)
    b+=rect(918,64,44,16,'#3A3320','#6A5A28',4)+t(940,75,'TS',8.5,GOLD,700,'text-anchor="middle"')
    x=330
    for c in ['Zero dependencies','ESM + CJS','TypeScript']:
        cc,w=_chip(x,140,c); b+=cc; x+=w+7
    svg('open-source.svg',1000,160,b,'Open source: arabic-intl library')

def learning():
    b=_hdr('Learning & certifications','Selected learning tracks from leading providers (learning tracks, not credentials).')
    cards=[('coursera','Web Development, Software Engineering and related tracks.','compass'),
           ('IBM','AI, Data and Cloud Foundations learning tracks.','chip'),
           ('ORACLE','Database, SQL and Application Development learning tracks.','db'),
           ('HP LIFE','Entrepreneurship, Digital Business and Career Skills learning tracks.','bolt')]
    for k,(brand,desc,kind) in enumerate(cards):
        x=8+k*246
        b+=rect(x,44,238,100,'#0C0E11','#3B3E40',10)
        b+=t(x+14,72,brand,15,IVORY,800)
        b+=_mini(kind,x+204,54,17)
        for i,line in enumerate(wrap(desc,205,9.4)[:3]):
            b+=t(x+14,92+i*13,line,9.4,DIM)
    b+=t(462,180,'View certificate portfolio',11,GOLD,700,'text-anchor="end"')
    b+=path('M470 176h12 M482 176l-5-5 M482 176l-5 5',GOLD,width=1.1)
    svg('learning.svg',1000,200,b,'Learning and certification tracks')

def domains():
    b=_hdr('What I work with','The main design domains and areas I focus on across my projects.')
    cards=[('RTL / Accessibility','Arabic RTL-first interfaces and inclusive, accessible UX.','globe'),
           ('APIs / Databases','API design and integration, with reliable data modeling.','db'),
           ('AI / RAG','Practical AI integration, including RAG-based solutions.','chip'),
           ('Testing / CI','Automated testing and CI for quality and confidence.','gear')]
    for k,(title,desc,kind) in enumerate(cards):
        x=8+k*246
        b+=rect(x,44,238,92,'#0C0E11','#3B3E40',10)
        b+=_mini(kind,x+14,58,17)+t(x+40,72,title,12,IVORY,700)
        for i,line in enumerate(wrap(desc,205,9.4)[:2]):
            b+=t(x+14,94+i*13,line,9.4,DIM)
    svg('domains.svg',1000,148,b,'What I work with')

def footer():
    b=rect(0,0,1000,176,BG,LINE,14)
    b+=rect(20,44,72,72,'none',GOLD,6,'stroke-opacity=".5"')
    b+=t(56,96,'MM',32,GOLD,800,'text-anchor="middle"')
    b+=t(112,72,'Built in Alexandria.',24,IVORY,800)
    b+=t(112,96,'Engineering practical solutions from the Mediterranean coast.',11,DIM)
    links=[('link','mo3taz.me'),('in','LinkedIn'),('gh','GitHub'),('mail','mtzm2225@gmail.com')]
    x=112
    for k,(kind,label) in enumerate(links):
        w=len(label)*6.2+34
        b+=f'<g>{_mini(kind,x,126,14)}'+t(x+22,138,label,10,IVORY,600)+f'<animate attributeName="opacity" values=".75;1;.75" keyTimes="0;.5;1" dur="11s" begin="-{round(k*0.8,2)}s" repeatCount="indefinite"/></g>'
        x+=w+18
        if k<3: b+=path(f'M{x-14} 128v10',GOLD,width=.8,extra='opacity=".35"')
    b+=path('M700 140H980',GOLD,width=1,extra='opacity=".5"')
    b+=path('M712 140V118H726V108H736V118H748V108H758V118H772V140Z',GOLD,width=1.2)
    b+=path('M790 140V112H806V100H818V112H832V140Z',GOLD,width=1.2)
    b+=path('M812 100V86H826V100',GOLD,width=1.2)+path('M806 86H832L819 74Z',GOLD,width=1.2)
    b+=path('M846 140V124H860V140Z M872 140V118H886V140Z M898 140V126H912V140Z M924 140V120H940V140Z',GOLD,width=1.1)
    b+=path('M862 132V96 M862 96V78L874 88Z',GOLD,width=1.1)+path('M840 132h44l-8 8h-28z',GOLD,width=1.1)
    b+=path('M700 150c14-6 24 6 38 0s24 6 38 0 24 6 38 0 24 6 38 0 24 6 38 0 24 6 38 0 24 6 38 0',GOLD,width=1,extra='opacity=".6"')
    b+=path('M760 62c6-8 18-8 22-1 8-5 18 0 18 7h-44c0-3 2-5 4-6z',GOLD,width=1,extra='opacity=".5"')
    b+=path('M916 46c5-7 15-7 19-1 7-4 15 0 15 6h-38c0-2 2-4 4-5z',GOLD,width=1,extra='opacity=".45"')
    svg('footer.svg',1000,176,b,'Built in Alexandria - links')

def main():
    d=json.loads((OUT/'data.json').read_text())
    hero();status(d);cards();activity(d);links();experience();certificates();achievements();contact();case_studies();approach();open_source();learning();domains();footer()
if __name__=='__main__': main()
