# Launch checklist: Modern Nest Gear

Mark each item ✅ done, ➖ not applicable, or ⏳ waiting on [who].

## Content and facts
- [ ] `npm run check:launch` passes with zero FAIL (no `[NEED: ...]`, real domain, og.jpg, real favicon)
- [ ] Name, address, phone, hours match Google Business Profile exactly
- [ ] Prices, menu and services confirmed by the client
- [ ] Stand-in photos replaced, or the client approved them in writing
- [ ] Privacy policy reviewed by the client
- [ ] Spelling of names, streets and products checked by the client

## Works
- [ ] Product suggestion form (under every category table, form name `add-product`). ⏳ waiting on Caitlyn, in the Netlify dashboard:
  - [ ] Turn on form detection for the site
  - [ ] Add an email notification for new `add-product` submissions, and confirm the address if Netlify emails you to verify it
  - [ ] Redeploy, since Netlify only finds the form on a new deploy
  - [ ] Send a test from a table page on the live domain, on a phone. It should land on `/thanks`, show up in Netlify, and reach the inbox (not spam)
  - [ ] Decide who watches the inbox. The page promises 48 hours, and new products aren't added automatically
- [ ] Every `tel:`, `mailto:` and directions link tested on a phone
- [ ] Booking or ordering links go to the right place
- [ ] 404 page shows for a made-up URL
- [ ] Checked on a real iPhone and Android phone

## Search and sharing
- [ ] `site` in `astro.config.mjs` set to the real domain
- [ ] `public/og.jpg` (1200x630) added; link preview checked by texting the URL
- [ ] JSON-LD passes Google's Rich Results Test
- [ ] Sitemap submitted in Google Search Console; domain verified
- [ ] Google Business Profile website field points to the new site
- [ ] Old site's URLs redirected (301) in `netlify.toml` if the domain or paths changed

## Speed and quality
- [ ] `npm run verify:all` passes
- [ ] PageSpeed Insights mobile: performance 90+, accessibility 100 (or noted why not)
- [ ] site-reviewer verdict is Ready, P2s logged

## Accounts and ownership
- [ ] Domain is in the client's name, auto-renew on, renewal date recorded
- [ ] Netlify site connected to the GitHub repo; deploys on push to main
- [ ] HTTPS on in Netlify; the custom domain is primary and the other host (www or bare) redirects to it
- [ ] Security headers present (check securityheaders.com)
- [ ] Analytics on (`PUBLIC_PLAUSIBLE_DOMAIN` set) and a test event shows up
- [ ] Form provider account documented
- [ ] `docs/handoff.md` filled and sent

## After launch (week 1)
- [ ] claude-seo: `/seo local <url>` and `/seo audit <url>`; fix anything P0/P1
- [ ] Search Console shows pages indexed
- [ ] Check analytics for calls, directions and form sends
