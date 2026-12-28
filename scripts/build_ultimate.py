"""V10 completion: Alexandria local-time artwork, language evidence, and accessible stills."""
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from collections import Counter
from pathlib import Path
import math, json, re, xml.etree.ElementTree as ET
from build_blueprint import OUT, svg, rect, path, t, circle
from blueprint_brand import monogram

DIR = OUT / 'ultimate'
DIR.mkdir(exist_ok=True)
GOLD='#F4C94E'

def phase(now):
    local=now.astimezone(ZoneInfo('Africa/Cairo'))
    # Approximate seasonal daylight for Alexandria, not weather/astronomical observations.
    lat=math.radians(31.2)
    decl=math.radians(23.44)*math.sin(2*math.pi*(local.timetuple().tm_yday-81)/365.2422)
    half=math.degrees(math.acos(-math.tan(lat)*math.tan(decl)))/15
    noon=12+local.utcoffset().total_seconds()/3600-29.9/15
    hour=local.hour+local.minute/60
    return local, noon-half <= hour < noon+half

def scene(now, light=False, still=False):
    local,day=phase(now)
    bg,ink,dim,border,accent=('#F7F1E2','#202C31','#52605D','#C5B999','#8D6500') if light else ('#10151B','#F5F0DE','#AEB8B7','#3B4446',GOLD)
    b=rect(0,0,1000,240,bg,border,12)
    b+='<defs><pattern id="grid" width="22" height="22" patternUnits="userSpaceOnUse"><path d="M22 0H0V22" fill="none" stroke="'+border+'" stroke-width=".6" opacity=".4"/></pattern><radialGradient id="glow"><stop stop-color="'+accent+'" stop-opacity=".32"/><stop offset="1" stop-color="'+accent+'" stop-opacity="0"/></radialGradient></defs>'
    b+=rect(12,12,976,216,'url(#grid)','none',10)
    if not still:b+='<style>.wave{animation:wave 9s ease-in-out infinite}.beacon{animation:beacon 6s ease-in-out infinite;transform-origin:663px 43px}.boat{animation:bob 5s ease-in-out infinite}@keyframes wave{50%{transform:translateX(7px)}}@keyframes beacon{50%{opacity:.16;transform:scaleX(.7)}}@keyframes bob{50%{transform:translateY(-3px)}}@media(prefers-reduced-motion:reduce){.wave,.beacon,.boat{animation:none}}</style>'
    b+=t(25,35,'ALEXANDRIA  /  LOCAL TIME',12,accent,700,True)
    b+=t(24,79,'Pharos after hours' if not day else 'Mediterranean daylight',30,ink,800)
    b+=t(25,110,local.strftime('%H:%M')+'  EGYPT LOCAL TIME',20,accent,700,True)
    b+=t(25,137,local.strftime('%d %b %Y')+'  /  scheduled snapshot',12,dim)
    b+=t(25,163,'Estimated daylight phase · not a live clock',12,dim)
    b+=t(25,210,'31.2° N  /  29.9° E',11,accent,600,True)
    b+=circle(850,57,47,'url(#glow)')
    if day:
        b+=circle(850,57,23,accent)
        for k in range(8):
            a=k*math.pi/4;b+=path(f'M{850+29*math.cos(a):.2f} {57+29*math.sin(a):.2f}L{850+36*math.cos(a):.2f} {57+36*math.sin(a):.2f}',accent,width=1.5)
    else:
        b+=circle(850,57,23,accent)+circle(861,49,22,bg)
        for x,y in [(789,24),(919,29),(944,68),(570,28),(730,16)]:b+=path(f'M{x-3} {y}h6 M{x} {y-3}v6',dim,width=.9)
    b+=circle(663,43,55,'url(#glow)')
    if not day:b+='<g class="beacon" opacity=".75"><path d="M663 43L470 20V66Z M663 43L814 23V63Z" fill="'+accent+'" fill-opacity=".22"/></g>'
    b+=path('M579 163V131H617V112H629L643 65H683L697 112H709V131H747V163Z',accent,bg,1.6)
    b+=path('M649 65V43H677V65 M646 43L663 26 680 43Z M638 88H688 M634 104H692 M620 134H706 M655 163V139H671V163',accent,width=1.3)
    for y in [73,94,119]: b+=rect(658,y,10,10,accent,'none',2)
    b+=path('M790 166V141H803V134H814V141H825V121H839V112H852V121H866V112H879V121H892V141H905V134H917V141H932V166Z',accent,bg,1.6)
    b+=path('M839 134H879 M801 150H923 M856 166V150H866V166',accent,width=.9)
    # Architectural linework: courses, arched apertures, parapets, foundations.
    for yy in (72,79,91,98,108,126,143,154):
        b+=path(f'M646 {yy}H680' if yy<110 else f'M619 {yy}H706',dim,width=.55,extra='opacity=".52"')
    for xx in (806,836,881,909):
        b+=path(f'M{xx} 158v-9q4 -6 8 0v9',dim,width=.8)
    b+=path('M581 164H747 M785 168H938 M593 169H736 M797 173H925',dim,width=.8,extra='opacity=".7"')
    b+=path('M650 43H676 M653 35H673 M655 47V62 M671 47V62',dim,width=.8)
    b+=circle(663,48,3,accent)
    b+=path('M456 173H967',border,width=.7,extra='stroke-dasharray="5 4" opacity=".55"')
    b+=path('M466 171L533 168 568 172 603 164 638 172 677 167 712 172 751 164 793 172 826 167 870 170 903 166 972 174',accent,width=1.1)
    b+='<g class="wave">'+''.join(path(f'M{476+i*88} {183+j*13}q20 -6 40 0t40 0',dim,width=.8) for j in range(3) for i in range(5))+'</g>'
    b+='<g class="boat">'+path('M755 180H790L784 186H762Z M772 178V155L787 178Z',accent,bg,1.2)+'</g>'
    b+=t(968,222,'PHAROS · QAITBAY · MEDITERRANEAN',10,dim,600,True,'text-anchor="end"')
    svg('ultimate/scene'+('-light' if light else '')+('-still' if still else '')+'.svg',1000,240,b,'Alexandria artwork, '+('daylight' if day else 'night')+', scheduled local-time snapshot')

def aggregate(rows):
    counts=Counter(); n=0
    for row in rows:
        if row.get('stale') or not row.get('languages'): continue
        n+=1
        for name,count in row['languages'].items():
            if isinstance(count,int) and count>0:counts[name]+=count
    return counts,n

def languages(light=False):
    d=json.loads((OUT/'intelligence/data.json').read_text()); counts,n=aggregate(d['metadata']); total=sum(counts.values())
    bg,ink,dim,border,accent=('#F7F1E2','#202C31','#52605D','#C5B999','#8D6500') if light else ('#10151B','#F5F0DE','#AEB8B7','#3B4446',GOLD)
    b=rect(0,0,1000,190,bg,border,12)+t(22,32,'Language spectrum',23,ink,800)+t(22,53,f'GitHub language bytes · {n} selected public repositories · {d["as_of"]}',12,dim)
    top=counts.most_common(4)
    rest=total-sum(v for _,v in top)
    if rest:top.append(('Other',rest))
    if not total:b+=t(22,100,'No current language evidence available.',14,dim)
    for i,(label,value) in enumerate(top):
        y=68+i*22; fraction=value/total
        b+=t(22,y+12,label,12,ink,600)+rect(165,y,680,12,border,'none',4)+rect(165,y,680*fraction,12,accent,'none',4)+t(976,y+12,f'{fraction:.1%}',12,ink,700,True,'text-anchor="end"')
    svg('ultimate/languages'+('-light' if light else '')+'.svg',1000,190,b,'Language composition by bytes, selected public repositories, excluding stale observations')

def stills():
    # Strip SMIL elements, keeping original base geometry, labels, colors and data.
    for file,slug in [('hero.svg','hero'),('interactive/terminal.svg','terminal'),('interactive/telemetry.svg','telemetry'),('activity.svg','activity'),('signature/skyline.svg','skyline')]:
        raw=(OUT/file).read_text()
        raw=re.sub(r'<(?:animate|animateTransform|animateMotion|set)\b[^>]*(?:/>|>.*?</(?:animate|animateTransform|animateMotion|set)>)','',raw,flags=re.S)
        ET.fromstring(raw)
        (DIR/(slug+'-still.svg')).write_text(raw)

def main():
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('--scene-only',action='store_true')
    p.add_argument('--at',help='ISO datetime with timezone, for reproducible preview')
    a=p.parse_args()
    now=datetime.fromisoformat(a.at) if a.at else datetime.now(timezone.utc)
    if now.tzinfo is None: p.error('--at requires timezone')
    for light in [False,True]:
        scene(now,light)
        scene(now,light,still=True)
    if not a.scene_only:
        for light in [False,True]:languages(light)
        stills()
if __name__=='__main__':main()
