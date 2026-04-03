#!/usr/bin/env python3
"""
md_to_typst.py — Markdown to Typst converter for academic philosophy papers.

Design principles
-----------------
* Modular: each conversion rule is a standalone function.
* Registry-based: rules live in an ordered list; add new ones by appending.
* Configurable: all paths and options live in DEFAULT_CONFIG; override via CLI.
* Reusable: nothing is baked-in for a specific paper except the default config.
* Bibliography-aware: markdown `References` sections are stripped from the
  generated Typst body, deduplicated, and emitted as a BibLaTeX file used via
  Typst's `#bibliography(..., full: true)` support.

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
    bibliography_path: str = ""
    title: str = "The Catch-All Collapse"
    subtitle: str = (
        "Why Bayesian Epistemology Cannot Be the Logic of Science"
    )
    author: str = "Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)"
    date: str = "2026"
    abstract: str = ""
    show_toc: bool = True
    numbered_sections: bool = True
    emit_bibliography: bool = True


DEFAULT_CONFIG = Config(
    input_files=sorted(
        glob.glob(str(REPO_ROOT / "papers" / "catch-all-collapse" / "paper" / "[0-9][0-9]-*.md"))
    ),
    output_path=str(REPO_ROOT / "papers" / "catch-all-collapse" / "paper" / "catch-all-collapse.typ"),
    template_path=str(REPO_ROOT / "shared" / "templates" / "academic-paper.typ"),
    bibliography_path=str(REPO_ROOT / "papers" / "catch-all-collapse" / "paper" / "catch-all-collapse.bib"),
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

    # Text-font commands inside math usually mean either a symbolic single
    # letter (e.g. \mathrm{d}) or a literal word (e.g. \mathrm{Pred},
    # \mathrm{true}). Preserve the former as symbols and the latter as text.
    def _replace_text_font(m: re.Match) -> str:
        inner = m.group(1).strip()
        if re.fullmatch(r"[A-Za-z]", inner):
            return inner
        return f'"{inner}"'

    s = re.sub(r"\\(?:mathrm|mathit|mathsf)\{([^}]+)\}", _replace_text_font, s)

    # Textual boolean literals inside math should remain textual after
    # stripping LaTeX font commands, e.g. \mathrm{true} -> "true".
    s = re.sub(r"(?<![A-Za-z\"])\b(true|false)\b(?![A-Za-z\"])", r'"\1"', s)

    # \operatorname{foo} → "foo"
    s = re.sub(r"\\operatorname\*?\{([^}]+)\}", r'"\1"', s)

    # \bar{x} → bar(x)
    s = re.sub(r"\\bar\{([^}]+)\}", r"bar(\1)", s)

    # \text{...} → "..."
    s = re.sub(r"\\text\{([^}]+)\}", r'"\1"', s)

    # \begin{cases} ... \end{cases} → cases(...)
    def _replace_cases_env(m: re.Match) -> str:
        inner = m.group(1)
        items: list[str] = []
        for row in re.split(r"\\\\", inner):
            row = row.strip()
            if not row:
                continue
            cells = [cell.strip().rstrip(",") for cell in row.split("&")]
            items.extend(cell for cell in cells if cell)
        return "cases(" + ", ".join(items) + ")"

    s = re.sub(
        r"\\begin\{cases\}(.*?)\\end\{cases\}",
        _replace_cases_env,
        s,
        flags=re.DOTALL,
    )

    # Arrow commands must be normalized before stripping \left/\right size
    # hints, otherwise \leftrightarrow and \leftarrow are corrupted.
    s = re.sub(r"\\leftrightarrow", r" <-> ", s)
    s = re.sub(r"\\leftarrow", r" <- ", s)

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
        (r"\\models",   r" models "),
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
        (r"\\cap",      r" inter "),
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
        (r"\\ast",      r" ast "),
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
        (r"\\mapsto",   r" -> "),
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
        (r"\\top",      r"top"),
        (r"\\bot",      r"bot"),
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

    # Commands adjacent to converted macro names can lose their boundary
    # (e.g. \in\mathcal{C} → \incal(C) after \mathcal conversion).
    s = re.sub(r"\\in(?=(?:cal|bb)\()", r" in ", s)

    # Post-processing: ensure space between the differential `d` and the
    # variable that follows. This arises from inputs like `d\lambda` or `dx`.
    greek_names = (
        "alpha|beta|gamma|delta|epsilon|zeta|eta|theta|iota|kappa|lambda|mu|nu|"
        "xi|pi|rho|sigma|tau|upsilon|phi|chi|psi|omega"
    )
    s = re.sub(rf"\bd({greek_names})\b", r"d \1", s)
    s = re.sub(r"\bd([A-Za-z])\b", r"d \1", s)

    # Modal-logic and operator prefixes can attach directly to converted
    # Greek/math identifiers (e.g. K\varphi -> Kphi.alt). Insert a space so
    # Typst doesn't parse them as one unknown identifier.
    prefixed_math_identifiers = (
        "alpha|beta|gamma|delta|epsilon|epsilon\\.alt|zeta|eta|theta|iota|"
        "kappa|lambda|mu|nu|xi|pi|rho|sigma|tau|upsilon|phi|phi\\.alt|chi|"
        "psi|omega|top|bot"
    )
    s = re.sub(
        rf"\b([A-Za-z])({prefixed_math_identifiers})\b",
        r"\1 \2",
        s,
    )

    # Some LaTeX-heavy drafts omit explicit multiplication between adjacent
    # one-letter variables (e.g. `pt`, `pq`, `nu`). Typst treats these as a
    # single identifier, so split only the ambiguous two-letter latin cases.
    protected_two_letter_names = {
        "mu", "nu", "xi", "pi", "ln", "or", "in",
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

    # Typst math uses commas in function-style argument lists; semicolons are
    # parsed structurally and can break expressions like \Lambda(E; \mathcal{N}).
    s = s.replace(";", ",")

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


def rule_escape_inline_typst_markers(text: str) -> str:
    """Escape inline Typst control markers in prose, e.g. '#P-complete'.

    We only escape markers that begin an inline token such as `#P` or `@foo`,
    while leaving markdown headings (`# Title`) and generated Typst commands
    alone. Fenced code blocks are left untouched.
    """
    fence_pat = re.compile(r"```.*?```", re.DOTALL)

    def _escape_segment(segment: str) -> str:
        def _escape_non_math(s: str) -> str:
            s = re.sub(r"(?<!\\)#(?=[A-Za-z0-9])", r"\\#", s)
            s = re.sub(r"(?<!\\)@(?=[A-Za-z0-9])", r"\\@", s)
            return s

        return _apply_outside_math(segment, _escape_non_math)

    result = []
    last_end = 0
    for m in fence_pat.finditer(text):
        result.append(_escape_segment(text[last_end:m.start()]))
        result.append(m.group(0))
        last_end = m.end()
    result.append(_escape_segment(text[last_end:]))
    return "".join(result)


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
    ("escape_inline_typst_markers", rule_escape_inline_typst_markers),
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
# Bibliography extraction / generation
# ---------------------------------------------------------------------------


@dataclass
class BibliographyEntry:
    """A generated BibLaTeX entry derived from a markdown reference item."""

    key: str
    entry_type: str
    authors: str
    date: str
    title: str
    fields: dict[str, str] = field(default_factory=dict)
    raw_items: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def _derive_bibliography_path(output_path: str) -> str:
    out = Path(output_path)
    return str(out.with_suffix(".bib"))


def _normalize_reference_identity(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1", text)
    text = re.sub(r"<!--.*?-->", "", text)
    text = text.replace("*", "").replace("_", "")
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return " ".join(text.split())


def _normalize_reference_item_text(text: str) -> str:
    text = re.sub(r"<!--.*?-->", "", text)
    return re.sub(r"\s+", " ", text).strip()


def _slugify(text: str, max_parts: int = 6) -> str:
    parts = re.findall(r"[a-z0-9]+", text.lower())
    return "-".join(parts[:max_parts]) or "ref"


def _extract_reference_items(block_text: str) -> list[str]:
    items: list[str] = []
    current: list[str] = []

    for raw_line in block_text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("<!--") and line.endswith("-->"):
            continue
        if line.startswith(("- ", "* ")):
            if current:
                items.append(" ".join(current).strip())
            current = [line[2:].strip()]
            continue
        if current:
            current.append(line)

    if current:
        items.append(" ".join(current).strip())

    return [_normalize_reference_item_text(item) for item in items if item.strip()]


def extract_references_from_markdown(text: str) -> tuple[str, list[str]]:
    """Remove markdown References sections and return their list items."""
    lines = text.splitlines(keepends=True)
    kept: list[str] = []
    ref_items: list[str] = []
    i = 0

    while i < len(lines):
        line = lines[i]
        if re.match(r"^#{2,6}\s+References\s*$", line.strip(), re.IGNORECASE):
            i += 1
            block_lines: list[str] = []
            while i < len(lines):
                next_line = lines[i]
                if re.match(r"^#{1,6}\s+", next_line):
                    break
                block_lines.append(next_line)
                i += 1
            ref_items.extend(_extract_reference_items("".join(block_lines)))
            while kept and not kept[-1].strip():
                kept.pop()
            if kept:
                kept.append("\n")
            continue
        kept.append(line)
        i += 1

    cleaned = "".join(kept)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned).strip() + "\n"
    return cleaned, ref_items


def _extract_reference_extras(text: str) -> tuple[str, dict[str, str], list[str]]:
    fields: dict[str, str] = {}
    warnings: list[str] = []
    working = text

    doi_match = re.search(
        r"(?i)\bdoi\s*:?\s*(?:\[(?P<label>[^\]]+)\]\((?P<link>https?://doi\.org/(?:[^()]+|\([^)]*\))+)\)|(?P<url>https?://doi\.org/\S+)|(?P<doi>10\.\S+))",
        working,
    )
    if doi_match:
        doi = doi_match.group("doi")
        if not doi:
            doi_url = doi_match.group("link") or doi_match.group("url")
            doi = re.sub(r"^https?://doi\.org/", "", doi_url, flags=re.IGNORECASE)
        if doi:
            fields["doi"] = doi.rstrip(" .)")
        working = working[:doi_match.start()] + working[doi_match.end():]

    for raw_url in re.findall(r"https?://\S+", working):
        cleaned_url = raw_url.rstrip(" .)")
        if re.match(r"^https?://doi\.org/", cleaned_url, re.IGNORECASE):
            if "doi" not in fields:
                fields["doi"] = re.sub(r"^https?://doi\.org/", "", cleaned_url, flags=re.IGNORECASE)
            working = working.replace(raw_url, "")
            continue
        if "url" not in fields:
            fields["url"] = cleaned_url
        else:
            warnings.append(f"Additional URL not mapped into BibTeX fields: {cleaned_url}")
        working = working.replace(raw_url, "")

    for label, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", working):
        cleaned_url = url.strip()
        if re.match(r"^https?://doi\.org/", cleaned_url, re.IGNORECASE):
            if "doi" not in fields:
                fields["doi"] = re.sub(r"^https?://doi\.org/", "", cleaned_url, flags=re.IGNORECASE)
        elif "url" not in fields:
            fields["url"] = cleaned_url
        else:
            warnings.append(f"Additional URL not mapped into BibTeX fields: {cleaned_url}")
        working = working.replace(f"[{label}]({url})", label)

    isbn_match = re.search(r"(?i)\bisbn\s*:?\s*([0-9xX\-]+)", working)
    if isbn_match:
        fields["isbn"] = isbn_match.group(1)
        working = working[:isbn_match.start()] + working[isbn_match.end():]

    working = re.sub(r"\s+", " ", working).strip()
    working = re.sub(r"\s+([.,;:])", r"\1", working)
    return working.strip(), fields, warnings


def _extract_leading_author_year(text: str) -> tuple[str, str, str, list[str]]:
    warnings: list[str] = []
    match = re.match(
        r"^(?P<authors>.+?)\s*\((?P<year>(?:\[\d{4}\]\s*)?\d{4}[a-z]?)\)\.\s*(?P<rest>.+)$",
        text,
    )
    if not match:
        warnings.append("Could not confidently parse leading author/year segment.")
        return "", "", text.strip(), warnings

    authors = match.group("authors").strip().rstrip(",")
    year_raw = match.group("year").strip()
    rest = match.group("rest").strip()
    year_match = re.search(r"(\d{4})([a-z]?)$", year_raw)
    year = year_match.group(1) if year_match else ""
    if year_raw.startswith("["):
        original_year = re.search(r"\[(\d{4})\]", year_raw)
        if original_year:
            warnings.append(f"Original publication year retained only in raw reference: {original_year.group(1)}")
    return authors, year, rest, warnings


def _extract_quoted_title(text: str) -> tuple[str, str]:
    match = re.match(r'^"([^"]+)"\.?\s*(.*)$', text)
    if not match:
        return "", text
    return match.group(1).strip().rstrip("."), match.group(2).strip()


def _extract_italic_title(text: str) -> tuple[str, str]:
    match = re.search(r"\*([^*]+)\*", text)
    if not match:
        return "", text
    title = match.group(1).strip().rstrip(".")
    before = text[:match.start()].strip(" ,.")
    after = text[match.end():].strip()
    rest = " ".join(part for part in [before, after] if part).strip()
    return title, rest


def _split_location_publisher(text: str) -> tuple[str, str]:
    match = re.search(r"(?P<location>[^.]+?):\s*(?P<publisher>[^.]+)$", text)
    if not match:
        return "", text.strip(" .")
    return match.group("location").strip(), match.group("publisher").strip()


def _normalize_page_range(text: str) -> str:
    text = text.replace("–", "--")
    return re.sub(r"(?<=\w)-(?=\w)", "--", text)


def _parse_edition(text: str) -> tuple[str, str]:
    match = re.search(r"(?i)(\d+)(?:st|nd|rd|th)\s+ed\.", text)
    if not match:
        return "", text
    edition = match.group(1)
    cleaned = (text[:match.start()] + text[match.end():]).strip(" ,.")
    return edition, cleaned


def _parse_volume_issue_pages(text: str) -> dict[str, str]:
    fields: dict[str, str] = {}
    cleaned = text.strip(" ,.")

    match = re.search(
        r"(?P<volume>\d+[A-Za-z]?)\s*(?:\((?P<number>[^)]+)\))?\s*[:,;]\s*(?:pp?\.\s*)?(?P<pages>[A-Z]?\d+\s*(?:--|-|–)\s*[A-Z]?\d+)$",
        cleaned,
    )
    if match:
        fields["volume"] = match.group("volume").strip()
        if match.group("number"):
            fields["number"] = match.group("number").strip()
        fields["pages"] = _normalize_page_range(match.group("pages").strip())
        return fields

    match = re.search(
        r"(?P<volume>\d+[A-Za-z]?)\s*(?:\((?P<number>[^)]+)\))?$",
        cleaned,
    )
    if match:
        fields["volume"] = match.group("volume").strip()
        if match.group("number"):
            fields["number"] = match.group("number").strip()

    pages_match = re.search(r"(?i)\bpp?\.\s*([A-Z]?\d+\s*(?:--|-|–)\s*[A-Z]?\d+)$", cleaned)
    if pages_match:
        fields["pages"] = _normalize_page_range(pages_match.group(1).strip())

    return fields


def _entry_richness(entry: BibliographyEntry) -> int:
    score = 0
    for value in [entry.authors, entry.date, entry.title, *entry.fields.values()]:
        if value:
            score += len(value)
    return score


def _merge_entry_fields(preferred: BibliographyEntry, candidate: BibliographyEntry) -> BibliographyEntry:
    merged = BibliographyEntry(
        key=preferred.key,
        entry_type=preferred.entry_type,
        authors=preferred.authors or candidate.authors,
        date=preferred.date or candidate.date,
        title=preferred.title or candidate.title,
        fields=preferred.fields.copy(),
        raw_items=preferred.raw_items[:] + [item for item in candidate.raw_items if item not in preferred.raw_items],
        warnings=preferred.warnings[:] + [w for w in candidate.warnings if w not in preferred.warnings],
    )

    for field_name, value in candidate.fields.items():
        if field_name not in merged.fields or len(value) > len(merged.fields[field_name]):
            merged.fields[field_name] = value

    if _entry_richness(candidate) > _entry_richness(preferred):
        merged.entry_type = candidate.entry_type
        if candidate.authors:
            merged.authors = candidate.authors
        if candidate.date:
            merged.date = candidate.date
        if candidate.title:
            merged.title = candidate.title

    return merged


def parse_reference_item(raw_item: str) -> BibliographyEntry:
    core_text, extra_fields, warnings = _extract_reference_extras(raw_item)
    authors, year, rest, year_warnings = _extract_leading_author_year(core_text)
    warnings.extend(year_warnings)

    if not authors:
        no_year_match = re.match(r'^(?P<authors>.+?)\s+"(?P<title>[^"]+)"\.?\s*(?P<rest>.*)$', core_text)
        if no_year_match:
            authors = no_year_match.group("authors").strip().rstrip(".")
            rest = f'"{no_year_match.group("title").strip()}" {no_year_match.group("rest").strip()}'.strip()

    title = ""
    entry_type = "misc"
    fields: dict[str, str] = {}

    quoted_title, remainder = _extract_quoted_title(rest)
    if quoted_title:
        title = quoted_title
        if remainder.startswith("In "):
            entry_type = "incollection"
            container = remainder[3:].strip()

            editor_match = re.match(r"(.+?)\s*\((eds?\.|trans\.)\),\s*(.*)$", container, re.IGNORECASE)
            if editor_match:
                fields["editor"] = editor_match.group(1).strip()
                container = editor_match.group(3).strip()

            booktitle, after_booktitle = _extract_italic_title(container)
            if booktitle:
                fields["booktitle"] = booktitle
                container = after_booktitle
            else:
                split = container.split(".", 1)
                fields["booktitle"] = split[0].strip()
                container = split[1].strip() if len(split) > 1 else ""

            pages_match = re.search(r"(?i)\bpp?\.\s*([A-Z]?\d+\s*(?:--|-|–)\s*[A-Z]?\d+)", container)
            if pages_match:
                fields["pages"] = _normalize_page_range(pages_match.group(1))
                container = container.replace(pages_match.group(0), "").strip(" ,.")

            location, publisher = _split_location_publisher(container)
            if location:
                fields["location"] = location
            if publisher:
                fields["publisher"] = publisher
            elif container:
                fields["note"] = container.strip(" .")
        elif "*" in remainder:
            entry_type = "article"
            journal, suffix = _extract_italic_title(remainder)
            if journal:
                fields["journaltitle"] = journal
            vol_issue_pages = _parse_volume_issue_pages(suffix)
            fields.update(vol_issue_pages)
            leftover = suffix
            if vol_issue_pages.get("pages"):
                leftover = re.sub(
                    r".*?(?:[A-Z]?\d+\s*(?:--|-|–)\s*[A-Z]?\d+)\.?\s*$",
                    "",
                    suffix,
                ).strip(" ,.")
            if not vol_issue_pages and suffix:
                fields["note"] = suffix.strip(" .")
        else:
            entry_type = "misc"
            fields["note"] = remainder.strip(" .")
    else:
        italic_title, remainder = _extract_italic_title(rest)
        if italic_title:
            entry_type = "book"
            title = italic_title

            edition, remainder = _parse_edition(remainder)
            if edition:
                fields["edition"] = edition

            volume_match = re.search(r"(?i)\bvol\.\s*([0-9]+)", remainder)
            if volume_match:
                fields["volume"] = volume_match.group(1)
                remainder = remainder.replace(volume_match.group(0), "").strip(" ,.")

            series_match = re.match(r"([^.;]+Series)\.?\s*(.*)$", remainder)
            if series_match:
                fields["series"] = series_match.group(1).strip()
                remainder = series_match.group(2).strip()

            location, publisher = _split_location_publisher(remainder)
            if location:
                fields["location"] = location
            if publisher:
                fields["publisher"] = publisher
            elif remainder:
                publisher_guess = remainder.strip(" .")
                if publisher_guess:
                    fields["publisher"] = publisher_guess
        else:
            entry_type = "misc"
            title = rest.strip(" .")

    if not title:
        warnings.append("Could not confidently isolate a title; falling back to raw remainder.")
        title = rest.strip(" .") or raw_item

    if re.search(r"(?i)\bmanuscript\b|\bunpublished manuscript\b", raw_item):
        fields["note"] = fields.get("note") or "Manuscript"
        if entry_type == "book":
            entry_type = "misc"
    elif re.search(r"(?i)\bpdf\b|\bauthor-hosted\b|\bsource pdf used\b", raw_item) and "url" in extra_fields:
        fields.setdefault("note", "Online source")

    fields.update(extra_fields)

    author_hint = authors.split(" and ", 1)[0]
    if "," in author_hint:
        author_hint = author_hint.split(",", 1)[0]
    else:
        author_hint = author_hint.split()[-1] if author_hint.split() else "ref"
    year_hint = year or "nd"
    key = f"{_slugify(author_hint, max_parts=2)}-{year_hint}-{_slugify(title, max_parts=5)}"

    return BibliographyEntry(
        key=key,
        entry_type=entry_type,
        authors=authors,
        date=year,
        title=title,
        fields=fields,
        raw_items=[raw_item],
        warnings=warnings,
    )


def build_bibliography_entries(items: list[str]) -> list[BibliographyEntry]:
    merged: dict[str, BibliographyEntry] = {}
    identities: dict[str, str] = {}

    for raw_item in items:
        parsed = parse_reference_item(raw_item)
        author_hint = parsed.authors.split(" and ", 1)[0]
        if "," in author_hint:
            author_hint = author_hint.split(",", 1)[0]
        else:
            author_hint = author_hint.split()[-1] if author_hint.split() else "ref"
        identity = _normalize_reference_identity(
            f"{author_hint} {parsed.date} {parsed.title}"
        )

        if identity in identities:
            existing_key = identities[identity]
            merged[existing_key] = _merge_entry_fields(merged[existing_key], parsed)
            continue

        candidate_key = parsed.key
        suffix = ord("b")
        while candidate_key in merged:
            candidate_key = f"{parsed.key}-{chr(suffix)}"
            suffix += 1
        parsed.key = candidate_key
        identities[identity] = candidate_key
        merged[candidate_key] = parsed

    return [merged[key] for key in sorted(merged)]


def _escape_bibtex_value(value: str) -> str:
    value = value.replace("\\", "\\\\")
    value = value.replace("{", "\\{").replace("}", "\\}")
    value = value.replace("%", "\\%").replace("#", "\\#")
    value = re.sub(r"\s+", " ", value).strip()
    return value


def _flip_name(name: str) -> str:
    """Convert 'First Last' to 'Last, First' for BibLaTeX.

    Handles lowercase particles (de, van, von, etc.) as part of the last name.
    If already in 'Last, First' format (contains a comma), returns as-is.
    """
    name = name.strip()
    if "," in name:
        return name  # Already Last, First
    parts = name.split()
    if len(parts) <= 1:
        return name
    # Lowercase particles belong with the last name
    particles = {"de", "del", "van", "von", "di", "la", "le", "du", "den", "der"}
    last_start = len(parts) - 1
    while last_start > 0 and parts[last_start - 1].lower() in particles:
        last_start -= 1
    if last_start == 0:
        last_start = len(parts) - 1
    first = " ".join(parts[:last_start])
    last = " ".join(parts[last_start:])
    return f"{last}, {first}"


def _format_bibtex_authors(raw: str) -> str:
    """Convert a raw author string to proper BibLaTeX author format.

    Input:  "Last1, First1, First2 Last2, and First3 Last3"
    Output: "Last1, First1 and Last2, First2 and Last3, First3"
    """
    # Split on ", and " or " and " to separate the final author
    groups = re.split(r",?\s+and\s+", raw.strip())
    authors: list[str] = []
    for i, group in enumerate(groups):
        group = group.strip().rstrip(",")
        if i == 0:
            # First group: "Last, First, First2 Last2, First3 Last3, ..."
            sub = [s.strip() for s in group.split(",")]
            if len(sub) >= 2:
                # First author: Last, First (first two comma-separated parts)
                authors.append(f"{sub[0]}, {sub[1]}")
                # Remaining entries are in "First Last" format
                for sp in sub[2:]:
                    if sp.strip():
                        authors.append(_flip_name(sp))
            else:
                authors.append(group)
        else:
            # After "and": "First Last" format
            authors.append(_flip_name(group))
    return " and ".join(authors)


def render_bibliography(entries: list[BibliographyEntry]) -> str:
    field_order = [
        "author",
        "editor",
        "title",
        "journaltitle",
        "booktitle",
        "date",
        "edition",
        "series",
        "volume",
        "number",
        "pages",
        "location",
        "publisher",
        "doi",
        "isbn",
        "url",
        "note",
    ]

    chunks: list[str] = [
        "% Auto-generated by shared/tools/md_to_typst.py from markdown References sections.",
        "% Review comments and raw source lines are preserved here to avoid silent metadata loss.",
        "",
    ]

    for entry in entries:
        for raw in entry.raw_items:
            chunks.append(f"% Raw: {raw}")
        for warning in entry.warnings:
            chunks.append(f"% WARNING: {warning}")

        chunks.append(f"@{entry.entry_type}{{{entry.key},")
        chunks.append(f"  author = {{{_format_bibtex_authors(entry.authors)}}},")
        chunks.append(f"  title = {{{{{_escape_bibtex_value(entry.title)}}}}},")
        if entry.date:
            chunks.append(f"  date = {{{_escape_bibtex_value(entry.date)}}},")

        for field_name in field_order:
            if field_name in {"author", "title", "date"}:
                continue
            value = entry.fields.get(field_name)
            if value:
                chunks.append(f"  {field_name} = {{{_escape_bibtex_value(value)}}},")

        if chunks[-1].endswith(","):
            chunks[-1] = chunks[-1][:-1]
        chunks.append("}")
        chunks.append("")

    return "\n".join(chunks).rstrip() + "\n"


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


def wrap_in_template(body: str, cfg: Config, bibliography_relpath: str | None = None) -> str:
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
    bibliography_block = ""
    if bibliography_relpath:
        bibliography_block = (
            "\n#pagebreak(weak: true)\n"
            f'#bibliography("{bibliography_relpath}", title: [References], full: true)\n'
        )
    return header + body + bibliography_block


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
    p.add_argument(
        "--bibliography", "-b",
        metavar="FILE",
        help="Output bibliography file generated from markdown References sections. "
             "Defaults to OUTPUT with a .bib suffix.",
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
        "--no-bibliography",
        action="store_true",
        help="Keep markdown References sections in the Typst body and skip generated bibliography output.",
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
        bibliography_path=DEFAULT_CONFIG.bibliography_path,
        title=DEFAULT_CONFIG.title,
        subtitle=DEFAULT_CONFIG.subtitle,
        author=DEFAULT_CONFIG.author,
        date=DEFAULT_CONFIG.date,
        abstract=DEFAULT_CONFIG.abstract,
        show_toc=DEFAULT_CONFIG.show_toc,
        emit_bibliography=DEFAULT_CONFIG.emit_bibliography,
    )
    if args.input:
        cfg.input_files = args.input
    if args.output:
        cfg.output_path = args.output
    if args.template:
        cfg.template_path = args.template
    if args.bibliography:
        cfg.bibliography_path = args.bibliography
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
    if args.no_bibliography:
        cfg.emit_bibliography = False
    if not args.bibliography:
        cfg.bibliography_path = _derive_bibliography_path(cfg.output_path)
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
    bibliography_relpath: str | None = None

    if cfg.emit_bibliography:
        body_markdown, reference_items = extract_references_from_markdown(body_markdown)
        if reference_items:
            entries = build_bibliography_entries(reference_items)
            bib_path = Path(cfg.bibliography_path)
            bib_path.parent.mkdir(parents=True, exist_ok=True)
            bib_path.write_text(render_bibliography(entries), encoding="utf-8")
            bibliography_relpath = os.path.relpath(
                str(bib_path),
                os.path.dirname(cfg.output_path),
            )
            print(
                f"Generated bibliography: {cfg.bibliography_path} "
                f"({len(entries)} unique entries from {len(reference_items)} reference items)"
            )
        else:
            print("No markdown References sections found; skipping bibliography generation.")

    print("Converting markdown to typst...")
    converted = convert_markdown(body_markdown)

    print("Wrapping in template...")
    output = wrap_in_template(converted, cfg, bibliography_relpath=bibliography_relpath)

    out_path = Path(cfg.output_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(output, encoding="utf-8")
    print(f"Written: {cfg.output_path}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
