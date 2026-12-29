# Pinterest pins

How a pin gets from an idea to Pinterest.

1. **Plan and review in Notion.** Command Center > Pins. Caitlyn sets a pin to Approved or leaves a note.
2. **Approved pins move here.** The image goes in `public/pins/<id>.jpg` (1000 x 1500) and the pin goes in `src/data/pins.json` with `"approved": true`.
3. **The site posts them.** `netlify/functions/pin-feed.ts` serves one RSS feed per board. Pinterest checks each feed and posts what's new within a day.

## pins.json

- `launchDate`: `null` until the site is live, then the launch day as `YYYY-MM-DD`. While it's `null`, pins with a `launchDay` don't post.
- `launchDay`: 1 is launch day, 2 is the day after. For pins planned after launch, use `postDate` instead.
- `approved`: only `true` pins reach Pinterest. Set it only when Caitlyn has approved that pin in Notion.
- `path`: the page on this site that answers what the pin promises, never the home page.
- `id`: never change it after a pin has posted. Pinterest may treat a new id as a new pin.

`npm run check:site` fails if an approved pin has a missing image, a page that doesn't exist, text that's too long or no date. Drafts only get a warning.

## Feeds

`/feeds/registry.xml`, `/feeds/strollers.xml`, `/feeds/car-seats.xml`, `/feeds/carriers.xml`, `/feeds/bassinets-and-cribs.xml`, `/feeds/high-chairs.xml`

On a preview deploy the feeds list every pin, approved or not, so a batch can be checked. The live site lists only approved pins whose day has come, for 60 days.

## Connecting Pinterest (once, on a computer)

1. The site has to be live on modernnestgear.com.
2. In Pinterest settings, claim modernnestgear.com.
3. Create the six boards, named exactly as in `src/lib/pins.ts`.
4. Settings > Create Pins in bulk > Auto-publish > Connect RSS feed. Add each feed and pick its board.

## Rules for the pins

- Same rules as the site: no "tested", no "safest", every number matches the product data.
- No Amazon prices, star ratings or review quotes.
- No AI pictures of real products. Cribs and bassinets are always shown empty.
- Pinterest treats repeats as spam. Two pins on one topic need a different picture and a different angle.
