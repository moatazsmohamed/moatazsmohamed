"""Original MM / Pharos signature, shared by the profile assets."""
GOLD = "#F4C94E"
IVORY = "#F5F0DE"

def monogram(x=0,y=0,s=1,animated=False):
    # Two interlocking M strokes; the central upward point is the beacon.
    # Clear negative space keeps the symbol legible at avatar size.
    core = f'<path d="M3 55 L3 13 L12 13 L28 35 L44 13 L53 13 L53 55 L41 55 L41 32 L28 49 L15 32 L15 55 Z" fill="{GOLD}"/>'
    core += f'<path d="M58 55 L58 13 L67 13 L83 35 L99 13 L108 13 L108 55 L96 55 L96 32 L83 49 L70 32 L70 55 Z" fill="{GOLD}"/>'
    core += f'<path d="M49 9 L55.5 2 L62 9 L55.5 16 Z" fill="{IVORY}"/>'
    if animated:
        core += f'<path d="M55.5 2 L55.5 -5 M47 3 L43 0 M64 3 L68 0" stroke="{GOLD}" stroke-width="1.4" stroke-linecap="round"><animate attributeName="opacity" values=".25;1;.25" dur="4s" repeatCount="indefinite"/></path>'
    return f'<g transform="translate({x} {y}) scale({s})">{core}</g>'
