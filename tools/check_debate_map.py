#!/usr/bin/env python3

from __future__ import annotations

import argparse
import os
import re
from dataclasses import dataclass, field
from pathlib import Path


# ---------------------------------------------------------------------------
# Regex helpers
# ---------------------------------------------------------------------------

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
NODE_ID_RE = re.compile(r"^[a-z][a-z0-9-]*$")

VALID_NODE_STATUSES = {"verified", "unverified", "stub", "disputed"}
VALID_NODE_TYPES = {
    "book",
    "paper",
    "chapter",
    "letter",
    "review",
    "blog-post",
    "forum-post",
    "tweet-thread",
    "talk",
    "video",
    "podcast",
    "preprint",
    "encyclopedia-entry",
    "edited-volume",
    "thesis",
    "lecture-notes",
    "web-page",
}
VALID_EDGE_TYPES = {
    "direct-reply",
    "extends",
    "indirect-response",
    "review",
    "revision",
    "contains",
}
VALID_EDGE_CONFIDENCE = {"verified", "likely", "uncertain"}


# ---------------------------------------------------------------------------
# Data classes
# ---------------------------------------------------------------------------


@dataclass
class MapNode:
    node_id: str
    authors: str
    year: str
    title: str
    node_type: str
    status: str
    resource: str = ""
    url: str = ""
    parent: str = ""
    line_no: int = 0


@dataclass
class MapEdge:
    source: str
    target: str
    ref: str
    edge_type: str
    evidence: str
    confidence: str
    line_no: int = 0


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Check debate map consistency.")
    parser.add_argument(
        "input",
        nargs="?",
        help="Path to debate map index.md. Defaults to latest map.",
    )
    return parser.parse_args()


def latest_map(repo_root: Path) -> Path:
    map_dir = repo_root / "global-debate-maps"
    candidates = list(map_dir.glob("*/index.md"))
    if not candidates:
        raise SystemExit("No debate map index.md files found under global-debate-maps/.")
    # Pick the most recently modified file.
    candidates.sort(key=lambda p: p.stat().st_mtime)
    return candidates[-1]


# ---------------------------------------------------------------------------
# YAML frontmatter (regex-based, no PyYAML)
# ---------------------------------------------------------------------------


def parse_frontmatter(text: str) -> dict[str, str]:
    """Parse YAML frontmatter into a flat str->str dict (no nested values)."""
    m = FRONTMATTER_RE.match(text)
    if not m:
        return {}
    raw = m.group(1)
    result: dict[str, str] = {}
    for line in raw.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        result[key] = value
    return result


# ---------------------------------------------------------------------------
# Table parsing
# ---------------------------------------------------------------------------


def _is_separator_row(cells: list[str]) -> bool:
    """Return True if every cell looks like a separator (----, :---:, etc.)."""
    for c in cells:
        stripped = c.strip().strip(":")
        if not stripped:
            continue
        if not all(ch == "-" for ch in stripped):
            return False
    return True


def _cell_value(raw: str) -> str:
    """Clean a table cell: strip whitespace, treat em-dash as empty."""
    v = raw.strip()
    if v in ("\u2014", "—", "--", ""):
        return ""
    # Strip surrounding italics markers.
    if v.startswith("*") and v.endswith("*") and not v.startswith("**"):
        v = v[1:-1]
    return v


def parse_markdown_table(lines: list[str]) -> list[dict[str, str]]:
    """Parse a markdown table given as a list of lines.

    Returns a list of row dicts keyed by lower-cased header names.
    """
    # Find header row (first row starting with |).
    header_line: str | None = None
    header_idx: int = -1
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("|") and "|" in stripped[1:]:
            header_line = stripped
            header_idx = i
            break

    if header_line is None:
        return []

    headers = [h.strip().lower() for h in header_line.strip("|").split("|")]

    rows: list[dict[str, str]] = []
    for line in lines[header_idx + 1 :]:
        stripped = line.strip()
        if not stripped.startswith("|"):
            # Skip blank lines within table.
            continue
        cells = [_cell_value(c) for c in stripped.strip("|").split("|")]
        if _is_separator_row(cells):
            continue
        row: dict[str, str] = {}
        for j, header in enumerate(headers):
            row[header] = cells[j] if j < len(cells) else ""
        rows.append(row)

    return rows


# ---------------------------------------------------------------------------
# Section extraction
# ---------------------------------------------------------------------------


def extract_sections(text: str) -> dict[str, list[str]]:
    """Split the file into sections keyed by normalised heading text.

    Each value is the list of raw lines in that section (excluding the heading
    itself).
    """
    sections: dict[str, list[str]] = {}
    current_key: str | None = None
    for raw_line in text.splitlines():
        m = HEADING_RE.match(raw_line)
        if m:
            current_key = m.group(2).strip().lower()
            sections.setdefault(current_key, [])
            continue
        if current_key is not None:
            sections[current_key] = sections.get(current_key, [])
            sections[current_key].append(raw_line)
    return sections


def extract_section_ids(lines: list[str]) -> set[str]:
    """Pull node IDs listed in a bullet-list or backtick-code section.

    Recognises patterns like:
      - `popper-1963` ...
      - popper-1963 ...
      - **popper-1963**: ...
    """
    ids: set[str] = set()
    for line in lines:
        stripped = line.strip()
        if not stripped.startswith("-"):
            continue
        content = stripped.lstrip("-").strip()
        # Strip optional leading backtick wrapper.
        if content.startswith("`") and "`" in content[1:]:
            content = content[1 : content.index("`", 1)]
        # Strip optional bold wrapper (**id** or **id**:).
        elif content.startswith("**") and "**" in content[2:]:
            content = content[2 : content.index("**", 2)]
        else:
            content = content.split()[0] if content else ""
        content = content.strip("`").strip().rstrip(":")
        if content and NODE_ID_RE.match(content):
            ids.add(content)
    return ids


# ---------------------------------------------------------------------------
# Validators
# ---------------------------------------------------------------------------


def validate_node_id(node_id: str, line_no: int) -> list[str]:
    """Return a list of errors for a single node ID."""
    errors: list[str] = []
    if not NODE_ID_RE.match(node_id):
        errors.append(
            f"Line {line_no}: Node ID '{node_id}' is invalid "
            "(must be lowercase, start with a letter, contain only letters/digits/hyphens)."
        )
    return errors


def parse_year(raw: str) -> int | None:
    """Try to extract a 4-digit year from a string like '1963' or '~1970'."""
    m = re.search(r"\b(\d{4})\b", raw)
    return int(m.group(1)) if m else None


# ---------------------------------------------------------------------------
# Main logic
# ---------------------------------------------------------------------------


def main() -> int:
    args = parse_args()
    repo_root = Path(__file__).resolve().parent.parent
    source_path = Path(args.input).resolve() if args.input else latest_map(repo_root)
    text = source_path.read_text(encoding="utf-8")

    errors: list[str] = []
    warnings: list[str] = []

    # ------------------------------------------------------------------
    # 1. Frontmatter
    # ------------------------------------------------------------------
    fm = parse_frontmatter(text)
    if not fm:
        warnings.append("No YAML frontmatter found.")

    # ------------------------------------------------------------------
    # 2. Sections
    # ------------------------------------------------------------------
    sections = extract_sections(text)

    # ------------------------------------------------------------------
    # 3. Node Registry
    # ------------------------------------------------------------------
    node_lines = sections.get("node registry", [])
    node_rows = parse_markdown_table(node_lines)

    nodes: dict[str, MapNode] = {}
    seen_ids: set[str] = set()

    required_node_cols = {"id", "author(s)", "year", "title", "type", "status"}

    for i, row in enumerate(node_rows):
        # Rough line number estimate: not exact, but useful for messages.
        line_no = i + 1  # relative to table start

        raw_keys = set(row.keys())
        missing_cols = required_node_cols - raw_keys
        if missing_cols and i == 0:
            errors.append(
                f"Node Registry table is missing required column(s): {', '.join(sorted(missing_cols))}."
            )

        node_id = row.get("id", "").strip()
        if not node_id:
            errors.append(f"Node Registry row {i + 1}: missing ID.")
            continue

        # Duplicate check.
        if node_id in seen_ids:
            errors.append(f"Duplicate node ID '{node_id}' in Node Registry.")
        seen_ids.add(node_id)

        # ID format.
        errors.extend(validate_node_id(node_id, line_no))

        # Status.
        status = row.get("status", "").strip().lower()
        if status and status not in VALID_NODE_STATUSES:
            errors.append(
                f"Node '{node_id}': invalid status '{status}'. "
                f"Must be one of: {', '.join(sorted(VALID_NODE_STATUSES))}."
            )

        # Type.
        node_type = row.get("type", "").strip().lower()
        if node_type and node_type not in VALID_NODE_TYPES:
            errors.append(
                f"Node '{node_id}': invalid type '{node_type}'. "
                f"Must be one of: {', '.join(sorted(VALID_NODE_TYPES))}."
            )

        node = MapNode(
            node_id=node_id,
            authors=row.get("author(s)", ""),
            year=row.get("year", ""),
            title=row.get("title", ""),
            node_type=node_type,
            status=status,
            resource=row.get("resource", ""),
            url=row.get("url", ""),
            parent=row.get("parent", ""),
            line_no=line_no,
        )
        nodes[node_id] = node

    # ------------------------------------------------------------------
    # 4. Edge List
    # ------------------------------------------------------------------
    edge_lines = sections.get("edge list", [])
    edge_rows = parse_markdown_table(edge_lines)

    edges: list[MapEdge] = []

    required_edge_cols = {"source", "target", "ref", "type", "evidence", "confidence"}

    for i, row in enumerate(edge_rows):
        line_no = i + 1

        raw_keys = set(row.keys())
        missing_cols = required_edge_cols - raw_keys
        if missing_cols and i == 0:
            errors.append(
                f"Edge List table is missing required column(s): {', '.join(sorted(missing_cols))}."
            )

        source = row.get("source", "").strip()
        target = row.get("target", "").strip()
        edge_type = row.get("type", "").strip().lower()
        confidence = row.get("confidence", "").strip().lower()

        if not source:
            errors.append(f"Edge List row {i + 1}: missing Source.")
            continue
        if not target:
            errors.append(f"Edge List row {i + 1}: missing Target.")
            continue

        # Type.
        if edge_type and edge_type not in VALID_EDGE_TYPES:
            errors.append(
                f"Edge '{source}' -> '{target}': invalid type '{edge_type}'. "
                f"Must be one of: {', '.join(sorted(VALID_EDGE_TYPES))}."
            )

        # Confidence.
        if confidence and confidence not in VALID_EDGE_CONFIDENCE:
            errors.append(
                f"Edge '{source}' -> '{target}': invalid confidence '{confidence}'. "
                f"Must be one of: {', '.join(sorted(VALID_EDGE_CONFIDENCE))}."
            )

        edge = MapEdge(
            source=source,
            target=target,
            ref=row.get("ref", ""),
            edge_type=edge_type,
            evidence=row.get("evidence", ""),
            confidence=confidence,
            line_no=line_no,
        )
        edges.append(edge)

    # ------------------------------------------------------------------
    # 4b. Duplicate edge detection
    # ------------------------------------------------------------------
    seen_edges: dict[tuple[str, str, str], int] = {}
    for edge in edges:
        key = (edge.source, edge.target, edge.edge_type)
        seen_edges[key] = seen_edges.get(key, 0) + 1
    for (src, tgt, etype), count in sorted(seen_edges.items()):
        if count > 1:
            warnings.append(
                f"Duplicate edge: '{src}' -> '{tgt}' ({etype}) appears {count} times."
            )

    # ------------------------------------------------------------------
    # 5. Referential integrity
    # ------------------------------------------------------------------
    node_id_set = set(nodes.keys())

    for edge in edges:
        if edge.source not in node_id_set:
            errors.append(
                f"Edge '{edge.source}' -> '{edge.target}': "
                f"source '{edge.source}' not found in Node Registry."
            )
        if edge.target not in node_id_set:
            errors.append(
                f"Edge '{edge.source}' -> '{edge.target}': "
                f"target '{edge.target}' not found in Node Registry."
            )

    for node in nodes.values():
        if node.parent and node.parent not in node_id_set:
            errors.append(
                f"Node '{node.node_id}': parent '{node.parent}' not found in Node Registry."
            )

    # ------------------------------------------------------------------
    # 6. Temporal consistency
    # ------------------------------------------------------------------
    for edge in edges:
        if edge.edge_type != "direct-reply":
            continue
        src_node = nodes.get(edge.source)
        tgt_node = nodes.get(edge.target)
        if src_node is None or tgt_node is None:
            continue
        src_year = parse_year(src_node.year)
        tgt_year = parse_year(tgt_node.year)
        if src_year is not None and tgt_year is not None:
            if src_year < tgt_year:
                warnings.append(
                    f"Temporal: direct-reply edge '{edge.source}' ({src_year}) -> "
                    f"'{edge.target}' ({tgt_year}): source year is earlier than target year."
                )

    # ------------------------------------------------------------------
    # 7. Root / leaf consistency
    # ------------------------------------------------------------------
    # ROOT nodes = nodes that are NOT the Source of any direct-reply edge
    # LEAF nodes = nodes that are NOT the Target of any direct-reply edge
    direct_reply_sources: set[str] = set()
    direct_reply_targets: set[str] = set()
    for edge in edges:
        if edge.edge_type == "direct-reply":
            direct_reply_sources.add(edge.source)
            direct_reply_targets.add(edge.target)

    computed_roots = node_id_set - direct_reply_sources
    computed_leaves = node_id_set - direct_reply_targets

    # Parse listed root / leaf sections.
    root_section_ids = extract_section_ids(sections.get("root nodes", []))
    if root_section_ids or "root nodes" in sections:
        missing_roots = computed_roots - root_section_ids
        extra_roots = root_section_ids - computed_roots
        for nid in sorted(missing_roots):
            warnings.append(
                f"Node '{nid}' is a computed root (no outgoing direct-reply edges) "
                "but is not listed in Root Nodes section."
            )
        for nid in sorted(extra_roots):
            warnings.append(
                f"Node '{nid}' is listed in Root Nodes section but has outgoing "
                "direct-reply edges (not a root)."
            )

    leaf_section_key = None
    for key in ("leaf nodes", "leaf nodes (unanswered)"):
        if key in sections:
            leaf_section_key = key
            break
    if leaf_section_key is not None:
        leaf_section_ids = extract_section_ids(sections[leaf_section_key])
    else:
        leaf_section_ids = set()

    if leaf_section_ids or leaf_section_key is not None:
        missing_leaves = computed_leaves - leaf_section_ids
        extra_leaves = leaf_section_ids - computed_leaves
        for nid in sorted(missing_leaves):
            warnings.append(
                f"Node '{nid}' is a computed leaf (no incoming direct-reply edges) "
                "but is not listed in Leaf Nodes section."
            )
        for nid in sorted(extra_leaves):
            warnings.append(
                f"Node '{nid}' is listed in Leaf Nodes section but has incoming "
                "direct-reply edges (not a leaf)."
            )

    # ------------------------------------------------------------------
    # 8. Frontmatter count checks
    # ------------------------------------------------------------------
    fm_node_count = fm.get("node_count", "")
    fm_edge_count = fm.get("edge_count", "")
    if fm_node_count:
        try:
            expected_nodes = int(fm_node_count)
            if expected_nodes != len(nodes):
                warnings.append(
                    f"Frontmatter node_count ({expected_nodes}) does not match "
                    f"actual node count ({len(nodes)})."
                )
        except ValueError:
            warnings.append(f"Frontmatter node_count '{fm_node_count}' is not an integer.")
    if fm_edge_count:
        try:
            expected_edges = int(fm_edge_count)
            if expected_edges != len(edges):
                warnings.append(
                    f"Frontmatter edge_count ({expected_edges}) does not match "
                    f"actual edge count ({len(edges)})."
                )
        except ValueError:
            warnings.append(f"Frontmatter edge_count '{fm_edge_count}' is not an integer.")

    # ------------------------------------------------------------------
    # 9. Stub audit
    # ------------------------------------------------------------------
    status_counts: dict[str, int] = {}
    for node in nodes.values():
        s = node.status if node.status else "(empty)"
        status_counts[s] = status_counts.get(s, 0) + 1

    # ------------------------------------------------------------------
    # 10. Sources ordering
    # ------------------------------------------------------------------
    source_lines = sections.get("sources", [])
    if source_lines:
        # Collect entry lines (bullet items only).
        source_entries: list[str] = []
        for line in source_lines:
            stripped = line.strip()
            if stripped.startswith("- "):
                source_entries.append(stripped)

        def _normalize_surname(entry: str) -> str:
            """Extract and normalize the first author's surname from a Sources entry.

            Handles:
              - "Surname, I. (Year)..."       → surname
              - "Surname, I. & Other, J. ..." → surname (before first comma)
              - "SingleName (Year)..."        → singlename
            Normalization: lowercase, strip hyphens and apostrophes.
            """
            # Strip the leading "- ".
            text = entry[2:].strip()
            # Take the part before the first "(" to get author string.
            before_paren = text.split("(")[0].strip() if "(" in text else text
            # If there's a comma, the surname is before the first comma.
            if "," in before_paren:
                surname = before_paren.split(",")[0].strip()
            else:
                # Single name or "FirstName LastName" — take the whole thing
                # (most sources here use "Surname, I." format; single-name
                # entries like "Liron" are treated as the full surname).
                surname = before_paren.strip()
            # Normalize: lowercase, remove hyphens and apostrophes.
            surname = surname.lower().replace("-", "").replace("'", "")
            return surname

        # Check 1: Alphabetical order by normalised surname.
        prev_surname: str | None = None
        prev_entry_short: str = ""
        for entry in source_entries:
            surname = _normalize_surname(entry)
            if prev_surname is not None and surname < prev_surname:
                # Truncate entry text for readable warning.
                short = entry[:80] + ("..." if len(entry) > 80 else "")
                warnings.append(
                    f"Sources alphabetical order: '{surname}' sorts before "
                    f"'{prev_surname}' — entry out of order: {short}"
                )
            prev_surname = surname
            prev_entry_short = entry

        # Check 2: Chronological order within the same first author.
        prev_alpha_surname: str | None = None
        prev_year: int | None = None
        for entry in source_entries:
            surname = _normalize_surname(entry)
            year = parse_year(entry)
            if (
                surname == prev_alpha_surname
                and year is not None
                and prev_year is not None
                and year < prev_year
            ):
                short = entry[:80] + ("..." if len(entry) > 80 else "")
                warnings.append(
                    f"Sources chronological order within author '{surname}': "
                    f"year {year} follows year {prev_year} — entry out of order: {short}"
                )
            prev_alpha_surname = surname
            prev_year = year

    # ------------------------------------------------------------------
    # Output
    # ------------------------------------------------------------------
    print(f"Checked {source_path}")

    if warnings:
        print(f"\nWarnings ({len(warnings)}):")
        for msg in warnings:
            print(f"  WARN: {msg}")

    if errors:
        print(f"\nErrors ({len(errors)}):")
        for msg in errors:
            print(f"  ERROR: {msg}")

    # Summary.
    verified = status_counts.get("verified", 0)
    stubs = status_counts.get("stub", 0)
    unverified = status_counts.get("unverified", 0)
    disputed = status_counts.get("disputed", 0)
    print(
        f"\n{len(nodes)} nodes, {len(edges)} edges, "
        f"{stubs} stubs, {verified} verified"
    )
    if unverified:
        print(f"  ({unverified} unverified, {disputed} disputed)")

    if errors:
        return 1

    print("\nOK: no consistency issues found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
