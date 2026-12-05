import type { APIRoute } from 'astro';

// AI crawlers are allowed by default so the business can be cited in AI answers.
// Change this only if the client decides otherwise.
export const GET: APIRoute = ({ site }) =>
  new Response(`User-agent: *\nAllow: /\nDisallow: /keystatic\n\nSitemap: ${new URL('sitemap-index.xml', site)}\n`, {
    headers: { 'Content-Type': 'text/plain' },
  });
