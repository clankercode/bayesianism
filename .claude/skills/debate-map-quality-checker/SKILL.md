---
name: debate-map-quality-checker
description: Run a comprehensive quality audit on a debate map after creation or expansion. Checks structural validity, data consistency, bibliographic accuracy, and resource availability. Invoke after using debate-map-from-research or debate-map-research-coordinator, or before committing map changes.
---

# Debate Map Quality Checker

Run a multi-pass quality audit on a debate map. This skill should be invoked after any significant map creation or expansion, and before committing changes.

## Prerequisites

- A debate map must exist at `global-debate-maps/<slug>/index.md`
- Read `global-debate-maps/README.md` for conventions and data format

## Workflow

Run these checks in order. The first is fast and mechanical; later checks use subagents for deeper analysis.

### Pass 1: Structural Validation (mechanical)

Run the validation script:

```bash
.venv/bin/python tools/check_debate_map.py global-debate-maps/<slug>/index.md
```

This checks:
- YAML frontmatter (node_count/edge_count match actual)
- Node Registry (ID format, valid status/type values)
- Edge List (valid edge type/confidence values)
- Referential integrity (edge sources/targets exist, parent references resolve)
- Temporal consistency (source year >= target year for direct-reply edges)
- Root/leaf node section consistency
- Duplicate node IDs
- Duplicate edges (same source-target pair)
- Stub audit (counts by status)

**If errors:** Fix before proceeding. Warnings can be addressed later.

### Pass 2: Edge and Data Consistency (subagent)

Dispatch a subagent to check:

1. **Temporal plausibility of ALL edge types** — not just direct-reply. An `extends` edge where source predates target is also suspicious.

2. **Orphan nodes** — nodes with zero edges (neither source nor target). These are disconnected from the graph and may need edges or may be errors.

3. **Sources section completeness** — every node in the registry should have a corresponding entry in the Sources section. Flag any missing.

4. **Bibliographic consistency** — for nodes in both the registry and Sources section, check that year, author, and title match.

5. **Parent column consistency** — every Parent value must reference a container type (book, edited-volume). Chapters must have parents.

6. **URL format check** — URLs should be well-formed (https://, reasonable domain). Flag suspicious URLs.

7. **Edge Evidence quality** — flag edges with empty, very generic, or tautological Evidence text.

### Pass 3: Bibliographic Fact-Check (subagent with web search)

Dispatch a subagent to spot-check ~15 nodes via web search:

- Prioritize nodes with `uncertain` or `likely` confidence edges
- Prioritize lesser-known publications (more likely to have errors)
- Prioritize nodes added by research agents (not well-known canonical works)

For each checked node, verify:
- Publication exists
- Author(s), year, title are correct
- Type is correct (book vs paper vs chapter, etc.)
- Publisher/journal is correct

Flag fabricated or incorrect entries. These are especially important to catch since research agents can hallucinate bibliographic details.

### Pass 4: Resource Availability Audit (subagent)

Dispatch a subagent to assess which source texts are obtainable:

1. Check `shared/resources/` for already-downloaded files
2. Classify each node:
   - **Available:** Already have it, or freely available online (open access, blog post with URL)
   - **Obtainable:** Behind paywall but accessible via standard academic channels
   - **Hard to obtain:** Out of print, no digital version, restricted access
3. For freely available items not yet downloaded, list URLs
4. Prioritize: which texts should be obtained first for edge verification?

5. **Web-native archive audit:** For web-native nodes (types: `blog-post`, `forum-post`, `tweet-thread`, `web-page`):
   - Verify an archive file exists at `global-debate-maps/<slug>/archive/<node-id>.md`
   - Check that the archive has all three snapshot references: our snapshot, Wayback nearest-to-publication, and Wayback most-recent
   - Check `content_verified` field — flag `uncertain` or `no` entries for follow-up
   - Flag any web-native nodes without local archives as needing immediate archiving

6. **Dead URL recovery:** When URLs are found to be dead, attempt recovery before marking as lost:
   - **Wayback Machine:** `https://web.archive.org/web/<url>`
   - **Google Cache:** search for `cache:<url>`
   - **archive.org direct search:** search by URL or title
   - **LessWrong:** search by title (posts are rarely deleted but may be renamed)
   - **curi.us:** check for URL structure changes
   - **Academic papers:** check DOI resolution, publisher URL changes, or preprint servers

The goal is to identify which edges can be verified now vs. which need text acquisition first.

### Pass 5: Render and Inspect (mechanical)

Re-render the diagram:

```bash
.venv/bin/python tools/render_debate_map.py global-debate-maps/<slug>/index.md \
  --output global-debate-maps/<slug>/diagram.mmd --html
```

Open or inspect the HTML to verify:
- Graph is readable (not too cluttered)
- Leaf nodes are highlighted (red border)
- Temporal ordering looks reasonable (earlier works near top)
- No obvious structural anomalies (isolated clusters, missing connections)

## Parallelization

Passes 2, 3, and 4 are independent and should be dispatched as parallel subagents:

```
Agent(name="edge-checker", description="Check edge consistency", ...)
Agent(name="biblio-checker", description="Fact-check bibliography", ...)
Agent(name="resource-checker", description="Audit resource availability", ...)
```

All three run with `run_in_background: true`. Collect results after all complete.

## Output

Compile a quality report with sections for each pass:

```markdown
## Quality Report: <map-name>

### Pass 1: Structural Validation
- Errors: N
- Warnings: N
- [details]

### Pass 2: Data Consistency
- Orphan nodes: [list]
- Missing Sources entries: [list]
- Bibliographic mismatches: [list]
- Weak evidence edges: [list]

### Pass 3: Bibliographic Accuracy
- Nodes checked: N
- Verified correct: N
- Corrections needed: [list]
- Possibly fabricated: [list]

### Pass 4: Resource Availability
- Available now: N
- Obtainable: N
- Hard to obtain: N
- Priority acquisitions: [list]

### Pass 5: Rendering
- Diagram generated: yes/no
- Visual issues: [list]

### Summary
- Critical issues: [list]
- Recommended fixes: [list]
- Next steps for map improvement: [list]
```

Append this report to `global-debate-maps/<slug>/notes.md` or print to stdout.

## When to Use

- After `debate-map-from-research` creates or expands a map
- After `debate-map-research-coordinator` merges parallel research results
- Before committing map changes to git
- Periodically as a map grows to catch accumulated drift

## Rules

- Do not modify the map during the audit — only report findings
- The fixer (human or review-and-fix skill) handles remediation
- Be specific: name node IDs and edge pairs, not vague observations
- Distinguish errors (must fix) from warnings (should fix) from notes (nice to have)
