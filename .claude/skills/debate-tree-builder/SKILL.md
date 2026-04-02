---
name: debate-tree-builder
description: Use when a philosophical claim, paper argument, or research question needs rigorous evaluation through adversarial debate. Use when building, extending, or resolving debate trees to CF standards. Use when dispatching parallel attack/defend subagents to find and address all decisive criticisms before publication.
---

# Debate Tree Builder

## Overview

Build, extend, and resolve debate trees to Critical Fallibilism (CF) standards using adversarial subagent dispatch. The core method: for each open decisive node, dispatch two subagents in parallel (one attacking, one defending), synthesize results into the tree, and repeat until all branches are resolved or explicitly parked.

## When to Use

- You have a philosophical claim, paper argument, or research question that needs rigorous evaluation
- You need to find and address all decisive criticisms before publication
- You want to identify the strongest objections and ensure they are answered
- An existing debate tree has unresolved nodes that need adversarial pressure
- You are preparing a paper section and want to stress-test it

When NOT to use:
- For simple factual questions (no debate structure needed)
- For literature surveys without a specific claim to evaluate (use academic-resource-finder instead)
- When the user wants a broad working tree without decisive resolution (use debate-tree-from-docs or debate-tree-from-research instead)

## Required Background

Before using this skill, read:
- `debate-trees/README.md` -- standards for node tags, statuses, provenance, tree structure
- `debate-trees/TEMPLATE.md` -- starting template for new trees

Existing skills for simpler tasks:
- **debate-tree-from-docs** -- extract a tree from existing documents (no adversarial rounds)
- **debate-tree-from-research** -- build a tree from a topic by researching arguments (no adversarial rounds)

This skill adds the adversarial resolution loop on top of what those skills provide.

## Process Overview

```dot
digraph debate_tree_builder {
    rankdir=TB;
    node [shape=box, style=rounded];

    start [label="Root question\ndefined?", shape=diamond];
    build [label="Build initial tree\n(from docs or research)"];
    frontier [label="Identify open\ndecisive nodes"];
    any_open [label="Any open\nnodes?", shape=diamond];
    dispatch [label="Dispatch parallel\nattack + defend\nsubagents"];
    synthesize [label="Synthesize results\ninto tree"];
    resolve [label="Mark resolved nodes\nUpdate frontier"];
    done [label="Tree resolved\nor parked"];

    start -> build [label="no"];
    start -> frontier [label="yes"];
    build -> frontier;
    frontier -> any_open;
    any_open -> dispatch [label="yes"];
    any_open -> done [label="no"];
    dispatch -> synthesize;
    synthesize -> resolve;
    resolve -> frontier [label="loop"];
}
```

## Step 1: Define Root and Scope

State the root question or claim precisely. Set scope before collecting nodes.

**Root question format:** A yes/no or "does X establish Y" question works best. The resolved tree should answer this question.

**Scope note:** List what is in scope and out of scope. This prevents the tree from sprawling into tangential debates.

Example:
```
Root: Does the paper establish that Bayesian epistemology fails as a general
      epistemology of science in open-world reasoning?
In scope: catch-all requirement, trilemma, propagation results, major defenses
Out of scope: citation verification, line-by-line numerical checking
```

## Step 2: Build the Initial Tree

Use either the docs-first or research-first workflow from the existing skills. The goal is to produce a tree with:

1. A root node stating the question or claim
2. The strongest decisive criticisms (D nodes) of the root
3. Replies (R nodes) to those criticisms where available
4. Support nodes (S) only when needed to state a decisive issue clearly
5. A Root-Resolving Frontier listing unresolved decisive nodes

**CF standards for the initial tree:**
- One idea per node
- Only decisive criticisms in the tree (non-decisive material goes in notes or a working tree)
- Preserve provenance: `src` for sourced claims, `inferred` for synthesis, `todo` for gaps
- Do not delete failed arguments -- mark them `resolved-incorrect`

## Step 3: Adversarial Resolution via Subagents

This is the core of the skill. For each unresolved decisive node (or cluster of related nodes), dispatch TWO subagents in parallel.

### Subagent Roles

**Attacker subagent:** Argues AGAINST the current position. Goals:
- Steelman the criticism if attacking a reply
- Find the strongest possible objections if attacking a claim
- Identify where the argument is weakest, most question-begging, or most reliant on unstated assumptions
- Produce specific, named attacks (D-nodes) with full arguments

**Defender subagent:** Argues FOR the current position. Goals:
- Steelman the reply if defending against a criticism
- Find the strongest possible defense of the claim
- Address each attack point specifically -- do not hand-wave
- Produce specific, named rebuttals (R-nodes) with full arguments

### Dispatch Instructions

When dispatching subagents, provide each with:

1. **The current tree state** (or the relevant subtree)
2. **The specific node(s) under debate** with full context
3. **The role** (attacker or defender)
4. **The standard:** arguments must be potentially decisive, not merely rhetorical
5. **Source material** (paper sections, references) relevant to the node

**Attacker prompt template:**
```
You are attacking [node X] in a debate tree. Your goal is to find the strongest
possible objections -- criticisms that, if correct, would refute the claim.

Context: [paste relevant subtree and source material]

Target: [paste the specific claim under attack]

Produce:
- 3-7 specific attacks, each with a clear claim and supporting argument
- Assess the strength of each attack (strong/moderate/weak)
- Identify which attacks form coordinated packages
- Prioritize attacks the defender will find hardest to rebut

Write to: debate-trees/debate-[slug]-attack.md
```

**Defender prompt template:**
```
You are defending [node X] in a debate tree. Your goal is to find the strongest
possible rebuttals to each criticism.

Context: [paste relevant subtree and source material]

Target: [paste the specific criticisms to defend against]

Produce:
- A steelmanned restatement of each criticism before rebutting it
- A specific rebuttal for each criticism
- Proposed tree nodes with status recommendations
- Honest assessment: which criticisms have real force?
- CONCESSION REQUIREMENT: If any criticism has genuine force, you MUST
  explicitly concede the valid part and explain what consequence follows.
  Do not ignore strong arguments. Partial concessions ("I concede X but
  argue it does not affect Y") are expected and productive.

Write to: debate-trees/debate-[slug]-defend.md
```

### Synthesis After Subagent Return

When both subagents return:

1. Read both the attack and defense documents
2. For each attack-defense pair, determine the outcome:
   - **Attack answered:** Mark attack `resolved-incorrect`, defense `resolved-correct`
   - **Attack unanswered:** Mark attack `open`, note what is needed to resolve it
   - **Stalemate:** Both sides have force -- dispatch another round on the narrower question
3. Update the tree with new nodes and status changes
4. Update the Root-Resolving Frontier
5. Add a change log entry

### When to Dispatch Another Round

Dispatch another adversarial round when:
- A stalemate produced a narrower, more precise question
- New attacks emerged that the defender did not address
- The defender conceded a point that opens a new line of attack
- A criterion or definition was revised and needs re-testing

Stop dispatching when:
- All decisive nodes are resolved (correct or incorrect)
- Remaining open nodes are explicitly parked with justification
- The debate has converged (both sides agree on the key facts, disagree only on emphasis)

## Concession Protocol

Concessions are how debate trees find the precise claim that survives all criticism. They are a feature, not a bug. Both subagents and the synthesizer must follow this protocol.

### Rule 1: Agents Must Explicitly Concede Valid Points

When the other side makes an argument that has genuine force, the agent must say so explicitly. Ignoring a strong argument without conceding or rebutting it is a quality failure. A reviewer who later finds an unaddressed strong argument should flag the debate round as incomplete.

**Red flag:** If a defense document rebuts 5 of 7 attacks and says nothing about the other 2, those 2 were likely strong. Go back and either concede or rebut them.

### Rule 2: Track Concessions as Tree Nodes

Concessions are nodes in the tree. They are not asides or footnotes. When an agent concedes a point, add a node that records what was conceded and what consequence follows.

Example patterns:
```
- [R14.4a][R][resolved-correct][inferred] Agreed -- the paper's claim should be
  precisely that Bayesian epistemology over-promises, not that it uniquely fails.
  But over-promising IS failure as an epistemology, because an epistemology that
  cannot deliver its distinctive product is not doing the epistemic work it claims.
```

The concession ("the language should be 'over-promises'") is recorded. The consequence ("this IS failure as epistemology") is argued. Both are visible in the tree.

### Rule 3: Partial Concessions Are Common and Important

Most concessions in serious debates are partial: "I concede X but argue it does not affect Y." These are the most productive moves in a debate tree, because they narrow the claim to what is actually defensible.

**Partial concession pattern:**
1. Concede the specific point ("the criterion as stated is too strong")
2. Revise the claim ("revised criterion: distinctiveness rather than determinacy")
3. Argue the revision survives the original attack
4. The attacker then evaluates the revised claim

This pattern drove the R2.2 to R2.3 transition in the example tree: D6-D12 showed the original criterion was vacuously unattainable, the defender conceded and revised, and the debate continued on the revised criterion.

### Rule 4: Concessions Narrow the Claim to What Is Defensible

The debate tree's job is not to defend the initial claim at all costs. It is to find the precise claim that survives all decisive criticism -- even if that claim is weaker than what was initially proposed.

A tree that starts with "Bayesian epistemology fails" and ends with "Bayesian epistemology over-promises: it structurally requires inputs unavailable in open-world settings, and no retreat restores distinctively Bayesian guidance" has done its job. The narrower claim is more defensible and more precisely true.

### Rule 5: Refusal to Concede Must Be Justified

If an agent does not concede a point the other side has argued forcefully, the non-concession must include a specific rebuttal. "I do not concede because [specific reason]" is required. Silence or hand-waving is not permitted.

During synthesis, the synthesizer should check:
- Did the defender address every strong attack?
- Did the attacker address every strong rebuttal?
- Where one side was silent, was it because the point was weak (acceptable) or because the point was hard to answer (quality failure)?

### Rule 6: Concessions Can Reopen Resolved Nodes

If a concession in one branch has implications for another branch, update the affected branch. For example, if the defender concedes that the criterion needs revision (R2.2 -> R2.3), all nodes that were resolved under the old criterion may need re-evaluation under the new one.

## Step 4: CF Standards for Resolution

### What Counts as a Decisive Criticism

A criticism is decisive if, **were it correct**, it would refute its parent node. Not all objections are decisive:
- "This argument is unclear" is NOT decisive (it is a request for clarification)
- "This argument assumes X, and X is false because Y" IS decisive (if Y holds, the argument falls)
- "Other frameworks have similar problems" is NOT decisive against a specific claim (it is tu quoque)
- "The criterion rules out all possible answers" IS decisive (it shows the criterion is vacuous)

### Resolution Statuses

- `resolved-correct`: The node's claim stands. All decisive criticisms of it have been answered.
- `resolved-incorrect`: The node's claim has been refuted by a decisive criticism that was not adequately answered.
- `open`: Unresolved. Either no reply exists, or the reply has not been evaluated.
- `parked`: Intentionally deferred. The node is important but not needed to resolve the root question.

### One Idea Per Node

If a node contains multiple claims, split it. If splitting is impractical, note which specific sub-claim is under attack.

### Do Not Delete Failed Arguments

Mark them `resolved-incorrect`. The tree should show the full path of inquiry, including dead ends. This is essential for:
- Understanding why a line of argument was abandoned
- Preventing future agents from re-raising the same objection
- Showing the quality of the resolution process

## Step 5: Supporting Documents

### When to Write Separate Files

Write separate debate files (attack.md, defend.md, resolution.md) when:
- A node has 3+ attacks that each need multi-paragraph arguments
- The adversarial exchange runs 3+ rounds
- The arguments are complex enough that inline tree nodes cannot capture them

**File naming convention:**
```
debate-trees/debate-[slug]-attack.md       # Attacker's arguments
debate-trees/debate-[slug]-defend.md       # Defender's arguments  
debate-trees/debate-[slug]-resolution.md   # Multi-round debate to resolution
```

Each file should have YAML frontmatter linking back to the parent tree and specific nodes.

### When to Keep Arguments Inline

Keep arguments inline (as tree nodes) when:
- The attack and defense are each 1-2 sentences
- The exchange resolves in 1-2 rounds
- The node is part of a larger pattern already documented elsewhere

### Referencing Sources

- Use `(paper/section.md:line-range)` for paper references
- Use `(See debate-[slug].md for full N-round debate.)` for cross-references to supporting files
- Use the academic-resource-finder skill to ground arguments in published sources when needed

## Step 6: Integration with Paper Writing

### Feeding Debate Results Back into the Paper

When the debate tree reveals:
- **A new objection the paper does not address:** Add a paper section or strengthen an existing defense
- **A weakness in an existing argument:** Revise the paper section, then update the tree
- **A concession:** Update the paper's conclusion to reflect the narrower claim
- **A convergence:** Note where the paper's argument and the strongest objection actually agree

### When to Add New Paper Sections

Add a section when:
- The debate tree identifies a decisive criticism that requires more than a sentence to answer
- Multiple tree branches converge on a single issue the paper underexplains
- The paper's existing defense is weaker than what the debate tree produced

### Updating the Tree When the Paper Changes

When the paper is revised:
- Check whether any tree nodes reference lines that have moved
- Check whether the revision reopens any `resolved` nodes
- Update the change log

## Step 7: Rendering and Review

### Rendering

```bash
scripts/show-debate-tree.sh                           # latest tree, open in viewer
scripts/show-debate-tree.sh --no-open                 # render without opening
scripts/show-debate-tree.sh debate-trees/slug.md      # specific tree
```

### Consistency Checking

```bash
scripts/check-debate-tree.sh                          # check latest tree
scripts/check-debate-tree.sh debate-trees/slug.md     # check specific tree
```

Review the tree for:
- Nodes marked `open` that have been adequately replied to (should be `resolved`)
- Nodes marked `resolved` whose replies have been challenged (should be `open`)
- Root-Resolving Frontier that includes non-decisive items (move to Secondary Open Questions)
- Missing provenance tags on synthesized nodes (should be `inferred`)

## Common Patterns

### The Rescue/Retreat Pattern

A claim is challenged. The defender revises the claim. The attacker argues the revision concedes the original criticism. The defender argues the revision addresses the criticism without conceding.

**How it plays out in practice:**
1. Original criterion (R2.2): "Rescue requires determinate credences"
2. Attack (D6-D12): The criterion demands false precision / is vacuous / begs the question
3. Revised criterion (R2.3): "Rescue requires distinctively Bayesian actionable guidance"
4. New attacks (D13-D14): The revised criterion is also contested
5. Resolution: Multi-round debate narrows to specific sub-questions

**Key principle:** Each revision must genuinely address the criticism, not just restate the original claim in different words. If the revision abandons the distinctive content of the original claim, it is a retreat, not a rescue.

### The "Proves Too Much" Pattern

A criticism applies so broadly that it seems to refute everything, not just the target.

**How to handle it:**
1. Acknowledge the breadth of the criticism
2. Show why the target is specially vulnerable (e.g., Bayesianism requires inputs others do not)
3. If the target is NOT specially vulnerable, the criticism may be genuinely decisive -- it may show the standard is too strict

**Example from the resolved tree:** D3 ("every epistemology faces unconceived alternatives") was answered by R3.1 ("Bayesianism is specially vulnerable because it requires quantitative inputs over an exhaustive partition"). D11 ("no epistemology delivers determinate credences") was harder to answer and ultimately led to revising the criterion.

### The Convergence Pattern

Multiple frameworks or arguments converge on the same conclusion. The question becomes: what does the convergence mean?

**How to handle it:**
1. Document the convergence precisely -- what outputs do all frameworks agree on?
2. Ask whether the convergence undermines the claim (if all converge, none is distinctive)
3. Ask whether the convergence IS the claim (showing that the target adds nothing beyond the convergence point)
4. Check for asymmetry in claims: does one framework promise more than the convergence point?

**Example from the resolved tree:** D14 argued that all epistemologies converge in open-world settings. R14.1 argued the convergence is the paper's point -- Bayesianism promises MORE than the convergence point and cannot deliver. R14.3 argued the asymmetry is in the claims: likelihoodism does not promise absolute credences, so it does not fail when it cannot deliver them.

### The Structural vs. Sociological Pattern

A criticism targets the claims of specific advocates rather than the framework itself. The defense must show the problem is structural (built into the formalism) rather than sociological (a feature of how people talk about it).

**Example from the resolved tree:** D14.1a argued that "over-promising is sociological." R14.1b argued the promise is structural: the formalism requires exhaustive quantitative inputs, which is a built-in commitment to deliver determinate outputs.

## Checklist for a Complete Adversarial Resolution

- [ ] Root question is precisely stated
- [ ] Scope is set (in/out)
- [ ] Initial tree has decisive criticisms and replies
- [ ] Root-Resolving Frontier is explicit
- [ ] Each open decisive node has been through at least one adversarial round
- [ ] Attack and defense documents exist for complex branches
- [ ] Concession protocol followed: every strong argument was either conceded or specifically rebutted
- [ ] Partial concessions tracked as nodes with consequences stated
- [ ] All resolved nodes have clear rationale
- [ ] No `open` nodes that have been adequately answered
- [ ] No `resolved` nodes whose resolutions have been challenged without update
- [ ] Change log records each adversarial round
- [ ] Tree validates with `scripts/check-debate-tree.sh`
- [ ] Secondary Open Questions separated from root-blocking nodes
