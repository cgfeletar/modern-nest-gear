---
name: site-essentials
description: >
  What every small-business website needs beyond looking good: findable facts,
  one clear action, working forms, editable content, analytics on actions,
  finishing details and legal basics. Use when planning, building or reviewing
  a client site, and before launch.
user-invocable: false
---

# Small-business site essentials

A beautiful site that hides the hours or loses form submissions has failed. Check every item. Each one says why, so you can judge edge cases.

## Findable facts (NAP)

- Name, address and phone are on the home page and in the footer of every page, as text (not only in an image or map). Search engines and AI answers read them from the page.
- They match the Google Business Profile character for character ("Suite 2" vs "#2" counts). Mismatches weaken local ranking.
- The phone is a `tel:` link. The address links to the Google Maps listing from their Business Profile, so reviews and directions are one tap away.
- Hours are on the home page, with a line for holidays or exceptions. Wrong hours are the most common complaint about local business sites.
- A service-area business (they travel to customers) says which neighborhoods or cities, and may hide the street address.

## One clear action

- Each page has one main action: call, book, order, request a quote, or get directions. It appears near the top and again at the end, with the same label.
- On a phone, the main action and phone number are visible without scrolling.
- Secondary actions look secondary. Two equal buttons split attention.
- Buttons say what happens ("Request a quote", "Book a table"), not "Submit" or "Learn more".

## Forms that work

- Ask only what the client needs to reply: usually name, email or phone, and a message. Every extra field costs submissions.
- Spam protection that doesn't punish people: a honeypot field first, a provider's built-in filter second, a CAPTCHA only if spam gets through. The honeypot only works with the field name the provider filters on (Netlify: `netlify-honeypot`; Formspree: `_gotcha`).
- Never post a form to `mailto:`. It opens a mail app, or does nothing, on most phones and webmail.
- After sending, a clear confirmation on the page or a thank-you page (`/thanks` in this starter), plus what happens next ("We reply within one business day").
- Before launch, send a real test and confirm it reaches the client's inbox, not spam. Forms that silently fail are the worst bug a small business site can have.

## Proof and reassurance

- Real photos of the place, the people, the work. Stock photos read as generic and make the business look smaller.
- Real reviews or testimonials only, with the client's permission, attributed by first name or business. Link to the Google reviews.
- Answer the questions people ask before they call: pricing range, parking, booking lead time, areas served. An FAQ section does this and helps AI answers cite the site.

## Editable by the client (or by you, quickly)

- Hours, menu or services, FAQs and specials live in `src/data/`, editable in Keystatic.
- Decide at intake who edits after launch. Document it in the handoff.

## Measure actions, not just visits

- Analytics counts calls, direction clicks, emails, form sends and main-action clicks as named events (`data-track` in this starter). Page views alone don't show whether the site works.
- Prefer cookieless analytics (Plausible) so no consent banner is needed. If the client insists on GA4, add a consent banner.

## Finishing details

- Favicon (`favicon.svg`) plus a 180x180 `apple-touch-icon.png` for iPhones, and a 1200x630 social share image (`public/og.jpg`) so links look right in texts and social posts.
- A helpful 404 page with a way home and the phone number.
- Images: compressed, sized with width and height, lazy below the fold, real alt text.
- Fonts: at most two families, self-hosted (Astro's `fonts` config does this), the display face preloaded, `font-display: swap`.
- Every page has its own title and description.
- Works and reads well at 390px wide. Most local searches happen on phones.

## Legal basics (not legal advice)

- A privacy policy that matches what the site actually collects (the starter has a template; the client confirms it).
- Cookie consent only if the site sets non-essential cookies.
- Accessibility to WCAG 2.2 AA (see the `accessibility` skill). It is also a legal exposure for US businesses.
- Copyright year in the footer updates itself.

## Ownership and handoff

- The client owns the domain, in their name, with auto-renew on. Many small businesses lose their domain when a former helper's card expires.
- Hosting, form provider and analytics accounts are in the client's name or documented in the handoff with how to transfer them.
- `docs/handoff.md` lists every login, renewal date and how to make common updates.
