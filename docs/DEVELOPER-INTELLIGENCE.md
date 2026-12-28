# Developer Intelligence · Alexandria ecosystem

[Interactive dashboard](https://moatazsmohamed.github.io/developer-lab/) · [Public profile](https://github.com/moatazsmohamed) · [Repository review](REPOSITORY-QUALITY.md) · [Final engineering review](FINAL-REVIEW.md)

A single public evidence layer, not another portfolio. The GitHub profile renders accessible linked SVG summaries; the independently hosted dashboard provides actual search, filter, theme, language, project dialogs, architecture selectors and a local Intl experiment. GitHub Markdown cannot run arbitrary JavaScript.

## Sources and boundaries

| Signal | Source and meaning |
| --- | --- |
| Public project catalogue | Twenty-three selected professional and coursework repository links and conceptual flows from existing public project documentation. Showcases do not contain private source. |
| Contributions | Existing GitHub GraphQL contribution calendar, grouped monthly. Count is not hours worked, commits alone or productivity; partial months remain partial. |
| Stack and language | Public package.json, limited to a curated list of known dependencies; language bytes from GitHub's public language endpoint. This is not evidence of shared infrastructure or exact LOC. |
| Deployment observation | Only fixed public URLs; unauthenticated GET, no redirect following, no cookie/token, no body storage. 2xx indicates a direct response at that time, not uptime, application correctness or security. 3xx is redirect, 401/403/429 restricted, other 4xx client error, 5xx server error. Network errors remain unknown or retain a clearly stale prior response. |
| Release / npm | Existing public engineering and signature snapshots. Manifest versions do not equal published releases; downloads are requests, not people. |
| Vercel | Production deployment records were checked in the connected workspace, separately from public HTTP observations. Private deployment URLs, identifiers, logs and credentials are deliberately not exported into this dashboard. |

The daily GitHub Actions refresh publishes only the JSON and SVG assets in this repository. The interactive dashboard requests the public JSON and ships a dated fallback. It never requests access to private accounts or runs third-party scans. When the network is unavailable it labels the fallback explicitly. The dashboard is independent of the portfolio UI.

## Architecture explorer

The interactive flows summarize publicly documented concepts, not complete infrastructure:

- [HARIS](https://github.com/moatazsmohamed/haris): ownership → public surface review → evidence → report.
- [ICPC Hub](https://github.com/moatazsmohamed/icpc-hub/blob/main/docs/architecture.md): problem → submission → judge → progress.
- [arabic-intl](https://github.com/moatazsmohamed/arabic-intl): input → locale → formatting → output.
- [LinkScope](https://github.com/moatazsmohamed/linkscope/blob/main/docs/architecture.md): save → shorten → redirect → measure.
- [Fullstack Starter](https://github.com/moatazsmohamed/fullstack-starter): interface → route → domain → data.
- [Warehouse Manager](https://github.com/moatazsmohamed/warehouse-manager-showcase): movement-based inventory; private source is not exposed.

## Engineering decision records

These are **public design interpretations**, not claims of newly implemented product behavior.

| Decision | Benefit | Trade-off and evidence |
| --- | --- | --- |
| Explicit locale formatting | Predictable Arabic output across numbering systems | Locale behavior varies; verify fixtures and packaging. [arabic-intl](https://github.com/moatazsmohamed/arabic-intl) |
| Ownership before surface review | Makes authorized review scope explicit | A surface scan cannot prove absence of vulnerabilities. [HARIS](https://github.com/moatazsmohamed/haris) |
| Movement ledger | Historical traceability and balance reconciliation | Correctness still requires transactional guarantees in the actual system. [Warehouse showcase](https://github.com/moatazsmohamed/warehouse-manager-showcase) |
| Separate build, publication and runtime evidence | A passing test is not a live deployment | Requires multiple checks and precise timestamps. [Engineering observatory](ENGINEERING-OBSERVATORY.md) |

## API and locale lab

The dashboard has a real native browser Intl number-formatting experiment and a copyable example. It does not execute unverified user code or claim to invoke the arabic-intl package. For the package itself see [library documentation](https://moatazsmohamed.github.io/arabic-intl/) and [npm](https://www.npmjs.com/package/arabic-intl). For public product API descriptions see [LinkScope API](https://github.com/moatazsmohamed/linkscope/blob/main/docs/api.md); no live account or admin request is sent.

## Brand and accessibility

Black, gold and ivory Alexandria identity; the dashboard provides Arabic/English, RTL/LTR, dark/light variants, native form controls, keyboard-visible focus, a modal dialog, narrow-screen layouts and reduced-motion CSS. The GitHub cards include light/dark variants where the renderer supports picture sources. The media kit contains twenty-three project-specific 1280 × 640 SVG designs. They are available for reuse by the owner; repository social-preview settings were not changed.

[Media kit](../assets/blueprint/intelligence/media)

## Local verification

```sh
python scripts/test_intelligence.py
python scripts/build_intelligence.py
node --test experiments/*.test.mjs
```

To render the whole profile, run `python scripts/build_blueprint.py` then `python scripts/build_lower.py`. The profile workflow validates all generated SVGs and tests the telemetry classification. Live services are observed, not penetration tested. Dependency updates are proposed by Dependabot; no updates are automatically merged by this work.


[Public project atlas — 23 repository profiles](PUBLIC-PROJECT-ATLAS.md). Private and personal repositories are not included.

## V17 / V21 observations

[Public project status and release observations](../assets/blueprint/showcase/status.md) are refreshed on the daily GitHub Actions run and profile updates. The fixed allowlist checks selected public websites and product screenshot sources; network errors and restricted responses are not misclassified as confirmed downtime. Private repositories are never queried for public display.
