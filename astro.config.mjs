// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import react from '@astrojs/react';
import markdoc from '@astrojs/markdoc';
import keystatic from '@keystatic/astro';

// Keystatic's editor needs a server, so it only loads in `astro dev`.
// The production site stays fully static. See docs/client-editing.md to turn on
// editing for the client after launch.
const isDev = process.argv.includes('dev');

export default defineConfig({
  // Set to the client's real domain before launch. Canonicals, the sitemap and
  // JSON-LD all read from this.
  site: 'https://www.example.com',
  // URLs have no trailing slash, and pages build as contact.html (not
  // contact/index.html), so Netlify serves /contact directly instead of
  // redirecting to /contact/. Canonicals and the sitemap match what's served.
  trailingSlash: 'never',
  build: { format: 'file' },
  // Self-hosted web fonts (downloaded at build, no Google request at runtime).
  // Fill from DESIGN.md, then add <Font cssVariable="--font-display" preload />
  // (and the body one) in src/layouts/Base.astro and delete the matching
  // fallback lines in src/styles/tokens.css. Example:
  //   import { fontProviders } from 'astro/config';
  //   fonts: [
  //     { provider: fontProviders.google(), name: 'Fraunces', cssVariable: '--font-display', weights: [400, 700], fallbacks: ['Georgia', 'serif'] },
  //     { provider: fontProviders.google(), name: 'Source Sans 3', cssVariable: '--font-body', weights: [400, 600], fallbacks: ['system-ui', 'sans-serif'] },
  //   ],
  integrations: [
    // The thank-you page is noindex, so keep it out of the sitemap too.
    sitemap({ filter: (page) => !/\/(thanks|404)$/.test(page) }),
    react(),
    markdoc(),
    ...(isDev ? [keystatic()] : []),
  ],
});
