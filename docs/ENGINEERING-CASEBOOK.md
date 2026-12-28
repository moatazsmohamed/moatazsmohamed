<p align="center"><img src="../assets/blueprint/v3/brand-lockup.svg" width="760" alt="Moataz Mohamed — personal identity"></p>

# Engineering casebook

Arabic-first software, real product workflows and documented implementation decisions. This selection is based on the public repositories and their documentation, reviewed on 27 December 2026. Project documentation reports the implemented scope; it is not a new performance or security audit.

[Back to my profile](https://github.com/moatazsmohamed) · [Project atlas](#project-atlas) · [Developer tools](#arabic-intl)

## BATU Talent Hub

**Arabic-first student skills and opportunity marketplace · independent academic project**

- **Problem:** student skills, peer services, quick work and opportunities can be scattered across different university groups.
- **Solution:** the public interface offers talent discovery, services, jobs, projects, community, quick gigs and auctions. The public homepage describes a four-step workflow: register with a university email, publish or browse, send a request, deliver and rate.
- **Product decision:** make Arabic discovery and student-oriented workflows central. The project is independent and does not claim official university endorsement.
- **Evidence and limits:** the public landing page was inspected on 28 December 2026. The screenshot is real; no usage, conversion, production performance or private system implementation is inferred from it.

<p align="center"><a href="https://batu-hub.vercel.app/"><img src="../assets/blueprint/showcase/batu-public.jpg" width="760" alt="Actual BATU Talent Hub public home page"></a></p>

[Public site](https://batu-hub.vercel.app/) · [Product screens](PROJECT-SCREENS.md#batu-talent-hub). Source remains private.

## MOTRIX HUB

**Digital operations center · internal single-operator application**

Maintaining multiple projects across hosting and code platforms creates a fragmented view of deployments, website health, incidents and activity. MOTRIX HUB brings these surfaces into one operations dashboard.

- **Product:** live wall, website health history, deployments, activity, analytics and an assistant that proposes actions for human approval.
- **Engineering:** Next.js App Router, TypeScript and Supabase; scheduled integration with GitHub, Vercel and Cloudflare APIs. The public README documents restricted sign-in, two-factor authentication and encrypted secrets.
- **Design decision:** keep the operator in control; the assistant may propose changes, but approval is separate from the proposed action. The app is an internal tool, not a public service accepting sign-ups.

```mermaid
flowchart LR
  A[Connected platforms] --> B[Unified project inventory]
  B --> C[Health and deployments]
  B --> D[Assistant proposes action]
  D --> E[Human approval]
```

[Public repository and technical notes](https://github.com/moatazsmohamed/motrix-hub)

## HARIS

**Arabic-first website security surface scanner**

A small site owner needs to understand security findings without reading hundreds of lines of technical English. HARIS turns public-surface checks into an Arabic explanation, a score, measured evidence and specific repair steps.

- **Workflow:** add a site, verify ownership, analyze the public surface, review the report.
- **Engineering:** the repository documents five categories of checks, rule-based severity and score handling, with Next.js, TypeScript and PostgreSQL.
- **Design decision:** site ownership is required; the project is a surface scanner, not a penetration test. The scanner rule catalogue keeps explanations and remediation steps in one place.

<p align="center"><a href="https://github.com/moatazsmohamed/haris/blob/main/docs/screenshots/report.png"><img src="https://raw.githubusercontent.com/moatazsmohamed/haris/main/docs/screenshots/report.png" width="760" alt="Actual HARIS Arabic security report screenshot"></a></p>

[Source](https://github.com/moatazsmohamed/haris) · [Scanner rule catalogue](https://github.com/moatazsmohamed/haris/blob/main/lib/scanner/rules.ts) · [Product screenshots](https://github.com/moatazsmohamed/haris/tree/main/docs/screenshots)

## ICPC Hub

**An Arabic-first competitive programming platform**

Training often happens across unrelated problem banks, spreadsheets and chat messages. ICPC Hub ties practice, team analysis and contests to the same submission records.

- **Product:** bilingual problem statements, a code editor, staged hints, grading, a coach dashboard and live contest standings.
- **Engineering:** React and Vite UI, Express API, Supabase/PostgreSQL and a separate judging workflow. Submission validation precedes the creation of a pending record; the verdict is derived by the server rather than supplied by the browser.
- **Design decision:** one submission feeds the learner's progress, coach analytics and contest results. The published project documents a sandboxed judge architecture and deployment-specific judging choices.

<p align="center"><a href="https://icpc-hub.vercel.app"><img src="https://raw.githubusercontent.com/moatazsmohamed/icpc-hub/main/docs/screenshots/03-solve.png" width="760" alt="Actual ICPC Hub problem solving interface"></a></p>

[Live platform](https://icpc-hub.vercel.app) · [Source](https://github.com/moatazsmohamed/icpc-hub) · [Architecture documentation](https://github.com/moatazsmohamed/icpc-hub/blob/main/docs/architecture.md) · [Submission route](https://github.com/moatazsmohamed/icpc-hub/blob/main/server/src/routes/submissions.js)

## SANAD

**An AI-powered academic platform for Egyptian universities**

Students, faculty, project supervisors and university administrators need a shared workflow rather than disconnected tools.

- **Product:** academic library with review, student communities, project teams and milestones, AI-assisted PDF learning, quiz generation, defence practice and administration.
- **Engineering:** the public showcase documents server-enforced permissions, seven roles, 16 permissions, 62 database tables and 203 automated tests. These figures are reported by the project's showcase, rather than independently rerun for this profile.
- **Design decision:** model university roles and approvals explicitly; connect project progress and academic content to the same platform. The public showcase keeps source code private.

<p align="center"><a href="https://github.com/moatazsmohamed/sanad-showcase"><img src="https://raw.githubusercontent.com/moatazsmohamed/sanad-showcase/main/02-features.jpg" width="760" alt="Actual SANAD feature overview"></a></p>

[Public showcase](https://github.com/moatazsmohamed/sanad-showcase) · [Live website](https://sanad-academic.vercel.app)

## Project atlas

[Actual public product screens](PROJECT-SCREENS.md) · [Public status and release observations](../assets/blueprint/showcase/status.md)

More projects across team operations, business workflows, education, games and developer infrastructure.

- [Madar, Saffron House and Social Intelligence](PROJECT-SHOWCASES.md) — existing public showcase summaries; private source is not exposed.
- [NEXO](#nexo) — 3D digital safety game.
- [Warehouse Manager](#warehouse-manager) — auditable inventory workflow.
- [arabic-intl](#arabic-intl) — Arabic-first localization library.
- [Fullstack Starter](#fullstack-starter) — reusable application foundation.
- [Portfolio](#portfolio) — bilingual personal site.
- [GiftLink](#giftlink) — IBM learning capstone.

## NEXO

**Teaching digital safety through play**

A 3D learning game in Egyptian Arabic for children aged 7–15. Players learn to recognize suspicious messages, protect passwords and seek help from a trusted adult through decisions and feedback.

The source uses Three.js, TypeScript, Vite and Rapier physics, with mobile controls, bilingual text, a quality governor, save progress and a PWA/offline path. The public showcase follows a real in-game lesson with example data.

<p align="center"><a href="https://github.com/moatazsmohamed/nexo-showcase"><img src="https://raw.githubusercontent.com/moatazsmohamed/nexo-showcase/main/assets/02-bay-of-messages.jpg" width="760" alt="Actual NEXO Bay of Messages island gameplay"></a></p>

[Game source](https://github.com/moatazsmohamed/nexo-game) · [Game walkthrough](https://github.com/moatazsmohamed/nexo-showcase) · [Application entry point](https://github.com/moatazsmohamed/nexo-game/blob/main/src/main.ts)

## Warehouse Manager

**Stock movement instead of directly editing balances**

An Arabic RTL sportswear warehouse system described in its public showcase. A count session captures the system quantity, records the counted quantity, goes through manager approval, then writes an adjustment movement explaining the new quantity.

The design places history and traceability at the centre of inventory operations. The showcase documents React, TypeScript, tRPC and PostgreSQL, using demo data rather than customer records.

<p align="center"><a href="https://github.com/moatazsmohamed/warehouse-manager-showcase"><img src="https://raw.githubusercontent.com/moatazsmohamed/warehouse-manager-showcase/main/assets/stock-count-step-4.png" width="760" alt="Actual stock count adjustment demo screenshot"></a></p>

[Public showcase and full count walkthrough](https://github.com/moatazsmohamed/warehouse-manager-showcase)

## arabic-intl

**A small library for difficult localization details**

Arabic interfaces need consistent digits, date-only handling, plural forms, numbers in words, Hijri dates, collation and bidirectional text. This library brings those concerns together using the platform Intl API.

The source exposes strongly typed modules, has no runtime dependencies, and provides ESM and CommonJS builds. The public repository explains how the library was extracted from Madar and Social Intelligence.

```ts
import { createFormatter, numberToArabicWords } from "arabic-intl";

const f = createFormatter({ timeZone: "Africa/Cairo" });
f.number(1234.5);
f.currency(1500);
numberToArabicWords(11000);
```

[Try the live playground](https://moatazsmohamed.github.io/arabic-intl/) · [npm](https://www.npmjs.com/package/arabic-intl) · [Source exports](https://github.com/moatazsmohamed/arabic-intl/blob/main/src/index.ts) · [CI](https://github.com/moatazsmohamed/arabic-intl/actions)

## Fullstack Starter

**A reusable Arabic-first full-stack foundation**

A template for building Next.js App Router applications without repeating the same project setup. The public template includes TypeScript, Tailwind CSS v4, PostgreSQL with Prisma, a protected administration area, unit tests and a CI smoke test. The schema models products and resources, with separate administration session and login-window records.

[Use the template](https://github.com/moatazsmohamed/fullstack-starter) · [Database schema](https://github.com/moatazsmohamed/fullstack-starter/blob/main/prisma/schema.prisma)

## Portfolio

**A bilingual developer portfolio with content management**

The v4 repository documents Arabic/English layouts, project and certificate management, uploaded media, a contact form and an administration panel. Built with Next.js, Prisma and PostgreSQL.

[Personal website](https://mo3taz.me) · [Portfolio v4 repository](https://github.com/moatazsmohamed/moataz-portfolio-v4) · [Earlier portfolio](https://github.com/moatazsmohamed/portfolio)

## GiftLink

**IBM full-stack capstone learning project**

A gift-sharing application using a React SPA, an Express API, MongoDB and a separate sentiment service. The codebase illustrates application boundaries, search and filtering, account/profile handling, and service integration. This is a course capstone rather than a claimed independent commercial product.

[GiftLink source](https://github.com/moatazsmohamed/giftlink) · [Related microservices price comparison project](https://github.com/moatazsmohamed/product-price-comparison)

---

[Back to the GitHub profile](https://github.com/moatazsmohamed) · [All public repositories](https://github.com/moatazsmohamed?tab=repositories) · [Contact](mailto:moataz@mo3taz.me)
