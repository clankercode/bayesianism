#!/usr/bin/env python3

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass, field
from pathlib import Path


HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
TREE_NODE_RE = re.compile(
    r"^(\s*)- \[([^\]]+)\]\[([^\]]+)\]\[([^\]]+)\]\[([^\]]+)\]\s+(.*)$"
)
SECTION_REF_RE = re.compile(r"^\s*-\s+\[([^\]]+)\]")


@dataclass
class Node:
    node_id: str
    kind: str
    status: str
    provenance: str
    text: str
    line_no: int
    depth: int
    parent_id: str | None = None
    children: list[str] = field(default_factory=list)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check debate tree status/frontier consistency."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="Path to a debate tree markdown file. Defaults to the latest dated tree.",
    )
    return parser.parse_args()


def latest_tree(repo_root: Path) -> Path:
    tree_dir = repo_root / "debate-trees"
    candidates = sorted(tree_dir.glob("[0-9][0-9][0-9][0-9]-*.md"))
    if not candidates:
        raise SystemExit("No dated debate tree files found under debate-trees/.")
    return candidates[-1]


def section_name(raw: str) -> str:
    return raw.strip().lower()


def parse_tree(text: str) -> tuple[dict[str, Node], dict[str, list[str]]]:
    nodes: dict[str, Node] = {}
    sections: dict[str, list[str]] = {}
    current_section = ""
    stack: list[tuple[int, str]] = []

    for line_no, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.rstrip("\n")

        heading_match = HEADING_RE.match(line)
        if heading_match:
            current_section = section_name(heading_match.group(2))
            sections.setdefault(current_section, [])
            continue

        if current_section == "tree":
            node_match = TREE_NODE_RE.match(line)
            if not node_match:
                continue

            indent, node_id, kind, status, provenance, body = node_match.groups()
            depth = len(indent.replace("\t", "  ")) // 2
            node = Node(
                node_id=node_id,
                kind=kind,
                status=status,
                provenance=provenance,
                text=body.strip(),
                line_no=line_no,
                depth=depth,
            )

            if node_id in nodes:
                raise SystemExit(f"Duplicate node ID {node_id!r} on line {line_no}.")

            while stack and stack[-1][0] >= depth:
                stack.pop()
            if stack:
                parent_id = stack[-1][1]
                node.parent_id = parent_id
                nodes[parent_id].children.append(node_id)

            nodes[node_id] = node
            stack.append((depth, node_id))
            continue

        ref_match = SECTION_REF_RE.match(line)
        if ref_match and current_section:
            sections.setdefault(current_section, []).append(ref_match.group(1))

    return nodes, sections


def has_open_descendant(node_id: str, nodes: dict[str, Node]) -> bool:
    for child_id in nodes[node_id].children:
        child = nodes[child_id]
        if child.status == "open" or has_open_descendant(child_id, nodes):
            return True
    return False


def describe(node: Node) -> str:
    return f"{node.node_id} ({node.kind}, {node.status}, line {node.line_no})"


def is_explicitly_decisive_question(node: Node) -> bool:
    text = node.text.lower()
    return "decisive question" in text or "resolution-blocking" in text


def main() -> int:
    args = parse_args()
    repo_root = Path(__file__).resolve().parent.parent
    source_path = Path(args.input).resolve() if args.input else latest_tree(repo_root)
    text = source_path.read_text(encoding="utf-8")
    nodes, sections = parse_tree(text)

    errors: list[str] = []
    warnings: list[str] = []

    frontier_present = "root-resolving frontier" in sections
    frontier_ids = set(sections.get("root-resolving frontier", []))
    secondary_ids = set(sections.get("secondary open questions", []))
    legacy_open_ids = set(sections.get("open leaves requiring work", []))
    categorized_ids = frontier_ids | secondary_ids | legacy_open_ids

    if not frontier_present and not legacy_open_ids:
        warnings.append(
            "Missing `Root-Resolving Frontier` section; checker has less confidence about what resolves the root."
        )

    for section_label, ids in (
        ("Root-Resolving Frontier", frontier_ids),
        ("Secondary Open Questions", secondary_ids),
        ("Open Leaves Requiring Work", legacy_open_ids),
    ):
        for node_id in sorted(ids):
            if node_id not in nodes:
                errors.append(f"{section_label} references unknown node ID {node_id}.")

    for node_id in sorted(frontier_ids):
        node = nodes.get(node_id)
        if node and node.status != "open":
            errors.append(
                f"Root-Resolving Frontier references {describe(node)}, but frontier nodes should be `open`."
            )
        if node and node.kind == "Q" and not is_explicitly_decisive_question(node):
            warnings.append(
                f"Root-Resolving Frontier references {describe(node)}. By the CF standard in this repo, `Q` should only be in the frontier if it is explicitly a decisive question."
            )

    for node_id in sorted(secondary_ids):
        node = nodes.get(node_id)
        if node and node.status not in {"open", "parked"}:
            errors.append(
                f"Secondary Open Questions references {describe(node)}, but secondary entries should be `open` or `parked`."
            )

    for node in nodes.values():
        descendant_open = has_open_descendant(node.node_id, nodes)

        if node.status.startswith("resolved") and descendant_open:
            errors.append(
                f"{describe(node)} is marked resolved but still has open descendants."
            )

        if node.status == "parked" and node.node_id in frontier_ids:
            errors.append(
                f"{describe(node)} is parked but still listed in Root-Resolving Frontier."
            )

        if node.status == "open":
            if node.node_id == "R0":
                continue
            if not descendant_open and node.node_id not in categorized_ids:
                errors.append(
                    f"{describe(node)} is open, has no open descendants, and is not listed in a frontier/open section."
                )

    print(f"Checked {source_path}")
    if warnings:
        print("\nWarnings:")
        for message in warnings:
            print(f"- {message}")

    if errors:
        print("\nErrors:")
        for message in errors:
            print(f"- {message}")
        return 1

    print("\nOK: no status/frontier consistency issues found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
