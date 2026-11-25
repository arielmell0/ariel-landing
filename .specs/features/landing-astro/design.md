# Astro Technical Portfolio Architecture & Design

**Spec**: `.specs/features/landing-astro/spec.md`  
**Status**: Draft  

---

## 1. Architecture Overview

The system delivers a zero-runtime-JS static web application built on **Astro** and **Tailwind CSS v4**, engineered around the performance principles of **McMaster-Carr (`mcmaster.com`)**.

```mermaid
graph TD
    subgraph Browser ["Client Runtime (0 KB JS Critical Path)"]
        HTML["Pre-rendered HTML (SSG)"]
        CSS["Inlined Critical CSS + Tailwind Tokens"]
        Hover["Hover-Intent Listener (Predictive Prefetch)"]
        MicroUX["CSS Hardware-Accelerated Micro-UX"]
    end

    subgraph Edge ["CDN & Edge Distribution"]
        StaticAssets["Static HTML, SVG, WebP, AVIF"]
        EdgeCache["High-TTL Cache Headers"]
        LLMsTxt["/llms.txt + /sitemap.xml"]
    end

    subgraph BuildPipeline ["Astro Build Engine"]
        AstroPages["src/pages/index.astro & [slug].astro"]
        CuratedData["curated-projects-data.mjs"]
        ImageOptimizer["Astro Image Pipeline (WebP/AVIF, Explicit Dimensions)"]
        SEOEngine["JSON-LD Schema & Metadata Generator"]
    end

    CuratedData --> AstroPages
    ImageOptimizer --> StaticAssets
    SEOEngine --> HTML
    AstroPages --> HTML
    HTML --> StaticAssets
    StaticAssets --> Edge
    Edge --> Browser
```

---

## 2. McMaster-Carr Performance Architecture

Based on our technical teardown of `mcmaster.com`, blistering rendering speed and visual stability rely on 5 core pillars:

```mermaid
sequenceDiagram
    autonumber
    actor User as User / Recruiter
    participant Browser as Browser Client
    participant CDN as Edge CDN / Cache
    participant TargetPage as Destination Case Study

    Note over User,Browser: 1. Zero-Jank Initial Paint
    User->>Browser: Enters URL
    Browser->>CDN: GET / (Initial HTML Document)
    CDN-->>Browser: Fully pre-rendered HTML + Inlined Critical Styles (0 KB JS required)
    Browser->>Browser: Paints DOM immediately (Zero Cumulative Layout Shift: hardcoded aspect-ratio containers)

    Note over User,Browser: 2. Predictive Intent (McMaster Hover Prefetch)
    User->>Browser: Hovers over Project Card (SideUp Enterprise)
    Browser->>Browser: Detects mouseenter / focus event
    Browser->>CDN: Prefetches /projects/sideup in background
    CDN-->>Browser: Caches target HTML in browser cache

    Note over User,Browser: 3. Instant Navigation
    User->>Browser: Clicks Project Card
    Browser->>Browser: Swaps DOM container instantly via View Transitions (0ms perceived latency)
```

### Key Implementations from McMaster-Carr:

1. **Zero Cumulative Layout Shift (CLS = 0)**:
   - Every `<img>` or `<picture>` tag is strictly wrapped inside a container with CSS `aspect-ratio: 16/10` (thumbnails) or `1/1` (avatars/badges) and explicit HTML `width` and `height`.
   - The browser calculates the layout box before the asset bytes arrive over the network, completely preventing content jumping.
   - Low-contrast blueprint shimmer backgrounds (`bg-[#11141E]`) act as placeholder frames while textures decode.

2. **Async Image Decoding & Phased Priority**:
   - Above-the-fold hero assets (Ariel's avatar and verified signals) are flagged with `fetchpriority="high"` and `loading="eager"`.
   - All gallery screens and below-the-fold mockups use `loading="lazy"` and `decoding="async"`.
   - Sharp-powered image conversion to modern WebP and AVIF with responsive `srcset` (`sizes="(max-width: 768px) 100vw, 600px"`).

3. **Predictive Intent (Hover Prefetch)**:
   - Links to case studies utilize Astro's native `data-astro-prefetch="hover"`.
   - When a recruiter moves their cursor over a project card, the target HTML is silently cached in memory before the mouse button is released.

---

## 3. Code Reuse Analysis

| Component / Asset | Location in Workspace | Reuse Strategy |
| --- | --- | --- |
| Curated Projects Data | `curated-projects-data.mjs` | Single source of truth for projects, architectural stories, metrics, tech stacks, and badges |
| Visual Assets & Prints | `portfolio-assets/` | Optimized screenshots, book thumbnails, client proofs, and icons imported into Astro assets pipeline |
| Design Blueprint Tokens | `preview/index.html` | Extracted into Tailwind CSS v4 `@theme` (Canvas `#07080C`, Surface `#0C0E15`, Elevated `#11141E`, Hairline `#1F2438`, Accent Sky `#38BDF8`) |
| Personal Metadata & Copy | `preview/index.html` | Hero copy, B2 English pill, UTC-3 Brazil delivery footprint, and Upwork 5.0 verified cards |

---

## 4. Component Hierarchy & Interfaces

```text
src/
├── assets/                  # Processed project screenshots and textures
├── components/
│   ├── ui/
│   │   ├── Badge.astro      # JetBrains Mono telemetry & status badges
│   │   ├── Button.astro     # Tactile interactive buttons (scale physics, border glow)
│   │   ├── Card.astro       # Hairline-bordered blueprint card container
│   │   └── ProjectCard.astro# McMaster-optimized project showcase card
│   ├── sections/
│   │   ├── Hero.astro       # Global footprint, B2 English, headline & quick signals
│   │   ├── Projects.astro   # Curated 4-project engineering grid
│   │   ├── Experience.astro # Upwork 5.0 proof + timeline of international contracts
│   │   ├── Stack.astro      # Systems concepts over version numbers
│   │   ├── Bookshelf.astro  # Technical library & engineering foundations
│   │   └── Footer.astro     # Contact pills, copy-to-clipboard, timezone telemetry
│   └── seo/
│       ├── SeoHead.astro    # OpenGraph, Twitter, canonical, prefetch links
│       └── JsonLd.astro     # Structured schema.org Person & ItemList generators
├── layouts/
│   └── BaseLayout.astro     # Global layout, CSS tokens, View Transitions, noise filter
├── pages/
│   ├── index.astro          # Root portfolio landing page
│   ├── projects/
│   │   └── [slug].astro     # Dynamic case studies with screenshot galleries
│   ├── robots.txt.ts        # Machine-readable crawl rules and sitemap link
│   └── llms.txt.ts          # Agent-first comprehensive engineering manifest
└── styles/
    └── global.css           # Tailwind v4 import, custom font faces, @theme design tokens
```

---

## 5. Agent-Friendly & SEO Discovery Pipeline

### A. The `/llms.txt` Standard
AI agents (Perplexity, Claude, ChatGPT, Cursor, Antigravity) look for an authoritative plain-text document at `/llms.txt` to avoid hallucinating skills, frameworks, or experience.

The dynamic `/llms.txt` endpoint will serve:
- **Title & Overview**: Ariel Mello — Staff / Senior Systems & AI Solutions Engineer
- **Core Positioning**: End-to-end software solutions (distributed ledgers, fintech, SaaS, RAG retrieval) for companies across London, New York, Sydney, and São Paulo.
- **Verified Metrics**: Active Upwork 5.0 rating, SideUp production benefits platform, high-throughput Stripe Issuing integrations.
- **Deep-Dive Links**: Clean markdown links to individual case study technical narratives.

### B. JSON-LD Structured Data
Generated automatically on build:
- `Person` schema: name, jobTitle, url, knowsLanguage (English B2, Portuguese Native), sameAs (GitHub, LinkedIn).
- `ItemList` schema: curated projects with name, description, applicationCategory, and operatingSystem.

---

## 6. Micro-UX & Tactile Interaction Design

All interactions are implemented using hardware-accelerated CSS `transform` and `opacity` to maintain 120 FPS on all devices with 0 KB JavaScript overhead:

1. **Tactile Button Press**:
   ```css
   .btn-tactile {
     transition: transform 120ms cubic-bezier(0.16, 1, 0.3, 1), box-shadow 120ms ease;
   }
   .btn-tactile:hover {
     transform: translateY(-1px);
     box-shadow: 0 4px 12px rgba(56, 189, 248, 0.08);
   }
   .btn-tactile:active {
     transform: translateY(0) scale(0.98);
     filter: brightness(0.92);
   }
   ```
2. **Accessible Focus-Visible Ring**:
   ```css
   *:focus-visible {
     outline: 2px solid #38bdf8;
     outline-offset: 2px;
   }
   ```
3. **One-Click Copy Feedback**:
   A tiny inline `<script>` snippet for email copy that swaps the icon to a checkmark for 2 seconds using CSS transitions.

---

## 7. Risks & Concerns

| Risk / Concern | Impact | Mitigation |
| --- | --- | --- |
| Heavy screenshot payload on mobile | Slow LCP and high data usage | Convert all images to WebP/AVIF via Astro Image pipeline; enforce responsive `sizes` so mobile devices download <= 600px widths |
| CLS during dynamic image loading | Lowers Core Web Vitals score | Hardcode exact aspect ratios (`aspect-[16/10]`) and container min-heights on all mockup cards |
| Incomplete AI agent parsing | Automated agents miss technical depth | Provide dedicated `/llms.txt` plain-text specification alongside rich semantic HTML and JSON-LD schemas |
