// Every category's spec fields, in one place. The product schema, the spec
// sheet, the category table, filters and "best for" rules all read from here.

export type SpecType = 'number' | 'range' | 'dims' | 'bool' | 'text';
export type Unit = 'lb' | 'in' | 'ft' | 'hours' | 'years' | 'min' | 'usd';

export interface SpecField {
  key: string;
  label: string;
  group: string;
  type: SpecType;
  unit?: Unit;
  /** For dims: what the three numbers are, e.g. "L × W × H". */
  dims?: string;
  /** A size that can go in any way round (a folded stroller in a trunk). Makers list the sides in different orders,
   *  so we show the longest first, and the size filter tries it every way. */
  anyWay?: boolean;
  /** Shown as a column in the category table (in this order). */
  table?: boolean;
  /** Short column label for the table. */
  short?: string;
  /** For a stat card on the product page. */
  stat?: boolean;
  /** Subtypes this spec makes sense for. Others don't show an empty row for it. */
  only?: string[];
  /** Leave the empty row out when this yes/no spec is "no" (a facing-out minimum on a carrier that never faces out). */
  unless?: string;
}

export interface Rule {
  spec: string;
  /** `match` looks for a pattern in a text spec. */
  op: 'gte' | 'lte' | 'eq' | 'match';
  value: number | boolean | string;
  /** Which number of a size or range to check (0 is the low end of a range). Otherwise ranges use the top. */
  dim?: number;
}

/** A quick-filter chip: one rule, any of several rules, or a subtype. */
export interface Filter extends Partial<Rule> {
  id: string;
  label: string;
  any?: Rule[];
  subtype?: string;
}

/** One choice in the phone "Sort by" menu. Left out on pages without that column. */
export interface SortOption { spec: string; dir: 'asc' | 'desc'; label: string }

/** A slice of a category with its own page, like single or double strollers.
 *  A product can sit in more than one view. */
export interface View {
  /** The browser tab and Google title, in words people search. 41 characters at most. The page heading stays as is. */
  searchTitle?: string;
  slug: string;
  name: string;
  /** Short label for cards and breadcrumbs. */
  short: string;
  intro: string;
  includes: (p: { subtype: string; specs: Record<string, { value: unknown }> }) => boolean;
  /** The six specs on this view's phone cards, when the category's own six don't suit it. */
  card?: string[];
  /** Table columns this view moves up front, after the first three. */
  lead?: string[];
  /** Show one spec in place of another here, like the two-seat weight on the double page.
   *  Subtypes in `except` already mean it that way and keep their own number. No value shows as a dash. */
  swap?: { spec: string; from: string; short: string; except?: string[] }[];
}

/** Product types with their own line drawing, `src/assets/icons/<category>-<icon>.svg`.
 *  Types not listed use the category's drawing. `name` is for alt text.
 *  `only` limits a drawing to products whose name matches, since not every sling has rings. */
export const typeIcons: Record<string, Record<string, { icon: string; name: string; only?: RegExp }>> = {
  strollers: { Double: { icon: 'double', name: 'double stroller' } },
  'car-seats': {
    Convertible: { icon: 'convertible', name: 'convertible car seat' },
    'All-in-one': { icon: 'convertible', name: 'convertible car seat' },
    Booster: { icon: 'booster', name: 'booster seat' },
  },
  carriers: {
    Wrap: { icon: 'wrap', name: 'wrap carrier' },
    Sling: { icon: 'sling', name: 'ring sling', only: /ring sling/i },
    'Hip seat': { icon: 'hip-seat', name: 'hip seat carrier' },
  },
};

export interface Category {
  /** The browser tab and Google title, in words people search. 41 characters at most. The page heading stays as is. */
  searchTitle?: string;
  slug: string;
  name: string;
  singular: string;
  plural: string;
  intro: string;
  subtypes: string[];
  /** The types are already full names ("Swing"), so labels don't add the singular after them ("Swing bouncer or swing"). */
  typeIsName?: boolean;
  fields: SpecField[];
  filters: Filter[];
  /** The six specs on each phone card, in order, two to a row. Pick table columns most products fill. */
  card: string[];
  defaultSort: { spec: string; dir: 'asc' | 'desc' };
  /** The "Sort by" menu on phones, where there are no column headers to tap. Price is added for every category. */
  sorts: SortOption[];
  glossary: { term: string; text: string }[];
  views?: View[];
  /** Heading above the view cards on the category hub. */
  viewsHeading?: string;
  /** Who publishes recalls for this kind of product. */
  recallAgency?: 'CPSC' | 'NHTSA';
}

const f = (key: string, label: string, group: string, type: SpecType, extra: Partial<SpecField> = {}): SpecField => ({ key, label, group, type, ...extra });

/** Shown in every category. The price is the brand's list price on a date, never a live price (project rule J). */
export const PRICE_GROUP = 'Price and version';
const common: SpecField[] = [
  f('priceUsd', 'List price', PRICE_GROUP, 'number', { unit: 'usd', table: true, short: 'List price' }),
  f('releasedYear', 'This version came out', PRICE_GROUP, 'number', { table: true, short: 'This version' }),
  f('lineSinceYear', 'First one came out', PRICE_GROUP, 'number', { table: true, short: 'Line since' }),
  f('replaces', 'Replaced', PRICE_GROUP, 'text'),
  f('whatChanged', 'What changed', PRICE_GROUP, 'text'),
  f('status', 'Still current?', PRICE_GROUP, 'text', { table: true, short: 'Status' }),
];

const base: Category[] = [
  {
    slug: 'strollers',
    searchTitle: 'Stroller Comparison: Size, Weight & Price',
    name: 'Strollers',
    singular: 'stroller',
    plural: 'strollers',
    intro: 'Every spec we could source, and a link to where each number came from. Filter by what actually limits you: your trunk, your height, your stairs.',
    subtypes: ['Full-size', 'Compact', 'Travel', 'Jogging', 'All-terrain', 'Single to double', 'Double'],
    fields: [
      f('weightLb', 'Stroller weight', 'Weight and limits', 'number', { unit: 'lb', table: true, short: 'Weight', stat: true }),
      f('seatLimitLb', 'Seat weight limit', 'Weight and limits', 'number', { unit: 'lb', table: true, short: 'Seat limit', stat: true }),
      f('basketLimitLb', 'Basket weight limit', 'Weight and limits', 'number', { unit: 'lb', table: true, short: 'Basket limit', stat: true }),
      f('childHeightMaxIn', 'Child height limit', 'Weight and limits', 'number', { unit: 'in', table: true, short: 'Child height max' }),
      f('weightDoubleLb', 'Weight with two seats', 'Weight and limits', 'number', { unit: 'lb', only: ['Single to double'] }),
      f('weightIncludes', 'What the weight counts', 'Weight and limits', 'text'),
      f('ageRange', 'Age range', 'Weight and limits', 'text', { table: true, short: 'Age range' }),
      f('flatForNewborn', 'Newborn use', 'Weight and limits', 'text'),
      f('foldedIn', 'Folded size', 'Size and fit', 'dims', { unit: 'in', dims: 'L × W × H', anyWay: true, table: true, short: 'Folded', stat: true }),
      f('unfoldedIn', 'Unfolded size', 'Size and fit', 'dims', { unit: 'in', dims: 'L × W × H', table: true, short: 'Unfolded' }),
      f('handlebarMinIn', 'Handlebar height, lowest', 'Size and fit', 'number', { unit: 'in', table: true, short: 'Handlebar min' }),
      f('handlebarMaxIn', 'Handlebar height, highest', 'Size and fit', 'number', { unit: 'in', table: true, short: 'Handlebar max', stat: true }),
      f('seatWidthIn', 'Seat width', 'Size and fit', 'number', { unit: 'in', table: true, short: 'Seat width' }),
      f('seatBackIn', 'Seat back height', 'Size and fit', 'number', { unit: 'in' }),
      f('basketSize', 'Basket size', 'Size and fit', 'text', { table: true, short: 'Basket size' }),
      f('frontWheelIn', 'Front wheels', 'Wheels and ride', 'number', { unit: 'in', table: true, short: 'Front wheels', stat: true }),
      f('rearWheelIn', 'Rear wheels', 'Wheels and ride', 'number', { unit: 'in', table: true, short: 'Rear wheels', stat: true }),
      f('wheels', 'Tires', 'Wheels and ride', 'text', { table: true, short: 'Tires' }),
      f('suspension', 'Suspension', 'Wheels and ride', 'text', { table: true, short: 'Suspension' }),
      f('brakes', 'Brakes', 'Wheels and ride', 'text'),
      f('recline', 'Recline', 'Seat and canopy', 'text', { table: true, short: 'Recline' }),
      f('reversibleSeat', 'Seat faces you or out', 'Seat and canopy', 'bool', { table: true, short: 'Reversible seat' }),
      f('harness', 'Harness', 'Seat and canopy', 'text'),
      f('canopy', 'Canopy', 'Seat and canopy', 'text'),
      f('oneHandFold', 'One-hand fold', 'Fold and travel', 'bool', { table: true, short: 'One-hand fold' }),
      f('selfStanding', 'Stands when folded', 'Fold and travel', 'bool', { table: true, short: 'Stands folded' }),
      f('foldType', 'How it folds', 'Fold and travel', 'text'),
      f('foldsWithBothSeats', 'Folds with both seats on', 'Fold and travel', 'bool', { table: true, short: 'Folds with both seats', only: ['Double', 'Single to double'] }),
      f('carryOn', 'Carry-on size (maker says)', 'Fold and travel', 'bool', { table: true, short: 'Carry-on' }),
      f('carSeatCompat', 'Infant car seats', 'Add-ons', 'text'),
      f('bassinet', 'Bassinet', 'Add-ons', 'text', { table: true, short: 'Bassinet' }),
      f('convertsToDouble', 'Converts to a double', 'Add-ons', 'bool', { table: true, short: 'Double', only: ['Full-size', 'Compact', 'Travel', 'Jogging', 'All-terrain', 'Single to double'] }),
      f('cupHolder', 'Cup holder included', 'Add-ons', 'bool', { table: true, short: 'Cup holder' }),
      f('rainCover', 'Rain cover included', 'Add-ons', 'bool', { table: true, short: 'Rain cover' }),
      f('bumperBar', 'Bumper bar included', 'Add-ons', 'bool', { table: true, short: 'Bumper bar' }),
      f('includes', 'In the box', 'Add-ons', 'text'),
      f('materials', 'Materials', 'Materials and warranty', 'text', { table: true, short: 'Materials' }),
      f('warranty', 'Warranty', 'Materials and warranty', 'text', { table: true, short: 'Warranty' }),
    ],
    filters: [
      { id: 'tall', label: 'Handlebar 42 in+', spec: 'handlebarMaxIn', op: 'gte', value: 42 },
      { id: 'light', label: 'Under 20 lb', spec: 'weightLb', op: 'lte', value: 20 },
      { id: 'onehand', label: 'One-hand fold', spec: 'oneHandFold', op: 'eq', value: true },
      { id: 'double', label: 'Converts to a double', spec: 'convertsToDouble', op: 'eq', value: true },
    ],
    card: ['weightLb', 'priceUsd', 'foldedIn', 'unfoldedIn', 'seatLimitLb', 'basketLimitLb'],
    defaultSort: { spec: 'weightLb', dir: 'asc' },
    sorts: [
      { spec: 'weightLb', dir: 'asc', label: 'Lightest' },
      { spec: 'foldedIn', dir: 'asc', label: 'Smallest fold' },
      { spec: 'seatLimitLb', dir: 'desc', label: 'Highest seat limit' },
      { spec: 'handlebarMaxIn', dir: 'desc', label: 'Tallest handlebar' },
    ],
    viewsHeading: 'One kid or two?',
    views: [
      {
        slug: 'single', searchTitle: 'Single Stroller Size & Weight Comparison',
        name: 'Single strollers',
        short: 'Single',
        intro: 'Every stroller that carries one kid, including the ones that can grow into a double later.',
        includes: (p) => p.subtype !== 'Double',
      },
      {
        slug: 'double', searchTitle: 'Double Stroller Size & Weight Comparison',
        name: 'Double strollers',
        short: 'Double',
        intro: 'Strollers that carry two kids now, or can once you add a second seat. Single-to-doubles show up here and on the single page. Weights here are with two seats on.',
        includes: (p) => p.subtype === 'Double' || p.specs.convertsToDouble?.value === true,
        swap: [{ spec: 'weightLb', from: 'weightDoubleLb', short: 'Weight, two seats', except: ['Double'] }],
      },
    ],
    glossary: [
      { term: 'Stroller weight', text: 'The stroller with its main seat, without add-ons like a bassinet or cup holder. Some brands also leave out the canopy or arm bar; the product page says when. On the double page, it is the weight with two seats.' },
      { term: 'Folded size', text: 'The three sides with the stroller folded, from the manufacturer. Brands list them in different orders, so we always put the longest first. Compare it to your trunk with a tape measure, not a guess.' },
      { term: 'Starting age', text: 'The youngest age the manufacturer gives. "With add-on" means a bassinet, infant insert or infant car seat, often sold separately. The product page has the full wording and the upper limit.' },
      { term: 'Handlebar height', text: 'Measured from the ground to the top of the handlebar at its lowest and highest settings.' },
      { term: 'Seat weight limit', text: 'The most a child can weigh in the main seat, from the manual. Check your label too.' },
      { term: 'Carry-on size', text: 'Only marked yes when the manufacturer says the fold meets common cabin bag limits. Airlines set their own rules, so check yours.' },
    ],
  },
  {
    slug: 'car-seats',
    searchTitle: 'Car Seat Comparison: Size, Weight & Price',
    name: 'Car seats',
    singular: 'car seat',
    plural: 'car seats',
    intro: 'Widths, weights and every limit from the label, side by side. Handy when you need three across, or a seat you can actually carry.',
    subtypes: ['Infant', 'Convertible', 'All-in-one', 'Booster'],
    fields: [
      f('widthIn', 'Width at widest point', 'Size and weight', 'number', { unit: 'in', table: true, short: 'Width', stat: true }),
      f('dimsIn', 'Seat size', 'Size and weight', 'dims', { unit: 'in', dims: 'L × W × H', table: true, short: 'Size' }),
      f('weightLb', 'Seat weight', 'Size and weight', 'number', { unit: 'lb', table: true, short: 'Weight', stat: true }),
      f('carrierWeightLb', 'Carrier weight (without base)', 'Size and weight', 'number', { unit: 'lb', table: true, short: 'Carrier', only: ['Infant'] }),
      f('baseWeightLb', 'Base weight', 'Size and weight', 'number', { unit: 'lb', only: ['Infant'] }),
      f('rearFacingSpaceIn', 'Front-to-back space, rear-facing', 'Size and weight', 'number', { unit: 'in', table: true, short: 'RF front-to-back', only: ['Infant', 'Convertible', 'All-in-one'] }),
      f('ageRange', 'Age range', 'Limits from the label', 'text', { table: true, short: 'Age range' }),
      f('rearFacingLb', 'Rear-facing weight range', 'Limits from the label', 'range', { unit: 'lb', table: true, short: 'Rear-facing', stat: true, only: ['Infant', 'Convertible', 'All-in-one'] }),
      f('rearFacingMaxHeightIn', 'Rear-facing height limit', 'Limits from the label', 'number', { unit: 'in', table: true, short: 'RF height max', only: ['Infant', 'Convertible', 'All-in-one'] }),
      f('forwardFacingLb', 'Forward-facing weight range', 'Limits from the label', 'range', { unit: 'lb', table: true, short: 'Forward-facing', stat: true, only: ['Convertible', 'All-in-one'] }),
      f('forwardFacingMaxHeightIn', 'Forward-facing height limit', 'Limits from the label', 'number', { unit: 'in', table: true, short: 'FF height max', only: ['Convertible', 'All-in-one'] }),
      f('boosterLb', 'Booster weight range', 'Limits from the label', 'range', { unit: 'lb', table: true, short: 'Booster', stat: true, only: ['All-in-one', 'Booster'] }),
      f('boosterMaxHeightIn', 'Booster height limit', 'Limits from the label', 'number', { unit: 'in', only: ['All-in-one', 'Booster'] }),
      f('expirationYears', 'Expires after', 'Limits from the label', 'number', { unit: 'years', table: true, short: 'Expires' }),
      f('installMethods', 'Install methods', 'Install and travel', 'text', { table: true, short: 'Install' }),
      f('latch', 'LATCH install', 'Install and travel', 'bool', { table: true, short: 'LATCH' }),
      f('loadLeg', 'Load leg', 'Install and travel', 'bool', { table: true, short: 'Load leg', only: ['Infant'] }),
      f('antiRebound', 'Anti-rebound bar', 'Install and travel', 'bool', { table: true, short: 'Anti-rebound', only: ['Infant', 'Convertible', 'All-in-one'] }),
      f('rotating', 'Rotates for loading', 'Install and travel', 'bool', { table: true, short: 'Rotates', only: ['Infant', 'Convertible', 'All-in-one'] }),
      f('baseIncluded', 'Base included', 'Install and travel', 'bool', { table: true, short: 'Base', only: ['Infant'] }),
      f('installNoBase', 'Installs without the base', 'Install and travel', 'bool', { table: true, short: 'No-base install', only: ['Infant'] }),
      f('faaApproved', 'FAA approved for aircraft', 'Install and travel', 'bool', { table: true, short: 'FAA approved' }),
      f('strollerCompat', 'Strollers it clicks into', 'Install and travel', 'text', { only: ['Infant'] }),
      f('harnessPositions', 'Harness height positions', 'Comfort and adjustments', 'number', { table: true, short: 'Harness heights', only: ['Infant', 'Convertible', 'All-in-one'] }),
      f('noRethread', 'No-rethread harness', 'Comfort and adjustments', 'bool', { table: true, short: 'No-rethread', only: ['Infant', 'Convertible', 'All-in-one'] }),
      f('reclinePositions', 'Recline positions', 'Comfort and adjustments', 'number', { table: true, short: 'Recline' }),
      f('fmvss213a', 'Meets the federal side impact standard (FMVSS 213a)', 'Safety features', 'bool', { table: true, short: 'Meets 213a' }),
      f('sideImpact', 'Side impact protection', 'Safety features', 'text'),
      f('frame', 'Frame', 'Safety features', 'text'),
      f('noAddedFr', 'No added flame retardants', 'Materials and warranty', 'bool', { table: true, short: 'No added FR' }),
      f('coverWashable', 'Machine-washable cover', 'Materials and warranty', 'bool', { table: true, short: 'Washable cover' }),
      f('coverOffInstalled', 'Cover comes off without uninstalling', 'Materials and warranty', 'bool', { table: true, short: 'Cover off installed' }),
      f('materials', 'Materials and fabric', 'Materials and warranty', 'text', { table: true, short: 'Materials' }),
      f('warranty', 'Warranty', 'Materials and warranty', 'text', { table: true, short: 'Warranty' }),
      f('includes', 'In the box', 'Materials and warranty', 'text'),
    ],
    filters: [
      { id: 'narrow', label: '17 in wide or less', spec: 'widthIn', op: 'lte', value: 17 },
      { id: 'faa', label: 'FAA approved', spec: 'faaApproved', op: 'eq', value: true },
      { id: 'nofr', label: 'No added flame retardants', spec: 'noAddedFr', op: 'eq', value: true },
      { id: 'light', label: 'Carrier 10 lb or less', spec: 'carrierWeightLb', op: 'lte', value: 10 },
    ],
    card: ['widthIn', 'weightLb', 'rearFacingLb', 'forwardFacingLb', 'expirationYears', 'priceUsd'],
    defaultSort: { spec: 'widthIn', dir: 'asc' },
    sorts: [
      { spec: 'widthIn', dir: 'asc', label: 'Narrowest' },
      { spec: 'weightLb', dir: 'asc', label: 'Lightest seat' },
      { spec: 'carrierWeightLb', dir: 'asc', label: 'Lightest carrier' },
      { spec: 'rearFacingLb', dir: 'desc', label: 'Highest rear-facing limit' },
      { spec: 'expirationYears', dir: 'desc', label: 'Longest before it expires' },
    ],
    recallAgency: 'NHTSA',
    viewsHeading: 'Pick a stage',
    views: [
      { slug: 'infant', searchTitle: 'Infant Car Seat Size & Weight Comparison', name: 'Infant car seats', short: 'Infant', intro: 'Rear-facing seats with a carry handle, most with a base that stays in the car and a stroller click.', includes: (p) => p.subtype === 'Infant', card: ['widthIn', 'carrierWeightLb', 'rearFacingLb', 'rearFacingMaxHeightIn', 'faaApproved', 'priceUsd'], lead: ['carrierWeightLb', 'rearFacingLb', 'rearFacingMaxHeightIn'] },
      { slug: 'convertible', searchTitle: 'Convertible Car Seat Width Comparison', name: 'Convertible car seats', short: 'Convertible', intro: 'Seats that go rear-facing, then forward-facing. All-in-ones are here too, and on the booster page.', includes: (p) => p.subtype === 'Convertible' || p.subtype === 'All-in-one' },
      { slug: 'booster', searchTitle: 'Booster Seat Width & Weight Comparison', name: 'Booster seats', short: 'Booster', intro: 'Boosters for big kids, plus the all-in-ones that turn into one.', includes: (p) => p.subtype === 'Booster' || p.subtype === 'All-in-one', card: ['widthIn', 'weightLb', 'boosterLb', 'expirationYears', 'latch', 'priceUsd'], lead: ['boosterLb', 'boosterMaxHeightIn', 'latch'] },
    ],
    glossary: [
      { term: 'Width', text: 'The widest point of the seat, as the manufacturer lists it. Cup holders and side-impact pods can add to it.' },
      { term: 'Limits from the label', text: 'Weight and height limits are copied from the manufacturer. Your seat\'s own label and manual always win.' },
      { term: 'Expires after', text: 'How many years the manufacturer says the seat can be used. Most count from the date of manufacture on the label; a few count from purchase. The manual says which.' },
      { term: 'Meets 213a', text: 'FMVSS 213a is the federal side impact test for seats made for kids up to 40 lb. It applies to seats built on or after December 5, 2026. We mark yes only when the manufacturer says the seat meets it. A dash means we haven\'t found a statement either way.' },
      { term: 'No added FR', text: 'The manufacturer says the fabrics are made without added flame retardants. Every seat still has to pass the federal flammability standard.' },
      { term: 'FAA approved', text: 'The label says the seat is certified for use in aircraft. Check your airline\'s rules too.' },
    ],
  },
  {
    slug: 'carriers',
    searchTitle: 'Baby Carrier Comparison: Weight Limits',
    name: 'Carriers',
    singular: 'carrier',
    plural: 'carriers',
    intro: 'Weight ranges, waist sizes and carry positions for every carrier, so you can tell what fits your baby and your body before it arrives.',
    subtypes: ['Structured', 'Wrap', 'Hybrid', 'Hip seat', 'Sling'],
    fields: [
      f('childWeightLb', 'Child weight range', 'Fit', 'range', { unit: 'lb', table: true, short: 'Child weight', stat: true }),
      f('minHeightIn', 'Minimum child height', 'Fit', 'number', { unit: 'in', table: true, short: 'Min height' }),
      f('childHeightIn', 'Child height range', 'Fit', 'range', { unit: 'in', table: true, short: 'Child height' }),
      f('ageRange', 'Age range', 'Fit', 'text', { table: true, short: 'Age' }),
      f('newbornNoInsert', 'Newborns without an insert', 'Fit', 'bool', { table: true, short: 'No insert needed' }),
      f('waistIn', 'Waist belt range', 'Fit', 'range', { unit: 'in', table: true, short: 'Waist', stat: true, only: ['Structured', 'Hybrid', 'Hip seat'] }),
      f('seatWidthIn', 'Seat width range', 'Fit', 'range', { unit: 'in', table: true, short: 'Seat width' }),
      f('seatAdjusts', 'Seat width adjusts', 'Fit', 'bool', { table: true, short: 'Seat adjusts' }),
      f('wearerSizes', 'Fits wearers', 'Fit', 'text', { table: true, short: 'Wearer sizes' }),
      f('carryPositions', 'Carry positions', 'Positions', 'number', { table: true, short: 'Positions', stat: true }),
      f('positions', 'Ways to carry', 'Positions', 'text', { table: true, short: 'Ways to carry' }),
      f('facingOut', 'Facing out', 'Positions', 'bool', { table: true, short: 'Facing out' }),
      f('facingOutFrom', 'Facing out starts at', 'Positions', 'text', { table: true, short: 'Facing out from', unless: 'facingOut' }),
      f('hipCarry', 'Hip carry', 'Positions', 'bool', { table: true, short: 'Hip' }),
      f('hipCarryFrom', 'Hip carry starts at', 'Positions', 'text', { unless: 'hipCarry' }),
      f('backCarry', 'Back carry', 'Positions', 'bool', { table: true, short: 'Back' }),
      f('backCarryFrom', 'Back carry starts at', 'Positions', 'text', { table: true, short: 'Back carry from', unless: 'backCarry' }),
      f('weightLb', 'Carrier weight', 'Build', 'number', { unit: 'lb', table: true, short: 'Weight', stat: true }),
      f('fabric', 'Fabric', 'Build', 'text', { table: true }),
      f('size', 'Fabric size', 'Build', 'text'),
      f('meshPanel', 'Mesh panel', 'Build', 'bool', { table: true, short: 'Mesh' }),
      f('hipHealthy', 'Acknowledged as hip-healthy (IHDI)', 'Build', 'bool', { table: true, short: 'IHDI hip-healthy' }),
      f('lumbarSupport', 'Lumbar support', 'Comfort and extras', 'bool'),
      f('hood', 'Hood', 'Comfort and extras', 'bool'),
      f('pockets', 'Pockets', 'Comfort and extras', 'text'),
      f('machineWashable', 'Machine washable', 'Comfort and extras', 'bool', { table: true, short: 'Washable' }),
      f('warranty', 'Warranty', 'Comfort and extras', 'text', { table: true }),
      f('includes', 'In the box', 'Comfort and extras', 'text'),
    ],
    filters: [
      { id: 'newborn', label: 'Newborn ready', spec: 'childWeightLb', op: 'lte', value: 8, dim: 0 },
      { id: 'plus-size', label: 'Plus size friendly', any: [{ spec: 'waistIn', op: 'gte', value: 48 }, { spec: 'wearerSizes', op: 'match', value: '\\b(XXL|[2-9]XL)|plus' }] },
      { id: 'out', label: 'Facing out', spec: 'facingOut', op: 'eq', value: true },
      { id: 'back', label: 'Back carry', spec: 'backCarry', op: 'eq', value: true },
    ],
    card: ['childWeightLb', 'priceUsd', 'facingOut', 'hipCarry', 'backCarry', 'machineWashable'],
    defaultSort: { spec: 'childWeightLb', dir: 'desc' },
    sorts: [
      { spec: 'childWeightLb', dir: 'desc', label: 'Highest child weight' },
    ],
    glossary: [
      { term: 'Child weight range', text: 'The smallest and largest child the manufacturer says the carrier is for. Some positions, like facing out or back carry, start later. The product page lists those.' },
      { term: 'Newborn ready', text: 'The quick filter shows carriers the manufacturer rates from 8 lb or less. Some need an insert or a certain position at that size, so check the manual.' },
      { term: 'Plus size friendly', text: 'The quick filter shows carriers with a waist belt that reaches 48 in or more, or that the manufacturer lists for XXL, 2XL and up, or plus sizes.' },
      { term: 'Waist belt range', text: 'The smallest and largest waist the belt fits, from the manufacturer. Some brands sell extenders separately.' },
      { term: 'IHDI hip-healthy', text: 'The International Hip Dysplasia Institute has acknowledged the carrier as hip-healthy when used as directed.' },
    ],
  },
  {
    slug: 'bassinets',
    searchTitle: 'Bassinet Size & Weight Limit Comparison',
    name: 'Bassinets',
    singular: 'bassinet',
    plural: 'bassinets',
    intro: 'Footprints, limits and mattress sizes for every bassinet, so you know what fits next to your bed and when your baby will outgrow it.',
    subtypes: ['Standalone', 'Bedside', 'Travel', 'Smart'],
    fields: [
      f('weightLimitLb', 'Weight limit', 'Limits from the manual', 'number', { unit: 'lb', table: true, short: 'Weight limit', stat: true }),
      f('useLimit', 'Stop using when', 'Limits from the manual', 'text', { table: true, short: 'Stop using when', stat: true }),
      f('ageRange', 'Age range', 'Limits from the manual', 'text', { table: true, short: 'Age' }),
      f('footprintIn', 'Footprint', 'Size', 'dims', { unit: 'in', dims: 'L × W', table: true, short: 'Footprint', stat: true }),
      f('dimsIn', 'Overall size', 'Size', 'dims', { unit: 'in', dims: 'L × W × H', table: true, short: 'Size' }),
      f('mattressIn', 'Mattress size', 'Size', 'dims', { unit: 'in', dims: 'L × W', table: true, short: 'Mattress' }),
      f('mattressThickIn', 'Mattress thickness', 'Size', 'number', { unit: 'in' }),
      f('mattressHeightIn', 'Mattress height from the floor', 'Size', 'range', { unit: 'in', table: true, short: 'Mattress height' }),
      f('bedHeightMaxIn', 'Fits beds up to', 'Size', 'number', { unit: 'in', table: true, short: 'Beds up to' }),
      f('weightLb', 'Bassinet weight', 'Size', 'number', { unit: 'lb', table: true, short: 'Weight', stat: true }),
      f('heightPositions', 'Height positions', 'Features', 'number', { table: true, short: 'Heights' }),
      f('bedside', 'Attaches to the bed', 'Features', 'bool', { table: true, short: 'Bedside' }),
      f('sideFolds', 'Side folds down', 'Features', 'bool', { table: true, short: 'Side folds' }),
      f('swivels', 'Swivels or slides over the bed', 'Features', 'bool', { table: true, short: 'Swivels' }),
      f('rocks', 'Rocks or moves', 'Features', 'text', { table: true, short: 'Motion' }),
      f('meshSides', 'Mesh sides', 'Features', 'bool', { table: true, short: 'Mesh' }),
      f('wheels', 'Wheels', 'Features', 'bool', { table: true }),
      f('foldsForTravel', 'Folds for travel', 'Features', 'bool', { table: true, short: 'Folds' }),
      f('power', 'Power', 'Features', 'text', { table: true }),
      f('mattressIncluded', 'Mattress included', 'Features', 'bool'),
      f('storage', 'Storage', 'Features', 'text'),
      f('materials', 'Materials', 'Materials and warranty', 'text', { table: true }),
      f('warranty', 'Warranty', 'Materials and warranty', 'text', { table: true }),
      f('includes', 'In the box', 'Materials and warranty', 'text'),
      f('jpma', 'JPMA certified', 'Materials and warranty', 'bool'),
    ],
    filters: [
      { id: 'bedside', label: 'Attaches to the bed', spec: 'bedside', op: 'eq', value: true },
      { id: 'mesh', label: 'Mesh sides', spec: 'meshSides', op: 'eq', value: true },
      { id: 'travel', label: 'Folds for travel', spec: 'foldsForTravel', op: 'eq', value: true },
      { id: 'wheels', label: 'Wheels', spec: 'wheels', op: 'eq', value: true },
      { id: 'side', label: 'Side folds down', spec: 'sideFolds', op: 'eq', value: true },
    ],
    card: ['weightLimitLb', 'priceUsd', 'dimsIn', 'weightLb', 'meshSides', 'foldsForTravel'],
    defaultSort: { spec: 'weightLimitLb', dir: 'desc' },
    sorts: [
      { spec: 'weightLimitLb', dir: 'desc', label: 'Highest weight limit' },
      { spec: 'weightLb', dir: 'asc', label: 'Lightest' },
      { spec: 'dimsIn', dir: 'asc', label: 'Smallest' },
    ],
    glossary: [
      { term: 'Stop using when', text: 'The manufacturer\'s developmental limit, such as when a baby can roll over or push up. It often comes before the weight limit.' },
      { term: 'Mattress height', text: 'From the floor to the top of the mattress, lowest to highest setting. Folding the side down doesn\'t change it. We leave it blank when the maker only lists the overall height.' },
      { term: 'Weight limit', text: 'Copied from the manufacturer. Your bassinet\'s own label and manual always win.' },
      { term: 'Safe sleep', text: 'We list specs, not sleep advice. For how to set up a safe sleep space, see the American Academy of Pediatrics at healthychildren.org.' },
    ],
  },
  {
    slug: 'cribs',
    searchTitle: 'Crib Dimensions Comparison Chart',
    name: 'Cribs',
    singular: 'crib',
    plural: 'cribs',
    intro: 'Footprints, materials, certifications and what each crib converts into, so you can plan the nursery and the years after it.',
    subtypes: ['Standard', 'Convertible', 'Mini'],
    fields: [
      f('footprintIn', 'Footprint', 'Size', 'dims', { unit: 'in', dims: 'L × W × H', table: true, short: 'Size', stat: true }),
      f('mattressSize', 'Mattress size', 'Size', 'text', { table: true, short: 'Mattress' }),
      f('interiorIn', 'Interior size', 'Size', 'dims', { unit: 'in', dims: 'L × W' }),
      f('mattressPositions', 'Mattress heights', 'Size', 'number', { table: true, short: 'Heights' }),
      f('lowestMattressIn', 'Lowest mattress support, from the floor', 'Size', 'number', { unit: 'in', table: true, short: 'Lowest height' }),
      f('weightLb', 'Crib weight', 'Size', 'number', { unit: 'lb', table: true, short: 'Weight' }),
      f('weightLimitLb', 'Weight limit', 'Limits from the manual', 'number', { unit: 'lb', table: true, short: 'Limit', stat: true }),
      f('useLimit', 'Stop using when', 'Limits from the manual', 'text', { table: true, short: 'Stop using when' }),
      f('convertsTo', 'Converts to', 'Converts', 'text', { table: true, short: 'Converts to', stat: true }),
      f('bigKidBed', 'Converts to a twin or full-size bed', 'Converts', 'bool', { table: true, short: 'Big kid bed' }),
      f('conversionKits', 'Conversion kits', 'Converts', 'text', { table: true, short: 'Kits' }),
      f('wheels', 'Wheels', 'Build', 'bool', { table: true }),
      f('material', 'Material', 'Build', 'text', { table: true, short: 'Material', stat: true }),
      f('greenguardGold', 'GREENGUARD Gold certified', 'Certifications', 'bool', { table: true, short: 'GREENGUARD Gold' }),
      f('assemblyMin', 'Assembly time (manufacturer estimate)', 'Build', 'number', { unit: 'min' }),
      f('warranty', 'Warranty', 'Build', 'text', { table: true }),
    ],
    filters: [
      { id: 'mini', label: 'Mini cribs', subtype: 'Mini' },
      { id: 'greenguard', label: 'GREENGUARD Gold', spec: 'greenguardGold', op: 'eq', value: true },
      { id: 'wheels', label: 'Wheels', spec: 'wheels', op: 'eq', value: true },
      { id: 'big-kid-bed', label: 'Becomes a twin or full bed', spec: 'bigKidBed', op: 'eq', value: true },
    ],
    card: ['footprintIn', 'priceUsd', 'weightLimitLb', 'mattressPositions', 'bigKidBed', 'greenguardGold'],
    defaultSort: { spec: 'footprintIn', dir: 'asc' },
    sorts: [
      { spec: 'footprintIn', dir: 'asc', label: 'Smallest' },
      { spec: 'weightLb', dir: 'asc', label: 'Lightest' },
      { spec: 'weightLimitLb', dir: 'desc', label: 'Highest weight limit' },
    ],
    glossary: [
      { term: 'GREENGUARD Gold', text: 'A third-party certification for low chemical emissions. We only mark it when the manufacturer lists it.' },
      { term: 'Stop using when', text: 'The manufacturer\'s limit, often a child\'s height or the point they start climbing out. Your crib\'s own label and manual always win.' },
      { term: 'Safe sleep', text: 'We list specs, not sleep advice. For how to set up a safe sleep space, see the American Academy of Pediatrics at healthychildren.org.' },
    ],
  },
  {
    slug: 'high-chairs',
    searchTitle: 'High Chair Size & Weight Comparison',
    name: 'High chairs',
    singular: 'high chair',
    plural: 'high chairs',
    intro: 'Footprints, folds, limits and how each chair cleans up, for the stage when every meal ends on the floor.',
    subtypes: ['Full-size', 'Convertible', 'Compact', 'Hook-on', 'Booster'],
    fields: [
      f('footprintIn', 'Size, set up', 'Size', 'dims', { unit: 'in', dims: 'W × D × H', table: true, short: 'Size', stat: true }),
      f('foldedIn', 'Folded size', 'Size', 'dims', { unit: 'in', dims: 'W × D × H', anyWay: true, table: true, short: 'Folded' }),
      f('weightLb', 'Chair weight', 'Size', 'number', { unit: 'lb', table: true, short: 'Weight', stat: true }),
      f('weightLimitLb', 'Child weight limit as a high chair', 'Limits from the manual', 'number', { unit: 'lb', table: true, short: 'Limit', stat: true }),
      f('chairLimitLb', 'Weight limit as a kid or adult chair', 'Limits from the manual', 'number', { unit: 'lb' }),
      f('ageRange', 'Age range', 'Limits from the manual', 'text', { table: true, short: 'Age' }),
      f('heightPositions', 'Height positions', 'Adjustments', 'number'),
      f('recline', 'Reclines', 'Adjustments', 'bool'),
      f('sitsUpright', 'Sits fully upright', 'Adjustments', 'bool', { table: true, short: 'Fully upright' }),
      f('seatAngle', 'Seat angle', 'Adjustments', 'text'),
      f('footrestAdjusts', 'Adjustable footrest', 'Adjustments', 'bool', { table: true, short: 'Footrest adjusts' }),
      f('footrestRange', 'Footrest range', 'Adjustments', 'text'),
      f('harnessPoints', 'Harness points', 'Adjustments', 'number', { table: true }),
      f('wheels', 'Wheels', 'Adjustments', 'bool'),
      f('folds', 'Folds', 'Size', 'bool', { table: true, short: 'Folds' }),
      f('trayIncluded', 'Tray included', 'Tray and cleaning', 'bool', { table: true }),
      f('trayDishwasher', 'Dishwasher-safe tray', 'Tray and cleaning', 'bool', { table: true, short: 'Dishwasher tray' }),
      f('strapsRemovable', 'Straps come off', 'Tray and cleaning', 'bool', { table: true, short: 'Straps come off' }),
      f('strapsWashable', 'Machine-washable straps', 'Tray and cleaning', 'bool', { table: true, short: 'Washable straps' }),
      f('strapMaterial', 'Strap material', 'Tray and cleaning', 'text'),
      f('cushionIncluded', 'Cushion included', 'Tray and cleaning', 'bool', { table: true, short: 'Cushion' }),
      f('cushionWashable', 'Cushion comes off to wash', 'Tray and cleaning', 'bool', { table: true, short: 'Washable cushion' }),
      f('newbornSeat', 'Newborn seat', 'In the box', 'text', { table: true, short: 'Newborn seat' }),
      f('includes', 'In the box', 'In the box', 'text'),
      f('soldSeparately', 'Sold separately', 'In the box', 'text'),
      f('convertsToToddler', 'Converts to a toddler chair', 'Converts', 'bool', { table: true, short: 'Grows with child' }),
      f('convertsTo', 'Converts to', 'Converts', 'text'),
      f('material', 'Material', 'Materials', 'text', { table: true }),
      f('greenguardGold', 'GREENGUARD Gold certified', 'Materials', 'bool'),
      f('warranty', 'Warranty', 'Materials', 'text', { table: true }),
    ],
    filters: [
      { id: 'grows', label: 'Grows with child', spec: 'convertsToToddler', op: 'eq', value: true },
      { id: 'dishwasher', label: 'Dishwasher-safe tray', spec: 'trayDishwasher', op: 'eq', value: true },
      { id: 'folds', label: 'Folds', spec: 'folds', op: 'eq', value: true },
    ],
    card: ['footprintIn', 'priceUsd', 'weightLb', 'weightLimitLb', 'trayDishwasher', 'footrestAdjusts'],
    defaultSort: { spec: 'weightLb', dir: 'asc' },
    sorts: [
      { spec: 'weightLb', dir: 'asc', label: 'Lightest' },
      { spec: 'footprintIn', dir: 'asc', label: 'Smallest' },
      { spec: 'weightLimitLb', dir: 'desc', label: 'Highest weight limit' },
    ],
    glossary: [
      { term: 'Two weight limits', text: 'Grow-with-me chairs list one limit with the baby seat or harness in place and a much higher one as a plain chair. We show both, straight from the manufacturer.' },
      { term: 'Size, set up', text: 'Width × depth × height as the manufacturer lists it, usually without the tray.' },
      { term: 'GREENGUARD Gold', text: 'A third-party certification for low chemical emissions. We only mark it when the manufacturer lists it.' },
    ],
  },
  {
    slug: 'travel-cribs',
    searchTitle: 'Pack and Play Size & Weight Comparison',
    name: 'Travel cribs and playards',
    singular: 'pack and play',
    plural: 'pack and plays',
    intro: 'Folded sizes, real weights and every limit, so you know which pack and play fits the trunk and which one never leaves the living room.',
    subtypes: ['Travel', 'Standard'],
    fields: [
      f('weightLb', 'Weight', 'Size', 'number', { unit: 'lb', table: true, short: 'Weight', stat: true }),
      f('weightIncludes', 'What the weight counts', 'Size', 'text'),
      f('foldedIn', 'Folded size', 'Size', 'dims', { unit: 'in', dims: 'L × W × H', anyWay: true, table: true, short: 'Folded', stat: true }),
      f('dimsIn', 'Size, set up', 'Size', 'dims', { unit: 'in', dims: 'L × W × H', table: true, short: 'Set up', stat: true }),
      f('mattressIn', 'Mattress size', 'Size', 'dims', { unit: 'in', dims: 'L × W', table: true, short: 'Mattress' }),
      f('mattressThickIn', 'Mattress thickness', 'Size', 'number', { unit: 'in' }),
      f('hasWeightLimit', 'Has a weight limit', 'Limits from the manual', 'bool'),
      f('weightLimitLb', 'Weight limit', 'Limits from the manual', 'number', { unit: 'lb', table: true, short: 'Weight limit', stat: true, unless: 'hasWeightLimit' }),
      f('childHeightMaxIn', 'Child height limit', 'Limits from the manual', 'number', { unit: 'in', table: true, short: 'Child height max' }),
      f('bassinetLimitLb', 'Bassinet weight limit', 'Limits from the manual', 'number', { unit: 'lb', table: true, short: 'Bassinet limit', unless: 'bassinetIncluded' }),
      f('useLimit', 'Stop using when', 'Limits from the manual', 'text', { table: true, short: 'Stop using when' }),
      f('ageRange', 'Age range', 'Limits from the manual', 'text', { table: true, short: 'Age' }),
      f('bassinetIncluded', 'Bassinet included', 'Features', 'bool', { table: true, short: 'Bassinet' }),
      f('changerIncluded', 'Changing station included', 'Features', 'bool', { table: true, short: 'Changer' }),
      f('sideOpens', 'Side zips open', 'Features', 'bool', { table: true, short: 'Side opens' }),
      f('mattressOnFloor', 'Mattress sits on the floor', 'Features', 'bool', { table: true, short: 'Floor-level' }),
      f('meshSides', 'Mesh sides', 'Features', 'bool', { table: true, short: 'Mesh' }),
      f('wheels', 'Wheels', 'Fold and travel', 'bool', { table: true }),
      f('carryBag', 'Carry bag', 'Fold and travel', 'text', { table: true, short: 'Carry bag' }),
      f('carryOn', 'Carry-on size (maker says)', 'Fold and travel', 'bool', { table: true, short: 'Carry-on' }),
      f('foldType', 'How it folds', 'Fold and travel', 'text'),
      f('sheetIncluded', 'Sheet included', 'In the box', 'bool', { table: true, short: 'Sheet' }),
      f('includes', 'In the box', 'In the box', 'text'),
      f('soldSeparately', 'Sold separately', 'In the box', 'text'),
      f('coverWashable', 'Machine-washable fabric', 'Materials and warranty', 'bool', { table: true, short: 'Washable' }),
      f('greenguardGold', 'GREENGUARD Gold certified', 'Materials and warranty', 'bool', { table: true, short: 'GREENGUARD Gold' }),
      f('jpma', 'JPMA certified', 'Materials and warranty', 'bool'),
      f('materials', 'Materials', 'Materials and warranty', 'text', { table: true }),
      f('warranty', 'Warranty', 'Materials and warranty', 'text', { table: true }),
    ],
    filters: [
      { id: 'light', label: '15 lb or less', spec: 'weightLb', op: 'lte', value: 15 },
      { id: 'bassinet', label: 'Bassinet included', spec: 'bassinetIncluded', op: 'eq', value: true },
      { id: 'side', label: 'Side zips open', spec: 'sideOpens', op: 'eq', value: true },
      { id: 'carry-on', label: 'Carry-on size', spec: 'carryOn', op: 'eq', value: true },
      { id: 'wheels', label: 'Wheels', spec: 'wheels', op: 'eq', value: true },
    ],
    card: ['weightLb', 'priceUsd', 'foldedIn', 'dimsIn', 'weightLimitLb', 'bassinetIncluded'],
    defaultSort: { spec: 'weightLb', dir: 'asc' },
    sorts: [
      { spec: 'weightLb', dir: 'asc', label: 'Lightest' },
      { spec: 'foldedIn', dir: 'asc', label: 'Smallest fold' },
      { spec: 'dimsIn', dir: 'asc', label: 'Smallest set up' },
      { spec: 'weightLimitLb', dir: 'desc', label: 'Highest weight limit' },
    ],
    glossary: [
      { term: 'Weight', text: 'The pack and play with its mattress, without the bassinet, changer or bag. When a brand only lists a weight with those on, the product page says so.' },
      { term: 'Weight limit', text: 'For the main crib level, from the manual. Some makers set no weight limit and go by height or climbing instead; the product page says when.' },
      { term: 'Stop using when', text: 'The manufacturer\'s limit, often a child\'s height or the point they start climbing out. Your own label and manual always win.' },
      { term: 'Carry-on size', text: 'Only marked yes when the manufacturer says so. Airlines set their own rules, so check yours.' },
      { term: 'Safe sleep', text: 'We list specs, not sleep advice. For how to set up a safe sleep space, see the American Academy of Pediatrics at healthychildren.org.' },
    ],
  },
  {
    slug: 'baby-monitors',
    searchTitle: 'Baby Monitor Range & Battery Comparison',
    name: 'Baby monitors',
    singular: 'baby monitor',
    plural: 'baby monitors',
    intro: 'Range, battery life, what needs Wi-Fi and what needs a subscription, so the only surprise at 3 a.m. is the usual one.',
    subtypes: ['No-Wi-Fi video', 'Wi-Fi video', 'Hybrid video', 'Audio'],
    fields: [
      f('worksWithoutWifi', 'Works without Wi-Fi', 'Connection', 'bool', { table: true, short: 'No Wi-Fi needed' }),
      f('rangeFt', 'Range (maker\'s open-air number)', 'Connection', 'number', { unit: 'ft', table: true, short: 'Range', stat: true, only: ['No-Wi-Fi video', 'Hybrid video', 'Audio'] }),
      f('phoneApp', 'Phone app', 'Connection', 'bool', { table: true, short: 'Phone app' }),
      f('maxCameras', 'Cameras it can show', 'Connection', 'number', { table: true, short: 'Max cameras', only: ['No-Wi-Fi video', 'Wi-Fi video', 'Hybrid video'] }),
      f('splitScreen', 'Split screen', 'Connection', 'bool', { table: true, short: 'Split screen', only: ['No-Wi-Fi video', 'Wi-Fi video', 'Hybrid video'] }),
      f('encryption', 'Signal and encryption', 'Connection', 'text'),
      f('parentUnit', 'Parent unit included', 'Parent unit', 'bool', { table: true, short: 'Parent unit' }),
      f('batteryHours', 'Parent unit battery, screen or sound on', 'Parent unit', 'number', { unit: 'hours', table: true, short: 'Battery', stat: true, unless: 'parentUnit' }),
      f('batteryEcoHours', 'Parent unit battery, power-saving mode', 'Parent unit', 'number', { unit: 'hours', table: true, short: 'Battery, eco', unless: 'parentUnit' }),
      f('screenIn', 'Screen size', 'Parent unit', 'number', { unit: 'in', table: true, short: 'Screen', stat: true, only: ['No-Wi-Fi video', 'Hybrid video'] }),
      f('screenRes', 'Screen resolution', 'Parent unit', 'text', { only: ['No-Wi-Fi video', 'Hybrid video'] }),
      f('soundActivated', 'Screen wakes on sound (VOX)', 'Parent unit', 'bool', { table: true, short: 'Wakes on sound', unless: 'parentUnit' }),
      f('cameraRes', 'Camera resolution', 'Camera', 'text', { table: true, short: 'Camera', stat: true, only: ['No-Wi-Fi video', 'Wi-Fi video', 'Hybrid video'] }),
      f('panTilt', 'Turns by remote (pan and tilt)', 'Camera', 'bool', { table: true, short: 'Pan and tilt', only: ['No-Wi-Fi video', 'Wi-Fi video', 'Hybrid video'] }),
      f('zoom', 'Zoom', 'Camera', 'text', { table: true, short: 'Zoom', only: ['No-Wi-Fi video', 'Wi-Fi video', 'Hybrid video'] }),
      f('nightVision', 'Night vision', 'Camera', 'text', { only: ['No-Wi-Fi video', 'Wi-Fi video', 'Hybrid video'] }),
      f('cameraBattery', 'Camera runs on a battery', 'Camera', 'bool', { table: true, short: 'Cordless camera' }),
      f('mount', 'Mounting', 'Camera', 'text', { table: true, short: 'Mounting' }),
      f('twoWayTalk', 'Two-way talk', 'Alerts and extras', 'bool', { table: true, short: 'Two-way talk' }),
      f('cryAlert', 'Cry or sound alerts', 'Alerts and extras', 'bool', { table: true, short: 'Cry alerts' }),
      f('roomTemp', 'Room temperature', 'Alerts and extras', 'bool', { table: true, short: 'Room temp' }),
      f('sounds', 'Lullabies or white noise', 'Alerts and extras', 'bool', { table: true, short: 'Sounds' }),
      f('nightLight', 'Night light', 'Alerts and extras', 'bool', { table: true, short: 'Night light' }),
      f('tracks', 'What else it tracks', 'Alerts and extras', 'text', { table: true, short: 'Also tracks' }),
      f('hasPlan', 'Sells a paid plan', 'Subscription and recording', 'bool', { table: true, short: 'Paid plan' }),
      f('planUsd', 'Cheapest paid plan, per year', 'Subscription and recording', 'number', { unit: 'usd', table: true, short: 'Plan per year', unless: 'hasPlan' }),
      f('withoutPlan', 'What works without the plan', 'Subscription and recording', 'text', { table: true, short: 'Free without a plan', unless: 'hasPlan' }),
      f('localRecording', 'Records to a memory card', 'Subscription and recording', 'bool', { table: true, short: 'Records locally', only: ['No-Wi-Fi video', 'Wi-Fi video', 'Hybrid video'] }),
      f('includes', 'In the box', 'In the box', 'text'),
      f('soldSeparately', 'Sold separately', 'In the box', 'text'),
      f('warranty', 'Warranty', 'In the box', 'text', { table: true }),
    ],
    filters: [
      { id: 'no-wifi', label: 'Works without Wi-Fi', spec: 'worksWithoutWifi', op: 'eq', value: true },
      { id: 'no-plan', label: 'No subscription', spec: 'hasPlan', op: 'eq', value: false },
      { id: 'app', label: 'Phone app', spec: 'phoneApp', op: 'eq', value: true },
      { id: 'sharp', label: '1080p or sharper', spec: 'cameraRes', op: 'match', value: '\\b(1080|1296|1440|1620|2160)p?\\b|\\b[2-4]K\\b' },
      { id: 'pan', label: 'Pan and tilt', spec: 'panTilt', op: 'eq', value: true },
    ],
    card: ['worksWithoutWifi', 'priceUsd', 'rangeFt', 'batteryHours', 'cameraRes', 'hasPlan'],
    defaultSort: { spec: 'batteryHours', dir: 'desc' },
    sorts: [
      { spec: 'batteryHours', dir: 'desc', label: 'Longest battery' },
      { spec: 'rangeFt', dir: 'desc', label: 'Longest range' },
      { spec: 'screenIn', dir: 'desc', label: 'Biggest screen' },
    ],
    glossary: [
      { term: 'Range', text: 'The maker\'s number, usually measured outside with nothing in the way. Walls and floors cut it down. Monitors that only use Wi-Fi don\'t have one.' },
      { term: 'Battery', text: 'How long the parent unit runs with the screen on (or the sound, for audio monitors). Power-saving mode has its own column, because makers often advertise that bigger number.' },
      { term: 'Hybrid', text: 'Has its own parent unit that works without the internet, plus a phone app over Wi-Fi.' },
      { term: 'Paid plan', text: 'Whether the maker sells a subscription. The product page lists what still works if you never pay for it.' },
      { term: 'Also tracks', text: 'Things like movement or breathing motion, in the maker\'s words. We list features, not medical claims. For safe sleep, see the American Academy of Pediatrics at healthychildren.org.' },
    ],
  },
  {
    slug: 'bouncers-and-swings',
    searchTitle: 'Baby Swing & Bouncer Size Comparison',
    name: 'Bouncers and swings',
    singular: 'bouncer or swing',
    plural: 'bouncers and swings',
    intro: 'Footprints, limits, motions and what plugs in, so you can put the baby down for a minute and know where the thing will fit.',
    subtypes: ['Bouncer', 'Swing', 'Rocker', 'Swing and bouncer'],
    typeIsName: true,
    fields: [
      f('weightLimitLb', 'Weight limit as a baby seat', 'Limits from the manual', 'number', { unit: 'lb', table: true, short: 'Weight limit', stat: true }),
      f('minWeightLb', 'Minimum weight', 'Limits from the manual', 'number', { unit: 'lb', table: true, short: 'Min weight' }),
      f('bouncerLimitLb', 'Weight limit as a lift-off bouncer', 'Limits from the manual', 'number', { unit: 'lb', table: true, short: 'Bouncer limit', only: ['Swing and bouncer'] }),
      f('toddlerLimitLb', 'Weight limit as a toddler chair', 'Limits from the manual', 'number', { unit: 'lb', table: true, short: 'Toddler limit', unless: 'toddlerSeat' }),
      f('useLimit', 'Stop using when', 'Limits from the manual', 'text', { table: true, short: 'Stop using when', stat: true }),
      f('ageRange', 'Age range', 'Limits from the manual', 'text', { table: true, short: 'Age' }),
      f('dimsIn', 'Size, set up', 'Size', 'dims', { unit: 'in', dims: 'W × D × H', table: true, short: 'Size', stat: true }),
      f('foldedIn', 'Folded size', 'Size', 'dims', { unit: 'in', dims: 'W × D × H', anyWay: true, table: true, short: 'Folded', unless: 'folds' }),
      f('folds', 'Folds', 'Size', 'bool', { table: true, short: 'Folds' }),
      f('weightLb', 'Product weight', 'Size', 'number', { unit: 'lb', table: true, short: 'Weight', stat: true }),
      f('powered', 'Moves by itself', 'Motion and power', 'bool', { table: true, short: 'Moves by itself' }),
      f('motion', 'How it moves', 'Motion and power', 'text', { table: true, short: 'Motion' }),
      f('motions', 'Motion patterns', 'Motion and power', 'number', { table: true, short: 'Motions', unless: 'powered' }),
      f('speeds', 'Speeds', 'Motion and power', 'number', { table: true, short: 'Speeds', unless: 'powered' }),
      f('vibration', 'Vibration', 'Motion and power', 'bool', { table: true, short: 'Vibration' }),
      f('power', 'Power', 'Motion and power', 'text', { table: true, short: 'Power' }),
      f('autoShutoff', 'Timer or auto shutoff', 'Motion and power', 'text', { unless: 'powered' }),
      f('sounds', 'Sounds', 'Motion and power', 'text', { table: true, short: 'Sounds' }),
      f('appControl', 'App or voice control', 'Motion and power', 'bool', { table: true, short: 'App control', unless: 'powered' }),
      f('reclinePositions', 'Recline positions', 'Seat', 'number', { table: true, short: 'Recline' }),
      f('harnessPoints', 'Harness points', 'Seat', 'number', { table: true, short: 'Harness' }),
      f('seatTurns', 'Seat turns to face different ways', 'Seat', 'bool', { table: true, short: 'Seat turns' }),
      f('newbornInsert', 'Newborn insert', 'Seat', 'text', { table: true, short: 'Newborn insert' }),
      f('toyBar', 'Toy bar or mobile included', 'Seat', 'bool', { table: true, short: 'Toy bar' }),
      f('toddlerSeat', 'Becomes a toddler chair', 'Seat', 'bool', { table: true, short: 'Toddler chair' }),
      f('machineWashable', 'Machine-washable seat', 'Materials and warranty', 'bool', { table: true, short: 'Washable seat' }),
      f('materials', 'Materials', 'Materials and warranty', 'text', { table: true }),
      f('warranty', 'Warranty', 'Materials and warranty', 'text', { table: true }),
      f('includes', 'In the box', 'In the box', 'text'),
      f('soldSeparately', 'Sold separately', 'In the box', 'text'),
    ],
    filters: [
      { id: 'powered', label: 'Moves by itself', spec: 'powered', op: 'eq', value: true },
      { id: 'light', label: '10 lb or less', spec: 'weightLb', op: 'lte', value: 10 },
      { id: 'folds', label: 'Folds', spec: 'folds', op: 'eq', value: true },
      { id: 'washable', label: 'Machine-washable seat', spec: 'machineWashable', op: 'eq', value: true },
      { id: 'toddler', label: 'Becomes a toddler chair', spec: 'toddlerSeat', op: 'eq', value: true },
    ],
    card: ['weightLimitLb', 'priceUsd', 'dimsIn', 'weightLb', 'powered', 'machineWashable'],
    defaultSort: { spec: 'weightLb', dir: 'asc' },
    sorts: [
      { spec: 'weightLb', dir: 'asc', label: 'Lightest' },
      { spec: 'dimsIn', dir: 'asc', label: 'Smallest' },
      { spec: 'weightLimitLb', dir: 'desc', label: 'Highest weight limit' },
      { spec: 'speeds', dir: 'desc', label: 'Most speeds' },
    ],
    glossary: [
      { term: 'Weight limit', text: 'For the baby seat, from the manual. When it also works as a toddler chair or a lift-off bouncer, those limits are listed apart, because they are different numbers.' },
      { term: 'Stop using when', text: 'The manufacturer\'s limit, often when a baby can sit up or tries to climb out. It can come well before the weight limit. Your own label and manual always win.' },
      { term: 'Moves by itself', text: 'A motor does the work. Everything else moves when your baby kicks or you give it a nudge.' },
      { term: 'Safe sleep', text: 'We list specs, not sleep advice. For where a baby should sleep, see the American Academy of Pediatrics at healthychildren.org.' },
    ],
  },
  {
    slug: 'wagons',
    searchTitle: 'Stroller Wagon Size & Weight Comparison',
    name: 'Wagons',
    singular: 'wagon',
    plural: 'wagons',
    intro: 'Weights, folds and per-kid limits for wagons with real seats and harnesses. Some weigh more than the kids do, so check before you lift one into a trunk.',
    subtypes: ['2-seat', '3-seat', '4-seat'],
    fields: [
      f('weightLb', 'Wagon weight', 'Weight and limits', 'number', { unit: 'lb', table: true, short: 'Weight', stat: true }),
      f('weightIncludes', 'What the weight counts', 'Weight and limits', 'text'),
      f('seatLimitLb', 'Weight limit per seat', 'Weight and limits', 'number', { unit: 'lb', table: true, short: 'Seat limit', stat: true }),
      f('benchLimitLb', 'Weight limit per bench', 'Weight and limits', 'number', { unit: 'lb', table: true, short: 'Bench limit', only: ['3-seat', '4-seat'] }),
      f('totalLimitLb', 'Total weight limit', 'Weight and limits', 'number', { unit: 'lb', table: true, short: 'Total limit', stat: true }),
      f('childHeightMaxIn', 'Child height limit', 'Weight and limits', 'number', { unit: 'in', table: true, short: 'Child height max' }),
      f('ageRange', 'Age range', 'Weight and limits', 'text', { table: true, short: 'Age range' }),
      f('foldedIn', 'Folded size', 'Size and fit', 'dims', { unit: 'in', dims: 'L × W × H', anyWay: true, table: true, short: 'Folded', stat: true }),
      f('unfoldedIn', 'Unfolded size', 'Size and fit', 'dims', { unit: 'in', dims: 'L × W × H', table: true, short: 'Unfolded' }),
      f('interiorIn', 'Inside size', 'Size and fit', 'dims', { unit: 'in', dims: 'L × W × H', table: true, short: 'Inside' }),
      f('handlebarMinIn', 'Handlebar height, lowest', 'Size and fit', 'number', { unit: 'in', table: true, short: 'Handlebar min' }),
      f('handlebarMaxIn', 'Handlebar height, highest', 'Size and fit', 'number', { unit: 'in', table: true, short: 'Handlebar max' }),
      f('pushAndPull', 'Pushes and pulls', 'Wheels and ride', 'bool', { table: true, short: 'Push and pull' }),
      f('frontWheelIn', 'Front wheels', 'Wheels and ride', 'number', { unit: 'in', table: true, short: 'Front wheels' }),
      f('rearWheelIn', 'Rear wheels', 'Wheels and ride', 'number', { unit: 'in', table: true, short: 'Rear wheels' }),
      f('wheels', 'Tires', 'Wheels and ride', 'text', { table: true, short: 'Tires' }),
      f('suspension', 'Suspension', 'Wheels and ride', 'text', { table: true, short: 'Suspension' }),
      f('brakes', 'Brakes', 'Wheels and ride', 'text'),
      f('harnessPoints', 'Harness points', 'Seats and canopy', 'number', { table: true, short: 'Harness' }),
      f('seatsRecline', 'Seats recline', 'Seats and canopy', 'bool', { table: true, short: 'Seats recline' }),
      f('seatsRemovable', 'Seats come out', 'Seats and canopy', 'bool', { table: true, short: 'Seats come out' }),
      f('seating', 'Which way the seats face', 'Seats and canopy', 'text', { table: true, short: 'Seats face' }),
      f('canopyIncluded', 'Canopy included', 'Seats and canopy', 'bool', { table: true, short: 'Canopy' }),
      f('canopy', 'Canopy details', 'Seats and canopy', 'text'),
      f('oneHandFold', 'One-hand fold', 'Fold and travel', 'bool', { table: true, short: 'One-hand fold' }),
      f('selfStanding', 'Stands when folded', 'Fold and travel', 'bool', { table: true, short: 'Stands folded' }),
      f('foldsWithSeats', 'Folds with the seats in', 'Fold and travel', 'bool', { table: true, short: 'Folds with seats' }),
      f('foldType', 'How it folds', 'Fold and travel', 'text'),
      f('takesCarSeat', 'Takes an infant car seat', 'Add-ons', 'bool', { table: true, short: 'Infant car seat' }),
      f('carSeatCompat', 'Infant car seats that fit', 'Add-ons', 'text', { unless: 'takesCarSeat' }),
      f('takesBassinet', 'Takes a bassinet', 'Add-ons', 'bool', { table: true, short: 'Bassinet' }),
      f('bassinet', 'Bassinet details', 'Add-ons', 'text', { unless: 'takesBassinet' }),
      f('basketIncluded', 'Storage basket included', 'Add-ons', 'bool', { table: true, short: 'Basket' }),
      f('cupHolder', 'Cup holder included', 'Add-ons', 'bool', { table: true, short: 'Cup holder' }),
      f('snackTray', 'Snack tray included', 'Add-ons', 'bool', { table: true, short: 'Snack tray' }),
      f('rainCover', 'Rain cover included', 'Add-ons', 'bool', { table: true, short: 'Rain cover' }),
      f('includes', 'In the box', 'Add-ons', 'text'),
      f('soldSeparately', 'Sold separately', 'Add-ons', 'text'),
      f('strollerStandard', 'Meets the stroller safety standard (ASTM F833)', 'Materials and warranty', 'bool', { table: true, short: 'ASTM F833' }),
      f('materials', 'Materials', 'Materials and warranty', 'text', { table: true, short: 'Materials' }),
      f('warranty', 'Warranty', 'Materials and warranty', 'text', { table: true, short: 'Warranty' }),
    ],
    filters: [
      { id: 'four', label: 'Seats 4', subtype: '4-seat' },
      { id: 'light', label: '40 lb or less', spec: 'weightLb', op: 'lte', value: 40 },
      { id: 'car-seat', label: 'Takes an infant car seat', spec: 'takesCarSeat', op: 'eq', value: true },
      { id: 'push-pull', label: 'Pushes and pulls', spec: 'pushAndPull', op: 'eq', value: true },
      { id: 'canopy', label: 'Canopy included', spec: 'canopyIncluded', op: 'eq', value: true },
    ],
    card: ['weightLb', 'priceUsd', 'foldedIn', 'unfoldedIn', 'seatLimitLb', 'totalLimitLb'],
    defaultSort: { spec: 'weightLb', dir: 'asc' },
    sorts: [
      { spec: 'weightLb', dir: 'asc', label: 'Lightest' },
      { spec: 'foldedIn', dir: 'asc', label: 'Smallest fold' },
      { spec: 'seatLimitLb', dir: 'desc', label: 'Highest seat limit' },
      { spec: 'totalLimitLb', dir: 'desc', label: 'Highest total limit' },
    ],
    glossary: [
      { term: 'Wagon weight', text: 'The wagon with its seats, without the canopy or other add-ons. Some brands weigh it differently; the product page says when.' },
      { term: 'Seat, bench and total limits', text: 'Some makers set a limit per seat and some per bench, which two kids share. The total covers kids and cargo together. We list whichever ones the maker gives.' },
      { term: 'Takes a bassinet', text: 'The maker sells or includes a bassinet made for this wagon. The product page says which, and its price is in the add-it-up calculator when it\'s extra.' },
      { term: 'Folded size', text: 'The three sides with the wagon folded, longest first. Compare it to your trunk with a tape measure, not a guess.' },
      { term: 'ASTM F833', text: 'The safety standard for strollers. We mark yes only when the maker says the wagon meets it.' },
    ],
  },
];

export const categories: Category[] = base.map((c) => ({
  ...c,
  sorts: [
    { spec: 'priceUsd', dir: 'asc', label: 'Price, low to high' },
    { spec: 'priceUsd', dir: 'desc', label: 'Price, high to low' },
    ...c.sorts,
  ],
  fields: [...c.fields, ...common],
  glossary: [
    ...c.glossary,
    { term: 'List price', text: 'The brand\'s own US price on the day we checked, before sales. When the brand doesn\'t list one, a major store\'s regular price. Stores change prices all the time, so tap through for today\'s.' },
  ],
}));

/** "Travel stroller", or just "Swing" when the type is a full name. */
export const typeLabel = (c: Category, subtype: string) => (c.typeIsName ? subtype : `${subtype} ${c.singular}`);

export const categoryBySlug = Object.fromEntries(categories.map((c) => [c.slug, c])) as Record<string, Category>;
export const categorySlugs = categories.map((c) => c.slug) as [string, ...string[]];
