---
name: personal-web-design
description: Use when designing, restyling, critiquing or extending a personal or academic website (layout, typography, colour, hierarchy, sections), when a page feels crowded, dense, overwhelming, flat, unclear or forgettable, or when a design proposal needs to be justified by established design principles rather than taste.
---

# Web design by established principles

## Core principle

Every design decision cites a **named principle from a designer or book**. "Cleaner", "more modern" or "feels better" are not reasons. When principles pull in opposite directions, say so and name both. When the owner's stated preference conflicts with a principle, the owner wins; record why.

## The principles

### Robin Williams, *The Non-Designer's Design Book*: CRAP
- **Contrast.** If two elements are not the same, make them *very* different (size, weight, colour, typeface). Near-alike treatments look like a mistake and read as noise. Two typefaces must differ in structure (e.g. serif vs monospace), never be two similar serifs.
- **Repetition.** Reuse the same few treatments for the same kind of thing, so the page reads as one system.
- **Alignment.** Every element sits on a visible line shared with something else; nothing is placed arbitrarily.
- **Proximity.** Related items group together; unrelated items get space between them. Overlapping or touching regions read as crowded.

### Adam Wathan & Steve Schoger, *Refactoring UI*
- **Hierarchy is not just size.** Use weight and colour (dark / grey / light) before reaching for a bigger font.
- **Emphasise by de-emphasising.** To make one thing stand out, quiet its neighbours instead of making it louder.
- **Constrained systems.** Fix a small type scale (about 5–7 sizes), a spacing scale and a palette *before* designing. Values half a pixel apart are noise.
- **Shadows mean elevation.** Use a few consistent elevation levels; a shadow says "this floats above".
- **Fewer borders.** Separate with spacing, background tints or shadows before adding lines.
- **Grey text must stay readable.** De-emphasised does not mean illegible.

### Matthew Butterick, *Practical Typography*
- Body text 15–25px on screen; line length 45–90 characters; line spacing 120–145%.
- Monospace is for code and labels, never for running text.
- Bold *or* italic, used sparingly, never both together.
- Underline only for links, never for emphasis.
- Use curly quotes and real dashes; avoid long runs of all caps; letterspace caps when you use them.
- One or two good typefaces are enough; a third must earn its place.

### Robert Bringhurst, *The Elements of Typographic Style*
- Choose typefaces that suit the content and the task; typography exists to honour the content.
- A decorative or novelty face appears once, in a small place, and must stay legible. Test it on real text at the size you'll use.
- When mixing scripts, match their voice. A Latin serif pairs with a Song/Ming-style CJK face; a Latin sans pairs with a Hei/Gothic CJK face.

### Steve Krug, *Don't Make Me Think*
- People scan; they don't read. Show a clear visual hierarchy, so what matters most is most prominent.
- Divide the page into clearly defined areas, one job each.
- Make clickable things obviously clickable.
- Cut noise and needless words.

### Edward Tufte, *The Visual Display of Quantitative Information*
- Show the evidence itself (images, video, data) rather than describing it.
- Small multiples: a grid of same-sized thumbnails invites comparison.
- Remove decoration that carries no information.

### von Restorff isolation effect (Gestalt psychology)
- The one element that differs from everything else is the one people remember. A site's signature element is an asset; minimalism that removes it trades memorability for blandness.

### Jakob Nielsen, usability heuristics
- **Aesthetic and minimalist design:** every extra unit of information competes with the relevant ones.
- **Progressive disclosure:** fold secondary information (behind `<details>`, hover or focus) instead of deleting it.

### Dieter Rams, "less, but better"
- Remove what doesn't serve the content. "Better" is the operative word: a reduction must not cost hierarchy, identity or information the owner wants.

### WCAG 2.x contrast
- Text under 18px needs at least 4.5:1 contrast with its background; large text needs 3:1. Accent colours that fail this are for markers, borders and fills only.

## Diagnosing common complaints

| Complaint | Usual cause | Principles to apply |
|---|---|---|
| "Overwhelming, too many styles" | Many near-alike sizes, colours, boxes and weights | Refactoring UI constrained systems; Williams contrast and repetition |
| "Dense, no idea what to look at" | Everything has equal weight; visuals hidden | Krug hierarchy; Refactoring UI de-emphasise; Tufte show evidence |
| "Crowded" | Regions overlap or touch | Williams proximity; Krug clearly defined areas |
| "Bland, forgettable" | The signature element was stripped | von Restorff; Rams "better", not just "less" |
| "Hard to read" | Monospace or small grey body text, long lines | Butterick body size and measure; WCAG contrast |
| "Simplify it" | Wants less noise, not less content | Nielsen progressive disclosure; Refactoring UI de-emphasise. Fold or quiet things; propose deleting owner-requested content only by naming it and asking |

## How to work

1. **Diagnose** with the table above. Name the principle being broken and point to where on the page.
2. **Propose 2–3 options**, each change tagged with its principle, with trade-offs and a recommendation.
3. **Show, don't describe.** Build a throwaway mockup (e.g. `_mockups/`, uncommitted), serve it with `python3 -m http.server`, and share screenshots.
4. **Verify visually** with headless Chrome at desktop width. For phone width, wrap the page in a 390px iframe, because headless Chrome won't open a window that narrow.
   ```bash
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars \
     --virtual-time-budget=5000 --window-size=1440,2200 --screenshot=OUT.png http://localhost:8765/PAGE.html
   ```
5. **Audit the type system** before handing over:
   ```bash
   python3 .claude/skills/personal-web-design/scripts/audit_type.py PAGE.html [extra.css] [--scale 12,13,15,17,22,36]
   ```
   It counts font sizes and families, flags sizes under 12px, sizes off the declared scale or 1px or less apart, and colour tokens under 4.5:1 against the background.
6. **When the owner's feedback overrides a principle, record it.** Note the decision and the reason in the project's design notes, so it isn't relitigated.

## Red flags: stop and re-check

- A proposal with no principle named.
- "Simplifying" by deleting content the owner asked for, rather than folding or de-emphasising it.
- Removing the page's signature element to reduce clutter.
- Adding a one-off size, grey or colour "just here".
- Light grey small text, or an accent colour used for text.
- Underlining for emphasis; monospace for sentences.
- Picking a decorative font without testing its legibility on real text.
