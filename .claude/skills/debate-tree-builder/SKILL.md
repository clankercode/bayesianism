---
name: debate-tree-builder
description: Use when a philosophical claim, paper argument, or research question needs rigorous evaluation through adversarial debate. Use when building, extending, or resolving debate trees to CF standards. Use when dispatching parallel attack/defend subagents to find and address all decisive criticisms before publication.
---

# Debate Tree Builder

## Overview

Build, extend, and resolve debate trees to Critical Fallibilism (CF) standards using adversarial subagent dialogue. The core method: for each open decisive node, dispatch two named persistent agents (one attacking, one defending), facilitate structured multi-round dialogue between them via SendMessage, synthesize results into the tree, and repeat until all branches are resolved or explicitly parked.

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

This skill adds the adversarial dialogue loop on top of what those skills provide.

## Process Overview

```dot
digraph debate_tree_builder {
    rankdir=TB;
    node [shape=box, style=rounded];

    start [label="Root question\ndefined?", shape=diamond];
    build [label="Build initial tree\n(from docs or research)"];
    frontier [label="Identify open\ndecisive nodes"];
    any_open [label="Any open\nnodes?", shape=diamond];
    dispatch [label="Dispatch named\nattacker + defender\n(parallel opening)"];
    relay [label="Relay arguments\nvia SendMessage\n(sequential rebuttals)"];
    converge [label="Converged or\nmax rounds?", shape=diamond];
    closing [label="Final statements\nwith explicit\nconcessions"];
    synthesize [label="Synthesize dialogue\ninto tree"];
    resolve [label="Mark resolved nodes\nUpdate frontier"];
    done [label="Tree resolved\nor parked"];

    start -> build [label="no"];
    start -> frontier [label="yes"];
    build -> frontier;
    frontier -> any_open;
    any_open -> dispatch [label="yes"];
    any_open -> done [label="no"];
    dispatch -> relay;
    relay -> converge;
    converge -> relay [label="no — new\nsubstance"];
    converge -> closing [label="yes"];
    closing -> synthesize;
    synthesize -> resolve;
    resolve -> frontier [label="loop"];
}
```

## Step 1: Define Root and Scope

State the root question or claim precisely. Set scope before collecting nodes.

**Root question format:** A yes/no or "does X establish Y" question works best. The resolved tree should answer this question.

**Compound claims:** If the root contains multiple sub-claims (e.g., "X AND Y AND Z"), split them into separate nodes under the root. Each sub-claim gets its own branch with its own attacks and defenses. Cross-cutting arguments that affect multiple sub-claims get their own node linked to the relevant branches.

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

## Step 3: Adversarial Dialogue via Named Agents

This is the core of the skill. For each unresolved decisive node (or cluster of related nodes), dispatch TWO named persistent agents and facilitate structured multi-round dialogue between them.

### Agent Setup

Dispatch both agents in **a single message with two parallel Agent tool calls**, using the `name` parameter for addressability:

```
Agent(name="attacker", prompt="...", description="Attack [node]")
Agent(name="defender", prompt="...", description="Defend [node]")
```

Named agents persist their context. After the initial dispatch, use `SendMessage(to="attacker", ...)` and `SendMessage(to="defender", ...)` to relay arguments between them and continue the dialogue without re-explaining the full context each round.

### Dialogue Protocol

The dialogue follows a structured multi-round format. The orchestrator (you) manages the flow.

#### Round 1: Opening Statements (Parallel)

Dispatch both agents simultaneously. Each writes their opening arguments independently.

**Attacker opening prompt:**
```
You are the ATTACKER in a structured adversarial debate about [node X].
Your goal: find the strongest possible objections — criticisms that, if
correct, would refute the claim.

Context: [paste relevant subtree and source material]

Target claim: [paste the specific claim under attack]

Instructions:
- Produce 3-7 specific, numbered attacks (A1, A2, ...)
- Each attack: a clear claim + supporting argument
- Assess strength of each (strong/moderate/weak)
- Identify which attacks form coordinated packages
- Prioritize attacks the defender will find hardest to rebut
- Arguments must be potentially decisive, not merely rhetorical

You will receive the defender's response and have a chance to rebut.
```

**Defender opening prompt:**
```
You are the DEFENDER in a structured adversarial debate about [node X].
Your goal: find the strongest possible defense of the claim and preempt
likely objections.

Context: [paste relevant subtree and source material]

Claim to defend: [paste the specific claim to defend]

Instructions:
- State the claim precisely and identify its key dependencies
- Preemptively address the 3-5 most likely objections
- Number your defenses (D1, D2, ...)
- Be honest about which aspects of the claim are weakest
- CONCESSION REQUIREMENT: If any aspect of the claim is genuinely
  weak, say so explicitly rather than pretending it's strong

You will receive the attacker's arguments and have a chance to rebut.
```

#### Round 2+: Rebuttals (Sequential via SendMessage)

After both opening statements return, relay each side's arguments to the other. Use SendMessage to continue the existing agent context.

**Rebuttal relay to defender:**
```
SendMessage(to="defender"):
The attacker has made the following arguments:

[paste attacker's full opening statement]

Respond point-by-point:
- For each numbered attack (A1, A2, ...), provide a specific rebuttal
  OR an explicit concession with stated consequences
- Reference attacks by number (e.g., "Re A3: ...")
- If you do not address an attack, the synthesizer will treat it as
  an implicit concession — so address every one
- After point-by-point responses, note any NEW defenses that emerged
  from engaging with the attacks
- Honest assessment: which attacks have genuine force?
```

**Rebuttal relay to attacker:**
```
SendMessage(to="attacker"):
The defender has made the following arguments:

[paste defender's full opening statement]

Respond point-by-point:
- For each numbered defense (D1, D2, ...), either:
  (a) show why it fails to address your attack, or
  (b) concede it succeeds for that specific point
- Reference defenses by number (e.g., "Re D2: ...")
- If any of your attacks are effectively rebutted, concede explicitly
- After point-by-point responses, note any NEW attacks that emerged
  from engaging with the defenses
- Identify which of your original attacks survived the defense
```

Note: These two SendMessage calls can be made in parallel since they reference only opening statements.

#### Subsequent Rebuttal Rounds

After Round 2, relay each side's rebuttals to the other. Continue until convergence or max rounds.

**Relay pattern for Round N+1:**
```
SendMessage(to="defender"):
The attacker has responded to your rebuttals:

[paste attacker's Round N response]

Respond to any new arguments or challenges to your rebuttals.
Focus on:
- Points where the attacker claims your rebuttal failed
- New attacks that emerged
- Narrowing: where do you now agree? Where does genuine
  disagreement remain?
```

```
SendMessage(to="attacker"):
The defender has responded to your rebuttals:

[paste defender's Round N response]

Respond to any new arguments or challenges to your rebuttals.
Focus on:
- Points where the defender claims your attack was answered
- New defenses that emerged
- Narrowing: where do you now agree? Where does genuine
  disagreement remain?
```

Important: From Round 3 onward, these relays must be **sequential** (not parallel), because each agent's Round N response may affect what you relay to the other agent. Relay to whichever agent finished first, then relay to the other with both responses available if useful.

#### Final Round: Closing Statements

When convergence is detected or max rounds reached, request closing statements:

```
SendMessage(to="attacker"):
This is the final round. Write a closing statement:
1. List your attacks that were NOT adequately rebutted (with brief reason)
2. List your attacks that WERE adequately rebutted (concede explicitly)
3. State the narrowest, most precise version of your criticism that survives
4. Note any points of agreement with the defender
```

```
SendMessage(to="defender"):
This is the final round. Write a closing statement:
1. List attacks you successfully rebutted (with brief reason)
2. List attacks you concede have force (state consequences)
3. State the narrowest, most precise version of the claim that survives
4. Note any points of agreement with the attacker
```

### Discussion Order: Depth-First

CF recommends resolving a node's descendants before moving to sibling branches. When selecting which nodes to debate next:

1. Pick the deepest unresolved decisive node first
2. Resolve its sub-tree before moving to its siblings
3. Only move to a sibling branch when the current branch is resolved or explicitly parked

This prevents the debate from sprawling across many fronts without resolving any of them.

### Pattern-Level Criticism

CF emphasizes "criticizing types of arguments, instead of criticizing each argument one by one" as a key skill. When the attacker or defender notices a repeated pattern across multiple nodes:

1. Add a pattern-level node that criticizes the type of argument (e.g., "All of D3, D5, D7 share the same structure: they assume X. Here is why X is false.")
2. If the pattern-level criticism succeeds, all instances are resolved at once
3. Link the pattern node to the specific instances it covers

Agents should be prompted to look for patterns, not just individual arguments.

### No-Gatekeeping Rule

Per CF convention, any participant can add any node to the tree. The orchestrator should not filter out nodes just because they seem weak or non-decisive. Instead:
- Add the node
- If it's non-decisive, label it clearly and move it to notes or a working section
- If it's weak but decisive in form, let the other side answer it — the answer may be illuminating

### The Group Concept

When an argument has multiple parts that together make one point, structure it as a **group**: a head node stating the conclusion, with child nodes providing the supporting parts. The head node is what gets attacked — if any supporting part fails, the head may fall. This is distinct from a standalone node that makes its case in a single statement.

### Convergence Detection

Check after each round. Stop the dialogue when ANY of:

- **Agreement reached:** Both agents agree on the key facts and the remaining disagreement is about emphasis, framing, or scope — not substance
- **Claim narrowed to stable form:** The defender has conceded enough that the surviving claim hasn't changed in 2 rounds
- **Repetition without new substance:** Both sides are restating arguments from earlier rounds without adding new reasoning or evidence
- **Max rounds reached:** Default 4 rounds (opening + 3 rebuttals). Can increase to 6 for complex nodes. Going beyond 6 rounds usually means the node should be split into sub-questions.

**Convergence check questions:**
1. Did either agent make a NEW argument this round (not a reformulation)?
2. Did either agent concede something new this round?
3. Is the surviving claim different from last round?

If all three are "no," the dialogue has converged.

### Round Budget

| Node complexity | Max rounds | When to use |
|---|---|---|
| Simple (one clear claim) | 3 | Most nodes |
| Moderate (claim with 2-3 dependencies) | 4 | Default |
| Complex (interconnected sub-claims) | 6 | Only with orchestrator justification |

If a node needs >6 rounds, split it into sub-questions and debate those separately.

### Synthesis After Dialogue

When the dialogue is complete (convergence or max rounds):

1. Read the full dialogue (all rounds from both agents)
2. Write the dialogue to `debate-trees/debate-[slug]-dialogue.md` with round markers
3. For each attack-defense exchange, determine the outcome:
   - **Attack answered:** Mark attack `resolved-incorrect`, defense `resolved-correct`
   - **Attack conceded by defender:** Mark attack `resolved-correct`, note consequence
   - **Attack conceded by attacker:** Mark attack `resolved-incorrect` (attacker withdrew it)
   - **Genuine stalemate on a sub-question:** Create a new node for the sub-question, mark it `open`
4. Record explicit concessions as tree nodes (see Concession Protocol)
5. Update the tree with new nodes and status changes
6. Update the Root-Resolving Frontier
7. Add a change log entry noting how many rounds the dialogue took

### When to Start a New Dialogue

Start a new attacker/defender dialogue (fresh agents) when:
- Synthesis revealed a new sub-question that needs its own debate
- A concession reopened a previously resolved branch
- The scope or framing shifted enough that prior context would be misleading

Continue the existing dialogue (via SendMessage) when:
- The synthesizer identified a gap — one side didn't address a specific point
- A clarification is needed before final synthesis
- The orchestrator wants to probe a specific concession

## Step 3a: Dialogue Document Format

The shared dialogue document preserves the full exchange for transparency and review.

**File:** `debate-trees/debate-[slug]-dialogue.md`

```markdown
---
parent_tree: debate-trees/YYYY-MM-DD-slug.md
nodes_under_debate: [R0, D1, D2]
rounds: N
outcome: [resolved | narrowed | stalemate | split]
date: YYYY-MM-DD
---

# Debate: [Topic]

## Context
[What is being debated and why]

## Round 1: Opening Statements

### Attacker
[Full opening statement with numbered attacks A1-AN]

### Defender
[Full opening statement with numbered defenses D1-DN]

## Round 2: Rebuttals

### Defender responds to attacks
[Point-by-point responses: Re A1, Re A2, ...]

### Attacker responds to defenses
[Point-by-point responses: Re D1, Re D2, ...]

## Round 3: Counter-rebuttals
[Same format]

## Closing Statements

### Attacker
[Surviving attacks, concessions, narrowed criticism]

### Defender
[Successful rebuttals, concessions, narrowed claim]

## Synthesis
[Orchestrator's determination of outcomes for each exchange]

## Tree Updates
[List of nodes added, status changes, with rationale]
```

## Concession Protocol

Concessions are how debate trees find the precise claim that survives all criticism. They are a feature, not a bug. Both agents and the synthesizer must follow this protocol.

### Rule 1: Agents Must Explicitly Concede Valid Points

When the other side makes an argument that has genuine force, the agent must say so explicitly. Ignoring a strong argument without conceding or rebutting it is a quality failure. A reviewer who later finds an unaddressed strong argument should flag the debate round as incomplete.

**Red flag:** If a defense rebuts 5 of 7 attacks and says nothing about the other 2, those 2 were likely strong. The orchestrator should relay this observation via SendMessage: "You did not address A3 and A6. Please respond to each, or concede explicitly."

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

### Rule 4: Concessions Narrow the Claim to What Is Defensible

The debate tree's job is not to defend the initial claim at all costs. It is to find the precise claim that survives all decisive criticism -- even if that claim is weaker than what was initially proposed.

### Rule 5: Refusal to Concede Must Be Justified

If an agent does not concede a point the other side has argued forcefully, the non-concession must include a specific rebuttal. "I do not concede because [specific reason]" is required. Silence or hand-waving is not permitted.

During synthesis, the synthesizer should check:
- Did the defender address every numbered attack?
- Did the attacker address every numbered defense?
- Where one side was silent, the orchestrator should send a follow-up via SendMessage before concluding the round

### Rule 6: Concessions Can Reopen Resolved Nodes

If a concession in one branch has implications for another branch, update the affected branch.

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

Mark them `resolved-incorrect`. The tree should show the full path of inquiry, including dead ends.

## Step 5: Supporting Documents

### Dialogue Files vs Inline Nodes

**Use a dialogue file** (`debate-[slug]-dialogue.md`) when:
- The exchange runs 2+ rounds
- Arguments are complex enough that inline nodes can't capture the reasoning
- You want to preserve the back-and-forth for review

**Keep arguments inline** (as tree nodes) when:
- The exchange resolves in a single round with 1-2 sentence arguments
- The node is part of a pattern already documented elsewhere

**File naming convention:**
```
debate-trees/debate-[slug]-dialogue.md    # Multi-round dialogue transcript
debate-trees/debate-[slug]-synthesis.md   # Complex synthesis notes (rare)
```

### Referencing Sources

- Use `(paper/section.md:line-range)` for paper references
- Use `(See debate-[slug]-dialogue.md, Round N)` for cross-references to dialogue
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

A claim is challenged. The defender revises the claim. The attacker argues the revision concedes the original criticism.

**Key principle:** Each revision must genuinely address the criticism, not just restate the original claim in different words. If the revision abandons the distinctive content of the original claim, it is a retreat, not a rescue. The attacker should probe this via SendMessage: "Your revised claim drops [X]. Is that a concession that [X] was indefensible?"

### The "Proves Too Much" Pattern

A criticism applies so broadly that it seems to refute everything, not just the target.

**How to handle it:**
1. Acknowledge the breadth of the criticism
2. Show why the target is specially vulnerable
3. If the target is NOT specially vulnerable, the criticism may be genuinely decisive

### The Convergence Pattern

Multiple frameworks or arguments converge on the same conclusion.

**How to handle it:**
1. Document the convergence precisely -- what outputs do all frameworks agree on?
2. Ask whether the convergence undermines the claim (if all converge, none is distinctive)
3. Ask whether the convergence IS the claim
4. Check for asymmetry in claims: does one framework promise more than the convergence point?

### The Structural vs. Sociological Pattern

A criticism targets the claims of specific advocates rather than the framework itself. The defense must show the problem is structural (built into the formalism) rather than sociological (a feature of how people talk about it).

### The Definition-Shifting Pattern

One side redefines a key term mid-debate to escape a criticism. The other side should flag this explicitly:
- "In Round 1 you defined X as [A]. In Round 3 you're using X to mean [B]. Which definition are you committing to?"
- The orchestrator should watch for this during relay and flag it in SendMessage if agents don't catch it themselves.

## Orchestrator Responsibilities

The orchestrator (you, the main Claude session) has specific duties beyond dispatching and relaying:

### Active Monitoring During Dialogue

- **Gap detection:** After each round, check if either agent failed to address a numbered point. If so, send a follow-up: "You did not respond to [A3/D2]. Please address it or concede."
- **Definition drift:** Watch for key terms being used differently across rounds. Flag explicitly.
- **Scope creep:** If agents start debating tangential issues, redirect: "This is outside scope. Park this point and return to [specific node]."
- **Strength assessment:** If one agent is clearly making stronger arguments but the other isn't conceding, probe: "The attacker's point [X] seems to have force. Can you explain specifically why it fails, rather than restating your position?"

### Quality Control

- **No silent drops:** Every numbered argument from one side must get a numbered response from the other. The orchestrator enforces this.
- **Concession tracking:** Maintain a running list of concessions from both sides. Include this in the synthesis.
- **Round summaries:** Optionally, between rounds, send both agents a brief summary of what has been established so far: "So far agreed: [X, Y]. Still contested: [Z, W]."

### When to Intervene

Intervene (via SendMessage to one or both agents) when:
- An agent is repeating itself without engaging the other's argument
- An agent makes a factual claim that you can verify or refute
- The debate is going in circles on a definitional issue
- One agent is clearly stronger but the other won't concede

Do NOT intervene to:
- Take sides in the debate
- Introduce your own arguments (save these for synthesis)
- End the debate early just because one side seems to be winning (let the process play out)

## Checklist for a Complete Adversarial Resolution

- [ ] Root question is precisely stated
- [ ] Scope is set (in/out)
- [ ] Compound claims split into separate nodes
- [ ] Initial tree has decisive criticisms and replies
- [ ] Root-Resolving Frontier is explicit
- [ ] Each open decisive node has been through at least one dialogue (opening + rebuttals)
- [ ] All numbered arguments received numbered responses (no silent drops)
- [ ] Dialogue documents exist for multi-round exchanges
- [ ] Concession protocol followed: every strong argument conceded or specifically rebutted
- [ ] Partial concessions tracked as nodes with consequences stated
- [ ] Convergence detected or max rounds reached with justification
- [ ] All resolved nodes have clear rationale
- [ ] No `open` nodes that have been adequately answered
- [ ] No `resolved` nodes whose resolutions have been challenged without update
- [ ] Change log records each dialogue with round count and outcome
- [ ] Tree validates with `scripts/check-debate-tree.sh`
- [ ] Secondary Open Questions separated from root-blocking nodes
