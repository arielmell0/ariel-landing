# Astro Technical Portfolio Specification

**Approved**: 2026-11-25 - user: "approve"

## Problem Statement

Ariel Mello's personal engineering portfolio showcases distributed systems, fintech architectures, and AI retrieval solutions for international clients across London, New York, Sydney, and São Paulo. Heavy client-side JavaScript frameworks introduce unnecessary hydration penalties, delayed Largest Contentful Paint (LCP), and fragile agent comprehension. Rebuilding the verified Technical Blueprint design into Astro with Tailwind CSS delivers instant TTFB, 0 KB runtime client JS overhead, McMaster-Carr-grade image performance, and machine-first readability for both AI agents and search engines.

## Goals

- [ ] Deliver a production-grade Astro portfolio with 0 KB runtime client JS by default.
- [ ] Implement McMaster-Carr-grade image loading with strict aspect-ratio containment, zero Cumulative Layout Shift (CLS = 0), and predictive prefetching.
- [ ] Provide high-contrast, tactile UX micro-interactions (press physics, hairline border glow, focus-visible states) using pure hardware-accelerated CSS.
- [ ] Establish automated Agent-Friendly discovery through an authoritative `llms.txt`, JSON-LD Person/Project schemas, and clean semantic HTML5 markup.
- [ ] Reach top-tier benchmark scores (100 Performance, 100 SEO, 100 Accessibility, 100 Best Practices) on desktop and >= 95 on mobile devices.

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
| --- | --- |
| Heavy Client SPA Frameworks (React, Vue, Svelte) | Adds runtime bundle bloat and hydration penalties that contradict zero-JS and instant LCP goals |
| Complex Backend API Server | Static Site Generation (SSG) delivers pre-rendered HTML to edge CDNs with zero server-side maintenance |
| Real-time Database Polling / WebSockets | Portfolio case studies and articles are content-driven and do not require live socket connections |
| Automated Video Rendering Pipeline in Portfolio App | Video creation workflows remain isolated within ariel contents pipelines |

---

## Assumptions & Open Questions

Every ambiguity is resolved or recorded here - nothing is left silently unclear.

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --- | --- | --- | --- |
| Page Routing Architecture | Multi-page with Home (/) and Dynamic Case Studies (/projects/[slug]) | Reuses curated-projects-data.mjs and enables McMaster-style hover prefetching | y |
| Tailwind CSS Engine | Tailwind CSS v4 via @tailwindcss/vite | Modern standard for Astro 5+ with native CSS-first configuration and fast Rust-powered builds | y |
| Image Asset Optimization | Astro Image pipeline with WebP conversion and strict width/height containment | Guarantees zero Cumulative Layout Shift and minimal network payload sizes | y |
| English Proficiency Display | English (B2 · Professional) | Accurately reflects international daily engineering collaboration without overstatement | y |
| Global Delivery Footprint | Brazil (UTC-3) -> UK · US · AU · BR | Transparently communicates remote Brazilian base and proven delivery across London, NY, Sydney, and SP | y |

Open questions: none

---

## User Stories

### Story 1: Fast Zero-Jank Technical Blueprint Presentation

As a recruiter or engineering manager, I want the portfolio to paint instantly with zero layout shifts so that I can immediately evaluate Ariel Mello's technical background.

**Acceptance Criteria**:

1. The system SHALL render all above-the-fold content as pre-rendered static HTML with zero client-side JavaScript dependencies.
2. The system SHALL enclose every visual image and thumbnail within a fixed aspect-ratio container with explicit width and height attributes to guarantee zero Cumulative Layout Shift.
3. WHEN a user navigates to the portfolio root THEN the system SHALL serve the complete semantic DOM structure within the initial HTTP response.
4. WHERE modern browser decoding is supported the system SHALL serve responsive WebP and AVIF image sources with async decoding.
5. IF an image fails to load or experiences high latency THEN the system SHALL preserve the exact layout boundaries with a subtle blueprint placeholder rather than reflowing neighboring elements.

### Story 2: McMaster-Carr Predictive Navigation & Micro-Interactions

As a visitor exploring projects, I want tactile, responsive UI feedback and instant case study transitions so that the site feels like a native desktop tool.

**Acceptance Criteria**:

1. WHEN a user hovers over an internal case study link THEN the system SHALL proactively prefetch the destination page assets in the background.
2. WHEN a user clicks an interactive button or badge THEN the system SHALL trigger a hardware-accelerated scale transform response within 16 milliseconds.
3. WHILE a user hovers over an elevated project card the system SHALL display a subtle sky hairline border glow without causing DOM repositioning.
4. WHEN an interactive input or link receives keyboard focus THEN the system SHALL display an accessible focus-visible outline ring with high contrast.
5. IF a user copies an email or contact endpoint THEN the system SHALL display a transient confirmation state for two seconds before reverting to the default label.

### Story 3: Agent-Friendly Machine Discovery & Authoritative SEO

As an AI crawler or automated recruitment agent, I want structured metadata and an authoritative machine-readable manifest so that I can parse Ariel Mello's architecture skills and case studies in a single request.

**Acceptance Criteria**:

1. The system SHALL expose an authoritative `llms.txt` document at the domain root containing structured summaries of technical stack, case studies, and architecture roles.
2. The system SHALL embed valid JSON-LD schemas covering Person, WebSite, and ItemList entities with verifiable schema.org syntax.
3. The system SHALL supply semantic HTML5 tags including header, main, section, article, figure, and footer across every rendered page.
4. WHEN an automated crawler requests `robots.txt` THEN the system SHALL return explicit sitemap references and crawl allowances for modern search engines and AI agents.
5. The system SHALL output clean OpenGraph and Twitter meta cards with absolute canonical URLs and dedicated preview imagery.

---

## Requirement Traceability

| Requirement ID | User Story | Status |
| --- | --- | --- |
| AL-01 | Story 1: Fast Zero-Jank Technical Blueprint Presentation | pending |
| AL-02 | Story 1: Fast Zero-Jank Technical Blueprint Presentation | pending |
| AL-03 | Story 1: Fast Zero-Jank Technical Blueprint Presentation | pending |
| AL-04 | Story 1: Fast Zero-Jank Technical Blueprint Presentation | pending |
| AL-05 | Story 1: Fast Zero-Jank Technical Blueprint Presentation | pending |
| AL-06 | Story 2: McMaster-Carr Predictive Navigation & Micro-Interactions | pending |
| AL-07 | Story 2: McMaster-Carr Predictive Navigation & Micro-Interactions | pending |
| AL-08 | Story 2: McMaster-Carr Predictive Navigation & Micro-Interactions | pending |
| AL-09 | Story 2: McMaster-Carr Predictive Navigation & Micro-Interactions | pending |
| AL-10 | Story 2: McMaster-Carr Predictive Navigation & Micro-Interactions | pending |
| AL-11 | Story 3: Agent-Friendly Machine Discovery & Authoritative SEO | pending |
| AL-12 | Story 3: Agent-Friendly Machine Discovery & Authoritative SEO | pending |
| AL-13 | Story 3: Agent-Friendly Machine Discovery & Authoritative SEO | pending |
| AL-14 | Story 3: Agent-Friendly Machine Discovery & Authoritative SEO | pending |
| AL-15 | Story 3: Agent-Friendly Machine Discovery & Authoritative SEO | pending |

---

## Sources

- landing-product-version.fig - binding - personal portfolio technical blueprint layout and component design

---

## Differences from the source

None - the product matches the source.
