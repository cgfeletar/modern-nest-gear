import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { createReader } from '@keystatic/core/reader';
import keystaticConfig from '../../keystatic.config';

const reader = createReader(process.cwd(), keystaticConfig);

// The social share image. Base.astro and the JSON-LD only point at it when it exists.
export const ogImagePath = existsSync(join(process.cwd(), 'public/og.jpg')) ? '/og.jpg' : undefined;

// Country calling codes for tel: links. Add a line for a new country.
const callingCodes: Record<string, string> = { US: '1', CA: '1', GB: '44', IE: '353', AU: '61', NZ: '64' };

// tel: links need the international form (+15035550123). The visible number keeps
// the client's formatting so it matches their Google Business Profile exactly.
export function toTelHref(phone: string, country = 'US') {
  if (!phone) return '';
  const digits = phone.replace(/\D/g, '');
  if (phone.trim().startsWith('+')) return `tel:+${digits}`;
  const code = callingCodes[country.toUpperCase()] ?? '1';
  // Drop a national prefix the number already carries: "1" in North America, a trunk "0" elsewhere.
  const national = code === '1' ? digits.replace(/^1(?=\d{10}$)/, '') : digits.replace(/^0/, '');
  return `tel:+${code}${national}`;
}

export async function getBusiness() {
  const b = await reader.singletons.business.readOrThrow();
  const address = [b.street, b.city, [b.region, b.postalCode].filter(Boolean).join(' ')].filter(Boolean).join(', ');
  const telHref = toTelHref(b.phone, b.country);
  const socials = b.socials.filter((s): s is string => Boolean(s));
  return { ...b, socials, address, telHref };
}

export async function getHome() {
  return reader.singletons.home.readOrThrow();
}

export async function getServices() {
  const all = await reader.collections.services.all();
  return all.map((s) => ({ slug: s.slug, ...s.entry })).sort((a, b) => (a.order ?? 0) - (b.order ?? 0));
}

export type Business = Awaited<ReturnType<typeof getBusiness>>;
