import type { ImageMetadata } from 'astro';
import photos from '../data/photos.json';

// Brand photos we have permission to use (project rule F). The permission lives in src/data/photos.json,
// the file at src/assets/products/<category>/<slug>.jpg. A file with no entry fails the build.
const files = import.meta.glob<ImageMetadata>('../assets/products/**/*.{jpg,jpeg,png,webp}', { eager: true, import: 'default' });
const byProduct = Object.fromEntries(
  Object.entries(files).map(([path, img]) => [path.replace('../assets/products/', '').replace(/\.\w+$/, ''), img]),
);
for (const id of Object.keys(byProduct)) {
  if (!photos.some((p) => p.product === id && p.permission)) throw new Error(`src/assets/products/${id} has no permission recorded in src/data/photos.json`);
}

/** The product's photo and who to credit, or undefined to show the line icon. */
export function productPhoto(id: string) {
  const entry = photos.find((p) => p.product === id);
  const src = byProduct[id];
  return entry && src ? { src, credit: entry.credit } : undefined;
}
