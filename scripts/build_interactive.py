#!/usr/bin/env python3
"""Render small, decorative SVG assets for the native interactive GitHub README.

The interactive controls themselves are normal Markdown/HTML links and details;
SVG is reserved for illustrations, gold icons and the animated data snapshots.
"""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from build_blueprint import OUT, svg, rect, path, circle, icon, GOLD, BG, PANEL, LINE
from build_lower import mock, mini, footer

D = OUT / "interactive"
D.mkdir(parents=True, exist_ok=True)

def write(name, w, h, body, label):
    svg("interactive/" + name + ".svg", w, h, body, label)

def crop(source, output, x, y, w, h, label):
    raw = (OUT / source).read_text()
    body = raw[raw.index(">")+1:raw.rindex("</svg>")]
    # Keep IDs and all SMIL animations intact; the viewport clips non-panel content.
    body = re.sub(r"<title>.*?</title>", "", body, count=1, flags=re.S)
    write(output, w, h, f'<g transform="translate({-x} {-y})">{body}</g>', label)

def main():
    crop("status.svg", "terminal", 0, 0, 580, 150, "Animated developer terminal")
    crop("status.svg", "telemetry", 590, 0, 410, 150, "Daily GitHub telemetry")
    crop("activity.svg", "contributions", 406, 0, 594, 175, "Animated contribution snake on real data")
    
    for kind in ("layers", "leaf", "network", "x", "code", "shield", "cube", "bolt"):
        write("icon-" + kind, 40, 40, icon(kind, 0, 0, 40), kind)
    for kind in ("compass", "flask", "rocket", "globe", "db", "chip", "gear", "link", "mail", "in", "gh", "trophy", "cap", "users"):
        write("icon-" + kind, 32, 32, mini(kind, 2, 2, 28), kind)
    
    for name, label in (("haris", "HARIS"), ("icpc", "ICPC HUB"), ("sanad", "SANAD")):
        body = rect(.5,.5,419,143,PANEL,LINE,10) + mock(8,10,404,120,label)
        body += f'<circle cx="399" cy="25" r="3" fill="{GOLD}"><animate attributeName="opacity" values=".25;1;.25" dur="2.4s" repeatCount="indefinite"/></circle>'
        write("case-" + name, 420, 144, body, label + " illustrative product schematic")
    
    # Decorative skyline from the archived vector footer, without rasterized contact links.
    art, _ = footer(0)
    start = art.rfind('<g transform="translate(492 26)">')
    if start < 0:
        raise RuntimeError("Footer skyline group not found")
    sky = art[start:].replace('translate(492 26)', 'translate(15 8)', 1)
    write("skyline", 470, 163, sky, "Alexandria Mediterranean skyline")
    
    for p in D.glob("*.svg"):
        ET.parse(p)
    print("Validated", len(list(D.glob("*.svg"))), "interactive SVG assets.")

if __name__ == '__main__':
    main()
