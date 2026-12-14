<div align="center">

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-banner-light.svg">
  <img src="assets/hero-banner.svg" width="100%" alt="Moataz Mohamed — full-stack developer, Arabic-first web products, Alexandria, Egypt">
</picture>

<br/>

<a href="https://moataz.is-a.dev/"><img src="assets/terminal-portrait.svg" width="940" alt="Animated terminal that paints Moataz Mohamed's portrait from real-colour dots, then prints a neofetch-style profile readout"/></a>

</div>

<img src="assets/divider.svg" width="100%"/>

**Full-stack developer** building Arabic-first web products from database to deployment. 70+ published projects. IT student at Borg El Arab Technological University, Alexandria, expected 2028.

<div dir="rtl" align="right">

<a href="https://moataz.is-a.dev/"><img src="assets/terminal-portrait.svg" width="940" alt="Animated terminal that paints Moataz Mohamed's portrait from 1,692 real-colour dots, then prints a neofetch-style profile readout"/></a>

<sub>⚡ The terminal above is a <b>live animation</b>, not a screenshot — <a href="scripts/make_terminal_portrait.py">make_terminal_portrait.py</a> slices my photo into a 48×48 grid, quantises it to 14 colours and repaints it band by band: <b>1,692 dots</b>, then the readout types itself. Pure SVG with SMIL motion inside GitHub markdown — no JavaScript, no CSS keyframes and no third-party service.</sub>

</div>

<p align="center">
I build Arabic-first interfaces — React and Next.js on the front, Supabase and PostgreSQL underneath, and a stubborn attention to how a page reads once the text starts running right-to-left. Selected products are live right now: an academic ecosystem for my own university, an analytics workspace, a sadaqa jariya site, an accounting platform — and my portfolio. Most nights I'm either shipping the next one or rebuilding a layout until both directions feel native.
</p>

<img src="assets/divider.svg" width="100%"/>

<h2 align="center">🧬 Interface Engine</h2>

<div align="center">

The terminal above <i>is</i> the engine's output. The raw artifacts — one photo turned into a dot-matrix portrait — live behind these buttons:

[![Live_Portfolio](https://img.shields.io/badge/%E2%96%B6_LIVE_PORTFOLIO-moataz.is--a.dev-ffff23?style=for-the-badge&labelColor=0A0A0A)](https://moataz.is-a.dev/)
[![SVG_Source](https://img.shields.io/badge/SVG_SOURCE-1,692_dots-ffff8a?style=for-the-badge&labelColor=0A0A0A)](assets/terminal-portrait.svg)
[![Generator](https://img.shields.io/badge/GENERATOR-make_terminal_portrait.py-0A0A0A?style=for-the-badge&labelColor=0A0A0A&logo=python&logoColor=ffff23)](scripts/make_terminal_portrait.py)
[![Telemetry](https://img.shields.io/badge/TELEMETRY-make_telemetry.py-0A0A0A?style=for-the-badge&labelColor=0A0A0A&logo=gnubash&logoColor=ffff23)](scripts/make_telemetry.py)

<sub><b>pipeline:</b> photo → 14-colour palette quantisation → 48×48 dot grid → luminance cut → 12 staggered bands → <b>1,692 dots</b> → SVG + SMIL timeline · <b>zero manual drawing</b> — every dot, every panel below, is computed by <a href="scripts/make_terminal_portrait.py">make_terminal_portrait.py</a> and <a href="scripts/make_telemetry.py">make_telemetry.py</a>, then refreshed daily by GitHub Actions.</sub>

</div>

<img src="assets/divider.svg" width="100%"/>

## Projects

**Real public projects, captured from the live sites.** Each card opens the running product — Arabic-first, in production.

<div dir="rtl" align="right">

مشاريع منشورة فعلاً، الصور مأخوذة من مواقعها الحيّة. كل كارت بيوصل للمشروع شغّال.

</div>

<table>
  <tr>
    <td width="100%" valign="top" colspan="3" align="center">
      <p><b>Moataz Folio</b><br/><sub>personal portfolio</sub></p>
      <a href="https://moataz.is-a.dev/"><img src="./assets/projects/card-folio.svg" alt="Project card: the Moataz Folio portfolio homepage" width="100%" loading="lazy" /></a>
      <p>My personal portfolio: work, services and the stories behind each build. <a href="https://moataz.is-a.dev/">Live: moataz.is-a.dev</a></p>
      <p dir="rtl" align="right">البورتفوليو الشخصي الجديد لعرض أعمالي وخدماتي وقصص كل مشروع.</p>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <p><b>Madar</b><br/><sub>multi-tenant team-operations platform · <code>Expo</code> <code>React Native</code> <code>TypeScript</code> <code>Supabase</code></sub></p>
      <a href="https://madar-m.vercel.app/"><img src="./assets/projects/card-madar.svg" alt="Project card: Madar, an Arabic RTL team-operations platform" width="100%" loading="lazy" /></a>
      <p>Built a web app and a mobile app from one Expo codebase, fully Arabic RTL, with five roles, departments, daily tasks with a server-side timer, review workflow and monthly reports. Enforced access rules in PostgreSQL (row-level security, triggers), so web, mobile and API clients get the same guarantees. <a href="https://madar-m.vercel.app/">Live: madar-m.vercel.app</a></p>
      <p dir="rtl" align="right">بنيت تطبيق ويب وتطبيق موبايل من كود Expo واحد بواجهة عربية RTL كاملة، بخمس أدوار وأقسام ومهام يومية بمؤقت على الخادم وسير مراجعة وتقارير شهرية. قواعد الوصول متطبقة داخل PostgreSQL نفسها.</p>
    </td>
    <td width="33%" valign="top">
      <p><b>Saffron House</b><br/><sub>restaurant platform · <code>React 19</code> <code>TypeScript</code> <code>Hono</code> <code>tRPC</code> <code>PostgreSQL</code> <code>Drizzle</code></sub></p>
      <a href="https://saffron-house-beige.vercel.app/"><img src="./assets/projects/card-saffron.svg" alt="Project card: Saffron House restaurant platform" width="100%" loading="lazy" /></a>
      <p>Built a customer store, a 13-page admin dashboard, plus kitchen, cashier and delivery screens on one 40-table PostgreSQL schema. Enforced six roles on the server for every procedure and validated prices and stock server-side. <a href="https://saffron-house-beige.vercel.app/">Live: saffron-house-beige.vercel.app</a></p>
      <p dir="rtl" align="right">بنيت متجر للعملاء ولوحة إدارة من 13 صفحة وشاشات للمطبخ والكاشير والتوصيل على قاعدة بيانات من 40 جدول. الأدوار الستة متفحصة على الخادم في كل إجراء، والأسعار والمخزون بتتراجع على الخادم.</p>
    </td>
    <td width="33%" valign="top">
      <p><b>Sanad</b><br/><sub>academic platform for university students · <code>React 19</code> <code>Hono</code> <code>tRPC</code> <code>Drizzle</code> <code>PostgreSQL</code></sub></p>
      <a href="https://sanad-academic.vercel.app/"><img src="./assets/projects/card-sanad.svg" alt="Project card: Sanad academic platform" width="100%" loading="lazy" /></a>
      <p>Built a platform with 62 tables, a 12-page admin panel, 16 permissions across 7 roles and a Telegram bot; seeded 107 Egyptian universities and 785 faculties; wrote 203 automated tests. Fixed security issues in its own code (password-reset token leak) and added login rate limiting. <a href="https://sanad-academic.vercel.app/">Live: sanad-academic.vercel.app</a> · <a href="https://github.com/moatazsmohamed/sanad-showcase">Showcase</a></p>
      <p dir="rtl" align="right">منصة من 62 جدول ولوحة إدارة من 12 صفحة و16 صلاحية على 7 أدوار وبوت تلجرام، مع 107 جامعة مصرية و785 كلية و203 اختبار آلي.</p>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <p><b>Social Intelligence</b><br/><sub>social media intelligence platform · <code>React</code> <code>TypeScript</code> <code>Supabase</code></sub></p>
      <a href="https://social-intelligence-gilt.vercel.app/"><img src="./assets/projects/card-social.svg" alt="Project card: Social Intelligence analytics platform" width="100%" loading="lazy" /></a>
      <p>Built 54 database migrations and 8 Supabase edge functions (AI, checkout and webhook, notifications, reports) and integrated online payments. <a href="https://social-intelligence-gilt.vercel.app/">Live: social-intelligence-gilt.vercel.app</a></p>
      <p dir="rtl" align="right">54 ترحيل لقاعدة البيانات و8 دوال Supabase (ذكاء اصطناعي، دفع وwebhook، إشعارات، تقارير) مع ربط الدفع الإلكتروني.</p>
    </td>
    <td width="33%" valign="top">
      <p><b>NEXO</b><br/><sub>3D digital-safety game for kids · <code>TypeScript</code> <code>Three.js</code> <code>Vite</code> <code>Vitest</code></sub></p>
      <a href="https://nexo-game-eight.vercel.app/"><img src="./assets/projects/card-nexo.svg" alt="Project card: NEXO digital-safety game" width="100%" loading="lazy" /></a>
      <p>Built and published a finished Arabic-first game with an English toggle: five worlds and nine islands, twelve companion owls, per-world music, adaptive quality for weak phones, keyboard and screen-reader accessibility, and a teacher's guide. <a href="https://nexo-game-eight.vercel.app/">Live: nexo-game-eight.vercel.app</a> · <a href="https://github.com/moatazsmohamed/nexo-showcase">Showcase</a></p>
      <p dir="rtl" align="right">لعبة كاملة بالعربي مع زر إنجليزي: خمس عوالم وتسع جزر واثنا عشر رفيق وموسيقى لكل عالم وجودة تتأقلم مع الموبايلات الضعيفة ودعم الكيبورد وقارئ الشاشة ودليل للمعلم.</p>
    </td>
    <td width="33%" valign="top">
      <p><b>Rahma &amp; Noor</b><br/><sub>Islamic sadaqa jariya site · <code>React</code> <code>PWA</code> <code>Offline-first</code></sub></p>
      <a href="https://rahma-noor.vercel.app/"><img src="./assets/projects/card-rahma.svg" alt="Project card: Rahma and Noor, an Islamic sadaqa jariya website" width="100%" loading="lazy" /></a>
      <p>A calm, free, ad-free Islamic site: the full Quran, adhkar, duas and a shared khatma, with a private dedication page. Installable and works offline. <a href="https://rahma-noor.vercel.app/">Live: rahma-noor.vercel.app</a></p>
      <p dir="rtl" align="right">موقع إسلامي هادئ ومجاني بلا إعلانات: القرآن كاملاً والأذكار والأدعية وختمة جماعية، مع صفحة إهداء خاصة. يُثبَّت كتطبيق ويعمل بدون إنترنت.</p>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <p><b>Tasheela</b><br/><sub>Arabic accounting platform · <code>React</code> <code>tRPC</code> <code>Drizzle</code></sub></p>
      <a href="https://tasheela.vercel.app/"><img src="./assets/projects/card-tasheela.svg" alt="Project card: Tasheela, an Arabic accounting platform" width="100%" loading="lazy" /></a>
      <p>An Arabic platform that runs a working accounting team's day: records, review and reporting in one place. <a href="https://tasheela.vercel.app/">Live: tasheela.vercel.app</a></p>
      <p dir="rtl" align="right">منصة عربية تدير يوم فريق محاسبة كامل: التسجيل والمراجعة والتقارير في مكان واحد.</p>
    </td>
    <td width="33%" valign="top">
      <p><b>ICPC Hub</b><br/><sub>Arabic ICPC training and contest platform · <code>React</code> <code>Express</code> <code>Supabase</code></sub></p>
      <a href="https://icpc-hub.vercel.app/"><img src="./assets/projects/card-icpc.svg" alt="Project card: ICPC Hub, an Arabic ICPC training and contest platform" width="100%" loading="lazy" /></a>
      <p>A 545-problem bank with graded hints, a real judge in an isolated sandbox, coach dashboards and contest simulation, Arabic RTL throughout. <a href="https://icpc-hub.vercel.app/">Live: icpc-hub.vercel.app</a></p>
      <p dir="rtl" align="right">بنك من 545 مسألة بتلميحات متدرجة، وتصحيح حقيقي على sandbox معزول، ولوحة مدرب ومحاكاة مسابقة، بواجهة عربية RTL.</p>
    </td>
    <td width="33%" valign="top">
      <p><b>Motrix Hub</b><br/><sub>digital operations center · <code>Next.js</code> <code>Supabase</code></sub></p>
      <a href="https://motrix-hub.vercel.app/"><img src="./assets/projects/card-motrix.svg" alt="Project card: Motrix Hub, a digital operations center" width="100%" loading="lazy" /></a>
      <p>One command center for repositories, deployments, websites, environments and incidents, with identity and operations in one place. <a href="https://motrix-hub.vercel.app/">Live: motrix-hub.vercel.app</a></p>
      <p dir="rtl" align="right">مركز قيادة واحد للمستودعات والنشر والمواقع والبيئات والأعطال، مع الهوية والعمليات في مكان واحد.</p>
    </td>
  </tr>
</table>

<img src="assets/divider.svg" width="100%"/>

<h2 align="center">🧩 Product showcases · عروض المنتجات</h2>

The source of these two products is private, so each has its own showcase page with real screenshots and a short walkthrough.

كود المنتجين دول خاص، فكل واحد ليه صفحة عرض فيها لقطات حقيقية وشرح مختصر.

- **[NEXO · نِكسو](https://github.com/moatazsmohamed/nexo-showcase)** — a 3D digital-safety game in Egyptian Arabic for children. لعبة أمان رقمي للأطفال بالعامية المصرية.
- **[Warehouse manager · نظام المخازن](https://github.com/moatazsmohamed/warehouse-manager-showcase)** — an inventory-count walkthrough where every balance change is a recorded movement. جرد خطوة بخطوة وكل تغيير في الرصيد بيتسجّل كحركة.

<img src="assets/divider.svg" width="100%"/>

<h2 align="center">🛠️ Arsenal & Tech Stack</h2>

<div align="center">

<img src="assets/tech-icons.svg" width="460" alt="HTML, CSS, JavaScript, TypeScript, React, Next.js, Tailwind CSS, Node.js, Supabase, PostgreSQL, Git, GitHub, Figma, Vite, Vercel"/>

<br><br>

<img src="https://img.shields.io/badge/React_Native-Expo-000000?style=for-the-badge&logo=expo&logoColor=white"/>
<img src="https://img.shields.io/badge/Supabase-Auth_%2B_Edge_Functions-3ECF8E?style=for-the-badge&logo=supabase&logoColor=white"/>
<img src="https://img.shields.io/badge/PostgreSQL-Relational_Data-4169E1?style=for-the-badge&logo=postgresql&logoColor=white"/>
<img src="https://img.shields.io/badge/GSAP-Scroll_Motion-88CE02?style=for-the-badge&logo=greensock&logoColor=white"/>
<img src="https://img.shields.io/badge/Framer_Motion-Interaction-0055FF?style=for-the-badge&logo=framer&logoColor=white"/>
<img src="https://img.shields.io/badge/Vercel-Production-000000?style=for-the-badge&logo=vercel&logoColor=white"/>

</div>

<details>
  <summary><strong>Engineering details · تفاصيل التنفيذ</strong></summary>

  <h3>How I build</h3>
  <p>I start with the user journey, define reusable components, and refine interaction details across languages and screen sizes.</p>
  <p>أبدأ بمسار المستخدم، وأقسم الواجهة إلى مكوّنات قابلة لإعادة الاستخدام، وأراجع التفاعل على أحجام الشاشات المختلفة.</p>

  <ul>
    <li><strong>Bilingual by design:</strong> Arabic RTL and English LTR navigation, content direction, and responsive layouts.</li>
    <li><strong>Predictable UI:</strong> clear loading, empty, success, and error states.</li>
    <li><strong>Connected products:</strong> practical API integration, product data, and auth/session handling.</li>
    <li><strong>Interaction craft:</strong> purposeful motion, 3D experiences, and clear feedback where the product benefits.</li>
    <li><strong>Delivery:</strong> source control, deployment, and iterative refinement.</li>
  </ul>
</details>

<img src="assets/divider.svg" width="100%"/>

## Stack

TypeScript · JavaScript · SQL · React · Next.js · React Native (Expo) · Tailwind CSS · Node.js · tRPC · Drizzle · PostgreSQL · Supabase · Prisma · Vercel

Arabic-first is the default, not an afterthought: right-to-left layouts, Arabic typography, and Arabic dates, numbers and currency formatting.

<img src="assets/divider.svg" width="100%"/>

## Signals

<div align="center">

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/telemetry-light.svg">
  <img src="assets/telemetry.svg" width="100%" alt="Total contributions, current streak and longest streak">
</picture>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/activity-graph-light.svg">
  <img src="assets/activity-graph.svg" width="100%" alt="Daily contribution graph for the last 30 days">
</picture>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/language-spectrum-light.svg">
  <img src="assets/language-spectrum.svg" width="100%" alt="Language mix across public repositories">
</picture>

</div>

<sub>Drawn from the GitHub API by <a href="scripts/make_telemetry.py">make_telemetry.py</a> and committed to this repo, so nothing here can rate-limit or go dark. Regenerated daily by <a href=".github/workflows/telemetry.yml">telemetry.yml</a>.</sub>

<img src="assets/divider.svg" width="100%"/>

## Education

**Borg El Arab Technological University** · Information Technology, Faculty of Industry and Energy Technology · Alexandria, Egypt · expected graduation 2028

<img src="assets/divider.svg" width="100%"/>

## Contact

I’m **Moataz**, a frontend developer and IT student from Alexandria. I build web and mobile experiences where Arabic RTL and English LTR are both treated as first-class interfaces — not one translated from the other.

Open to **junior roles, internships, and collaborations** in product-focused teams.

<h2 align="center">🇪🇬 بالعربي · النسخة القصيرة</h2>

<div dir="rtl" align="right">

أنا **معتز محمد**، مطوّر Frontend من الإسكندرية وطالب IT في جامعة برج العرب التكنولوجية. بشتغل على منتجات ويب وموبايل بتتعامل مع العربي والإنجليزي كأنهم الاتنين لغة أولى — مش ترجمة بتحصل في الآخر.

**طريقة عملي:** أبدأ من رحلة المستخدم، أفكّك الواجهة لمكوّنات قابلة لإعادة الاستخدام، وأراجع كل تفصيلة على الاتجاهين (RTL / LTR) وعلى أحجام الشاشات المختلفة. أهتم بحالات التحميل والفراغ والخطأ زي ما أهتم بالحالة الطبيعية.

**بحب أبني:** لوحات تحكم عربية، متاجر إلكترونية، ومنتجات فيها حركة وتفاعل مدروس — لأن التفاصيل الصغيرة هي اللي بتخلي المنتج يبان محترم.

**بدور على:** فرصة Junior أو تدريب داخل فريق بيهتم بجودة المنتج، شغل عن بُعد أو من الإسكندرية.

</div>

<h2 align="center">🛰️ Now · الآن</h2>

<div align="center">

| Track | Right now |
|:---|:---|
| 🔨 **Building** | **Madar** — a multi-tenant team-operations platform with a fully Arabic RTL interface (tasks, timers, roles, monthly reports) |
| 🧩 **Refining** | **PCVERSE** — component compatibility rules and a faster 3D explorer |
| 📚 **Learning** | Postgres data modelling with Prisma · Next.js App Router patterns · RTL-first design systems |
| 🧪 **Experimenting** | SVG as a rendering target — the dot-portrait terminal above is one output of that |
| 🎯 **Open to** | Junior frontend roles · internships · freelance UI work |
| 📍 **Based in** | Alexandria, Egypt · remote-friendly |

</div>

<h2 align="center">📦 Public code · الكود العام</h2>

- [portfolio](https://github.com/moatazsmohamed/portfolio) — bilingual portfolio and AI assistant.
- [moataz-portfolio-v4](https://github.com/moatazsmohamed/moataz-portfolio-v4) — Next.js, Prisma, and PostgreSQL portfolio.
- [moatazsmohamed.github.io](https://github.com/moatazsmohamed/moatazsmohamed.github.io) — personal website.

<h2 align="center">✉️ Contact · تواصل</h2>

Have an opportunity, an idea, or a collaboration in mind? I’d love to hear from you.

عندك فرصة أو فكرة مشروع أو حابب نتعاون؟ يسعدني تواصلك.

[Email · mtzm2225@gmail.com](mailto:mtzm2225@gmail.com) · [LinkedIn · Moataz Mohamed](https://www.linkedin.com/in/moataz-mohamed-342b32399)

<img src="assets/divider.svg" width="100%"/>

<h2 align="center">🤝 Let's Connect</h2>

<div align="center">

<a href="https://moataz.is-a.dev/"><img src="https://img.shields.io/badge/Portfolio-moataz.is--a.dev-ffff23?style=for-the-badge&logo=vercel&logoColor=white&labelColor=0A0A0A"/></a>
<a href="https://www.linkedin.com/in/moataz-mohamed-342b32399"><img src="https://img.shields.io/badge/LinkedIn-Moataz_Mohamed-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=0A0A0A"/></a>
<a href="mailto:mtzm2225@gmail.com"><img src="https://img.shields.io/badge/Email-mtzm2225%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white&labelColor=0A0A0A"/></a>
<img src="https://img.shields.io/github/followers/moatazsmohamed?style=for-the-badge&color=ffff23&labelColor=0A0A0A&logo=github&logoColor=white&label=Followers"/>

<br><br>

</div>

<div align="center">
<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/footer-light.svg">
  <img src="assets/footer.svg" width="100%" alt="Moataz Mohamed — thanks for stopping by">
</picture>
</div>
