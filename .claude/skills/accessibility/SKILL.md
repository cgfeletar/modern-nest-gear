---
name: accessibility
description: >
  WCAG 2.2 AA requirements for websites: semantic HTML, keyboard use, focus,
  contrast, touch targets, forms and motion. Use when building or reviewing any
  page, component or form.
user-invocable: false
---

# Accessibility (WCAG 2.2 AA)

Adapted from the accessibility skill in Caitlyn's Agents repo, made framework-neutral and updated for WCAG 2.2.

## Semantic HTML

- Use the right element: `<button>` for actions, `<a href>` for navigation, and `<header>`, `<nav>`, `<main>`, `<footer>`, `<section>` with a heading.
- Never put a click handler on a `<div>` or `<span>`. It won't be reachable by keyboard or announced by screen readers.
- One `<h1>` per page. Don't skip heading levels; pick heading levels by structure, then style them however DESIGN.md says.
- Lists are `<ul>`/`<ol>`. Hours and similar label/value pairs work well as `<dl>`.
- Addresses go in `<address>`.

## Keyboard and focus

- Everything interactive works with the keyboard, in visual order, with no traps.
- Focus is always visible. Never remove the outline without a replacement that has 3:1 contrast.
- **2.4.11 Focus not obscured:** a sticky header or cookie banner must not cover the focused element. Add `scroll-padding-top` equal to the sticky header height.
- A "Skip to content" link is the first focusable element.
- Escape closes menus and dialogs, and focus returns to the control that opened them.

## Touch targets (2.5.8)

- Interactive targets are at least 24 by 24 CSS pixels, or have enough space around them. Aim for 44 by 44 on buttons and the phone link; that's what thumbs need.
- Inline links in a paragraph are exempt.

## Visual

- Text contrast at least 4.5:1 (3:1 for large text, 24px or 18.66px bold). Check text over photos specifically; add a scrim if needed.
- Non-text contrast (input borders, icons that carry meaning, focus rings) at least 3:1.
- Never use color alone to convey meaning.
- Text can grow to 200% without content being cut off, and the page works at 320px wide with no sideways scroll.

## Images

- Informative images: alt text that says what matters in context ("Fresh croissants on the counter at the Alberta Street shop"), not the filename and not "image of".
- Decorative images: `alt=""`.
- Text inside images is also on the page as real text.

## Forms

- Every input has a visible `<label>`. Placeholder text is not a label.
- Use `autocomplete` (`name`, `email`, `tel`) so phones can fill them in.
- Mark required fields in the label text, not only with color or an asterisk.
- Errors: say what's wrong and how to fix it, next to the field, linked with `aria-describedby`.
- **3.3.7 Redundant entry:** don't make people type the same thing twice in one flow.
- **3.3.8 Accessible authentication:** no puzzles or memory tests to submit a form. Prefer a honeypot over a CAPTCHA.
- Don't disable the submit button; show the validation message instead.

## Motion

- Every animation or transition that moves things has a `prefers-reduced-motion` alternative that keeps the state change visible (a color or opacity change instead of movement). Don't use a blanket rule that kills all transitions; feedback should still show.
- Nothing flashes more than three times a second.
- Anything that moves for more than five seconds has a pause control (this starter avoids that kind of motion entirely).

## Consistent help (3.2.6)

- Contact details and the main help route (phone, contact page) are in the same place on every page. The shared footer covers this.

## Checking

- Tab through every page. Can you reach and use everything? Can you always see where you are?
- Check the 390px screenshots for touch target size and sideways scroll.
- Run the reviewer's automated checks, then spot-check one page with VoiceOver (Cmd+F5 on a Mac).
