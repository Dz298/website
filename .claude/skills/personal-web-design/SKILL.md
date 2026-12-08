---
name: personal-web-design
description: Use when changing the look, layout, typography, colours, sections or copy presentation of Dingqi Zhang's personal website (index.html, stylesheet.css, _mockups/), when proposing or critiquing a redesign, adding a new section, window or paper, or when the user says the page feels crowded, dense, overwhelming, unclear or too plain.
---

# Personal web design rules

## Core principle

The site is a **macOS desktop of floating windows on a dotted paper desk**. That window metaphor is the page's identity and the thing people remember (von Restorff isolation effect). Never remove it. Every other choice must be justified by a **named design rule** from the table below, not by taste. The user explicitly rejected proposals that were "biased" (personal taste presented as rules).

## The rules and where they come from

| Rule | Source | How it applies here |
|---|---|---|
| The one distinctive element is what people remember | von Restorff effect | Keep the windows, title bars, traffic-light dots, desk dot grid and shadows |
| Shadows show elevation. Define a type scale and palette up front. Emphasise by de-emphasising the rest | *Refactoring UI* (Wathan & Schoger) | Windows float with soft shadows; fixed tokens below; secondary text greyer and smaller instead of key text louder |
| Contrast: if two things differ, make them very different. Plus Repetition, Alignment, Proximity | Robin Williams, *The Non-Designer's Design Book* | Two clearly different fonts, never near-alike ones; no near-duplicate sizes or colours |
| Clear visual hierarchy; page split into clearly defined areas; cut noise | Steve Krug, *Don't Make Me Think* | One window per job; windows do **not** overlap |
| Body text 15–25px, 45–90 characters per line, 120–145% line spacing, no monospace for running text, underline only links, bold or italic sparingly | Matthew Butterick, *Practical Typography* | Serif body at 17px / 1.5, line length about 50–65ch |
| Use a novelty face once, in a small place. Match the voice of Latin and CJK faces | Bringhurst, *The Elements of Typographic Style* | Handwriting only on the sticky note; Chinese characters in a Song/Ming serif |
| Show the evidence itself | Tufte | Robot clips are the first thing the eye lands on |
| Small text needs 4.5:1 contrast | WCAG 2.x AA | Check every grey and every coloured text |

## Layout (chosen design: "desktop of windows", mockup `_mockups/b.html`)

| Window | Job | Fixed details |
|---|---|---|
| Terminal `dingqi@web: ~ — zsh` | Who you are | Name (largest, bold), role, `[cv] [scholar] [linkedin]`, obfuscated email, `$ whoami` bio, headshot about 170px that swaps to the me-with-cat photo on hover ("hover me 🐱"), and a foldable `# how to pronounce my name?` at the end |
| Player | Current work, shown first | Title bar always reads **"highlights of current research"**; pill buttons switch BRACE / OATH / KinoGen / BOPI; caption under the clip |
| Finder `~/research` | All papers | Thumbnail tiles grouped `01/ 02/ 03/`; clicking a tile opens details beside the grid |
| Sticky note | Hiring | Yellow, slightly rotated, handwriting font |
| Photos — personal | Hobbies | Caption under each photo (hobby name + place); below them, one line "I'm also raising a cat named 面条 ("meeteow")…", where hovering or focusing the phrase pops up the cat photo |

- Windows are draggable by their title bar on desktop. On phones (under 768px) they stack in one column (terminal, player, sticky, Finder, photos) and dragging is off.
- Pronunciation content: `Dingqi = "ding-chee"`, then "In Chinese, my name is 张定绮 (Zhāng Dìngqǐ):", then a three-row table: 张 Zhāng family name; 定 dìng a grounded, meditative stillness; 绮 qǐ originally fine silk, adding a sense of quiet grace. Keep it a **table**; the user tried a prose paragraph and preferred the table.

## Tokens

```css
--desk:#e7e3da;  --paper:#f7f5ef;  --bar:#ece7dd;  --rule:#d9d3c6;
--ink:#2b2a27;   --muted:#686357;  /* 5.5:1 on paper: never lighter */
--accent:#c8731b;  /* 3.25:1, so markers and borders only, never text */
--link:#1f6bb8;
--serif: Charter, "Bitstream Charter", "Iowan Old Style", Georgia,
         "Songti SC", "Noto Serif SC", "Noto Serif CJK SC", serif;
--mono:  ui-monospace, "SF Mono", Menlo, Consolas, monospace;
--hand:  "Chalkboard SE", "Segoe Print", "Bradley Hand", cursive;
```

- **Type scale: 12 / 13 / 15 / 17 / 22 / 36 px only.** 16 and 30 are allowed only as phone variants of 17 and 36. Nothing below 12px.
- **Fonts and their jobs:**
  - Serif: sentences (bio, blurbs, captions, author lists, abstracts).
  - Mono: labels (title bars, `$` commands, group labels, tile names, venues, `[links]`, bibtex).
  - Hand: the sticky note only. Keep Chalkboard SE; the user found Caveat illegible.
- **Bold** only for the name, headings and names of things (paper/tile names, your own name in author lists, hiring keywords). Italic once, for the key phrase in the bio.
- **Underline** only for links on hover and for the dashed affordance under a hover-reveal phrase. Never to emphasise your own name.
- **Orange** only as a marker: `$`, `▸`, the selected-tile border, the active pill border, the hover-reveal dashes.

## Simplifying: de-emphasise or fold, never delete what the user asked for

When the page "feels busy", reduce noise by making things greyer or smaller, or by folding them into `<details>`. Elements the user explicitly asked for are fixed. Propose removing one only by naming it and asking first:
- the caption (hobby + place) under each personal photo
- the four topics on the hiring sticky note
- bold tile/paper names in the Finder
- the cat hover photo and the headshot → cat hover swap
- the foldable pronunciation section with the Chinese name table
- the player title "highlights of current research"
- the window chrome, desk and shadows

## Interaction patterns the user likes

- **Fold secondary information** with `<details>` (pronunciation) instead of deleting it.
- **Hover reveals:** headshot → cat photo, cat phrase → cat photo. Every hover reveal must also work on `:focus` with `tabindex="0"`, so it works for touch and keyboard users.

## Rejected (do not propose again)

- "Quiet terminal": removing the window chrome and desk. The user found it dense, with no visual cue for what matters.
- Everything in monospace; four or more accent colours; blinking; offset or "cartoon" shadows on notices.
- Overlapping windows (felt crowded).
- A man-page layout; an editorial left-rail layout.
- Caveat or other illegible handwriting fonts; Google-hosted fonts without asking (privacy).

## How to work on the design

1. Before proposing, name the rule behind each change (use the table above). Offer 2–3 options with trade-offs and a recommendation.
2. Show, don't describe: build or update a throwaway mockup in `_mockups/` (not committed) and serve it with `python3 -m http.server 8765` from the repo root.
3. Verify visually with headless Chrome at 1440px. For phone views, wrap the page in a 390px-wide iframe, because headless Chrome won't make a window that narrow.
   ```bash
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars \
     --virtual-time-budget=5000 --window-size=1440,2200 --screenshot=OUT.png http://localhost:8765/_mockups/b.html
   ```
   To screenshot opened `<details>` or focus states, load the page in a same-origin iframe and set `.open=true` or `.focus()` on load.
4. Run the type audit before handing over: `python3 .claude/skills/personal-web-design/scripts/audit_type.py _mockups/b.html`. It lists the font sizes and families in use and the contrast of the palette, and flags anything outside the rules.
5. When the user's feedback contradicts a rule, the feedback wins. Update this skill's rules or rejected list in the same change.

## Red flags: stop and re-check

- You are about to remove or flatten the window chrome or the desk "to reduce clutter".
- You are adding a size like 14px, 15.5px or 11px "just here".
- Grey text lighter than `#686357`, or orange used for text.
- Your own name underlined; monospace used for a sentence or an author list.
- A proposal justified only by "cleaner", "more modern" or "feels better", with no rule named.
- A "simplify" step that deletes something from the fixed list above.
