---
name: debate-map-research-coordinator
description: Orchestrate parallel research agents to systematically expand a debate map by following citation chains, searching databases, and verifying responds-to relationships. Use when a map needs significant expansion beyond what a single agent can efficiently research.
---

# Debate Map Research Coordinator

## Overview

You are the coordinator ("foreman") for parallel debate map expansion. Your job is to read an existing debate map, identify the discovery frontier and stub nodes, break the expansion work into independent research assignments, dispatch 2-4 parallel research agents, collect and merge their results, validate the merged map, and report what was found and what remains.

You do NOT do the research yourself. You plan, dispatch, collect, merge, and validate.

## When to Use

- A debate map has a large discovery frontier (5+ nodes to investigate)
- Multiple independent citation chains need to be followed simultaneously
- A map needs stub nodes expanded across different publication domains
- The scope of expansion work exceeds what one agent can do in a single session
- You want to search multiple source categories (academic, blog, multimedia) in parallel

When NOT to use:
- The map only needs 1-2 nodes expanded (use `debate-map-from-research` directly)
- You are creating a brand new map from scratch (use `debate-map-from-research` first to establish the seed, then coordinate expansion)
- The expansion work is all within a single citation chain (one agent is sufficient)

## Required Background

Before using this skill, read:
- `global-debate-maps/README.md` -- data format, node/edge conventions, terminology
- `global-debate-maps/TEMPLATE.md` -- starting template for maps
- The specific debate map you are expanding: `global-debate-maps/<slug>/index.md`
- The map's research notes: `global-debate-maps/<slug>/notes.md`

Related skills:
- **debate-map-from-research** -- single-agent map building (the worker skill)
- **literature-researcher** -- source assessment and summarization
- **academic-resource-finder** -- locating and downloading publications

## Process Overview

```dot
digraph coordinator {
    rankdir=TB;
    node [shape=box, style=rounded];

    read_map [label="1. Read current map\nIdentify frontier\nand stubs"];
    plan [label="2. Plan assignments\n(independent, non-overlapping)"];
    dispatch [label="3. Dispatch 2-4\nresearch agents\n(parallel)"];
    collect [label="4. Collect results\nfrom all agents"];
    merge [label="5. Merge results\nResolve conflicts"];
    validate [label="6. Run validation\n(check_debate_map.py)"];
    update [label="7. Update frontier\nand leaf nodes"];
    report [label="8. Report findings\nand next steps"];

    read_map -> plan;
    plan -> dispatch;
    dispatch -> collect;
    collect -> merge;
    merge -> validate;
    validate -> update;
    update -> report;
}
```

## Step 1: Read the Current Map

Read `global-debate-maps/<slug>/index.md` and extract:

1. **Discovery Frontier** -- nodes listed as candidates for expansion
2. **Stub nodes** -- entries in the Node Registry with `Status = stub`
3. **Leaf nodes** -- nodes that no later work responds to (unanswered frontier of the debate)
4. **Existing node IDs** -- the full set, so workers do not rediscover known nodes
5. **Scope** -- what is in and out of scope for this map

Also read `global-debate-maps/<slug>/notes.md` for:
- Prior search logs (which sources have already been searched)
- Decision rationale for prior inclusions/exclusions
- Known gaps flagged for future research

## Step 2: Plan Research Assignments

Break the expansion work into 2-4 independent assignments. Each assignment must be:

- **Scoped to a specific node, citation chain, or source category.** Example: "Research all works that cite popper-1934 in the context of induction" or "Expand backward from salmon-1967's bibliography."
- **Independent of other assignments.** Two agents should not be researching the same publication or citation chain. If chains overlap (e.g., a publication responds to two different works in the map), assign the overlapping node to exactly one agent and note the boundary.
- **Bounded.** Each agent gets 1-3 specific research questions, not open-ended exploration. Example questions:
  - "Find all direct responses to [node X] published between 1970-1990"
  - "Expand [node Y]'s bibliography: which cited works belong in this map?"
  - "Search LessWrong and curi.us for blog posts responding to [node Z]"
  - "Verify stub nodes [A, B, C]: obtain full bibliographic details and confirm existence"

### Assignment types

| Type | Description | Typical scope |
|------|-------------|---------------|
| **Forward citation** | Find works that cite a specific node | 1 node, all databases |
| **Backward bibliography** | Expand a node's reference list into the map | 1 node's bibliography |
| **Source-category sweep** | Search a specific platform for all debate-relevant works | 1-2 platforms, map-wide |
| **Stub verification** | Verify and expand stub nodes | 3-5 stub nodes |
| **Temporal gap-fill** | Find works from a specific period that are underrepresented | 1 decade, all sources |
| **Author deep-dive** | Find all works by a specific author relevant to the debate | 1 author, all works |

### Overlap prevention

Before dispatching, verify no two assignments overlap:
- List the target nodes for each assignment
- List the source categories each assignment will search
- If two assignments might discover the same publication, assign it to one and instruct the other to skip it
- Record the assignment boundaries in notes.md

## Step 3: Dispatch Research Agents

Dispatch 2-4 agents using the Agent tool with `run_in_background: true` and named via the `name` parameter. Never dispatch more than 4 agents at once (resource management).

### Agent dispatch pattern

```
Agent(name="researcher-popper-responses",
      description="Research responses to Popper 1934",
      prompt="<full prompt>",
      run_in_background=true)

Agent(name="researcher-salmon-chain",
      description="Research Salmon 1967 citation chain",
      prompt="<full prompt>",
      run_in_background=true)

Agent(name="researcher-blog-sweep",
      description="Search blogs for responses to problem of induction",
      prompt="<full prompt>",
      run_in_background=true)
```

After all agents complete, use SendMessage to follow up if needed (e.g., to ask for clarification on an ambiguous result, or to request a worker search an additional source it missed).

### Research agent prompt template

Each worker agent receives a prompt with these sections:

```
You are a research agent expanding a debate map. Your task is narrowly scoped:
do exactly what is described below and return structured results.

Before producing any results, read `global-debate-maps/README.md` for map conventions,
data format, and edge type definitions.

## Your assignment
[Specific scope: "Research all responses to [node X]" or "Expand backward
from [node Y]'s bibliography" or "Search [platform] for works on [topic]"]

## Research questions (answer all)
1. [Specific question]
2. [Specific question]
3. [Specific question]

## Current map context
The map already contains these nodes (do NOT rediscover them):
[Paste full list of existing node IDs with author-year for recognition]

## Scope boundaries
- In scope: [what to include]
- Out of scope: [what to skip]
- If you encounter a work that seems relevant but is outside your assignment
  scope, note it in your "leads for other agents" section rather than
  researching it yourself.

## Skills to use
- Use the `literature-researcher` skill for source assessment and summarization
- Use the `academic-resource-finder` skill to locate full texts and verify
  bibliographic details
- Use web search for citation databases, blogs, and multimedia platforms

## Source categories to search
[List specific sources from the categories below, tailored to this assignment]

## Web-native sources
For any web-native sources discovered (blog posts, forum posts, web pages, tweet
threads, etc.), include the full URL and note that archiving is required. The
coordinator will handle archiving after merge.

## Output format
Return your results as follows:

### New Nodes
| ID | Author(s) | Year | Title | Type | Status | Resource | URL | Parent |
|----|-----------|------|-------|------|--------|----------|-----|--------|
[One row per discovered publication, following the map's node registry format]

### New Edges
| Source | Target | Ref | Type | Evidence | Confidence |
|--------|--------|-----|------|----------|------------|
[One row per discovered responds-to relationship]

### Search Log
For every search performed, record:
- Source searched (e.g., "Google Scholar", "PhilPapers", "LessWrong")
- Query used
- Date
- Results found (count and brief description)
- Relevant results added to map (list by ID)

### Leads for Other Agents
[List any relevant-looking works that fall outside your assignment scope]

### Notes
[Any contextual observations, uncertainties, or recommendations]
```

## Step 4: Collect Results

Wait for all dispatched agents to complete. For each agent's results:

1. Confirm the output follows the expected format (node table + edge table + search log)
2. Note any warnings, uncertainties, or leads flagged by the agent
3. If an agent's output is malformed or incomplete, use SendMessage to request clarification or re-run

## Step 5: Merge Results

Merge all agents' results into the existing map. This is the coordinator's most important responsibility -- consistency.

### Merge protocol

1. **Collect all new nodes** from all agents into a single candidate list.
2. **Check for duplicate node IDs.** The same publication may have been discovered by multiple agents (despite overlap prevention). Resolution:
   - If both agents found the same work, keep the entry with more complete metadata.
   - Prefer `verified` status over `unverified` over `stub`.
   - If metadata conflicts (e.g., different years or titles), investigate and pick the correct one. Flag unresolvable conflicts for manual review.
3. **Check for duplicate edges.** If two agents independently discovered the same responds-to relationship, keep the one with higher confidence and more specific evidence.
4. **Check for contradictory edges.** If one agent says A responds to B and another says A does NOT respond to B (or says the relationship is different), flag for manual review. Do not silently discard either claim.
5. **Validate node ID format.** Ensure all new IDs follow the `surname-year` convention and do not collide with existing IDs.
6. **Insert new nodes** into the Node Registry in chronological order (by year).
7. **Insert new edges** into the Edge List.
8. **Update frontmatter counts.** Recalculate `node_count` and `edge_count`.
9. **Append search logs** to `shared/resources/search-log.md`.
10. **Archive web-native sources.** After merging new web-native nodes (blog posts, forum posts, web pages, tweet threads, etc.), archive their content locally to `global-debate-maps/<slug>/archive/<node-id>.md`. Each archive must include three snapshots per README conventions: (1) our snapshot (fetched today), (2) Wayback Machine snapshot nearest to publication date, (3) Wayback most recent snapshot. Set `content_verified` based on whether snapshots match. Update the Resource column to point to the archive file.

### Conflict resolution hierarchy

| Priority | Condition | Action |
|----------|-----------|--------|
| 1 | Both agents agree | Accept |
| 2 | One agent has verified status, other has stub/unverified | Accept verified |
| 3 | Agents disagree on metadata (year, title) | Investigate; accept the one supported by more sources |
| 4 | Agents disagree on edge existence | Flag for manual review; include both claims as notes |
| 5 | Agents disagree on edge type | Accept the more specific type; note the disagreement |

## Step 6: Validate

Run the map validator after merging:

```bash
.venv/bin/python tools/check_debate_map.py global-debate-maps/<slug>/index.md
```

If the validator reports errors:
- Fix structural issues (dangling edges, duplicate IDs, missing required fields)
- Re-run validation until it passes
- Record any issues that required judgment calls in notes.md

If the validator script does not yet exist, perform manual validation:
- Every edge's Source and Target must exist in the Node Registry
- No duplicate node IDs
- All required columns are present
- Node IDs follow the `surname-year` convention

## Step 7: Update Frontier and Leaf Nodes

After merging:

1. **Recalculate Leaf Nodes.** A leaf node is any node in the Node Registry that does not appear as a Target in any edge. Update the Leaf Nodes section.
2. **Update Discovery Frontier.** Remove entries that were successfully expanded. Add any new leads discovered by the agents (from their "Leads for Other Agents" sections). Each frontier entry should note what kind of expansion is needed.
3. **Update Leaf Analysis.** For significant leaf nodes, note whether the debate appears to have ended (no further responses expected) or whether responses likely exist but have not yet been found.

## Step 8: Report

Produce a summary for the user covering:

1. **Agents dispatched:** How many, what each researched
2. **Nodes added:** Count and highlights (most significant discoveries)
3. **Edges added:** Count and highlights
4. **Stubs expanded:** Which stubs were verified or remain stubs
5. **Conflicts resolved:** Any duplicate or contradictory findings and how they were handled
6. **Validation status:** Pass/fail and any issues fixed
7. **Updated frontier:** What remains to be researched
8. **Recommended next round:** Which frontier items should be prioritized in the next coordination round

## Source Categories to Search

Research agents should be directed to search across ALL relevant media types. Assign different agents to different source categories when possible to maximize coverage.

### Academic databases
- **Google Scholar** -- broadest coverage, "Cited by" for forward citation chains
- **Semantic Scholar** -- API access, citation graphs, open access links
- **PhilPapers** -- philosophy-specific, many preprints uploaded by authors
- **JSTOR** -- historical journal articles, especially pre-2000
- **Web of Science / Scopus** -- citation indices (if accessible)

### Preprint servers
- **arXiv** -- math, physics, CS, some philosophy of science
- **PhilSci-Archive** -- philosophy of science preprints, free full text
- **SSRN** -- social science, some philosophy

### Blog and online platforms
- **curi.us** -- Critical Rationalism and Critical Fallibilism content
- **criticalfallibilism.com** -- CF-specific content
- **LessWrong** -- rationalist community discussions of Bayesianism, epistemology
- **Personal academic blogs** -- many philosophers maintain blogs with substantive arguments
- **Medium** -- occasional philosophy content

### Encyclopedia and reference works
- **Stanford Encyclopedia of Philosophy (SEP)** -- authoritative survey articles with extensive bibliographies
- **Internet Encyclopedia of Philosophy (IEP)** -- similar to SEP, different coverage
- **Routledge Encyclopedia of Philosophy** -- behind paywall but comprehensive

### Multimedia
- **YouTube** -- talks, lectures, debates, conference presentations
- **Podcast platforms** -- philosophy podcasts (e.g., Philosophy Bites, The Partially Examined Life)
- **Conference proceedings** -- published talk abstracts and papers

### Forum and discussion archives
- **Critical Rationalism forum** -- forum discussions with substantive arguments
- **Philosophy forums** (e.g., PhilForum, r/philosophy) -- occasionally substantive
- **Twitter/X threads** -- where substantive arguments between philosophers appear
- **Usenet archives** (via Google Groups) -- historical philosophy discussions

### Books and monographs
- **Publisher catalogs** (Oxford, Cambridge, Springer, Routledge)
- **Library catalogs** (WorldCat, Library of Congress)
- **Book review journals** -- reviews as nodes in the map

## Session Tracking

The coordinator maintains a record of what has been searched so that future coordination rounds do not duplicate effort.

### In notes.md, maintain these sections:

```markdown
## Search Coverage Log

### Session: YYYY-MM-DD

#### Agents dispatched
- [agent-name]: [assignment summary]

#### Sources searched
| Source | Scope | Query/Method | Results |
|--------|-------|--------------|---------|
| Google Scholar | "Cited by" for popper-1934 | Cited by link | 47 results, 12 relevant |
| LessWrong | "problem of induction" search | Site search | 8 posts, 3 relevant |

#### Nodes added this session
[list of node IDs]

#### Frontier items resolved
[list of frontier items that were investigated]

#### Frontier items remaining
[list of items still needing investigation]

#### Known gaps
[areas where searches returned nothing but more might exist]
```

This log prevents future sessions from re-searching the same sources with the same queries. When starting a new coordination round, always read the existing log first.

## Key Rules

1. **Search ALL media types, not just academic publications.** Blog posts, talks, forum threads, and encyclopedia entries are all valid debate map nodes if they contain substantive arguments.
2. **Log everything to `shared/resources/search-log.md`.** Every search query, every source checked, every result found or not found.
3. **Never dispatch more than 4 agents at once.** This is a resource management constraint. If the frontier is large, run multiple coordination rounds.
4. **Each agent gets 1-3 specific research questions.** No open-ended exploration. Specificity prevents wasted effort and makes results easier to merge.
5. **Merge results carefully.** The coordinator is responsible for the consistency of the final map. Never blindly append agent results without checking for duplicates and conflicts.
6. **Preserve existing node IDs.** Never renumber or reassign IDs that are already in the map. New nodes get new IDs.
7. **Update frontmatter counts after every merge.** The `node_count` and `edge_count` in the YAML frontmatter must match the actual tables.
8. **Run validation after every merge.** Do not consider a round complete until the map passes validation.
9. **Record decisions in notes.md.** When you resolve a conflict, exclude a candidate node, or make a judgment call, record why.
10. **Do not fabricate citations.** If an agent returns a node that cannot be verified, keep it as a `stub` and note the uncertainty. Do not invent bibliographic details.

## Example Coordination Round

Suppose the map `global-debate-maps/problem-of-induction/index.md` has:
- 15 existing nodes
- 4 stub nodes: `stove-1986`, `miller-1994`, `watkins-1984`, `okasha-2001`
- Discovery frontier: "Follow citations from salmon-1967", "Search for responses to howson-2000", "Check curi.us for posts on induction"

The coordinator would:

1. Read the map and notes.md
2. Plan 3 assignments:
   - Agent 1: Forward citation search for salmon-1967 (Google Scholar, Semantic Scholar)
   - Agent 2: Forward citation search for howson-2000 + verify stubs stove-1986 and miller-1994
   - Agent 3: Blog/forum sweep -- search curi.us, criticalfallibilism.com, LessWrong for posts on the problem of induction + verify stubs watkins-1984 and okasha-2001
3. Dispatch all 3 agents with full prompts including existing node IDs and scope
4. Collect results: Agent 1 found 6 new nodes and 8 edges; Agent 2 found 3 new nodes, 5 edges, and verified both stubs; Agent 3 found 4 blog posts and 2 forum threads, verified 1 stub (watkins-1984 confirmed), 1 stub remains (okasha-2001 needs library access)
5. Merge: 1 duplicate found (both Agent 1 and Agent 2 discovered the same response paper); resolved by keeping Agent 2's more complete entry
6. Validate: passes after fixing one dangling edge (typo in a node ID)
7. Update frontier: remove completed items, add 3 new leads from agents
8. Report to user

## Checklist

- [ ] Read current map and notes.md before planning
- [ ] Verify all assignments are independent (no overlapping scope)
- [ ] Each agent has 1-3 specific research questions
- [ ] No more than 4 agents dispatched
- [ ] Each agent prompt includes the full existing node ID list
- [ ] All agent results collected and reviewed
- [ ] Duplicates and conflicts resolved with documented reasoning
- [ ] New nodes and edges merged into the map
- [ ] Frontmatter counts updated
- [ ] Validation passes (`.venv/bin/python tools/check_debate_map.py global-debate-maps/<slug>/index.md`)
- [ ] Leaf Nodes section updated
- [ ] Discovery Frontier updated (completed items removed, new leads added)
- [ ] Search logs appended to `shared/resources/search-log.md`
- [ ] Session tracking updated in notes.md
- [ ] Report produced with findings and next-step recommendations
- [ ] Quality audit run via `debate-map-quality-checker` skill (or at minimum Passes 1-2)
