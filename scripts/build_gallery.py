"""V12 gold navigation and one-card-per-product gallery."""
from build_blueprint import OUT, svg, t, rect, path, circle, icon, GOLD, IVORY, DIM, BG, PANEL, LINE
(OUT/'gallery').mkdir(exist_ok=True)

# Descriptions are based on public repository metadata, existing showcase docs, or the public BATU landing page.
PROJECTS=[
 ('batu','BATU Talent Hub','STUDENT OPPORTUNITIES',('A platform for student skills, peer services','and opportunities at BATU.'),'University community · Public website','network',True),
 ('haris','HARIS / حارس','WEB SECURITY',('Owner-verified surface security reviews','with Arabic findings and fix guidance.'),'Next.js · TypeScript · PostgreSQL','shield',True),
 ('sanad','SANAD / سند','ACADEMIC PLATFORM',('Academic resources, collaboration and','Arabic-first student workflows.'),'Public showcase · Private source','layers',True),
 ('icpc','ICPC Hub','COMPETITIVE PROGRAMMING',('Problem practice, contest simulation','and an isolated judging workflow.'),'React · Express · Supabase','code',True),
 ('nexo','NEXO','DIGITAL SAFETY / 3D',('Bilingual browser game teaching children','digital safety through challenges.'),'Three.js · TypeScript · Vite','cube',True),
 ('motrix','MOTRIX HUB','DIGITAL OPERATIONS',('A single-operator dashboard for deployments,','health signals and project operations.'),'Next.js · TypeScript · Supabase','bolt',True),
 ('madar','Madar','TEAM OPERATIONS',('Team organization and workflows.',),'Project showcase','layers',False),
 ('social','Social Intelligence','DATA & ANALYTICS',('Social data analysis dashboard.',),'Project showcase','network',False),
 ('saffron','Saffron House','RESTAURANT PLATFORM',('Store, restaurant and staff flows.',),'Project showcase','leaf',False),
 ('warehouse','Warehouse Manager','INVENTORY SYSTEM',('Stock movements and RTL inventory.',),'Public showcase','cube',False),
 ('linkscope','LinkScope','LINK INTELLIGENCE',('Short links, QR and health checks.',),'Next.js · TypeScript','network',False),
 ('alex','ALEXPLORE','ALEXANDRIA GUIDE',('City travel guide and trip planner.',),'HTML · CSS · JavaScript','code',False),
]
BUTTONS={
 'start':'Start here', 'portfolio':'Portfolio', 'explorer':'Project explorer',
 'live':'Alexandria Live', 'linkedin':'LinkedIn', 'casebook':'Engineering casebook',
 'all-projects':'Project index', 'repositories':'Public repositories',
 'intelligence':'Interactive dashboard','sources':'Data sources','quality':'Repository review',
 'profiles':'Public project profiles','notes':'Profile notes & evidence',
 'live-clock':'Open live Cairo clock'
}

# A small quiet link, not a full-width dashboard button.
def button(slug,label):
    w,h=max(112,round(40+len(label)*8.2)),32
    b=rect(.5,.5,w-1,h-1,"#111518","#393631",8)
    b+=t(10,21,label,13.5,GOLD,600)+path(f"M{w-22} 11h10v10m0 -10 -10 10",GOLD,width=1.2)
    svg('gallery/cta-'+slug+'.svg',w,h,b,label)

def project(slug,name,category,lines,stack,kind,featured):
    w,h=(490,131) if featured else (490,85)
    b=rect(.5,.5,w-1,h-1,"#111518","#393631",10)
    b+=icon(kind,16,17,34 if featured else 30)
    b+=t(64,22 if featured else 23,category,11,GOLD,600,True)
    b+=t(64,50 if featured else 49,name,25 if featured else 22,IVORY,750)
    b+=path(f'M{w-28} 16h12v12m0 -12 -12 12',GOLD,width=1.2)
    if featured:
        for i,line in enumerate(lines):
            b+=t(64,73+i*16,line,13.5,DIM)
        b+=t(64,115,stack,11.5,GOLD,500)
    else:
        b+=t(64,71,lines[0],13.5,DIM)
    svg('gallery/project-'+slug+'.svg',w,h,b,name+' — '+' '.join(lines))

def heading():
    b=path('M0 35H1000','#393631',width=1)+rect(0,34,32,2,GOLD)
    b+=t(0,26,'Selected work',27,IVORY,750)+t(1000,26,'ALEXANDRIA / PRODUCTS',12,GOLD,500,True,'text-anchor="end"')
    # Dark panel keeps the heading legible in both GitHub themes.
    svg('gallery/heading.svg',1000,48,rect(0,0,1000,48,"#111518","none",5)+b,'Selected work')

def main():
    heading()
    for slug,label in BUTTONS.items():button(slug,label)
    for p in PROJECTS:project(*p)
if __name__=='__main__':main()
