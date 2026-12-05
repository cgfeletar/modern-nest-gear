// Screenshots every built page at phone, tablet and desktop widths so the
// agent (and you) can look at the real page, not just the code.
// Output: .claude/pipeline/screenshots/<page>-<width>.png
import { spawn } from 'node:child_process';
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
const routes = walk('dist').map((f) => f.replace(/^dist/, '').replace(/index\.html$/, '').replace(/\.html$/, '').replace(/(.)\/$/, '$1') || '/');

const server = spawn('npx', ['astro', 'preview', '--port', String(port)], { stdio: 'ignore' });
const base = `http://localhost:${port}`;
for (let i = 0; i < 50; i++) {
  try { await fetch(base); break; } catch { await new Promise((r) => setTimeout(r, 200)); }
}

// Falls back to an installed Google Chrome if Playwright's Chromium is missing.
const browser = await chromium.launch().catch(() => chromium.launch({ channel: 'chrome' }));
const errors = [];
try {
  for (const width of widths) {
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
  }
} finally {
  await browser.close();
  server.kill();
}
console.log(`Saved ${routes.length * widths.length} screenshots to ${out}`);
if (errors.length) { console.log('Problems found:\n' + errors.map((e) => `- ${e}`).join('\n')); process.exitCode = 1; }
