#!/usr/bin/env python3
"""
typ_to_md.py — Convert a typst paper to a single-file markdown document.

Designed for papers using the project's paper-template. Parses the template
preamble for metadata, then converts the typst body back to markdown.

This is the inverse of md_to_typst.py — it handles the subset of typst
syntax actually used in our papers.

Usage
-----
    python shared/tools/typ_to_md.py \\
        --input papers/winner-reversal/paper/winner-reversal.typ \\
        --output papers/winner-reversal/paper/winner-reversal.md
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parent.parent.parent


@dataclass
class Metadata:
    title: str = ""
    subtitle: str = ""
    author: str = ""
    date: str = ""
    abstract: str = ""


# ---------------------------------------------------------------------------
# Preamble parsing
# ---------------------------------------------------------------------------

def parse_preamble(text: str) -> tuple[Metadata, str]:
    """Extract metadata from template preamble and return (metadata, body).

    The preamble is everything from the start through the closing ')' of
    #show: paper-template.with(...).
    """
    meta = Metadata()

    # Find the #show: paper-template.with(...) block
    # It ends with a closing ')' followed by a blank line or content
    m = re.search(
        r"#show:\s*paper-template\.with\((.*?)\)\s*\n",
        text,
        re.DOTALL,
    )
    if not m:
        # No preamble found — return entire text as body
        return meta, text

    preamble = m.group(1)
    body = text[m.end():]

    # Strip the #import line too
    body = body.lstrip("\n")

    # Extract simple string fields
    for field in ("title", "subtitle", "author", "date"):
        fm = re.search(rf'{field}:\s*"((?:[^"\\]|\\.)*)"', preamble)
        if fm:
            setattr(meta, field, fm.group(1).replace('\\"', '"'))

    # Extract abstract (bracket-delimited content block)
    am = re.search(r"abstract:\s*\[(.*?)\]", preamble, re.DOTALL)
    if am:
        abstract = am.group(1).strip()
        # Clean up typst formatting in abstract
        abstract = _convert_body(abstract)
        meta.abstract = abstract

    return meta, body


# ---------------------------------------------------------------------------
# Typst math → LaTeX math
# ---------------------------------------------------------------------------

def _typst_math_to_latex(expr: str) -> str:
    """Convert typst math expression back to LaTeX.

    Uses re.sub for all replacements so that backslash escaping is consistent
    (re.sub interprets \\\\ as a literal backslash in the replacement).
    """
    s = expr

    # Structural: cal(X) → \mathcal{X}
    s = re.sub(r"cal\(([^)]+)\)", r"\\mathcal{\1}", s)

    # Structural: "text" in math → \text{text}
    s = re.sub(r'"([^"]+)"', r"\\text{\1}", s)

    # epsilon.alt → \varepsilon, phi.alt → \varphi (before subscript conversion)
    s = re.sub(r"\bepsilon\.alt\b", r"\\varepsilon", s)
    s = re.sub(r"\bphi\.alt\b", r"\\varphi", s)

    # Subscript/superscript parens: x_(abc) → x_{abc}, x^(abc) → x^{abc}
    for _ in range(5):
        s = re.sub(r"_\(([^()]*)\)", r"_{\1}", s)
        s = re.sub(r"\^\(([^()]*)\)", r"^{\1}", s)

    # (num)/(den) → \frac{num}{den}
    for _ in range(5):
        s = re.sub(
            r"\(([^()]*)\)/\(([^()]*)\)",
            r"\\frac{\1}{\2}",
            s,
        )

    # Typst symbols → LaTeX commands (all via re.sub for correct escaping)
    # In re.sub replacement strings, \\\\ → \\, \\ → \. We want single \.
    substitutions = [
        # Relations — use word boundaries or surrounding spaces
        (r" approx ",    r" \\approx "),
        (r" equiv ",     r" \\equiv "),
        (r" <= ",        r" \\leq "),
        (r" >= ",        r" \\geq "),
        (r" << ",        r" \\ll "),
        (r" >> ",        r" \\gg "),
        (r" in\.not ",   r" \\notin "),
        (r" in ",        r" \\in "),
        (r" subset ",    r" \\subset "),
        (r" without ",   r" \\setminus "),
        (r" union ",     r" \\cup "),
        (r" sect ",      r" \\cap "),
        # Logic
        (r" or ",        r" \\lor "),
        (r" and ",       r" \\land "),
        (r" not ",       r" \\neg "),
        (r" forall ",    r" \\forall "),
        (r" exists ",    r" \\exists "),
        # Operators
        (r" dot ",       r" \\cdot "),
        (r" times ",     r" \\times "),
        (r" plus\.minus ", r" \\pm "),
        (r" sum ",       r" \\sum "),
        (r" product ",   r" \\prod "),
        (r" integral ",  r" \\int "),
        (r" min ",       r" \\min "),
        (r" max ",       r" \\max "),
        (r" log ",       r" \\log "),
        (r" ln ",        r" \\ln "),
        (r" exp ",       r" \\exp "),
        (r" inf ",       r" \\inf "),
        (r" sup ",       r" \\sup "),
        # Arrows
        (r" -> ",        r" \\to "),
        (r" <- ",        r" \\leftarrow "),
        (r" => ",        r" \\Rightarrow "),
        (r" <==> ",      r" \\iff "),
        # Misc symbols (with word boundaries, skip if already backslash-prefixed)
        (r"(?<!\\)\boo\b",         r"\\infty"),
        (r"(?<!\\)\bdiff\b",       r"\\partial"),
        (r"(?<!\\)\bnabla\b",      r"\\nabla"),
        (r"(?<!\\)\bemptyset\b",   r"\\emptyset"),
        (r"(?<!\\)\bdots\.c\b",    r"\\cdots"),
        (r"(?<!\\)\bdots\.v\b",    r"\\vdots"),
        (r"(?<!\\)\bsquare\b",     r"\\square"),
        (r"(?<!\\)\bquad\b",       r"\\quad"),
        (r"(?<!\\)\bwide\b",       r"\\qquad"),
        (r"(?<!\\)\bneq\b",        r"\\neq"),
    ]

    for pattern, replacement in substitutions:
        s = re.sub(pattern, replacement, s)

    # Greek letters — typst uses bare names, LaTeX uses \name
    greek = [
        "alpha", "beta", "gamma", "delta", "epsilon", "zeta", "eta",
        "theta", "iota", "kappa", "lambda", "mu", "nu", "xi", "pi",
        "rho", "sigma", "tau", "upsilon", "phi", "chi", "psi", "omega",
        "Gamma", "Delta", "Theta", "Lambda", "Xi", "Pi", "Sigma",
        "Phi", "Psi", "Omega",
    ]

    for g in greek:
        # Only replace whole words not already preceded by backslash
        s = re.sub(rf"(?<!\\)\b{g}\b", rf"\\{g}", s)

    # Pipe as \mid: double-spaced | → \mid
    s = re.sub(r"  \|  ", r" \\mid ", s)

    return s


# ---------------------------------------------------------------------------
# Math extraction / restoration (placeholder approach)
# ---------------------------------------------------------------------------

_MATH_PLACEHOLDER = "\x00XMATH{}\x00"


def _extract_math(text: str) -> tuple[str, list[str]]:
    """Replace all typst math regions with placeholders, return (text, regions).

    Typst display math: $ content $ (space after opening $, space before closing $)
    which may span multiple lines.
    Typst inline math: $content$ (no spaces).
    """
    regions: list[str] = []

    # Display math first: $ (space) ... (space) $ — may span lines.
    # In typst, display math starts with "$ " at the start of a line.
    def _replace_display(m: re.Match) -> str:
        inner = m.group(1).strip()
        latex = _typst_math_to_latex(inner)
        idx = len(regions)
        regions.append(f"$${latex}$$")
        return _MATH_PLACEHOLDER.format(idx)

    text = re.sub(r"^\$ (.*?) \$\s*$", _replace_display, text,
                  flags=re.MULTILINE | re.DOTALL)

    # Some display math blocks span multiple lines and end with $ on its own line
    # or on the last content line. Handle multi-line: $ at line start ... $ at line end
    # with content in between that doesn't contain $$ or unmatched $.
    # Use a more robust approach: find "$ " at line start, then find matching " $"
    def _replace_multiline_display(m: re.Match) -> str:
        inner = m.group(1).strip()
        latex = _typst_math_to_latex(inner)
        idx = len(regions)
        regions.append(f"$${latex}$$")
        return _MATH_PLACEHOLDER.format(idx)

    text = re.sub(r"^\$ ((?:.*\n)*?.*?) \$\s*$", _replace_multiline_display, text,
                  flags=re.MULTILINE)

    # Inline math: $...$  (no space after opening $)
    def _replace_inline(m: re.Match) -> str:
        inner = m.group(1)
        latex = _typst_math_to_latex(inner)
        idx = len(regions)
        regions.append(f"${latex}$")
        return _MATH_PLACEHOLDER.format(idx)

    text = re.sub(r"\$([^$\n]+?)\$", _replace_inline, text)

    return text, regions


def _restore_math(text: str, regions: list[str]) -> str:
    """Replace math placeholders with their converted content."""
    for i, region in enumerate(regions):
        text = text.replace(_MATH_PLACEHOLDER.format(i), region)
    return text


# ---------------------------------------------------------------------------
# Body conversion rules (applied to text with math placeholders)
# ---------------------------------------------------------------------------

def _convert_headings(text: str) -> str:
    """Convert typst = headings to markdown # headings."""
    lines = text.splitlines(keepends=True)
    result = []
    for line in lines:
        m = re.match(r"^(={1,6})\s+(.*)", line)
        if m:
            level = len(m.group(1))
            content = m.group(2).rstrip()
            hashes = "#" * level
            result.append(f"{hashes} {content}\n")
        else:
            result.append(line)
    return "".join(result)


_LINK_PLACEHOLDER = "\x00XLINK{}\x00"


def _convert_bold_italic(text: str) -> str:
    """Convert typst *bold* to **bold** and _italic_ to *italic*.

    Protects markdown links/images from italic conversion by replacing
    them with placeholders first.
    """
    # Extract markdown links/images to protect their paths from italic
    links: list[str] = []
    link_pat = re.compile(r"!?\[[^\]]*\]\([^)]+\)")

    def _save_link(m: re.Match) -> str:
        idx = len(links)
        links.append(m.group(0))
        return _LINK_PLACEHOLDER.format(idx)

    text = link_pat.sub(_save_link, text)

    # Bold: *...* → **...**
    text = re.sub(r"(?<!\*)\*(?!\*)((?:[^\n*])+?)(?<!\*)\*(?!\*)", r"**\1**", text)
    # Italic: _..._ → *...*
    text = re.sub(r"(?<!_)_(?!_)((?:[^\n_])+?)(?<!_)_(?!_)", r"*\1*", text)

    # Restore links
    for i, link in enumerate(links):
        text = text.replace(_LINK_PLACEHOLDER.format(i), link)

    return text


def _convert_horizontal_rules(text: str) -> str:
    """Convert #line(length: 100%) to ---."""
    return re.sub(r"^#line\(length:\s*100%\)\s*$", "---", text, flags=re.MULTILINE)


def _convert_numbered_lists(text: str) -> str:
    """Convert typst + item to markdown numbered lists."""
    lines = text.splitlines(keepends=True)
    result = []
    counter = 0
    in_list = False
    for line in lines:
        m = re.match(r"^(\s*)\+ (.*)", line)
        if m:
            if not in_list:
                counter = 1
                in_list = True
            else:
                counter += 1
            indent = m.group(1)
            content = m.group(2)
            result.append(f"{indent}{counter}. {content}\n")
        else:
            if line.strip() == "":
                in_list = False
                counter = 0
            result.append(line)
    return "".join(result)


def _convert_tables(text: str) -> str:
    """Convert typst #table(...) to markdown tables."""
    pattern = re.compile(r"#table\((.*?)\)\n", re.DOTALL)

    def replace(m: re.Match) -> str:
        inner = m.group(1).strip()

        # Extract columns count
        cols_m = re.search(r"columns:\s*(\d+)", inner)
        ncols = int(cols_m.group(1)) if cols_m else 3

        # Extract cells: [content]
        cells = re.findall(r"\[([^\]]*)\]", inner)

        if not cells:
            return m.group(0)

        # Build rows
        rows = []
        for i in range(0, len(cells), ncols):
            row = cells[i:i + ncols]
            while len(row) < ncols:
                row.append("")
            rows.append(row)

        if not rows:
            return m.group(0)

        # Format as markdown table
        lines = []
        lines.append("| " + " | ".join(rows[0]) + " |")
        lines.append("| " + " | ".join(["---"] * ncols) + " |")
        for row in rows[1:]:
            lines.append("| " + " | ".join(row) + " |")
        lines.append("")

        return "\n".join(lines) + "\n"

    return pattern.sub(replace, text)


def _convert_figures(text: str) -> str:
    """Convert #figure(image(...), caption: [...]) to ![caption](path)."""
    pattern = re.compile(
        r'#figure\(\s*image\("([^"]+)"(?:,\s*width:\s*\d+%)?\),\s*caption:\s*\[([^\]]*)\],?\s*\)',
        re.DOTALL,
    )

    def replace(m: re.Match) -> str:
        path = m.group(1)
        caption = m.group(2).strip()
        return f"![{caption}]({path})"

    return pattern.sub(replace, text)


def _convert_links(text: str) -> str:
    """Convert #link("url")[text] to [text](url)."""
    return re.sub(
        r'#link\("([^"]+)"\)\[([^\]]+)\]',
        r"[\2](\1)",
        text,
    )


def _convert_quotes(text: str) -> str:
    """Convert #quote[...] to > blockquote."""
    def replace(m: re.Match) -> str:
        inner = m.group(1).strip()
        lines = inner.splitlines()
        return "\n".join(f"> {l}" for l in lines)

    return re.sub(r"#quote\[(.*?)\]", replace, text, flags=re.DOTALL)


def _convert_body(text: str) -> str:
    """Apply all conversion rules to the body text.

    Strategy: extract math into placeholders first so that heading/bold/italic
    rules cannot corrupt math content. Then convert text, then restore math.
    """
    # Step 1: structural typst elements that don't interact with math
    text = _convert_horizontal_rules(text)

    # Step 2: extract math into placeholders
    text, math_regions = _extract_math(text)

    # Step 3: convert text elements (safe because math is placeholdered)
    text = _convert_headings(text)
    text = _convert_tables(text)
    text = _convert_figures(text)
    text = _convert_links(text)
    text = _convert_quotes(text)
    text = _convert_numbered_lists(text)
    text = _convert_bold_italic(text)

    # Clean up typst comments
    text = re.sub(r"^//\s*(.*)", r"<!-- \1 -->", text, flags=re.MULTILINE)

    # Remove any remaining #margin-note[...]
    text = re.sub(r"#margin-note\[([^\]]*)\]", r"<!-- \1 -->", text)

    # Step 4: restore math
    text = _restore_math(text, math_regions)

    return text


# ---------------------------------------------------------------------------
# Main assembly
# ---------------------------------------------------------------------------

def convert(input_path: str, output_path: str) -> None:
    """Convert a typst file to markdown."""
    text = Path(input_path).read_text(encoding="utf-8")

    meta, body = parse_preamble(text)
    body = _convert_body(body)

    # Build title block
    lines = []
    if meta.title:
        lines.append(f"# {meta.title}")
    if meta.subtitle:
        lines.append(f"### {meta.subtitle}")
    if meta.author or meta.date:
        parts = []
        if meta.author:
            parts.append(meta.author)
        if meta.date:
            parts.append(meta.date)
        lines.append("")
        lines.append(" | ".join(parts))
    if lines:
        lines.append("")
        lines.append("---")

    if meta.abstract:
        lines.append("")
        lines.append("## Abstract")
        lines.append("")
        lines.append(meta.abstract)

    title_block = "\n".join(lines)

    if title_block:
        output = title_block + "\n\n" + body.lstrip("\n")
    else:
        output = body

    out_path = Path(output_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(output.rstrip() + "\n", encoding="utf-8")
    print(f"Written: {output_path}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Convert a typst paper to a single-file markdown document.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    p.add_argument(
        "--input", "-i",
        required=True,
        metavar="FILE",
        help="Input typst file.",
    )
    p.add_argument(
        "--output", "-o",
        required=True,
        metavar="FILE",
        help="Output markdown file.",
    )
    args = p.parse_args(argv)

    if not Path(args.input).exists():
        print(f"Error: input file not found: {args.input}", file=sys.stderr)
        return 1

    convert(args.input, args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
