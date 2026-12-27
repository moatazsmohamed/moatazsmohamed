#!/usr/bin/env python3
"""Vector front face for the Alexandria Blueprint README.

The README owns each HTML link and disclosure; the SVGs draw the approved
dark-and-gold interface. No screenshot text, JS or external image service.
"""
from build_blueprint import OUT, svg, panel, rect, path, circle, t, icon, GOLD, IVORY, DIM, BG, PANEL, LINE, escape
from build_lower import cases, approach, learning, expertise, divider, footer, mini
import xml.etree.ElementTree as ET

D = OUT / 'profile'
D.mkdir(parents=True, exist_ok=True)

def write(name, w, h, content, title):
    svg('profile/' + name + '.svg', w, h, content, title)

def dark(w, h):
    return rect(0, 0, w, h, BG, 'none', 0)

def section(name, title, subtitle='', divider_top=False):
    pos = 68 if divider_top else 0
    h = pos + (62 if subtitle else 36)
    b = dark(1000,h)
    if divider_top:
        b += divider(0)[0]
    if name == 'featured':
        b += t(4,pos+27,title,22,IVORY,800)
    else:
        b += path(f'M15 {pos+31}l11 -23 M28 {pos+31}l11 -23', GOLD, width=3)
        b += f'<text x="54" y="{pos+29}" font-family="Georgia,DejaVu Serif,serif" font-size="25" font-weight="700" fill="{IVORY}">{escape(title)}</text>'
    if subtitle:
        b += t(55,pos+49,subtitle,13,DIM)
    write('heading-'+name, 1000, h, b, title)

def tile(name, body, x, y, w, h, title):
    # A true SVG viewport preserves the vector artwork; each tile is linked in README.
    write(name, w, h, dark(w,h)+f'<g transform="translate({-x} {-y})">{body}</g>', title)

def button(name, title, w, kind=None, size=13):
    h = 46
    b = panel(0,0,w,h)
    if kind:
        b += mini(kind,13,13,20)+t(42,28,title,size,IVORY,650)
    else:
        b += t(w/2,28,title,size,IVORY,650,False,'text-anchor="middle"')
    write(name,w,h,b,title)

def main():
    section('featured','Featured projects')
    section('cases','Selected case studies','A closer look at selected projects — problem, solution and impact.',True)
    section('approach','Engineering approach','A practical, end-to-end approach to building reliable and maintainable products.')
    section('open-source','Open source','Tools and libraries I build and maintain for the developer community.')
    section('learning','Learning & certifications','Selected learning tracks from leading providers — learning tracks, not credentials.')
    section('expertise','What I work with','The main design domains and areas I focus on across my projects.')

    raw, _ = cases(0)
    for k,(slug,title) in enumerate([('haris','HARIS'),('icpc','ICPC HUB'),('sanad','SANAD')]):
        tile('case-'+slug,raw,0,39+k*158,1000,154,title+' — case study')

    raw, _ = approach(0)
    for k,title in enumerate(['Discover','Design','Build','Test','Ship']):
        tile('step-'+title.lower(),raw,k*200,58,200,162,title+' — engineering approach')

    # Actual current arabic-intl API, rather than the older screenshot's example.
    body=panel(0,0,1000,132)+icon('cube',24,25,40)
    body+=t(78,35,'arabic-intl',20,IVORY,800)
    body+=t(78,57,'Arabic-first TypeScript internationalization.',13,DIM)
    body+=t(78,77,'Formatting, dates and numbers in words.',13,DIM)
    body+=t(78,104,'Zero dependencies  ·  ESM + CJS',11.5,GOLD,650,True)
    body+=rect(405,15,575,102,'#090D11',LINE,8)
    for k,(line,col) in enumerate([
        ('import { createFormatter } from "arabic-intl";',GOLD),
        ('const f = createFormatter({ timeZone: "Africa/Cairo" });',IVORY),
        ('f.number(1234.5);   // "1,234.5"',IVORY),
        ('f.currency(1500);',IVORY)
    ]):
        body+=t(421,36+k*20,line,11,col,400,True)
    write('open-source',1000,132,body,'arabic-intl — library and current API')

    raw,_ = learning(0)
    for k,title in enumerate(['Coursera','IBM','Oracle','HP LIFE']):
        tile('learning-'+['coursera','ibm','oracle','hp-life'][k],raw,7+k*249,43,239,102,title+' — learning track')
    raw,_ = expertise(0)
    for k,title in enumerate(['RTL and Accessibility','APIs and Databases','AI and RAG','Testing and CI']):
        tile('expertise-'+['rtl','apis','ai','testing'][k],raw,7+k*249,43,239,94,title)

    # Integrated Alexandria footer, with contact labels as separate vector controls.
    raw,_ = footer(0)
    sky=raw[raw.rfind('<g transform="translate(492 26)">'):].replace('translate(492 26)','translate(514 7)',1)
    b=panel(0,0,1000,162)+rect(22,35,80,80,'none',GOLD,7,'stroke-opacity=".6"')
    b+=f'<text x="62" y="85" text-anchor="middle" font-family="Georgia,serif" font-size="34" fill="{GOLD}" font-weight="bold">MM</text>'
    b+=f'<text x="129" y="72" font-family="Georgia,serif" font-size="28" font-weight="bold" fill="{IVORY}">Built in Alexandria.</text>'
    b+=t(130,100,'Engineering practical solutions from the Mediterranean coast.',13,DIM)
    b+=sky
    write('footer-top',1000,162,b,'Built in Alexandria')
    for slug,label,w,kind in [('portfolio','mo3taz.me',255,'link'),('linkedin','LinkedIn',190,'in'),('github','GitHub',180,'gh'),('email','Email: moataz@mo3taz.me',360,'mail')]:
        button('contact-'+slug,label,w,kind,13)
    for slug,label in [('projects','Projects'),('cases','Case studies'),('approach','Engineering'),('open-source','Open source'),('learning','Learning'),('contact','Contact')]:
        button('nav-'+slug,label,162,None,13)
    button('certificate-portfolio','View certificate portfolio  ↗',330,'link',14)

    for p in D.glob('*.svg'):
        ET.parse(p)
    print('Validated',len(list(D.glob('*.svg'))),'profile vector components')

if __name__ == '__main__':
    main()
