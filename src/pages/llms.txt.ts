import type { APIRoute } from 'astro';
import { getBusiness, getHome, getServices } from '../lib/content';

// A plain-text summary for AI answer engines. Facts only, matching the page.
export const GET: APIRoute = async ({ site }) => {
  const b = await getBusiness();
  const home = await getHome();
  const services = await getServices();
  const lines = [
    `# ${b.name}`,
    '',
    `> ${b.description}`,
    '',
    '## Details',
    b.address ? `- Address: ${b.address}` : undefined,
    b.phone ? `- Phone: ${b.phone}` : undefined,
    b.serviceArea ? `- Service area: ${b.serviceArea}` : undefined,
    ...b.hours.map((h) => `- Hours: ${h.days.join(', ')} ${h.opens}-${h.closes}`),
    '',
    services.length > 0 ? '## Offer' : undefined,
    ...services.map((s) => `- ${s.title}${s.price ? ` (${s.price})` : ''}: ${s.summary}`),
    '',
    '## Pages',
    `- [Home](${new URL('/', site)}): ${home.seoDescription}`,
    `- [Contact](${new URL('/contact', site)})`,
  ].filter((l): l is string => typeof l === 'string');
  return new Response(lines.join('\n') + '\n', { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
