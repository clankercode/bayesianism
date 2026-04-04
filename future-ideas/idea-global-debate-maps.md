# Future Idea: Global Debate Maps — Publication-Level Discussion Graph Mapping

## Status

- State: linked to active infrastructure
- Infrastructure: global-debate-maps/
- Raw request: future-ideas/raw-requests/discussion-tree-mapper-2026-04-04.txt

## Summary

A general-purpose system for researching and mapping complete publication-level discussion graphs — who responded to whom, when, and what remains unanswered. Conceptually distinct from the project's existing debate trees (which map argument-level structure within a single debate) — debate maps track which *publications* respond to which across decades of scholarly exchange.

The motivating use case is the Popper-induction debate: Popper critiqued induction, inductivists replied, Popper replied to those, etc. The hypothesis is that Popper's later arguments are leaf nodes (genuinely unanswered). Verifying this requires mapping the complete discussion graph.

## Detailed Description

### What It Is

A `global-debate-maps/` directory system where each debate topic gets its own map consisting of:
- A structured markdown index with a Node Registry (publications) and Edge List (responds-to relationships) in table format
- Research notes documenting what has been found and what remains to verify
- Generated Mermaid diagrams for visualization

### How It Differs From Debate Trees

| Aspect | Debate Trees | Debate Maps |
|--------|-------------|-------------|
| Node unit | Individual argument or claim | Publication (book, paper, blog post, etc.) |
| Edge meaning | Reply/criticism/support within an argument | "This publication responds to that publication" |
| Structure | Single-rooted tree | Multi-root DAG (directed acyclic graph) |
| Scope | One specific question or claim | An entire scholarly debate across time |
| Resolution | Nodes get resolved-correct/incorrect | Nodes get verified/unverified/stub status |

### Key Design Decisions

1. **DAG, not tree:** Publications can respond to multiple earlier works, requiring table format (not indented lists)
2. **Book-level grouping:** Books are primary nodes; chapters reference parent books via Parent column
3. **Stub nodes:** Publications not yet obtained participate as stubs, expanded later
4. **All media types:** Books, papers, blog posts, forum posts, tweets, videos, podcasts, encyclopedia entries, etc.
5. **Backward expansion:** Prior nodes can be added as the graph grows backward in time

### Infrastructure

- `tools/check_debate_map.py` — Validation script (referential integrity, temporal consistency, stub audit)
- `tools/render_debate_map.py` — Mermaid diagram generation
- Claude Code skills for map creation, analysis, and parallel research orchestration
- Integration with existing literature-researcher and academic-resource-finder skills

### First Test Case

The Popper-induction debate, seeded with ~15 core publications from Popper (1934) through modern CR/CF extensions, then expanded via citation-chain research.

## Future Extensions

See `global-debate-maps/FUTURE-WORK.md` for tracked future work items including:
- Interactive web visualization
- Cross-map linking
- Programmatic citation database access
- Full-text argument extraction
- Persistent agent teams
- Automated completeness metrics
