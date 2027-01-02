// Checks the built site in dist/ for the basics every client site needs.
// Run after `astro build`. Exits 1 on any FAIL so it can gate the pipeline.
//   node scripts/check-site.mjs            during the build
//   node scripts/check-site.mjs --launch   before going live: launch blockers become FAILs
//
// These are structural checks (does it build, do links and forms work, are the
// SEO basics there). They never assert specific copy or images; see CLAUDE.md.
import { readdirSync, readFileSync, existsSync, statSync } from 'node:fs';
import { join } from 'node:path';

const launch = process.argv.includes('--launch');
const dist = 'dist';
const results = [];
const fail = (page, msg) => results.push(['FAIL', page, msg]);
const warn = (page, msg) => results.push(['WARN', page, msg]);
// Fine while building, blocks launch.
const blocker = (page, msg) => (launch ? fail : warn)(page, msg);

const walk = (dir) => readdirSync(dir).flatMap((f) => {
  const p = join(dir, f);
  return statSync(p).isDirectory() ? walk(p) : p.endsWith('.html') ? [p] : [];
});

if (!existsSync(dist)) { console.error('No dist/ folder. Run `npm run build` first.'); process.exit(1); }

// Does an internal link point at something that exists in dist/?
const resolves = (href) => {
  const path = decodeURI(href.split(/[?#]/)[0]).replace(/\/$/, '');
  if (!path) return true; // "/" or "#..."
  return [path, `${path}.html`, `${path}/index.html`].some((p) => existsSync(join(dist, p)) && statSync(join(dist, p)).isFile());
};

// Phrases that make copy read as generated. Warnings only: a human decides.
const copyTells = [
  'nestled', 'elevate', 'elevated', 'seamless', 'seamlessly', 'unlock', 'unleash', 'welcome to',
  "whether you're", 'whether you are', 'one-stop', 'look no further', "in today's", 'delve',
  'embark', 'tapestry', 'testament to', 'passionate about', 'we pride ourselves', 'game-changer',
  'cutting-edge', 'state-of-the-art', 'world-class', 'best-in-class', 'second to none', 'top-notch',
  'experience the difference', 'discover the', 'your trusted partner', 'look and feel your best',
  'crafted with care', 'curated', 'elevating', 'next level', 'take it to the next',
];
const tellPattern = new RegExp(`\\b(${copyTells.map((t) => t.replace(/[-']/g, (c) => `\\${c}`)).join('|')})\\b`, 'gi');
const visibleText = (html) => html
  .replace(/<script[\s\S]*?<\/script>/gi, ' ')
  .replace(/<style[\s\S]*?<\/style>/gi, ' ')
  .replace(/<head[\s\S]*?<\/head>/i, ' ')
  .replace(/<[^>]+>/g, ' ')
  .replace(/&#39;|&rsquo;/g, "'")
  .replace(/\s+/g, ' ');

const pages = walk(dist);
const titles = new Map();
for (const file of pages) {
  const page = file.replace(dist, '') || '/';
  const html = readFileSync(file, 'utf8');
  const noindex = /<meta name="robots" content="[^"]*noindex/.test(html);
  const title = html.match(/<title>([^<]*)<\/title>/)?.[1]?.replace(/&(?:amp|#38|#39);/g, '&').trim();
  const desc = html.match(/<meta name="description" content="([^"]*)"/)?.[1]?.trim();

  // SEO basics
  if (!title) fail(page, 'missing <title>');
  else {
    if (title.length > 60) warn(page, `title is ${title.length} chars (aim for 60 or less)`);
    if (titles.has(title)) fail(page, `duplicate title with ${titles.get(title)}`);
    titles.set(title, page);
  }
  if (!desc) fail(page, 'missing meta description');
  else if (desc.length > 160) warn(page, `description is ${desc.length} chars (aim for 160 or less)`);
  if (!noindex && !html.includes('rel="canonical"')) fail(page, 'missing canonical');
  const h1s = (html.match(/<h1[\s>]/g) || []).length;
  if (h1s !== 1) fail(page, `has ${h1s} <h1> elements (need exactly 1)`);
  for (const img of html.match(/<img\b[^>]*>/g) || []) {
    // Astro writes an empty alt (decorative image) as a bare `alt`, which is valid.
    if (!/\salt(?=[=\s>/])/.test(img)) fail(page, `image without alt: ${img.slice(0, 80)}`);
    if (!/\bwidth=/.test(img) || !/\bheight=/.test(img)) warn(page, `image without width/height (layout shift): ${img.slice(0, 80)}`);
  }
  if (page === '/index.html' && !html.includes('application/ld+json')) fail(page, 'home page has no JSON-LD');

  // Unfinished content
  if (/\[NEED[:\]]/.test(html)) fail(page, 'placeholder content left: [NEED ...]');
  const token = html.match(/\{(?:a|b|gap)\.[\w.]+\}/);
  if (token) fail(page, `a number was never filled in: ${token[0]}`);
  if (/lorem ipsum/i.test(html)) fail(page, 'lorem ipsum left in');
  if (/example\.com/.test(html)) blocker(page, 'example.com still in the page (set `site` in astro.config.mjs)');

  // Links work
  for (const [, href] of html.matchAll(/\s(?:href|src)="(\/(?!\/)[^"]*)"/g)) {
    if (!resolves(href)) fail(page, `broken internal link: ${href}`);
  }
  for (const [, href] of html.matchAll(/href="(tel:[^"]*)"/g)) {
    if (!/^tel:\+\d{8,15}$/.test(href)) fail(page, `malformed phone link: ${href}`);
  }

  // Forms can submit somewhere
  for (const [form] of html.matchAll(/<form\b[^>]*>[\s\S]*?<\/form>/g)) {
    const action = form.match(/\baction="([^"]*)"/)?.[1];
    if (!action) fail(page, 'form has no action, so it sends nowhere');
    else if (action.startsWith('mailto:')) fail(page, 'form posts to mailto:, which fails on most phones');
    else if (action.startsWith('/') && !resolves(action)) fail(page, `form redirects to a missing page: ${action}`);
    if (/data-netlify="true"/.test(form) && !/name="form-name"/.test(form)) fail(page, 'Netlify form is missing its hidden form-name field');
  }

  // Affiliate links (project rule E): marked sponsored, with the disclosure above the first one.
  const sponsored = [...html.matchAll(/<a\b[^>]*rel="[^"]*sponsored[^"]*"[^>]*>/g)];
  if (sponsored.length) {
    const disclosureAt = html.indexOf('data-disclosure');
    if (disclosureAt === -1 || disclosureAt > sponsored[0].index) fail(page, 'retailer link appears before the affiliate disclosure');
  }
  for (const [a] of html.matchAll(/<a\b[^>]*data-track="check_price"[^>]*>/g)) {
    if (!/rel="[^"]*sponsored/.test(a)) fail(page, `retailer link without rel="sponsored": ${a.slice(0, 80)}`);
  }
  // Placeholder spec claims never ship.
  if (/\[(?:A short, sourced|TODO|TBD)/.test(html)) fail(page, 'placeholder copy left in');

  // Copy that reads as generated
  const text = visibleText(html);
  const tells = [...new Set([...text.matchAll(tellPattern)].map((m) => m[0].toLowerCase()))];
  if (tells.length) warn(page, `generic copy: ${tells.map((t) => `"${t}"`).join(', ')}`);
  const dashes = (text.match(/—/g) || []).length;
  if (dashes > 3) warn(page, `${dashes} em dashes (reads as generated; rewrite most of them)`);
}

// Stored prices go stale (project rule J).
const MAX_PRICE_AGE_DAYS = 120;
const productsDir = 'src/content/products';
const jsonFiles = (dir) => readdirSync(dir).flatMap((f) => (statSync(join(dir, f)).isDirectory() ? jsonFiles(join(dir, f)) : f.endsWith('.json') ? [join(dir, f)] : []));
for (const file of jsonFiles(productsDir)) {
  const p = JSON.parse(readFileSync(file, 'utf8'));
  const dates = [p.specs.priceUsd?.asOf, ...(p.addOns ?? []).map((a) => a.asOf)].filter(Boolean).sort();
  if (dates.length && Date.now() - Date.parse(dates[0]) > MAX_PRICE_AGE_DAYS * 864e5) warn(file, `price last seen ${dates[0]}, re-check it`);
}

// Pinterest pins (docs/pins.md). An approved pin posts by itself, so it has to be right.
const pinData = JSON.parse(readFileSync('src/data/pins.json', 'utf8'));
const pinBoards = [...readFileSync('src/lib/pins.ts', 'utf8').match(/boards[^{]*\{([\s\S]*?)\n\}/)[1].matchAll(/: '([^']+)'/g)].map((m) => m[1]);
const isDay = (d) => /^\d{4}-\d{2}-\d{2}$/.test(d) && !Number.isNaN(Date.parse(d));
if (pinData.launchDate !== null && !isDay(pinData.launchDate)) fail('pins.json', 'launchDate should be YYYY-MM-DD or null');
const pinIds = new Set();
for (const p of pinData.pins) {
  const at = `pins.json ${p.id}`;
  const flag = p.approved ? fail : warn; // drafts only warn
  if (pinIds.has(p.id)) fail(at, 'duplicate pin id');
  pinIds.add(p.id);
  if (!pinBoards.includes(p.board)) flag(at, `unknown board "${p.board}"`);
  if (!p.title || p.title.length > 100) flag(at, 'title is missing or over 100 characters');
  if (!p.description || p.description.length > 500) flag(at, 'description is missing or over 500 characters');
  if (!p.path?.startsWith('/') || p.path === '/' || !resolves(p.path)) flag(at, `links to a page that doesn't exist yet: ${p.path}`);
  if (!p.image || !existsSync(join(dist, 'pins', p.image))) flag(at, `missing image public/pins/${p.image}`);
  if (p.postDate ? !isDay(p.postDate) : !(Number.isInteger(p.launchDay) && p.launchDay > 0)) flag(at, 'needs a launchDay (1, 2, 3...) or a postDate (YYYY-MM-DD)');
}

// Site search: every result opens a real page.
if (!existsSync(join(dist, 'search.json'))) fail('/search.json', 'no search index');
else for (const { href } of JSON.parse(readFileSync(join(dist, 'search.json'), 'utf8')).items) if (!resolves(href)) fail('/search.json', `result opens a missing page: ${href}`);

// The saved list and the registry printout read this file, and every item links to its product page.
if (!existsSync(join(dist, 'gear.json'))) fail('/gear.json', 'no product data for the saved list');
else for (const id of Object.keys(JSON.parse(readFileSync(join(dist, 'gear.json'), 'utf8')).items)) if (!resolves(`/${id}`)) fail('/gear.json', `saved item opens a missing page: /${id}`);

if (!existsSync(join(dist, '404.html'))) fail('/', 'no 404 page');
if (!existsSync(join(dist, 'robots.txt'))) fail('/', 'no robots.txt');
if (!existsSync(join(dist, 'sitemap-index.xml'))) fail('/', 'no sitemap');

// Launch blockers: fine during the build, must be done before going live.
if (existsSync('netlify.toml') && readFileSync('netlify.toml', 'utf8').includes('X-Robots-Tag = "noindex"')) blocker('netlify.toml', 'pre-launch noindex header still on');
if (!existsSync('public/og.jpg')) blocker('public/', 'no og.jpg social share image (1200x630)');
const starterFavicon = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#1a1a1a"/></svg>';
if (readFileSync('public/favicon.svg', 'utf8').trim() === starterFavicon) blocker('public/', 'favicon.svg and apple-touch-icon.png are still the starter placeholders');
for (const [level, page, msg] of results) console.log(`${level}  ${page}  ${msg}`);
const fails = results.filter((r) => r[0] === 'FAIL').length;
console.log(`\n${pages.length} pages checked${launch ? ' (launch mode)' : ''}: ${fails} fail, ${results.length - fails} warn`);
process.exit(fails ? 1 : 0);
