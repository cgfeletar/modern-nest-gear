# Turning on client editing

During the build, Keystatic runs locally at `http://localhost:4321/keystatic` and saves straight to the files in `src/data/`. The live site stays fully static.

Most small-business clients only change hours, menu items or FAQs a few times a year. If that's this client, skip this. Make the edits for them as part of a maintenance plan.

If they want to edit themselves:

1. Put the site in a GitHub repo the client can be invited to (or keep it in yours and invite them).
2. In `keystatic.config.ts`, change storage to:
   ```ts
   storage: { kind: 'github', repo: 'OWNER/REPO' },
   ```
3. Add a server adapter so the editor can run in production, for example Cloudflare:
   ```bash
   npx astro add cloudflare
   ```
   Then in `astro.config.mjs`, load `keystatic()` in production too (remove the `isDev` check). Pages stay prerendered; only `/keystatic` runs on the server.
4. Deploy, open `https://their-domain/keystatic`, and follow Keystatic's prompt to create the GitHub app.
5. Every save becomes a commit, and the host rebuilds the site in about a minute. Tell the client that.

Show the client the editor on a short call, and add the steps to `docs/handoff.md`.
