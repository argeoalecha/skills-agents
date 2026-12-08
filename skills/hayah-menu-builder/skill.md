---
name: hayah-menu-builder
description: >
  Generates polished, self-contained interactive cooking-menu / recipe HTML files branded with the
  Hayah-AI Coral theme and logo. Use this skill whenever the user wants to turn a dish, recipe,
  restaurant menu item, or food photo into a shareable interactive recipe page — especially when they
  mention "menu", "recipe card", "cooking", "dish", or ask to "save this recipe to HTML/an interactive
  file" in a branded format. Produces a single self-contained HTML file with a servings stepper that
  rescales every ingredient, tappable step checkboxes, and per-step countdown timers, all styled in
  Hayah-AI's dark-teal/coral/mint palette with the embedded inline-SVG logomark. Trigger even if the
  user doesn't say "Hayah-AI" explicitly but asks for a branded or "my theme" recipe/menu page.
---

# Hayah-AI Menu Builder

Turn any recipe or menu item into a single self-contained, interactive HTML page in the **Hayah-AI Coral** variant (warm consumer / hospitality — see `/theme-hayahai`, the brand's single source of truth). Output is a single HTML file with no build step, mobile-responsive, and AA-contrast on all text, including completed steps and optional ingredients (only the logo wordmark, which WCAG exempts, is below 4.5:1). Fonts load from Google Fonts when online and fall back to system serif/sans/mono offline, so the page still renders without a network — the typography just degrades gracefully.

## What the output gives the end user

- **Servings stepper (1–20)** that live-rescales every ingredient amount.
- **Tappable step checkboxes** that strike through completed steps and flatten their card to cream (no opacity fade, so text stays AA).
- **Per-step countdown timers** (start / pause / reset) with a soft chime on completion. Timers run off the wall clock, so they stay correct when the phone locks or the tab is backgrounded.
- **Embedded Hayah-AI logomark** (arc + coral dot) and wordmark — no external image needed.
- **Cook's Notes** callout, prep/cook/difficulty meta bar, allergen/seafood-essence badge.

## Workflow

1. **Gather the recipe data.** From the conversation, an uploaded food photo, a pasted recipe, or a web search. If the source is a photo or a thin menu description, search the web for a faithful technique/ingredient list before generating — don't invent quantities. Extract: dish name, one-line description, allergen note (optional), prep/cook minutes, difficulty, ingredient list (amount + unit + name + optional flag), and ordered steps (title + body + optional timer seconds).

2. **Use the template as-is.** `~/.claude/skills/hayah-menu-builder/assets/template.html` is the canonical layout — do not redesign it. The only things you change are the `DATA` object inside the `<script>` and the static `<title>`.

3. **Fill the `DATA` object.** Schema:

   ```js
   const DATA = {
     title: "Fresh Tomato & Herb Spaghetti",
     subtitle: "Queso de Bola",          // optional second line, "" to omit
     description: "Spaghetti with a homemade sauce of fresh tomatoes…",
     allergen: "Contains seafood essence", // optional, "" to omit the badge
     prep: 15, cook: 35, difficulty: "Easy",
     baseServings: 4,
     ingredients: [
       // [amount, unit, name, optional?]
       [400, "g", "spaghetti", false],
       [3, "", "anchovy fillets (or 1 tsp patis)", false],
       [0.5, "tsp", "chili flakes", true],
     ],
     steps: [
       // [title, body, timerSeconds|null]
       ["Brown the mushrooms", "Heat half the oil…", 480],
       ["Finish and serve", "Off heat, fold in basil…", null],
     ],
     notes: [
       "Queso de bola is saltier than parmesan — taste before salting.",
     ],
   };
   ```

   Rules for the data:
   - **Units**: use `g, kg, ml, l, tsp, tbsp, cup, oz, lb, pinch`, or `""` for countable items (fold the counting noun into the name, e.g. `"garlic cloves"`).
   - **Amounts** scale linearly from `baseServings`. The template rounds scaled amounts to 2 decimals and strips trailing zeros (e.g. `0.5`, `1.25`) — it does not render vulgar fractions like ½.
   - **`optional: true`** softens the ingredient name and adds an "optional" tag.
   - **Timers** are in seconds; use `null` for active hands-on steps with no waiting.
   - **Plain text only** in every string — the template escapes HTML, so markup shows literally.
   - Keep the `description` in the end user's voice — what the dish is, not marketing fluff.

4. **Generate the file.** `<slug>` is a kebab-case version of the dish name; write into the current working directory.
   - Copy the template: `cp ~/.claude/skills/hayah-menu-builder/assets/template.html ./<slug>.html`
   - Read `./<slug>.html`, then Edit it twice:
     - Replace the whole placeholder block — from `const DATA = {` through the `};` immediately before the closing `/* ===…=== */` line — with the filled-in object.
     - Replace `<title>Hayah-AI Menu</title>` with `<title>Hayah-AI · <dish name></title>` (the script sets the same title at runtime; the static one covers link previews and no-JS).
   - Sanity check: `grep -c "Fresh Tomato" ./<slug>.html` prints `0` (no sample data left behind) unless that is the dish.

5. **Present it.** Give the absolute path to the file, a one-line summary of the interactive features, and offer `open ./<slug>.html` to preview it in the browser. Do not paste the full HTML into chat.

## Brand tokens (already baked into the template — reference only)

Values come from `theme-hayahai/hayahai-design/project/themes/hayah-coral.json`. If that file changes, re-sync the template's `:root` block.

| CSS var | Hex | Use |
|---|---|---|
| `--teal` | `#0a3d3a` | brand bar, headings, primary text, step numbers, timer buttons |
| `--ocean` | `#1E6E66` | subtitle, checked state, finished timer, "optional" tag, focus ring, teal-button hover |
| `--coral` | `#ff6b47` | logo dot, italic `ai`, stepper button fill (teal `+`/`−` glyph: 4.3:1, 5.4:1 on hover; white would be 2.8:1), allergen border, notes rule |
| `--coral-light` | `#ff8f73` | coral-button hover (theme `--coral-400`; lightens so the teal glyph stays legible) |
| `--coral-ink` | `#c4401f` | small coral text — kicker, amounts, section titles, meta values, running timer (4.8:1 on cream; brand coral is only 2.6:1, so never use it for small text) |
| `--mint` | `#A1E4DB` | brand-bar badge and border, tag border, note bullets |
| `--cream` | `#faf7f5` | page background |
| `--card` | `#ffffff` | cards |

Type stack: **Fraunces** (display/headings — the Coral variant's display face), **Outfit** (body/UI), **JetBrains Mono** (eyebrows, amounts, labels), **DM Serif Display** (logo wordmark). The template loads them from Google Fonts with system-serif/sans fallbacks so it still renders offline.

Logo: the template uses the **dark-background** treatment of the canonical theme-hayahai mark, because it sits on the sticky dark-teal brand bar — inline SVG arc (stroke `#faf7f5`, `stroke-width="8"`, path `M 12 52 A 28 28 0 0 1 52 12`) and coral dot (`#ff6b47`), followed by an HTML wordmark in DM Serif Display (cream `hayah`, mint `#A1E4DB` `-`, italic coral `ai`) and the `lifestyle cooking` tagline beneath. Do not substitute a raster image (the theme's raster lockups are light-surface only and disappear on the teal bar).

## Guardrails

- **Don't redesign the template** per request — keep brand consistency across every menu generated. Adjust only data and (if truly needed) accent hue via the `:root` CSS variables above.
- **Don't invent quantities** from a photo alone; verify with a search.
- **One dish per file.** For a multi-item menu, generate one file per dish and list all the paths at the end.
- Respect the brand: lowercase `hayah-ai`, coral italic `ai`, mint `-` on the dark bar, tagline `lifestyle cooking`.
