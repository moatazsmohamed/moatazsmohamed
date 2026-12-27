# Engineering Observatory

[Profile](https://github.com/moatazsmohamed) · [Casebook](ENGINEERING-CASEBOOK.md) · [Live signals](../assets/blueprint/engineering/status.md) · [Engineering journal](ENGINEERING-JOURNAL.md)

This is a technical companion to my portfolio: concrete evidence from selected public projects, linked to their repositories, documentation, commits and CI. The maps below describe independent systems; they are not a claim that the projects share one runtime.

## Developer DNA

| Focus | Evidence | What to inspect |
| --- | --- | --- |
| Arabic-first product engineering | [arabic-intl](https://github.com/moatazsmohamed/arabic-intl), [NEXO](https://github.com/moatazsmohamed/nexo-game) | Locale-aware formatting, RTL, bilingual/mobile game UX. |
| Data and permissions | [SANAD showcase](https://github.com/moatazsmohamed/sanad-showcase), [Warehouse Manager showcase](https://github.com/moatazsmohamed/warehouse-manager-showcase) | Role enforcement, academic workflows and auditable stock movements. Private source remains private. |
| Security and reliability | [HARIS](https://github.com/moatazsmohamed/haris), [MOTRIX HUB](https://github.com/moatazsmohamed/motrix-hub) | Site ownership, explainable findings and operator approvals. |
| APIs and execution | [ICPC Hub](https://github.com/moatazsmohamed/icpc-hub), [Fullstack Starter](https://github.com/moatazsmohamed/fullstack-starter) | Submission handling, validation, judging, database schema, typed application setup. |
| AI-assisted workflows | [SANAD showcase](https://github.com/moatazsmohamed/sanad-showcase), [MOTRIX HUB](https://github.com/moatazsmohamed/motrix-hub) | Assisted learning and suggestions that remain under human control. |

The categories are qualitative and evidence-based, not proficiency percentages.

## Architecture map

### HARIS — authorized, explainable security reports

```mermaid
flowchart LR
  U[Site owner] --> V[Verify ownership]
  V --> S[Public-surface scanner]
  S --> R[Rule catalogue]
  R --> A[Arabic evidence and fixes]
```

A verified owner receives a report backed by observable evidence. HARIS is a surface scanner, not a penetration test.

[Repository](https://github.com/moatazsmohamed/haris) · [Rule catalogue](https://github.com/moatazsmohamed/haris/blob/main/lib/scanner/rules.ts) · [Case study](ENGINEERING-CASEBOOK.md#haris)

### ICPC Hub — separate submission handling and judging

```mermaid
flowchart LR
  A[React problem editor] --> B[Express API]
  B --> C[Validate and record pending submission]
  C --> D[Judge workflow]
  D --> E[(Supabase/PostgreSQL)]
  E --> F[Progress and standings]
```

The server determines the result; the browser does not send its own verdict. The project documents different judge deployment options.

[Architecture documentation](https://github.com/moatazsmohamed/icpc-hub/blob/main/docs/architecture.md) · [Submission route](https://github.com/moatazsmohamed/icpc-hub/blob/main/server/src/routes/submissions.js)

### SANAD — shared academic workflows with role boundaries

```mermaid
flowchart LR
  U[Students and faculty] --> A[Academic interface]
  A --> P[Server role and permission checks]
  P --> L[Library and review]
  P --> T[Project teams]
  P --> I[AI-assisted learning]
```

Based on the public showcase; this deliberately does not expose private source or infrastructure.

[Public showcase](https://github.com/moatazsmohamed/sanad-showcase) · [Case study](ENGINEERING-CASEBOOK.md#sanad)

### MOTRIX HUB — project visibility with human approval

```mermaid
flowchart LR
  S[GitHub Vercel Cloudflare] --> I[Project inventory]
  I --> H[Health and deployments]
  I --> A[Assistant proposes action]
  A --> P[Human approval]
```

Internal operations center, not a public sign-up product. The map focuses on the documented separation between observability and deliberate action.

[Public repository](https://github.com/moatazsmohamed/motrix-hub) · [Case study](ENGINEERING-CASEBOOK.md#motrix-hub)

## Engineering timeline

Selected dated repository commits (not claimed project launch dates). Dates are calendar dates in the source history; the timeline is selective, not a complete activity history.

| Date | Milestone | Source |
| --- | --- | --- |
| 26 Nov 2026 | MOTRIX HUB operations center and assistant | [Commit](https://github.com/moatazsmohamed/motrix-hub/commit/f2d34de94c3208ceb5b6279f06698cead9f8faba) |
| 1 Dec 2026 | NEXO offline mobile PWA | [Commit](https://github.com/moatazsmohamed/nexo-game/commit/8936c50e9b057ddab14abb7b86ed47a654ff9441) |
| 8 Dec 2026 | ICPC Hub judge unavailable handling | [Commit](https://github.com/moatazsmohamed/icpc-hub/commit/29a06399726a991f254e9d9b6a7aece10bed75f1) |
| 17 Dec 2026 | arabic-intl 0.3.0 change set, including ranges and faster hot paths | [Commit](https://github.com/moatazsmohamed/arabic-intl/commit/adeb1d82b2842ef4cb512fadb37bfcafc6f40a7e) |
| 18 Dec 2026 | HARIS connects screens to ownership verification | [Commit](https://github.com/moatazsmohamed/haris/commit/fd6b2e4eac03abac0ef9541409c1cf8bda8ebec6) |
| 20 Dec 2026 | GiftLink full-stack capstone and separate sentiment service | [Commit](https://github.com/moatazsmohamed/giftlink/commit/1106b54ebfedc90d9ea9c35365d7e6c792bda287) |
| 27 Dec 2026 | Reproducible CI, package QA, RTL checks and assistant evaluations | [HARIS](https://github.com/moatazsmohamed/haris/commit/5d7d3174d8b195bf388deb4f012eb2d630bf17af) · [arabic-intl](https://github.com/moatazsmohamed/arabic-intl/commit/ba202c288b2a70e1188f600338c1f025d81f383d) · [MOTRIX](https://github.com/moatazsmohamed/motrix-hub/commit/56e3584ab95e7876f606b7b93ea3e6c0c74bf4aa) |

## Live signals and methodology

- [Quality dashboard](../assets/blueprint/engineering/status.md#quality-dashboard): public GitHub Actions results tied to each selected repository's exact default-branch head and push event.
- [Release radar](../assets/blueprint/engineering/status.md#release-radar): latest stable GitHub release, if verified. Package manifest versions are shown separately from published releases.
- [Activity and achievements](../assets/blueprint/engineering/status.md#activity-and-achievements): real contribution-calendar figures, with links to native GitHub achievements and history.
- [Engineering telemetry generator](../scripts/refresh_engineering.py): daily public metadata collection; safe unknown/stale values for failed lookups.
- [Rendering source](../scripts/build_engineering.py): standard-library Python, accessible SVG titles, native profile links and generated readable Markdown.

The profile's daily snapshot is not a live streaming monitor. A passing run does not certify the entire application as secure or bug-free.

[Back to profile](https://github.com/moatazsmohamed)
