#!/usr/bin/env python3
"""Regenerate profile cards and a coordinated media kit from public snapshots."""
from build_blueprint import OUT,svg,t,rect,path,circle,icon
from blueprint_brand import monogram
from pathlib import Path
from collections import Counter
import json
DIR=OUT/'intelligence'
GOLD='#F4C94E'
def render(name,w,h,title,sub,body,light=False):
    bg,ivory,dim,line,accent=('#F6F1E3','#17232A','#46575A','#C7B889','#8D6500') if light else ('#11171C','#F5F0DE','#B5B8B4','#3B4446',GOLD)
    p=rect(0,0,w,h,bg,line,11)
    p+=f'<defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" stroke="{line}" opacity=".27" stroke-width=".6" fill="none"/></pattern></defs>'+rect(1,1,w-2,h-2,'url(#grid)','none',10)
    p+=rect(1,1,4,h-2,accent,'none',2)+t(18,30,title,22,ivory,800)+t(19,50,sub,12,dim)
    p+=path(f'M{w-32} 18h13v13 m-13 0 13 -13',accent,width=1.5)
    p+=body(bg,ivory,dim,line,accent)
    svg('intelligence/'+name+('-light' if light else '')+'.svg',w,h,p,title)
def main():
    d=json.loads((DIR/'data.json').read_text());cat=d['catalog'];h=d['health'];m=d['activity']['months']
    health=sum(x['state']=='responded' and not x.get('stale') for x in h)
    dep=Counter(v for p in d['metadata'] for v in p['dependencies'])
    def header(b,i,dim,l,a):
        return t(20,77,'Interactive dashboard  /  عربي + English  /  searchable project network',12,a,600,True)+t(980,77,'OPEN LAB ↗',12,a,700,True,'text-anchor="end"')
    def availability(b,i,dim,l,a):
        out=t(19,89,str(health),30,a,800)+t(86,88,'responding directly',14,i,700)
        for idx,p in enumerate(h[:7]):
            yy=109+idx*17
            col=('#247149' if a!='#F4C94E' else '#83C9A2') if p['state']=='responded' and not p.get('stale') else dim
            out+=circle(24,yy-4,2.5,col)+t(35,yy,p['label'],11.1,i,600)+t(475,yy,('stale' if p.get('stale') else str(p.get('code',p['state']))),10.8,dim,500,True,'text-anchor="end"')
        return out+t(19,247,f'Showing {min(7,len(h))} of {len(h)} · HTTP snapshot, not uptime.',10.4,dim)
    def bars(b,i,dim,l,a):
        maxima=max([x['count'] for x in m] or [1]) or 1;out=''
        for j,p in enumerate(m[-12:]):
            x=22+j*38;ht=round(122*p['count']/maxima)
            out+=rect(x,210-ht,24,max(ht,1),a,'none',3)
            out+=t(x+12,226,p['month'][-2:],10,dim,500,True,'text-anchor="middle"')
        out+=t(19,89,f"{sum(x['count'] for x in m):,} contributions",21,i,800)
        return out+t(19,247,'Native GitHub contribution calendar · month numbers',10.5,dim)
    def dependencies(b,i,dim,l,a):
        out=''
        for z,(name,count) in enumerate(dep.most_common(5)):
            y=76+z*32;out+=t(20,y+12,name,13,i,600)+rect(155,y,280,12,l,'none',3)+rect(155,y,280*count/max(1,len(cat)),12,a,'none',3)+t(472,y+12,str(count),12,a,700,True,'text-anchor="end"')
        return out+t(19,247,'Allowlisted package.json dependencies; not integrations.',10.5,dim)
    def evidence(b,i,dim,l,a):
        out=''
        entries=[('Public projects',len(cat)),('Directly responding',health),('Observed months',len(m)),('npm downloads',d.get('impact',{}).get('npm',{}).get('downloads','—'))]
        for z,(lab,val) in enumerate(entries):
            x=20+(z%2)*235;y=70+(z//2)*83
            out+=rect(x,y,225,75,b,l,7)+t(x+11,y+20,lab,12,dim,600)+t(x+11,y+56,f'{val:,}' if type(val)==int else val,25,a,800)
        return out+t(19,247,'Open the hub for sources and snapshot dates.',10.5,dim)
    for light in [False,True]:
        render('heading',1000,92,'Developer Intelligence','Real public engineering signals · connected Alexandria ecosystem',header,light)
        render('availability',493,260,'Deployment desk','Public URLs · unauthenticated GET checks',availability,light)
        render('analytics',493,260,'Monthly activity','Native contributions · months in observed window',bars,light)
        render('dependencies',493,260,'Technology map','Selected repository manifest evidence',dependencies,light)
        render('evidence',493,260,'Evidence index','Repository, package registry and public URLs',evidence,light)
        render('nav',162,47,'Intelligence','',lambda *_:'',light) if False else None
    # Each presentation uses the project's own observed or proposed identity colors.
    for p in cat:
        brand=p.get('brand',{});accent=brand.get('accent',GOLD);palette=brand.get('palette',[GOLD,'#11171C','#F5F0DE'])
        if not __import__('re').fullmatch(r"#[A-Fa-f0-9]{6}",accent): accent=GOLD
        b=rect(0,0,1280,640,'#10171C',accent,14)
        b+=f'<defs><pattern id="g" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" stroke="{accent}" opacity=".16" stroke-width=".8" fill="none"/></pattern></defs>'+rect(20,20,1240,600,'url(#g)',accent,12)
        b+=monogram(52,45,1.2,animated=False)+t(55,191,p['label'],54,'#F5F0DE',800)+t(58,253,p['en'][:96],23,'#B5B8B4',500)+t(58,303,p['stack'].upper()+'  /  '+p['category'].upper(),20,accent,700,True)
        b+=path('M58 335H1220',accent,width=2)
        for j,color in enumerate(palette[:5]):
            if __import__('re').fullmatch(r"#[A-Fa-f0-9]{6}",color):
                x=58+j*113;b+=rect(x,354,99,44,color,'#A6AAAD',6)+t(x+49,420,color,12,'#D4DBDD',500,True,'text-anchor="middle"')
        for j,stage in enumerate(p['flow']):
            x=58+j*302;b+=rect(x,447,270,70,'#151E23','#4A5353',9)+t(x+135,489,stage,19,'#F5F0DE',700,False,'text-anchor="middle"')
            if j<3:b+=path(f'M{x+275} 482h20m-7 -6 7 6-7 6',accent,width=1.5)
        b+=t(58,563,'MOATAZ MOHAMED   /   ALEXANDRIA, EGYPT',17,GOLD,600,True)+t(58,585,brand.get('basis','Shared identity direction')[:105],12,'#B5B8B4',500,True)
        svg('intelligence/media/'+p['slug']+'.svg',1280,640,b,p['label']+' — project media preview')
if __name__=='__main__':main()
