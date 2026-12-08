# Quiet terminal — visual refresh

## Intent
Keep the "paper terminal" identity but stop it looking like a template. The page should read as curated, with current robot work obvious at a glance. This finishes the visual cleanup agreed in Aug 2026 that was never applied.

## Goals
- Remove the costume: fake macOS window, title bar dots, dotted desk background, "Last login" line.
- Use monospace for structure only (section commands, research index rows, venues, link brackets, bibtex). Use a readable proportional font for prose (bio, blurbs, abstracts, hiring text).
- Cut the palette to ink, muted, one accent (orange `#c8731b`) and links (blue `#1f6bb8`). Green goes away.
- Remove every drop shadow, hover-lift and blink.
- Make the name the loudest thing above the fold. The hiring notice is a single ruled line that expands.

## Non-goals
- No change to the research index structure, grouping, preview panel or its JS.
- No content rewrites beyond moving contact links into the header.
- No webfonts or build step. Use system font stacks only.

## Anti-goals
- Becoming a generic academic template (sans-serif + left rail).
- Losing the terminal voice: the `$ cmd` headings, `[link]` brackets, `01/` group dirs and the closing prompt stay.

## Approaches considered
- **A. Quiet terminal (picked):** keep the structure, strip the chrome, split fonts by role. This is mostly CSS work, and the index stays as is.
- B. Man page: all-mono `NAME/SYNOPSIS/...` layout. Readability stays poor and the videos don't fit it.
- C. Editorial split rail: modern, but it dilutes the terminal and clashes with the sticky preview.

## Design
**Page.** Paper colour `#f7f5ef` runs full-bleed. A single centered column, max 960px wide. No `.term` border, radius or shadow. Delete `.titlebar` and `.login` from the HTML.

**Fonts.**
- Prose: `Charter, "Bitstream Charter", "Iowan Old Style", Georgia, serif` at 17px / 1.6, capped around 68ch.
- Structure: the existing mono stack at 14px.

**Header** (replaces `.banner` box and `cat contact.txt` section):
```
Dingqi Zhang                          [cv] [scholar] [linkedin]
"ding-chee" · Staff Research Scientist, Multiply Labs
robot learning & control · PhD UC Berkeley (BAIR) · BS Cornell
dingqi [at] berkeley [dot] edu
──────────────────────────────────────────────────────────────
```
- Name in serif, about 40px. The `role/focus/edu` keys go away; the content reads as two short lines.

**Hiring.** A `<details>` element under the header rule.
- Summary line: `▸ hiring — research interns (MS/PhD) and full-time research scientists`. The `▸` is in the accent colour.
- Expanded: the existing paragraph plus the topics as plain inline text separated by ` · `.
- No box, background, shadow or blink.

**Section headings.** `$ cmd` in mono 15px bold with a hairline rule below. `$` is in the accent colour. `whoami` drops the full `dingqi@web:~$` prompt and uses the same short `$` as the others.

**Research index.**
- Unchanged structure.
- The active row loses the cream fill and keeps a 2px accent left border plus an accent title.
- Blurbs and abstracts in serif. Abstracts get a 2px left rule instead of a dashed box.

**Images and video.** 1px hairline border, 4px radius, no shadow, no hover transform. The headshot keeps the cat hover-swap.

**Projects, personal and footer.** Same rules: gallery without shadows, mono key/value lines kept for `personal.md`. The closing `dingqi@web:~$ █` prompt stays, with a static cursor.

**Mobile.** The existing breakpoints carry over. The header links wrap under the name.

## Left to the builder
Exact spacing values and muted grey tuning. Clean out dead CSS (`.item.hero`, `.group`, `.aka`, `.news` if unused).
