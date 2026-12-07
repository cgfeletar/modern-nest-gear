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
      provider: fontProviders.local(), name: 'Fraunces', cssVariable: '--font-display', fallbacks: ['Georgia', 'serif'],
      options: { variants: [
        { src: ['./node_modules/@fontsource/fraunces/files/fraunces-latin-400-normal.woff2'], weight: 400, style: 'normal' },
        { src: ['./node_modules/@fontsource/fraunces/files/fraunces-latin-500-normal.woff2'], weight: 500, style: 'normal' },
        { src: ['./node_modules/@fontsource/fraunces/files/fraunces-latin-400-italic.woff2'], weight: 400, style: 'italic' },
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
    sitemap({ filter: (page) => !/\/404$/.test(page) }),
    react(),
  ],
});
