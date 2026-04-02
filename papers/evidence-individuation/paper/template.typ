// template.typ — Reusable academic paper template for philosophy papers.
//
// Usage:
//   #import "template.typ": *
//   #show: paper-template.with(
//     title: "My Paper",
//     subtitle: "An Optional Subtitle",
//     author: "Author Name",
//     date: "2026",
//     abstract: [Abstract text here...],
//     show-toc: true,
//   )
//
// Parameters
// ----------
// title          : str     — Main title.
// subtitle       : str     — Optional subtitle (pass "" to omit).
// author         : str     — Author name(s).
// date           : str     — Publication date or year.
// abstract       : content — Abstract body (use [ ] content block).
// show-toc       : bool    — Include a table of contents. Default: true.
// toc-depth      : int     — Depth of the table of contents. Default: 3.
// number-headings: bool    — Auto-number headings. Default: false.
// margin-x       : length  — Left/right margin (symmetric). Default: 25mm.
// margin-top     : length  — Top margin. Default: 30mm.
// margin-bot     : length  — Bottom margin. Default: 30mm.
// body-font      : str     — Body typeface. Default: "New Computer Modern".
// code-font      : str     — Monospace typeface. Default: "DejaVu Sans Mono".
// font-size      : length  — Base font size. Default: 11pt.
// line-spacing   : relative — Line spacing. Default: 1.4em.


// ---------------------------------------------------------------------------
// CITATION NEEDED marker — inline annotation
// ---------------------------------------------------------------------------
// Rendered as a small inline orange tag. Visible during drafting,
// does not require wide margins.

#let margin-note(content) = {
  h(2pt)
  box(
    fill: rgb("#fff3e0"),
    stroke: 0.5pt + rgb("#e0a050"),
    inset: (x: 3pt, y: 1.5pt),
    radius: 2pt,
    baseline: 20%,
    {
      set text(size: 6.5pt, weight: "bold", fill: rgb("#b35900"))
      [CITE: ]
      content
    },
  )
  h(2pt)
}


// ---------------------------------------------------------------------------
// Paper template
// ---------------------------------------------------------------------------

#let paper-template(
  title: "Untitled Paper",
  subtitle: "",
  author: "Anonymous",
  date: "",
  abstract: [],
  show-toc: true,
  toc-depth: 3,
  number-headings: false,
  margin-x: 25mm,
  margin-top: 30mm,
  margin-bot: 30mm,
  body-font: "New Computer Modern",
  code-font: "DejaVu Sans Mono",
  font-size: 11pt,
  line-spacing: 1.4em,
  body,
) = {

  // ------------------------------------------------------------------
  // Page geometry — A4, symmetric margins, page numbers in footer
  // ------------------------------------------------------------------
  set page(
    paper: "a4",
    margin: (
      top: margin-top,
      bottom: margin-bot,
      left: margin-x,
      right: margin-x,
    ),
    numbering: "1",
    number-align: center,
    footer: context {
      let num = counter(page).display("1")
      block(
        width: 100%,
        above: 8pt,
        {
          line(length: 100%, stroke: 0.4pt + luma(180))
          v(4pt)
          align(center, text(size: 9pt, fill: luma(100), num))
        },
      )
    },
  )

  // ------------------------------------------------------------------
  // Typography
  // ------------------------------------------------------------------
  set text(
    font: body-font,
    size: font-size,
    lang: "en",
  )

  set par(
    justify: true,
    leading: line-spacing - 1em,
    spacing: line-spacing,
    first-line-indent: 1.5em,
  )

  // ------------------------------------------------------------------
  // Headings — functional hierarchy, optionally numbered
  // ------------------------------------------------------------------
  if number-headings {
    set heading(numbering: "1.1")
  }

  show heading.where(level: 1): it => {
    set par(first-line-indent: 0em)
    pagebreak(weak: true)
    v(0.5em, weak: true)
    block(
      width: 100%,
      below: 0.8em,
      above: 1.8em,
      {
        set text(size: 16pt, weight: "bold")
        it
      },
    )
  }

  show heading.where(level: 2): it => {
    set par(first-line-indent: 0em)
    v(1.6em, weak: true)
    block(
      width: 100%,
      below: 0.6em,
      above: 1.6em,
      {
        set text(size: 13pt, weight: "bold")
        it
      },
    )
  }

  show heading.where(level: 3): it => {
    set par(first-line-indent: 0em)
    v(1.2em, weak: true)
    block(
      below: 0.5em,
      above: 1.2em,
      {
        set text(size: 11.5pt, weight: "bold")
        it
      },
    )
  }

  show heading.where(level: 4): it => {
    set par(first-line-indent: 0em)
    v(0.8em, weak: true)
    block(
      below: 0.3em,
      above: 0.8em,
      {
        set text(size: 11pt, weight: "bold", style: "italic")
        it
      },
    )
  }

  // ------------------------------------------------------------------
  // Math — display equations with breathing room
  // ------------------------------------------------------------------
  set math.equation(numbering: none)

  show math.equation.where(block: true): it => {
    v(0.3em, weak: true)
    it
    v(0.3em, weak: true)
  }

  // ------------------------------------------------------------------
  // Code / raw blocks
  // ------------------------------------------------------------------
  show raw.where(block: true): it => {
    block(
      width: 100%,
      fill: luma(248),
      stroke: (left: 2pt + luma(180)),
      inset: (x: 10pt, y: 8pt),
      radius: 2pt,
      {
        set text(font: code-font, size: 9pt)
        it
      },
    )
  }

  show raw.where(block: false): it => {
    box(
      fill: luma(245),
      inset: (x: 3pt, y: 1pt),
      radius: 2pt,
      {
        set text(font: code-font, size: 9.5pt)
        it
      },
    )
  }

  // ------------------------------------------------------------------
  // Tables — academic style: top rule, header separator, bottom rule
  // ------------------------------------------------------------------
  // Use the stroke callback to draw: thick top rule, thin header
  // separator after row 0, thick bottom rule, no vertical rules.
  set table(
    inset: (x: 8pt, y: 6pt),
    stroke: (x, y) => {
      let result = (:)
      if y == 0 {
        // Top rule above header
        result.insert("top", 1.2pt + black)
        // Thin separator below header
        result.insert("bottom", 0.6pt + black)
      }
      result
    },
  )

  show table: it => {
    set text(size: 9.5pt)
    align(center,
      block(
        above: 1em,
        below: 1em,
        {
          it
          // Bottom rule after last row
          v(-1pt)
          line(length: 100%, stroke: 1.2pt + black)
        },
      ),
    )
  }

  // Bold header cells
  show table.cell.where(y: 0): it => {
    set text(weight: "bold", size: 9.5pt)
    it
  }

  // ------------------------------------------------------------------
  // Block quotes — indented with subtle left border, smaller font
  // ------------------------------------------------------------------
  show quote: it => {
    v(0.3em)
    block(
      width: 100%,
      inset: (left: 1.5em, right: 1em, top: 0.5em, bottom: 0.5em),
      stroke: (left: 2.5pt + luma(180)),
      {
        set text(size: 10pt)
        set par(first-line-indent: 0em)
        it
      },
    )
    v(0.3em)
  }

  // ------------------------------------------------------------------
  // Links — subtle blue, underlined
  // ------------------------------------------------------------------
  show link: it => {
    set text(fill: rgb("#1a5276"))
    underline(it)
  }

  // ------------------------------------------------------------------
  // Footnotes — slightly smaller
  // ------------------------------------------------------------------
  show footnote.entry: it => {
    set text(size: 9pt)
    it
  }

  // ------------------------------------------------------------------
  // Title block
  // ------------------------------------------------------------------
  {
    set par(first-line-indent: 0em)
    align(center)[
      #v(1cm)
      #text(size: 20pt, weight: "bold", title)
      #if subtitle != "" {
        v(0.3em)
        text(size: 13pt, style: "italic", fill: luma(60), subtitle)
      }
      #v(0.6em)
      #text(size: 11pt, author)
      #if date != "" {
        v(0.15em)
        text(size: 10pt, fill: luma(80), date)
      }
      #v(1cm)
    ]
  }

  // ------------------------------------------------------------------
  // Abstract
  // ------------------------------------------------------------------
  {
    set par(first-line-indent: 0em)
    align(center,
      block(
        width: 85%,
        inset: (x: 0pt, y: 10pt),
        {
          align(center)[
            #text(size: 10pt, weight: "bold", tracking: 0.5pt)[ABSTRACT]
          ]
          v(0.4em)
          set text(size: 10pt)
          set par(justify: true, first-line-indent: 0em)
          abstract
        },
      ),
    )
  }

  v(0.6cm)
  line(length: 100%, stroke: 0.4pt + luma(160))
  v(0.4cm)

  // ------------------------------------------------------------------
  // Table of contents
  // ------------------------------------------------------------------
  if show-toc {
    {
      set par(first-line-indent: 0em)

      show outline.entry.where(level: 1): it => {
        v(0.4em, weak: true)
        strong(it)
      }

      outline(
        title: [Contents],
        depth: toc-depth,
        indent: 1.5em,
      )
    }

    v(0.4cm)
    line(length: 100%, stroke: 0.4pt + luma(160))
    v(0.4cm)
  }

  // ------------------------------------------------------------------
  // Body
  // ------------------------------------------------------------------
  body
}
