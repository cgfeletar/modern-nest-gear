// Screenshots built pages at phone, tablet and desktop widths so the
// agent (and you) can look at the real page, not just the code.
//   npm run screenshots                     one page of each kind
//   npm run screenshots -- terms cribs      only the pages you name
//   npm run screenshots -- --all            every page (slow: before launch, or after a sitewide design change)
// Output: .claude/pipeline/screenshots/<page>-<width>.png
import { execFileSync, spawn } from 'node:child_process';
import { mkdirSync, readdirSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { chromium } from 'playwright';

const widths = [390, 768, 1440];
const out = '.claude/pipeline/screenshots';
const port = 4329;
mkdirSync(out, { recursive: true });

const walk = (dir) => readdirSync(dir).flatMap((f) => {
  const p = join(dir, f);
  return statSync(p).isDirectory() ? walk(p) : p.endsWith('.html') ? [p] : [];
});
const all = walk('dist').map((f) => f.replace(/^dist/, '').replace(/index\.html$/, '').replace(/\.html$/, '').replace(/(.)\/$/, '$1') || '/').sort();

// Pick the pages. With no names, that's every top-level page plus the first one in each folder.
const args = process.argv.slice(2);
const named = args.filter((a) => a !== '--all').map((a) => `/${a.replace(/^\/|\/$/g, '')}`).map((a) => (a === '/home' ? '/' : a));
const missing = named.filter((r) => !all.includes(r));
if (missing.length) { console.error(`No built page at ${missing.join(', ')}. Run the build first, or check the name.`); process.exit(1); }
const folders = new Set();
const oneOfEach = all.filter((r) => {
  const parts = r.split('/').slice(1);
  if (parts.length === 1) return true;
  if (folders.has(parts[0])) return false;
  return folders.add(parts[0]);
});
const routes = args.includes('--all') ? all : named.length ? named : oneOfEach;

const server = spawn('npx', ['astro', 'preview', '--port', String(port)], { stdio: 'ignore' });
const base = `http://localhost:${port}`;
for (let i = 0; i < 50; i++) {
  try { await fetch(base); break; } catch { await new Promise((r) => setTimeout(r, 200)); }
}

// Falls back to an installed Google Chrome if Playwright's Chromium is missing.
const browser = await chromium.launch().catch(() => chromium.launch({ channel: 'chrome' }));
const errors = [];
try {
  await Promise.all(widths.map(async (width) => {
    const page = await browser.newPage({ viewport: { width, height: 900 } });
    let current = '/';
    // The 404 page answers with status 404 on purpose, so its console error is expected.
    page.on('console', (m) => m.type() === 'error' && !current.includes('404') && errors.push(`${current}: ${m.text()} (${width}px)`));
    for (const route of routes) {
      current = route;
      await page.goto(base + route, { waitUntil: 'networkidle' });
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
      if (overflow) errors.push(`${route} scrolls sideways at ${width}px`);
      const name = (route.replace(/\//g, '-').replace(/^-|-$/g, '') || 'home');
      await page.screenshot({ path: join(out, `${name}-${width}.png`), fullPage: true });
    }
    await page.close();
  }));
} finally {
  await browser.close();
  server.kill();
  // Astro's preview keeps running after its parent exits, so stop it by name too.
  try { execFileSync('npx', ['astro', 'preview', 'stop'], { stdio: 'ignore' }); } catch { /* already stopped */ }
}
console.log(`Saved ${routes.length * widths.length} screenshots (${routes.length} of ${all.length} pages) to ${out}`);
if (errors.length) { console.log('Problems found:\n' + errors.map((e) => `- ${e}`).join('\n')); process.exitCode = 1; }
