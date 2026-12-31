// @ts-check
import { defineConfig, fontProviders } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import react from '@astrojs/react';
import { readdirSync, readFileSync } from 'node:fs';

// Sitemap dates: the "last checked" date each product page shows. A category's own
// page shows its newest one. Other pages have no date we can stand behind, so they get none.
/** @type {Map<string, string>} */
const lastmod = new Map();
const productDir = './src/content/products';
for (const cat of readdirSync(productDir)) {
  const dates = readdirSync(`${productDir}/${cat}`).filter((f) => f.endsWith('.json')).map((f) => {
    const date = new Date(JSON.parse(readFileSync(`${productDir}/${cat}/${f}`, 'utf8')).lastChecked).toISOString();
    lastmod.set(`/${cat}/${f.replace('.json', '')}`, date);
    return date;
  });
  if (dates.length) lastmod.set(`/${cat}`, dates.sort()[dates.length - 1]);
}

export default defineConfig({
  site: 'https://modernnestgear.com',
  // URLs have no trailing slash, and pages build as strollers.html (not
  // strollers/index.html), so Netlify serves /strollers directly.
  trailingSlash: 'never',
  build: { format: 'file' },
  // Fonts come from npm (@fontsource), so builds never depend on a font CDN.
  // Astro self-hosts them; no runtime requests to Google.
  fonts: [
    {
      // One weight and no italic: Solway doesn't have an italic, so never set display text in one.
      provider: fontProviders.local(), name: 'Solway', cssVariable: '--font-display', fallbacks: ['Georgia', 'serif'],
      options: { variants: [
        { src: ['./node_modules/@fontsource/solway/files/solway-latin-500-normal.woff2'], weight: 500, style: 'normal' },
      ] },
    },
    {
      provider: fontProviders.local(), name: 'DM Sans', cssVariable: '--font-body', fallbacks: ['system-ui', 'sans-serif'],
      options: { variants: [
        { src: ['./node_modules/@fontsource/dm-sans/files/dm-sans-latin-400-normal.woff2'], weight: 400, style: 'normal' },
        { src: ['./node_modules/@fontsource/dm-sans/files/dm-sans-latin-500-normal.woff2'], weight: 500, style: 'normal' },
      ] },
    },
  ],
  integrations: [
    sitemap({
      filter: (page) => !/\/(404|thanks|search|list)$/.test(page),
      serialize: (item) => ({ ...item, lastmod: lastmod.get(new URL(item.url).pathname) }),
    }),
    react(),
  ],
});
