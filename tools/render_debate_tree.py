#!/usr/bin/env python3

from __future__ import annotations

import argparse
import html
import re
from pathlib import Path


CHIP_RE = re.compile(r"\[([^\]]+)\]")
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n?", re.DOTALL)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
LIST_RE = re.compile(r"^(\s*)-\s+(.*)$")

CHIP_LABELS = {
    "topic": "Root topic or main claim",
    "D": "Decisive criticism",
    "R": "Reply or rebuttal",
    "S": "Support or explanatory note",
    "Q": "Open question",
    "Alt": "Alternative framing or competing option",
    "open": "Unresolved",
    "resolved-correct": "Accepted as correct",
    "resolved-incorrect": "Answered or rejected",
    "parked": "Intentionally deferred",
    "src": "Directly supported by cited source material",
    "inferred": "Editor synthesis or inference",
    "todo": "Missing support or follow-up needed",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Render a debate tree markdown file to standalone HTML."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="Path to a debate tree markdown file. Defaults to the latest dated tree.",
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Output HTML path.",
    )
    return parser.parse_args()


def latest_tree(repo_root: Path) -> Path:
    tree_dir = repo_root / "debate-trees"
    candidates = sorted(tree_dir.glob("[0-9][0-9][0-9][0-9]-*-*.md"))
    if not candidates:
        raise SystemExit("No dated debate tree files found under debate-trees/.")
    return candidates[-1]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}, text

    frontmatter = {}
    for line in match.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        frontmatter[key.strip()] = value.strip()
    return frontmatter, text[match.end() :]


def resolve_link(base_dir: Path, href: str) -> str:
    if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", href):
        return href
    return (base_dir / href).resolve().as_uri()


def render_chip(token: str, index: int) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", token.lower()).strip("-") or "tag"
    classes = ["chip"]
    title = CHIP_LABELS.get(token)

    if index == 0 and re.search(r"\d", token):
        classes.append("chip-id")
        if title is None:
            if token == "R0":
                title = "Node ID: R0 (root node)"
            else:
                match = re.match(r"^([A-Za-z]+)([0-9].*)$", token)
                if match:
                    prefix = match.group(1)
                    prefix_label = CHIP_LABELS.get(prefix)
                    if prefix_label:
                        title = f"Node ID: {token} ({prefix_label})"
            if title is None and ("/" in token or "." in token):
                title = f"Reference label: {token}"
    else:
        classes.append(f"chip-{slug}")

    title_attr = (
        f' title="{html.escape(title, quote=True)}" aria-label="{html.escape(title, quote=True)}"'
        if title
        else ""
    )
    return f'<span class="{" ".join(classes)}"{title_attr}>{html.escape(token)}</span>'


def render_inline(text: str, base_dir: Path) -> str:
    escaped = html.escape(text, quote=False)

    escaped = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: (
            f'<a href="{html.escape(resolve_link(base_dir, m.group(2)), quote=True)}">'
            f"{m.group(1)}</a>"
        ),
        escaped,
    )
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", escaped)
    return escaped


def render_list_text(text: str, base_dir: Path) -> str:
    match = re.match(r"^((?:\[[^\]]+\])+)\s*(.*)$", text)
    if not match:
        return render_inline(text, base_dir)

    chips = CHIP_RE.findall(match.group(1))
    rest = match.group(2)
    rendered = "".join(render_chip(token, index) for index, token in enumerate(chips))
    if rest:
        rendered += f'<span class="node-text">{render_inline(rest, base_dir)}</span>'
    return rendered


def close_lists(parts: list[str], list_depth: int) -> int:
    while list_depth > 0:
        parts.append("</li></ul>")
        list_depth -= 1
    return list_depth


def render_body(body: str, base_dir: Path) -> str:
    parts: list[str] = []
    paragraph: list[str] = []
    list_depth = 0
    current_section = ""
    current_list_kind = "plain"

    def flush_paragraph() -> None:
        nonlocal paragraph
        if not paragraph:
            return
        text = " ".join(line.strip() for line in paragraph)
        parts.append(f"<p>{render_inline(text, base_dir)}</p>")
        paragraph = []

    for raw_line in body.splitlines():
        line = raw_line.rstrip()

        if not line.strip():
            flush_paragraph()
            continue

        heading_match = HEADING_RE.match(line)
        if heading_match:
            flush_paragraph()
            list_depth = close_lists(parts, list_depth)
            level = len(heading_match.group(1))
            title = heading_match.group(2).strip()
            current_section = title.lower()
            parts.append(
                f'<h{level} id="{re.sub(r"[^a-z0-9]+", "-", current_section).strip("-")}">'
                f"{render_inline(title, base_dir)}</h{level}>"
            )
            continue

        list_match = LIST_RE.match(line)
        if list_match:
            flush_paragraph()
            indent = len(list_match.group(1).replace("\t", "  "))
            target_depth = indent // 2 + 1
            list_kind = "tree" if current_section == "tree" else "plain"

            while list_depth > target_depth:
                parts.append("</li></ul>")
                list_depth -= 1

            if list_depth == target_depth:
                parts.append("</li>")

            while list_depth < target_depth:
                current_list_kind = list_kind
                parts.append(f'<ul class="{current_list_kind} depth-{list_depth + 1}">')
                list_depth += 1

            item_html = render_list_text(list_match.group(2).strip(), base_dir)
            wrapper_class = "node" if current_list_kind == "tree" else "list-item"
            parts.append(f'<li><div class="{wrapper_class}">{item_html}</div>')
            continue

        list_depth = close_lists(parts, list_depth)
        paragraph.append(line)

    flush_paragraph()
    close_lists(parts, list_depth)
    return "\n".join(parts)


def render_meta(frontmatter: dict[str, str], source_path: Path) -> str:
    if not frontmatter:
        return ""

    preferred_keys = ["created", "mode", "status", "scope", "root", "slug"]
    items = []
    for key in preferred_keys:
        value = frontmatter.get(key)
        if not value:
            continue
        items.append(
            "<div class=\"meta-row\">"
            f"<dt>{html.escape(key)}</dt>"
            f"<dd>{html.escape(value)}</dd>"
            "</div>"
        )

    source_uri = source_path.resolve().as_uri()
    items.append(
        "<div class=\"meta-row\">"
        "<dt>source</dt>"
        f'<dd><a href="{html.escape(source_uri, quote=True)}">{html.escape(str(source_path))}</a></dd>'
        "</div>"
    )
    return f"<dl class=\"meta-grid\">{''.join(items)}</dl>"


def render_html(source_path: Path, frontmatter: dict[str, str], body: str) -> str:
    title = frontmatter.get("title") or source_path.stem
    meta = render_meta(frontmatter, source_path)
    content = render_body(body, source_path.parent)

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <style>
    :root {{
      color-scheme: light;
      --bg: #f4f1ea;
      --paper: #fffdf8;
      --ink: #1f2a33;
      --muted: #5d6a72;
      --border: #d8d0c2;
      --accent: #0f766e;
      --accent-soft: #d8f0eb;
      --danger: #a63b24;
      --danger-soft: #f6ddd6;
      --branch-open: rgba(166, 59, 36, 0.55);
      --branch-open-strong: rgba(166, 59, 36, 0.9);
      --branch-muted: rgba(55, 90, 127, 0.22);
      --warning: #8b5e00;
      --warning-soft: #f8e7bc;
      --support: #375a7f;
      --support-soft: #dde8f5;
      --side-support: #1d6b57;
      --side-support-soft: #d9efe8;
      --side-challenge: #8c3a1b;
      --side-challenge-soft: #f5ddd4;
      --side-ambiguous: #5f5b7d;
      --side-ambiguous-soft: #e7e4f6;
      --shadow: 0 18px 50px rgba(34, 44, 58, 0.12);
    }}

    * {{
      box-sizing: border-box;
    }}

    body {{
      margin: 0;
      background:
        radial-gradient(circle at top left, rgba(15, 118, 110, 0.08), transparent 24rem),
        linear-gradient(180deg, #efe9dd 0%, var(--bg) 28%, #f7f4ee 100%);
      color: var(--ink);
      font: 16px/1.6 "Iowan Old Style", "Palatino Linotype", "Book Antiqua", serif;
    }}

    main {{
      max-width: 1120px;
      margin: 0 auto;
      padding: 48px 24px 96px;
    }}

    .hero {{
      display: grid;
      gap: 20px;
      margin-bottom: 28px;
      padding: 28px;
      background: rgba(255, 253, 248, 0.92);
      border: 1px solid rgba(216, 208, 194, 0.9);
      border-radius: 22px;
      box-shadow: var(--shadow);
    }}

    h1, h2, h3 {{
      font-family: "Avenir Next", "Gill Sans", "Trebuchet MS", sans-serif;
      line-height: 1.15;
      letter-spacing: 0.01em;
      margin: 0 0 0.65em;
    }}

    h1 {{
      font-size: clamp(2.2rem, 4vw, 3.6rem);
      margin-bottom: 0.25em;
    }}

    h2 {{
      margin-top: 2rem;
      font-size: 1.5rem;
    }}

    h3 {{
      margin-top: 1.4rem;
      font-size: 1.15rem;
    }}

    p {{
      margin: 0 0 1rem;
      max-width: 78ch;
    }}

    a {{
      color: var(--accent);
    }}

    code {{
      padding: 0.1rem 0.35rem;
      border-radius: 0.35rem;
      background: #edf1f4;
      font-size: 0.95em;
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", monospace;
    }}

    .meta-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 12px;
      margin: 0;
    }}

    .meta-row {{
      margin: 0;
      padding: 12px 14px;
      border-radius: 14px;
      background: #f6f2e9;
      border: 1px solid var(--border);
    }}

    .meta-row dt {{
      font: 600 0.78rem/1.2 "Avenir Next", "Gill Sans", "Trebuchet MS", sans-serif;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--muted);
      margin: 0 0 0.35rem;
    }}

    .meta-row dd {{
      margin: 0;
    }}

    .tree-toolbar {{
      position: sticky;
      top: 0;
      z-index: 10;
      display: flex;
      flex-wrap: wrap;
      gap: 0.7rem;
      margin: 0 0 1.5rem;
      padding: 0.9rem 1rem;
      border: 1px solid var(--border);
      border-radius: 16px;
      background: rgba(255, 253, 248, 0.94);
      backdrop-filter: blur(10px);
      box-shadow: 0 10px 26px rgba(34, 44, 58, 0.08);
    }}

    .tree-toolbar button {{
      appearance: none;
      border: 1px solid rgba(55, 90, 127, 0.18);
      border-radius: 999px;
      background: #fff;
      color: var(--ink);
      font: 600 0.9rem/1 "Avenir Next", "Gill Sans", "Trebuchet MS", sans-serif;
      padding: 0.55rem 0.9rem;
      cursor: pointer;
    }}

    .tree-toolbar button:hover {{
      background: #f5f8fb;
    }}

    ul.plain {{
      margin: 0 0 1rem 1.2rem;
      padding: 0;
    }}

    ul.plain li {{
      margin: 0.45rem 0;
      padding-left: 0.15rem;
    }}

    ul.tree {{
      list-style: none;
      margin: 0;
      padding-left: 1.35rem;
      border-left: 2px solid var(--branch-muted);
    }}

    ul.tree.depth-1 {{
      margin-top: 1rem;
    }}

    ul.tree li {{
      position: relative;
      margin: 0.8rem 0;
    }}

    ul.tree li::before {{
      content: "";
      position: absolute;
      top: 1.1rem;
      left: -1.35rem;
      width: 1rem;
      border-top: 2px solid var(--branch-muted);
    }}

    ul.tree li.open-branch::before {{
      border-top-color: var(--branch-open);
    }}

    ul.tree li.open-branch > ul.tree {{
      border-left-color: var(--branch-open);
    }}

    ul.tree li.open-node::before {{
      border-top-color: var(--branch-open-strong);
    }}

    ul.tree li.open-node > ul.tree {{
      border-left-color: var(--branch-open-strong);
    }}

    .node {{
      display: inline-flex;
      align-items: flex-start;
      gap: 0.65rem;
      max-width: min(100%, 900px);
      padding: 0.85rem 1rem;
      border-radius: 16px;
      background: var(--paper);
      border: 1px solid rgba(216, 208, 194, 0.95);
      border-left: 5px solid rgba(55, 90, 127, 0.22);
      box-shadow: 0 8px 20px rgba(34, 44, 58, 0.08);
    }}

    ul.tree li.side-supports-root > .node {{
      border-left-color: var(--side-support);
    }}

    ul.tree li.side-challenges-root > .node {{
      border-left-color: var(--side-challenge);
    }}

    ul.tree li.side-ambiguous > .node {{
      border-left-color: var(--side-ambiguous);
    }}

    .node-content {{
      flex: 1 1 auto;
      min-width: 0;
    }}

    .branch-toggle {{
      flex: 0 0 auto;
      width: 1.9rem;
      height: 1.9rem;
      margin: 0.05rem 0 0;
      border: 0;
      border-radius: 999px;
      background: #edf1f4;
      color: #32414d;
      font: 700 1rem/1 "Avenir Next", "Gill Sans", "Trebuchet MS", sans-serif;
      cursor: pointer;
    }}

    .branch-toggle:hover {{
      background: #dfe7ee;
    }}

    .chip {{
      display: inline-block;
      margin: 0 0.35rem 0.35rem 0;
      padding: 0.18rem 0.5rem;
      border-radius: 999px;
      font: 700 0.76rem/1 "Avenir Next", "Gill Sans", "Trebuchet MS", sans-serif;
      letter-spacing: 0.03em;
      background: #edf1f4;
      color: #32414d;
      vertical-align: middle;
    }}

    .chip-id {{
      background: #22333b;
      color: #fff;
    }}

    .chip-topic,
    .chip-alt {{
      background: var(--support-soft);
      color: var(--support);
    }}

    .chip-d,
    .chip-open {{
      background: var(--danger-soft);
      color: var(--danger);
    }}

    .chip-r,
    .chip-resolved-correct {{
      background: var(--accent-soft);
      color: var(--accent);
    }}

    .chip-s,
    .chip-src {{
      background: #ece8ff;
      color: #5c4fb0;
    }}

    .chip-q,
    .chip-todo,
    .chip-parked,
    .chip-resolved-incorrect,
    .chip-inferred {{
      background: var(--warning-soft);
      color: var(--warning);
    }}

    .node-text {{
      display: inline;
      font-size: 1rem;
    }}

    .side-badge {{
      display: inline-block;
      margin: 0 0.45rem 0.45rem 0;
      padding: 0.18rem 0.55rem;
      border-radius: 999px;
      font: 700 0.72rem/1 "Avenir Next", "Gill Sans", "Trebuchet MS", sans-serif;
      letter-spacing: 0.03em;
      vertical-align: middle;
    }}

    .side-badge.side-supports-root {{
      background: var(--side-support-soft);
      color: var(--side-support);
    }}

    .side-badge.side-challenges-root {{
      background: var(--side-challenge-soft);
      color: var(--side-challenge);
    }}

    .side-badge.side-ambiguous {{
      background: var(--side-ambiguous-soft);
      color: var(--side-ambiguous);
    }}

    .side-badge.side-root {{
      background: #e8edf2;
      color: #32414d;
    }}

    ul.tree li.collapsed > ul.tree {{
      display: none;
    }}

    ul.tree li.has-children > .node {{
      border-color: rgba(55, 90, 127, 0.2);
    }}

    ul.tree li.resolved-branch > .node {{
      background: #f8f8f6;
    }}

    .tree-toolbar[hidden] {{
      display: none;
    }}

    @media (max-width: 720px) {{
      main {{
        padding: 28px 14px 72px;
      }}

      .hero {{
        padding: 18px;
        border-radius: 18px;
      }}

      .node {{
        padding: 0.75rem 0.85rem;
      }}
    }}
  </style>
</head>
<body>
  <main>
    <section class="hero">
      <div>
        <h1>{html.escape(title)}</h1>
        <p>Rendered from the Markdown debate tree source for easier browsing.</p>
      </div>
      {meta}
    </section>
    <article>
      <section class="tree-toolbar" id="tree-toolbar" hidden>
        <button type="button" data-tree-action="collapse-resolved">Collapse Resolved</button>
        <button type="button" data-tree-action="expand-all">Expand All</button>
        <button type="button" data-tree-action="collapse-all">Collapse All</button>
      </section>
      {content}
    </article>
  </main>
  <script>
    (() => {{
      const treeRoots = Array.from(document.querySelectorAll('ul.tree.depth-1'));
      if (treeRoots.length === 0) {{
        return;
      }}

      const toolbar = document.getElementById('tree-toolbar');
      if (toolbar) {{
        toolbar.hidden = false;
      }}

      const treeItems = Array.from(document.querySelectorAll('ul.tree li'));

      function setCollapsed(item, collapsed) {{
        item.classList.toggle('collapsed', collapsed);
        const toggle = item.querySelector(':scope > .node > .branch-toggle');
        if (toggle) {{
          toggle.textContent = collapsed ? '+' : '−';
          toggle.setAttribute('aria-expanded', collapsed ? 'false' : 'true');
          toggle.setAttribute('title', collapsed ? 'Expand branch' : 'Collapse branch');
        }}
      }}

      treeItems.forEach((item) => {{
        const node = item.querySelector(':scope > .node');
        const childTree = item.querySelector(':scope > ul.tree');
        if (!node || !childTree) {{
          return;
        }}

        item.classList.add('has-children');
        if (node.querySelector('.chip-resolved-correct, .chip-resolved-incorrect')) {{
          item.classList.add('resolved-branch');
        }}

        const content = document.createElement('div');
        content.className = 'node-content';
        while (node.firstChild) {{
          content.appendChild(node.firstChild);
        }}

        const toggle = document.createElement('button');
        toggle.type = 'button';
        toggle.className = 'branch-toggle';
        toggle.addEventListener('click', (event) => {{
          event.stopPropagation();
          setCollapsed(item, !item.classList.contains('collapsed'));
        }});

        node.appendChild(toggle);
        node.appendChild(content);
        setCollapsed(item, false);
      }});

      const resolvedBranches = treeItems.filter((item) => item.classList.contains('resolved-branch'));
      const collapsibleItems = treeItems.filter((item) => item.classList.contains('has-children'));

      function nodeKind(node) {{
        const chips = Array.from(node.querySelectorAll(':scope .chip'));
        for (const chip of chips) {{
          if (chip.classList.contains('chip-id')) {{
            continue;
          }}
          const text = chip.textContent.trim();
          if (['topic', 'D', 'R', 'S', 'Q', 'Alt'].includes(text)) {{
            return text;
          }}
        }}
        return '';
      }}

      function inferRootChildSide(item) {{
        const node = item.querySelector(':scope > .node');
        const kind = node ? nodeKind(node) : '';
        const text = (node?.querySelector('.node-text')?.textContent || '').trim().toLowerCase();

        if (kind === 'D') {{
          return 'side-challenges-root';
        }}
        if (kind === 'R' || kind === 'S' || kind === 'Q') {{
          return 'side-supports-root';
        }}
        if (kind === 'Alt') {{
          if (text.startsWith('yes')) {{
            return 'side-supports-root';
          }}
          if (text.startsWith('no')) {{
            return 'side-challenges-root';
          }}
          return 'side-ambiguous';
        }}
        return 'side-ambiguous';
      }}

      function toggleSide(side) {{
        if (side === 'side-supports-root') {{
          return 'side-challenges-root';
        }}
        if (side === 'side-challenges-root') {{
          return 'side-supports-root';
        }}
        return side;
      }}

      function deriveChildSide(parentSide, kind) {{
        if (kind === 'D' || kind === 'Alt') {{
          return toggleSide(parentSide);
        }}
        if (kind === 'R' || kind === 'S' || kind === 'Q') {{
          return parentSide;
        }}
        return parentSide;
      }}

      function sideLabel(side) {{
        if (side === 'side-supports-root') {{
          return 'Supports root';
        }}
        if (side === 'side-challenges-root') {{
          return 'Challenges root';
        }}
        if (side === 'side-root') {{
          return 'Root node';
        }}
        return 'Ambiguous side';
      }}

      function applySide(item, side) {{
        item.classList.remove('side-root', 'side-supports-root', 'side-challenges-root', 'side-ambiguous');
        item.classList.add(side);

        const node = item.querySelector(':scope > .node');
        if (!node) {{
          return;
        }}

        let badge = node.querySelector(':scope > .node-content > .side-badge');
        if (!badge) {{
          badge = document.createElement('span');
          badge.className = 'side-badge';
          const content = node.querySelector(':scope > .node-content');
          if (content) {{
            content.prepend(badge);
          }}
        }}

        badge.className = `side-badge ${{side}}`;
        badge.textContent = sideLabel(side);
        badge.title = sideLabel(side);
      }}

      function markOpenBranches(item) {{
        const node = item.querySelector(':scope > .node');
        const childItems = Array.from(item.querySelectorAll(':scope > ul.tree > li'));
        const selfOpen = Boolean(node && node.querySelector('.chip-open'));
        const descendantOpen = childItems.some((child) => markOpenBranches(child));
        const leadsToOpen = selfOpen || descendantOpen;

        item.classList.toggle('open-node', selfOpen);
        item.classList.toggle('open-branch', leadsToOpen);
        return leadsToOpen;
      }}

      treeRoots.forEach((root) => {{
        Array.from(root.children).forEach((item) => {{
          if (item.matches('li')) {{
            applySide(item, 'side-root');
            markOpenBranches(item);
          }}
        }});
      }});

      function assignSides(item, parentSide) {{
        const children = Array.from(item.querySelectorAll(':scope > ul.tree > li'));
        children.forEach((child) => {{
          const childNode = child.querySelector(':scope > .node');
          const kind = childNode ? nodeKind(childNode) : '';
          const side =
            parentSide === 'side-root'
              ? inferRootChildSide(child)
              : deriveChildSide(parentSide, kind);
          applySide(child, side);
          assignSides(child, side);
        }});
      }}

      treeRoots.forEach((root) => {{
        Array.from(root.children).forEach((item) => {{
          if (item.matches('li')) {{
            assignSides(item, 'side-root');
          }}
        }});
      }});

      document.querySelectorAll('[data-tree-action]').forEach((button) => {{
        button.addEventListener('click', () => {{
          const action = button.getAttribute('data-tree-action');
          if (action === 'collapse-resolved') {{
            resolvedBranches.forEach((item) => setCollapsed(item, true));
          }} else if (action === 'expand-all') {{
            collapsibleItems.forEach((item) => setCollapsed(item, false));
          }} else if (action === 'collapse-all') {{
            collapsibleItems.forEach((item) => setCollapsed(item, true));
          }}
        }});
      }});
    }})();
  </script>
</body>
</html>
"""


def main() -> None:
    args = parse_args()
    repo_root = Path(__file__).resolve().parent.parent
    source_path = Path(args.input).resolve() if args.input else latest_tree(repo_root)
    output_path = Path(args.output).resolve()

    text = source_path.read_text(encoding="utf-8")
    frontmatter, body = parse_frontmatter(text)
    html_text = render_html(source_path, frontmatter, body)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html_text, encoding="utf-8")
    print(output_path)


if __name__ == "__main__":
    main()
