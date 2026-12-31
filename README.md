# Modern Nest Gear

Baby gear compared by the numbers: side-by-side specs for strollers, car seats, carriers, bassinets, cribs and high chairs, with a source for every spec. modernnestgear.com

Built from Caitlyn's [site-starter](https://github.com/cgfeletar/website-builder) (Astro, Netlify).

- `CLAUDE.md`: project rules and house rules (start here)
- `PRODUCT.md`: the brief
- `DESIGN.md`: the design system
- `.claude/pipeline/plan.md`: sitemap, data schema, "best for" lists, phases
- `references/`: design references

```bash
npm install
npm run dev
npm run verify      # build, site checks, screenshots of one page of each kind
npm run verify -- terms cribs   # same, but shoots only the pages you name
npm run verify:all  # shoots every page (slow: before launch or a sitewide design change)
```

Third-party skills are pinned in `skills.lock.json` and gitignored. Install them with the site-starter's `scripts/install-skills.sh <this-folder>`.
