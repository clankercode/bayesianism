# Global Debate Maps

This folder is the repo home for publication-level discussion graphs that track how works respond to each other across a debate's history.

## What A Debate Map Is

A debate map is a directed acyclic graph (DAG) where nodes are publications and edges are responds-to relationships. Unlike a debate tree, which tracks argument-level structure within a single discussion, a debate map tracks the bibliographic structure of an entire intellectual conversation across years or decades.

Key differences from debate trees:

- **Nodes are publications**, not individual claims or criticisms. A node is a book, paper, chapter, blog post, letter, review, or other published work.
- **Edges are responds-to relationships**, not parent-child replies. An edge says "this work responds to that work" and records where in the source the response occurs.
- **The graph is a DAG, not a tree.** A single paper can respond to multiple earlier works, and multiple later works can respond to the same source. Multiple root nodes are normal.
- **The structure is historical and bibliographic.** The graph reflects the actual publication history of a debate, not an idealized logical structure.

A debate map answers the question: "Who said what, when, in response to whom?" A debate tree answers: "What are the decisive criticisms of this claim and are they answered?"

Both are useful. A debate map gives the lay of the land. A debate tree drills into the argument structure at specific nodes.

## Core Terms

- `node`: one publication or identifiable work (book, paper, chapter, blog post, etc.).
- `edge`: a responds-to relationship between two nodes. Directed: from the responding work to the work it responds to.
- `root node`: a work that does not respond to any earlier node in the map. Often the founding text of a debate or an independent contribution that others later respond to. A map typically has multiple roots.
- `leaf node`: a work that no later node in the map targets with a `direct-reply` edge. Leaves represent the current unanswered frontier of the debate.
- `stub`: a node known to exist but not yet fully verified or described. Stubs have enough information to identify the work (author, year, approximate title) but may lack complete bibliographic details.
- `discussion graph`: the full DAG of nodes and edges for a given debate topic.
- `DAG`: directed acyclic graph. Edges point backward in time (from response to source), and no cycles are possible because a work cannot respond to something published after it.
- `discovery frontier`: the set of works known to exist but not yet incorporated into the map. These are candidates for expansion.

## Data Format

Each debate map is stored as a single Markdown file with YAML frontmatter, containing two flat tables as the core data structure.

### Node Registry

The Node Registry lists every publication in the map.

| Column | Description |
|--------|-------------|
| ID | Unique identifier. Convention: `surname-year` (e.g., `popper-1934`). Use `-chN` suffix for chapters (e.g., `popper-1934-ch1`). Use letter suffix for disambiguation when an author has multiple works in one year (e.g., `popper-1934a`, `popper-1934b`). |
| Author(s) | Author name(s), last name first for the primary author. |
| Year | Publication year. Use `n.d.` if unknown. |
| Title | Full title. Use *italics* for book and journal titles. |
| Type | One of: `book`, `paper`, `chapter`, `letter`, `review`, `blog-post`, `forum-post`, `tweet-thread`, `talk`, `video`, `podcast`, `preprint`, `encyclopedia-entry`, `edited-volume`, `thesis`, `lecture-notes`, `web-page`. |
| Status | One of: `verified` (bibliographic details confirmed), `unverified` (details not yet checked), `stub` (known to exist but incomplete), `disputed` (existence or attribution contested). |
| Resource | Local file path if the work has been downloaded, or `---` if not available locally. |
| URL | DOI, permalink, or other stable URL. `---` if none known. |
| Parent | For chapters or sections of a larger work, the ID of the containing work (e.g., a chapter node lists its book's ID here). `---` for top-level works. |

### Edge List

The Edge List records every responds-to relationship.

| Column | Description |
|--------|-------------|
| Source | ID of the responding work (the later publication). |
| Target | ID of the work being responded to (the earlier publication). |
| Ref | Where in the Source the response occurs: chapter, section, page range, or paragraph. Use `general` if the entire work is a response. |
| Type | One of: `direct-reply` (explicitly addresses the target), `extends` (builds on the target without disagreeing), `indirect-response` (responds to the same question without citing the target), `review` (a review of the target), `revision` (a later edition or revision of the target), `contains` (the source contains the target, e.g., edited volume contains a chapter). |
| Evidence | Brief note on why this edge exists: a quote, citation, or description of the connection. |
| Confidence | One of: `verified` (the source explicitly cites or names the target), `likely` (strong circumstantial evidence of a response relationship), `uncertain` (plausible but not confirmed). |

## Working Rules

### Book-Level Grouping

Books are entered as a single book-level node. Individual chapters get their own nodes only when they are independently relevant to the debate (e.g., a specific chapter that another author responds to). Chapter nodes use the `-chN` suffix and set their Parent column to the book's ID.

### Chapter Metadata on Edges

When a response targets a specific chapter of a book, the edge's Target should be the chapter node if one exists, or the book node with the Ref column specifying the chapter. Prefer creating a chapter node when multiple edges point to the same chapter.

### Stub Expansion

Stubs are placeholders. When expanding a stub into a full node, update its Status from `stub` to `unverified` or `verified`, fill in missing columns, and add any newly discovered edges. Record the expansion in the Change Log.

### Backward Citation Expansion

When adding a new node, check its bibliography or reference list for works that should also be in the map. Add them as stubs if they are relevant to the debate's scope. This is the primary mechanism for growing the map.

## Media Types Supported

Debate maps can include any type of published work. The Type column in the Node Registry accommodates:

- Traditional academic: `book`, `paper`, `chapter`, `letter`, `review`, `preprint`, `encyclopedia-entry`, `edited-volume`, `thesis`, `lecture-notes`
- Online: `blog-post`, `forum-post`, `tweet-thread`, `web-page`
- Multimedia: `talk`, `video`, `podcast`

The key requirement is that the work is identifiable and citable. Informal conversations, private correspondence, and unpublished manuscripts should generally be excluded unless they are widely known and referenced in the debate.

## Repo Format

Each debate map lives in its own subfolder:

```
global-debate-maps/<slug>/index.md
```

The slug should be a lowercase hyphenated description of the debate topic (e.g., `popper-induction`, `bayesian-catch-all`, `problem-of-old-evidence`).

Use [TEMPLATE.md](TEMPLATE.md) as the default starting point for new maps.

## Integration with Debate Trees

A debate map and a debate tree serve different purposes. The map shows which publications exist and how they relate. The tree drills into the argument structure.

Each debate map includes a `Debate Tree Links` section that connects map nodes to corresponding debate trees in `debate-trees/`. The table records:

| Column | Description |
|--------|-------------|
| Map Node | The node ID in this debate map. |
| Debate Tree | Path to the debate tree file in `debate-trees/`. |
| Debate Node(s) | Specific node(s) in the debate tree that correspond to this map node. |
| Notes | Brief explanation of the connection. |

When a debate tree is created to analyze arguments from a specific publication, add a row here. When a debate map node is identified as needing deeper argument-level analysis, that is a signal to create or extend a debate tree.

## Rendering

To render a debate map as an interactive or static graph:

```bash
.venv/bin/python tools/render_debate_map.py global-debate-maps/<slug>/index.md --output global-debate-maps/<slug>/diagram.mmd --html
```

This produces a Mermaid diagram and optional HTML wrapper. Nodes are labeled with author (year) and styled by status: red border = leaf (unanswered), teal border = root, dashed border = stub. Edges are styled by type: solid arrows for direct-reply, dashed for extends, double for revision.

## Validation

To check a debate map for structural problems (dangling edges, missing IDs, duplicate nodes, malformed rows):

```bash
.venv/bin/python tools/check_debate_map.py global-debate-maps/<slug>/index.md
```

This reports errors and warnings without modifying the file.

## Archiving Web-Native Sources

Web-native sources (blog posts, forum posts, web pages, tweet threads, etc.) are ephemeral and can disappear at any time. All web-native nodes must be archived locally when they are added to a map.

- **Archive location:** `global-debate-maps/<slug>/archive/<node-id>.md`
- **Resource column:** The Resource column in the Node Registry should point to the archive file (e.g., `archive/smith-2019.md`).
- **Archive at add time:** Archive the content when adding the node. Do not defer archiving — URLs can go dead at any time.

### Content Verification via Multiple Snapshots

URLs can redirect to changed content. We cannot trust that what we see today is what was originally published. To verify, each archive file should capture up to three snapshots:

1. **Our snapshot** — the content fetched today (always captured)
2. **Wayback snapshot nearest to publication date** — the closest archived version to when the work was published. This is the ground truth for what the author originally wrote.
3. **Wayback most recent snapshot** — the latest archived version, to detect if content has been modified since publication.

If the nearest-to-publication and most-recent Wayback snapshots differ, keep both Wayback URLs — the content may have been revised. If no Wayback snapshot exists near the publication date, flag `content_verified: uncertain`.

### Archive File Format

```markdown
---
title: "Original Title of the Post"
source_url: https://example.com/original-url
snapshot_date: YYYY-MM-DD
wayback_nearest: https://web.archive.org/web/YYYYMMDD/... (YYYY-MM-DD)
wayback_recent: https://web.archive.org/web/YYYYMMDD/... (YYYY-MM-DD)
content_verified: yes | no | uncertain
notes: "e.g., Wayback nearest and recent snapshots match; content appears unchanged"
---

[Main text content of the source, converted to markdown]
```

**`content_verified` values:**
- `yes` — our snapshot matches a Wayback snapshot near the publication date
- `no` — content has detectably changed since publication (note what changed)
- `uncertain` — no Wayback snapshot near publication date; we have today's content but can't confirm it's original

## Finding Dead URLs

When a URL is found to be dead:

1. **Wayback Machine:** `https://web.archive.org/web/<url>`
2. **Google Cache:** search for `cache:<url>`
3. **archive.org direct search:** search by URL or title at archive.org
4. **LessWrong:** posts are rarely deleted but may be renamed; search by title
5. **curi.us:** check if URL structure changed (the site has been reorganized over time)
6. **Academic papers:** check DOI resolution, publisher URL changes, or preprint servers (arXiv, PhilSci-Archive, SSRN)
