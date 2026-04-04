# Global Debate Maps — Future Work

Tracked ideas for future development of the debate map system. These are out of scope for the initial implementation but should not be forgotten.

## Map Management Tools
Python scripts to automate common map maintenance tasks:
- **ID rename tool:** Rename a node ID across the entire map (registry, edges, Root/Leaf sections, Sources, archive filenames, Resource paths, notes.md) with a single command. E.g., `python tools/rename_node.py <map-path> <old-id> <new-id>`.
- **Sources generator:** Auto-generate the Sources section from the Node Registry, so it never drifts out of sync.
- **Orphan detector:** Find nodes with zero edges (beyond what check_debate_map.py already warns about).
- **Archive format normalizer:** Convert all archive files to the standard YAML frontmatter format.

## Interactive Web Visualization
Force-directed or hierarchical graph visualization for the project website (site/). Would allow clicking nodes to see bibliographic details, filtering by date range or edge type, and zooming into sub-debates. Could use D3.js, Cytoscape.js, or similar.

## Cross-Map Linking
Connections between different debate maps (e.g., Popper-induction map nodes that also appear in a Bayesian-catch-all map). Would require a cross-reference index and possibly a unified node registry across maps.

## Programmatic Citation Database Access
Direct API access to Google Scholar, Semantic Scholar, OpenAlex, or Crossref for automated citation-chain expansion. Currently the system relies on web search via agents. API access would be faster, more systematic, and enable batch processing.

## Full-Text Argument Extraction
Automatically extracting argument structure from downloaded PDFs/texts and mapping them to debate tree nodes. Would bridge the gap between the publication-level discussion graph and argument-level debate trees.

## Persistent Agent Teams
Formalize the research coordinator's parallel agent dispatches into persistent named teams using Claude Code's TeamCreate feature. Would enable long-running research campaigns with shared state and role specialization.

## Automated Completeness Metrics
Quantitative measures of how complete a debate map is: what fraction of known responses have been found, what fraction of edges are verified, citation coverage analysis against known bibliographies.
