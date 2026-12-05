#!/usr/bin/env python3
# Copyright (c) 2026 Moataz Mohamed (@moatazsmohamed). All rights reserved.
# Unauthorized copying, redistribution or reuse is prohibited. See LICENSE.
"""Animated project cards v2: the card scrolls through the live site.

Two modes, both pure SMIL inside one self-contained SVG (GitHub's image proxy
only serves SVGs that load nothing external):
  scroll : one tall full-page capture glides top to bottom, holds, glides back.
  slides : viewport captures of different sections slide up one after another.
A light sweep, a blinking LIVE tag, a lifting caption and a progress bar run on
top. Base state is the finished card, so a renderer that ignores motion still
shows the first screen with its caption in place.

Inputs are PNG captures in SHOTS (see capture notes in docs/HOW-IT-WORKS.md).
"""
import base64, io, os, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "projects")
SHOTS = sys.argv[1] if len(sys.argv) > 1 else "/tmp/shots"
W, H = 1000, 563
ACCENT = "#ffff23"
SANS = "'Inter','Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono','SFMono-Regular',Menlo,Consolas,monospace"
EASE = "0.45 0 0.55 1"
HOLD = "0 0 1 1"


def uri(im, q):
    buf = io.BytesIO()
    im.convert("RGB").save(buf, "JPEG", quality=q, optimize=True, progressive=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def fit(path, crop_right=15):
    im = Image.open(path).convert("RGB")
    im = im.crop((0, 0, im.width - crop_right, im.height))
    r = W / im.width
    return im.resize((W, round(im.height * r)), Image.LANCZOS)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def scroll_layer(p, uid):
    im = fit(os.path.join(SHOTS, p["file"]))
    maxh = p.get("maxh", 2300)
    im = im.crop((0, 0, W, min(im.height, maxh)))
    d = max(im.height - H, 0)
    dur = p.get("dur", 16)
    layer = (f'<g><image href="{uri(im, 52)}" x="0" y="0" width="{W}" height="{im.height}"/>'
             f'<animateTransform attributeName="transform" type="translate" calcMode="spline" '
             f'values="0 0;0 0;0 -{d};0 -{d};0 0;0 0" keyTimes="0;0.07;0.50;0.58;0.93;1" '
             f'keySplines="{HOLD};{EASE};{HOLD};{EASE};{HOLD}" dur="{dur}s" repeatCount="indefinite"/></g>')
    return layer, dur


def slides_layer(p, uid):
    frames = [Image.open(os.path.join(SHOTS, f)).convert("RGB").crop((0, 0, 1265, 720)).resize((W, H), Image.LANCZOS)
              for f in p["frames"]]
    seq = frames + [frames[0]]
    n = len(frames)
    imgs = "".join(f'<image href="{uri(f, 58)}" x="0" y="{i*H}" width="{W}" height="{H}"/>' for i, f in enumerate(seq))
    hold = p.get("hold", 3.2)
    mv = 0.9
    dur = n * (hold + mv)
    vals, keys, sp = [], [], []
    t = 0.0
    for i in range(n):
        vals.append(f"0 -{i*H}"); keys.append(t / dur)
        t += hold
        vals.append(f"0 -{i*H}"); keys.append(t / dur); sp.append(HOLD)
        t += mv
        sp.append(EASE)
    vals.append(f"0 -{n*H}"); keys.append(1.0)
    sp = sp[:-0] if False else sp
    # segments: hold, move, hold, move ... -> len(sp) must be len(vals)-1
    sp = []
    for i in range(n):
        sp += [HOLD, EASE]
    kt = ";".join(f"{k:.4f}" for k in keys)
    layer = (f'<g>{imgs}<animateTransform attributeName="transform" type="translate" calcMode="spline" '
             f'values="{";".join(vals)}" keyTimes="{kt}" keySplines="{";".join(sp)}" dur="{dur:.1f}s" repeatCount="indefinite"/></g>')
    return layer, dur


def card(p, i, total):
    uid = p["slug"]
    layer, dur = (slides_layer if "frames" in p else scroll_layer)(p, uid)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(p['name'])} — {esc(p['kind'])}, animated live preview">
<defs>
<clipPath id="c{uid}"><rect width="{W}" height="{H}" rx="18"/></clipPath>
<linearGradient id="s{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0.5" stop-color="#000" stop-opacity="0"/><stop offset="0.8" stop-color="#000" stop-opacity="0.6"/><stop offset="1" stop-color="#000" stop-opacity="0.92"/></linearGradient>
<linearGradient id="t{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0.6"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>
<linearGradient id="w{uid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.18"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
</defs>
<g clip-path="url(#c{uid})">
<rect width="{W}" height="{H}" fill="#0a0a0a"/>
{layer}
<rect width="{W}" height="110" fill="url(#t{uid})"/>
<rect width="{W}" height="{H}" fill="url(#s{uid})"/>
<g transform="skewX(-16)"><rect x="-320" y="-120" width="260" height="{H+240}" fill="url(#w{uid})"><animateTransform attributeName="transform" type="translate" values="-300 0;-300 0;1500 0;1500 0" keyTimes="0;0.75;0.92;1" dur="8s" repeatCount="indefinite"/></rect></g>
<rect x="0" y="{H-4}" width="{W}" height="4" fill="{ACCENT}" transform-origin="0 {H}"><animateTransform attributeName="transform" type="scale" values="0 1;1 1;1 1;0 1" keyTimes="0;0.55;0.95;1" dur="{dur:.1f}s" repeatCount="indefinite"/></rect>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="rgba(255,255,255,0.18)"/>
</g>
<text x="30" y="40" font-family="{MONO}" font-size="12.5" letter-spacing="2.6" fill="rgba(255,255,255,0.7)">{i:02d} — {total:02d}</text>
<text x="{W-30}" y="40" text-anchor="end" font-family="{MONO}" font-size="12.5" letter-spacing="2.6" fill="{ACCENT}">LIVE <tspan><animate attributeName="opacity" values="1;1;0.25;0.25" keyTimes="0;0.5;0.55;1" dur="1.8s" repeatCount="indefinite"/>●</tspan></text>
<g>
<animateTransform attributeName="transform" type="translate" values="0 12;0 12;0 0;0 0" keyTimes="0;0.04;0.13;1" dur="6s" fill="freeze"/>
<rect x="30" y="{H-96}" width="52" height="3" fill="{ACCENT}"/>
<text x="30" y="{H-58}" font-family="{SANS}" font-size="35" font-weight="800" letter-spacing="0.6" fill="#fff">{esc(p['name'])}</text>
<text x="30" y="{H-30}" font-family="{MONO}" font-size="14.5" letter-spacing="1.4" fill="rgba(255,255,255,0.72)">{esc(p['kind'])}</text>
<text x="{W-30}" y="{H-30}" text-anchor="end" font-family="{MONO}" font-size="14" letter-spacing="1" fill="rgba(255,255,255,0.85)">{esc(p['stack'])}</text>
</g>
</svg>
'''


PROJECTS = [
    dict(slug="folio", name="MOATAZ FOLIO", kind="MY NEW PORTFOLIO · AR / EN", stack="Next.js · GSAP · Lenis",
         frames=["folio_f0.png", "folio_f2.png", "folio_f3.png", "folio_f4.png"]),
    dict(slug="sanad", name="SANAD", kind="AI ACADEMIC ECOSYSTEM", stack="React · tRPC · Drizzle · Neon", file="sanad_tall.png", dur=18),
    dict(slug="social", name="SOCIAL INTELLIGENCE", kind="ANALYTICS DASHBOARD", stack="React 19 · Supabase · Recharts", file="social_tall.png", dur=18),
    dict(slug="rahma", name="RAHMA & NOOR", kind="ISLAMIC SADAQA JARIYA · AR", stack="React · PWA · Offline-first",
         frames=["rahma_f0.png", "rahma_f1.png", "rahma_f2.png"], hold=3.4),
    dict(slug="tasheela", name="TASHEELA", kind="ACCOUNTING & OPS PLATFORM", stack="React · tRPC · Drizzle", file="tasheela_tall.png", dur=10),
    dict(slug="madar", name="MADAR · مدار", kind="TEAM OPERATIONS PLATFORM · AR RTL", stack="Expo · Supabase · PostgreSQL RLS",
         frames=["madar_f0.png", "madar_f1.png", "madar_f2.png"], hold=3.2),
    dict(slug="saffron", name="SAFFRON HOUSE", kind="RESTAURANT PLATFORM · STORE + ADMIN + STAFF", stack="React 19 · Hono · tRPC · PostgreSQL",
         frames=["saffron_f0.png"], hold=4),
    dict(slug="nexo", name="NEXO · نِكسو", kind="3D DIGITAL-SAFETY GAME FOR KIDS", stack="TypeScript · Three.js · Vite",
         frames=["nexo_01-worlds.png", "nexo_03-phishing-message.png", "nexo_05-right-choice.png"], hold=3.2),
]

if __name__ == "__main__":
    for i, p in enumerate(PROJECTS, 1):
        svg = card(p, i, len(PROJECTS))
        with open(os.path.join(OUT, f"card-{p['slug']}.svg"), "w", encoding="utf-8") as fh:
            fh.write(svg)
        print(p["slug"], f"{len(svg)/1024:.0f} KB")
