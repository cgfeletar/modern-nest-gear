# Launch checklist: [client name]

Mark each item ✅ done, ➖ not applicable, or ⏳ waiting on [who].

## Content and facts
- [ ] `npm run check:launch` passes with zero FAIL (no `[NEED: ...]`, real domain, og.jpg, real favicon)
- [ ] Name, address, phone, hours match Google Business Profile exactly
- [ ] Prices, menu and services confirmed by the client
- [ ] Stand-in photos replaced, or the client approved them in writing
- [ ] Privacy policy reviewed by the client
- [ ] Spelling of names, streets and products checked by the client

## Works
- [ ] Netlify form detection on, notification email set to the client's address
- [ ] Test form submission reached the client's inbox (not spam) and landed on `/thanks`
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
- [ ] `npm run verify` passes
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
