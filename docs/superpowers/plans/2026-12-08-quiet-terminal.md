# Quiet Terminal Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Restyle the homepage per the quiet-terminal spec without touching the research index structure or JS.

**Architecture:** Static `index.html` + `stylesheet.css`. HTML edits: header, hiring `<details>`, whoami heading, contact removal. Everything else in CSS.

**Tech Stack:** Plain HTML/CSS, system fonts.

**Spec:** `docs/superpowers/specs/2026-12-08-quiet-terminal-design.md`

## Global Constraints
- Prose font: `Charter, "Bitstream Charter", "Iowan Old Style", Georgia, serif`, 17px / 1.6, ~68ch.
- Accent `#c8731b`, links `#1f6bb8`. No green. No box-shadow, no hover transform, no blink anywhere.
- No webfonts, no build step. Research index markup and JS untouched.

## Review Focus
- Phone width (≤640px): header links wrap under name, hiring line wraps cleanly.
- Hiring `<details>` must work without JS and be keyboard-operable.
- Removed `.titlebar`/`.term` chrome must not break the sticky preview (`overflow: clip` no longer needed).
- Abstract/bibtex toggles still show their content styled (serif abstract, mono bibtex).
- Safari: video posters still show (no regressions from earlier fix).

---

### Task 1: HTML structure
**Files:** Modify `index.html` (lines 17–92)
- [ ] Delete `.titlebar` and `.login`.
- [ ] Replace `.banner` with `<header class="hd">`: `h1.name`, `.hd-links` ([cv] [scholar] [linkedin]), `.hd-line` lines per spec, email line.
- [ ] Replace `aside.notice` with `<details class="hiring"><summary>…</summary>…topics joined by " · "</details>`.
- [ ] `whoami` heading → `<span class="ps">$</span> whoami`; delete `cat contact.txt` section.
- [ ] Closing prompt keeps `.cursor` (static via CSS).

### Task 2: Stylesheet
**Files:** Modify `stylesheet.css`
- [ ] Tokens: add `--serif`; drop `--green`, `--desk`, `--bar`; body bg `--screen`, no dot-grid.
- [ ] Remove titlebar/dots/banner/notice/.item.hero/.group/.aka/.news dead rules; add `.hd`, `.hiring` rules.
- [ ] Serif for `.out p`, `.blurb`, `.abs i`, `.hiring`; mono for `.cmd`, `.row-head`, `.venue`, `.paper > a`, `pre`, `.authors`.
- [ ] Strip all `box-shadow`, hover `transform`, blink animation; abstracts get 2px left rule.
- [ ] Active row: no fill, 2px accent left border.

### Task 3: Verify and commit
- [ ] `grep -nE 'box-shadow|translateY|animation|--green' stylesheet.css` → no matches.
- [ ] Screenshot at 1280px and 390px in Chrome; check Review Focus items.
- [ ] Commit `index.html stylesheet.css` and the plan (no Co-Authored-By trailer).
