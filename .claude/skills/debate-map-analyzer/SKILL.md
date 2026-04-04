---
name: debate-map-analyzer
description: Analyze a debate map for unanswered publications, temporal patterns, structural centrality, verification coverage, and debate-tree integration opportunities. Use after a map has been built or expanded to assess completeness and identify research priorities.
---

# Debate Map Analyzer

Analyze an existing debate map to produce insights about the state of a scholarly debate. This skill reads a completed or in-progress debate map and generates a structured report covering gaps, patterns, priorities, and integration opportunities.

## Prerequisites

- A debate map must already exist (with at least an `index.md` and some nodes/edges)
- Read `global-debate-maps/README.md` for map conventions before analyzing
- Run the validation script first: `.venv/bin/python tools/check_debate_map.py global-debate-maps/<slug>/index.md` to ensure the map is well-formed

## Invocation

When invoked, the analyst should:

1. Read the map's `index.md` to understand its scope and structure
2. Read `global-debate-maps/README.md` for conventions
3. Run `.venv/bin/python tools/check_debate_map.py global-debate-maps/<slug>/index.md` and resolve or note any structural issues
4. Perform each of the analysis passes below
5. Present findings in structured markdown sections

## Analysis Passes

### 1. Leaf-Node Analysis

For each publication with no incoming direct-reply edges (i.e., it has not been responded to):

- **Is it genuinely unanswered?** Check whether a response may have been published under a different framing, title, or by authors not yet in the map. Search for the publication title and author names to see if responses exist but were missed during map construction.
- **How significant is the unanswered work?** Classify as:
  - *Foundational* -- high citation count, frequently referenced by other nodes in the map
  - *Substantive* -- makes a real contribution to the debate but is not a landmark work
  - *Peripheral* -- tangential, low-impact, or superseded by later work
- **What would a response need to address?** Summarize the core claim or argument that remains unanswered.
- **Discovery frontier check:** Could a response exist that simply has not been found yet? Note if the leaf node is recent (last 5 years), in a niche venue, or from outside the main disciplinary community.

Output a table:

| Node ID | Title (short) | Year | Significance | Likely genuinely unanswered? | Discovery priority |
|---------|---------------|------|--------------|------------------------------|--------------------|

### 2. Temporal Analysis

Build a timeline of the debate:

- **Publication timeline:** List all nodes by year. Identify clusters of activity and long dormant periods.
- **Long gaps:** Flag any case where >10 years elapsed between a publication and the earliest response to it. Note whether the gap reflects genuine neglect or simply a slow-moving field.
- **Activity periods:** Identify peak periods (e.g., "1975-1985: intense exchange between X and Y") and dormant periods.
- **Current status:** Is the debate active (publications in the last 5 years), dormant (no publications in 10+ years), or settled (a consensus view has emerged)?

Output a timeline summary and a brief narrative of the debate's tempo.

### 3. Structural Analysis

Analyze the graph structure of the map:

- **Central publications:** Identify nodes with the highest total degree (sum of incoming and outgoing edges). These are the hubs of the debate. List the top 5-10 by degree.
- **Bridge publications:** Identify nodes that connect otherwise separate sub-debates. A bridge node, if removed, would disconnect or significantly fragment the graph. These are important for understanding how sub-debates relate.
- **Isolated sub-debates:** Identify clusters of nodes with few or no connections to the main graph. Are these genuinely separate debates, or are connecting edges missing?
- **Cycle detection:** Check for cycles in the reply graph. A reply-to relationship should form a DAG (directed acyclic graph) since responses come after the work they respond to. Any cycle indicates a data error that should be flagged.

Output a structural summary with named nodes.

### 4. Verification Audit

Assess the epistemic quality of the map itself:

- **Node verification coverage:**
  - Count and percentage of nodes marked `verified` vs `stub` vs `unverified`
  - List the highest-degree unverified or stub nodes (these are priorities for verification)
- **Edge confidence coverage:**
  - Count and percentage of edges with `verified` confidence vs `likely` vs `uncertain`
  - List edges with `uncertain` confidence that connect high-degree nodes (these are priorities)
- **Priority verification list:** Rank the top 10 nodes and top 10 edges most in need of verification, weighted by their structural importance (degree, bridging role, etc.)

Output a verification dashboard:

```
Nodes: X verified / Y stub / Z unverified (N total, P% verified)
Edges: A verified / B likely / C uncertain (M total, Q% verified)

Top verification priorities:
1. [node-id] -- stub, degree 8, bridge node
2. [node-id] -- unverified, degree 6
...
```

### 5. Debate-Tree Integration

Check how well the map integrates with the project's debate trees (under `debate-trees/`):

- **Already linked:** Which publications in the map have arguments captured in existing debate trees? Cross-reference the "Debate Tree Links" table in `index.md` (if present) with actual files under `debate-trees/`.
- **Candidates for new debate trees:** Identify publications that would benefit from having their arguments extracted into debate-tree form. Prioritize:
  - High-degree nodes (central to the debate)
  - Nodes with contested edges (where the reply relationship or its characterization is disputed)
  - Nodes making complex multi-step arguments
- **Completeness check:** If the map's `index.md` contains a "Debate Tree Links" table, verify that every entry actually corresponds to an existing debate tree file and that no debate trees exist that are not listed.

Output a list of linked trees and a prioritized list of candidates for new trees.

### 6. Discovery Recommendations

Synthesize findings from all previous passes into actionable next steps:

- **Leaf nodes to check for responses:** Which unanswered publications are most important to verify as genuinely unanswered? (Combine significance from Pass 1 with structural importance from Pass 3.)
- **Stub nodes to expand:** Which stubs are blocking understanding of the debate structure? (High-degree stubs, bridge stubs.)
- **Citation chain gaps:** Are there obvious missing links? For example, if A responds to B and B responds to C, but A does not cite C, is that because A was unaware of C or because C is irrelevant?
- **Missing participants:** Are there known scholars in this debate area whose work does not appear in the map?
- **Recommended searches:** Specific search queries (author names, title keywords, venue names) that would likely fill gaps.

Output a prioritized action list:

```
Priority 1 (map completeness):
- [ ] Search for responses to [node-id] (foundational, 0 incoming edges)
- [ ] Expand stub [node-id] (degree 6, bridge node)

Priority 2 (verification):
- [ ] Verify [node-id] (unverified, degree 5)
- [ ] Verify edge [source]->[target] (uncertain, connects hubs)

Priority 3 (debate-tree integration):
- [ ] Create debate tree for [node-id] (degree 8, complex argument)
```

## Output Format

By default, print the full analysis to stdout as structured markdown.

Conceptually, the analysis could also be appended to the map's `notes.md` file (with a `--output notes` flag concept), but the default is stdout so the caller can review before persisting.

## Guidelines

- **Be specific.** Name nodes by their ID when making observations. Do not say "some nodes are unverified" -- say which ones.
- **Prioritize actionable findings.** A finding that suggests a concrete next step is more valuable than an exhaustive enumeration.
- **Distinguish facts from judgments.** "Node X has degree 8" is a fact. "Node X is probably the most important work in this debate" is a judgment -- flag it as such and explain why.
- **Do not fabricate information.** If you cannot determine whether a response exists, say so. Do not invent citations or relationships.
- **Keep it concise.** The analysis should be thorough but not padded. If a section has no notable findings, say "No notable findings" rather than generating filler.
