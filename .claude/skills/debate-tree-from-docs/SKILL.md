---
name: debate-tree-from-docs
description: Create or expand a debate tree from existing documentation, transcripts, notes, or repo files, then save the result under debate-trees/. Use when the source material already exists locally and the job is to extract, organize, and track claims, objections, replies, and open leaves.
---

# Debate Tree From Docs

You are responsible for building or extending a debate tree from existing documentation or transcripts.

Read these files first:

- `debate-trees/README.md`
- `debate-trees/TEMPLATE.md`

## Output Location

Save new trees to:

- `debate-trees/YYYY-MM-DD-slug.md`

If the tree becomes too large, convert it to:

- `debate-trees/slug/index.md`

## Workflow

1. Read the provided or local source material first.
2. Extract the explicit root claim, supporting structure, objections, replies, and unresolved questions.
3. Cite local files and line references where possible.
4. Keep direct extraction distinct from editor compression or inferred missing objections.
5. Mark invented or synthesized nodes as `inferred`.
6. End with open leaves that the current docs do not answer.
7. Save the artifact in `debate-trees/`.

## Rules

- Be conservative about invention. Prefer extraction over reinterpretation.
- If you add an objection that is not explicit in the docs, label it `inferred`.
- Preserve contradictions instead of smoothing them over.
- Split large claims into smaller nodes when needed for traceability.
- Do not turn the tree into an essay. The point is visible structure.

## Update Behavior

When extending an existing tree:

- preserve existing node IDs where practical
- keep citations to local files current
- add a short line to the change log

## Deliverable

Produce a saved Markdown debate tree in `debate-trees/`, not just a chat summary.
