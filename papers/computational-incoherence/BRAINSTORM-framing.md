# Brainstorm: Framing and Structural Improvements for "Computational Incoherence"

Date: 2026-04-03

Purpose: generate alternative framings, openings, title options, and presentation structures that make the paper maximally compelling to both LessWrong rationalists and academic philosophers.

## Core Framing Constraint

The paper is strongest when it is not pitched as "Bayesianism is false" in the abstract, but as a sharper claim:

> In the domains where Bayesian epistemology presents itself as a general theory of rational belief, its constitutive norms are jointly unsatisfiable for bounded agents.

That framing does three useful things at once:

1. It preserves the concession that Bayesian methods can still work as local statistical tools.
2. It turns the critique from a familiar "humans are not ideal Bayesians" complaint into a structural impossibility claim.
3. It lets the theorem, the catch-all argument, the evidence individuation argument, and the verification argument all feel like facets of one central result rather than four separate attacks.

## 1. Title Alternatives

The current title is good because "Computational Incoherence" is memorable. The risk is that it may sound either too slogan-like for philosophers or too vague for rationalists. These alternatives vary in how formal, vivid, or polemical they are.

1. **The Trilemma of Bounded Bayesianism: Coherence, Responsiveness, and Computability**
   Best for clarity. It foregrounds the three-way impossibility immediately.

2. **No Tractable Bayesian: Why Coherence, Updating, and Computation Cannot Coexist**
   Punchy and readable. Good LessWrong appeal.

3. **Computational Incoherence: The Impossibility of Tractable Bayesian Epistemology**
   Conservative refinement of the current title. Probably the safest academic option.

4. **The CAP Theorem for Bayesian Agents**
   Very sticky, but risky if overplayed. Best as a subtitle or section title, not necessarily the main title.

5. **Bayesianism Under Computational Constraint**
   More sober and academic. Loses some force, but travels better in philosophy venues.

6. **Cascading Indeterminacy: Why Bounded Agents Cannot Be Bayesian**
   Good if Section 8's unification becomes the paper's identity rather than a later synthesis.

7. **Verifying Bayes: And Why No Bounded Agent Can Do It**
   Strong if the verification impossibility becomes the paper's signature contribution.

8. **The Limits of Bayesian Rationality: A No-Escape Theorem for Bounded Agents**
   Broad and readable. Slightly less provocative than "cannot be Bayesian."

9. **Why No Bounded Agent Can Be a Bayesian Epistemologist**
   Nice scope-control. Makes clear the target is Bayesianism as epistemology, not statistical practice.

10. **The Impossibility of Tractable Bayesian Epistemology**
    Simple, austere, and legible to philosophers. Less memorable, more canonical.

### Best title packages

If you want a high-impact LessWrong-friendly title:

- **No Tractable Bayesian: Why Coherence, Updating, and Computation Cannot Coexist**

If you want a high-credibility philosophy-journal title:

- **Computational Incoherence: The Impossibility of Tractable Bayesian Epistemology**

If you want the theorem structure to define the paper:

- **The Trilemma of Bounded Bayesianism: Coherence, Responsiveness, and Computability**

## 2. Opening Hook Options

The introduction should not open with abstract throat-clearing about logical omniscience. It should begin with a case where the reader feels the pressure before seeing the theory.

### Hook 1: Two bounded scientists, same evidence, different worlds

Open with two agents who share priors over the named hypotheses, receive the same stream of observations, and both update by Bayes' rule within their own represented model. One allocates almost nothing to the catch-all; the other allocates substantial mass to it. Eight observations later, one is at 96% for the leading theory while the other is at 21%, with 78% on the catch-all. Neither has made an arithmetic mistake. The disagreement comes from computationally unavoidable underdetermination in what had to be supplied to Bayes before Bayes could even run.

Why it works:

- Uses an existing quantitative result immediately.
- Feels concrete rather than scholastic.
- Lets the reader infer the larger point: the problem is upstream of the update rule.

### Hook 2: The oracle challenge

Start with a challenge:

> Suppose I give you a bounded agent and ask only this: before updating, verify that your current credences are coherent; after updating, verify that your evidence has been correctly individuated; and somewhere in the process, assign a likelihood to the unconceived alternatives you have not represented. What procedure do you run?

Then reveal that no tractable general procedure exists. The problem is not merely that the ideal is hard to achieve. It is that the agent cannot even check whether she has achieved it.

Why it works:

- The verification impossibility is surprising.
- It sets up the paper as exposing a hidden meta-level demand.
- It appeals to philosophers because it sounds like a normative challenge rather than a computation rant.

### Hook 3: The AI alignment pivot

Begin from a familiar AI-alignment intuition: we want advanced systems to update rationally under uncertainty, to notice relevant evidence, and to remain internally consistent. But any such system will be bounded. If Bayesianism is supposed to tell us what rational updating consists in, then the first question is whether bounded agents can satisfy its constitutive norms at all. The paper's answer is no: not jointly, not generally, and not even approximately without reintroducing underdetermined choices.

Why it works:

- High LessWrong salience.
- Makes the argument feel current rather than archival.
- Lets the paper matter beyond historiography of epistemology.

Risk:

- Could make the paper sound like an AI paper with philosophical garnish unless the transition back to epistemology is tight.

### Hook 4: The map-territory inversion

Open with the standard Bayesian self-image: Bayesianism is often presented as the logic of rational belief, with Dutch-book arguments showing what any rational agent must believe on pain of inconsistency. Then invert it: the very conditions needed for that "logic" to apply require a kind of logical omniscience that no tractable reasoner possesses. The supposed logic of rational belief turns out to be a theory for agents who can already solve the inferential problems the theory was meant to guide.

Why it works:

- Philosophically elegant.
- Directly targets the grander Bayesian rhetoric.
- Good bridge into Section 2.

### Hook 5: The evidence bookkeeping disaster

Start with a vivid medical or intelligence-analysis case: ten positive reports arrive. Are they ten independent confirmations, one confirmation echoed ten times, or five partially correlated clusters? Depending on how the evidence is individuated, the posterior can move from modest support to near-certainty. Standard Bayesian checks all pass. The problem is not that the agent updated incorrectly. The problem is that Bayes' theorem assumes inputs whose correct construction is computationally out of reach in general.

Why it works:

- Makes evidence individuation feel urgent and real.
- Shows early that the critique is about the whole inference pipeline, not only posterior calculation.

### Best opening recommendation

The strongest opening is probably a hybrid:

1. Begin with the two-scientists divergence case.
2. Use the concrete numbers.
3. Then pivot to the question: what had to go wrong upstream for equally sincere Bayesian updaters to diverge so drastically?
4. Answer: Bayesian epistemology quietly assumes tractable access to coherence, evidence structure, and the catch-all, but bounded agents cannot secure all three.

That gives LessWrong-style concreteness and an academic-grade problem statement in the first two pages.

## 3. Presenting the No-Escape Theorem

This is the centerpiece. The key presentational decision is whether the reader first experiences it as an intuitive trilemma or as a formal theorem.

## 3.1 Recommended architecture

Best overall structure:

1. **Lead with intuition.**
   Introduce the three desiderata in plain language first:
   - coherence: your credences respect probability theory
   - responsiveness: evidence can actually change your mind
   - computability: the procedure finishes in tractable time

2. **State the theorem cleanly and early.**
   Then give a boxed theorem after one page of setup, not after twenty pages of technical preliminaries.

3. **Unpack it as three impossibility directions.**
   After the statement, prove or motivate the three pairwise combinations:
   - coherence + computability -> degeneracy
   - responsiveness + computability -> incoherence
   - coherence + responsiveness -> unbounded computation

4. **Then give corollaries.**
   The verification impossibility should appear as the most startling corollary, not as a side note.

This gives you the impact of a single centerpiece theorem while preserving the explanatory power of separate impossibility routes.

## 3.2 Single theorem vs separate results

### Option A: Single theorem with corollaries

Best if you want the paper to feel unified and memorable.

Suggested form:

> **The No-Escape Theorem.** No general polynomial-time updating procedure for logically complex domains can simultaneously satisfy coherence, responsiveness to evidence, and tractable computability.

Corollaries:

1. Any coherent and tractable procedure must be unresponsive or heavily domain-restricted.
2. Any responsive and tractable procedure must sacrifice coherence or ideal Bayesian status.
3. Any coherent and responsive Bayesian procedure requires unbounded computation in the general case.
4. A bounded agent cannot in general verify whether her own credences satisfy Bayesian coherence.

Why this is best:

- The reader gets one sentence to remember.
- It supports the CAP-style analogy.
- The corollaries map neatly onto later sections.

### Option B: Three converging impossibility results

Best if formal precision ends up requiring distinct assumptions in each route.

Suggested structure:

1. Impossibility of tractable coherent updating
2. Impossibility of tractable responsiveness under coherence
3. Impossibility of tractable coherence verification

Then Section 4.6 or 4.7 synthesizes them as the "no-escape" pattern.

Why you might prefer it:

- Easier if the formal assumptions differ.
- Reduces the risk of one overpacked theorem carrying too much argumentative weight.

Main downside:

- Less memorable.
- Makes the paper feel additive rather than decisive.

### Recommendation

Present it rhetorically as **one theorem**, but architect the proof exposition as **three converging impossibility routes plus a verification corollary**.

That gives maximal impact with minimal formal fragility.

## 3.3 Where the intuition should go

Do not start with machine-model formalism. Start with the trilemma as a challenge the reader already accepts:

- Of course rational credences should be coherent.
- Of course rational updating should respond to evidence.
- Of course a norm for finite agents should be executable by finite agents.

Then make the reader watch those innocent commitments collide.

The formal statement should come only after the reader sees why each limb matters. Otherwise the theorem can feel like a technical artifact of your setup.

## 3.4 How to make the CAP analogy land

Use the CAP analogy sparingly and instrumentally.

What to say:

- CAP is useful because it gives readers a familiar shape: three desiderata, any two but not all three.
- Your theorem is not literally CAP for distributed systems; it is an analogy in argumentative form, not a transfer of technical machinery.

Best use:

- One paragraph in the introduction.
- One short comparison subsection near the theorem.
- Possibly one triangle diagram labeled with the three properties.

Avoid:

- Naming the result "the CAP theorem of Bayesianism" throughout.
- Suggesting the analogy does evidential work.
- Leaning so hard on it that philosophers feel the paper is imported tech rhetoric.

## 3.5 Signature sentence candidates

Possible high-impact formulations:

- "Bayesian epistemology demands three things of bounded agents: coherence, responsiveness, and tractability. In general, they can have at most two."
- "The problem is not that bounded agents are imperfect Bayesians. It is that the Bayesian package contains no tractable route by which bounded agents could count as Bayesians at all."
- "For bounded agents, Bayes' rule is not merely difficult to implement correctly; its own inputs and correctness conditions are computationally unstable."

## 4. Diagram and Visualization Ideas

The paper wants diagrams that do argumentative work, not decorative figures.

### Diagram 1: The Bayesian inference pipeline

A left-to-right pipeline:

1. Construct hypothesis space
2. Represent catch-all / unconceived alternatives
3. Individuate evidence and dependency structure
4. Compute/update posterior
5. Verify coherence

At each stage, annotate the relevant failure:

- Stage 1: unconceived alternatives / open hypothesis space
- Stage 2: catch-all likelihood uncomputability
- Stage 3: evidence individuation requires logical and causal recognition
- Stage 4: exact and approximate inference intractability
- Stage 5: coherence verification impossibility

Why it helps:

- Shows that the critique attacks the whole pipeline, not just posterior calculation.
- Makes Section 8's unification visually obvious.

### Diagram 2: The impossibility triangle

A simple triangle with:

- Coherence
- Responsiveness
- Computability

Each edge gets a label:

- coherence + responsiveness -> ideal Bayesian, unbounded cost
- coherence + computability -> trivial or heavily restricted updater
- responsiveness + computability -> approximation / heuristic / incoherence risk

The center is labeled:

- no general bounded Bayesian agent

Why it helps:

- Memorable.
- Good for the introduction and for talks.

### Diagram 3: Escape-route flowchart

Start with:

> "Can the Bayesian defend tractability by relaxing something?"

Branches:

- exact Bayes -> intractable
- approximate Bayes -> still hard in general
- structural restrictions -> only local/subclass success
- fragmentation -> abandons global coherence
- logical induction -> no exact probabilism / different object
- resource-rationality -> scope retreat, not rescue

Why it helps:

- Excellent for Section 7.
- Makes the "no-escape" name earn itself.

### Diagram 4: Cascading indeterminacy map

A diagram centered on Bayes' theorem:

$$P(H \mid E) = \frac{P(E \mid H)P(H)}{P(E)}$$

Annotate each term:

- $H$: hypothesis-space incompleteness
- $E$: evidence individuation ambiguity
- $P(E \mid H_c)$: catch-all indeterminacy/uncomputability
- coherence of the whole distribution: unverifiable under boundedness

Then arrows showing all of them trace back to one root box:

- failure of logical omniscience under computational constraint

Why it helps:

- Strong Section 8 figure.
- Makes the unification claim feel earned rather than asserted.

### Diagram 5: Divergence-over-time plot as opening visual

Use the existing sequential-updating divergence result:

- x-axis: evidence steps
- y-axis: posterior on leading hypothesis
- two lines: low catch-all vs high catch-all agent

Then a caption like:

> Same evidence. Same named hypotheses. Different catch-all treatment. Divergence increases rather than washes out.

Why it helps:

- Very effective first figure.
- Gives the paper a quantitative identity immediately.

### Best figure package

If keeping figures limited, the best trio is:

1. divergence-over-time opening figure
2. impossibility triangle
3. Bayesian inference pipeline / cascading indeterminacy figure

Those three together tell almost the whole story.

## 5. Section Ordering Alternatives

The current plan is logically sound, but there may be more rhetorically powerful presentation orders.

## Option A: Current order, but with stronger previewing

1. Introduction
2. Logical omniscience as constitutive
3. Intractability results
4. No-escape theorem
5. Catch-all
6. Evidence individuation
7. Defenses
8. Cascading indeterminacy
9. Conclusion

Improvement:

- Add a short preview at the end of the introduction that names the three downstream failures: catch-all, evidence individuation, verification.
- Add a one-page roadmap figure early.

This is the safest order and probably easiest to defend.

## Option B: Bring the unification forward as a motivating preview

1. Introduction with concrete divergence case
2. A short "Preview of the Failure Pattern" section
3. Logical omniscience as constitutive
4. Intractability results
5. No-escape theorem
6. Applications: catch-all, evidence individuation, verification
7. Bayesian defenses
8. Full synthesis: cascading indeterminacy
9. Conclusion

This does not fully move Section 8 earlier; it creates a preview version of Section 8 near the front. That may be the best compromise.

Why it helps:

- Readers understand earlier why the later applications matter.
- LessWrong readers especially benefit from seeing the "so what?" earlier.

## Option C: Lead with the theorem, then backfill the premises

1. Introduction
2. The no-escape theorem in intuitive form
3. Why coherence entails logical omniscience
4. Why inference is intractable
5. Formal proof details
6. Catch-all
7. Evidence individuation
8. Defenses
9. Conclusion / synthesis

This is high-risk, high-reward.

Why it could work:

- Front-loads the star result.
- Keeps impatient readers engaged.

Why it may fail:

- Philosophers may find the theorem under-motivated if its premises are defended only afterward.
- If the theorem depends subtly on definitions, the early statement could feel stronger than what is eventually shown.

## Option D: Organize by the inference pipeline rather than by premise/result

1. Introduction
2. What Bayesian epistemology asks of an agent
3. Building the hypothesis space: catch-all failure
4. Building the evidence: individuation failure
5. Performing the update: inference intractability
6. Checking the result: verification impossibility
7. The no-escape theorem as unification
8. Defenses
9. Conclusion

Why it is attractive:

- Very intuitive.
- Maps cleanly onto a pipeline figure.

Why it is risky:

- You lose the sense that the theorem is the engine driving the rest.
- The reader may experience the paper as four separate problems before seeing the unification.

### Recommendation on ordering

Best presentation order is probably **Option A with a stronger preview** or **Option B with an explicit mini-unification early**.

Concretely:

- Keep the main theorem in Section 4.
- But add a short subsection in the introduction, maybe "Three Places Bayes Breaks for Bounded Agents," that previews:
  - the catch-all cannot be computed
  - evidence cannot be uniquely individuated
  - coherence cannot be verified

That way the unification appears early enough to motivate the read, without stealing force from the eventual synthesis section.

## 6. Connection to AI Alignment

This is worth including, but as a controlled extension rather than a second paper hiding inside the first.

## 6.1 Why it is genuinely relevant

The paper's central issue is not anthropocentric. Any advanced AI system we care about will be bounded, will reason in open-ended domains, and will need to:

- represent uncertainty over complex hypothesis spaces
- decide what counts as distinct evidence
- handle unconceived alternatives
- remain at least approximately internally stable

So if Bayesianism is advertised as the normative theory of rational belief, AI is exactly where the boundedness problem matters most.

This is not just a trendy application. It is one of the strongest reasons the paper matters.

## 6.2 Why it should remain limited in scope

If expanded too far, an AI-alignment section will create three problems:

1. It invites debates about modern ML systems rather than Bayesian epistemology.
2. It tempts the paper into constructive proposals it is not ready to make.
3. It risks making philosophy reviewers think the paper is trying to buy relevance rather than earn it.

## 6.3 Best placement

Best options:

1. A concentrated subsection in the introduction: one to three paragraphs on why this matters for bounded AI agents.
2. A short subsection in the conclusion: "Implications for AI Rationality."
3. A few strategic callbacks in Sections 4 and 9, but not a standalone major section.

### Recommendation

Include AI alignment **in scope, but narrowly**:

- mention it in the introduction as a motivating contemporary application
- revisit it briefly in the conclusion
- do not add a full standalone section unless the target venue or intended audience becomes much more LW/AI-heavy

## 7. Structural and Rhetorical Improvements Beyond the Prompt

These are not directly requested, but they seem likely to improve the paper.

### 7.1 Distinguish three targets more explicitly

Many readers will otherwise slide between:

1. Bayesian epistemology as an account of ideal rational belief
2. Bayesian methodology as a useful statistical toolkit
3. heuristic approximations inspired by Bayesian ideas

The paper should define these separately in the introduction and keep reminding the reader which target is under fire.

### 7.2 Make verification impossibility a star, not a footnote

The most rhetorically surprising claim may be:

> the bounded agent cannot even check whether she is close to the Bayesian ideal

That is stronger and more novel-feeling than "exact inference is hard," which many readers already half-believe.

Possible move:

- elevate verification impossibility into the introduction's thesis paragraph
- feature it in the abstract
- make it one of the three previewed failures

### 7.3 Use the phrase "upstream of Bayes' rule"

That phrase cleanly expresses a recurring idea:

- the trouble is not only in applying Bayes' theorem
- the trouble is in constructing its inputs and validating its use

This can become a unifying rhetorical motif throughout the paper.

### 7.4 Recast "logical omniscience" in reader-friendly terms

For many readers, "logical omniscience" sounds like an old formal-epistemology niche problem. The paper should translate it repeatedly into plainer language:

- seeing all entailments
- recognizing all equivalences
- tracking all relevant consequences
- knowing when two evidence descriptions amount to the same thing

This matters especially for LessWrong readers, who may accept the computational problem faster than the label.

### 7.5 Make the downstream papers feel cumulative, not recycled

To avoid the sense of stapling old critiques onto a new theorem, present Sections 5 and 6 as:

- **applications of the no-escape theorem to previously isolated failures**

That frame makes the paper look like a genuine synthesis with added explanatory power.

## 8. Recommended Overall Package

If I had to choose one integrated framing strategy, it would be this:

### Title

**Computational Incoherence: The Impossibility of Tractable Bayesian Epistemology**

### Opening

Begin with the two bounded scientists receiving the same evidence and diverging sharply because of catch-all treatment, then pivot to the question of what Bayesianism had to assume for such a divergence to be impossible.

### Central theorem presentation

Present one boxed no-escape theorem early in Section 4, but unpack it as three impossibility routes plus a verification corollary.

### Diagram package

Use:

1. divergence-over-time opening figure
2. coherence-responsiveness-computability triangle
3. pipeline/cascading-indeterminacy figure

### Structure

Keep the current order, but add a mini-unification preview in the introduction so readers know from the start that catch-all collapse, evidence individuation, and verification failure are three expressions of one deeper problem.

### AI alignment

Use as a motivating edge in the introduction and conclusion, but do not let it become a separate argumentative center of gravity.

## 9. Possible Intro Paragraph Skeleton

One possible first-page shape:

> Two scientists receive the same stream of evidence about the same named hypotheses. Both are sincere Bayesians. Both conditionalize correctly within the model each is able to represent. Yet after only a few rounds of evidence one is nearly certain of the leading theory while the other assigns most of her credence to residual alternatives. This is not merely a disagreement about priors, nor a simple arithmetic error. It is a sign that Bayesian epistemology presupposes computational powers bounded agents do not possess: the ability to construct an adequate hypothesis space, to determine what counts as distinct evidence, to assign likelihood to unconceived alternatives, and to verify the coherence of the resulting credences. The thesis of this paper is that these demands cannot, in general, be jointly met by any tractable agent.

This is close to the tone the full paper likely wants: concrete first, theorem second, synthesis always visible.
