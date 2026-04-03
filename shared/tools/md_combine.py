#!/usr/bin/env python3
"""
md_combine.py — Combine numbered markdown sections into a single markdown file.

Reads [0-9][0-9]-*.md files from a paper directory and concatenates them
into one self-contained markdown document, optionally prepending a title
block. Designed to work alongside md_to_typst.py.

Usage
-----
    python shared/tools/md_combine.py                        # defaults (catch-all-collapse)
    python shared/tools/md_combine.py --help
    python shared/tools/md_combine.py \\
        --input papers/evidence-individuation/paper/[0-9][0-9]-*.md \\
        --output papers/evidence-individuation/paper/evidence-individuation.md \\
        --title "The Evidence Individuation Problem" \\
        --author "Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)"
"""

from __future__ import annotations

import argparse
import glob
import os
import sys
from dataclasses import dataclass, field
from pathlib import Path


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parent.parent.parent


@dataclass
class Config:
    """All runtime options."""
    input_files: list[str] = field(default_factory=list)
    output_path: str = ""
    title: str = ""
    subtitle: str = ""
    author: str = ""
    date: str = ""
    strip_comments: bool = False


DEFAULT_CONFIG = Config(
    input_files=sorted(
        glob.glob(str(REPO_ROOT / "papers" / "catch-all-collapse" / "paper" / "[0-9][0-9]-*.md"))
    ),
    output_path=str(REPO_ROOT / "papers" / "catch-all-collapse" / "paper" / "catch-all-collapse.md"),
    title="The Catch-All Collapse",
    subtitle="Why Bayesian Epistemology Cannot Be the Logic of Science",
    author="Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)",
    date="2026",
)


# ---------------------------------------------------------------------------
# Core
# ---------------------------------------------------------------------------

def read_and_join_files(paths: list[str]) -> str:
    """Read multiple markdown files and join with double newlines."""
    chunks = []
    for path in paths:
        with open(path, encoding="utf-8") as f:
            content = f.read().rstrip()
        chunks.append(content)
    return "\n\n".join(chunks)


def build_title_block(cfg: Config) -> str:
    """Build a markdown title block from config metadata."""
    lines = []
    if cfg.title:
        lines.append(f"# {cfg.title}")
    if cfg.subtitle:
        lines.append(f"### {cfg.subtitle}")
    if cfg.author or cfg.date:
        parts = []
        if cfg.author:
            parts.append(cfg.author)
        if cfg.date:
            parts.append(cfg.date)
        lines.append("")
        lines.append(" | ".join(parts))
    if lines:
        lines.append("")
        lines.append("---")
    return "\n".join(lines)


def combine(cfg: Config) -> str:
    """Combine input files into a single markdown document."""
    body = read_and_join_files(cfg.input_files)

    title_block = build_title_block(cfg)
    if title_block:
        return title_block + "\n\n" + body
    return body


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Combine numbered markdown sections into a single file.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    p.add_argument(
        "--input", "-i",
        nargs="+",
        metavar="FILE",
        help="Input markdown files (in order). Defaults to catch-all-collapse sections.",
    )
    p.add_argument(
        "--output", "-o",
        metavar="FILE",
        help=f"Output markdown file. Default: {DEFAULT_CONFIG.output_path}",
    )
    p.add_argument("--title", help="Paper title (prepended as # heading).")
    p.add_argument("--subtitle", help="Paper subtitle (prepended as ### heading).")
    p.add_argument("--author", help="Author name(s).")
    p.add_argument("--date", help="Publication date/year.")
    p.add_argument(
        "--no-title-block",
        action="store_true",
        help="Omit the title block — just concatenate sections.",
    )
    return p


def parse_args_into_config(args: argparse.Namespace) -> Config:
    cfg = Config(
        input_files=DEFAULT_CONFIG.input_files[:],
        output_path=DEFAULT_CONFIG.output_path,
        title=DEFAULT_CONFIG.title,
        subtitle=DEFAULT_CONFIG.subtitle,
        author=DEFAULT_CONFIG.author,
        date=DEFAULT_CONFIG.date,
    )
    if args.input:
        cfg.input_files = args.input
    if args.output:
        cfg.output_path = args.output
    if args.title:
        cfg.title = args.title
    if args.subtitle:
        cfg.subtitle = args.subtitle
    if args.author:
        cfg.author = args.author
    if args.date:
        cfg.date = args.date
    if args.no_title_block:
        cfg.title = ""
        cfg.subtitle = ""
        cfg.author = ""
        cfg.date = ""
    return cfg


def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    cfg = parse_args_into_config(args)

    missing = [f for f in cfg.input_files if not os.path.exists(f)]
    if missing:
        print(f"Error: input files not found: {', '.join(missing)}", file=sys.stderr)
        return 1

    if not cfg.input_files:
        print("Error: no input files specified or found.", file=sys.stderr)
        return 1

    print(f"Combining {len(cfg.input_files)} section(s)...")
    for f in cfg.input_files:
        print(f"  {f}")

    output = combine(cfg)

    out_path = Path(cfg.output_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(output + "\n", encoding="utf-8")
    print(f"Written: {cfg.output_path}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
