---
name: debate-map-from-research
description: Create or expand a publication-level debate map by researching citation chains and responds-to relationships. Save results under global-debate-maps/. Use when mapping which publications respond to which across a scholarly debate.
---

# Debate Map From Research

You are responsible for building or extending a global debate map that tracks which publications respond to which across a scholarly debate.

Read these files first:

- `global-debate-maps/README.md`
- `global-debate-maps/TEMPLATE.md`

After editing a map, validate it with:

- `.venv/bin/python tools/check_debate_map.py global-debate-maps/<slug>/index.md`

To render a Mermaid visualization:

- `.venv/bin/python tools/render_debate_map.py global-debate-maps/<slug>/index.md --output global-debate-maps/<slug>/diagram.mmd --html`

## Output Location

Save new debate maps to:

- `global-debate-maps/<slug>/index.md`
- `global-debate-maps/<slug>/notes.md` (research notes, search logs, decision rationale)

## Workflow

1. **Define the debate topic and scope.** State the central question or controversy. Set geographic, temporal, and disciplinary bounds so the map stays tractable.
2. **Identify seed publications (root nodes).** These are the foundational works that launched or defined the debate. Add them to the node registry with full bibliographic details.
3. **Research direct responses for each seed.** For every seed node, find publications that directly respond to it:
   - Citation databases: Google Scholar "Cited by", Semantic Scholar API
   - Bibliography sections of known works in the map
   - Secondary sources: SEP articles, handbooks, review articles
   - Dispatch `literature-researcher` for source assessment when a publication's relevance or quality is unclear
   - Dispatch `academic-resource-finder` to locate full texts of discovered publications
4. **Add discovered publications to the node registry and edges to the edge list.** Record each responds-to relationship with its confidence level (verified, likely, uncertain).
5. **Archive web-native sources.** For each web-native node added (blog posts, forum posts, web pages, tweet threads, etc.), archive the content locally to `global-debate-maps/<slug>/archive/<node-id>.md` using WebFetch. Each archive must include three snapshots per the README conventions: (1) our snapshot (fetched today), (2) Wayback Machine snapshot nearest to publication date, (3) Wayback most recent snapshot. Set `content_verified` based on whether our snapshot matches a near-publication Wayback snapshot. Set the Resource column in the Node Registry to point to the archive file.
6. **Backward expansion.** For each node's bibliography, identify cited works that are part of the debate. Add them as prior nodes (use `stub` status if the text has not been obtained).
7. **Forward expansion.** For each node, search "cited by" to find later responses that are not yet in the map.
8. **Continue until the discovery frontier is exhausted or scope-bounded.** Prefer depth-first: follow one citation chain deep before broadening to new chains.
9. **Run `.venv/bin/python tools/check_debate_map.py global-debate-maps/<slug>/index.md`** to validate the map structure, check for dangling edges, missing required fields, and formatting issues.
10. **Run `.venv/bin/python tools/render_debate_map.py global-debate-maps/<slug>/index.md --output global-debate-maps/<slug>/diagram.mmd --html`** for a Mermaid visualization to inspect the map's structure and identify gaps.
11. **Update "Leaf Nodes" and "Discovery Frontier" sections** so the map clearly shows where further research is needed.
12. **Run the `debate-map-quality-checker` skill** to perform a full audit (structural validation, edge consistency, bibliographic fact-check, resource availability). Fix any critical issues before committing.

## Rules

- Always log searches to `shared/resources/search-log.md`.
- Distinguish edge confidence levels: `verified` (read both publications, confirmed responds-to), `likely` (strong bibliographic evidence but not fully read), `uncertain` (inferred from secondary sources or titles).
- Mark unverified nodes as `stub` (no text obtained, minimal metadata) or `unverified` (metadata present but content not confirmed).
- Prefer depth-first: follow one citation chain deep before broadening to new chains.
- When a publication responds to a specific chapter, record the chapter in the Ref column of the edge list.
- Book-level grouping: books are primary nodes; chapters reference their parent book via the Parent column in the node registry.
- Include ALL media types: books, papers, journal articles, blog posts, forum posts, encyclopedia entries, talks, preprints, etc.
- Do not fabricate citations. If a publication cannot be verified, mark the node as `stub` and note the uncertainty.
- Every citation needs enough detail for a reader to locate it: author, year, title, publisher/journal, and page numbers where applicable.
- Include DOIs, URLs, or other persistent links for every node where available.
- Archive all web-native sources at the time of adding them. Do not defer archiving — URLs can go dead at any time. Always capture both our own snapshot and Wayback Machine snapshots (nearest-to-publication and most-recent). Flag content as `uncertain` if no near-publication Wayback snapshot exists.

## Update Behavior

When extending an existing debate map:

- Preserve existing node IDs; do not renumber or reassign them.
- Keep prior edges unless new evidence shows they are incorrect.
- Add a short entry to the change log in `notes.md`.
- Re-run `.venv/bin/python tools/check_debate_map.py global-debate-maps/<slug>/index.md` after any structural changes.

## Quality Assurance

After creating or significantly expanding a map, invoke the `debate-map-quality-checker` skill to run the full audit battery (structural validation, edge consistency, bibliographic fact-check, resource availability). Fix any critical issues before committing.

## Deliverable

Produce a saved debate map in `global-debate-maps/<slug>/index.md`, not just a chat summary. The map must pass validation and contain a current discovery frontier.
