# MM / Pharos — personal identity

<p align="center"><img src="../assets/blueprint/v3/brand-mark.svg" width="160" alt="MM Pharos signature"></p>
<p align="center"><img src="../assets/blueprint/v3/brand-lockup.svg" width="760" alt="Moataz Mohamed signature lockup"></p>

The original geometric monogram combines two **M** forms (Moataz Mohamed) and a central beacon. The beacon references the Pharos lighthouse of Alexandria; the double M is the personal signature. Warm gold on graphite connects the mark to the Alexandria Blueprint profile without copying a third-party mark.

## Identity system

- Gold — `#F4C94E` (beacon, links, active elements).
- Graphite — `#0E1215` (canvas).
- Panel — `#12171C` (product surfaces).
- Ivory — `#F5F0DE` (primary typography).
- Soft stone — `#B5B2A6` (secondary text).

[Square vector mark](../assets/blueprint/v3/brand-mark.svg) · [Horizontal vector lockup](../assets/blueprint/v3/brand-lockup.svg) · [Animated profile hero](../assets/blueprint/hero.svg)

The profile uses standard GitHub links and disclosures. SVG artwork supplies the identity and decorative animation, not embedded JavaScript. GitHub's own profile navigation and contact links remain native.

[Back to profile](https://github.com/moatazsmohamed)

## Shared identity package (V22)

[Machine-readable brand tokens](BRAND-TOKENS.json) provide a single palette, typography, compact navigation dimensions, motion guidance and Cairo clock convention. The following CSS variables are a portable equivalent for the personal portfolio and related personal domains; individual product brands remain independent.

```css
:root {
  --brand-gold: #F4C94E;
  --brand-canvas: #0E1215;
  --brand-panel: #12171C;
  --brand-text: #F5F0DE;
  --brand-muted: #B5B2A6;
  --brand-border: #3B3E40;
}
@media (prefers-reduced-motion: reduce) {
  .decorative-motion { animation: none; }
}
```

Use the original MM/Pharos mark for personal identity; do not recolor or override separate product identities. These tokens are published in the profile repository for reuse. External sites must explicitly adopt them; this file does not imply they have already migrated.
