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
// title       : str   — Main title.
// subtitle    : str   — Optional subtitle (pass "" to omit).
// author      : str   — Author name(s).
// date        : str   — Publication date or year.
// abstract    : content — Abstract body (use [ ] content block).
// show-toc    : bool  — Whether to include a table of contents. Default: true.
// margin      : length — Page margin. Default: 2.5cm.
// body-font   : str   — Body typeface. Default: "New Computer Modern".
// code-font   : str   — Monospace typeface. Default: "New Computer Modern Mono".
// font-size   : length — Base font size. Default: 11pt.
// line-spacing: length — Line spacing. Default: 1.4em.


// ---------------------------------------------------------------------------
// Margin-note helper (used for CITATION NEEDED annotations)
// ---------------------------------------------------------------------------

#let margin-note(content) = {
  place(
    right,
    dx: 15mm,
    box(
      width: 35mm,
      fill: luma(235),
      stroke: (left: 2pt + rgb("#cc6600")),
      inset: (left: 4pt, right: 4pt, top: 3pt, bottom: 3pt),
      text(size: 7pt, fill: rgb("#993300"), content),
    ),
  )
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
  margin: 2.5cm,
  body-font: "New Computer Modern",
  code-font: "DejaVu Sans Mono",
  font-size: 11pt,
  line-spacing: 1.4em,
  body,
) = {

  // ------------------------------------------------------------------
  // Page geometry
  // ------------------------------------------------------------------
  set page(
    paper: "a4",
    margin: (
      top: margin,
      bottom: margin,
      inside: margin,
      outside: margin + 40mm,   // wider outside for margin notes
    ),
    numbering: "1",
    number-align: center,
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
  // Headings
  // ------------------------------------------------------------------
  set heading(numbering: "1.1")

  show heading.where(level: 1): it => {
    v(2em, weak: true)
    block(
      width: 100%,
      below: 0.6em,
      above: 1.8em,
      {
        set text(size: 16pt, weight: "bold")
        it
      },
    )
  }

  show heading.where(level: 2): it => {
    v(1.4em, weak: true)
    block(
      width: 100%,
      below: 0.4em,
      above: 1.2em,
      {
        set text(size: 13pt, weight: "bold")
        it
      },
    )
  }

  show heading.where(level: 3): it => {
    v(1em, weak: true)
    block(
      below: 0.3em,
      above: 1em,
      {
        set text(size: 11.5pt, weight: "bold")
        it
      },
    )
  }

  show heading.where(level: 4): it => {
    v(0.8em, weak: true)
    block(
      below: 0.2em,
      above: 0.8em,
      {
        set text(size: 11pt, weight: "bold", style: "italic")
        it
      },
    )
  }

  // ------------------------------------------------------------------
  // Math
  // ------------------------------------------------------------------
  set math.equation(numbering: none)

  // ------------------------------------------------------------------
  // Code / raw blocks
  // ------------------------------------------------------------------
  show raw.where(block: true): it => {
    block(
      width: 100%,
      fill: luma(245),
      stroke: (left: 2pt + luma(180)),
      inset: (x: 10pt, y: 8pt),
      radius: 3pt,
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
  // Tables
  // ------------------------------------------------------------------
  set table(
    stroke: (x, y) => {
      if y == 0 { (bottom: 1pt + black) }
      else { none }
    },
    inset: (x: 8pt, y: 5pt),
  )

  show table: it => {
    set text(size: 9.5pt)
    align(center, it)
  }

  // ------------------------------------------------------------------
  // Quotes
  // ------------------------------------------------------------------
  show quote: it => {
    pad(
      left: 2em,
      right: 1em,
      {
        set text(style: "italic")
        it
      },
    )
  }

  // ------------------------------------------------------------------
  // Links
  // ------------------------------------------------------------------
  show link: it => {
    set text(fill: rgb("#0057a8"))
    underline(it)
  }

  // ------------------------------------------------------------------
  // Title block
  // ------------------------------------------------------------------
  align(center)[
    #v(1.5cm)
    #text(size: 22pt, weight: "bold", title)
    #if subtitle != "" {
      v(0.4em)
      text(size: 15pt, style: "italic", fill: luma(80), subtitle)
    }
    #v(0.8em)
    #text(size: 12pt, author)
    #if date != "" {
      v(0.2em)
      text(size: 10pt, fill: luma(100), date)
    }
    #v(1.5cm)
  ]

  // ------------------------------------------------------------------
  // Abstract
  // ------------------------------------------------------------------
  block(
    width: 85%,
    inset: (x: 0pt, y: 12pt),
    {
      align(center)[
        #text(size: 10pt, weight: "bold")[Abstract]
      ]
      v(0.4em)
      set text(size: 10pt)
      set par(first-line-indent: 0em)
      abstract
    },
  )

  v(1cm)
  line(length: 100%, stroke: 0.5pt + luma(160))
  v(0.5cm)

  // ------------------------------------------------------------------
  // Table of contents
  // ------------------------------------------------------------------
  if show-toc {
    show outline.entry.where(level: 1): it => {
      v(0.5em, weak: true)
      strong(it)
    }

    outline(
      title: [Table of Contents],
      depth: 3,
      indent: 1.5em,
    )

    v(0.5cm)
    line(length: 100%, stroke: 0.5pt + luma(160))
    v(0.5cm)
  }

  // ------------------------------------------------------------------
  // Body
  // ------------------------------------------------------------------
  body
}
