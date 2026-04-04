# Project Website Design Spec

## Overview

A static website for the bayesian-inconsistencies research project, hosted on GitHub Pages at `clankercode.github.io/bayesianism`. The site serves as a narrative hub framing a skeptical investigation of Bayesian epistemology, with a paper catalog, blog, and project information.

**Audience:** Academic philosophers, rationalist community members, and general intellectual readers. Accessible but rigorous.

**Tech stack:** Zola (Rust-based static site generator), deployed via GitHub Actions on push to master.

---

## Visual Identity

### Aesthetic: Typographic Manifesto

The site reads like a formal indictment — classical authority with subversive edge.

### Typography

| Role | Font | Source | Usage |
|------|------|--------|-------|
| Headlines | Cinzel (400, 600, 700, 900) | Google Fonts | Page titles, paper names, section headers. Roman inscription heritage, natural uppercase. |
| Body | New Computer Modern | Self-hosted via jsDelivr CDN (`bitmaks/cm-web-fonts`) | Body text, abstracts, narrative content. Matches the typst PDF output. SIL OFL 1.1. |
| Accent/UI | Victor Mono (300-600, italic) | Google Fonts | Navigation, labels, status badges, code, metadata. Slender with literary cursive italics. |

### Color Palette

| Token | Hex | Usage |
|-------|-----|-------|
| `--copper` | `#c47a52` | Primary accent — links, highlights, active states |
| `--copper-light` | `#e09570` | Hover states |
| `--copper-bright` | `#e8a882` | Emphasis text |
| `--copper-dim` | `#8a5538` | Muted accents, borders |
| `--bg` | `#08080a` | Page background |
| `--text` | `#e8e4de` | Primary text |
| `--text-mid` | `#aaa69e` | Secondary text |
| `--text-dim` | `#706c66` | Tertiary text, inactive nav |
| `--border` | `#1e1c1a` | Dividers, card borders |

Subtle radial copper glow behind hero section.

---

## Site Structure

### Navigation

```
BAYESIANISM (logo, left)          THESIS  EVIDENCE  POSTERIOR  ABOUT (right)
```

- **Thesis** — Home/landing page. The narrative hub framing the investigation.
- **Evidence** — Paper catalog. All papers listed with status badges.
- **Posterior** — Blog. Posts about findings, methodology, new directions.
- **About** — Project description, authors, Critical Fallibilism context.

Navigation uses Victor Mono, uppercase, letterspaced. Active link in copper.

### URL Structure

```
/                     → Thesis (homepage)
/evidence/            → Paper listing
/evidence/catch-all-collapse/  → Individual paper page
/posterior/            → Blog listing
/posterior/2026-04-04-title/   → Individual blog post
/about/               → About page
```

---

## Page Designs

### Thesis (Homepage)

**Hero section:**
- `P(Bayesianism | [cycling criticism])` equation
- `P` is italic Computer Modern, parens and pipe are upright
- `Bayesianism` in Cinzel
- Criticism text cycles in Victor Mono, copper color
- Criticisms are specific arguments, not paper names:
  - "the catch-all likelihood is irreducibly arbitrary"
  - "misindividuating evidence distorts posteriors by up to 95 percentage points"
  - "no tractable procedure can guarantee coherence, responsiveness, and correct updating"
  - "expanding the hypothesis space can reverse which hypothesis wins"
  - "three independent structural gaps compound to 48 percentage points of indeterminacy"
  - "encoding explanatory commitments into priors conceals them from scrutiny"
  - "the formalism cannot determine what evidence is evidence for"
- Closing `)` smoothly animates horizontally to track the end of each criticism
- Container height fixed to tallest criticism (page below never moves)
- Display time: `max(4s, words * 60 / 150 * 1000)` ms
- `→ update pending` result line below
- Subtle copper radial glow behind hero

**Below hero:**
- "A Systematic Investigation" tagline (Cinzel, letterspaced)
- 1-2 paragraph project description (Computer Modern body)
- Recent papers preview (3-4 entries with titles, one-line descriptions, status badges)

### Evidence (Paper Catalog)

Paper listing page showing all papers with:
- Paper title (Cinzel)
- One-line description (Computer Modern)
- Status badge: `COMPLETE` (copper border) or `DRAFT` (dim border), Victor Mono
- All papers visible regardless of status

### Individual Paper Page

Each paper gets a dedicated page with:
1. **Title** (Cinzel, large)
2. **Status badge** + date + authors
3. **Narrative summary** — 500-1000 word accessible explanation of the paper's argument, written for non-specialists. Stored as markdown content in the Zola page file.
4. **PDF download link** — links to the PDF in `output/` (committed to repo, or served from the built site)
5. **Embedded scrollable preview** — iframe of the typst-generated HTML output, allowing readers to browse the paper without downloading.

### Posterior (Blog)

Standard reverse-chronological blog listing:
- Post title (Cinzel)
- Date + tags (Victor Mono)
- First paragraph preview (Computer Modern)

### Individual Blog Post

Blog posts written as markdown files with TOML frontmatter (Zola default):
```yaml
+++
title = "Post Title"
date = 2026-04-04
[taxonomies]
tags = ["catch-all", "epistemology"]
+++
```

Features:
- KaTeX for math rendering (inline `$...$` and display `$$...$$`)
- Syntax-highlighted code blocks (via Zola's built-in syntect)
- Embeddable images and computational output

### About Page

Sections:
1. **The Project** — What this research programme investigates and why
2. **Authors** — Max Kaye + AI collaborators (Claude Opus 4.6, GPT-5.4)
3. **Critical Fallibilism** — Brief introduction to CF as the alternative epistemological framework motivating the critique, with links to criticalfallibilism.com and curi.us
4. **Citation** — How to cite the papers
5. **Contact/Links** — GitHub repo link

---

## Technical Architecture

### Zola Project Structure

```
site/
├── config.toml              # Zola config
├── content/
│   ├── _index.md             # Thesis (homepage)
│   ├── evidence/
│   │   ├── _index.md         # Paper listing page
│   │   ├── catch-all-collapse.md
│   │   ├── evidence-individuation.md
│   │   ├── computational-incoherence.md
│   │   ├── winner-reversal.md
│   │   ├── compounding-theorem.md
│   │   ├── ibe-smuggling.md
│   │   └── scoping-problem.md
│   ├── posterior/
│   │   ├── _index.md         # Blog listing
│   │   └── (blog posts)
│   └── about/
│       └── _index.md
├── static/
│   ├── papers/               # PDFs and HTML previews
│   │   ├── catch-all-collapse.pdf
│   │   ├── catch-all-collapse.html
│   │   └── ...
│   ├── fonts/                # Self-hosted fonts (if needed as fallback)
│   └── js/
│       ├── hero-cycle.js     # Equation cycling animation
│       └── katex/            # KaTeX for math rendering
├── templates/
│   ├── base.html             # Base layout (nav, footer, fonts, CSS)
│   ├── index.html            # Thesis/homepage template
│   ├── section.html          # Section listing (evidence, posterior)
│   ├── page.html             # Generic page template
│   ├── paper.html            # Paper detail template (extends page)
│   └── macros.html           # Reusable template fragments
├── sass/
│   ├── _variables.scss       # CSS custom properties
│   ├── _base.scss            # Reset, typography, global styles
│   ├── _nav.scss             # Navigation
│   ├── _hero.scss            # Homepage hero + equation animation
│   ├── _papers.scss          # Paper listing + detail styles
│   ├── _blog.scss            # Blog listing + post styles
│   └── main.scss             # Import all partials
└── themes/                   # (empty, required by Zola)
```

### Build & Deployment

**Local development:**
```bash
cd site && zola serve
```

**GitHub Actions workflow** (`.github/workflows/deploy.yml`):
1. Trigger on push to master
2. Install Zola
3. Copy PDFs and HTML files from `output/` to `site/static/papers/`
4. Run `zola build`
5. Deploy to GitHub Pages

**Integration with existing build:**
- The justfile already builds PDFs and HTML to `output/`
- The site copies those artifacts into its static directory at deploy time
- Papers are NOT rebuilt in CI (no typst needed) — only the pre-built output is used

### Paper Content Workflow

When a new paper is created or updated:
1. Write/update paper sections in `papers/<name>/paper/`
2. Run `just paper <name>` to build PDF + HTML
3. Create/update `site/content/evidence/<name>.md` with narrative summary
4. The GitHub Actions workflow copies the latest `output/` artifacts at deploy time

This should also be documented in `papers/CLAUDE.md` so agents creating papers know to update the site.

### Adding to papers/CLAUDE.md

Add a note that when papers are created or reach a new status, the website should be updated:
- Create a content page in `site/content/evidence/<paper-name>.md`
- Write a narrative summary
- Set the status in frontmatter (draft/complete)
- Ensure the PDF and HTML are in `output/`

---

## Content Frontmatter

### Paper pages

```toml
+++
title = "The Catch-All Collapse"
description = "Why Bayesian epistemology cannot handle open-world scientific reasoning"
date = 2026-01-15

[extra]
status = "complete"        # or "draft"
authors = ["Max Kaye", "Claude Opus 4.6 (Anthropic)", "GPT-5.4 (OpenAI)"]
pdf = "catch-all-collapse.pdf"
html_preview = "catch-all-collapse.html"
criticism = "the catch-all likelihood is irreducibly arbitrary"
+++
```

### Blog posts

```toml
+++
title = "Post Title"
date = 2026-04-04
description = "Short description for listings"

[taxonomies]
tags = ["epistemology", "bayesianism"]
+++
```

---

## Constraints & Non-Goals

- **No JavaScript framework** — vanilla JS only, for the hero animation and KaTeX
- **No Node.js in build** — Zola + Sass only. KaTeX loaded from CDN.
- **No paper rebuilding in CI** — PDFs/HTML are pre-built locally and committed to `output/`
- **No comments system** — not needed initially
- **No search** — site is small enough to browse
- **Responsive** — should work on mobile, but desktop is primary target
