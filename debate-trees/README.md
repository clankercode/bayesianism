# Debate Trees

This folder is the repo home for debate trees inspired by Critical Fallibilism (CF) and its Critical Rationalist (CR) lineage.

Authoritative sources consistently use the spelling `Critical Fallibilism`, not `Critical Falliblism`.

## What A Debate Tree Is

A debate tree is a tree-shaped map of a discussion. The root is the topic or main claim. Child nodes reply to their parent. Leaf nodes are the current unanswered edge of the discussion.

In CF terms, the key use of a debate tree is to track decisive criticism clearly enough that unresolved problems stay visible instead of getting buried in prose.

Useful source material:

- https://www.elliottemple.com/essays/discussion-trees
- https://criticalfallibilism.com/what-nodes-go-in-debate-trees-and-other-debate-tree-questions/
- https://criticalfallibilism.com/organized-writing-based-on-a-tree/
- https://curi.us/2441-tree-state-of-the-critical-rationalism-debate
- https://criticalfallibilism.com/
- https://iep.utm.edu/karl-popper-critical-ratiotionalism/

## Core Terms

- `root`: the overall topic, question, or claim under evaluation.
- `node`: one item in the tree. A node can be a claim, criticism, question, explanation, or comment.
- `child`: a reply to a parent node.
- `leaf`: a node with no reply yet.
- `group`: a node plus descendants that together make one larger argument.
- `decisive criticism`: a criticism that, if correct, refutes its parent.
- `strict debate tree`: a tree that keeps only decisive criticisms.
- `working tree`: a practical tree that may include decisive and non-decisive material, but labels the difference clearly.

## Working Rules

- Prefer one idea per node.
- Split compound claims into smaller nodes when disagreement or confusion appears.
- Use children only for replies to the parent.
- Preserve important failed arguments instead of deleting them. Mark them resolved or refuted.
- Do not gatekeep arguments out of the tree just because they seem weak. Add them, then answer or mark them.
- Keep decisive and non-decisive material visibly distinct.
- If a relationship needs explanation, add a node explaining the relationship instead of hiding the logic in prose.
- If the tree gets broad and messy, work one subtree at a time.
- If many leaves repeat the same pattern, collapse them into one pattern-level node and link the repeated instances in notes.

## Recommended Repo Format

Small trees should be saved as one Markdown file:

- `debate-trees/YYYY-MM-DD-slug.md`

Large trees should get a folder:

- `debate-trees/slug/index.md`
- `debate-trees/slug/subtree-<name>.md`
- optional rendered artifacts such as `diagram.svg` or `diagram.pdf`

The primary artifact should stay human-editable Markdown. Rendered diagrams are optional extras, not the source of truth.

## Rendering

To render the latest dated debate tree to HTML and open it in a browser or desktop viewer:

```bash
scripts/show-debate-tree.sh
```

To render without opening:

```bash
scripts/show-debate-tree.sh --no-open
```

To render a specific tree:

```bash
scripts/show-debate-tree.sh debate-trees/2026-04-02-catch-all-collapse-tree.md
```

## Required Sections

Every saved tree should contain:

1. A clear root topic or question.
2. A scope note saying what is in and out of scope.
3. A legend for node tags and statuses.
4. The tree itself.
5. A short list of open leaves requiring more work.
6. A sources section.
7. A short change log when the tree is updated repeatedly.

Use [TEMPLATE.md](TEMPLATE.md) as the default starting point.

## Node Tags

Use concise tags in square brackets.

- `topic`: root topic or main claim
- `D`: decisive criticism
- `R`: reply or rebuttal
- `S`: support, clarification, or explanatory note
- `Q`: open question
- `Alt`: alternative framing or competing option

Use one status tag per node.

- `open`: unanswered or unresolved
- `resolved-correct`: accepted as correct
- `resolved-incorrect`: answered or rejected
- `parked`: intentionally deferred

Use one provenance tag when helpful.

- `src`: directly supported by a cited source or quoted text
- `inferred`: editor synthesis or compression of multiple source points
- `todo`: missing support or further research needed

Example:

```md
- [R0][topic][open][src] Bayesian epistemology fails as a general epistemology of science.
  - [D1][D][open][src] The argument only shows indeterminacy for one nuisance parameter, not the whole framework.
    - [R1.1][R][open][src] The paper argues the nuisance parameter is structurally unavoidable in open-world settings.
  - [Q1][Q][open][todo] What decision procedure replaces precise credences when action is required?
```

## Research-First Workflow

Use this when starting from a topic, debate, or question rather than a curated local corpus.

1. Define the root question precisely.
2. Set scope before collecting nodes.
3. Gather the strongest available positions and counterpositions.
4. Add the best decisive criticisms first.
5. Add replies beneath those criticisms.
6. Mark unsupported synthesis as `inferred` or `todo`.
7. Save the tree in this folder.
8. End with open leaves and next research targets.

Good default: build a working tree first, then prune to a stricter debate tree if the user wants decisive-only structure.

## Docs-First Workflow

Use this when starting from repo docs, a transcript, or a known bundle of text.

1. Read the provided or local material before inventing nodes.
2. Extract explicit claims, objections, replies, questions, and unresolved gaps.
3. Cite local files with line references where possible.
4. Keep directly extracted nodes distinct from inferred editor compression.
5. If obvious missing objections matter, add them only when clearly labeled `inferred`.
6. Save the tree in this folder.
7. End with open leaves that the current documentation does not answer.

Good default: be conservative about invention. A docs-first tree should mostly mirror the source material, not rewrite it into a new argument.

## Quality Bar

A good tree:

- makes unresolved criticisms obvious
- separates support from refutation clearly
- avoids giant paragraph-nodes
- can be extended without rewriting the whole file
- preserves provenance
- is legible to both a human reader and an agent expanding it later

A bad tree:

- hides the structure in essay prose
- mixes many claims into one node
- labels everything as equally important
- removes old objections instead of resolving them
- treats debate like score-keeping instead of error correction

## Default Filename Rules

- Use lowercase slug words separated by hyphens.
- Include the date prefix for one-file trees.
- Prefer descriptive slugs like `bayesian-epistemology-catch-all` or `animal-rights-state-of-debate`.
- When updating an existing tree, keep the same file unless the scope has changed materially.

## Notes On Strictness

CF discussion-tree practice distinguishes between general discussion trees and stricter debate trees. In this repo:

- default to a labeled working tree
- upgrade to a strict debate tree when the user asks for decisive-only structure
- do not silently drop explanatory or contextual nodes; either keep them labeled or prune them intentionally

## Source Notes

This guide is based mainly on CF/CR-adjacent primary material about discussion trees and debate trees, plus a general Critical Rationalism overview:

- Elliot Temple, "Discussion Trees"
- Elliot Temple / Critical Fallibilism, "What Nodes Go In Debate Trees? And Other Debate Tree Questions"
- Critical Fallibilism, "Organized Writing Based on a Tree"
- Curiosity Blog, "Tree: State of the Critical Rationalism Debate"
- Critical Fallibilism homepage
- Internet Encyclopedia of Philosophy, Karl Popper / Critical Rationalism overview
