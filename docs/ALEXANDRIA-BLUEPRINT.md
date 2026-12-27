# Alexandria Blueprint — interactive README

The README now uses native GitHub Markdown and HTML: actual text, headings, anchors, public links, expandable `details` controls, and copyable code. The graphics are vector illustrations, not flattened screenshots of controls. GitHub controls the native table layout, link colors, hover treatment and theme; arbitrary JavaScript, CSS and custom web-app buttons are not supported inside a profile README.

## Interactive elements

- The navigation jumps to section headings.
- Featured project titles and the case-study cards link to accessible repositories or public showcase assets.
- Every featured project and case study has an expandable description.
- Each engineering stage opens independently.
- Tech-stack links open the relevant technology sites; learning cards open provider sites (not proof of credentials).
- Open-source examples are real selectable Markdown code blocks; the package playground is external.
- Contact is one native link per destination: portfolio, LinkedIn, GitHub, and mailto.

## Motion and data

The hero, terminal, telemetry and real contribution snake still use the original generated SMIL SVG. The animated terminal and the telemetry panel are split into separate viewports; the contribution grid is cropped to its own viewport. The small gold icons and product schematics are vector-only illustrations.

`scripts/build_interactive.py` generates the small SVG components after the ordinary blueprint refresh. It preserves the source SMIL animations, and validates the SVG XML.

The existing daily GitHub Actions workflow refreshes the contribution data and all displayed SVGs through the build_lower.py entry point. No third-party stats service, Javascript, or secret token is embedded in the README.

```sh
python scripts/build_blueprint.py
python scripts/build_lower.py
python scripts/build_interactive.py
```

Previous reference WebP crops, scripts and vector graphics remain in the repository. The new native layout is deliberately not pixel-identical to the raster mockup: GitHub's own theme provides the actual interactive text and links.
