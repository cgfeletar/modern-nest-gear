// Turns src/data/pins.json into the RSS feeds Pinterest reads, one per board.
// Used by netlify/functions/pin-feed.ts. How it works: docs/pins.md.

export interface Pin {
  id: string;
  board: string;
  title: string;
  description: string;
  /** Page on this site, starting with "/". */
  path: string;
  /** File in public/pins/. */
  image: string;
  /** Caitlyn said yes. Nothing else ever reaches Pinterest. */
  approved: boolean;
  /** Day the pin goes out: 1 is launch day. Or use postDate for a fixed day. */
  launchDay?: number;
  postDate?: string;
}
export interface PinData {
  launchDate: string | null;
  pins: Pin[];
}

/** Feed slug to the Pinterest board it fills. */
export const boards: Record<string, string> = {
  registry: 'Baby Registry Checklist',
  strollers: 'Baby Strollers',
  'car-seats': 'Baby Car Seats',
  carriers: 'Baby Carriers',
  'bassinets-and-cribs': 'Bassinets and Cribs',
  'high-chairs': 'High Chairs',
};

const SITE = 'https://modernnestgear.com';
const DAY = 86_400_000;
/** Pins drop out of the feed after this long. Pinterest has them by then. */
const KEEP_DAYS = 60;

/** Today's date in Portland, as YYYY-MM-DD. */
export const today = (now = new Date()) => new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Los_Angeles' }).format(now);

/** The day a pin goes out, or null while the launch date isn't set. */
export function postDay(pin: Pin, launchDate: string | null): string | null {
  if (pin.postDate) return pin.postDate;
  if (!launchDate || !pin.launchDay) return null;
  return new Date(Date.parse(launchDate) + (pin.launchDay - 1) * DAY).toISOString().slice(0, 10);
}

/** Pins that belong in a board's feed today, oldest first. */
export function duePins(data: PinData, board: string, on = today()) {
  return data.pins
    .filter((p) => p.board === board && p.approved)
    .map((pin) => ({ pin, day: postDay(pin, data.launchDate) }))
    .filter((x): x is { pin: Pin; day: string } => x.day !== null && x.day <= on && Date.parse(on) - Date.parse(x.day) <= KEEP_DAYS * DAY)
    .sort((a, b) => a.day.localeCompare(b.day));
}

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

/** The link visitors click, tagged so analytics can tell which pin sent them. */
export const pinLink = (pin: Pin) => `${SITE}${pin.path}?utm_source=pinterest&utm_medium=social&utm_campaign=pins&utm_content=${pin.id}`;

export function rss(slug: string, items: { pin: Pin; day: string | null }[], imageBase = SITE) {
  const board = boards[slug];
  const body = items.map(({ pin, day }) => {
    const url = esc(new URL(`/pins/${pin.image}`, imageBase).toString());
    return `    <item>
      <title>${esc(pin.title)}</title>
      <description>${esc(pin.description)}</description>
      <link>${esc(pinLink(pin))}</link>
      <guid isPermaLink="false">mng-pin-${esc(pin.id)}</guid>${day ? `\n      <pubDate>${new Date(`${day}T15:00:00Z`).toUTCString()}</pubDate>` : ''}
      <media:content url="${url}" medium="image" type="image/jpeg" width="1000" height="1500" />
    </item>`;
  });
  return `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/">
  <channel>
    <title>Modern Nest Gear: ${esc(board)}</title>
    <link>${SITE}</link>
    <description>New pins for the ${esc(board)} board.</description>
    <language>en-us</language>
${body.join('\n')}
  </channel>
</rss>
`;
}
