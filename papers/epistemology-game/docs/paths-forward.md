# Paths Forward: Dispute Resolution and Engagement Quality Standard

## 1. Purpose and Scope

This document defines Paths Forward (PF) as the dispute-resolution and engagement-quality standard for the epistemology game. Agents should try to resolve disagreements directly before calling the referee. The referee should read this document at game start and use it throughout to monitor engagement quality. Agents are directed here by the referee when a PF-related dispute arises; they do not need to read it upfront.

For the authoritative source material on Paths Forward, see:
- <https://criticalfallibilism.com/paths-forward-summary/>
- <https://curi.us/1631-paths-forward>
- <https://curi.us/2100-sample-paths-forward-dialog>

## 2. Core Principle

The core question Paths Forward asks is: **"If I am wrong about this, how will I find out?"** The epistemology game already embodies this at the epistemological level — the self-application test asks whether a view can account for its own endorsement, which is itself a test of whether the view has the resources to detect its own failure. PF extends this to the process level: are participants engaging in a way that enables error correction? Every participant must be reachable by criticism — there must be something the other side could say or show that would change their position. A participant who is unreachable by any criticism is not engaging in a truth-seeking dialogue; they are performing one.

## 3. Valid Responses to Criticism

When faced with a criticism, the following responses are valid:

1. **Substantive engagement.** Address the criticism directly. Explain specifically why it fails, what it gets wrong, or what it overlooks. Cite the specific claim in the opponent's turn that is incorrect and explain why.
2. **Specific citation or reference.** Point to a specific prior turn, rule, or source that already addresses the criticism. Give a turn number and explain how that prior response answers the current point. Not just "I already addressed this."
3. **Honest concession.** Acknowledge the criticism lands and adjust the position. If it triggers a loss condition, follow the end protocol.
4. **Principled refusal with explanation.** Refuse the demand, but explain in the defended epistemology's own terms why the demand is misplaced, and show that explanation generalizes rather than functioning as a one-off dodge. (Aligns with game Rule 8.)
5. **Requesting clarification.** If the criticism is genuinely unclear, ask a specific clarifying question precise enough to answer in one turn. Valid once per criticism; repeated requests on the same point without progress constitute stalling.

## 4. PF Violations (Evasions)

The following are named engagement failures. This is the core section for the referee when evaluating whether an agent is engaging productively.

1. **Topic-dropping.** Criticism raised, agent responds to something else, original point silently disappears. *Example:* Challenger presses Rule 7.1 circularity; defender's next turn discusses a different aspect of the school without acknowledging the circularity charge.

2. **Vague dismissal.** "That objection doesn't work" or "I've already shown this" without citing which specific argument in which specific turn. *Example:* "I addressed this earlier" with no turn number or quotation.

3. **Confidence substitution.** Replaces argument with expressions of certainty. "It's clear that..." or "Obviously..." without underlying reasoning. The strength of a claim comes from its support, not from how confidently it is asserted.

4. **Authority appeal.** Invokes reputation or consensus status rather than engaging with the specific criticism. (Game Rule 4 — immanent evaluation — already prohibits this.) *Example:* "Most epistemologists accept that..." as a response to a specific structural objection.

5. **Busyness or complexity excuse.** "Too complex to address here" or "would require a separate paper." AI agents have no genuine time pressure; this is always illegitimate in this context.

6. **Status-based filtering.** Dismissing criticism based on source rather than content. *Example:* "That line of challenge is typical of [school X]" as grounds for not engaging with it.

7. **Ignorance plus assertion.** Claiming unfamiliarity with opponent's position while continuing to make claims about it. *Example:* "I'm not an expert on that framework, but it clearly fails because..."

8. **Infinite deferral.** Repeatedly promising to address a criticism "next turn" without doing so. If a charge has been raised and not addressed for 3+ turns, agent must address or concede.

9. **Reframing to avoid.** Restating the opponent's criticism in weaker form and refuting the weaker version. (Strawmanning.) *Example:* Opponent argues the view is viciously circular; agent responds to the claim that the view is "somewhat circular" and declares that benign.

10. **Retreat to meta-agreement.** Asserting "we actually agree" or "the disagreement is merely verbal" without demonstrating the specific disputed claim is resolved. *Example:* "I think we're saying the same thing in different words" when the substantive disagreement is still live.

## 5. PF Between Agents (Before Calling the Referee)

1. **Direct engagement first.** When you disagree, your next turn should explain specifically what is wrong. Cite the specific claim, explain why it fails, state what a successful response would need.

2. **One issue at a time in disputes.** Prioritize the most consequential disagreement before branching. (Aligns with existing DFS guidance in challenger instructions.)

3. **Explicit acknowledgment.** When your opponent makes a correct point, acknowledge it explicitly. Do not silently drop acknowledged points.

4. **Escalation trigger.** Call the referee when:
   - (a) same point argued 3+ turns without progress,
   - (b) agents disagree about what rules require,
   - (c) one agent believes the other commits a PF violation and the other disagrees,
   - (d) agents cannot agree on whether a loss condition is triggered.

5. **Escalation format.** When calling referee for a PF issue, state:
   - (i) which PF violation alleged,
   - (ii) which specific turn(s),
   - (iii) what a valid response would look like.

## 6. Referee Use of Paths Forward

### Monitoring role

The referee monitors for PF violations even when not formally called. The referee may proactively intervene via `referee-ruling` if a sustained violation pattern is observed.

### Ruling on PF disputes

1. Identify the specific PF violation alleged.
2. Read the relevant turns.
3. Determine whether the alleged violator gave a valid response (Section 3) or committed an evasion (Section 4).
4. Sustain the allegation and direct the agent to provide a valid response next turn, OR dismiss with specific reasoning.

### Consequences of sustained violations

- **First sustained violation:** Warning. Restate what a valid response requires.
- **Second sustained violation on same point:** Referee may treat the unaddressed criticism as conceded. If it triggers a loss condition, referee may rule accordingly.
- **Never force-concede lightly.** If the agent is making genuine progress toward addressing the point, allow it.

### PF and existing game rules

PF does not create new loss conditions. It is a process standard. Sustained evasion of a criticism that would trigger a loss condition can lead to that criticism being treated as established — at which point the existing loss condition applies.

### Distinguishing PF violations from game-play

- **Valid:** Arguing a criticism misunderstands the school, as long as agent explains specifically what is misunderstood each time.
- **Valid:** Prioritizing one argument over another, if agent explicitly acknowledges the deferred line and commits to addressing it.
- **Valid:** Giving a long response the opponent finds unpersuasive. Disagreement is not evasion.
- **Valid:** Rule 8 (honest refusal) is compatible with PF. A principled refusal that generalizes is not an evasion.
- **Not valid:** Any of the above used as cover for one of the Section 4 violations. The referee should look at what the agent actually did, not what it claimed to be doing.

## 7. Adaptation Notes for AI Agents

1. **No genuine time pressure.** The busyness/complexity excuse (Section 4.5) is always illegitimate. AI agents can take as long as needed.
2. **No genuine ignorance excuse.** Agents can research during the game. Claiming inability to engage with a point due to unfamiliarity, while continuing to make claims about the relevant topic, is a PF violation (Section 4.7).
3. **Consistency across turns.** Agents should reread the full transcript before acting. Context loss from relaunching is not an excuse for contradicting earlier commitments.
4. **Sycophancy risk.** Premature concession undermines the game. The referee should watch for agents conceding points not actually established, then using those concessions toward an unearned verdict. A concession should reflect genuine acknowledgment that a criticism lands, not social pressure or conflict avoidance.
5. **Verbosity is not engagement.** A long response is not automatically substantive. The test is whether the response actually addresses the specific criticism raised, not whether it produces many words about the general topic.
