#!/usr/bin/env python3
"""Render the lower half of the profile as one continuous panel (lower.svg)."""
from build_blueprint import (svg, t, rect, path, circle, icon, GOLD, IVORY, DIM, BG, PANEL, LINE, MONO, escape)

W = 1000
PAD = 14

def head(y, title, sub=''):
    b = path(f'M{PAD} {y-3} {PAD+10} {y-22} M{PAD+11} {y-3} {PAD+21} {y-22}', GOLD, width=3)
    b += t(PAD+33, y-3, title, 23, IVORY, 800)
    if sub:
        b += t(PAD+33+len(title)*15.7+18, y-2, sub, 12, DIM)
    return b

def rule(y):
    b = path(f'M{PAD} {y}H{W-PAD}', GOLD, width=.9, extra='opacity=".28"')
    for x in (PAD, W-PAD):
        b += path(f'M{x-5} {y}H{x+5} M{x} {y-5}V{y+5}', GOLD, width=1.1, extra='opacity=".55"')
    return b

def grid(x, y, w, h, step=16, col='#2A2C2E'):
    b = ''
    i = x
    while i <= x+w:
        b += path(f'M{i} {y}v{h}', col, width=.6); i += step
    j = y
    while j <= y+h:
        b += path(f'M{x} {j}h{w}', col, width=.6); j += step
    return b

def wrap(text, maxw, size, factor=.53):
    out, cur = [], ''
    for word in text.split():
        trial = (cur+' '+word).strip()
        if len(trial)*size*factor > maxw and cur:
            out.append(cur); cur = word
        else:
            cur = trial
    if cur: out.append(cur)
    return out

def chip(x, y, label):
    w = len(label)*6.4+30
    return rect(x, y, w, 24, '#14191D', '#64604D', 12)+t(x+15, y+16, label, 10.5, IVORY, 600), w

def mini(kind, x, y, s):
    p = {'compass': 'M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20 M16 8l-3 6-5 2 3-6z',
         'layers': 'M12 2 22 8 12 14 2 8z M2 14l10 6 10-6',
         'code': 'M9 6 3 12l6 6 M15 6l6 6-6 6',
         'flask': 'M9 2h6v6l5 11a2 2 0 0 1-2 3H6a2 2 0 0 1-2-3L9 8z M7 16h10',
         'rocket': 'M12 2c4 3 5 8 5 12l-5 4-5-4c0-4 1-9 5-12z M9 18l-3 4 M15 18l3 4',
         'globe': 'M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20 M2 12h20 M12 2c3 4 3 16 0 20',
         'db': 'M4 6c0-2 4-3 8-3s8 1 8 3-4 3-8 3-8-1-8-3 M4 6v12c0 2 4 3 8 3s8-1 8-3V6 M4 12c0 2 4 3 8 3s8-1 8-3',
         'chip': 'M8 8h8v8H8z M4 9h4 M4 15h4 M16 9h4 M16 15h4 M9 4v4 M15 4v4 M9 16v4 M15 16v4',
         'gear': 'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8 M12 2v3 M12 19v3 M2 12h3 M19 12h3 M5 5l2 2 M17 17l2 2 M19 5l-2 2 M7 17l-2 2',
         'link': 'M9 15l6-6 M8 12l-3 3a4 4 0 0 0 6 6l3-3 M16 12l3-3a4 4 0 0 0-6-6l-3 3',
         'mail': 'M3 6h18v12H3z M3 7l9 6 9-6',
         'in': 'M4 4h16v16H4z M8 10v7 M8 7v.5 M12 17v-4a2 2 0 0 1 4 0v4',
         'gh': 'M9 19c-4 1-4-2-6-2 M15 21v-3a3 3 0 0 0-1-2c3 0 5-2 5-5a4 4 0 0 0-1-3 3 4 0 0 0 0-3s-2 0-3 1a9 9 0 0 0-6 0C8 3 6 3 6 3a3 4 0 0 0 0 3 4 4 0 0 0-1 3c0 3 2 5 5 5a3 3 0 0 0-1 2v3',
         'bolt': 'M13 2 4 14h6l-1 8 9-12h-6z'}[kind]
    return f'<g transform="translate({x} {y}) scale({s/24})" fill="none" stroke="{GOLD}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></g>'

def mock(x, y, w, h, title):
    b = rect(x, y, w, h, '#0B0D10', '#4A4438', 6)
    b += path(f'M{x} {y+18}H{x+w}', GOLD, width=.9, extra='opacity=".55"')
    for k in range(3):
        b += circle(x+9+k*8, y+9, 2, GOLD, extra='opacity=".8"')
    b += rect(x+40, y+4.5, 84, 9, '#1A1E22', '#5A5340', 3)
    b += t(x+46, y+11.4, title, 6.2, GOLD, 700)
    b += rect(x+14, y+30, w-28, 26, '#11151A', '#3E423C', 4)
    b += t(x+22, y+47, title+' / overview', 7, IVORY, 700)
    for k in range(3):
        b += rect(x+14, y+64+k*11, w-28-(k*22), 5, '#2A2F33', 'none', 2)
    b += rect(x+14, y+h-30, 64, 16, '#2A2410', '#6A5A28', 4)+t(x+22, y+h-19, 'open  ->', 6.6, GOLD, 700)
    b += rect(x+w-92, y+h-30, 78, 16, '#11151A', '#3E423C', 4)+t(x+w-84, y+h-19, 'view live', 6.6, DIM, 600)
    return b

# ---------------- sections ----------------
def cases(y0):
    b = head(y0+30, 'Selected case studies', 'A closer look at selected projects - problem, solution and impact.')
    rows = [('HARIS', 'Arabic-first web security surface scanner.',
             'A security tool that helps Arabic-speaking developers and organizations analyze a website security surface and identify potential risks.',
             ['Web Security', 'TypeScript', 'Arabic-first']),
            ('ICPC HUB', 'Programming contest training and practice.',
             'A focused platform for competitive programming with curated problems, contests and progress tracking, built for ICPC preparation.',
             ['Competitive Programming', 'Full-Stack', 'ICPC']),
            ('SANAD', 'Academic platform for students and faculty.',
             'A university-focused platform that streamlines academic workflows, including course resources, announcements and student services.',
             ['Academic Platform', 'Students & Faculty', 'Full-Stack'])]
    for k, (name, sub, desc, chips) in enumerate(rows):
        y = y0+46+k*168
        b += rect(8, y, W-16, 156, '#0B0D10', LINE, 10)
        b += grid(24, y+18, 300, 120)
        b += mock(24, y+18, 300, 120, name)
        b += path(f'M385 {y+13}V{y+143}', LINE, width=1)
        b += t(406, y+34, name, 23, IVORY, 800)
        nx = 406+len(name)*15.9+10
        b += path(f'M{nx} {y+18}h11v11 M{nx+11} {y+18}l-11 11', GOLD, width=1.2)
        b += t(406, y+58, sub, 15, IVORY, 600)
        for i, line in enumerate(wrap(desc, 560, 12.4)[:2]):
            b += t(406, y+82+i*17, line, 12.4, DIM)
        x = 406
        for c in chips:
            cc, w = chip(x, y+114, c); b += cc; x += w+9
    return b, 46+3*168-12

def approach(y0):
    b = head(y0+30, 'Engineering approach', 'A practical, end-to-end approach to building reliable and maintainable products.')
    steps = [('Discover', 'Understand the problem,', 'users and real needs.', 'compass'),
             ('Design', 'Shape a clear solution and', 'a pragmatic architecture.', 'layers'),
             ('Build', 'Turn the design into', 'clean, maintainable code.', 'code'),
             ('Test', 'Validate quality, security', 'and user experience.', 'flask'),
             ('Ship', 'Deliver, monitor and', 'iterate with feedback.', 'rocket')]
    xs = [104, 302, 500, 698, 896]; y = y0+118
    b += f'<path d="M{xs[0]} {y}H{xs[-1]}" stroke="{GOLD}" stroke-width="1.4" stroke-dasharray="{xs[-1]-xs[0]}" stroke-dashoffset="{xs[-1]-xs[0]}" opacity=".45"><animate attributeName="stroke-dashoffset" values="{xs[-1]-xs[0]};0;0" keyTimes="0;.35;1" dur="14s" repeatCount="indefinite"/></path>'
    for k in range(len(xs)-1):
        ax = (xs[k]+xs[k+1])//2
        b += path(f'M{ax-6} {y-4}L{ax} {y}L{ax-6} {y+4}', GOLD, width=1.3)
    for k, (name, l1, l2, kind) in enumerate(steps):
        x = xs[k]
        b += f'<circle cx="{x}" cy="{y}" r="30" fill="#0B0D10" stroke="{GOLD}" stroke-width="1.6"/>'
        b += mini(kind, x-12, y-12, 24)
        b += rect(x-52, y+42, 104, 24, '#12161A', '#4A4A42', 5)+t(x, y+58, name, 12.5, IVORY, 700, False, 'text-anchor="middle"')
        b += t(x, y+82, l1, 11, DIM, 400, False, 'text-anchor="middle"')
        b += t(x, y+95, l2, 11, DIM, 400, False, 'text-anchor="middle"')
    return b, 118+95+14

def opensource(y0):
    b = head(y0+30, 'Open source', 'Tools and libraries I build and maintain for the developer community.')
    y = y0+48
    b += rect(8, y, W-16, 122, '#0B0D10', LINE, 10)
    b += icon('cube', 26, y+22, 32)
    b += t(68, y+40, 'arabic-intl', 17, IVORY, 800)
    b += path(f'M{68+len("arabic-intl")*10.2+6} {y+26}h10v10 M{68+len("arabic-intl")*10.2+16} {y+26}l-10 10', GOLD, width=1.1)
    for i, line in enumerate(wrap('A lightweight TypeScript library for Arabic-friendly internationalization: numbers, currency and text-to-words.', 250, 10.6)):
        b += t(68, y+62+i*15, line, 10.6, DIM)
    b += rect(336, y+12, W-352, 84, '#07080A', '#3A3D3F', 8)
    code = [('import { formatNumber, toWords } from "arabic-intl";', GOLD),
            ('formatNumber(1234567.89, "ar"); // "١,٢٣٤,٥٦٧٫٨٩"', IVORY),
            ('toWords(1234, "ar"); // "ألف ومئتان وأربعة وثلاثون"', IVORY)]
    for k, (line, col) in enumerate(code):
        b += t(350, y+36+k*21, line, 10, col, 400, True)
    b += rect(W-86, y+18, 44, 17, '#3A3320', '#6A5A28', 4)+t(W-64, y+30, 'TS', 8.5, GOLD, 700, False, 'text-anchor="middle"')
    x = 336
    for c in ['Zero dependencies', 'ESM + CJS', 'TypeScript']:
        cc, w = chip(x, y+96, c); b += cc; x += w+8
    return b, 48+122+14

def learning(y0):
    b = head(y0+30, 'Learning & certifications', 'Selected learning tracks from leading providers (learning tracks, not credentials).')
    y = y0+48
    cards = [('coursera', 'Web Development, Software Engineering and related tracks.'),
             ('IBM', 'AI, Data and Cloud Foundations learning tracks.'),
             ('ORACLE', 'Database, SQL and Application Development learning tracks.'),
             ('HP LIFE', 'Entrepreneurship, Digital Business and Career Skills learning tracks.')]
    cw = (W-16-3*12)//4
    for k, (brand, desc) in enumerate(cards):
        x = 8+k*(cw+12)
        b += rect(x, y, cw, 104, '#0B0D10', LINE, 10)
        b += t(x+16, y+30, brand, 17, IVORY, 800)
        b += path(f'M{x+12} {y+92}H{x+cw-12}', GOLD, width=1.2)
        for i, line in enumerate(wrap(desc, cw-32, 10.4)[:3]):
            b += t(x+16, y+54+i*15, line, 10.4, DIM)
    label = 'View certificate portfolio'
    lw = len(label)*6.1
    cx = W//2
    b += mini('link', cx-lw/2-22, y+124, 14)
    b += t(cx-lw/2, y+136, label, 11, GOLD, 700)
    b += path(f'M{cx+lw/2+8} {y+132}h12 M{cx+lw/2+20} {y+132}l-5-5 M{cx+lw/2+20} {y+132}l-5 5', GOLD, width=1.1)
    return b, 48+104+40

def expertise(y0):
    b = head(y0+30, 'What I work with', 'The main design domains and areas I focus on across my projects.')
    y = y0+48
    items = [('RTL / Accessibility', 'Arabic RTL-first interfaces', 'and inclusive, accessible UX.', 'globe'),
             ('APIs / Databases', 'API design and integration,', 'with reliable data modeling.', 'db'),
             ('AI / RAG', 'Practical AI integration,', 'including RAG-based solutions.', 'chip'),
             ('Testing / CI', 'Automated testing and CI', 'for quality and confidence.', 'gear')]
    cw = (W-16-3*12)//4
    for k, (name, l1, l2, kind) in enumerate(items):
        x = 8+k*(cw+12)
        b += rect(x, y, cw, 96, '#0B0D10', LINE, 10)
        b += mini(kind, x+16, y+16, 18)+t(x+44, y+30, name, 12.5, IVORY, 700)
        b += t(x+16, y+56, l1, 10.4, DIM)+t(x+16, y+72, l2, 10.4, DIM)
    return b, 48+96+14

def footer(y0):
    y = y0; h = 172
    b = path(f'M{PAD} {y}H{W-PAD}', GOLD, width=.9, extra='opacity=".28"')
    b += path(f'M{PAD-5} {y}H{PAD+5} M{PAD} {y-5}V{y+5} M{W-PAD-5} {y}H{W-PAD+5} M{W-PAD} {y-5}V{y+5}', GOLD, width=1.1, extra='opacity=".55"')
    b += rect(24, y+46, 78, 78, 'none', GOLD, 7, 'stroke-opacity=".55"')
    b += t(63, y+97, 'MM', 34, GOLD, 800, False, 'text-anchor="middle"')
    b += t(128, y+80, 'Built in Alexandria.', 27, IVORY, 800)
    b += t(130, y+106, 'Engineering practical solutions from the Mediterranean coast.', 12.5, DIM)
    links = [('link', 'mo3taz.me'), ('in', 'LinkedIn'), ('gh', 'GitHub'), ('mail', 'Email: moataz@mo3taz.me')]
    x = 128
    for k, (kind, label) in enumerate(links):
        w = len(label)*6.6+34
        b += mini(kind, x, y+140, 15)+t(x+23, y+152, label, 11, IVORY, 600)
        x += w+18
        if k < 3:
            b += path(f'M{x-14} {y+138}v16', GOLD, width=.8, extra='opacity=".4"')
    base = y+146
    b += path(f'M596 {base}H{W-24}', GOLD, width=1.1, extra='opacity=".7"')
    b += path(f'M646 {base}V{y+116}H660V{y+106}H674V{y+116}H688V{y+106}H702V{y+116}H716V{y+106}H730V{y+116}H744V{y+106}H758V{y+116}H772V{y+106}H786V{base}Z', GOLD, width=1.3)
    b += path(f'M698 {y+116}V{y+88}H734V{y+116}', GOLD, width=1.3)
    b += path(f'M704 {y+88}V{y+70} M704 {y+70}H722L714 {y+78}H704', GOLD, width=1.2)
    for k in range(3):
        b += path(f'M656 {y+124+k*7}H676', GOLD, width=.6, extra='opacity=".5"')
        b += path(f'M752 {y+124+k*7}H778', GOLD, width=.6, extra='opacity=".5"')
    b += path(f'M742 {base}V{y+108}H758V{base}', GOLD, width=1.2)
    b += path(f'M816 {y+142}h52l-9 9h-34z', GOLD, width=1.2)
    b += path(f'M842 {y+142}V{y+92}', GOLD, width=1.2)
    b += path(f'M845 {y+96}L866 {y+134}H845Z', GOLD, width=1.1)
    b += path(f'M839 {y+96}L820 {y+134}H839Z', GOLD, width=1.1)
    b += path(f'M596 {y+156}c12-5 20 5 32 0s20 5 32 0 20 5 32 0 20 5 32 0 20 5 32 0 20 5 32 0 20 5 32 0 20 5 32 0 20 5 32 0', GOLD, width=1, extra='opacity=".6"')
    b += path(f'M612 {y+166}c12-5 20 5 32 0s20 5 32 0 20 5 32 0 20 5 32 0 20 5 32 0 20 5 32 0 20 5 32 0', GOLD, width=.8, extra='opacity=".35"')
    b += path(f'M712 {y+58}c7-9 20-9 24-1 9-5 20 0 20 8h-48c0-3 2-6 4-7z', GOLD, width=1, extra='opacity=".5"')
    b += path(f'M866 {y+44}c6-8 17-8 21-1 8-4 17 0 17 7h-42c0-3 2-5 4-6z', GOLD, width=1, extra='opacity=".45"')
    b += path(f'M936 {y+30}a12 12 0 1 0 0 22 10 10 0 1 1 0-22z', GOLD, width=1.1, extra='opacity=".6"')
    return b, h

def divider(y0):
    b = path(f'M{PAD+4} {y0+49}H393 M607 {y0+49}H{W-PAD-4}', GOLD, width=1)
    b += path(f'M{PAD+4} {y0+43}v12 M{PAD-2} {y0+49}h12 M{W-PAD-4} {y0+43}v12 M{W-PAD-10} {y0+49}h12', GOLD, width=1.2)
    b += grid(416, y0+1, 168, 64, 16, '#2A2C2E')+circle(500, y0+42, 32, 'none', '#706644')
    b += path(f'M404 {y0+59} 433 {y0+56} 449 {y0+60} 466 {y0+54} 483 {y0+59} 500 {y0+54} 517 {y0+59} 535 {y0+54} 554 {y0+60} 573 {y0+56} 596 {y0+59}', GOLD, width=1.1)
    b += path(f'M458 {y0+56}V{y0+43}H486L490 {y0+27}H494L496 {y0+13}H504L506 {y0+27}H510L514 {y0+43}H542V{y0+56}Z', GOLD, '#171B1E', 1.25)
    b += path(f'M493 {y0+13} 500 {y0+5} 507 {y0+13}Z', GOLD)
    b += path(f'M507 {y0+15} 588 {y0+4} M507 {y0+17} 588 {y0+17} M507 {y0+19} 588 {y0+31}', GOLD, width=.7)
    return b, 68

def main():
    parts = []
    y = 0
    h, hh = divider(y); parts.append(h); y += hh
    for fn in (cases, approach, opensource, learning, expertise):
        parts.append(rule(y+10)); y += 26
        h, hh = fn(y); parts.append(h); y += hh
    h, hh = footer(y+4); parts.append(h); y += 4+hh
    body = rect(0, 0, W, y, BG, 'none', 0)+''.join(parts)
    svg('lower.svg', W, y, body, 'Selected case studies, engineering approach, open source, learning and technical expertise - Moataz Mohamed')

if __name__ == '__main__':
    main()
