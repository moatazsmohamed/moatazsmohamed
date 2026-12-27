# Alexandria Signature Lab

[Back to profile](https://github.com/moatazsmohamed) · [Public signals](../assets/blueprint/signature/status.md) · [Repository guide](REPOSITORY-QUALITY.md)

## Project network

The extraction of **arabic-intl** from Madar and Social Intelligence is documented in the [library](https://github.com/moatazsmohamed/arabic-intl) and [casebook](ENGINEERING-CASEBOOK.md#arabic-intl). HARIS, LinkScope and Fullstack Starter share TypeScript engineering themes; the diagram does not mean they share services or databases.

**Explore LinkScope:** [Repository](https://github.com/moatazsmohamed/linkscope) · [Architecture](https://github.com/moatazsmohamed/linkscope/blob/main/docs/architecture.md) · [API docs](https://github.com/moatazsmohamed/linkscope/blob/main/docs/api.md). This is publicly viewable work with existing rights retained.

## Engineering blueprints

Conceptual diagrams, based on public documentation; not deployment topology, private configuration, or proof of production security.

| Project | Design flow | Public evidence |
| --- | --- | --- |
| HARIS | Ownership → surface assessment → understandable report | [Public project](https://github.com/moatazsmohamed/haris) |
| LinkScope | Save a link → shorten → measure | [Public architecture](https://github.com/moatazsmohamed/linkscope/blob/main/docs/architecture.md) |
| arabic-intl | Typed input → locale formatter → Arabic-friendly output | [Package documentation](https://moatazsmohamed.github.io/arabic-intl/) |
| Warehouse | Record movement → reconcile balance | [Public showcase](https://github.com/moatazsmohamed/warehouse-manager-showcase) |

```mermaid
flowchart LR
  A[Typed input] --> B[Locale options]
  B --> C[Formatting]
  C --> D[Localized output]
```

```mermaid
flowchart LR
  A[Receipt] --> B[Movement ledger]
  C[Issue or return] --> B
  B --> D[Reconciled balance]
```

## Project evolution

- [ICPC Hub v0.6.1](https://github.com/moatazsmohamed/icpc-hub/releases/tag/v0.6.1) — 15 December 2026.
- [arabic-intl v0.3.0](https://github.com/moatazsmohamed/arabic-intl/releases/tag/v0.3.0) — 17 December 2026.
- Signature Lab — 27 December 2026: project network, public telemetry, local examples and repository documentation review.

See [engineering timeline](ENGINEERING-OBSERVATORY.md#engineering-timeline) for earlier commit evidence and [release radar](../assets/blueprint/engineering/status.md#release-radar) for current observed versions. A manifest does not prove a release was published.

## Technical experiments

Run locally with Node.js 20+; no dependencies or credentials:

```sh
node --test experiments/*.test.mjs
```

- [Arabic localization](../experiments/arabic-localization.mjs): explicit currency/numbering system and Cairo timezone; uses standard Intl, not the arabic-intl package.
- [Stock ledger](../experiments/stock-ledger.mjs): immutable single-SKU movements, duplicate detection and nonnegative inventory.
- [Tests](../experiments/signature.test.mjs): four local examples. These are educational prototypes, not code copied from private products or evidence of their production behavior.

## Collaboration center

Start with existing maintainer guidance, not unsolicited changes to internal applications.

| Repository | Where to start |
| --- | --- |
| arabic-intl | [Contribution guide](https://github.com/moatazsmohamed/arabic-intl/blob/main/CONTRIBUTING.md) · [npm](https://www.npmjs.com/package/arabic-intl) |
| Fullstack Starter | [Contribution guide](https://github.com/moatazsmohamed/fullstack-starter/blob/main/CONTRIBUTING.md) |
| HARIS | [Contribution guide](https://github.com/moatazsmohamed/haris/blob/main/CONTRIBUTING.md) · [Security](https://github.com/moatazsmohamed/haris/blob/main/SECURITY.md) |
| ICPC Hub | [Contribution guide](https://github.com/moatazsmohamed/icpc-hub/blob/main/CONTRIBUTING.md) · [Security](https://github.com/moatazsmohamed/icpc-hub/blob/main/SECURITY.md) |

For vulnerabilities, use the repository's private reporting channel if available. Permission to contribute does not grant permission to test third-party systems.
