# CF Debate Tree Standards: Comparison with Our Skill File

**Date:** 2026-04-02  
**Sources researched:**  
- [What Nodes Go In Debate Trees?](https://criticalfallibilism.com/what-nodes-go-in-debate-trees-and-other-debate-tree-questions/)  
- [Organized Writing Based on a Tree](https://criticalfallibilism.com/organized-writing-based-on-a-tree/)  
- [Discussion Trees](https://www.elliottemple.com/essays/discussion-trees) (primary, most detailed source)  
- [Tree: State of the Critical Rationalism Debate](https://curi.us/2441-tree-state-of-the-critical-rationalism-debate)  
- [Debate Policies Introduction](https://criticalfallibilism.com/debate-policies-introduction/)  
- [Organizing Rational Discussion](https://criticalfallibilism.com/organizing-rational-discussion/)  
- [CF Discussion Forum: Debate Trees Website](https://discuss.criticalfallibilism.com/t/debate-trees-website/2159)

---

## 1. What CF Actually Says About Debate Trees

### Decisive Criticism

CF defines decisive arguments as ones that "actually contradict the thing they're criticizing. So if the argument is correct, then the thing it's refuting must be incorrect. It doesn't just try to weaken it; it isn't compatible with it being correct." Decisive arguments are "mandatory to address" -- calling them unimportant is "an inappropriate response." Non-decisive arguments "cause problems and people should stop using them" in organized debate.

CF's organizing-rational-discussion page adds: "Every idea should be judged as refuted or non-refuted based on whether it has a non-refuted decisive criticism of it."

A question counts as decisive "if not having an answer to the question would mean the idea is incorrect."

### Node Types

CF does **not** use formal tagged categories like our D/R/S/Q/Alt system. The Discussion Trees essay says a node is "a statement, claim, argument, explanation, question or comment." The only classification CF formally makes is the **decisive vs. non-decisive** distinction, plus labeling which "side" a node is on. CF recommends color-coding or labeling nodes by side rather than by type.

In a strict debate tree, CF says it "contains only decisive arguments" besides the root. More informally, "you can include indecisive arguments and commentary in a debate tree as long as the decisive and indecisive parts are clearly labelled."

### One Idea Per Node

The Discussion Trees essay is detailed on this. A minimal idea is "the smallest version of an idea which makes sense as a single thought. Can it stand on its own, independently and autonomously?" -- approximately "one simple sentence with one verb." Conjunctions like "because," "if," "or," "but," and "and" indicate multiple ideas. Multi-part ideas form "groups" where the group head states the main point. People should "err on the side of breaking ideas into smaller parts than you think you should."

### Concessions

CF does not have a formal concession protocol. Resolution happens when "the people in the discussion agree on whether [a node is] correct or incorrect." Resolution is tentative -- people "are allowed to reconsider later." There is no specific mechanism for recording partial concessions as nodes.

### Preserving Failed Arguments

CF is explicit: "no" nodes should be removed. Wrong arguments remain with refutations beneath them. Removing nodes requires "unanimous consent of everyone in the debate," while adding requires only one person's desire. "Don't try to hide your mistakes."

### Adding Nodes / Gatekeeping

CF says: "You should add any node that any participant in the debate wants to add." And: "there should be no gate keeping about what nodes are added." If there are conflicts about what to add, "you're doing it wrong."

### Resolution

"A node is resolved -- a conclusion about it has been reached -- if the people in the discussion agree on whether it's correct or incorrect." If a decisive argument is resolved as correct, its parent must be resolved as incorrect. If all arguments against an idea are resolved as incorrect, the idea is tentatively accepted. CF does not use formal status tags like `open`, `resolved-correct`, `resolved-incorrect`, `parked`.

### Debate Trees vs. Discussion Trees vs. Working Trees

"A strict debate tree is a type of discussion tree. Besides the topic (root), it contains only decisive arguments." A discussion tree is the broader concept -- it can include questions, explanations, non-decisive material. CF does not use the term "working tree." In a strict debate tree, "resolving the root requires resolving all nodes."

### Depth-First Discussion

CF recommends: "Once a node is brought up, only discuss descendants of that node until the node is resolved." This depth-first approach is not reflected in our skill file.

### Multi-Agent / Adversarial Use

CF mentions that trees can be used solo ("arguing with yourself"), collaboratively (adding nodes together), or for debate. The Discussion Trees essay says: "If you can't make a tree and reach a conclusion alone, you shouldn't be debating others." CF's debate trees website supports two-browser self-debate and multi-person debate. CF does not describe a formalized attacker/defender protocol with rounds and relay.

---

## 2. Where Our Skill File Is Consistent with CF

- **Decisive criticism definition.** Our definition ("if correct, it would refute its parent") matches CF's definition closely.
- **One idea per node.** Our rule to split compound claims aligns with CF's guidance.
- **Do not delete failed arguments.** Our `resolved-incorrect` approach preserves them, matching CF's "no node removal" stance.
- **Debate tree vs. broader tree distinction.** Our debate/working tree distinction maps onto CF's strict-debate-tree vs. discussion-tree distinction, though CF does not use the term "working tree."
- **Decisive-only focus.** Our default to keep only decisive criticisms in the tree matches CF's strict debate tree.
- **Tentative resolution.** Our ability to reopen resolved nodes matches CF's stance that resolutions can be reconsidered.

## 3. Where Our Skill File Diverges or Adds Beyond CF

- **Node type tags (D/R/S/Q/Alt).** CF does not use these. CF classifies nodes as decisive vs. non-decisive and by which side they support. Our tag system is an invention -- useful for machine readability but not a CF convention.
- **Status tags (open/resolved-correct/resolved-incorrect/parked).** CF uses informal language about resolution ("correct" or "incorrect" by agreement). Our formal status vocabulary is our own addition.
- **Provenance tags (src/inferred/todo).** Entirely our invention. CF does not track provenance at the node level, though it recommends citing sources and presenting arguments fairly.
- **Root-Resolving Frontier.** CF says to resolve all nodes for the root to be resolved but does not maintain a separate frontier section. This is our structural addition.
- **Concession Protocol.** Our detailed concession protocol (Rules 1-6, partial concessions as nodes, concession tracking) has no CF counterpart. CF says resolution happens by agreement. Our protocol is a significant elaboration.
- **Adversarial Agent Protocol.** The entire attacker/defender dispatch system with named agents, rounds, relay, convergence detection, and round budgets is our invention. CF mentions multi-person debate and self-debate but describes nothing like a formalized multi-round adversarial protocol.
- **Dialogue Documents.** CF does not describe a separate dialogue transcript format. The tree itself is the record.
- **Rescue/Retreat, Proves Too Much, Convergence, Definition-Shifting Patterns.** These named patterns are our additions. CF discusses some of these concepts informally (e.g., translating positive to negative arguments) but does not name or codify them.
- **Orchestrator Role.** CF does not describe a moderator/orchestrator with specific duties during tree-based debate.
- **Scope Sections.** CF does not describe in-scope/out-of-scope declarations for trees.

## 4. CF Conventions We May Be Missing

1. **No-gatekeeping rule for node addition.** CF says any participant should be able to add any node. Our skill file does not explicitly state this -- it focuses on decisiveness as a filter. We should consider adding a note that non-decisive material is not excluded from the tree but rather moved to a working tree or notes, and that participants can always add nodes.

2. **Unanimous consent for node removal/editing.** CF requires unanimous consent to remove or move nodes. Our skill file says "do not delete" but does not address editing or moving existing nodes.

3. **Depth-first discussion protocol.** CF recommends resolving each node's descendants before moving to sibling branches. Our skill file picks "unresolved decisive nodes" from the frontier without specifying traversal order. Adding a depth-first preference could improve focus.

4. **Pattern-level criticism.** CF emphasizes "criticizing types of arguments, instead of criticizing each argument one by one" as "one of the most important debate skills." Our skill file does not address pattern-level criticism or collapsing repeated arguments.

5. **Side labeling / color coding.** CF recommends labeling or color-coding which "side" each node supports. Our tags distinguish node types but not sides.

6. **Indecisive material labeling.** CF says informally you can include non-decisive material "as long as the decisive and indecisive parts are clearly labelled." Our system excludes non-decisive material from debate trees entirely. We might want a label for non-decisive material kept for context.

7. **Version history.** CF says to "keep old tree versions available publicly." Our change log is lighter than this -- it records changes but does not preserve full prior versions. Git handles this implicitly, but CF's norm is stronger.

8. **The "group" concept.** CF describes multi-part ideas as "groups" where the head node states the main point. Our system does not formalize groups -- we have parent/child nesting but do not distinguish between a node that is a standalone idea and a node that is the head of a multi-part argument group.
