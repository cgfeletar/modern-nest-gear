# DESIGN.md: Modern Nest Gear

The design system for this site. Agents read this before building and treat it as the spec; it overrides any palette or font a skill would pick. Main reference: `references/01-soft-dashboard-vibe.png`.

## 1. Visual theme and atmosphere

Calm, warm and organized, like a well-kept notebook from your most organized friend. The site holds a lot of numbers, so the design's whole job is to make density feel restful: cream paper, soft rounded cards, sage, generous air, and a graceful serif that says "someone cared about this." Tables are the hero, styled as soft cards, never as a spreadsheet.

- Three words: soft, organized, trustworthy.
- It should never feel like: a spreadsheet, a big-box baby store (primary colors, sale banners), or a cutesy nursery (pastel clouds, storks, script fonts).
- Closest reference and what to take from it: `01-soft-dashboard-vibe.png`. Take the cream ground, rounded hairline cards, sage, serif headings over a clean sans, small outline icons, calm rings and mini charts. Leave the script type, motivational copy and stock decor photos.

## Logo

Updated 2026-12-29 from Caitlyn's drawing: **the stroller on a ruler.** A modern stroller (green outline, tan hood, crossed frame, big wheels) rolling along a rust ruler, so it reads as "baby gear, measured."

- `src/assets/brand/mark.svg`: full mark for light backgrounds (header, footer, print). Nine ruler ticks, long and short.
- `src/assets/brand/badge.svg` (also `public/favicon.svg`): cream mark on a deep green circle, drawn simpler (no hood ribs or crossed frame, thicker lines, 5 ruler ticks) so it holds up at 16 to 64px. Used for the favicon, apple touch icon and Pinterest avatar.
- Wordmark: "Modern Nest Gear" set in Solway 500, live text next to the mark in the header (not outlined in the SVG). Optional tagline in DM Sans: "Baby gear, by the numbers."
- Clear space: at least half the mark's height on every side. Minimum size: mark 32px, badge 16px.
- Don't recolor the hood or ruler, add shadows, or put the full mark on deep green (use the badge there).

## 2. Color

From the kiwi palette, with navy from the ginkgo palette for text. Contrast checked (WCAG AA).

| Role | Hex | Use |
| --- | --- | --- |
| Background | `#F7F3EC` | Page ground (warm cream) |
| Surface | `#FFFDF9` | Cards, tables |
| Surface soft | `#EFEDE6` | Table group labels, filter panel, quiet bands |
| Ink | `#0F2C3D` | Body text, numbers (13.1:1 on background) |
| Muted | `#5A6B63` | Labels, units, secondary text (5.1:1 on background, 4.8:1 on surface soft) |
| Primary | `#476055` | Headings accents, active filters, links, rings (6.2:1) |
| Sage | `#9BA99A` | Lines, inactive chips, chart strokes, icons. Never for text under 18px. |
| Accent | `#B15F2D` | Store buttons only, "See at Target" (white text 4.6:1) |
| Accent hover | `#9A4F22` | Hover and press on accent |
| Match tint | `#F6E9DC` | Highlights the cells that meet a "best for" rule |
| Tan | `#D89E6D` | Small badges and one decorative mark per page. Never for text. |
| Line | `#E3E1D8` | Card borders, row dividers |
| Alert | `#A4423A` on `#F8E5E1` | Recall flags only |

Rules: rust is for buy buttons, so the money click stands out on a screen of sage. The only other rust is inside Caitlyn's artwork: one small detail per line icon, and the paintings. One match tint per table. No pure white page background and no pure black text.

## 3. Typography

| Role | Family | Weight | Size desktop / phone | Notes |
| --- | --- | --- | --- | --- |
| Display (h1) | Solway | 500 | 52px / 36px | Sentence case. No italic: Solway has none, so accent a phrase with color. |
| Headings (h2, h3) | Solway | 500 | 30px, 22px / 26px, 20px | |
| Body | DM Sans | 400 | 17px / 17px | Line height 1.6 |
| Table cells | DM Sans | 400 | 15px / 14px | `font-variant-numeric: tabular-nums` (confirm the font supports it at build) |
| Small, labels | DM Sans | 500 | 13px / 13px | Group labels in small caps with light letter spacing |
| Units | DM Sans | 400 | 0.8em of the number | Muted color, so the number leads |

Source: Google Fonts, self-hosted through Astro's font API. Two families only.

## 4. Layout and spacing

- Content width: 76rem for tables, 42rem (65ch) for prose.
- Grid: card grid like the reference: 12 columns, 24px gutters, cards span 4, 6 or 12.
- Section rhythm: generous. 64 to 96px between sections, 24px between cards.
- How layers and depth happen: cards on cream with hairline borders and 16px radius, a soft surface band behind filters, one quiet sage line drawing (leaf or nest mark) per page, numbers set large inside rings and stat cards. No drop shadows beyond a 1px soft shadow on hover.

### Tables (the most important component)

- Rounded card container (16px), white-cream surface, hairline border.
- No vertical gridlines. Faint `Line` dividers between rows only.
- Row height 52px desktop, 48px phone. Cell padding 12px 16px.
- Specs grouped under small-caps labels on `Surface soft` ("Size and fit", "Weight and limits", "Safety and certifications", "Materials").
- First column (product) is sticky on horizontal scroll, with a soft fade at the scroll edge.
- Sorting: click a column header; the active sort shows a small sage arrow.
- Column labels stay pinned to the top of the screen while the table scrolls.
- Text cells stop at two lines, except limits and starting ages, which are never cut.
- Matches for the current filter get `Match tint`, and those columns move next to the name. Missing values show an en dash in muted, never a blank.
- Each value has a tiny source link (superscript dot or "source" on hover and focus) that opens the cited page.
- On phones: the category table becomes stacked product cards with the list price across from the name, then six key specs, two to a row (`card` in `src/lib/categories.ts`), plus any spec being filtered on. Tapping the card or its outline "All specs" button (left) opens the product page with everything; the store button (right) is its own link. Compare tables scroll sideways with the sticky first column.

## 5. Components

- Buttons: 12px radius. Primary (`See at Target`) is rust with white text. Secondary is outline in sage with primary-green text. Press scales to 0.98.
- Links: primary green, underline offset 3px, thicker underline on hover.
- Filter chips: pill shape. Inactive: sage outline, primary text. Active: primary fill, cream text, small check icon.
- Stat cards (like the reference's progress cards): the key number large in Solway, label small and muted. On product pages, a pale sage track with a primary green dot shows where the number sits between the lowest and highest we list.
- Shortlist and fit rows: every row uses the same column widths, and store buttons are one width, so numbers line up down the page.
- Cards: 16px radius, hairline border, 24px padding.
- Badges: "Last checked Dec 2026" (muted), "Recall issued" (alert colors), "Sources disagree" (tan outline).
- Header: not sticky. Logo wordmark left, search box right, no category links (Caitlyn, Dec 30, 2026). On phones the search box gets its own row under the logo. The empty box lists the categories, so they're one tap away on every page.
- Hearts: Tabler outline heart in primary green, filled when saved. Header has "My list" with a count (logo row on phones). Saved list opens as a table when everything is one category and as cards when it's mixed. PDFs fit six cards to a page, and every page starts with the logo and name in Solway.
- Search results: white panel under the box, each row a small line icon, a title and one muted line. Grouped into Products and Pages.
- Footer: categories, How we get our numbers, affiliate disclosure, corrections email, Pinterest.
- Icons: Tabler outline at 1.5px stroke, sage or primary.

## 6. Imagery

- No scraped product photos. Manufacturer images are copyrighted.
- Category icons (Caitlyn's own set, Dec 2026): line drawings in primary green (`#476055`) with one rust detail (`#B15F2D`), in `src/assets/icons/<slug>.svg`. `CategoryIcon.astro` picks the file. The `-small` files are the same drawings with a heavier line, for 40px and under. Some product types have their own drawing (double strollers, convertible and booster car seats, wraps, ring slings, hip seats), listed in `typeIcons` in `src/lib/categories.ts`. All-in-ones use the convertible. Other types use the category's drawing. They have `-small` files too, for search results.
- Category paintings (same set): the painted version of each item on cream paper, in `src/assets/home/categories/<slug>.jpg` at 16:10. Used on the home page tiles and on Pinterest pins. Product photos come later through the retailer's approved product image API.
- Product pages: the line icon sits small next to the name (56px on phones, 80px wider up). No big image spot until a product has an approved photo (Caitlyn, Dec 30, 2026).
- Which to use: line icons for small or repeated spots (chips, list cards, product pages), paintings where the picture is the point.
- Cribs and bassinets are always shown empty: no blankets, pillows or toys. The carrier line icons are empty too. The crib painting had its blanket removed for this.
- One line style and one painted style. No other icon sets, no stock photos.
- Pinterest images: 1000 x 1500, cream background, Solway title, the key number large ("Folds to 30 in"), wordmark at the bottom.

### Home page exceptions (approved by Caitlyn, Dec 2026)

The data pages stay calm. The home page is allowed to draw people in:

- Phones use their own tall picture (`hero-phone.jpg`, 9:16): the stroller mom and the car seat dad, with plain wall above the awnings for the text.
- `public/og.jpg` (social share image) is the same illustration, cropped to 1200 × 630.
- A full-image hero: Caitlyn's illustration (`src/assets/home/hero.jpg`) runs edge to edge, with the headline, ruler, short intro and category buttons centered on its plain wall, above the awnings. Text never sits on leaves or people. Nothing overlaps the art. Right under it, a row of four standout numbers (lightest, narrowest, shortest) is picked from the data at build time; choose which ones in `standouts` in `src/data/home.json`. Alt text is in `src/data/home.json`.
- Category tiles can take photos at `src/assets/home/categories/<slug>.(jpg|png|webp)`: Caitlyn's own photos or images from an approved retailer image API only, never scraped. They now hold Caitlyn's category paintings. Without a file the tile shows the line icon on a tint.
- A full-width primary green band for "how this works".
- One hero entrance (a 600ms fade and rise), off under reduced motion.
- Rust still only on store buttons. Home buttons are primary green or cream.

## 7. Motion

Quiet only (see CLAUDE.md house rules).

- Hover: cards lift with a 1px soft shadow; table rows tint to `Surface soft`.
- Filters: matching rows fade the tint in over 160ms. Rows don't animate position.
- Hero entrance: none needed.
- Reduced motion: movement stops, color and opacity changes still show state.

## 8. Voice in the interface

Plain and friendly. "See at Target", "Show specs", "Clear filters", "Compare these 3". Empty filter state gets a little humor: "Nothing folds that small and still fits a toddler. Try loosening one filter." No exclamation points.

## 9. Do and don't

| Do | Don't |
| --- | --- |
| Let the numbers be big and calm | Cram 20 columns at 12px |
| Show units small and muted | Repeat units in every header and cell |
| Use cream, sage and air | Use pure white and gray gridlines |
| Use rust only on store buttons | Use rust for headings or decoration |
| Use the one category icon set | Mix icon sets or use stock photos |
| Show sources and dates quietly | Hide where numbers came from |

## References

| Site or file | Take this | Leave this |
| --- | --- | --- |
| `references/01-soft-dashboard-vibe.png` | Cream, cards, sage, serif over sans, calm stat cards | Script fonts, motivational copy, decor photos |
| `references/02-kiwi-palette.jpg` | The palette | The photo |
| RTINGS | Data depth, sortable tables, methodology page | Cold gray look |
| Wirecutter | Calm editorial explanations | Testing claims |
| Babylist | Warm but not cutesy | Store UI |
