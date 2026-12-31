import site from '../data/site.json';

// Google titles for product pages: the name plus what people look up ("Vista V3 dimensions").
// Longest wording first. Each one is only used when the page has every spec it names.
const SIZE: Record<string, string[]> = {
  strollers: ['foldedIn', 'unfoldedIn'],
  'car-seats': ['dimsIn'],
  bassinets: ['dimsIn', 'footprintIn'],
  cribs: ['footprintIn'],
  'high-chairs': ['footprintIn'],
  'travel-cribs': ['dimsIn', 'foldedIn'],
  'bouncers-and-swings': ['dimsIn'],
  wagons: ['foldedIn', 'unfoldedIn'],
};
const MAX = 60;

export function productTitle(category: string, name: string, specs: string[]): { title: string; rawTitle: boolean } {
  const has = (k: string) => specs.includes(k);
  const size = (SIZE[category] ?? []).some(has);
  const weight = has('weightLb') || has('carrierWeightLb');
  const options: string[] = [];
  if (category === 'bassinets' && size && has('weightLimitLb')) options.push('Dimensions & Weight Limit', 'Size & Weight Limit');
  if (category === 'carriers' && has('childWeightLb')) options.push('Weight Limits & Specs', 'Weight Limits');
  if (size && weight) options.push('Dimensions & Weight', 'Size & Weight');
  if (size) options.push('Dimensions');
  if (category === 'car-seats' && has('widthIn')) options.push('Width & Specs');
  options.push('Specs');

  const fits = options.map((o) => `${name} ${o}`);
  const suffix = ` | ${site.name}`.length;
  const branded = fits.find((t) => t.length + suffix <= MAX);
  if (branded && !branded.endsWith(' Specs')) return { title: branded, rawTitle: false };
  // Long names: what's on the page matters more than our name, which Google shows above the title anyway.
  const plain = fits.find((t) => t.length <= MAX);
  if (plain && !plain.endsWith(' Specs')) return { title: plain, rawTitle: true };
  return branded ? { title: branded, rawTitle: false } : { title: plain ?? name, rawTitle: true };
}
