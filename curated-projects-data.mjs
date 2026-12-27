// Shared curated portfolio case-study dataset.
// Internal backoffice/admin tools and redundant auth/settings screens are intentionally excluded
// to keep recruiter review focused and respect client NDA / confidentiality boundaries.

export const curatedProjects = [
  {
    slug: "SideUp",
    htmlFile: "sideup.html",
    x: 1920,
    mobileX: 3248,
    id: "FIN-CORP-003",
    title: "SideUp Enterprise",
    badgeTitle: "Fintech & Benefits",
    badgeCategory: "Enterprise SaaS",
    subtitle:
      "Corporate employee benefits platform handling recurring billing cycles, Stripe Issuing virtual cards, and multi-tenant ledger reconciliation.",
    client: "SideUp Ltd. (London, UK · Remote)",
    timeline: "Jan 2026 – Present",
    role: "Full Stack & Microservices Engineer",
    stack:
      "Node.js · Azure Container Apps · PostgreSQL · Docker · Microservices · Clerk · Stripe Issuing",
    outcome:
      "Built recurring invoice aggregation, multi-tier balance top-up retries, and virtual card spend controls across multi-region cloud environments.",
    coverPath: "portfolio-assets/thumbnails/thumb-sideup.png",
    coverSrc: "/thumbnails/thumb-sideup.png",
    ratingBadgePath: null,
    ratingBadgeSrc: null,
    paragraphs: [
      "SideUp is a corporate employee benefits and expense settlement platform headquartered in London, serving employers across the United Kingdom and international entities. The platform aggregates recurring employee benefit claims, runs automated monthly invoice settlement cycles, and provides workers with instant virtual Visa cards funded directly from employer ledger balances.",
      "On the core platform engineering team, I built and maintained microservices hosted on Azure Container Apps with PostgreSQL databases. The system separates global authentication and onboarding from regional client transaction ledgers. My responsibilities included building the invoice aggregation engine, the top-up payment cascade (combining Stripe auto-debit, credit card retry fallbacks, and manual bank transfers), and strict double-entry ledger reconciliation.",
      "On the frontend, I worked across the Employer Portal, the Customer Web app, and internal operations tooling (omitted here for confidentiality). The product apps below cover the main user workflows: billing orchestration, benefit program setup, virtual card controls, and spend reconciliation."
    ],
    prints: [
      // App 1: Employer Portal (Web) — 8 prints
      {
        src: "/project-prints/sideup-v2/admin-web/01-home.png",
        subsystem: "Employer Portal (Web)",
        category: "employer-web",
        tag: "EMPLOYER WEB · HOME",
        caption:
          "Home dashboard displaying wallet balance, open benefit programs, upcoming invoice status, and recent program activity."
      },
      {
        src: "/project-prints/sideup-v2/admin-web/02-employees.png",
        subsystem: "Employer Portal (Web)",
        category: "employer-web",
        tag: "WORKFORCE DIRECTORY",
        caption:
          "Employee directory with search, bulk editing, CSV export, HR sync triggers, and per-employee enrollment status."
      },
      {
        src: "/project-prints/sideup-v2/admin-web/04-benefits.png",
        subsystem: "Employer Portal (Web)",
        category: "employer-web",
        tag: "PROGRAM ENROLLMENT",
        caption:
          "Program enrollment table tracking active benefit plans, enrolled headcounts, annual budgets, and schedule status."
      },
      {
        src: "/project-prints/sideup-v2/admin-web/14-benefits-create-program.png",
        subsystem: "Employer Portal (Web)",
        category: "employer-web",
        tag: "PROGRAM BUILDER",
        caption:
          "Multi-step benefit program wizard for configuring allowance categories, eligibility rules, and budget caps with server-side validation."
      },
      {
        src: "/project-prints/sideup-v2/admin-web/05-benefits-documents.png",
        subsystem: "Employer Portal (Web)",
        category: "employer-web",
        tag: "EVIDENCE REVIEW",
        caption:
          "Document review queue tracking pending eligibility evidence, expense claims, and reimbursements with review-time metrics."
      },
      {
        src: "/project-prints/sideup-v2/admin-web/06-billing-overview.png",
        subsystem: "Employer Portal (Web)",
        category: "employer-web",
        tag: "BILLING ENGINE",
        caption:
          "Billing overview backed by monthly cycle aggregation, shortfall detection, and wallet top-up triggers."
      },
      {
        src: "/project-prints/sideup-v2/admin-web/07-billing-invoices-populated.png",
        subsystem: "Employer Portal (Web)",
        category: "employer-web",
        tag: "INVOICE LEDGER",
        caption:
          "Billing history and invoice ledger showing calendar-service settlement events, overdue balances, and CSV export."
      },
      {
        src: "/project-prints/sideup-v2/admin-web/08-billing-payment-methods.png",
        subsystem: "Employer Portal (Web)",
        category: "employer-web",
        tag: "PAYMENT CASCADE",
        caption:
          "Funding source manager ordering Stripe auto-debit, credit card fallbacks, and bank transfers into a settlement retry cascade."
      },
      // App 2: Customer Web App — 6 prints (all showing the left navigation sidebar)
      {
        src: "/project-prints/sideup-v2/customer-web-sidebar/01-home.png",
        subsystem: "Customer Web App",
        category: "customer-web",
        tag: "CUSTOMER WEB · HOME",
        caption:
          "Cardholder home showing monthly plan allocation progress, free balance, benefit selection prompt, and recent activity."
      },
      {
        src: "/project-prints/sideup-v2/customer-web-sidebar/02-benefits-catalog.png",
        subsystem: "Customer Web App",
        category: "customer-web",
        tag: "BENEFIT CATALOG",
        caption:
          "Benefits catalog filtering in-plan, available, and unoffered allowances across pre-tax and lifestyle categories."
      },
      {
        src: "/project-prints/sideup-v2/customer-web-sidebar/03-benefits-ledger.png",
        subsystem: "Customer Web App",
        category: "customer-web",
        tag: "ALLOWANCE LEDGER",
        caption:
          "Employee allowance ledger displaying per-benefit balances alongside eligible and ineligible expense guidelines."
      },
      {
        src: "/project-prints/sideup-v2/customer-web-sidebar/04-lifestyle-pool.png",
        subsystem: "Customer Web App",
        category: "customer-web",
        tag: "LIFESTYLE POOL",
        caption:
          "Lifestyle flex pool setup letting employees adjust and allocate their shared budget across approved spending categories."
      },
      {
        src: "/project-prints/sideup-v2/customer-web-sidebar/05-cards.png",
        subsystem: "Customer Web App",
        category: "customer-web",
        tag: "STRIPE ISSUING",
        caption:
          "Virtual Visa card management powered by Stripe Issuing with instant card freeze, detail reveal, and new card provisioning."
      },
      {
        src: "/project-prints/sideup-v2/customer-web-sidebar/06-activity.png",
        subsystem: "Customer Web App",
        category: "customer-web",
        tag: "SPEND ACTIVITY",
        caption:
          "Card activity view with merchant search, status and date filters, reimbursement access, and statement downloads."
      },
      // App 3: Customer Mobile (Android) — 5 prints
      {
        src: "/project-prints/sideup-v2/customer-mobile/01-mobile-home.png",
        subsystem: "Customer Mobile (Android)",
        category: "employee-mobile",
        tag: "ANDROID · LIFESTYLE CARD",
        caption:
          "Cardholder mobile home showing total benefits balance, upcoming cycle date, free balance, and reimbursement prompts."
      },
      {
        src: "/project-prints/sideup-v2/customer-mobile/02-mobile-benefits.png",
        subsystem: "Customer Mobile (Android)",
        category: "employee-mobile",
        tag: "ALLOWANCE BADGES",
        caption:
          "Benefits screen listing active wallet cards, benefit category badges, and spending guidelines."
      },
      {
        src: "/project-prints/sideup-v2/customer-mobile/03-mobile-guidelines.png",
        subsystem: "Customer Mobile (Android)",
        category: "employee-mobile",
        tag: "POLICY GUIDELINES",
        caption:
          "Category guidelines view detailing eligible and ineligible merchant rules across lifestyle spending categories."
      },
      {
        src: "/project-prints/sideup-v2/customer-mobile/04-mobile-setup.png",
        subsystem: "Customer Mobile (Android)",
        category: "employee-mobile",
        tag: "LIFESTYLE ALLOCATION",
        caption:
          "Mobile lifestyle setup screen displaying flexible pool status, budget adjustments, and eligibility proof requirements."
      },
      {
        src: "/project-prints/sideup-v2/customer-mobile/05-mobile-card.png",
        subsystem: "Customer Mobile (Android)",
        category: "employee-mobile",
        tag: "VIRTUAL VISA CARD",
        caption:
          "Android virtual Visa card view with active status badge, expiry and CVC fields, freeze toggle, and detail reveal."
      }
    ],
    categoryDefs: [
      { id: "all", label: "All Apps" },
      { id: "employer-web", label: "Employer Portal" },
      { id: "customer-web", label: "Customer Web" },
      { id: "employee-mobile", label: "Mobile (Android)" }
    ],
    prev: {
      title: "Australian Gov CMS",
      subtitle: "Public Consultation Visual Builder",
      href: "upwork-cms.html"
    },
    next: {
      title: "Infleux SaaS",
      shortTitle: "Infleux",
      subtitle: "Creator Marketplace & Real-Time Bidding",
      href: "infleux.html"
    }
  },
  {
    slug: "Infleux",
    htmlFile: "infleux.html",
    x: 3840,
    mobileX: 5168,
    id: "MKT-SAAS-004",
    title: "Infleux SaaS",
    badgeTitle: "Creator Marketplace",
    badgeCategory: "Multi-Tenant SaaS",
    subtitle:
      "Influencer marketing platform connecting brands, talent agencies, creators, and accountants with campaign bidding and Brazilian tax invoice (NF) workflows.",
    client: "Infleux Inc. (São Paulo, BR · Remote)",
    timeline: "Oct 2022 – Jan 2026",
    role: "Lead Full Stack Engineer",
    stack: "React Native · FeathersJS · MongoDB · React-Admin · WebSockets · Node.js",
    outcome:
      "Built and maintained 6 connected production apps serving thousands of creators with live story tracking and automated tax invoice payouts.",
    coverPath: "portfolio-assets/thumbnails/thumb-infleux.png",
    coverSrc: "/thumbnails/thumb-infleux.png",
    ratingBadgePath: null,
    ratingBadgeSrc: null,
    paragraphs: [
      "Infleux is a full-stack influencer marketing marketplace connecting brand advertisers with content creators and talent management agencies. The platform handles performance-based campaign bidding (CPC, CPA, and CPI models), live Instagram story curatorship, and automated payout distribution with Brazilian tax invoice (Nota Fiscal) compliance.",
      "As Lead Full Stack Engineer over more than three years, I built and scaled the 6-subsystem ecosystem. The backend runs on FeathersJS, Node.js, and MongoDB, using real-time WebSocket channels to sync campaign state, story submissions, and agency approvals without polling lag. On the client side, we built a cross-platform React Native mobile app for creators and an administrative CRM in React-Admin.",
      "One of the most useful pieces we shipped was the Invoicing and Accountant portal. Fiscal compliance is a constant bottleneck for creators in Brazil, so we built an email-based invitation flow where creators delegate tax handling directly to certified accountants, making invoice verification and bulk payouts much faster."
    ],
    prints: [
      // App 1: Brand Advertisers (Web) — 3 prints (all available)
      {
        src: "/project-prints/infleux/advertisers/1.%20adv%20web%20dashboard.png",
        subsystem: "Brand Advertisers (Web)",
        category: "advertisers",
        tag: "ADVERTISERS · HOME",
        caption:
          "Advertiser home aggregating campaign spend, clicks, and conversion metrics in real time over FeathersJS APIs."
      },
      {
        src: "/project-prints/infleux/advertisers/2.%20adv%20web%20campaigns.png",
        subsystem: "Brand Advertisers (Web)",
        category: "advertisers",
        tag: "BIDDING MODELS",
        caption:
          "Campaign manager configuring CPC, CPA, and CPI payout rules, budget caps, and active campaign lifecycles."
      },
      {
        src: "/project-prints/infleux/advertisers/3.%20adv%20web%20-%20influencer%20running%20the%20campaign%20(posted%20an%20storie%20with%20the%20link%20of%20the%20campaign).png",
        subsystem: "Brand Advertisers (Web)",
        category: "advertisers",
        tag: "STORY ATTRIBUTION",
        caption:
          "Live campaign monitor linking posted Instagram stories and tracked referral links directly to brand spend."
      },
      // App 2: Influencer Web Portal — 1 print
      {
        src: "/project-prints/infleux/influencer-web/4.%20web%20desktop%20-%20influencer%20dashboard.png",
        subsystem: "Influencer Web Portal",
        category: "creator-web",
        tag: "CREATOR WEB · HOME",
        caption:
          "Desktop creator portal tracking multi-currency USD and BRL earnings, active story countdown timers, and the Member-Get-Member referral network."
      },
      // App 3: Creator Mobile App (React Native) — 3 prints (all available)
      {
        src: "/project-prints/infleux/app-loja/1.home.png",
        subsystem: "Creator Mobile App",
        category: "creator-app",
        tag: "CREATOR APP · HOME",
        caption:
          "React Native home screen surfacing available creator balance, active deals, and highlighted brand campaigns."
      },
      {
        src: "/project-prints/infleux/app-loja/2.campaign-list.png",
        subsystem: "Creator Mobile App",
        category: "creator-app",
        tag: "MARKETPLACE FEED",
        caption:
          "WebSocket-synced campaign feed displaying open opportunities with transparent CPC, CPA, and CPI payouts."
      },
      {
        src: "/project-prints/infleux/app-loja/3.%20campaign-briefing.png",
        subsystem: "Creator Mobile App",
        category: "creator-app",
        tag: "BRIEFING & LINKS",
        caption:
          "Campaign briefing view bundling creative deliverables, talking points, and instant tracked participation links."
      },
      // App 4: Agencies & Assessors — 5 prints
      {
        src: "/project-prints/infleux/agencies/1.%20asessor%20app%20web%20-%20list%20your%20influencers.png",
        subsystem: "Agencies & Assessors",
        category: "agencies",
        tag: "AGENCIES · HOME",
        caption:
          "Agency web home listing managed creators, roster status, and campaign readiness across accounts."
      },
      {
        src: "/project-prints/infleux/agencies/1.%20asessor%20app%20web%20-%20after%20select%20influencer%20-%20list%20campaigns%20available%20for%20him.png",
        subsystem: "Agencies & Assessors",
        category: "agencies",
        tag: "CAMPAIGN MATCHING",
        caption:
          "Eligibility filter matching open brand campaigns to a selected creator's profile and audience metrics."
      },
      {
        src: "/project-prints/infleux/agencies/1.%20asessor%20app%20web%20-%20after%20select%20influencer%20and%20campaign%20-%20list%20the%20campaign%20briefing%20or%20stories%20if%20already%20posted%20and%20linked%20to%20campaign.png",
        subsystem: "Agencies & Assessors",
        category: "agencies",
        tag: "DELIVERY AUDIT",
        caption:
          "Briefing and story verification panel tracking posted deliverables linked to each campaign."
      },
      {
        src: "/project-prints/infleux/agencies/2.%20mobile%20app%20assessor%20flow%20list%20asessor.png",
        subsystem: "Agencies & Assessors",
        category: "agencies",
        tag: "AGENCY AUDIT LOG",
        caption:
          "Mobile assessor management view displaying active agency authorization, permission scope, revocation controls, and historical approval audit records."
      },
      {
        src: "/project-prints/infleux/agencies/3.%20mobile%20app%20asessor%20approve.png",
        subsystem: "Agencies & Assessors",
        category: "agencies",
        tag: "MOBILE APPROVALS",
        caption:
          "Mobile assessor approval flow validating submissions and triggering push notifications to creators."
      },
      // App 5: Invoicing & NFs Portal — 4 prints
      {
        src: "/project-prints/infleux/nfs/3.%20web%20mobile%20accountant%20view%20-%20home.png",
        subsystem: "Invoicing & NFs Portal",
        category: "invoicing",
        tag: "INVOICING · HOME",
        caption:
          "Mobile-first creator invoice hub tracking pending and approved Brazilian Notas Fiscais (NFs) for payouts."
      },
      {
        src: "/project-prints/infleux/nfs/2.%20web%20mobile%20pending%20influencer%20view%20-%20invoice%20details.png",
        subsystem: "Invoicing & NFs Portal",
        category: "invoicing",
        tag: "NF BREAKDOWN",
        caption:
          "Pending invoice detail view summarizing campaign payout values and fiscal billing data before issuance."
      },
      {
        src: "/project-prints/infleux/nfs/4.%20how%20to%20register%20accounts%20and%20link%20to%20your%20influencer%20account.png.png",
        subsystem: "Invoicing & NFs Portal",
        category: "invoicing",
        tag: "ACCOUNTANT DELEGATION",
        caption:
          "Four-step email invitation modal allowing creators to register and link a certified accountant to handle their tax invoices."
      },
      {
        src: "/project-prints/infleux/nfs/5.%20how%20to%20add%20an%20accountant.png",
        subsystem: "Invoicing & NFs Portal",
        category: "invoicing",
        tag: "NF SUBMISSION FLOW",
        caption:
          "Four-step tax invoice (NF) submission workflow guiding creators from app sign-in through fiscal document upload."
      },
      // App 6: Story Curatorship (Admin) — 1 print
      {
        src: "/project-prints/infleux/admin%20app/1.%20influencers-stories-curatorship-system.png",
        subsystem: "Story Curatorship (Admin)",
        category: "curatorship",
        tag: "STORY CURATORSHIP",
        caption:
          "Internal Instagram Story moderation modal with embedded story previews, a sensitive-content toggle, and campaign and general compliance rule checklists."
      }
    ],
    categoryDefs: [
      { id: "all", label: "All Apps" },
      { id: "advertisers", label: "Advertisers" },
      { id: "creator-web", label: "Creator Web" },
      { id: "creator-app", label: "Creator Mobile" },
      { id: "agencies", label: "Agencies" },
      { id: "invoicing", label: "Invoicing (NFs)" },
      { id: "curatorship", label: "Curatorship" }
    ],
    prev: {
      title: "SideUp Enterprise",
      subtitle: "Fintech & Corporate Benefit Ledgers",
      href: "sideup.html"
    },
    next: {
      title: "Pathfinder RAG",
      shortTitle: "Pathfinder",
      subtitle: "AI Educational Discovery Platform",
      href: "pathfinder.html"
    }
  },
  {
    slug: "Pathfinder",
    htmlFile: "pathfinder.html",
    x: 5760,
    mobileX: 7088,
    id: "AI-RAG-001",
    title: "Pathfinder RAG",
    badgeTitle: "AI & Semantic Search",
    badgeCategory: "EdTech",
    subtitle:
      "University course discovery and psychometric career guidance built with LangChain retrieval pipelines and Pinecone vector search.",
    client: "International Education Client (Upwork)",
    timeline: "Feb 2025 – May 2025",
    role: "AI & Full Stack Engineer",
    stack: "LangChain · Pinecone · OpenAI · FastAPI · Next.js · React",
    outcome:
      "Built the retrieval pipeline matching student psychometric results against university programs and salary data, closing the contract with a 5.0-star Upwork review.",
    coverPath: "portfolio-assets/project-prints/pathfinder/00-cover.png",
    coverSrc: "/project-prints/pathfinder/00-cover.png",
    ratingBadgePath: "portfolio-assets/thumbnails/thumb-upwork-review.png",
    ratingBadgeSrc: "/thumbnails/thumb-upwork-review.png",
    paragraphs: [
      "Pathfinder is an educational discovery platform created to help international students find the right universities and careers. After resolving critical production bugs in a client's marketing API, I was referred to lead the architecture and frontend implementation of Pathfinder's AI recommendation engine.",
      "I constructed the Retrieval-Augmented Generation (RAG) pipeline using LangChain, Pinecone vector embeddings, and OpenAI models. The system evaluates student psychometric assessments, matches them against institutional databases and employment market statistics, and generates personalized recommendations. I also developed the responsive web interface across desktop and mobile views based on custom Figma designs, earning a 5.0-star client review on Upwork."
    ],
    prints: [
      // App 1: Desktop Web — 4 curated prints
      {
        src: "/project-prints/pathfinder/05-user-profile-desktop.png",
        subsystem: "Desktop Web App",
        category: "desktop",
        tag: "DESKTOP · HOME",
        caption:
          "Student home hub combining academic preferences, career targets, and psychometric assessment completion state."
      },
      {
        src: "/project-prints/pathfinder/01-college-recommendations-desktop.png",
        subsystem: "Desktop Web App",
        category: "desktop",
        tag: "RAG DISCOVERY",
        caption:
          "Semantic university search powered by LangChain and Pinecone embeddings ranking degree programs by profile fit."
      },
      {
        src: "/project-prints/pathfinder/02-career-recommendations-desktop.png",
        subsystem: "Desktop Web App",
        category: "desktop",
        tag: "CAREER MATCHING",
        caption:
          "AI career guidance matching psychometric strengths to industry roles, salary ranges, and job-growth forecasts."
      },
      {
        src: "/project-prints/pathfinder/03-compare-colleges-desktop.png",
        subsystem: "Desktop Web App",
        category: "desktop",
        tag: "COMPARISON MATRIX",
        caption:
          "Side-by-side comparison matrix evaluating tuition fees, acceptance metrics, and degree options across shortlisted schools."
      },
      // App 2: Mobile Web — 4 curated prints
      {
        src: "/project-prints/pathfinder/10-student-dashboard-mobile.png",
        subsystem: "Mobile Web App",
        category: "mobile",
        tag: "MOBILE · HOME",
        caption:
          "Mobile home dashboard tracking assessment completion, saved universities, and recommendation shortcuts."
      },
      {
        src: "/project-prints/pathfinder/07-college-recommendations-mobile.png",
        subsystem: "Mobile Web App",
        category: "mobile",
        tag: "MOBILE SEARCH",
        caption:
          "Touch-optimized college recommendation feed consuming the same semantic vector search backend on 390px viewports."
      },
      {
        src: "/project-prints/pathfinder/08-career-recommendations-mobile.png",
        subsystem: "Mobile Web App",
        category: "mobile",
        tag: "CAREER CARDS",
        caption:
          "Responsive career guidance cards surfacing matched skills, industry sectors, and salary benchmarks."
      },
      {
        src: "/project-prints/pathfinder/12-strengths-assessment-mobile.png",
        subsystem: "Mobile Web App",
        category: "mobile",
        tag: "ASSESSMENT FLOW",
        caption:
          "Interactive 5-point psychometric assessment feeding cognitive trait scores directly into the RAG prompt context."
      }
    ],
    categoryDefs: [
      { id: "all", label: "All Apps" },
      { id: "desktop", label: "Desktop Web" },
      { id: "mobile", label: "Mobile Web" }
    ],
    prev: {
      title: "Infleux SaaS",
      subtitle: "Creator Marketplace & Real-Time Bidding",
      href: "infleux.html"
    },
    next: {
      title: "Australian Gov CMS",
      shortTitle: "Gov CMS",
      subtitle: "Component-Driven Visual Builder",
      href: "upwork-cms.html"
    }
  },
  {
    slug: "UpworkCMS",
    htmlFile: "upwork-cms.html",
    x: 7680,
    mobileX: 9008,
    id: "CMS-GOV-002",
    title: "Australian Gov CMS",
    badgeTitle: "Public Sector CMS",
    badgeCategory: "Government Portal",
    subtitle:
      "Component-driven visual page builder and civic consultation portal built with Puck and React, turning government Figma specs into WCAG-compliant blocks.",
    client: "Australian Gov Service Provider (Upwork)",
    timeline: "Jan 2024 – Dec 2025",
    role: "Frontend & CMS Engineer",
    stack: "Puck CMS · Next.js · React · TypeScript · Radix UI · Tailwind CSS · WCAG 2.1 AA",
    outcome:
      "Gave non-technical editorial teams a drag-and-drop canvas to publish policy consultation pages without touching code; closed with a 5.0-star Upwork review.",
    coverPath: "portfolio-assets/thumbnails/thumb-upwork-cms.png",
    coverSrc: "/thumbnails/thumb-upwork-cms.png",
    ratingBadgePath: "portfolio-assets/thumbnails/thumb-upwork-review.png",
    ratingBadgeSrc: "/thumbnails/thumb-upwork-review.png",
    paragraphs: [
      "Built for an Australian Government service provider via Upwork, this visual content management system allows editorial teams to compose, structure, and publish public-facing policy and community portal pages without writing code.",
      "I implemented the visual authoring engine using the Puck CMS framework, Next.js App Router, and TypeScript. Each building block, from hero sections and civic consultation workflows to accessible form controls, was translated directly from Figma into modular React components with typed property schemas. Editors drag blocks onto a live canvas and configure headings, images, and action links through a real-time property inspector.",
      "The component library adheres to Australian Government Design System standards, incorporating Material UI, Radix primitives, and Tailwind CSS for accessibility, responsive typography, and WCAG-compliant contrast ratios. The contract concluded with a 5.0-star Upwork review."
    ],
    prints: [
      // App 1: Puck Visual Editor — 4 curated prints
      {
        src: "/project-prints/upwork-cms/01-puck-cms-editor-desktop.png",
        subsystem: "Puck Visual Editor",
        category: "puck",
        tag: "EDITOR · HOME",
        caption:
          "Live Puck visual canvas with drag-and-drop block composition and viewport previews for non-technical policy editors."
      },
      {
        src: "/project-prints/upwork-cms/02-puck-component-inspector.png",
        subsystem: "Puck Visual Editor",
        category: "puck",
        tag: "SCHEMA INSPECTOR",
        caption:
          "Typed property inspector sidebar mapping TypeScript component schemas to live-editable hero fields and links."
      },
      {
        src: "/project-prints/upwork-cms/03-cms-component-library-blocks.png",
        subsystem: "Puck Visual Editor",
        category: "puck",
        tag: "BLOCK LIBRARY",
        caption:
          "Reusable React block palette translating Australian Government Figma specs into modular drag-and-drop components."
      },
      {
        src: "/project-prints/upwork-cms/11-mobile-puck-editor.png",
        subsystem: "Puck Visual Editor",
        category: "puck",
        tag: "MOBILE EDITOR",
        caption:
          "Responsive 390px editor mode letting teams verify mobile page structure and block properties before publishing."
      },
      // App 2: Public Consultation Portal — 4 curated prints
      {
        src: "/project-prints/upwork-cms/04-australian-gov-portal-hero.png",
        subsystem: "Public Consultation Portal",
        category: "portal",
        tag: "PORTAL · HOME",
        caption:
          "Published public portal hero rendered directly from Puck JSON schemas with WCAG 2.1 AA contrast and keyboard navigation."
      },
      {
        src: "/project-prints/upwork-cms/07-ten-step-citizen-consultation-process.png",
        subsystem: "Public Consultation Portal",
        category: "portal",
        tag: "CONSULTATION FLOW",
        caption:
          "Structured ten-step civic engagement module visualizing policy consultation milestones cleanly."
      },
      {
        src: "/project-prints/upwork-cms/06-citizen-dialogue-cards.png",
        subsystem: "Public Consultation Portal",
        category: "portal",
        tag: "ACCESSIBLE CARDS",
        caption:
          "Radix UI and Tailwind dialogue cards organizing national policy reforms with accessible focus states."
      },
      {
        src: "/project-prints/upwork-cms/10-mobile-gov-portal.png",
        subsystem: "Public Consultation Portal",
        category: "portal",
        tag: "MOBILE PORTAL",
        caption:
          "Mobile public consultation portal rendered from the same component library for screen-reader and touch usability."
      }
    ],
    categoryDefs: [
      { id: "all", label: "All Apps" },
      { id: "puck", label: "Puck Visual Editor" },
      { id: "portal", label: "Public Portal" }
    ],
    prev: {
      title: "Pathfinder RAG",
      subtitle: "AI Educational Discovery Platform",
      href: "pathfinder.html"
    },
    next: {
      title: "SideUp Enterprise",
      shortTitle: "SideUp",
      subtitle: "Fintech & Corporate Benefit Ledgers",
      href: "sideup.html"
    }
  }
].map((proj) => ({
  ...proj,
  categories: proj.categoryDefs.map((def) => ({
    id: def.id,
    label:
      def.id === "all"
        ? `${def.label} (${proj.prints.length})`
        : `${def.label} (${proj.prints.filter((p) => p.category === def.id).length})`,
    shortLabel: def.label,
    count:
      def.id === "all"
        ? proj.prints.length
        : proj.prints.filter((p) => p.category === def.id).length
  }))
}));
