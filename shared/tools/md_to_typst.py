#!/usr/bin/env python3
"""
md_to_typst.py — Markdown to Typst converter for academic philosophy papers.

Design principles
-----------------
* Modular: each conversion rule is a standalone function.
* Registry-based: rules live in an ordered list; add new ones by appending.
* Configurable: all paths and options live in DEFAULT_CONFIG; override via CLI.
* Reusable: nothing is baked-in for a specific paper except the default config.

Usage
-----
    python tools/md_to_typst.py                          # use default config
    python tools/md_to_typst.py --help
    python tools/md_to_typst.py \\
        --input paper/00-abstract.md paper/01-setup.md \\
        --output paper/output.typ \\
        --template shared/templates/academic-paper.typ \\
        --title "My Paper" \\
        --author "Author Name" \\
        --date "2026-04-02" \\
        --abstract "Abstract text here."
"""

from __future__ import annotations

import argparse
import glob
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parent.parent.parent


@dataclass
class Config:
    """All runtime options in one place."""
    input_files: list[str] = field(default_factory=list)
    output_path: str = ""
    template_path: str = ""
    title: str = "The Catch-All Collapse"
    subtitle: str = (
        "Why Bayesian Epistemology Cannot Be the Logic of Science"
    )
    author: str = "Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)"
    date: str = "2026"
    abstract: str = ""
    show_toc: bool = True
    numbered_sections: bool = True


DEFAULT_CONFIG = Config(
    input_files=sorted(
        glob.glob(str(REPO_ROOT / "papers" / "catch-all-collapse" / "paper" / "[0-9][0-9]-*.md"))
    ),
    output_path=str(REPO_ROOT / "papers" / "catch-all-collapse" / "paper" / "catch-all-collapse.typ"),
    template_path=str(REPO_ROOT / "shared" / "templates" / "academic-paper.typ"),
    title="The Catch-All Collapse",
    subtitle="Why Bayesian Epistemology Cannot Be the Logic of Science",
    author="Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)",
    date="2026",
    abstract="",
    show_toc=True,
    numbered_sections=True,
)


# ---------------------------------------------------------------------------
# Individual conversion rules
# ---------------------------------------------------------------------------
# Each rule is a function (text: str) -> str.
# Rules are applied in registry order to the full document text.
# IMPORTANT: more-specific rules must come before less-specific ones.


def rule_html_comments_citation_needed(text: str) -> str:
    """Convert <!-- CITATION_NEEDED ... --> to #margin-note[CITATION NEEDED: ...]."""
    pattern = re.compile(
        r"<!--\s*CITATION_NEEDED[:\s]*(.*?)-->",
        re.DOTALL | re.IGNORECASE,
    )

    def replace(m: re.Match) -> str:
        inner = m.group(1).strip().replace("\n", " ")
        inner = re.sub(r"\s+", " ", inner)
        # Escape typst special chars inside note
        inner = _escape_typst(inner)
        return f"#margin-note[CITATION NEEDED: {inner}]"

    return pattern.sub(replace, text)


def rule_html_comments_generic(text: str) -> str:
    """Convert remaining HTML comments to typst // comments."""
    pattern = re.compile(r"<!--(.*?)-->", re.DOTALL)

    def replace(m: re.Match) -> str:
        inner = m.group(1).strip()
        lines = inner.splitlines()
        return "\n".join(f"// {l}" for l in lines)

    return pattern.sub(replace, text)


def _latex_math_to_typst(expr: str) -> str:
    """
    Convert LaTeX math expression to typst math syntax.

    Typst math uses identifier names without backslashes for most symbols.
    This function handles the subset of LaTeX used in this paper.
    """
    s = expr

    # ------------------------------------------------------------------
    # Structural conversions (must happen before simple substitutions)
    # ------------------------------------------------------------------

    # \frac{num}{den} → (num)/(den)
    # Process iteratively to handle nested fracs
    for _ in range(5):
        s = re.sub(
            r"\\frac\{([^{}]*)\}\{([^{}]*)\}",
            r"(\1)/(\2)",
            s,
        )

    # \mathcal{X} → cal(X)
    s = re.sub(r"\\mathcal\{([^}]+)\}", r"cal(\1)", s)

    # \mathbb{R} → bb(R)
    s = re.sub(r"\\mathbb\{([^}]+)\}", r"bb(\1)", s)

    # \mathbf{X} → X (drop display-only bolding inside math)
    s = re.sub(r"\\mathbf\{([^}]+)\}", r"\1", s)

    # \boldsymbol{\theta} → theta
    s = re.sub(r"\\boldsymbol\{([^}]+)\}", r"\1", s)

    # \mathrm{d} / \mathit{x} / \mathsf{X} → bare content
    s = re.sub(r"\\(?:mathrm|mathit|mathsf)\{([^}]+)\}", r"\1", s)

    # \operatorname{foo} → "foo"
    s = re.sub(r"\\operatorname\*?\{([^}]+)\}", r'"\1"', s)

    # \bar{x} → bar(x)
    s = re.sub(r"\\bar\{([^}]+)\}", r"bar(\1)", s)

    # \text{...} → "..."
    s = re.sub(r"\\text\{([^}]+)\}", r'"\1"', s)

    # \left and \right (size hints) — drop or keep bare bracket
    s = re.sub(r"\\left\s*", "", s)
    s = re.sub(r"\\right\s*", "", s)
    s = re.sub(r"\\bigl\s*", "", s)
    s = re.sub(r"\\bigr\s*", "", s)
    s = re.sub(r"\\big\s*", "", s)

    # Escaped literal braces
    s = re.sub(r"\\\{", "{", s)
    s = re.sub(r"\\\}", "}", s)

    # Subscript/superscript braces: x_{abc} → x_(abc), x^{abc} → x^(abc)
    # These are structural — must happen before simple substitutions so
    # that e.g. c_{UV} becomes c_(UV) not c_{UV} left unmodified.
    for _ in range(5):
        s = re.sub(r"_\{([^{}]*)\}", r"_(\1)", s)
        s = re.sub(r"\^\{([^{}]*)\}", r"^(\1)", s)

    # Multi-letter subscript/superscript groups of 2+ letters that are
    # not known typst math identifiers should be quoted so typst renders
    # them as text labels rather than treating each char as a variable.
    # e.g. c_(UV) → c_("UV")
    def _quote_multiletter_group(m: re.Match) -> str:
        sign = m.group(1)   # _ or ^
        inner = m.group(2)
        # Only quote if it looks like a label (2+ letters, no operators)
        if re.match(r"^[A-Za-z]{2,}$", inner):
            return f'{sign}("{inner}")'
        return m.group(0)

    s = re.sub(r"([_^])\(([^()]+)\)", _quote_multiletter_group, s)

    # A second \frac pass after formatting/subscript simplification catches
    # cases like \frac{P(X|H)_{\text{Alice}}}{...} that were too nested for
    # the first pass.
    for _ in range(5):
        s = re.sub(
            r"\\frac\{([^{}]*)\}\{([^{}]*)\}",
            r"(\1)/(\2)",
            s,
        )

    # ------------------------------------------------------------------
    # Simple command substitutions (backslash → typst identifier)
    # ------------------------------------------------------------------
    substitutions = [
        # Relations
        (r"\\mid",      r" | "),        # mid bar — typst uses | in math
        (r"\\approx",   r" approx "),
        (r"\\equiv",    r" equiv "),
        (r"\\leq",      r" <= "),
        (r"\\geq",      r" >= "),
        (r"\\le(?![a-zA-Z])", r" <= "),
        (r"\\ge(?![a-zA-Z])", r" >= "),
        (r"\\ll",       r" << "),
        (r"\\gg",       r" >> "),
        (r"\\in",       r" in "),
        (r"\\notin",    r" in.not "),
        (r"\\subset",   r" subset "),
        (r"\\setminus", r" without "),
        (r"\\cup",      r" union "),
        (r"\\cap",      r" sect "),
        (r"\\neq",      r" != "),
        # Logic
        (r"\\wedge",    r" and "),
        (r"\\lor",      r" or "),
        (r"\\vee",      r" or "),
        (r"\\land",     r" and "),
        (r"\\lnot",     r" not "),
        (r"\\neg",      r" not "),
        (r"\\forall",   r" forall "),
        (r"\\exists",   r" exists "),
        # Operators
        (r"\\cdot",     r" dot "),
        (r"\\oplus",    r" xor "),
        (r"\\times",    r" times "),
        (r"\\pm",       r" plus.minus "),
        (r"\\sum",      r" sum "),
        (r"\\prod",     r" product "),
        (r"\\int",      r" integral "),
        (r"\\min",      r" min "),
        (r"\\max",      r" max "),
        (r"\\log",      r" log "),
        (r"\\ln",       r" ln "),
        (r"\\exp",      r" exp "),
        (r"\\inf",      r" inf "),
        (r"\\sup",      r" sup "),
        # Arrows
        (r"\\to",       r" -> "),
        (r"\\rightarrow", r" -> "),
        (r"\\leftarrow",  r" <- "),
        (r"\\Rightarrow", r" => "),
        (r"\\Leftrightarrow", r" <==> "),
        (r"\\iff",             r" <==> "),
        # Greek letters (lowercase)
        (r"\\alpha",    r"alpha"),
        (r"\\beta",     r"beta"),
        (r"\\gamma",    r"gamma"),
        (r"\\delta",    r"delta"),
        (r"\\epsilon",  r"epsilon"),
        (r"\\varepsilon", r"epsilon.alt"),
        (r"\\zeta",     r"zeta"),
        (r"\\eta",      r"eta"),
        (r"\\theta",    r"theta"),
        (r"\\iota",     r"iota"),
        (r"\\kappa",    r"kappa"),
        (r"\\lambda",   r"lambda"),
        (r"\\mu",       r"mu"),
        (r"\\nu",       r"nu"),
        (r"\\xi",       r"xi"),
        (r"\\pi",       r"pi"),
        (r"\\rho",      r"rho"),
        (r"\\sigma",    r"sigma"),
        (r"\\tau",      r"tau"),
        (r"\\upsilon",  r"upsilon"),
        (r"\\phi",      r"phi"),
        (r"\\varphi",   r"phi.alt"),
        (r"\\chi",      r"chi"),
        (r"\\psi",      r"psi"),
        (r"\\omega",    r"omega"),
        # Greek letters (uppercase)
        (r"\\Gamma",    r"Gamma"),
        (r"\\Delta",    r"Delta"),
        (r"\\Theta",    r"Theta"),
        (r"\\Lambda",   r"Lambda"),
        (r"\\Xi",       r"Xi"),
        (r"\\Pi",       r"Pi"),
        (r"\\Sigma",    r"Sigma"),
        (r"\\Phi",      r"Phi"),
        (r"\\Psi",      r"Psi"),
        (r"\\Omega",    r"Omega"),
        # Misc symbols
        (r"\\infty",    r"oo"),
        (r"\\partial",  r"diff"),
        (r"\\nabla",    r"nabla"),
        (r"\\emptyset", r"emptyset"),
        (r"\\ldots",    r"..."),
        (r"\\cdots",    r"dots.c"),
        (r"\\vdots",    r"dots.v"),
        (r"\\square",   r"square"),
        (r"\\qed",      r"square"),
        (r"\\quad",     r"quad"),
        (r"\\qquad",    r"wide"),
        # Spacing (LaTeX thin space etc.) — just drop them
        (r"\\,",        r" "),
        (r"\\;",        r" "),
        (r"\\:",        r" "),
        (r"\\!",        r""),
        # Bracket sizing already stripped above; keep these as-is
        # (r"\\{", r"{"), (r"\\}", r"}"),  — handled by literal escapes
    ]
    for latex_cmd, typst_sym in substitutions:
        # Ensure the LaTeX command ends at a non-letter boundary so that
        # e.g. \in does not match inside \int, or \pi inside \pi_something.
        # Only add the lookahead if the pattern ends with a word char (letter).
        if re.search(r"[a-zA-Z]$", latex_cmd):
            safe_cmd = latex_cmd + r"(?![a-zA-Z])"
        else:
            safe_cmd = latex_cmd
        s = re.sub(safe_cmd, typst_sym, s)

    # Post-processing: ensure space between the differential `d` and the
    # variable that follows. This arises from inputs like `d\lambda` or `dx`.
    greek_names = (
        "alpha|beta|gamma|delta|epsilon|zeta|eta|theta|iota|kappa|lambda|mu|nu|"
        "xi|pi|rho|sigma|tau|upsilon|phi|chi|psi|omega"
    )
    s = re.sub(rf"\bd({greek_names})\b", r"d \1", s)
    s = re.sub(r"\bd([A-Za-z])\b", r"d \1", s)

    # Some LaTeX-heavy drafts omit explicit multiplication between adjacent
    # one-letter variables (e.g. `pt`, `pq`, `nu`). Typst treats these as a
    # single identifier, so split only the ambiguous two-letter latin cases.
    protected_two_letter_names = {
        "mu", "nu", "xi", "pi", "ln",
    }

    def _split_ambiguous_two_letter_identifier(m: re.Match) -> str:
        token = m.group(1)
        if token in protected_two_letter_names:
            return token
        return f"{token[0]} dot {token[1]}"

    s = re.sub(
        r"(?<![A-Za-z\"])\b([a-z]{2})\b(?![A-Za-z\"])",
        _split_ambiguous_two_letter_identifier,
        s,
    )

    return s


def rule_display_math(text: str) -> str:
    """Convert $$...$$ display math blocks to typst $ ... $ form, translating LaTeX."""
    pattern = re.compile(r"\$\$(.*?)\$\$", re.DOTALL)

    def replace(m: re.Match) -> str:
        inner = m.group(1).strip()
        inner = _latex_math_to_typst(inner)
        return f"$ {inner} $"

    return pattern.sub(replace, text)


def rule_inline_math(text: str) -> str:
    """Translate LaTeX commands inside inline $...$ math spans to typst."""
    # Match inline math: $...$ (not $$) — must not span newlines
    pattern = re.compile(r"\$([^$\n]+?)\$")

    def replace(m: re.Match) -> str:
        inner = m.group(1)
        inner = _latex_math_to_typst(inner)
        return f"${inner}$"

    return pattern.sub(replace, text)


def _apply_outside_math(text: str, fn: Callable[[str], str]) -> str:
    """
    Apply fn only to text regions that are NOT inside math spans.

    Splits the text on $ and $$ delimiters, applies fn to the non-math
    segments, then reassembles.  This prevents bold/italic rules from
    corrupting LaTeX notation like H_j^* inside $ ... $ spans.
    """
    # We tokenise into alternating non-math / math / non-math / ... segments.
    # Strategy: find all $...$ and $$...$$ regions and leave them alone.
    result = []
    # Pattern matches display math ($$...$$) first, then inline ($...$)
    math_pat = re.compile(r"(\$\$.*?\$\$|\$[^$\n]+?\$)", re.DOTALL)
    last_end = 0
    for m in math_pat.finditer(text):
        # Non-math segment before this match
        result.append(fn(text[last_end:m.start()]))
        # Math segment: pass through unchanged
        result.append(m.group(0))
        last_end = m.end()
    # Trailing non-math segment
    result.append(fn(text[last_end:]))
    return "".join(result)


def rule_bold(text: str) -> str:
    """Convert **text** to *text* (typst bold).

    The span may contain inline italic markup (*word* or _word_) and inline
    math ($...$).  The regex allows any character except a bare newline inside
    the bold span so that nested asterisks (from italic *word*) are captured
    correctly.  After matching, inner *word* italic spans are converted to
    _word_ before wrapping the whole span in typst bold markers (*...*).

    A unique placeholder (\x00BOLD\x00...\x00ENDBOLD\x00) is used so that the
    subsequent rule_italic pass does not mistake the outer bold * for italic.
    The placeholder is resolved back to *...* by rule_italic after it finishes.
    """
    _BOLD_OPEN = "\x00BOLD\x00"
    _BOLD_CLOSE = "\x00ENDBOLD\x00"

    # Match **...**  The interior may contain any chars except a bare newline,
    # including asterisks from nested *italic* spans.
    pattern = re.compile(
        r"\*\*((?:[^\n])*?)\*\*"
    )

    def replace(m: re.Match) -> str:
        inner = m.group(1)
        # Convert any inner *word* italic spans to _word_ so they survive the
        # later italic rule unchanged.
        inner = re.sub(
            r"(?<!\*)\*(?!\*)((?:[^\n*])*?)(?<!\*)\*(?!\*)",
            r"_\1_",
            inner,
        )
        return f"{_BOLD_OPEN}{inner}{_BOLD_CLOSE}"

    return pattern.sub(replace, text)


def rule_italic(text: str) -> str:
    """Convert *text* to _text_ (typst italic), skipping math spans.

    Must not convert * inside math expressions like H_j^* or subscripts.
    Uses _apply_outside_math to protect math regions.

    Also resolves the BOLD placeholders inserted by rule_bold into the final
    typst *...* bold syntax after italic conversion is complete.
    """
    _BOLD_OPEN = "\x00BOLD\x00"
    _BOLD_CLOSE = "\x00ENDBOLD\x00"

    def _italic(s: str) -> str:
        # Single asterisk not part of ** (already handled by bold rule)
        return re.sub(r"(?<!\*)\*(?!\*)((?:[^\n*])*?)(?<!\*)\*(?!\*)", r"_\1_", s)

    result = _apply_outside_math(text, _italic)

    # Resolve bold placeholders → typst *...*
    result = result.replace(_BOLD_OPEN, "*").replace(_BOLD_CLOSE, "*")
    return result


def rule_headers(text: str) -> str:
    """Convert markdown headers to typst heading syntax."""
    lines = text.splitlines(keepends=True)
    result = []
    for line in lines:
        m = re.match(r"^(#{1,6})\s+(.*)", line)
        if m:
            level = len(m.group(1))
            content = m.group(2).rstrip()
            heading_mark = "=" * level
            result.append(f"{heading_mark} {content}\n")
        else:
            result.append(line)
    return "".join(result)


def rule_blockquotes(text: str) -> str:
    """Convert > blockquote lines to #quote[...] blocks."""
    lines = text.splitlines(keepends=True)
    result = []
    i = 0
    while i < len(lines):
        # Collect a run of blockquote lines
        if lines[i].startswith("> ") or lines[i].strip() == ">":
            block_lines = []
            while i < len(lines) and (
                lines[i].startswith("> ") or lines[i].strip() == ">"
            ):
                stripped = lines[i][2:] if lines[i].startswith("> ") else ""
                block_lines.append(stripped)
                i += 1
            inner = "".join(block_lines).strip()
            result.append(f"#quote[{inner}]\n")
        else:
            result.append(lines[i])
            i += 1
    return "".join(result)


def rule_code_blocks(text: str) -> str:
    """Convert ```lang ... ``` fenced code blocks to typst raw blocks.

    Typst markup-mode raw blocks use the same triple-backtick syntax as
    markdown, so we can pass them through mostly unchanged.  We just need
    to normalise the opening fence (``` with optional lang) and ensure
    there are blank lines around the block so typst parses it as a block.
    """
    pattern = re.compile(r"```(\w*)\n(.*?)```", re.DOTALL)

    def replace(m: re.Match) -> str:
        lang = m.group(1).strip()
        code = m.group(2)
        # Typst raw block: ```lang\n...\n```
        fence_open = f"```{lang}" if lang else "```"
        # Strip trailing newline from code so closing ``` is on its own line
        code_stripped = code.rstrip("\n")
        return f"\n{fence_open}\n{code_stripped}\n```\n"

    return pattern.sub(replace, text)


def rule_horizontal_rule(text: str) -> str:
    """Convert --- (alone on a line) to #line(length: 100%)."""
    return re.sub(r"^---\s*$", "#line(length: 100%)", text, flags=re.MULTILINE)


def rule_em_dash(text: str) -> str:
    """Convert triple-dash em-dashes in text (not at line start) to --- typst entity."""
    # Typst handles --- as em dash natively, so nothing to change.
    return text


def rule_numbered_lists(text: str) -> str:
    """Convert ordered list items '1. item' to '+ item' (typst numbered list)."""
    return re.sub(r"^(\s*)\d+\.\s+", r"\1+ ", text, flags=re.MULTILINE)


def rule_unordered_lists(text: str) -> str:
    """Unordered lists: '- item' stays '- item' in typst. Identity pass."""
    return text


def rule_tables(text: str) -> str:
    """Convert markdown tables to typst table() calls."""
    lines = text.splitlines(keepends=True)
    result = []
    i = 0
    while i < len(lines):
        # Detect table: current line has |, next line is separator
        if "|" in lines[i]:
            # Collect the whole table block
            table_lines = []
            while i < len(lines) and "|" in lines[i]:
                table_lines.append(lines[i].rstrip("\n"))
                i += 1
            # Parse: first row = headers, second row = separator, rest = data
            if len(table_lines) >= 2 and re.match(
                r"^\s*\|?[\s\-\|:]+\|?\s*$", table_lines[1]
            ):
                header_row = _parse_table_row(table_lines[0])
                data_rows = [
                    _parse_table_row(l)
                    for l in table_lines[2:]
                    if l.strip()
                ]
                ncols = len(header_row)
                # Alignment from separator row
                sep = table_lines[1]
                aligns = _parse_table_alignment(sep, ncols)
                cells = header_row + [c for row in data_rows for c in row]
                cells_str = ", ".join(f'[{c}]' for c in cells)
                align_str = ", ".join(aligns)
                result.append(
                    f"#table(\n"
                    f"  columns: {ncols},\n"
                    f"  align: ({align_str}),\n"
                    f"  {cells_str}\n"
                    f")\n"
                )
            else:
                # Not a proper table, emit as-is
                result.extend(l + "\n" for l in table_lines)
        else:
            result.append(lines[i])
            i += 1
    return "".join(result)


def rule_references_section(text: str) -> str:
    """
    Detect a '### References' or '## References' section at the end of a
    chunk and wrap it in a dedicated bibliography block style.
    """
    # Wrap the References heading so template can style it nicely.
    # typst doesn't have auto-bib from markdown, so we just keep it as a heading.
    return text


def rule_images(text: str) -> str:
    """Convert ![caption](path) markdown images to typst #figure(image(...), caption: [...]).

    Handles both local paths and URLs. Produces a centered figure with caption.
    """
    def _replace_image(m: re.Match) -> str:
        caption = m.group(1)
        path = m.group(2)
        if caption:
            return f'#figure(\n  image("{path}", width: 90%),\n  caption: [{caption}],\n)'
        else:
            return f'#figure(\n  image("{path}", width: 90%),\n)'

    return re.sub(
        r"!\[([^\]]*)\]\(([^\)]+)\)",
        _replace_image,
        text,
    )


def rule_links(text: str) -> str:
    """Convert [text](url) markdown links to typst #link("url")[text]."""
    return re.sub(
        r"\[([^\]]+)\]\((https?://[^\)]+)\)",
        r'#link("\2")[\1]',
        text,
    )


# ---------------------------------------------------------------------------
# Rule registry
# Order matters: more specific rules first.
# ---------------------------------------------------------------------------

RULES: list[tuple[str, Callable[[str], str]]] = [
    ("html_comments_citation_needed", rule_html_comments_citation_needed),
    ("html_comments_generic", rule_html_comments_generic),
    ("display_math", rule_display_math),
    ("inline_math", rule_inline_math),
    ("code_blocks", rule_code_blocks),
    ("tables", rule_tables),
    ("headers", rule_headers),
    ("blockquotes", rule_blockquotes),
    ("horizontal_rule", rule_horizontal_rule),
    ("em_dash", rule_em_dash),
    ("bold", rule_bold),
    ("italic", rule_italic),
    ("numbered_lists", rule_numbered_lists),
    ("unordered_lists", rule_unordered_lists),
    ("images", rule_images),
    ("links", rule_links),
    ("references_section", rule_references_section),
]


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _escape_typst(text: str) -> str:
    """Escape characters that are special in typst content."""
    # In content context, @ and # need escaping
    text = text.replace("\\", "\\\\")
    return text


def _parse_table_row(line: str) -> list[str]:
    """Parse a markdown table row into a list of cell strings.

    Splits on ``|`` delimiters but *not* on ``|`` characters that appear
    inside ``$...$`` math spans (which arise from ``\\mid`` conversion).
    """
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]

    # Split respecting math spans: walk the string, toggling an
    # "inside math" flag whenever we see an unescaped ``$``.
    cells: list[str] = []
    current: list[str] = []
    in_math = False
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == "$":
            in_math = not in_math
            current.append(ch)
        elif ch == "|" and not in_math:
            cells.append("".join(current).strip())
            current = []
        else:
            current.append(ch)
        i += 1
    # Append the last cell
    cells.append("".join(current).strip())
    return cells


def _parse_table_alignment(sep_line: str, ncols: int) -> list[str]:
    """Parse alignment markers from the separator row."""
    cells = _parse_table_row(sep_line)
    aligns = []
    for cell in cells[:ncols]:
        cell = cell.strip()
        if cell.startswith(":") and cell.endswith(":"):
            aligns.append("center")
        elif cell.endswith(":"):
            aligns.append("right")
        else:
            aligns.append("left")
    # Pad if needed
    while len(aligns) < ncols:
        aligns.append("left")
    return aligns


# ---------------------------------------------------------------------------
# Core conversion
# ---------------------------------------------------------------------------

def convert_markdown(text: str, rules: list[tuple[str, Callable]] | None = None) -> str:
    """Apply all rules (in order) to convert markdown text to typst."""
    if rules is None:
        rules = RULES
    for _name, rule_fn in rules:
        text = rule_fn(text)
    return text


def read_and_join_files(paths: list[str]) -> str:
    """Read multiple markdown files and join with double newlines."""
    chunks = []
    for path in paths:
        with open(path, encoding="utf-8") as f:
            content = f.read()
        chunks.append(content)
    return "\n\n".join(chunks)


def extract_abstract_from_markdown(text: str) -> str:
    """Extract the markdown body of the first 'Abstract' section, if present."""
    match = re.search(
        r"(?ms)^##\s+Abstract\s*\n+(.*?)(?=^##\s+|\Z)",
        text,
    )
    if not match:
        return ""
    return match.group(1).strip()


def strip_abstract_section_from_markdown(text: str) -> str:
    """Remove the first markdown '## Abstract' section from the document body."""
    return re.sub(
        r"(?ms)^##\s+Abstract\s*\n+.*?(?=^##\s+|\Z)",
        "",
        text,
        count=1,
    ).strip()


def strip_leading_title_block_from_markdown(text: str) -> str:
    """Remove a leading markdown title block when using the Typst template.

    This handles both:
    - a simple leading `# Title`
    - a combined markdown title block of the form produced by md_combine.py
      (`# Title`, optional `### Subtitle`, optional metadata line, optional `---`)
    """
    text = re.sub(r"(?ms)\A#\s+.+?\n+(?=##\s+)", "", text, count=1)
    text = re.sub(
        r"(?ms)\A#\s+.+\n(?:###\s+.+\n)?(?:\n[^\n#][^\n]*\n)?(?:\n---\n+)?",
        "",
        text,
        count=1,
    )
    return text.lstrip()


def wrap_in_template(body: str, cfg: Config) -> str:
    """Wrap converted body in a typst document using the template."""
    template_path = cfg.template_path
    rel_template = os.path.relpath(
        template_path,
        os.path.dirname(cfg.output_path),
    )

    # Escape double-quotes in string fields
    def q(s: str) -> str:
        return s.replace('"', '\\"')

    abstract_escaped = q(cfg.abstract)
    title_escaped = q(cfg.title)
    subtitle_escaped = q(cfg.subtitle)
    author_escaped = q(cfg.author)
    date_escaped = q(cfg.date)

    show_toc_str = "true" if cfg.show_toc else "false"

    header = f"""\
#import "{rel_template}": *

#show: paper-template.with(
  title: "{title_escaped}",
  subtitle: "{subtitle_escaped}",
  author: "{author_escaped}",
  date: "{date_escaped}",
  abstract: [
    {abstract_escaped}
  ],
  show-toc: {show_toc_str},
)

"""
    return header + body


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Convert markdown paper files to a single typst document.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    p.add_argument(
        "--input", "-i",
        nargs="+",
        metavar="FILE",
        help="Input markdown files (in order). Defaults to paper/[0-9][0-9]-*.md.",
    )
    p.add_argument(
        "--output", "-o",
        metavar="FILE",
        help=f"Output typst file. Default: {DEFAULT_CONFIG.output_path}",
    )
    p.add_argument(
        "--template", "-t",
        metavar="FILE",
        help=f"Path to the shared Typst template. Default: {DEFAULT_CONFIG.template_path}",
    )
    p.add_argument("--title", help="Paper title.")
    p.add_argument("--subtitle", help="Paper subtitle.")
    p.add_argument("--author", help="Author name.")
    p.add_argument("--date", help="Publication date/year.")
    p.add_argument("--abstract", help="Abstract text.")
    p.add_argument(
        "--no-toc",
        action="store_true",
        help="Suppress table of contents.",
    )
    p.add_argument(
        "--list-rules",
        action="store_true",
        help="Print registered conversion rules and exit.",
    )
    return p


def parse_args_into_config(args: argparse.Namespace) -> Config:
    cfg = Config(
        input_files=DEFAULT_CONFIG.input_files[:],
        output_path=DEFAULT_CONFIG.output_path,
        template_path=DEFAULT_CONFIG.template_path,
        title=DEFAULT_CONFIG.title,
        subtitle=DEFAULT_CONFIG.subtitle,
        author=DEFAULT_CONFIG.author,
        date=DEFAULT_CONFIG.date,
        abstract=DEFAULT_CONFIG.abstract,
        show_toc=DEFAULT_CONFIG.show_toc,
    )
    if args.input:
        cfg.input_files = args.input
    if args.output:
        cfg.output_path = args.output
    if args.template:
        cfg.template_path = args.template
    if args.title:
        cfg.title = args.title
    if args.subtitle:
        cfg.subtitle = args.subtitle
    if args.author:
        cfg.author = args.author
    if args.date:
        cfg.date = args.date
    if args.abstract:
        cfg.abstract = args.abstract
    if args.no_toc:
        cfg.show_toc = False
    return cfg


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    if args.list_rules:
        print("Registered conversion rules (applied in order):")
        for i, (name, fn) in enumerate(RULES, 1):
            doc = (fn.__doc__ or "").strip().splitlines()[0]
            print(f"  {i:2d}. {name:<40s} {doc}")
        return 0

    cfg = parse_args_into_config(args)

    # Validate inputs
    missing = [f for f in cfg.input_files if not os.path.exists(f)]
    if missing:
        print(f"Error: input files not found: {', '.join(missing)}", file=sys.stderr)
        return 1

    if not os.path.exists(cfg.template_path):
        print(
            f"Error: template not found: {cfg.template_path}\n"
            "Run with --template to specify an alternate path, or ensure "
            "shared/templates/academic-paper.typ exists.",
            file=sys.stderr,
        )
        return 1

    print(f"Reading {len(cfg.input_files)} input file(s)...")
    for f in cfg.input_files:
        print(f"  {f}")

    raw = read_and_join_files(cfg.input_files)

    if not cfg.abstract:
        cfg.abstract = convert_markdown(extract_abstract_from_markdown(raw)).strip()

    body_markdown = strip_leading_title_block_from_markdown(raw)
    body_markdown = strip_abstract_section_from_markdown(body_markdown)

    print("Converting markdown to typst...")
    converted = convert_markdown(body_markdown)

    print("Wrapping in template...")
    output = wrap_in_template(converted, cfg)

    out_path = Path(cfg.output_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(output, encoding="utf-8")
    print(f"Written: {cfg.output_path}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
