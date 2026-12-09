# Design decisions for this site

These are the owner's case-by-case decisions. The general principles behind them live in `.claude/skills/personal-web-design/SKILL.md`. Where a decision overrides a principle, the reason is given.

## Direction
- **Desktop of macOS-style floating windows on a dotted paper desk** (mockup `_mockups/b.html`). The window metaphor is the site's signature element (von Restorff); never remove it.
- **Windows do not overlap.** Overlapping felt crowded (Williams, proximity).
- **Rejected:**
  - "quiet terminal" without window chrome: too dense, with no visual cue
  - man-page layout
  - editorial left-rail layout
  - everything in monospace
  - blinking elements
  - many accent colours

## Windows
- **Terminal:**
  - name, role, `[cv] [scholar] [linkedin]` links, obfuscated email, then `$ whoami` bio
  - headshot about 170px; hovering swaps it to the me-with-cat photo
  - a foldable `# how to pronounce my name?` section: `Dingqi = "ding-chee"`, then "In Chinese, my name is 张定绮 (Zhāng Dìngqǐ):" and a three-row table (张 family name; 定 a grounded, meditative stillness; 绮 originally fine silk, adding a sense of quiet grace)
  - the owner prefers the table to a prose paragraph
- **Player:**
  - title bar always reads "highlights of current research"
  - buttons switch between the current papers' clips
- **Finder `~/research`:**
  - thumbnail tiles grouped by research theme
  - bold tile names
  - clicking a tile opens details beside the grid
- **Sticky note (hiring):**
  - lists the four topics
  - font is Chalkboard SE; the owner found Caveat illegible (overrides Bringhurst's "same face everywhere")
- **Photos — personal:**
  - a caption (hobby + place) under each photo
  - a line "I'm also raising a cat named 面条 ("meeteow")…"; hovering or focusing the phrase pops up the cat photo

## Tokens
- **Colours:**
  - paper `#f7f5ef`, desk `#e7e3da`, ink `#2b2a27`, muted `#686357`
  - accent `#c8731b`, for markers only
  - links `#1f6bb8`
- **Type scale:** 12 / 13 / 15 / 17 / 22 / 36 px; 16 and 30 only on phones.
- **Fonts:**
  - serif (Charter, plus a Song-style CJK font) for sentences
  - monospace for labels
  - handwriting on the sticky note only
- **Audit:** `python3 .claude/skills/personal-web-design/scripts/audit_type.py _mockups/b.html --scale 12,13,15,16,17,22,30,36`

## Built into index.html (2026-12-08)
- **Bio:** the short version (lead sentence + one smaller paragraph).
- **Paper details panel:** no abstract or bibtex toggles; title, authors, venue, blurb and links only.
- **Tennie side project:** the old `~/projects` section is now a `04/ side projects` group in the Finder.
- **Phones keep the desk feel (2026-12-08):** windows stack in one column but alternate left/right insets (term right, player left, sticky tucked right and tilted 2.2° as on desktop, finder right, photos left), so the page reads as scattered windows, not a list. In the Finder, thumbnail tiles and the side panel give way to one-line text rows (`NAME … venue +`, like the old index); tapping a row opens its clip, title, authors, blurb and links inline (Krug: people scan; Nielsen: progressive disclosure). Clips play only while open and on screen. Diagrams are shown uncropped.
