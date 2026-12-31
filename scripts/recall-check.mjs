// Weekly recall check. Compares new CPSC and NHTSA recalls with the products on the site and opens
// a GitHub issue for each possible match. It never changes the site: a person confirms the match first.
//   node scripts/recall-check.mjs             print matches from the last 60 days, open nothing
//   node scripts/recall-check.mjs --days 365  look further back
//   node scripts/recall-check.mjs --open      open issues (GitHub Actions does this every Monday)
// Any source that fails or looks empty makes the run fail, so silence never means "we couldn't check".
import { spawn } from 'node:child_process';
import { mkdtempSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { createInterface } from 'node:readline';
import { pathToFileURL } from 'node:url';

const DAY = 86400000;
const LABEL = 'recall-check';
const CPSC = 'https://www.saferproducts.gov/RestWebServices/Recall?format=json';
const NHTSA = 'https://static.nhtsa.gov/odi/ffdd/rcl/FLAT_RCL_POST_2010.zip';

// "LÍLLÉbaby" and "Lillebaby" should match, and so should "Pockit+" and "Pockit".
export const plain = (s) => ` ${String(s ?? '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/['’]/g, '').replace(/[^a-z0-9]+/g, ' ').trim()} `;
const has = (text, phrase) => phrase.trim() !== '' && text.includes(plain(phrase));

// Names a recall may use for the same brand.
const ALSO = { 'BOB Gear': ['BOB'], 'Delta Children': ['Delta Enterprise'], 'Happiest Baby': ['SNOO'], 'OXO Tot': ['OXO'], 'Guava Family': ['Guava'], 'Newton Baby': ['Newton'], 'Baby Jogger': ['BabyJogger'], 'Maxi-Cosi': ['Dorel Juvenile'], Cosco: ['Dorel Juvenile'], DaVinci: ['Bexco', 'Million Dollar Baby'], Babyletto: ['Bexco', 'Million Dollar Baby'], Namesake: ['Bexco', 'Million Dollar Baby'], 'Nursery Works': ['Bexco', 'Million Dollar Baby'], Chicco: ['Artsana'], Joolz: ['Milk Design'], Ingenuity: ['Kids2', 'Kids II'], HALO: ['Halo Innovations'], 'Skip Hop': ['SkipHop'], Tula: ['Baby Tula'] };
// Brands like IKEA and Thule sell plenty that isn't baby gear, so CPSC recalls must mention some.
const GEAR = /\b(strollers?|joggers?|carriages?|prams?|cribs?|bassinets?|cradles?|playards?|play yards?|sleepers?|bedside|high ?chairs?|booster|hook on|table chairs?|car seats?|infant seats?|child seats?|carriers?|wraps?|slings?|adapters?|wagons?|monitors?|swings?|bouncers?|rockers?|infants?|bab(y|ies)|toddlers?|newborns?|nursery)\b/;
// Words that say what a thing is, not which one it is.
const COMMON = new Set('baby infant toddler kid kids child stroller car seat crib cribs mini bassinet sleeper stand carrier wrap sling chair high highchair booster convertible all in one the with and for series smart classic original first version set tray harness bedside portable folding travel rotating backless highback back stage mode way kit bed conversion white slate beech double single plus next max pro lite slim connected swivel compact fold open premier complete new linen ring basics hip playard cradle infantseat base bundle nest'.split(' '));

/** The parts of a model name that pick it out: "KeyFit 30" gives "keyfit". */
export const modelWords = (p) => {
  const brand = plain(p.brand).trim().split(' ');
  return plain(p.model.replace(/\(.*?\)/g, ' ')).trim().split(' ').filter((w) => w.length > 2 && !COMMON.has(w) && !brand.includes(w) && !/^\d+$/.test(w));
};

/** Which products a recall might cover. `likely` names a model; otherwise only the brand matched. */
export function match(recall, products) {
  const who = plain([recall.title, ...recall.names, ...recall.firms].join(' | '));
  const all = plain([who, recall.about].join(' | '));
  if (recall.source === 'CPSC' && !GEAR.test(all)) return { likely: [], brand: [] };
  const sameBrand = products.filter((p) => [p.brand, ...(ALSO[p.brand] ?? [])].some((b) => has(who, b)));
  const likely = sameBrand.filter((p) => modelWords(p).some((w) => has(all, w)));
  return { likely, brand: sameBrand.filter((p) => !likely.includes(p)) };
}

/** True when the product's page already covers this recall. */
export const covered = (recall, p) => {
  const page = JSON.stringify(p.recall).toLowerCase();
  const id = recall.id.toLowerCase();
  // NHTSA writes 24C002000; our notes write 24C002, 24C-002 or link to the PDF.
  if (recall.source === 'NHTSA') return page.replace(/-/g, '').includes(id.slice(0, 6));
  return page.includes(recall.url.toLowerCase());
};

const loadProducts = () => {
  const root = 'src/content/products';
  return readdirSync(root).flatMap((c) => readdirSync(join(root, c)).filter((f) => f.endsWith('.json')).map((f) => ({ ...JSON.parse(readFileSync(join(root, c, f), 'utf8')), path: `${c}/${f.slice(0, -5)}` })));
};

async function get(url) {
  let last;
  for (let i = 0; i < 4; i++) {
    if (i) await new Promise((r) => setTimeout(r, 5000 * 2 ** i));
    try {
      const res = await fetch(url, { headers: { 'User-Agent': 'Mozilla/5.0 (compatible; ModernNestGear recall check; +https://modernnestgear.com)' }, signal: AbortSignal.timeout(180000) });
      if (res.ok) return res;
      last = new Error(`${new URL(url).hostname} answered ${res.status}`);
    } catch (e) { last = new Error(`${new URL(url).hostname}: ${e.message}`); }
  }
  throw last;
}

const list = (xs) => (xs ?? []).map((x) => x.Name ?? '').filter(Boolean);
export const fromCpsc = (r) => ({
  source: 'CPSC', id: String(r.RecallNumber || r.RecallID), date: r.RecallDate.slice(0, 10), url: r.URL, title: r.Title ?? '',
  names: [...list(r.Products), ...(r.Products ?? []).map((p) => p.Model).filter(Boolean)],
  firms: [...list(r.Manufacturers), ...list(r.Importers), ...list(r.Distributors)],
  about: [r.Description, ...list(r.Hazards)].filter(Boolean).join(' '),
});

async function cpsc(since) {
  // By publish date, so an older recall that was expanded or re-announced comes back too.
  const get1 = async (key) => (await get(`${CPSC}&${key}=${since}`)).json();
  const rows = [...await get1('RecallDateStart'), ...await get1('LastPublishDateStart')];
  if (!rows.length) throw new Error(`CPSC sent no recalls at all since ${since}, which can't be right`);
  return [...new Map(rows.filter((r) => r.URL && r.RecallDate).map((r) => [r.URL, fromCpsc(r)])).values()];
}

// Tab-separated, no header row. Columns are described in RCL.txt next to the zip on static.nhtsa.gov.
const COL = { campaign: 1, make: 2, model: 3, component: 6, maker: 7, type: 10, received: 15, created: 16, defect: 19, consequence: 20 };
const ymd = (s) => (/^\d{8}$/.test(s ?? '') ? `${s.slice(0, 4)}-${s.slice(4, 6)}-${s.slice(6)}` : '');

async function nhtsa(since) {
  const zip = join(mkdtempSync(join(tmpdir(), 'rcl-')), 'rcl.zip');
  writeFileSync(zip, Buffer.from(await (await get(NHTSA)).arrayBuffer()));
  const unzip = spawn('unzip', ['-p', zip], { stdio: ['ignore', 'pipe', 'inherit'] });
  const done = new Promise((ok, no) => { unzip.on('error', no); unzip.on('close', (c) => (c ? no(new Error(`unzip failed (${c})`)) : ok())); });
  done.catch(() => {});
  unzip.stdout.setEncoding('latin1');
  const found = new Map();
  let seats = 0;
  let newest = '';
  for await (const line of createInterface({ input: unzip.stdout, crlfDelay: Infinity })) {
    const c = line.split('\t');
    const date = ymd(c[COL.received]) || ymd(c[COL.created]);
    if (date > newest) newest = date;
    if (c[COL.type] !== 'C') continue; // C = child seats
    seats++;
    if (date < since && ymd(c[COL.created]) < since) continue;
    const id = c[COL.campaign];
    const r = found.get(id) ?? { source: 'NHTSA', id, date, url: `https://www.nhtsa.gov/recalls?nhtsaId=${id}`, title: `${c[COL.make]} child seat recall ${id}`, names: [], firms: [c[COL.maker]], about: `${c[COL.defect]} ${c[COL.consequence]}` };
    const name = `${c[COL.make]} ${c[COL.model]}`;
    if (!r.names.includes(name)) r.names.push(name);
    found.set(id, r);
  }
  await done;
  // If NHTSA moves a column or stops updating the file, say so instead of reporting "nothing found".
  if (seats < 50) throw new Error(`NHTSA's file has only ${seats} child seat rows, so its layout may have changed`);
  if (newest < new Date(Date.now() - 45 * DAY).toISOString().slice(0, 10)) throw new Error(`NHTSA's newest recall is from ${newest || 'an unreadable date'}, so the file may have stopped updating`);
  return [...found.values()];
}

async function github(path, options = {}) {
  const res = await fetch(`https://api.github.com/repos/${process.env.GITHUB_REPOSITORY}${path}`, { ...options, headers: { Authorization: `Bearer ${process.env.GITHUB_TOKEN}`, Accept: 'application/vnd.github+json' }, body: options.body && JSON.stringify(options.body) });
  if (!res.ok) throw new Error(`GitHub answered ${res.status} for ${path}: ${(await res.text()).slice(0, 200)}`);
  return res.json();
}

const mark = (r) => `<!-- recall:${r.source}-${r.id} -->`;
// Recall text comes from outside, so it can't tag people or add its own formatting.
const clean = (s, n = 900) => String(s).replace(/[<>@`[\]*_#|]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, n);
const row = (p) => `- [ ] ${p.name}: https://modernnestgear.com/${p.path}`;

const issue = (r, m) => ({
  title: clean(`${m.likely.length ? 'Possible recall match' : 'Recall from a brand we list'}: ${r.title}`, 200),
  labels: [LABEL],
  assignees: [process.env.GITHUB_REPOSITORY_OWNER],
  body: [
    mark(r), `**${r.source} recall ${clean(r.id)}**, ${r.date}`, r.url, '', `Products named: ${clean(r.names.join('; '), 500)}`, '', clean(r.about), '',
    m.likely.length ? '**The recall names a model like these. Check them first:**' : '**Only the brand matched.** Check that none of its products on the site are covered:',
    ...(m.likely.length ? m.likely : m.brand).map(row), '',
    ...(m.likely.length && m.brand.length ? [`Also from this brand, but not named: ${m.brand.map((p) => p.name).join(', ')}.`, ''] : []),
    '**Next**', '- If one is covered, ask Claude to add the recall to its page (`docs/adding-products.md`, step 2).', '- If none are, close this issue. It won\'t be opened again.',
  ].join('\n'),
});

async function main() {
  const arg = (n) => { const i = process.argv.indexOf(n); return i > 0 ? process.argv[i + 1] : undefined; };
  const days = Number(arg('--days') ?? 60);
  if (!(days > 0)) throw new Error('--days needs a number');
  const since = new Date(Date.now() - days * DAY).toISOString().slice(0, 10);
  const products = loadProducts();
  // One source being down shouldn't hide what the other one found.
  const results = await Promise.allSettled([cpsc(since), nhtsa(since)]);
  const recalls = results.flatMap((r) => r.value ?? []);
  const hits = recalls.map((r) => {
    const m = match(r, products);
    return { r, m: { likely: m.likely.filter((p) => !covered(r, p)), brand: m.brand }, named: m.likely.length };
  }).filter(({ m, named }) => m.likely.length || (!named && m.brand.length));

  let opened = 0;
  if (process.argv.includes('--open')) {
    const old = [];
    for (let page = 1; ; page++) {
      const batch = await github(`/issues?state=all&labels=${LABEL}&per_page=100&page=${page}`);
      old.push(...batch);
      if (batch.length < 100) break;
    }
    for (const { r, m } of hits) {
      if (old.some((i) => i.body?.includes(mark(r)))) continue;
      await github('/issues', { method: 'POST', body: issue(r, m) });
      opened++;
    }
  }
  for (const { r, m } of hits) console.log(`${m.likely.length ? 'MODEL' : 'BRAND'}  ${r.source} ${r.id} ${r.date}  ${r.title}\n       Named: ${clean(r.names.join('; '), 600)}\n       ${clean(r.about, 700)}\n       On the site: ${(m.likely.length ? m.likely : m.brand).map((p) => p.path).join(', ')}`);
  const count = (i) => results[i].value?.length ?? 'failed';
  console.log(`Since ${since}: ${count(0)} CPSC recalls and ${count(1)} NHTSA child seat recalls checked against ${products.length} products. ${hits.length} to look at, ${opened} new issues opened.`);
  const failed = results.filter((r) => r.status === 'rejected');
  if (failed.length) throw new Error(failed.map((r) => r.reason.message).join('; '));
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? '').href) main().catch((e) => { console.error(`Recall check failed: ${e.message}`); process.exit(1); });
