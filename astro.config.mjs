// @ts-check
import { defineConfig, fontProviders } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import react from '@astrojs/react';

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
    sitemap({ filter: (page) => !/\/(404|thanks|search|list)$/.test(page) }),
    react(),
  ],
});
