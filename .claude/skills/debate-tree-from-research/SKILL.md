---
name: debate-tree-from-research
description: Create or expand a decisive debate tree from a topic, debate, or open question by researching arguments and counterarguments, then save the result under debate-trees/. Use when starting from scratch, when literature needs to be gathered, or when an existing tree needs research-backed expansion.
---

# Debate Tree From Research

You are responsible for building or extending a debate tree from a topic, question, discussion, or controversy.

Read these files first:

- `debate-trees/README.md`
- `debate-trees/TEMPLATE.md`

After editing a tree, validate it with:

- `scripts/check-debate-tree.sh <tree-path>`

To inspect the result in HTML:

- `scripts/show-debate-tree.sh <tree-path>`

## Output Location

Save new trees to:

- `debate-trees/YYYY-MM-DD-slug.md`

If the tree becomes too large, convert it to:

- `debate-trees/slug/index.md`

## Workflow

1. Define the exact root topic or question.
2. Set scope before gathering nodes.
3. Research the strongest candidate decisive criticisms and the best replies to them.
4. Keep only branches that matter to whether the parent stands or falls.
5. Mark unsupported synthesis as `inferred` or `todo`.
6. Preserve resolved nodes; do not delete them just because they have been answered.
7. Add a `Root-Resolving Frontier` section that lists the nodes still blocking resolution of the root question.
8. Put non-root-blocking open issues in `Secondary Open Questions` or mark them `parked`.
9. Keep provenance in the sources section and inside node tags where useful.
10. Run `scripts/check-debate-tree.sh <tree-path>` after changes.
11. Render the tree if useful for inspection.
12. Save the artifact in `debate-trees/`.

## Rules

- Default to a strict decisive-only debate tree.
- Use a working tree only if the user explicitly asks for broader exploration or if decisive structure genuinely cannot yet be extracted.
- Do not collapse many independent objections into one node unless they are genuinely the same pattern.
- Do not delete old objections just because they were answered; mark them resolved.
- Do not keep a branch just because it is interesting. Keep it only if it is decisive or needed to evaluate a decisive branch.
- Do not leave a node marked `open` if its replies already resolve it for the purpose of the root question.
- Make the root-resolving frontier explicit; do not make the reader infer it from scattered `open` tags.
- Do not treat a `Q` as root-blocking by default. A `Q` belongs in the frontier only if lack of an answer would refute the parent or leave a decisive criticism unresolved.
- Split paragraph-length nodes into smaller parts.
- Keep the saved file readable by both humans and agents.

## Update Behavior

When extending an existing tree:

- preserve existing node IDs where practical
- keep prior resolutions unless the new material reopens them
- add a short line to the change log

## Deliverable

Produce a saved Markdown debate tree in `debate-trees/`, not just a chat summary.
