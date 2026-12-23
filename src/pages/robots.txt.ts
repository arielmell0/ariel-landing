import type { APIRoute } from 'astro';
import { withBase } from '../utils/url';

export const GET: APIRoute = async ({ site }) => {
  const sitemapUrl = new URL(withBase('/sitemap.xml'), site ?? 'https://arielmell0.github.io').href;
  const robots = `User-agent: *
Allow: /

Sitemap: ${sitemapUrl}
`;

  return new Response(robots, {
    headers: {
      'Content-Type': 'text/plain; charset=utf-8',
      'Cache-Control': 'public, max-age=86400',
    },
  });
};
