"""V11: readable mobile hero and two original project discovery cards."""
from build_blueprint import OUT, svg, t, rect, path, circle, icon, GOLD, IVORY, DIM, BG, PANEL, LINE
from blueprint_brand import monogram
(OUT/'elite').mkdir(exist_ok=True)

def grid(w,h):
    return '<defs><pattern id="g" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#F4C94E" stroke-opacity=".13" stroke-width=".7"/></pattern><radialGradient id="glow"><stop stop-color="#F4C94E" stop-opacity=".30"/><stop offset="1" stop-color="#F4C94E" stop-opacity="0"/></radialGradient></defs>'+rect(1,1,w-2,h-2,'url(#g)','none',12)
def mobile():
    w,h=600,355
    b=rect(0,0,w,h,BG,LINE,14)+grid(w,h)
    b+=path('M15 36V15H36 M564 15H585V36 M15 319V340H36 M564 340H585V319',GOLD,width=1.8)
    b+=monogram(27,21,.64,False)+t(113,42,'ALEXANDRIA BLUEPRINT',14,GOLD,700,True)
    b+=t(28,113,'Moataz',47,IVORY,800)+t(28,165,'Mohamed',47,GOLD,800)
    b+=t(30,198,'Full-stack developer',22,IVORY,600)+t(30,228,'Arabic-first software & AI',18,DIM)
    b+=t(30,264,'Next.js · TypeScript · Supabase',15,GOLD,500,True)
    # Original schematic lighthouse with clear silhouette at phone size.
    b+=circle(471,177,108,'url(#glow)')+circle(471,192,94,'none','#625B41',extra='stroke-dasharray="4 6"')
    b+=path('M376 278V240H389V232H401V240H414L424 178H435L443 126H499L507 178H518L528 240H540V232H552V240H565V278Z',IVORY,'#23282B',1.7)
    b+=path('M443 126V102H499V126 M437 102L471 79 505 102Z M471 79V65 M427 178H515 M417 222H525 M460 278V254Q471 242 482 254V278',GOLD,width=1.5)
    b+=rect(462,108,18,12,GOLD,'none',2)
    b+=path('M462 112L367 98V127Z','none',GOLD,width=0,extra='opacity=".13"')+path('M480 112L566 96V128Z','none',GOLD,width=0,extra='opacity=".13"')
    for x in [436,483]: b+=rect(x,190,11,14,'#444845',DIM,1)
    b+=path('M351 284 380 277 402 283 425 274 451 284 477 276 497 284 525 274 549 283 575 279 M345 294Q365 288 385 294T425 294T465 294T505 294T545 294T585 294',DIM,width=1)
    b+=path('M27 305H573',LINE,width=1)+t(29,325,'ALEXANDRIA, EGYPT',13,IVORY,600,True)+t(571,325,'@moatazsmohamed',12,GOLD,500,True,'text-anchor="end"')
    svg('elite/hero-mobile.svg',w,h,b,'Moataz Mohamed — full-stack developer building Arabic-first products in Alexandria, Egypt.')

def projects():
    for slug,name,kicker,lines,stack,kind in [
        ('nexo','NEXO','DIGITAL SAFETY / 3D GAME',('An Arabic and English browser game','teaching children digital safety.'),'Three.js · TypeScript · Vite','cube'),
        ('alex','ALEXPLORE','ALEXANDRIA / WEB WORKSHOP',('A city travel guide and trip planner','built with vanilla web technologies.'),'HTML · CSS · JavaScript','network')]:
        w,h=490,205
        b=rect(0,0,w,h,PANEL,LINE,10)+grid(w,h)
        b+=t(19,26,kicker,10,GOLD,700,True)+t(19,61,name,31,IVORY,800)
        b+=path('M456 18H473V35 M473 18 456 35',GOLD,width=1.6)
        b+=icon(kind,389,56,69)
        for i,line in enumerate(lines):b+=t(20,93+i*21,line,14,DIM)
        b+=path('M20 132H470',LINE,width=1)+t(20,154,stack,12,IVORY,600,True)
        b+=t(20,184,'EXPLORE PROJECT ↗',11,GOLD,700,True)
        svg('elite/project-'+slug+'.svg',w,h,b,name+' — '+ ' '.join(lines))

def main(): mobile(); projects()
if __name__=='__main__':main()
