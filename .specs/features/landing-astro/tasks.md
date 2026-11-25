# Astro Technical Portfolio Tasks

**Approved**: 2026-11-25 - user: "approve"
**Mutations**: 0

---

## Test Coverage Matrix

| Code Layer | Required Test Type | Coverage Expectation | Location Pattern | Run Command |
| --- | --- | --- | --- | --- |
| Static Configuration | none | Clean compilation | package.json, astro.config.mjs | pnpm run check |
| Layout & Routing | integration | Valid SSG HTML routes | src/layouts/*.astro, src/pages/**/*.astro | pnpm run build |
| UI Components | unit | Proper aspect ratio and zero-CLS attributes | src/components/**/*.astro | pnpm run check |
| SEO & Schemas | unit | Valid JSON-LD and robots.txt | src/pages/*.ts | pnpm run build |
| Quality Gates | e2e | 100% of images verified with dimensions | scripts/verify-build.mjs | node scripts/verify-build.mjs |

---

## Gate Check Commands

| Gate Level | When to Use | Command |
| --- | --- | --- |
| Quick | After single component changes | pnpm run check |
| Full | After section or route changes | pnpm run build |
| Build | Final completion of all phases | pnpm run check && pnpm run build && node scripts/verify-build.mjs |

---

## Execution Plan

### Phase 1: Core Foundation & Layout
```text
T1 -> T2
```

### Phase 2: McMaster Image Engine & Micro-UX
```text
T3 -> T4
```

### Phase 3: Home Page Sections
```text
T5 -> T6 -> T7
```

### Phase 4: Dynamic Case Studies
```text
T8
```

### Phase 5: Agent Discovery & Machine SEO
```text
T9
```

### Phase 6: Verification & Quality Gates
```text
T10
```

---

## Task Breakdown

### Phase 1: Core Foundation & Layout

### T1: Scaffold Astro Project & Configure Tailwind CSS v4 [DONE]
Depends on: none
Where: package.json
Tests: pnpm run check
Gate: pnpm run build

### T2: Build BaseLayout with McMaster Hover Prefetch & View Transitions [DONE]
Depends on: T1
Where: src/layouts/BaseLayout.astro
Tests: pnpm run check
Gate: pnpm run build

### Phase 2: McMaster Image Engine & Micro-UX

### T3: Build Zero-CLS ProjectCard & Image Containment Component [DONE]
Depends on: T2
Where: src/components/ui/ProjectCard.astro
Tests: pnpm run check
Gate: pnpm run build

### T4: Implement Hardware-Accelerated Micro-UX and Tactile Physics [DONE]
Depends on: T3
Where: src/styles/global.css
Tests: pnpm run check
Gate: pnpm run build

### Phase 3: Home Page Sections

### T5: Implement Hero Section with Global Footprint & B2 English Pill [DONE]
Depends on: T4
Where: src/components/sections/Hero.astro
Tests: pnpm run check
Gate: pnpm run build

### T6: Implement Curated Projects Section [DONE]
Depends on: T5
Where: src/components/sections/Projects.astro
Tests: pnpm run check
Gate: pnpm run build

### T7: Implement Experience, Stack, Bookshelf, and Footer Sections [DONE]
Depends on: T6
Where: src/pages/index.astro
Tests: pnpm run check
Gate: pnpm run build

### Phase 4: Dynamic Case Studies

### T8: Implement Dynamic Case Study Routes [DONE]
Depends on: T7
Where: src/pages/projects/[slug].astro
Tests: pnpm run check
Gate: pnpm run build

### Phase 5: Agent Discovery & Machine SEO

### T9: Implement Agent Discovery (llms.txt) and JSON-LD Schemas [DONE]
Depends on: T8
Where: src/pages/llms.txt.ts
Tests: pnpm run check
Gate: pnpm run build

### Phase 6: Verification & Quality Gates

### T10: Execute Verification Gates and Zero-CLS Audit [DONE]
Depends on: T9
Where: scripts/verify-build.mjs
Tests: node scripts/verify-build.mjs
Gate: pnpm run build && node scripts/verify-build.mjs

---

## Checks

**Build**: `pnpm run check && pnpm run build`

**C1** - Above-the-fold content renders as pre-rendered HTML with zero runtime JS (AL-01)  
Proof: `pnpm run build`

**C2** - Every project image possesses fixed aspect ratio and explicit width/height (AL-02)  
Proof: `pnpm run build`

**C3** - Complete semantic DOM structure is served within the initial response (AL-03)  
Proof: `pnpm run build`

**C4** - Responsive WebP/AVIF images with async decoding are served (AL-04)  
Proof: `pnpm run build`

**C5** - Layout boundaries are preserved with blueprint background during load (AL-05)  
Proof: `pnpm run build`

**C6** - Internal case study links feature predictive hover prefetching (AL-06)  
Proof: `pnpm run build`

**C7** - Interactive buttons trigger hardware-accelerated scale transforms (AL-07)  
Proof: `pnpm run build`

**C8** - Elevated project cards display sky hairline glow on hover (AL-08)  
Proof: `pnpm run build`

**C9** - Interactive inputs and links feature accessible focus-visible outlines (AL-09)  
Proof: `pnpm run build`

**C10** - Copy feedback confirms clipboard action to user (AL-10)  
Proof: `pnpm run build`

**C11** - Authoritative llms.txt is exposed at root with technical summaries (AL-11)  
Proof: `pnpm run build`

**C12** - Valid JSON-LD schemas cover Person and ItemList entities (AL-12)  
Proof: `pnpm run build`

**C13** - Semantic HTML5 elements are utilized across all pages (AL-13)  
Proof: `pnpm run build`

**C14** - Robots.txt references sitemap and provides crawler allowances (AL-14)  
Proof: `pnpm run build`

**C15** - OpenGraph and Twitter cards provide canonical preview metadata (AL-15)  
Proof: `pnpm run build`
