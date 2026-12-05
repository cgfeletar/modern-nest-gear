---
name: web-design-guidelines
description: >
  Reviews UI code against Vercel's Web Interface Guidelines (forms, focus,
  touch, typography, images, performance, content). Use when asked to review
  UI, check accessibility or UX, or audit a page against best practices.
user-invocable: true
argument-hint: <file-or-pattern>
---

# Web Interface Guidelines

Review files for compliance with the Web Interface Guidelines.

The rules are in `guidelines.md` next to this file: a pinned copy of `command.md` from github.com/vercel-labs/web-interface-guidelines (commit 434b7f913646, MIT). Vercel's original skill fetches that file live on every run; the local copy keeps reviews repeatable. To update, copy the new `command.md` over `guidelines.md` and bump the commit in site-starter's `skills.lock.json`.

## How it works

1. Read `guidelines.md` in full.
2. Read the files to review (the argument, or ask which files).
3. Check them against every rule.
4. Report findings in the terse `file:line` format the guidelines specify.

Where a guideline conflicts with this site's CLAUDE.md house rules (for example motion), CLAUDE.md wins. Note the conflict instead of flagging it.
