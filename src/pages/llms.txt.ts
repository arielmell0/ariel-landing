import type { APIRoute } from 'astro';
import { withBase } from '../utils/url';

export const GET: APIRoute = async () => {
  const content = `# Ariel Mello — Systems & AI Solutions Engineer
> Technical portfolio and machine-readable architectural manifest.

## Identity & Positioning
- **Name**: Ariel Mello
- **Role**: Staff / Senior Systems & AI Solutions Engineer
- **Base & Delivery Footprint**: Brazil (UTC-3) → UK · US · AU · BR (Serving teams across London, New York, Sydney, and São Paulo)
- **English Proficiency**: B2 · Professional Working Proficiency
- **Email**: arielmell0@gmail.com
- **GitHub**: https://github.com/arielmell0
- **LinkedIn**: https://linkedin.com/in/arielmell0
- **Instagram**: https://instagram.com/arielmell0
- **Upwork Proof**: https://upwork.com/freelancers/~01777d13ebbfdae4ec (100% 5.0-Star Rating on all international contracts)

## Core Architectural Pillars
- **Systems & DDD**: Microservices, Domain-Driven Design (DDD), Clean Architecture, SOLID, Event Choreography, Double-Entry Ledger Reconciliation.
- **Cloud & Edge**: Azure Container Apps, AWS, Docker, Kubernetes, DNS, Linux Systems, Automated CI/CD.
- **Data & Storage**: PostgreSQL (Relational), Vector Databases (Embeddings & Similarity Search), Redis (In-Memory Streams).
- **AI & Automation**: Semantic RAG Pipelines, Autonomous Multi-Agent Workflows, N8N Pipeline Integrations.

## Production Case Studies
1. **SideUp Enterprise** (${withBase('/projects/sideup')})
   - Domain: Fintech, Corporate Benefits & Expense Ledgers
   - Location: London, UK
   - Stack: Node.js, Azure Container Apps, PostgreSQL, Stripe Issuing, Clerk, Microservices
   - Delivered: Multi-tier balance top-up payment cascades, recurring invoice aggregation, virtual card spend controls.

2. **Infleux SaaS** (${withBase('/projects/infleux')})
   - Domain: Creator Marketplace & Escrow Platform
   - Location: São Paulo, BR
   - Stack: TypeScript, Node.js, Next.js, React Native, PostgreSQL, Docker
   - Delivered: High-throughput campaign tracking, creator financial ledgers, and cross-platform mobile client.

3. **Pathfinder RAG** (${withBase('/projects/pathfinder')})
   - Domain: AI Retrieval & Semantic Search
   - Location: New York, US
   - Stack: Python, OpenAI, Vector DB, FastAPI, React
   - Delivered: High-accuracy academic document retrieval with semantic embeddings and verifiable citation grounding.

4. **Australian Gov CMS** (${withBase('/projects/upworkcms')})
   - Domain: Public Sector Component CMS
   - Location: Sydney, AU
   - Stack: Puck CMS, Next.js, React, Tailwind CSS
   - Delivered: Visual drag-and-drop component builder for public civic consultation portals.
`;

  return new Response(content, {
    headers: {
      'Content-Type': 'text/plain; charset=utf-8',
      'Cache-Control': 'public, max-age=86400',
    },
  });
};
