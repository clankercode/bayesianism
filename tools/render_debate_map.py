#!/usr/bin/env python3

from __future__ import annotations

import argparse
import html
import re
from pathlib import Path


FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n?", re.DOTALL)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
EM_DASH = "\u2014"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Render a debate map to Mermaid diagram (and optional HTML)."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="Path to a debate map index.md. Defaults to latest map.",
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Output .mmd path for Mermaid source.",
    )
    parser.add_argument(
        "--html",
        action="store_true",
        help="Also generate an HTML wrapper alongside the .mmd file.",
    )
    return parser.parse_args()


def latest_map(repo_root: Path) -> Path:
    maps_dir = repo_root / "global-debate-maps"
    candidates = sorted(maps_dir.glob("*/index.md"), key=lambda p: p.stat().st_mtime)
    if not candidates:
        raise SystemExit("No debate maps found under global-debate-maps/.")
    return candidates[-1]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}, text
    frontmatter: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        frontmatter[key.strip()] = value.strip().strip('"')
    return frontmatter, text[match.end():]


def parse_table(text: str, section_name: str) -> list[dict[str, str]]:
    """Parse a markdown table under a ## heading, return list of row dicts."""
    lines = text.splitlines()
    in_section = False
    header: list[str] = []
    rows: list[dict[str, str]] = []

    for line in lines:
        stripped = line.strip()

        heading_match = HEADING_RE.match(stripped)
        if heading_match:
            title = heading_match.group(2).strip().lower()
            in_section = section_name.lower() in title
            if not in_section and header:
                break
            continue

        if not in_section:
            continue

        if not stripped.startswith("|"):
            if header and rows:
                continue
            continue

        cells = [c.strip() for c in stripped.split("|")[1:-1]]

        if not header:
            header = [c.lower() for c in cells]
            continue

        if all(set(c) <= {"-", " ", ":"} for c in cells):
            continue

        row = {}
        for i, cell in enumerate(cells):
            if i < len(header):
                val = cell.strip()
                if val == EM_DASH or val == "—":
                    val = ""
                row[header[i]] = val
        rows.append(row)

    return rows


def sanitize_id(node_id: str) -> str:
    """Make a node ID safe for Mermaid."""
    return node_id.replace("-", "_").replace(".", "_")


def short_label(node: dict[str, str]) -> str:
    """Author (Year) label for a node. Chapters get a short title."""
    authors = node.get("author(s)", "")
    year = node.get("year", "")
    ntype = node.get("type", "")
    if not authors:
        return node.get("id", "?")
    surname = authors.split(",")[0].split(";")[0].strip()
    if "(" in surname:
        surname = surname.split("(")[0].strip()
    base = f"{surname} ({year})"
    if ntype == "chapter":
        title = node.get("title", "").strip("*").strip('"')
        if title:
            # Truncate long chapter titles
            short = title[:40] + "..." if len(title) > 40 else title
            return f"{surname} ({year}): {short}"
    return base


def render_mermaid(
    nodes: list[dict[str, str]],
    edges: list[dict[str, str]],
    title: str,
) -> str:
    """Generate Mermaid source for the debate map."""
    # Identify leaf nodes (no incoming direct-reply edges)
    targets_of_replies: set[str] = set()
    for edge in edges:
        if edge.get("type", "") == "direct-reply":
            targets_of_replies.add(edge.get("target", ""))

    # Identify root nodes (no outgoing direct-reply edges)
    sources_of_replies: set[str] = set()
    for edge in edges:
        if edge.get("type", "") == "direct-reply":
            sources_of_replies.add(edge.get("source", ""))

    # Detect label collisions and disambiguate
    label_counts: dict[str, list[dict[str, str]]] = {}
    for node in nodes:
        label = short_label(node)
        label_counts.setdefault(label, []).append(node)

    def unique_label(node: dict[str, str]) -> str:
        base = short_label(node)
        if len(label_counts.get(base, [])) <= 1:
            return base
        # Disambiguate with short title
        title = node.get("title", "").strip("*").strip('"')
        if title:
            short = title[:30] + "..." if len(title) > 30 else title
            return f"{base}: {short}"
        return f"{base} [{node.get('id', '')}]"

    # Group chapters under parent books
    parent_map: dict[str, list[dict[str, str]]] = {}
    standalone: list[dict[str, str]] = []
    node_ids: set[str] = set()

    for node in nodes:
        nid = node.get("id", "")
        node_ids.add(nid)
        parent = node.get("parent", "")
        if parent:
            parent_map.setdefault(parent, []).append(node)
        else:
            standalone.append(node)

    lines: list[str] = []
    lines.append("graph TD")
    lines.append(f"    %% {title}")
    lines.append("")

    # Emit nodes
    for node in standalone:
        nid = node.get("id", "")
        sid = sanitize_id(nid)
        label = unique_label(node)
        status = node.get("status", "")

        children = parent_map.get(nid, [])
        if children:
            # Subgraph for book + chapters
            lines.append(f"    subgraph {sid}_group[\"{label}\"]")
            lines.append(f"        {sid}[\"{label}\"]")
            for child in children:
                cid = child.get("id", "")
                csid = sanitize_id(cid)
                clabel = unique_label(child)
                lines.append(f"        {csid}[\"{clabel}\"]")
            lines.append("    end")
        else:
            lines.append(f"    {sid}[\"{label}\"]")

    lines.append("")

    # Emit edges
    edge_styles = {
        "direct-reply": "-->",
        "extends": "-.->",
        "indirect-response": "-..->",
        "review": "-->",
        "revision": "==>",
        "contains": "-->",
    }

    def format_edge_label(label: str) -> str:
        """Quote Mermaid edge labels so refs like `(ch.2)` parse reliably."""
        escaped = label.replace("\\", "\\\\").replace('"', '\\"')
        return f'|"{escaped}"|'

    for edge in edges:
        source = edge.get("source", "")
        target = edge.get("target", "")
        etype = edge.get("type", "")

        if source not in node_ids or target not in node_ids:
            continue

        ssid = sanitize_id(source)
        tsid = sanitize_id(target)
        arrow = edge_styles.get(etype, "-->")
        ref = edge.get("ref", "")
        label = etype
        if ref:
            label = f"{etype} ({ref})"

        lines.append(f"    {ssid} {arrow}{format_edge_label(label)} {tsid}")

    lines.append("")

    # Collect styles per node
    node_styles: dict[str, list[str]] = {}

    # Leaf nodes (unanswered) get red border
    for node in nodes:
        nid = node.get("id", "")
        if nid not in targets_of_replies:
            sid = sanitize_id(nid)
            node_styles.setdefault(sid, []).append("stroke:#a63b24")
            node_styles.setdefault(sid, []).append("stroke-width:3px")

    # Stub nodes get dashed border
    for node in nodes:
        if node.get("status", "") == "stub":
            sid = sanitize_id(node.get("id", ""))
            node_styles.setdefault(sid, []).append("stroke-dasharray:5 5")

    # Root nodes get bold blue border
    for node in nodes:
        nid = node.get("id", "")
        if nid not in sources_of_replies:
            sid = sanitize_id(nid)
            node_styles.setdefault(sid, []).append("stroke:#0f766e")
            node_styles.setdefault(sid, []).append("stroke-width:3px")

    # Emit one style line per node
    for sid, props in sorted(node_styles.items()):
        # Deduplicate properties (last wins for same property name)
        seen = {}
        for prop in props:
            key = prop.split(":")[0]
            seen[key] = prop
        lines.append(f"    style {sid} {','.join(seen.values())}")

    return "\n".join(lines)


def render_html(mermaid_source: str, title: str) -> str:
    """Wrap Mermaid source in a standalone HTML page."""
    safe_title = html.escape(title)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{safe_title}</title>
  <style>
    body {{
      margin: 0;
      padding: 2rem;
      font-family: "Avenir Next", "Gill Sans", "Trebuchet MS", sans-serif;
      background: #f4f1ea;
      color: #1f2a33;
    }}
    h1 {{
      font-size: 1.8rem;
      margin-bottom: 0.5rem;
    }}
    .legend {{
      display: flex;
      gap: 1.5rem;
      flex-wrap: wrap;
      margin-bottom: 1.5rem;
      font-size: 0.9rem;
    }}
    .legend-item {{
      display: flex;
      align-items: center;
      gap: 0.4rem;
    }}
    .legend-swatch {{
      width: 1.2rem;
      height: 1.2rem;
      border-radius: 4px;
      border: 2px solid;
    }}
    .swatch-leaf {{ border-color: #a63b24; background: #f6ddd6; }}
    .swatch-root {{ border-color: #0f766e; background: #d8f0eb; }}
    .swatch-stub {{ border-color: #888; background: #eee; border-style: dashed; }}
    .swatch-reply {{ border-color: #333; background: #fff; }}
    .swatch-extends {{ border-color: #333; background: #fff; border-style: dashed; }}
    .diagram-shell {{
      background: #fffdf8;
      border: 1px solid #d8d0c2;
      border-radius: 12px;
      padding: 1rem;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.6);
    }}
    .diagram-toolbar {{
      display: flex;
      align-items: center;
      gap: 0.75rem;
      flex-wrap: wrap;
      padding: 0.25rem 0 1rem;
      font-size: 0.95rem;
    }}
    .diagram-toolbar button {{
      appearance: none;
      border: 1px solid #c6bba9;
      background: #fff;
      color: #1f2a33;
      border-radius: 999px;
      padding: 0.45rem 0.8rem;
      font: inherit;
      cursor: pointer;
    }}
    .diagram-toolbar button:hover {{
      background: #f7f2ea;
    }}
    .zoom-value {{
      min-width: 4.5rem;
      font-variant-numeric: tabular-nums;
    }}
    .diagram-hint {{
      color: #5d5b57;
    }}
    .diagram-viewport {{
      overflow: auto;
      max-height: 75vh;
      border-radius: 10px;
      border: 1px solid #e5ddd0;
      background:
        linear-gradient(90deg, rgba(0, 0, 0, 0.03) 1px, transparent 1px) 0 0 / 24px 24px,
        linear-gradient(rgba(0, 0, 0, 0.03) 1px, transparent 1px) 0 0 / 24px 24px,
        #fff;
    }}
    .diagram-stage {{
      min-width: fit-content;
      min-height: fit-content;
      padding: 1.5rem;
    }}
    .mermaid {{
      text-align: left;
    }}
    .mermaid svg {{
      display: block;
      max-width: none !important;
      height: auto;
    }}
    @media (max-width: 900px) {{
      body {{
        padding: 1rem;
      }}
      h1 {{
        font-size: 1.35rem;
      }}
      .diagram-viewport {{
        max-height: 68vh;
      }}
    }}
  </style>
</head>
<body>
  <h1>{safe_title}</h1>
  <div class="legend">
    <div class="legend-item"><div class="legend-swatch swatch-leaf"></div> Leaf (unanswered)</div>
    <div class="legend-item"><div class="legend-swatch swatch-root"></div> Root node</div>
    <div class="legend-item"><div class="legend-swatch swatch-stub"></div> Stub (minimal metadata)</div>
    <div class="legend-item"><div class="legend-swatch swatch-reply"></div> &#8594; direct-reply</div>
    <div class="legend-item"><div class="legend-swatch swatch-extends"></div> &#8674; extends</div>
  </div>
  <div class="diagram-shell">
    <div class="diagram-toolbar">
      <button type="button" data-zoom-out>Zoom out</button>
      <button type="button" data-zoom-in>Zoom in</button>
      <button type="button" data-zoom-reset>Reset</button>
      <span class="zoom-value" data-zoom-value>100%</span>
      <span class="diagram-hint">Scroll to pan. Shift+wheel scrolls sideways.</span>
    </div>
    <div class="diagram-viewport" data-diagram-viewport>
      <div class="diagram-stage">
        <pre class="mermaid">
{mermaid_source}
        </pre>
      </div>
    </div>
  </div>
  <script type="module">
    import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
    mermaid.initialize({{ startOnLoad: false, theme: 'neutral', flowchart: {{ curve: 'basis' }} }});

    const viewport = document.querySelector('[data-diagram-viewport]');
    const zoomValue = document.querySelector('[data-zoom-value]');
    const zoomInButton = document.querySelector('[data-zoom-in]');
    const zoomOutButton = document.querySelector('[data-zoom-out]');
    const zoomResetButton = document.querySelector('[data-zoom-reset]');

    await mermaid.run({{ querySelector: '.mermaid' }});

    const svg = document.querySelector('.mermaid svg');
    if (!svg) {{
      throw new Error('Mermaid did not render an SVG.');
    }}

    const viewBox = svg.viewBox.baseVal;
    const intrinsicWidth = viewBox && viewBox.width ? viewBox.width : 1600;
    const intrinsicHeight = viewBox && viewBox.height ? viewBox.height : 900;
    let scale = 1;
    let defaultScale = 1;

    const clamp = (value, min, max) => Math.min(max, Math.max(min, value));

    function setScale(nextScale) {{
      const bounded = clamp(nextScale, 0.15, 2);
      const prevWidth = intrinsicWidth * scale;
      const prevHeight = intrinsicHeight * scale;
      const centerX = (viewport.scrollLeft + viewport.clientWidth / 2) / prevWidth;
      const centerY = (viewport.scrollTop + viewport.clientHeight / 2) / prevHeight;

      scale = bounded;
      svg.style.width = `${{intrinsicWidth * scale}}px`;
      svg.style.height = `${{intrinsicHeight * scale}}px`;
      zoomValue.textContent = `${{Math.round(scale * 100)}}%`;

      const nextWidth = intrinsicWidth * scale;
      const nextHeight = intrinsicHeight * scale;
      viewport.scrollLeft = centerX * nextWidth - viewport.clientWidth / 2;
      viewport.scrollTop = centerY * nextHeight - viewport.clientHeight / 2;
    }}

    defaultScale = clamp((viewport.clientWidth / intrinsicWidth) * 3, 0.35, 1);
    setScale(defaultScale);
    viewport.scrollLeft = 0;
    viewport.scrollTop = 0;

    zoomInButton.addEventListener('click', () => setScale(scale * 1.2));
    zoomOutButton.addEventListener('click', () => setScale(scale / 1.2));
    zoomResetButton.addEventListener('click', () => setScale(defaultScale));
  </script>
</body>
</html>
"""


def main() -> None:
    args = parse_args()
    repo_root = Path(__file__).resolve().parent.parent
    source_path = Path(args.input).resolve() if args.input else latest_map(repo_root)
    output_path = Path(args.output).resolve()

    text = source_path.read_text(encoding="utf-8")
    frontmatter, body = parse_frontmatter(text)
    title = frontmatter.get("title", source_path.stem)

    nodes = parse_table(text, "node registry")
    edges = parse_table(text, "edge list")

    if not nodes:
        raise SystemExit("No nodes found in Node Registry table.")

    mermaid_source = render_mermaid(nodes, edges, title)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(mermaid_source, encoding="utf-8")
    print(f"Mermaid: {output_path}")

    if args.html:
        html_path = output_path.with_suffix(".html")
        html_text = render_html(mermaid_source, title)
        html_path.write_text(html_text, encoding="utf-8")
        print(f"HTML:    {html_path}")


if __name__ == "__main__":
    main()
