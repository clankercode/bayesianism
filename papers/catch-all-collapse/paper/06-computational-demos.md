## 6. Computational Demonstrations

The formal arguments in the preceding sections establish that Bayesian posteriors are indeterminate functions of an unassignable parameter. The four demonstrations below make the point in a different register: runnable Python programs that put specific numbers into the machinery and let the output speak. Each setup is representative rather than adversarial. The code is in `demos/` at the root of this repository; running it requires only NumPy and Matplotlib.

---

### 6.1 Demo 1: The Posterior Sensitivity Surface

**What it shows.** The first demonstration computes $P(H_1 \mid E)$ across a grid of catch-all parameter values and plots the result as a surface. The surface is the shape of the indeterminacy: how different could the posterior be, depending solely on what you assume about the catch-all?

**Setup.** The scenario has three named hypotheses about a phenomenon: $H_1$ (the established theory, prior 0.45, likelihood 0.60), $H_2$ (a newer rival, prior 0.20, likelihood 0.85), and $H_3$ (an older theory, prior 0.10, likelihood 0.15). The catch-all prior $P(H_c)$ varies from 0.01 to 0.50, representing everything from "I'm nearly sure one of my three theories is right" to "I'd give even odds that the truth is something I haven't thought of." The catch-all likelihood $P(E \mid H_c)$ varies freely from 0 to 1. These are not absurd extremes: they span the range a thoughtful reasoner might consider defensible.

The named priors are rescaled proportionally at each grid point to sum to $1 - P(H_c)$, so the total probability remains 1 throughout.

**Results.** Running `demos/demo1_sensitivity_surface.py` produces:

```
Key findings:
  P(H1 (Established)|E) range: [0.2241, 0.5934]
  Width of indeterminacy: 0.3693
  This means: depending on catch-all assumptions,
  confidence in the established theory ranges from 22.4% to 59.3%.
```

A 37-percentage-point range. The difference between 22% and 59% confidence is not a rounding error; it is the difference between "this theory probably isn't right" and "this theory probably is right." The only thing that moves you from one end to the other is $P(E \mid H_c)$ --- the parameter Section 2 argued cannot be assigned on any principled basis.

The saved surface plot (`demos/output/demo1_surface_H1.png`) makes this visual: the posterior is not a hill with a sharp peak but a sloped plateau, tilting in different directions depending on which catch-all parameters you happen to choose. There is no basin of attraction toward a unique answer.

**The slice plots** (`demos/output/demo1_slices.png`) show three cross-sections at fixed $P(H_c)$ values of 0.05, 0.15, and 0.35. At $P(H_c) = 0.05$, the spread is modest but still present. At $P(H_c) = 0.35$, the posteriors of all three theories fan dramatically as $P(E \mid H_c)$ varies. The natural Bayesian response --- "just assign a small catch-all prior" --- reduces but does not eliminate the indeterminacy, and it purchases the reduction only by making a substantive commitment (that unconceived alternatives are very improbable) that has no Bayesian justification.

**Takeaway.** The first demonstration establishes the quantitative scale of the problem. A 37-percentage-point indeterminacy range, arising from a single unassignable parameter, across a scenario constructed to be representative rather than adversarial.

**Reproduce:** `demos/demo1_sensitivity_surface.py`

---

### 6.2 Demo 2: Divergent Rational Agents

**What it shows.** Section 4.1 discussed the Bayesian convergence defense: given enough evidence, agents with different priors converge on the same posteriors. The second demonstration tests a version of this claim when the catch-all is present. Two agents, identical in every Bayesian-relevant way except for their catch-all likelihood, are fed the same sequence of evidence. Do they converge?

**Setup.** Both agents share the same named-hypothesis priors and the same likelihoods for those hypotheses. They differ in exactly one number: Agent 1 assigns $P(E \mid H_c) = 0.1$ (the catch-all predicts the observed evidence poorly), while Agent 2 assigns $P(E \mid H_c) = 0.8$ (the catch-all predicts the evidence well). Both values are defensible. The difference is not irrationality on either agent's part --- it reflects genuinely different assessments of what unconceived theories might predict. They then receive a sequence of eight evidence items, all consistent with $H_1$.

**Results.** Running `demos/demo2_divergent_agents.py` produces:

```
Final posteriors after all evidence:
  Agent 1: P(H1|E) = 0.9608, P(Hc|E) = 0.0000
  Agent 2: P(H1|E) = 0.2131, P(Hc|E) = 0.7782
  Divergence in P(H1|E): 0.7477
  Divergence in P(Hc|E): 0.7782

  Divergence at step 1: 0.1826
  Divergence at step 8: 0.7477
  Trend: INCREASING
```

After eight rounds of evidence, Agent 1 is 96% confident in $H_1$. Agent 2 is only 21% confident in $H_1$, with 78% of her probability on the catch-all. The divergence in their assessments of $H_1$ grew from 0.18 after the first evidence item to 0.75 after the eighth --- more than four times larger. The trend is INCREASING, not decreasing.

This is the opposite of convergence. Evidence that increases $P(H_1)$ for Agent 1 simultaneously increases $P(H_c)$ for Agent 2, because each piece of evidence that confirms $H_1$ (by Agent 1's lights) is also evidence that could have been predicted by the catch-all (by Agent 2's lights). The catch-all likelihood parameter is not washed out by evidence --- it is amplified by it.

**Takeaway.** Two agents who are equally rational by every Bayesian standard, who see identical evidence and start with identical priors for named hypotheses, end with a 75-percentage-point gap in their confidence. The gap grows with each additional piece of evidence. No amount of evidence, in this setup, brings them together. This is what Section 4.1 must answer and does not.

**Reproduce:** `demos/demo2_divergent_agents.py`

---

### 6.3 Demo 3: Historical Reconstruction

**What it shows.** The third demonstration grounds the abstract machinery in a concrete historical episode. The setting is pre-1915 physics. The true theory --- general relativity --- has not yet been conceived. A Bayesian agent must reason about the perihelion precession of Mercury and other gravitational evidence using only the theories available to her. What does she conclude?

**Setup.** Two named hypotheses: Newtonian gravity (prior 0.65, the dominant theory with strong empirical support) and Modified Newtonian (prior 0.15, a class of hypotheses tweaking Newtonian gravity to fit anomalies). The catch-all has prior 0.20, representing all other physical theories including the unconceived ones. General relativity --- the correct theory --- lives entirely within the catch-all. The agent receives a sequence of evidence items, all of which Newtonian gravity fits reasonably well (it does, for most gravitational phenomena) but which the true theory fits better.

Four agents are run with catch-all likelihoods of 0.05, 0.30, 0.60, and 0.90.

**Results.** Running `demos/demo3_historical_reconstruction.py` produces:

```
Final posteriors (after all evidence):
P(E|Hc)      Newtonian    Modified     Catch-all    Verdict
------------------------------------------------------------
0.05         0.7620       0.2380       0.0000       Favors Newton
0.30         0.7578       0.2367       0.0056       Favors Newton
0.60         0.6994       0.2184       0.0822       Favors Newton
0.90         0.5242       0.1637       0.3120       Favors Newton
```

Every agent ends up most confident in Newtonian gravity. Given the available theories, this was a reasonable conclusion --- no one could have been expected to endorse general relativity before it was conceived. The problem is not that agents endorse Newton; endorsing the best available theory is what any reasonable framework would deliver. The problem is that the posterior $P(\text{Newton}) = 76\%$ purports to be an *absolute credence* about truth --- a 76% probability that Newtonian gravity is the correct theory of the universe --- rather than a mere relative ranking among available options. And the degree of this misplaced confidence depends entirely on the catch-all parameter: when $P(E \mid H_c) = 0.05$, Newton gets 76% and the catch-all is effectively invisible at 0%; when $P(E \mid H_c) = 0.90$, Newton still leads but at 52%, with the catch-all at 31%. The 24-percentage-point difference in absolute credence assigned to Newton is governed entirely by the unassignable parameter.

In none of the four cases does any agent come close to assigning substantial probability to the hypothesis space that contains the correct answer. The agent who assigns high probability to the catch-all does so for reasons internal to her assumptions about $P(E \mid H_c)$, not because she has any independent access to the content of general relativity.

The Bayesian machinery, applied in good faith with reasonable parameters, delivers absolute credences whose values depend on an arbitrary parameter --- and in this historical case, the credences were confidently assigned to the wrong theory.

**Takeaway.** Historical cases of radical theory change are precisely the situations Bayesian epistemology is supposed to illuminate. But in those cases, the true theory is by definition in the catch-all. This demonstration shows what happens: the machinery assigns absolute credences to theories --- credences that purport to measure the probability of truth, not merely relative standing --- and the values of those credences depend on the unassignable catch-all parameter. Appropriate epistemic humility (high $P(H_c)$) helps at the margins but does not change the qualitative conclusion: the framework delivers confident-seeming numbers whose reliability cannot be assessed.

**Reproduce:** `demos/demo3_historical_reconstruction.py`

---

### 6.4 Demo 4: Hypothesis Space Refinement

**What it shows.** Section 5.2 argued that hypothesis space reformulation --- adding a newly conceived theory --- is the catch-all problem in disguise. When a scientist conceives a new hypothesis $H_3$, she is in effect pulling $H_3$ out of the catch-all and giving it an explicit prior and likelihood. But how much prior probability should $H_3$ inherit? And how does this change the posteriors for $H_1$ and $H_2$, which were already established?

The fourth demonstration shows that these questions have no principled answer and that the choice of answer has substantial quantitative consequences.

**Setup.** Before refinement: two named hypotheses $H_1$ (prior 0.40, likelihood 0.70) and $H_2$ (prior 0.25, likelihood 0.30), plus a catch-all (prior 0.35). A single evidence item $E$ has been observed.

After refinement: a researcher conceives $H_3$ and pulls it out of the catch-all. Three redistribution strategies are considered, representing different assumptions about how much of the catch-all $H_3$ was "worth":

- Conservative: $H_3$ inherits 5% of the catch-all's prior ($P(H_3) = 0.0175$)
- Moderate: $H_3$ inherits 30% of the catch-all's prior ($P(H_3) = 0.105$)
- Aggressive: $H_3$ inherits 60% of the catch-all's prior ($P(H_3) = 0.21$)

For each strategy, $H_3$'s likelihood $P(E \mid H_3)$ also varies across 0.1, 0.5, and 0.9. The baseline catch-all likelihood is held at $P(E \mid H_c) = 0.5$ for the summary table.

**Results.** Running `demos/demo4_space_refinement.py` produces:

```
Impact of refinement on $P(H_1 \mid E)$ at $P(E \mid H_c)=0.5$:
Strategy                                 $P(E \mid H_3)$    Before     After      Shift
--------------------------------------------------------------------------------
Conservative (H3 gets 5% of Hc)          0.1        0.5283     0.5354     +0.0071
Conservative (H3 gets 5% of Hc)          0.5        0.5283     0.5283     +0.0000
Conservative (H3 gets 5% of Hc)          0.9        0.5283     0.5214     -0.0069
Moderate (H3 gets 30% of Hc)             0.1        0.5283     0.5738     +0.0455
Moderate (H3 gets 30% of Hc)             0.5        0.5283     0.5283     +0.0000
Moderate (H3 gets 30% of Hc)             0.9        0.5283     0.4895     -0.0388
Aggressive (H3 gets 60% of Hc)           0.1        0.5283     0.6278     +0.0995
Aggressive (H3 gets 60% of Hc)           0.5        0.5283     0.5283     +0.0000
Aggressive (H3 gets 60% of Hc)           0.9        0.5283     0.4560     -0.0723
```

The shift in $P(H_1 \mid E)$ ranges from +10 percentage points (aggressive redistribution, $H_3$ predicts $E$ poorly) to -7 percentage points (aggressive redistribution, $H_3$ predicts $E$ well) --- a swing of up to 17 percentage points in confidence in an existing hypothesis, driven entirely by arbitrary choices about a newly conceived one.

Notice the middle row of each strategy block: when $P(E \mid H_3) = P(E \mid H_c) = 0.5$, the shift is exactly zero. This is not a coincidence. The "natural" choice of giving $H_3$ the same likelihood as the residual catch-all produces no change, but only because it is tautologically consistent with what the catch-all already implied. Any deviation in either direction moves $P(H_1 \mid E)$, with magnitude determined by how aggressively probability mass was redistributed --- a choice with no principled basis.

**Takeaway.** Bayesian reasoning is not stable under hypothesis space refinement. Conceiving a new theory should, intuitively, increase the total quality of your epistemic situation without randomly reshuffling confidence in well-established theories. But the mathematics does not deliver this stability: up to a 10-percentage-point shift in confidence in $H_1$ can result from what is, ontologically, just an act of naming something that was already possible. The instability is an artifact of the arbitrary redistribution required whenever catch-all probability mass is converted into named hypothesis probability.

**Reproduce:** `demos/demo4_space_refinement.py`

---

### 6.5 The Cumulative Picture

Taken together, the four demonstrations establish:

1. **Scale:** The posterior indeterminacy spans 37 percentage points across a natural range of catch-all parameters (Demo 1).

2. **Dynamics:** The indeterminacy grows with evidence. Agents differing only in their catch-all assignment diverge further with each update, reaching a 75-percentage-point gap after eight items (Demo 2).

3. **Historical validity:** The posterior assigns absolute credences that purport to measure the probability of truth; in a historical episode where the true theory was unconceived, every reasonable catch-all assignment produces confident credences in the wrong theory, with the degree of confidence governed by the unassignable parameter (Demo 3).

4. **Reformulation instability:** Conceiving a new theory shifts confidence in existing theories by up to 10 percentage points, with direction and magnitude governed by unjustified redistribution choices (Demo 4).

None of these demonstrations depend on adversarial parameter choices. The scenarios are representative, the code is available for inspection and modification, and the qualitative conclusions are robust across the parameter space. The formal arguments of Sections 2--5 show these results are not accidents of the particular numbers: this is what the indeterminacy looks like, at the scale of probabilities that matter.
