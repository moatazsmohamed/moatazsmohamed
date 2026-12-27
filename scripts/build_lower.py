#!/usr/bin/env python3
"""Render the lower half of the profile as one continuous panel (lower.svg)."""
from build_blueprint import (svg, t, rect, path, circle, icon, GOLD, IVORY, DIM, BG, PANEL, LINE, MONO, escape)

W = 1000
PAD = 14

def head(y, title, sub=''):
    b = path(f'M{PAD} {y-2} {PAD+11} {y-24} M{PAD+12} {y-2} {PAD+23} {y-24}', GOLD, width=3.4)
    b += t(PAD+35, y-3, title, 25, IVORY, 800)
    if sub:
        b += t(PAD+35+len(title)*17.0+18, y-2, sub, 13, DIM)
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
    w = len(label)*7.0+32
    return rect(x, y, w, 26, '#14191D', '#64604D', 13)+t(x+16, y+17.5, label, 11.5, IVORY, 600), w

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
    b = head(y0+26, 'Selected case studies', 'A closer look at selected projects - problem, solution and impact.')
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
        y = y0+42+k*158
        b += rect(8, y, W-16, 148, '#0B0D10', LINE, 10)
        b += grid(24, y+16, 300, 116)
        b += mock(24, y+16, 300, 116, name)
        b += path(f'M385 {y+12}V{y+136}', LINE, width=1)
        b += t(406, y+32, name, 25, IVORY, 800)
        nx = 406+len(name)*17.3+10
        b += path(f'M{nx} {y+16}h11v11 M{nx+11} {y+16}l-11 11', GOLD, width=1.2)
        b += t(406, y+56, sub, 16.5, IVORY, 600)
        for i, line in enumerate(wrap(desc, 560, 13.6)[:2]):
            b += t(406, y+80+i*18, line, 13.6, DIM)
        x = 406
        for c in chips:
            cc, w = chip(x, y+108, c); b += cc; x += w+9
    return b, 42+3*158-10

def approach(y0):
    b = head(y0+26, 'Engineering approach', 'A practical, end-to-end approach to building reliable and maintainable products.')
    steps = [('Discover', 'Understand the problem,', 'users and real needs.', 'compass'),
             ('Design', 'Shape a clear solution and', 'a pragmatic architecture.', 'layers'),
             ('Build', 'Turn the design into', 'clean, maintainable code.', 'code'),
             ('Test', 'Validate quality, security', 'and user experience.', 'flask'),
             ('Ship', 'Deliver, monitor and', 'iterate with feedback.', 'rocket')]
    xs = [104, 302, 500, 698, 896]; y = y0+106
    b += f'<path d="M{xs[0]} {y}H{xs[-1]}" stroke="{GOLD}" stroke-width="1.4" stroke-dasharray="{xs[-1]-xs[0]}" stroke-dashoffset="{xs[-1]-xs[0]}" opacity=".45"><animate attributeName="stroke-dashoffset" values="{xs[-1]-xs[0]};0;0" keyTimes="0;.35;1" dur="14s" repeatCount="indefinite"/></path>'
    for k in range(len(xs)-1):
        ax = (xs[k]+xs[k+1])//2
        b += path(f'M{ax-6} {y-4}L{ax} {y}L{ax-6} {y+4}', GOLD, width=1.3)
    for k, (name, l1, l2, kind) in enumerate(steps):
        x = xs[k]
        b += f'<circle cx="{x}" cy="{y}" r="33" fill="#0B0D10" stroke="{GOLD}" stroke-width="1.7"/>'
        b += mini(kind, x-13.5, y-13.5, 27)
        b += rect(x-56, y+44, 112, 26, '#12161A', '#4A4A42', 5)+t(x, y+61, name, 13.6, IVORY, 700, False, 'text-anchor="middle"')
        b += t(x, y+86, l1, 12, DIM, 400, False, 'text-anchor="middle"')
        b += t(x, y+100, l2, 12, DIM, 400, False, 'text-anchor="middle"')
    return b, 106+100+12

def opensource(y0):
    b = head(y0+26, 'Open source', 'Tools and libraries I build and maintain for the developer community.')
    y = y0+44
    b += rect(8, y, W-16, 116, '#0B0D10', LINE, 10)
    b += icon('cube', 26, y+22, 32)
    b += t(68, y+40, 'arabic-intl', 19, IVORY, 800)
    b += path(f'M{68+len("arabic-intl")*10.2+6} {y+26}h10v10 M{68+len("arabic-intl")*10.2+16} {y+26}l-10 10', GOLD, width=1.1)
    for i, line in enumerate(wrap('A lightweight TypeScript library for Arabic-friendly internationalization: numbers, currency and text-to-words.', 250, 10.6)):
        b += t(68, y+62+i*16, line, 11.5, DIM)
    b += rect(336, y+12, W-352, 80, '#07080A', '#3A3D3F', 8)
    code = [('import { formatNumber, toWords } from "arabic-intl";', GOLD),
            ('formatNumber(1234567.89, "ar"); // "١,٢٣٤,٥٦٧٫٨٩"', IVORY),
            ('toWords(1234, "ar"); // "ألف ومئتان وأربعة وثلاثون"', IVORY)]
    for k, (line, col) in enumerate(code):
        b += t(350, y+34+k*20, line, 11, col, 400, True)
    b += rect(W-86, y+18, 44, 17, '#3A3320', '#6A5A28', 4)+t(W-64, y+30, 'TS', 8.5, GOLD, 700, False, 'text-anchor="middle"')
    x = 336
    for c in ['Zero dependencies', 'ESM + CJS', 'TypeScript']:
        cc, w = chip(x, y+94, c); b += cc; x += w+8
    return b, 44+116+12

def learning(y0):
    b = head(y0+26, 'Learning & certifications', 'Selected learning tracks from leading providers (learning tracks, not credentials).')
    y = y0+44
    cards = [('coursera', 'Web Development, Software Engineering and related tracks.'),
             ('IBM', 'AI, Data and Cloud Foundations learning tracks.'),
             ('ORACLE', 'Database, SQL and Application Development learning tracks.'),
             ('HP LIFE', 'Entrepreneurship, Digital Business and Career Skills learning tracks.')]
    cw = (W-16-3*12)//4
    for k, (brand, desc) in enumerate(cards):
        x = 8+k*(cw+12)
        b += rect(x, y, cw, 100, '#0B0D10', LINE, 10)
        b += t(x+16, y+30, brand, 19, IVORY, 800)
        b += path(f'M{x+12} {y+88}H{x+cw-12}', GOLD, width=1.2)
        for i, line in enumerate(wrap(desc, cw-30, 11.2)[:2]):
            b += t(x+16, y+56+i*16, line, 11.2, DIM)
    label = 'View certificate portfolio'
    lw = len(label)*6.8
    cx = W//2
    b += mini('link', cx-lw/2-24, y+116, 15)
    b += t(cx-lw/2, y+129, label, 12, GOLD, 700)
    b += path(f'M{cx+lw/2+9} {y+125}h13 M{cx+lw/2+22} {y+125}l-5-5 M{cx+lw/2+22} {y+125}l-5 5', GOLD, width=1.2)
    return b, 44+100+40

def expertise(y0):
    b = head(y0+26, 'What I work with', 'The main design domains and areas I focus on across my projects.')
    y = y0+44
    items = [('RTL / Accessibility', 'Arabic RTL-first interfaces', 'and inclusive, accessible UX.', 'globe'),
             ('APIs / Databases', 'API design and integration,', 'with reliable data modeling.', 'db'),
             ('AI / RAG', 'Practical AI integration,', 'including RAG-based solutions.', 'chip'),
             ('Testing / CI', 'Automated testing and CI', 'for quality and confidence.', 'gear')]
    cw = (W-16-3*12)//4
    for k, (name, l1, l2, kind) in enumerate(items):
        x = 8+k*(cw+12)
        b += rect(x, y, cw, 92, '#0B0D10', LINE, 10)
        b += mini(kind, x+16, y+16, 20)+t(x+46, y+31, name, 13.6, IVORY, 700)
        b += t(x+16, y+56, l1, 11.4, DIM)+t(x+16, y+73, l2, 11.4, DIM)
    return b, 44+92+12

def footer(y0):
    y = y0; h = 192
    b = path(f'M{PAD} {y}H{W-PAD}', GOLD, width=.9, extra='opacity=".28"')
    b += path(f'M{PAD-5} {y}H{PAD+5} M{PAD} {y-5}V{y+5} M{W-PAD-5} {y}H{W-PAD+5} M{W-PAD} {y-5}V{y+5}', GOLD, width=1.1, extra='opacity=".55"')
    b += rect(24, y+40, 84, 84, 'none', GOLD, 8, 'stroke-opacity=".55"')
    b += t(66, y+96, 'MM', 38, GOLD, 800, False, 'text-anchor="middle"')
    b += t(132, y+78, 'Built in Alexandria.', 30, IVORY, 800)
    b += t(134, y+106, 'Engineering practical solutions from the Mediterranean coast.', 13.5, DIM)
    links = [('link', 'mo3taz.me'), ('in', 'LinkedIn'), ('gh', 'GitHub'), ('mail', 'Email: moataz@mo3taz.me')]
    x = 132
    for k, (kind, label) in enumerate(links):
        w = len(label)*7.0+36
        b += mini(kind, x, y+162, 16)+t(x+24, y+175, label, 12, IVORY, 600)
        x += w+18
        if k < 3:
            b += path(f'M{x-14} {y+160}v17', GOLD, width=.8, extra='opacity=".4"')
    base = y+140
    b += path(f'M560 {base}H{W-24}', GOLD, width=1.1, extra='opacity=".7"')
    b += path(f'M614 {base}V{y+104}H630V{y+92}H646V{y+104}H662V{y+92}H678V{y+104}H694V{y+92}H710V{y+104}H726V{y+92}H742V{y+104}H758V{y+92}H774V{y+104}H790V{base}Z', GOLD, width=1.4)
    b += path(f'M670 {y+104}V{y+72}H712V{y+104}', GOLD, width=1.4)
    b += path(f'M676 {y+72}V{y+52} M676 {y+52}H696L687 {y+61}H676', GOLD, width=1.3)
    for k in range(3):
        b += path(f'M622 {y+114+k*8}H648', GOLD, width=.6, extra='opacity=".5"')
        b += path(f'M746 {y+114+k*8}H776', GOLD, width=.6, extra='opacity=".5"')
    b += path(f'M730 {base}V{y+96}H748V{base}', GOLD, width=1.3)
    b += path(f'M806 {y+136}h60l-10 10h-40z', GOLD, width=1.3)
    b += path(f'M836 {y+136}V{y+78}', GOLD, width=1.3)
    b += path(f'M840 {y+82}L864 {y+126}H840Z', GOLD, width=1.2)
    b += path(f'M832 {y+82}L811 {y+126}H832Z', GOLD, width=1.2)
    b += path(f'M560 {y+150}c13-5 22 5 35 0s22 5 35 0 22 5 35 0 22 5 35 0 22 5 35 0 22 5 35 0 22 5 35 0 22 5 35 0 22 5 35 0', GOLD, width=1, extra='opacity=".6"')
    b += path(f'M578 {y+159}c13-5 22 5 35 0s22 5 35 0 22 5 35 0 22 5 35 0 22 5 35 0 22 5 35 0 22 5 35 0', GOLD, width=.8, extra='opacity=".35"')
    b += path(f'M700 {y+40}c8-10 23-10 27-1 10-6 23 0 23 9h-54c0-4 2-7 4-8z', GOLD, width=1, extra='opacity=".5"')
    b += path(f'M876 {y+26}c7-9 19-9 24-1 9-5 19 0 19 8h-47c0-3 2-6 4-7z', GOLD, width=1, extra='opacity=".45"')
    b += path(f'M944 {y+10}a13 13 0 1 0 0 24 11 11 0 1 1 0-24z', GOLD, width=1.2, extra='opacity=".6"')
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
        parts.append(rule(y+7)); y += 18
        h, hh = fn(y); parts.append(h); y += hh
    h, hh = footer(y+4); parts.append(h); y += 4+hh
    body = rect(0, 0, W, y, BG, 'none', 0)+''.join(parts)
    svg('lower.svg', W, y, body, 'Selected case studies, engineering approach, open source, learning and technical expertise - Moataz Mohamed')

if __name__ == '__main__':
    main()
