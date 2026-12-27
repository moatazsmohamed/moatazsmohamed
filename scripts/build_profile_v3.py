#!/usr/bin/env python3
"""Alexandria Blueprint — curated engineering portfolio; generated SVGs, native links."""
from build_blueprint import OUT, svg, rect, path, panel, circle, t, icon, GOLD, IVORY, DIM, BG, PANEL, LINE
from blueprint_brand import monogram
from build_lower import mini, footer
from pathlib import Path
import xml.etree.ElementTree as ET

D=OUT/'v3'
D.mkdir(exist_ok=True,parents=True)
SUB='#9B9FA0'; FAINT='#2D343A'; SOFT='#E6C46D'
def write(name,w,h,b,label):
    svg('v3/'+name+'.svg',w,h,b,label)
def grid(w,h):
    return f'<defs><pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" stroke="{FAINT}" stroke-width=".7" fill="none"/></pattern><linearGradient id="wash"><stop stop-color="#1D211C"/><stop offset="1" stop-color="{PANEL}"/></linearGradient></defs>'+rect(0,0,w,h,'url(#wash)',LINE,12)+rect(1,1,w-2,h-2,'url(#grid)','none',11,'opacity=".55"')
def arrow(x,y):
    return path(f'M{x-9} {y}H{x}V{y+9} M{x} {y}l-12 12',GOLD,width=1.4)
def title(name,heading,sub):
    b=rect(0,0,1000,60,BG,LINE,9)+rect(15,13,3,34,GOLD,'none',1)
    b+=t(28,26,heading,23,IVORY,750)+t(29,45,sub,13,DIM)
    write('heading-'+name,1000,60,b,heading)
def chip(x,y,label):
    w=14+len(label)*6.2
    return rect(x,y,w,21,'#24251E','#65583C',5)+t(x+7,y+14,label,10.2,GOLD,650,True),w
def pipe(x,y,steps,w=455):
    width=(w-30)/3
    b=''
    for i,(a,sub) in enumerate(steps):
        xx=x+i*(width+15)
        b+=rect(xx,y,width,49,'#10151A','#474A41',6)
        b+=t(xx+10,y+19,a,12.5,IVORY,700)+t(xx+10,y+35,sub,10,DIM,400)
        if i<2:
            b+=path(f'M{xx+width+2} {y+24}h11 m-4 -3 4 3 -4 3',GOLD,width=1.2)
            b+=f'<circle cx="{xx+width+3}" cy="{y+24}" r="2" fill="{GOLD}"><animate attributeName="cx" values="{xx+width+3};{xx+width+12};{xx+width+3}" dur="3.6s" begin="-{i*1.4}s" repeatCount="indefinite"/></circle>'
    return b

FLAGSHIP=[
('motrix','MOTRIX HUB','Digital operations center','One place to monitor deployments, health and activity.','Next.js · Supabase · connected APIs','Internal tool · public repository','network',[('Collect','GitHub / Vercel'),('Monitor','Health + deploys'),('Approve','Human review')]),
('haris','HARIS / حارس','Arabic web security scanner','Ownership-verified surface checks, evidence and fixes.','Next.js · TypeScript · PostgreSQL','Owner-authorized checks only','shield',[('Verify','Domain owner'),('Analyze','Public surface'),('Explain','Arabic report')]),
('icpc','ICPC HUB','Competitive programming','One submission powers practice, contests and coaching.','React · Express · Supabase','Live demo · source available','code',[('Submit','Code + task'),('Judge','Isolated runner'),('Track','Progress + rank')]),
('sanad','SANAD / سند','Academic platform','Resources, teams, AI learning and university workflows.','React · tRPC · PostgreSQL','Public showcase · private source','layers',[('Learn','Library / AI'),('Build','Project teams'),('Review','Role-based flow')]),
]
def flagship(slug,name,category,desc,stack,note,kind,steps):
    w,h=493,205
    b=grid(w,h)+rect(1,1,4,h-2,GOLD,'none',2)
    b+=icon(kind,16,17,36)+t(60,27,name,21,IVORY,800)+t(60,48,category,13,SOFT,600)
    b+=arrow(471,18)
    b+=t(19,78,desc,13,DIM)
    b+=pipe(19,93,steps)
    b+=t(19,162,stack,11.8,GOLD,500,True)
    b+=path('M19 173H474',FAINT,width=1)
    b+=t(19,191,note,11.1,DIM)+t(474,191,'CASE STUDY',10.5,GOLD,700,True,'text-anchor="end"')
    write('flag-'+slug,w,h,b,name+' — '+category+'; '+desc)

ATLAS=[
('madar','Madar','Team operations','Expo · Supabase','layers'),
('saffron','Saffron House','Restaurant operations','React · Hono · tRPC','leaf'),
('social','Social Intelligence','Bilingual analytics','React · Supabase','network'),
('nexo','NEXO','3D digital-safety game','Three.js · TypeScript','x'),
('warehouse','Warehouse Manager','Auditable stock movements','React · tRPC · PostgreSQL','cube'),
('arabic-intl','arabic-intl','Arabic internationalization','TypeScript · Intl · npm','code'),
('starter','Fullstack Starter','RTL starter template','Next.js · Prisma · CI','code'),
('portfolio','Portfolio','Bilingual developer site','Next.js · PostgreSQL','layers'),
('giftlink','GiftLink','IBM capstone project','React · Express · MongoDB','cube'),
]
def atlas(slug,name,desc,stack,kind):
    w,h=326,104
    b=panel(0,0,w,h)+rect(13,14,42,42,'#1D2428','#514C37',8)+icon(kind,19,20,30)
    b+=t(67,29,name,16.8,IVORY,700)+t(67,49,desc,12.4,DIM)+t(15,83,stack,11.2,GOLD,500,True)
    b+=arrow(309,14)
    write('project-'+slug,w,h,b,name+' — '+desc)

def nav(slug,label):
    b=panel(0,0,162,47)+t(81,28,label,13,IVORY,700,False,'text-anchor="middle"')
    b+=path('M58 36H104',GOLD,width=1.2,extra='opacity=".5"')
    write('nav-'+slug,162,47,b,label)

def cta(slug,label,kind,w=325):
    b=panel(0,0,w,49)+(icon(kind,14,14,21) if kind in ('cube','code') else mini(kind,14,14,21))+t(44,29,label,13.5,IVORY,650)+arrow(w-17,17)
    write('cta-'+slug,w,49,b,label)

def main():
    # Reusable icon and signature lockup. Logo artwork is original vector geometry.
    b=rect(.5,.5,160-1,160-1,BG,GOLD,22)+circle(80,80,58,'none','#443F2D',extra='stroke-dasharray="2 5"')+monogram(24,54,1.01)
    write('brand-mark',160,160,b,'Moataz Mohamed MM Pharos monogram')
    b=grid(760,152)+monogram(33,48,1.14,True)+path('M180 25V127',LINE,width=1)
    b+=t(210,60,'MOATAZ MOHAMED',32,IVORY,800)+t(212,91,'Full-stack development · Arabic-first products',17,GOLD,500)
    b+=t(212,116,'Alexandria, Egypt',13,DIM,400,True)
    write('brand-lockup',760,152,b,'Moataz Mohamed personal identity')
    title('signature','Signature work','Four systems, four real engineering problems. Choose a case study.')
    title('atlas','Project atlas','Explore products, showcases, source code and developer tools.')
    title('proof','Engineering in practice','Architecture, real demos and documented implementation decisions.')
    title('lab','Open source · developer lab','Try the packages, inspect the code or start a project.')
    title('learning','Learning & certifications','Learning tracks, course work and public learning projects.')
    title('approach','Engineering approach','From a real problem to a maintainable product.')
    for item in FLAGSHIP: flagship(*item)
    for item in ATLAS: atlas(*item)
    for slug,label in [('work','Signature work'),('atlas','Project atlas'),('activity','Activity'),('lab','Open source'),('learning','Learning'),('contact','Contact')]: nav(slug,label)
    for slug,label,kind in [('casebook','Read the engineering casebook','link'),('repos','Browse public repositories','gh'),('brand','Explore the personal identity','compass'),('npm','npm package','cube'),('playground','Try the live playground','code'),('starter','Use the full-stack template','rocket'),('portfolio','Personal website','link'),('profile','All GitHub activity','gh')]: cta(slug,label,kind)
    # New footer reuses the same monogram and animates the Mediterranean.
    raw,_=footer(0)
    sky=raw[raw.rfind('<g transform="translate(492 26)">'):].replace('translate(492 26)','translate(514 6)',1)
    b=grid(1000,160)+monogram(24,54,.86,True)+path('M132 31V128',LINE,width=1)
    b+=t(152,65,'Built in Alexandria.',29,IVORY,800)
    b+=t(154,89,'Arabic-first engineering from the Mediterranean.',15,DIM)+t(154,114,'MOATAZ MOHAMED',12,GOLD,700,True)
    b+=sky
    b+=f'<circle cx="891" cy="125" r="2" fill="{GOLD}"><animate attributeName="opacity" values=".2;1;.2" dur="5s" repeatCount="indefinite"/></circle>'
    write('footer',1000,160,b,'Built in Alexandria — Moataz Mohamed')
    for p in D.glob('*.svg'): ET.parse(p)
    print('Validated',len(list(D.glob('*.svg'))),'v3 components')
if __name__=='__main__': main()
