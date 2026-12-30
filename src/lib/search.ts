// Site search. The index is built by src/pages/search.json.ts and ranked here, in the browser.

export type Kind = 'category' | 'view' | 'list' | 'fit' | 'compare' | 'guide' | 'product';
export interface Item {
  kind: Kind;
  title: string;
  href: string;
  /** The small line under the title. */
  meta: string;
  /** What the title is matched on, when it isn't the title itself. */
  match?: string;
  /** Other words that should find this, like "carseat" or "booster". They count for less. */
  also?: string;
  /** Products on this page, as positions in `items`. */
  has?: number[];
  /** Position in `icons`. */
  icon?: number;
  /** An older or discontinued product: sorts after current ones. */
  old?: boolean;
}
export interface Index { icons: string[]; items: Item[] }
export interface Result { item: Item; meta: string; score: number }
export interface Group { name: string; results: Result[] }

/** Lowercase words with accents gone: "BabyBjörn Mini" is ["babybjorn", "mini"]. */
export const words = (s: string) => s.normalize('NFD').replace(/[\u0300-\u036f'’]/g, '').toLowerCase().match(/[a-z0-9]+/g) ?? [];

// Used when they match something, ignored when they don't.
const OPTIONAL = new Set('a all an and are baby best can compare comparison fit fits for good in my of on or that the to top versus vs what which with'.split(' '));
const BOOST: Record<Kind, number> = { category: 0.5, list: 0.45, view: 0.35, fit: 0.25, compare: 0.2, guide: 0.1, product: 0 };

/** One typo: a letter added, dropped, changed, or swapped with its neighbor. */
function near(a: string, b: string) {
  if (Math.abs(a.length - b.length) > 1) return false;
  let i = 0;
  while (i < a.length && a[i] === b[i]) i++;
  const [x, y] = [a.slice(i), b.slice(i)];
  return x.slice(1) === y.slice(1) || x === y.slice(1) || x.slice(1) === y
    || (x.length > 1 && x[0] === y[1] && x[1] === y[0] && x.slice(2) === y.slice(2));
}

/** How well one typed word matches a set of words, 0 to 1. */
function hit(set: string[], token: string, typos: boolean, typing = true) {
  const stem = token.length > 3 && /[^s]s$/.test(token) ? token.slice(0, -1) : token;
  // A short word that's finished has to match whole, so the "car" in "car seat" isn't "carriers".
  if (!typing && token.length < 4) return set.includes(token) ? 1 : 0;
  let best = 0;
  for (const w of set) {
    if (w === token || w === stem || w === `${stem}s`) return 1;
    if (w.startsWith(stem)) best = Math.max(best, 0.85);
    else if (stem.length > 2 && w.includes(stem)) best = Math.max(best, 0.5);
    else if (typos && token.length > 3 && (near(token, w) || near(token, w.slice(0, token.length)))) best = Math.max(best, 0.4);
  }
  return best;
}

export function createSearch({ items }: Index) {
  const rows = items.map((item) => {
    const title = words(item.match ?? item.title);
    const also = words(item.also ?? '');
    return { item, title, joined: title.join(''), also, alsoJoined: also.join('') };
  });

  /** `loose` forgives a typo, or a word that isn't on the site at all. */
  function run(query: string, loose?: 'typo' | 'word') {
    const typos = loose !== undefined;
    const typed = words(query);
    let need = typed.filter((t) => !OPTIONAL.has(t));
    const extra = need.length ? typed.filter((t) => OPTIONAL.has(t)) : [];
    if (!need.length) need = typed;
    const together = typed.join('');

    const last = typed.at(-1);
    const base = rows.map(({ title, joined, also, alsoJoined }) => {
      const inTitle = need.map((t) => hit(title, t, typos, t === last));
      // "keyfit30" and "yoyo 5" find "KeyFit 30" and "YOYO5".
      const whole = together.length > 3 && joined.includes(together);
      const named = whole || inTitle.every(Boolean);
      const any = need.map((t, i) => Math.max(inTitle[i], hit(also, t, typos, t === last) * 0.5));
      // "all in one" as a phrase, not a stray "one".
      const phrase = typed.length > 1 && together.length > 5 && alsoJoined.includes(together);
      const enough = loose === 'word' ? any.filter(Boolean).length >= Math.max(1, any.length / 2) : any.every(Boolean);
      if (!named && !phrase && !enough) return { score: 0, named: false, exact: false, some: false };
      const avg = (ns: number[]) => ns.reduce((a, b) => a + b, 0) / ns.length;
      const bonus = extra.filter((t) => hit([...title, ...also], t, false) === 1).length * 0.1;
      const cover = named ? 0.2 * Math.min(1, typed.length / title.length) : 0;
      return {
        score: Math.max(whole ? 0.95 : 0, phrase ? 0.85 : 0, avg(any)) + cover + bonus,
        named,
        exact: inTitle.every((n) => n === 1),
        some: whole || inTitle.some(Boolean),
      };
    });

    const found = rows.flatMap(({ item }, i) => {
      let { score } = base[i];
      let meta = item.meta;
      // A page also counts when one product on it matches, and says which.
      let on: number | undefined;
      for (const p of item.has ?? []) if (base[p].some && base[p].score > (on === undefined ? 0 : base[on].score)) on = p;
      if (on !== undefined && base[on].score * 0.55 > score) {
        score = base[on].score * 0.55;
        meta = `Includes ${items[on].title}`;
      }
      if (!score) return [];
      return [{ item, meta, includes: meta !== item.meta, score: score + BOOST[item.kind] - (item.old ? 0.1 : 0), i }];
    }).sort((a, b) => b.score - a.score || a.item.title.localeCompare(b.item.title));

    const products = found.filter((r) => r.item.kind === 'product');
    const pages = found.filter((r) => r.item.kind !== 'product');
    const gear = found.filter((r) => ['category', 'view'].includes(r.item.kind));
    // "car seat" is after the car seat pages. "nuna pipa" is after a product.
    const sure = gear.some((r) => base[r.i].exact);
    const pagesFirst = sure || gear.some((r) => base[r.i].named) || (gear.length > 0 && !products.some((r) => base[r.i].named));
    // On a broad search, a list that only happens to include one match is noise.
    return { products, pages: pagesFirst ? pages.filter((r) => !r.includes) : pages, pagesFirst, sure };
  }

  return (query: string) => {
    if (!words(query).length) return { groups: [], short: [], total: 0 };
    let r = run(query);
    for (const loose of ['typo', 'word'] as const) if (!r.products.length && !r.pages.length) r = run(query, loose);
    const products = { name: 'Products', results: r.products as Result[] };
    const pages = { name: 'Pages', results: r.pages as Result[] };
    const order = r.pagesFirst ? [pages, products] : [products, pages];
    const cap = (g: Group) => (g === pages ? (r.pagesFirst ? 7 : 5) : r.sure ? 0 : r.pagesFirst ? 4 : 5);
    const full = (gs: Group[]) => gs.filter((g) => g.results.length > 0);
    return {
      /** Everything, for the results page. */
      groups: full(order),
      /** The first few of each, for the dropdown. */
      short: full(order.map((g) => ({ ...g, results: g.results.slice(0, cap(g)) }))),
      total: r.products.length + r.pages.length,
    };
  };
}

let loading: Promise<{ index: Index; search: ReturnType<typeof createSearch> }> | undefined;
/** Fetches the index once, the first time someone uses the search. */
export function loadSearch() {
  loading ??= fetch('/search.json').then(async (res) => {
    if (!res.ok) throw new Error(`search.json: ${res.status}`);
    const index: Index = await res.json();
    return { index, search: createSearch(index) };
  }).catch((e) => { loading = undefined; throw e; });
  return loading;
}

/** One result as a link: icon, title, small line. */
export function resultLink({ item, meta }: Pick<Result, 'item' | 'meta'>, icons: string[]) {
  const a = document.createElement('a');
  a.href = item.href;
  a.className = 'result';
  const pic = document.createElement('span');
  pic.className = 'result-icon';
  if (item.icon !== undefined) {
    const img = new Image(36, 36);
    img.src = icons[item.icon];
    img.alt = '';
    pic.append(img);
  }
  const text = document.createElement('span');
  text.className = 'result-text';
  for (const [cls, s] of [['result-title', item.title], ['result-meta', meta]]) {
    const el = document.createElement('span');
    el.className = cls;
    el.textContent = s;
    text.append(el);
  }
  a.append(pic, text);
  return a;
}
