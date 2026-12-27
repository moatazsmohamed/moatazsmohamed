# Engineering journal

These technical notes review documented project decisions and code. They are a starting point for ongoing writing, not claimed firsthand experiences or new performance audits. Each note links to the original evidence.

## Trust boundaries

**HARIS and ICPC Hub**

Two different products share a concern: the user interface should not be the authority for a decision that needs a trusted server.

HARIS requires proof of site ownership before a public-surface scan. Its rule catalogue centralizes issue codes, scores, severity, explanation and remediation. The design makes the result understandable to an Arabic-speaking owner without presenting a surface assessment as a penetration test.

ICPC Hub handles user-submitted code. Its submission route documents authentication, rate limits, validation and a pending record before the judge workflow returns a result. The client cannot establish its own verdict. The repository also distinguishes judge availability from an incorrect answer.

**Tradeoff:** ownership verification and queued judging introduce additional steps and failure states. Clear error handling and evidence are more useful than a faster but untrustworthy workflow.

**Evidence:** [HARIS ownership integration](https://github.com/moatazsmohamed/haris/commit/fd6b2e4eac03abac0ef9541409c1cf8bda8ebec6) · [HARIS scanner rules](https://github.com/moatazsmohamed/haris/blob/main/lib/scanner/rules.ts) · [ICPC submission route](https://github.com/moatazsmohamed/icpc-hub/blob/main/server/src/routes/submissions.js) · [Judge outage handling](https://github.com/moatazsmohamed/icpc-hub/commit/29a06399726a991f254e9d9b6a7aece10bed75f1).

## Data contracts

**SANAD and Warehouse Manager**

SANAD's public showcase describes an academic application with multiple roles and server-enforced permissions. A student, supervisor or administrator needs a distinct path through shared academic data. The design makes approval and authorization part of the domain instead of only hiding controls in the UI.

The Warehouse Manager showcase documents a different domain with a similarly explicit rule: a stock balance is not edited by hand. A stock count captures the original balance, the observed quantity and a manager's approval; an adjustment movement explains the new balance. The public walkthrough uses demonstration data.

**Tradeoff:** explicit role checks and auditable movements need more domain modeling than a simple edit form. They preserve explanations for later review. This is a review of public showcases, not a disclosure of private implementation.

**Evidence:** [SANAD showcase](https://github.com/moatazsmohamed/sanad-showcase) · [Warehouse Manager stock count walkthrough](https://github.com/moatazsmohamed/warehouse-manager-showcase).

## Reliable delivery

**arabic-intl, HARIS and MOTRIX HUB**

The public arabic-intl package uses the platform Intl API and ships typed ESM and CommonJS output with zero runtime dependencies. Its recent package-quality change set adds packed-package checks, RTL lint regression checks and reproducible benchmarks. Testing a packed artifact catches packaging issues that only testing source modules may miss.

HARIS's recent CI changes document reproducible checks and local smoke testing, while MOTRIX HUB's recent changes cover CI, assistant evaluations and privacy-safe operational telemetry. MOTRIX's public README also describes human approval for proposed state-changing actions.

**Tradeoff:** release checks and evaluation gates take time. They are most valuable when narrowly targeted at known failure modes. A green CI badge is evidence of a run, not an unlimited claim about quality. The live dashboard links directly to actual workflow results.

**Evidence:** [arabic-intl package-quality change set](https://github.com/moatazsmohamed/arabic-intl/commit/ba202c288b2a70e1188f600338c1f025d81f383d) · [HARIS CI change set](https://github.com/moatazsmohamed/haris/commit/5d7d3174d8b195bf388deb4f012eb2d630bf17af) · [MOTRIX evaluations change set](https://github.com/moatazsmohamed/motrix-hub/commit/56e3584ab95e7876f606b7b93ea3e6c0c74bf4aa) · [Live engineering signals](../assets/blueprint/engineering/status.md).

---

[Architecture and timeline](ENGINEERING-OBSERVATORY.md) · [Full project casebook](ENGINEERING-CASEBOOK.md) · [Back to profile](https://github.com/moatazsmohamed)
