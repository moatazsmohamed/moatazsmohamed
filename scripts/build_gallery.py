"""V12 gold navigation and one-card-per-product gallery."""
from build_blueprint import OUT, svg, t, rect, path, circle, icon, GOLD, IVORY, DIM, BG, PANEL, LINE
(OUT/'gallery').mkdir(exist_ok=True)
(OUT/'navigation-v14').mkdir(exist_ok=True)
(OUT/'gallery-mobile').mkdir(exist_ok=True)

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

def grid(w,h):
    return '<defs><pattern id="g" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" stroke="#F4C94E" stroke-opacity=".10" stroke-width=".65" fill="none"/></pattern></defs>'+rect(1,1,w-2,h-2,'url(#g)','none',10)
def button(slug,label):
    w,h=240,48
    b=rect(.5,.5,w-1,h-1,PANEL,'#635838',7)+rect(1,1,3,h-2,GOLD,'none',2)
    b+=t(14,30,label,15,GOLD,700)+path('M215 17H225V27 M225 17 215 27',GOLD,width=1.4)
    svg('gallery/cta-'+slug+'.svg',w,h,b,label)
# A new path avoids stale cached V12/V13 thumbnails.
# Every button uses the same intrinsic dimensions and type scale.
NAV_LABELS={
 'start':'Start here', 'portfolio':'Portfolio', 'explorer':'Project explorer',
 'live':'Alexandria Live', 'linkedin':'LinkedIn', 'casebook':'Casebook',
 'all-projects':'Project index', 'repositories':'Repositories',
 'intelligence':'Live dashboard', 'sources':'Data sources', 'quality':'Repo review',
 'profiles':'Project profiles', 'notes':'Profile evidence', 'live-clock':'Cairo live clock'
}
NAV_WIDTH=164
NAV_HEIGHT=34

def navigation_button(slug,label):
    w,h=NAV_WIDTH,NAV_HEIGHT
    # Restrained outline: one consistent optical baseline, no oversized type.
    b=rect(.5,.5,w-1,h-1,'#141719','#645332',7)
    b+=t(12,22,label,12.8,'#F4D16A',600)
    b+=path(f'M{w-23} 12h9v9m0 -9 -9 9','#F4D16A',width=1.35)
    svg('navigation-v14/cta-'+slug+'.svg',w,h,b,BUTTONS[slug])

def project(slug,name,category,lines,stack,kind,featured):
    w,h=(490,188) if featured else (326,130)
    b=rect(.5,.5,w-1,h-1,PANEL,LINE,11)+grid(w,h)+rect(1,1,3,h-2,GOLD,'none',2)
    b+=t(17,23,category,10,GOLD,700,True)
    b+=t(17,54 if featured else 46,name,26 if featured else 19,IVORY,800)
    b+=icon(kind,w-(92 if featured else 57),40 if featured else 36,66 if featured else 40)
    b+=path(f'M{w-28} 15h12v12m0 -12 -12 12',GOLD,width=1.2)
    for i,line in enumerate(lines):b+=t(17,(80+i*19) if featured else 74,line,13 if featured else 11.5,DIM)
    b+=path(f'M17 {h-51}H{w-16}',LINE,width=1)
    b+=t(17,h-32,stack,11 if featured else 10,GOLD,550,True)
    b+=t(17,h-13,'EXPLORE ↗',10,IVORY,600,True)
    svg('gallery/project-'+slug+'.svg',w,h,b,name+' — '+ ' '.join(lines))
def mobile_project(slug,name,category,lines,stack,kind,featured):
    # Same project and link, shorter image typography at mobile widths.
    w,h=490,160
    b=rect(.5,.5,w-1,h-1,PANEL,LINE,11)+rect(1,1,4,h-2,GOLD,'none',2)
    b+=icon(kind,18,18,45)
    b+=t(76,46,category,20,GOLD,700,True)
    # Compact names fit the 490-wide artboard and remain legible at half-width.
    b+=t(21,107,name,36 if len(name)<16 else 31,IVORY,800)
    b+=path('M451 125h17v17m0 -17 -17 17',GOLD,width=2.1)
    svg('gallery-mobile/project-'+slug+'.svg',w,h,b,name+' — '+' '.join(lines))
def heading():
    b=rect(.5,.5,999,57,PANEL,LINE,8)+path('M17 15L7 41 M29 15L19 41',GOLD,width=2.4)+t(43,37,'Product collection',24,IVORY,800)+t(980,35,'SELECTED WORK',12,GOLD,600,True,'text-anchor="end"')
    svg('gallery/heading.svg',1000,58,b,'Product collection — selected projects')
def main():
    heading()
    for slug,label in BUTTONS.items():button(slug,label)
    for slug,label in NAV_LABELS.items():navigation_button(slug,label)
    for p in PROJECTS:
        project(*p)
        mobile_project(*p)
if __name__=='__main__':main()
