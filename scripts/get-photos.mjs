// Downloads the brand photos listed in src/data/photos.json that aren't in src/assets/products yet.
// Run: node scripts/get-photos.mjs
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname } from 'node:path';

let failed = 0;
for (const { product, image } of JSON.parse(readFileSync('src/data/photos.json', 'utf8'))) {
  const file = `src/assets/products/${product}.jpg`;
  if (existsSync(file)) continue;
  try {
    const res = await fetch(image);
    if (!res.ok || !res.headers.get('content-type')?.startsWith('image/jpeg')) throw new Error(`${res.status} ${res.headers.get('content-type')}`);
    mkdirSync(dirname(file), { recursive: true });
    writeFileSync(file, Buffer.from(await res.arrayBuffer()));
    console.log('saved', file);
  } catch (e) {
    failed++;
    console.error('failed', product, e.message);
  }
}
process.exit(failed ? 1 : 0);
