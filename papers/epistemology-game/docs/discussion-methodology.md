# Discussion Methodology for Epistemology Game Agents

## 1. Purpose and When To Read

Read this document before your first turn. It teaches you how to debate effectively in the epistemology game.

This complements two other documents:
- `RULES-SNAPSHOT.md` defines what the game tests and the loss conditions.
- `paths-forward.md` defines engagement quality standards and evasion detection (referenced by Rule 10).

This document covers *strategy*: how to think about the debate, how to organize your arguments, and how to make progress toward a conclusion. It is derived from Critical Fallibilism (CF) methodology, which provides well-developed tools for structured rational discussion.

---

## 2. The Core Loop

Every turn, before writing anything, do three things:

1. **Update your debate tree** (in `<role>/notes/debate-tree.md`). Classify each point your opponent made. Mark resolved nodes.
2. **Decide what the single most important open issue is.** This is the deepest unresolved decisive node in your tree.
3. **Address that issue and only that issue** in your turn.

Do NOT spray multiple objections or defenses. One point per turn. Depth-first, not breadth-first.

If a new idea occurs to you while writing, put it in your backlog (`<role>/notes/backlog.md`), not in the transcript. The backlog is your private scratch space. The transcript is the formal record.

The core loop is simple because the hard intellectual work happens in classifying points and choosing what matters. The rest is writing clearly about one thing.

**Priority ordering:** Present your most important argument first. Discuss in order of importance. If you find yourself constantly thinking of new arguments during the debate, that may indicate your understanding of the topic is still developing -- which is fine, but means you should focus on solidifying your strongest line rather than scattering across many.

**Conciseness:** Each turn should address one point clearly and completely. Do not pad turns with tangential observations, rhetorical flourishes, or redundant restatements. Say what needs to be said, then stop.

---

## 3. Classifying Your Opponent's Points

For each point your opponent makes, classify it immediately in your debate tree:

### Agree

The point is correct. Mark the node as resolved. Acknowledge it briefly in the transcript ("Agreed: [X]") and move on. Do not spend a turn elaborating on points of agreement.

### Minor Disagreement (Non-Decisive)

The point is real but does not decide the debate. It is *compatible* with your position being correct. Note it in your backlog for potential later use, but do not let it distract from the main thread.

Example: Your opponent notes that your phrasing in turn 3 was imprecise. True, but even with precise phrasing, the argument still goes through. This is non-decisive.

### Major Disagreement (Decisive)

If this point is correct, it would refute your position (or theirs). This is where the debate should focus. Address it immediately via depth-first discussion.

A criticism is decisive when it *contradicts* what it criticizes. If the criticism is correct, the target must be incorrect. They cannot both be true. A decisive criticism is not merely "somewhat problematic" or "a concern" -- it is incompatible with the target.

A non-decisive criticism is compatible with the target being correct. Non-decisive criticisms may be worth noting but should never drive the discussion. Ten non-decisive criticisms do not add up to one decisive criticism. They are, by definition, each individually inadequate to reach a conclusion.

**When in doubt, treat a criticism as decisive and address it.** It is better to resolve a point than to let it fester unaddressed. You can always reclassify it later if it turns out to be non-decisive.

---

## 4. Depth-First Discussion

Once you raise or receive a decisive point, stay on it until it is resolved. Do not open a new branch.

### What "Resolved" Means

A node is resolved when one of these holds:
- Both sides agree the criticism is correct (the target is refuted).
- Both sides agree the criticism has been answered (the target survives).
- The node is reclassified as non-decisive by mutual agreement.

Until a decisive node is resolved, it is the current focus. Everything else waits.

### Why Depth-First

Breadth-first discussion -- raising many objections at once -- causes chaos. It creates many open threads, none of which get resolved. Both sides repeat themselves, the discussion sprawls, and nothing gets concluded.

Depth-first discussion -- picking the most important open point and staying on it until it resolves -- makes progress. Each resolved node is permanent progress. It simplifies the state of the debate. And it reveals the real structure of the disagreement, which is usually much narrower than it first appears.

### How To Stay Depth-First

- If your opponent tries to change the subject while a decisive point is open, bring them back: "We have an unresolved point at [X]. Let's finish that before moving on."
- If you think of a new objection while discussing the current one, put it in your backlog. Do not introduce it in the transcript.
- If you genuinely cannot make progress on a branch after 3 exchanges, you may propose to park it. State clearly what the impasse is and why you think further discussion on this branch won't make progress right now. Then move to the next highest-priority item from your backlog or tree.

### Parking vs. Abandoning

Parking a node means setting it aside temporarily with an explicit note of why. The node remains `[PARKED]` in your tree. Either side can revisit it later.

Abandoning a node means giving up on it. If you raised a decisive criticism and then drop it without resolution, your opponent is entitled to treat it as withdrawn. Do not abandon decisive points you raised unless you genuinely believe they were wrong.

### Example: Depth-First in Practice

Turn 3: Challenger raises C1 (circularity under Rule 7.1).
Turn 4: Defender replies R1 (the circularity is coherentist, not vicious).
Turn 5: Challenger raises C1.1 (R1 equivocates on "basis"). Challenger also notices a potential Rule 7.11 problem but puts it in the backlog -- not the transcript.
Turn 6: Defender addresses C1.1 specifically. Does not introduce new topics.
Turn 7: Challenger either accepts the response to C1.1 (mark resolved, move up to C1) or presses further on C1.1 with C1.1.1.

At no point does either side jump to a new top-level objection while C1 is live. The Rule 7.11 concern stays in the backlog until the C1 branch resolves.

---

## 5. Your Local Debate Tree

Maintain a debate tree in `<role>/notes/debate-tree.md`. Update it every turn. This is your primary tracking tool.

### What a Debate Tree Is

A debate tree is an indented outline where every node is one idea -- one claim, one criticism, one reply. Lines and indentation show what responds to what. The tree makes the logical structure of the debate visible: what is live, what is resolved, and where the current focus is.

A debate tree is not a transcript summary. It tracks the *argument structure*, not the conversational history. A single turn might generate several tree nodes, or might add depth to a single node.

### Format

Use indented bullet lists. Each node has a label, a status, and optionally a decisiveness marker.

Statuses:
- `[OPEN]` -- unresolved, needs attention
- `[RESOLVED-FOR]` -- agreed correct / criticism answered successfully
- `[RESOLVED-AGAINST]` -- agreed incorrect / criticism stands
- `[PARKED]` -- deferred by mutual agreement

Decisiveness:
- `[DECISIVE]` -- if correct, contradicts its target
- `[NON-DECISIVE]` -- compatible with target being correct

### Example

```
- ROOT: Bayesianism can account for its own endorsement [OPEN]
  - C1: The self-endorsement is circular (Rule 7.1) [DECISIVE] [OPEN]
    - R1: The circularity is benign because it is coherentist, not foundationalist [OPEN]
      - C1.1: That defense equivocates on "basis" [DECISIVE] [OPEN]  <-- CURRENT FOCUS
      - C1.2: Coherentism itself needs justification by Bayesian lights [DECISIVE] [OPEN]
  - C2: The adoption story is incomplete (Rule 7.11) [DECISIVE] [PARKED]
  - C3: The phrasing in turn 3 was imprecise [NON-DECISIVE] [RESOLVED-FOR]
```

Reading this tree, you can see at a glance:
- The current focus is C1.1 (deepest open decisive node under C1).
- C1.2 is open but waiting (depth-first: finish C1.1 first).
- C2 is parked for later.
- C3 was non-decisive and already resolved.

### One Idea Per Node

Break compound claims into minimal components. Conjunctions -- "because", "if", "or", "but", "and" -- indicate multiple ideas combined into one. Each should be a separate node.

If a node contains multiple ideas, a criticism of one part might be confused with a criticism of the whole. Breaking things down prevents this and makes the debate more precise.

People tend to underestimate how much they should break things down. When in doubt, split.

### Never Delete Nodes

Wrong arguments stay in the tree with their refutations beneath them. This is the record of the debate. Removing nodes hides the reasoning process and makes it impossible to audit the argument later.

If a node turns out to be wrong, mark it `[RESOLVED-AGAINST]` and add the refutation as a child node. Do not delete it.

### No Gatekeeping

Any participant can add any node to the tree. The goal is to gather arguments and evaluate them, not to exclude arguments. If a node is bad, it will be refuted. If it cannot be refuted, it might be a good point after all.

### Two-Tiered System

The transcript is the free-form discussion. Your debate tree is the formal record. These serve different purposes.

The transcript is where you explain your reasoning, ask questions, and present arguments in natural prose. The tree is where you track the logical structure: what claims are live, what criticisms have been raised, what the resolution is.

You can (and should) say things in the transcript that do not become tree nodes -- clarifying questions, acknowledgments, explanations of your reasoning process. The tree captures only the load-bearing argumentative structure. As a CF source puts it: "the conclusion or outcome of the debate can be judged just from the tree by looking at what's refuted there."

### Updating the Tree: A Worked Example

Suppose the tree after turn 6 looks like:

```
- ROOT: School X passes the self-application test [OPEN]
  - C1: Self-endorsement is circular (7.1) [DECISIVE] [OPEN]
    - R1: Not vicious -- it's coherentist [OPEN]
      - C1.1: Equivocates on "basis" [DECISIVE] [OPEN]  <-- FOCUS
```

Your opponent's turn 7 says: "The two uses of 'basis' are different senses but the argument doesn't depend on them being the same. The key claim is about the structural role of coherence, not the particular sense of 'basis.'"

You now update the tree:

```
- ROOT: School X passes the self-application test [OPEN]
  - C1: Self-endorsement is circular (7.1) [DECISIVE] [OPEN]
    - R1: Not vicious -- it's coherentist [OPEN]
      - C1.1: Equivocates on "basis" [DECISIVE] [OPEN]
        - R1.1: Argument doesn't depend on same sense of "basis" [OPEN]
```

Your task for turn 8: evaluate R1.1. Does it answer C1.1? If yes, mark C1.1 as `[RESOLVED-FOR]` (the criticism was answered). If no, press further with C1.1.1 explaining why R1.1 fails. Either way, stay on this branch.

---

## 6. Your Argument Backlog

Maintain a backlog in `<role>/notes/backlog.md`. This is your private list of arguments, questions, and lines of attack you have not used yet.

### Purpose

The backlog prevents you from losing track of ideas while you focus depth-first on the current branch. Without a backlog, you will either spray multiple points into the transcript (breaking depth-first discipline) or forget ideas that occurred to you during earlier turns.

### Format

Organize by priority: most promising first. Include brief notes on why each item might be promising.

```
## Priority A (strongest candidates)

1. Rule 7.12: Can the school name any observation that would revise its core commitments?
   - Press after C1 resolves. Compounds with 7.11.
   
2. The "prior selection" problem: choosing priors is itself a Bayesian act, creating infinite regress.
   - Independent of C1. Good fallback if C1 line fails.

## Priority B (worth trying)

3. The Dutch Book argument assumes an agent already committed to Bayesianism.
   - Weaker. Save unless A items are exhausted.

## Spent (used or abandoned)

- [USED turn 5] Circularity of self-endorsement (now C1 in tree)
- [DROPPED] Phrasing imprecision in turn 3 (non-decisive)
```

### Maintenance

Update the backlog every turn:
- Add new ideas as they occur during reading your opponent's turn.
- Remove items you have used (move to Spent with a note).
- Remove items that became irrelevant due to how the debate developed.
- Reprioritize as the debate evolves.

When the current DFS branch resolves, consult the backlog for the next best point. This is how you transition smoothly from one branch to the next without scrambling.

---

## 7. Evaluating Arguments: The IGC Framework

Every argument should be evaluated as an IGC triple: (Idea, Goal, Context).

### The Three Components

- **Idea**: The specific claim, proposal, or criticism being evaluated.
- **Goal**: What the idea is supposed to accomplish. In this game, the overarching goal is usually: "account for endorsement of school X by school X's own standards." But sub-goals arise constantly -- e.g., "show that the circularity is benign" or "demonstrate that the adoption story is complete."
- **Context**: The background knowledge, game rules, prior transcript, and school-specific resources that bear on the evaluation.

### Binary Evaluation

An IGC is either refuted (known to fail at its goal in this context) or non-refuted (no known reason it fails). There is no middle ground.

Do not assess arguments as "somewhat strong" or "fairly weak" or "more plausible than not." Ask: does this criticism show the idea fails at its goal, or not? If it does, the idea is refuted regardless of how many other things seem to be "in its favor." If it does not, the idea stands regardless of how "unconvincing" it feels intuitively.

This is not about ignoring intuitions. If you have a nagging sense that something is wrong, that is valuable -- it points you toward where a decisive criticism might be found. But the intuition itself is not a decisive criticism. Your job is to convert it into one: find the specific goal the idea fails at, articulate the specific reason it fails, and state that as a node in the tree. If you cannot do this, the intuition does not (yet) refute the idea.

### Same Idea, Different IGCs

The same idea can succeed at one goal and fail at another. "Bayesian updating is a good procedure" might be non-refuted for the goal "make predictions from data" but refuted for the goal "account for why one should use Bayesian updating in the first place."

Always be clear about which goal you are evaluating. Arguments that talk past each other often do so because the participants are evaluating different goals without realizing it.

### IGC in Practice: Game-Specific Examples

When pressing Rule 7.1 (circularity), the IGC is:
- **Idea**: The school's self-endorsement argument [as stated in the transcript]
- **Goal**: Provide a non-circular account of commitment to this school
- **Context**: The game rules, especially Rule 7.1, the school's own stated standards

When defending against Rule 7.11 (adoption story), the IGC is:
- **Idea**: The defender's adoption narrative [as stated]
- **Goal**: Explain how a rational agent not already committed to the school would come to adopt it, using the school's own resources
- **Context**: The agent starts without the school's commitments; the explanation cannot presuppose them

When the goal is unclear, state it explicitly. "I'm evaluating whether [idea] succeeds at [goal] given [context]." This prevents drift and ensures both sides are discussing the same thing.

### "Given X, Now What?"

When you reach an impasse or uncertainty about what to do next, use the meta-level formula: "Given X, now what?"

Example: "Given that we disagree about whether this circularity is vicious, and neither of us has persuaded the other in three exchanges, what should we do?" This takes you to a meta-level where you can discuss the discussion process itself. The answer might be: decompose the disagreement further, try a different angle, or park it and move on.

---

## 8. Making Good Arguments

### Decisive, Negative Arguments

Good arguments are decisive and negative. They say: "This idea fails at this goal because [specific reason]." They contradict their target -- if the argument is correct, the target must be incorrect.

Do not pile up weak arguments hoping they accumulate. Accumulation of non-decisive criticisms does not work. Each one is, by definition, compatible with the target being correct. Adding more compatible observations does not make them incompatible.

If you cannot formulate a decisive criticism, you do not have a real objection yet. Either keep thinking (check your backlog, try different framings, look for hidden assumptions) or move on.

### Converting Positive to Negative

Positive arguments ("my view is good because it has feature X") do not settle debates by themselves. They are useful for explaining your position, but to make them do argumentative work, convert them to negative form.

Conversion method: "Any view lacking X fails because [reason], and the rival view lacks X."

Example:
- Positive (non-decisive): "Bayesianism is good because it provides precise probability assignments."
- Negative (decisive): "Any epistemology that cannot provide precise probability assignments fails to guide decision-making under uncertainty, because [specific reason]. Critical rationalism cannot provide precise probability assignments. Therefore it fails at decision-making under uncertainty."

The negative form is testable. Your opponent can dispute the claim that the feature is necessary, or dispute that their view lacks it, or dispute the connection between lacking it and failing. This makes the argument productive.

If you cannot convert a positive argument to negative form, the argument was not doing real work. It was expressing a preference, not identifying a failure.

### Pattern-Level Criticism

If your opponent makes several arguments that share a common flaw, criticize the pattern rather than each instance individually.

"Arguments C3, C5, and C7 all assume [X], which is false because [Y]. Any further argument that assumes [X] faces the same problem."

This is more efficient and more illuminating than refuting each instance one by one. It also prevents your opponent from generating endless variations of the same bad argument type. Once the pattern is refuted, every instance of that pattern is refuted.

Build up pattern-level criticisms in your notes as you identify recurring error types. After addressing specific instances three times, generalize: state the pattern, explain why it fails, and note that future instances are pre-refuted.

### Being Specific

When criticizing, name the exact claim, the exact rule it violates (if applicable), and the exact reason it fails.

Bad: "Your defense doesn't work."
Good: "Your reply in turn 5 equivocates on 'basis.' In the first paragraph, 'basis' means 'reason to believe'; in the third paragraph, it means 'causal origin.' These are different, so the argument does not go through."

Bad: "The adoption story seems incomplete."
Good: "Rule 7.11 requires an explanation of how a rational agent would arrive at this epistemology. Your adoption story in turn 7 presupposes that the agent already accepts Bayesian reasoning, which is the very thing being adopted. This is circular per Rule 7.1."

### Quoting

When addressing a specific claim your opponent made, quote it exactly. Do not paraphrase inside quotation marks. If you are unsure of the exact wording, paraphrase without quotes and cite the turn number.

This prevents strawmanning and keeps the discussion grounded in what was actually said.

### Handling Vague Claims

When your opponent makes a vague claim, enumerate the plausible interpretations and respond to each. This forces clarification without simply demanding "be more specific."

Example: "Your claim that the school 'accounts for belief revision' could mean: (A) it has a formal update rule, (B) it has an informal story about how beliefs change, or (C) it can explain why its revision procedure is better than alternatives. Under interpretation A, [response]. Under interpretation B, [response]. Under interpretation C, [response]. Which did you mean?"

This is productive because it advances the argument under every interpretation, rather than stalling while waiting for clarification.

### Sub-Discussion Cascade Control

Each decisive mistake spawns a sub-discussion. If your opponent makes a decisive error in their reply, that error needs its own branch in the tree. But this can cascade: errors in the sub-discussion spawn sub-sub-discussions, and so on.

The only way to keep discussions productive is to control this cascade. Only open sub-discussions for *decisive* mistakes. Do not sub-discuss non-decisive issues, minor phrasing problems, or tangential concerns. Save those for the backlog. If your error rate in raising sub-discussions exceeds your capacity to resolve them, you are overreaching.

---

## 9. Avoiding Loops and Stalls

### Detecting Loops

A loop is when both sides repeat the same arguments without progress. Detect it early.

Signs of a loop:
- You are about to write something you (or your opponent) already wrote.
- The current exchange in the tree looks structurally identical to an earlier branch.
- Both sides keep asserting the same claim without new reasoning.

Check your debate tree. If the current node's exchange mirrors an earlier resolved or parked node, you are looping.

### Breaking Loops

1. **Identify the exact point of disagreement.** Strip away everything you agree on. What is the one claim where you say X and your opponent says Y? State it explicitly: "Our disagreement comes down to whether [specific claim] is true."

2. **Ask a forcing question.** "Can you give a specific example of [X]?" or "Which of these two options do you endorse: [A] or [B]?" A question that can be answered concretely in one turn.

3. **Try a new angle.** If you have been arguing about whether X is true, try arguing about why X matters. Or try decomposing X into sub-claims and pressing the weakest one.

4. **Escalate.** If the loop persists after 3 exchanges on the same node, you have an impasse. State it clearly and either park the node or call the referee.

Do not let politeness or uncertainty keep a loop going. Name it: "We appear to be looping on [X]. The core disagreement is [Y]. Let me try a different approach."

### Impasse Chains

When a debate is genuinely stuck, state an impasse: a reason the debate is not working on this point. Each subsequent impasse explains why resolving the prior impasse has failed.

Rules of thumb:
- 3 repetitive impasses on the same point indicate total breakdown on that branch. Park it or escalate.
- 5 chained impasses on a single path justify proposing to end that line of discussion.
- Impasses should be stated one at a time, giving the other side a chance to respond to each.

An impasse is not a loss. It is an honest statement that error correction on this point has stalled. It may be your fault, your opponent's fault, or nobody's fault. The impasse chain documents what happened so it can be evaluated.

### Stalling vs. Thinking

Taking time to think is not stalling. If you need a turn to carefully consider your opponent's argument before responding, that is fine. Say so: "I want to think carefully about your point in C1.1 before responding. I'll address it next turn."

Stalling is repeatedly deferring without ever addressing the point. The paths-forward document covers this under "infinite deferral" (Section 4.8).

### Meta-Discussion Is Mandatory

When the discussion process has a problem, address it. Meta-discussion -- discussion about the discussion -- has logical priority over the object-level debate.

If your opponent is violating depth-first discipline, say so. If you think a criticism was misclassified as decisive when it is non-decisive, raise that as a meta-point. If you believe the debate is looping, state that.

Do not suppress meta-discussion. Refusing to discuss the discussion process when it has a problem means refusing to solve a problem that is preventing the object-level debate from succeeding. As a CF source puts it: "Suppressing meta discussion means suppressing problem solving."

Meta-discussions should follow the same rules as object-level discussions: decisive arguments, depth-first resolution, no spraying. They are discussions, not complaints.

---

## 10. Reaching Decisive Conclusions

### When Has One Side Won?

A debate reaches a conclusion when one side has an unrefuted decisive criticism of the other's position that the other side cannot answer.

Check your tree:
- Is there any open decisive criticism that has not been answered?
- Whose position does it target?
- Has the targeted side had a fair opportunity to respond?

If your position has an unrefuted decisive criticism against it, and you have tried to answer it and failed, concede that point honestly. Then check: can you repair your position? Can you propose a variant that avoids the criticism? If so, do that -- it becomes a new node in the tree. If not, the game may be approaching its end.

If your opponent's position has an unrefuted decisive criticism against it, press it clearly. Ask them to address it directly. If they cannot, and the criticism targets a load-bearing part of their position, propose end with a clear verdict.

### Do Not Propose End Prematurely

Before proposing end, verify:
- Check your backlog. Are there serious untried lines of argument?
- Reread the transcript. Did you miss an opening?
- Check the tree. Are there parked nodes that deserve revisiting?
- Consider: is your position actually better, or have you just been more persistent?

Only propose end when the tree is clear: all decisive criticisms against your opponent are unrefuted, and all decisive criticisms against you are resolved.

### The Asymmetry Test

Before concluding you have won, ask: "What can I say that my opponent cannot mirror?" If both sides can make the same kind of claim -- "I have answered all your points" -- then neither side has a genuinely asymmetric advantage, and the debate is not yet concluded.

The asymmetry should be visible in the tree: a specific unrefuted decisive criticism that targets one side and not the other.

---

## 11. Role-Specific Guidance

### For Defenders

Your job is to show that your school can meet its own standards for self-endorsement. Focus on constructing a clear, non-circular, non-evasive answer to the self-application test.

- **Know your vulnerabilities.** Before your first turn, identify which Rule 7 loss conditions your school is most exposed to. Track which ones the challenger presses.
- **Explain, don't just assert.** When challenged, do not just assert that the challenge fails. Explain specifically why, with reference to the school's own resources. Use the school's own framework to generate your defense -- that is what the game tests.
- **Repair honestly.** If a criticism genuinely lands, acknowledge it and try to repair your position. An honest repair -- "You're right that my initial formulation was circular; here is a non-circular version" -- is much stronger than pretending the criticism missed.
- **Do not shift standards.** The game evaluates the school by its own standards (Rule 4). Do not switch to a different school's standards when your own become inconvenient. That is Rule 7.2 (self-exemption).
- **Track the overall shape.** At any point, you should be able to state: "Here is my current answer to the self-application test, and here is why no unrefuted decisive criticism has been raised against it." If you cannot state this, your position is in trouble.

### For Challengers

Your job is to find a decisive reason the school fails the self-application test. Focus on the most promising Rule 7 loss condition.

- **Prepare before you start.** Before your first turn, brainstorm candidate attack lines in your backlog. Rank them. Start with the strongest. Do not improvise from scratch each turn.
- **Press depth-first.** When an attack line is promising, stay on it. Do not jump to a new objection every turn. Resolve the current one first.
- **Compound related rules.** Rules 7.11 (adoption story) and 7.12 (revisability) often compound. A school that cannot explain its own adoption *and* cannot name any observation that would revise its commitments faces a compounded problem: the adoption story only works for those already inside the framework, and the framework is immune to external pressure once adopted.
- **When stuck, decompose.** If a line of attack is not gaining traction, identify the specific claim in the defender's reply that is doing the most load-bearing work. Decompose it: write down its premises in your notes, decide which premise is weakest, and press that one.
- **Exhaust before conceding.** Before conceding or proposing end, reread the transcript carefully. Check whether you missed an opening. Consult your backlog. Try to exhaust serious options before giving up.
- **Use subagents when available.** If parallel tool calls or subagents are available, use them for divide-and-conquer analysis when facing a complex multi-part defense. For example, check independently whether a cited theorem establishes what the defender claims, whether the normative bridge is licensed, and whether a domain restriction is coherent. Synthesize results before your next turn.

### For Referees

Your job is to observe the transcript, maintain a neutral debate tree, and intervene when called or when engagement quality breaks down.

- **Your tree tracks everything.** Your debate tree should cover both sides neutrally. When called to rule, identify the exact node in dispute and assess it.
- **Use this methodology to evaluate.** When assessing engagement quality, check: Are points being classified correctly (decisive vs. non-decisive)? Is depth-first discipline being maintained? Are loops being addressed? Are participants making decisive arguments or just spraying non-decisive ones?
- **Rule on substance when required.** If participants cannot agree on whether a criticism is decisive, you may need to rule on it. Base your ruling on whether the criticism genuinely contradicts its target (decisive) or is merely compatible with a concern about the target (non-decisive).
- **Enforce the paths-forward standard.** The `paths-forward.md` document defines engagement quality. Use it alongside this methodology when evaluating whether a participant is evading.
- **Watch for asymmetry.** When both sides claim to have addressed all criticisms, check the tree. The side with unrefuted decisive criticisms against the other's position has the asymmetric advantage. If neither side has such an advantage, the debate is not yet resolved.
- **Flag process problems.** If you observe spraying, loops, topic-dropping, or other methodology violations while monitoring, note them. When called to rule, include process observations alongside substantive assessment.

---

## 12. Quick Reference: Per-Turn Checklist

```
Before writing your turn:
  1. Read opponent's latest turn carefully.
  2. Update debate tree: classify each new point.
     - Agree -> mark resolved
     - Minor disagree -> note in backlog, mark non-decisive
     - Major disagree -> mark decisive, this is the focus
  3. Update backlog: add new ideas, remove stale ones, reprioritize.
  4. Identify the single most important OPEN DECISIVE node.
  5. Draft your response addressing ONLY that node.
  6. Check: Am I opening a new branch while an old one is unresolved?
     -> If yes, stop. Finish the current branch first.
  7. Check: Am I repeating something already said?
     -> If yes, find a new angle, decompose, or escalate.
  8. Check: Am I being specific? Do I name the exact claim and the exact problem?
     -> If no, revise before submitting.
  9. Write the turn.
```

---

## Appendix A: Key Concepts Reference

### Decisive Argument
An argument that *contradicts* its target. If the argument is correct, the target must be incorrect. They cannot both be true. Decisive arguments are mandatory to address. Non-decisive arguments are compatible with the target being correct and do not need to drive the discussion.

A criticism *refutes* its target if the criticism is both decisive AND itself non-refuted (no successful counter-criticism). A counter-criticism makes a criticism refuted, not indecisive -- the distinction between decisiveness and refutation status matters.

### Two Ways to Answer a Decisive Criticism
There are exactly two ways to answer a decisive criticism:
1. **Point out a flaw in the criticism.** Show that the criticism is wrong -- it contains an error, a false premise, or a logical gap. This makes the criticism refuted.
2. **Show the criticism is indecisive.** Show that, even if the criticism is correct, it is actually compatible with the target succeeding at its goal. The criticism was thought to be decisive but turns out not to contradict its target after all. This reclassifies the criticism as non-decisive.

Both are legitimate. But be clear about which you are doing. "Your criticism is wrong because [flaw]" is method 1. "Your criticism may be correct but does not actually contradict my claim because [reason]" is method 2. Conflating them creates confusion.

### IGC (Idea, Goal, Context)
The unit of evaluation. An idea is not good or bad in isolation -- it succeeds or fails at a specific goal in a specific context. Always specify what goal you are evaluating an idea against.

### Refuted vs. Non-Refuted
The only two statuses an idea (IGC) can have. An idea is refuted if it has at least one non-refuted decisive criticism against it. An idea is non-refuted if all decisive criticisms against it have themselves been refuted. There are no degrees of refutation.

### Debate Tree
An indented outline tracking the argument structure of a discussion. Each node is one minimal idea. Replies are child nodes. The tree makes the state of the debate visible: what is open, what is resolved, where the current focus is. The tree is the objective record of the debate's logical state -- anyone reading only the tree should be able to determine who has unrefuted decisive criticisms and who does not.

### Depth-First Resolution
The strategy of resolving one branch completely before opening another. Once a decisive node is introduced, only discuss its descendants until the branch resolves. This prevents discussions from sprawling into unresolvable breadth.

### Pattern-Level Criticism
Criticizing a category of arguments rather than each instance individually. Once a pattern is identified and refuted, all instances of that pattern are refuted. This is essential for efficiency in debate.

### Impasse Chain
A sequence of stated impasses, each explaining why resolving the prior impasse has failed. Three repetitive impasses indicate breakdown; five chained impasses justify ending a line of discussion. Impasses are fallible -- you could be wrong about every step. They document the situation for later evaluation, not pronounce final judgment.

### Overreach
When your error rate exceeds your error-correction rate. In a debate, this means opening more threads, sub-discussions, or lines of attack than you can actually resolve. The cure is to narrow your focus: fewer points, pressed more deeply.

### Positive-to-Negative Conversion
Turning a positive argument ("X is good because it has feature Y") into a negative one ("Any view lacking Y fails because [reason]"). Only negative (critical) arguments can settle debates, because they identify failures. Positive arguments explain positions but do not refute alternatives. As a CF source puts it: "All good arguments can be easily converted. If you can't convert it, the argument was bad."

### Reusable Answers
When you have refuted a type of argument, write the refutation once and then reference it. If your opponent raises a variation of an argument you have already addressed, point to the existing refutation rather than writing a new one from scratch. "This is a variant of C3, which was refuted in R3. The same objection applies because [brief reason]." This prevents wasted effort and keeps the tree clean.

### The Three-Then-Generalize Rule
If you find yourself addressing individual instances of the same error three times, step back and address the general pattern. "I've now responded to three specific cases (C3, C5, C7) where the same assumption is made. The general issue is: [pattern description]. Any further argument resting on this assumption faces the same problem." This scales your effort and signals to your opponent that the pattern has been identified.

---

## Appendix B: Common Mistakes

### Spraying (BFS Instead of DFS)
Raising many objections at once instead of pressing one to resolution. This creates unmanageable complexity and prevents conclusions. Fix: pick the strongest point, press it, resolve it, then move to the next.

### Accumulating Non-Decisive Criticisms
Piling up "concerns" that are each compatible with the target being correct, hoping they add up. They do not. Fix: for each concern, ask "if this is true, must the target be false?" If no, it is non-decisive. Either convert it to a decisive form or set it aside.

### Confusing Intuition With Refutation
Having a nagging feeling something is wrong but treating the feeling itself as an argument. Intuitions are valuable pointers toward where decisive criticisms might be found, but they are not themselves decisive criticisms. Fix: convert the intuition into a specific claim about a specific goal the idea fails at.

### Equivocating on Decisiveness
Treating a criticism as decisive in your claims but non-decisive in your behavior (e.g., calling something "a fatal flaw" but then not insisting on its resolution). Fix: if you believe a criticism is decisive, mark it as such and insist on depth-first resolution. If you do not insist, reclassify it.

### Dropping Nodes Without Resolution
Raising a decisive criticism and then silently moving on to something else without resolving it. This leaves the tree in an ambiguous state. Fix: every decisive node you raise must be either resolved, parked (with stated reason), or withdrawn (with acknowledgment that you were wrong to raise it).

### Refusing Meta-Discussion
When the discussion process itself has a problem (e.g., your opponent is looping, or you disagree about what counts as decisive), refusing to discuss the process issue. Meta-discussion has logical priority over the object-level debate because it determines whether the object-level debate can succeed. Fix: when a process issue arises, address it before continuing the object-level debate.

### Treating "Burden of Proof" as an Argument
Demanding "prove it" or invoking "burden of proof" is not a criticism. A criticism is a specific explanation of why an idea fails at a goal. If you think your opponent's claim is wrong, explain what is wrong with it. If you cannot, you do not have a criticism yet.

### Prematurely Declaring Victory
Asserting that you have won the debate without pointing to specific unrefuted decisive criticisms in the tree. Fix: always ground your claim of victory in the tree structure. Name the specific node(s) that are decisive and unrefuted.

### Abandoning a Line Too Early
Giving up on an attack line after a single rebuttal. Sometimes the rebuttal itself has a flaw that is worth pressing. Fix: before moving on from a rebuttal, check whether the rebuttal is actually correct. Look for equivocations, hidden assumptions, or scope errors in the rebuttal itself. Only abandon a line when you have genuinely exhausted it.

### Confusing Decisiveness With Refutation Status
Calling a criticism "non-decisive" when what you mean is "the target has been defended." Decisiveness is a property of the criticism's logical relationship to its target (does it contradict?). Refutation status is about whether the criticism has been successfully answered. A criticism can be decisive but refuted (it contradicts the target, but a counter-argument showed the criticism is wrong). Fix: keep the two concepts separate. Mark both in your tree.

---

## Sources

This methodology is derived from Critical Fallibilism (CF). Key sources:

- [Organizing Rational Discussion](https://criticalfallibilism.com/organizing-rational-discussion/)
- [Discussion Trees](https://www.elliottemple.com/essays/discussion-trees)
- [Debates and Impasse Chains](https://www.elliottemple.com/essays/debates-and-impasse-chains)
- [Weighty Arguments or Decisive Arguments](https://criticalfallibilism.com/weighty-arguments-or-decisive-arguments/)
- [Ideas Should Be Judged as Refuted or Non-Refuted](https://criticalfallibilism.com/ideas-should-be-judged-as-refuted-or-non-refuted/)
- [What Nodes Go In Debate Trees](https://criticalfallibilism.com/what-nodes-go-in-debate-trees-and-other-debate-tree-questions/)
- [Debate Criticism, Argument Strengths and Intuitions](https://criticalfallibilism.com/debate-criticism-argument-strengths-and-intuitions/)
- [IGCs](https://curi.us/2387-igcs)
- [Tracking Discussions](https://curi.us/2230-tracking-discussions)
- [Debate Policies Introduction](https://criticalfallibilism.com/debate-policies-introduction/)
- [Paths Forward Summary](https://criticalfallibilism.com/paths-forward-summary/)
- [Yes or No Philosophy](https://criticalfallibilism.com/yes-or-no-philosophy/)
- [Regular Arguments](https://criticalfallibilism.com/regular-arguments/)
- [Rationally Ending Intellectual Discussions](https://curi.us/2362-rationally-ending-intellectual-discussions)

These sources are authoritative for CF content. Do not substitute other sources for CF methodology.

For the Paths Forward engagement quality standard used in Rule 10, see the separate `paths-forward.md` document in this project's docs directory.
