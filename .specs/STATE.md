# STATE

## Decisions

### AD-001
- **Decision**: Build static portfolio using Astro (SSG) + Tailwind CSS v4 (@tailwindcss/vite) with 0 KB runtime client JS.
- **Reason**: Maximizes SEO crawlability, achieves instant TTFB, eliminates client hydration CPU bottlenecks, and provides clean agent readability without React bundle overhead.
- **Trade-off**: Requires pure CSS or micro-vanilla interactions rather than heavy runtime client frameworks.
- **Scope**: All pages, layouts, and components in ariel-landing.
- **Date**: 2026-11-25
- **Status**: active

### AD-002
- **Decision**: Adopt McMaster-Carr zero-CLS performance and predictive image loading architecture.
- **Reason**: Prevents layout shifts via hardcoded aspect-ratio containers, inlines critical styling, optimizes LCP with fetchpriority="high", decodes images asynchronously, and implements hover-intent prefetching.
- **Trade-off**: Media elements must have explicit dimensions and known aspect ratios ahead of rendering.
- **Scope**: Project thumbnails, bookshelf covers, avatars, and case study galleries.
- **Date**: 2026-11-25
- **Status**: active

### AD-003
- **Decision**: Architect an Agent-First discovery system alongside SEO (llms.txt, JSON-LD, semantic microdata).
- **Reason**: Enables AI agents (Claude, Perplexity, Gemini, ChatGPT) and search engines to ingest technical specifications, architecture skills, and verified case studies with zero extraction ambiguity.
- **Trade-off**: Requires maintaining synchronized machine-readable documents alongside visual UI.
- **Scope**: Root discovery endpoints, meta tags, and structured schemas.
- **Date**: 2026-11-25
- **Status**: active

## Handoff

- **Feature**: landing-astro / .specs/features/landing-astro
- **Phase / Task**: Specify Phase / Awaiting User Approval
- **Completed**: Repository initialization, baseline assets and .fig copied, architectural research on McMaster-Carr
- **In-progress**: .specs/features/landing-astro/spec.md
- **Next step**: Present spec and architecture plan to user for formal approval before task breakdown
- **Blockers**: none
- **Uncommitted files**: .specs/STATE.md, .specs/features/landing-astro/spec.md
- **Branch**: master
