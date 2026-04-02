# λ-Bayesianism v3: Credal-Process Semantics, History-Likelihood Collapse, and a Cited Repair Agenda

*Iterating on the uploaded v2 note. This version folds the framework back into the mathematical literature on open-minded Bayesianism, imprecise probability, growing awareness, dynamic ambiguity, and game-theoretic probability.*

## Revision notes from v2

This note makes five substantive changes.

1. **Stronger collapse theorem.** The v2 collapse result can be generalized: for any fixed observed history, **every** catch-all model collapses to a single scalar, the catch-all's joint likelihood of that history. The product form \(\Lambda=\prod_t \lambda_t\) is a **chain-rule decomposition**, not an independence theorem.
2. **Corrected diagnosis of the real sequential problem.** The real issue is not ex post dimensionality growth. It is **process semantics**: which stagewise \(\lambda\)-assignments correspond to an actual probability law on evidence histories?
3. **Dynamic consistency repair.** Sequential decision use requires a **rectangular** or historywise product-closed credal process for the catch-all, in the spirit of recursive multiple-priors models.
4. **Expansion repair.** The \(\mu\)-problem should be treated as a problem of **awareness growth** and **anti-overfitting constraints** on newly introduced hypotheses, not merely as another arbitrary prior.
5. **Better structural home.** The combinatorial-game-theory analogy remains suggestive, but the mathematically closer framework is **imprecise probability trees / game-theoretic probability**.

---

## 1. Positioning: what λ-Bayesianism really is

The strongest honest criticism of λ-Bayesianism is that it is **not a wholly new uncertainty formalism**. In the literature, Wenmackers and Romeijn already describe open-minded Bayesianism by attaching a catch-all to the explicit hypothesis space and representing its effect by **sets of probability assignments**, together with ratio-preserving rules for adding newly conceived hypotheses [WR16]. In the broader literature, this is very naturally read as a **structured credal-set / imprecise-probability model** rather than as a wholly separate paradigm [T07; W91].

That criticism is basically correct. It should be accepted and turned into a strength:

> **Claim.** λ-Bayesianism is best understood as a **special low-dimensional credal model for open hypothesis spaces**.

This reframing has two advantages.

- It explains why the framework already resembles **sensitivity analysis / natural extension**: imprecision enters through one very specific source, the catch-all likelihood [T07].
- It lets us import a mature literature on **coherent updating**, **dynamic choice**, **dilation**, **rectangularity**, and **imprecise stochastic processes** [T07; ES03; dCH08].

So the right sales pitch is not “a replacement for Bayesianism.” It is:

> **λ-Bayesianism = a tractable, catch-all-structured, sequential credal model for Bayesian learning under open awareness.**

That is more modest than v2, but also more defensible.

---

## 2. Stronger theorem: history-likelihood collapse

The most important mathematical repair is to replace the v2 “collapse theorem” with a stronger statement.

### 2.1 Setup

Let the conceived hypotheses be \(H_1,\dots,H_n\) with prior masses \(p_1,\dots,p_n\), and let the catch-all have prior mass \(u\). Let \(h=e_{1:k}\) be the observed evidence history.

For each conceived \(H_i\), define the joint likelihood

\[
L_i(h) := P(h\mid H_i).
\]

Let the catch-all be represented by **any** probabilistic model \(Q\) on evidence histories, and define its joint likelihood for the observed history by

\[
q_Q(h) := Q(h).
\]

Also define the conceived evidence mass

\[
D_h := \sum_{j=1}^n L_j(h) p_j.
\]

### 2.2 Theorem 1 (History-likelihood collapse)

For any fixed observed history \(h\) and any fixed catch-all model \(Q\), the posterior on the coarse partition \(\{H_1,\dots,H_n,H_c\}\) is

\[
P_Q(H_i\mid h)=\frac{L_i(h)p_i}{D_h + u q_Q(h)},
\qquad
P_Q(H_c\mid h)=\frac{u q_Q(h)}{D_h + u q_Q(h)}.
\]

So **for terminal posteriors after the realized history \(h\), everything depends on the catch-all only through the single scalar \(q_Q(h)\)**.

### Proof

This is just Bayes’s rule on the coarse partition. The numerator for \(H_i\) is \(P(h\mid H_i)P(H_i)=L_i(h)p_i\); the numerator for the catch-all is \(P(h\mid H_c)P(H_c)=q_Q(h)u\). Summing these gives the denominator. ∎

### 2.3 Why this strictly improves v2

In v2, the effective parameter after \(k\) steps is \(\Lambda=\prod_t \lambda_t\). That remains true **if** \(\lambda_t\) is read correctly as a **conditional** catch-all forecast:

\[
\lambda_t := Q(e_t\mid e_{<t}).
\]

Then by the chain rule,

\[
q_Q(h)=Q(h)=\prod_{t=1}^k Q(e_t\mid e_{<t})=\prod_{t=1}^k \lambda_t.
\]

So the product form is **not an independence assumption**. It is an exact identity whenever the \(\lambda_t\)'s are the one-step conditional forecasts of a single process \(Q\).

### 2.4 What the real problem is

The real problem is instead this:

> If we specify stagewise intervals for \(\lambda_t\) without specifying a global process \(Q\), **which sequences are jointly admissible**?

That is a **dynamic coherence / process semantics** problem. Sterkenburg and de Heide emphasize that open-minded assignments can fail to correspond to a single probability measure whose conditionals line up over time [SdH22]. The concern is not ex post collapse; it is whether one’s sequential assignments are generated by a coherent law on histories.

### 2.5 Corollary 1 (Conceived-order invariance, strengthened)

For any fixed history \(h\) and any catch-all model \(Q\),

\[
\frac{P_Q(H_i\mid h)}{P_Q(H_j\mid h)}
=
\frac{L_i(h)p_i}{L_j(h)p_j}.
\]

So the relative ordering of conceived hypotheses is independent of the catch-all **for arbitrary catch-all processes**, not only for the special product presentation.

This is the most robust theorem in the framework.

---

## 3. Posterior-set geometry: λ-Bayesianism as a one-dimensional contamination family

Fix a history \(h\). Let

\[
\pi_h(i):=\frac{L_i(h)p_i}{D_h}
\]

be the posterior over the conceived hypotheses after *renormalizing away* the catch-all. Define also

\[
\delta_h(q):=\frac{u q}{D_h+u q}.
\]

Then for any admissible catch-all history-likelihood \(q\), the posterior vector on the coarse frame is

\[
P_q(\cdot\mid h)=\Big((1-\delta_h(q))\pi_h(1),\dots,(1-\delta_h(q))\pi_h(n),\delta_h(q)\Big).
\]

This shows:

1. The posterior set is literally a **line segment** in the simplex when \(q\) ranges over an interval.
2. The model is a very special case of a **contamination / linear-vacuous style credal construction**: the explicit posterior over conceived hypotheses is simply shrunk by a scalar factor, and the missing mass goes to the catch-all block [MMD19; MVC23].

If \(q\in[q^-,q^+]\), then letting \(r^-:=uq^-/D_h\) and \(r^+:=uq^+/D_h\),

\[
P(H_i\mid h)\in
\left[\frac{\pi_h(i)}{1+r^+},\;\frac{\pi_h(i)}{1+r^-}\right].
\]

So interval width is controlled entirely by the **catch-all odds band** \([r^-,r^+]\). This is a cleaner formulation than tracking raw λ-intervals step by step.

---

## 4. The most serious literature-backed criticisms

### 4.1 “This is just structured imprecise probability / robust Bayes”

Yes, mostly. Troffaes explicitly formulates decision under uncertainty using a lower prevision / credal-set semantics and presents \(\Gamma\)-maximin, maximality, interval dominance, and E-admissibility as standard options [T07]. De Cooman and Hermans show how local predictive uncertainty on trees yields an imprecise-probability process framework [dCH08].

**Repair:** present λ-Bayesianism as a **particular parametric subfamily** of credal models designed to track one source of imprecision: the catch-all.

### 4.2 Dynamic incoherence under sequential awareness change

Sterkenburg and de Heide show that open-minded assignments may fail to be the conditional probabilities of any single probability measure over histories; in their words, the agent’s assignments can be **dynamically incoherent** [SdH22].

**Repair:** the catch-all must be specified as a **set of full processes** \(\mathcal Q\), not merely as a set of instantaneous likelihoods.

### 4.3 No general truth-convergence guarantee

Sterkenburg and de Heide also show that the standard open-minded variants are **not guaranteed to weakly merge with the truth**, even once the true hypothesis is formulated [SdH22]. This is a major objection, because classical Bayesianism earns much of its prestige from merger-style theorems.

**Repair:** import a **forward-looking constraint** on newly introduced hypotheses and their posterior mass. See §6 below.

### 4.4 The \(\mu\)-problem is not solved just by renaming it

V2 says the \(\mu\)-problem is “arguably no worse” than the prior problem. That is too quick. Karni and Vierø’s work on **reverse Bayesianism** shows that when awareness expands, there are principled constraints one may impose: probability mass shifts to the expanded space while **likelihood ratios on the old space are preserved** [KV13].

This does not solve \(\mu\), but it shows that the space of admissible expansion rules is **not** completely unconstrained.

### 4.5 Decision section too dependent on \(\Gamma\)-maximin

Troffaes emphasizes that \(\Gamma\)-maximin is only one criterion among several, and that maximality and E-admissibility often behave better as general-purpose rules [T07]. Pedersen and Wheeler argue that under dilation, some imprecise-probability decision rules can even make **cost-free information look undesirable**, so care is needed before turning “ambiguity aversion” into the default [PW15].

**Repair:** do not elevate \(\Gamma\)-maximin to the default λ-Bayesian decision rule.

### 4.6 The DS and CGT connections are weaker than hoped

The Dempster–Shafer connection is partial. Belief functions generate lower probabilities, but **not every lower probability is a belief function** [C21]. So λ-Bayesian intervals should not be advertised as automatically identical to DS belief/plausibility. Likewise, the CGT analogy still lacks the right multiplicative update algebra.

**Repair:** shift emphasis from CGT to **game-theoretic probability / imprecise probability trees**, where local predictive uncertainty, repeated updating, and upper/lower probabilities already have a mature formalism [dCH08; SV01].

---

## 5. The right generalization: process λ-Bayesianism

Here is the version I would now defend as the real mathematical core.

### Definition (process λ-Bayesianism)

A process λ-Bayesian model consists of:

1. Conceived hypotheses \(H_1,\dots,H_n\) with priors \(p_i\) and ordinary likelihood laws.
2. Catch-all prior mass \(u\).
3. A **credal process** \(\mathcal Q\): a set of probability measures on infinite evidence paths.

For a realized history \(h\), the posterior set is

\[
\mathcal P_h := \left\{
\left(
\frac{L_1(h)p_1}{D_h+uQ(h)},\dots,\frac{L_n(h)p_n}{D_h+uQ(h)},\frac{uQ(h)}{D_h+uQ(h)}
\right)
: Q\in\mathcal Q
\right\}.
\]

### Why this is better

- It makes the ex post formula exact.
- It correctly locates the ambiguity in a **set of predictive processes**.
- It allows one-step prediction after history \(h\) to be computed from the family
  \(
  \{Q(e_{t+1}\mid h):Q\in\mathcal Q\}
  \),
  which is what one needs for sequential learning and decision.

This is mathematically very close to an **imprecise probability tree with local predictive models** [dCH08]. That is a cleaner home than the old CGT analogy.

---

## 6. Dynamic consistency repair: rectangular λ-Bayesianism

Epstein and Schneider show that in recursive multiple-priors models, **dynamic consistency** is tied to a structural property called **rectangularity**: roughly, admissible one-step conditionals at each history must combine freely into admissible global priors [ES03].

### Definition (rectangular λ-Bayes, proposal)

Let \(I(h)\subseteq[0,1]\) be the admissible interval for the catch-all’s next-step forecast after history \(h\). Define \(\mathcal Q\) to be the set of all processes \(Q\) such that for every history \(h\),

\[
Q(e_{t+1}=1\mid h)\in I(h)
\]

(and analogously for finite observation alphabets).

When \(\mathcal Q\) is generated historywise in this way, it is rectangular by construction: any measurable selection of admissible local forecasts produces an admissible global process.

### Why this matters

- It blocks the complaint that the \(\lambda_t\)'s are just free-floating stagewise knobs.
- It makes prior-by-prior Bayes updating well-defined in the same style as recursive multiple-priors models [ES03].
- It provides the right foundation for **dynamic programming** and sequential choice.

This is the sequential theorem v2 was really missing.

---

## 7. Expansion and old evidence: from “free \(\mu\)” to constrained awareness growth

### 7.1 Reverse Bayesianism as a guide

Karni and Vierø study how beliefs should evolve under **growing awareness** and derive a “reverse Bayesianism” principle under which probability mass shifts to the expanded space while preserving **likelihood ratios on the original space** [KV13]. This is the closest relevant axiomatic literature for the \(\mu\)-step.

That suggests the following.

### Proposal A (ratio-preserving base rule)

When a new explicit hypothesis \(H_{n+1}\) is shaved off the catch-all:

- preserve ratios among the previously explicit \(H_1,\dots,H_n\);
- draw the mass for \(H_{n+1}\) entirely from the catch-all;
- treat \(\mu\) initially as an **interval** rather than a point unless further structure is supplied.

This keeps the original Wenmackers–Romeijn intuition but interprets it as a **reverse-Bayesian / awareness-consistent** move rather than an arbitrary assignment [WR16; KV13].

### 7.2 Overfitting problem for new theories

Sterkenburg and de Heide stress a crucial issue: once new hypotheses are introduced *after* data are known, they may be chosen so as to **overfit** the old data, and unconstrained posterior assignment can block truth-convergence [SdH22].

### Proposal B (forward-looking λ-expansion)

When a new hypothesis \(K\) is introduced at time \(t\), require its past-history likelihood \(L_K(h_t)\) to satisfy a **forward-looking admissibility constraint** relative to the pre-expansion catch-all. Two candidate versions:

1. **Band constraint:**
   \[
   L_K(h_t)\in [q^-_{h_t},q^+_{h_t}],
   \]
   where \([q^-_{h_t},q^+_{h_t}]\) is the pre-expansion catch-all history-likelihood band.
2. **Reference-predictive constraint:** require the new hypothesis to match a designated reference predictive law on past observations, in the spirit of the forward-looking repair developed by Sterkenburg and de Heide [SdH22].

The point is not that these exact constraints are final. The point is that **retroactive replay alone is too permissive**. The expansion rule must include an anti-overfitting principle.

### 7.3 What to do with \(\mu\) right now

There are three defensible current options.

- **Vacuous \(\mu\)-interval:** let \(\mu\in[0,1]\) initially. Most cautious, but very wide.
- **Awareness-consistent \(\mu\)-interval:** restrict \(\mu\) by reverse-Bayesian or domain-specific constraints.
- **Complexity-weighted \(\mu\):** choose \(\mu\) using an MDL / algorithmic-complexity penalty. This is promising but still speculative.

My recommendation for the next formal version is the second: use **interval-valued \(\mu\)** plus awareness-consistency constraints, and leave complexity-weighting as a later research program.

---

## 8. Decision theory: replace the single default by a rule stack

V2’s decision section should be rewritten more conservatively.

### 8.1 Static decisions

Given a posterior credal set \(\mathcal P_h\), use this stack:

1. **Admissibility:** eliminate pointwise dominated acts.
2. **Default rule:** use **maximality** or **E-admissibility**.
3. **Optional safety rule:** use **\(\Gamma\)-maximin** only when the application is genuinely adversarial or safety-critical.

This follows the standard hierarchy in the imprecise-probability decision literature [T07].

### 8.2 Why not make \(\Gamma\)-maximin the default?

Because it is often too coarse, and it can interact poorly with dilation phenomena. Pedersen and Wheeler argue that some imprecise-probability decision rules can recommend delaying or ignoring cost-free information in dilation cases [PW15]. That does not refute \(\Gamma\)-maximin outright, but it means it should not be treated as obviously canonical.

### 8.3 Sequential decisions

For sequential planning, **rectangular process semantics is mandatory**. Without it, time consistency and dynamic programming can fail [ES03; T07]. So a genuine λ-Bayesian decision theory should be presented as **rectangular process λ-Bayes + maximality/E-admissibility by default**.

---

## 9. Replacing CGT with a better mathematical neighbor

The CGT analogy remains conceptually useful: some comparisons are robust, some are genuinely unresolved. But the operational mathematics is elsewhere.

### Better structural match: imprecise probability trees / game-theoretic probability

De Cooman and Hermans explicitly connect Walley-style imprecise probability with Shafer–Vovk style game-theoretic probability and show how to work with **imprecise probability trees** carrying local predictive uncertainty [dCH08]. This is strikingly close to what process λ-Bayesianism needs.

The upshot is:

- the catch-all is naturally represented by **local predictive sets** on an event tree;
- updating is already built into the tree semantics;
- lower and upper probabilities arise directly from the sequential structure;
- computational techniques already exist for these models [dCH08].

So the next serious mathematical push should likely move **away from CGT and toward imprecise stochastic processes / event trees**.

---

## 10. Concrete v3 scorecard

### What now looks solid

1. **Conceived-order invariance** is extremely robust.
2. **Ex post collapse to a scalar catch-all history-likelihood** is exact.
3. **Posterior sets are low-dimensional and geometrically simple**.
4. **The correct generalization is a credal process over histories**.
5. **The right sequential consistency condition is rectangularity-like**.

### What remains unresolved

1. A clean **truth-merger theorem** for a repaired λ-framework.
2. A principled and non-vacuous treatment of **\(\mu\)**.
3. A full **anti-overfitting rule** for new hypotheses introduced after seeing data.
4. Exact conditions under which λ-posteriors coincide with a **belief function** rather than just a generic lower/upper probability model.
5. Efficient algorithms for large evidence trees with several structured catch-all blocks.

---

## 11. Research parking lot: directions to return to later

These are the directions I would explicitly keep on the board for the next iteration.

### Priority A: foundational theorems

1. **Rectangular λ-Bayes theorem.** Prove that if the catch-all is represented by a rectangular credal process, then prior-by-prior Bayes updating is dynamically consistent for sequential decisions.
2. **Forward-looking weak merger.** Identify conditions under which a forward-looking λ-agent weakly merges with the truth once the truth is formulated.
3. **Natural vs regular extension.** Work out whether λ-updating is better modeled by natural extension, regular extension, or a custom conditional lower-prevision rule.

### Priority B: expansion / awareness

4. **Axiomatize λ-expansion.** Translate Karni–Vierø style awareness consistency into a direct axiom system for hypothesis-space expansion.
5. **Anti-overfitting penalties.** Introduce MDL / complexity penalties for new hypotheses so that replay of old evidence does not reward arbitrary memorization.

### Priority C: structural bridges

6. **DS boundary conditions.** Characterize exactly when λ-posterior lower/upper probabilities are belief/plausibility functions.
7. **Imprecise Markov version.** Develop a Markovian λ-Bayes where the catch-all is an imprecise transition operator rather than a generic process.
8. **Event-tree reformulation.** Rewrite the framework entirely in the language of imprecise probability trees.

### Priority D: applications and computation

9. **Reference implementation.** Build software for posterior bands, robust rankings, and decision recommendations under process λ-Bayes.
10. **Case studies.** Test on scientific revolutions / unconceived-alternative scenarios rather than toy examples only.

---

## 12. Bottom line

The strongest version of the project is no longer:

> “Bayesianism needs a new algebraic value type for the catch-all.”

It is:

> “Open-hypothesis Bayesian learning is best represented by a **structured credal process** in which the catch-all is a set of predictive laws over evidence histories. Ex post, this process collapses to a scalar history-likelihood; ex ante, dynamic consistency requires rectangular process structure; awareness growth requires constrained expansion rules.”

That version is mathematically cleaner, better connected to the literature, and much harder to dismiss as mere hand-waving.

---

## References

- **[WR16]** Sylvia Wenmackers and Jan-Willem Romeijn, “New Theory about Old Evidence: A framework for open-minded Bayesianism,” *Synthese* **193**(4), 1225–1250 (2016). DOI: 10.1007/s11229-014-0632-x.
- **[SdH22]** Tom Sterkenburg and Romin W. de Heide, “On the truth-convergence of open-minded Bayesianism,” *Review of Symbolic Logic* (2022).
- **[KV13]** Edi Karni and Marie-Louise Vierø, “Reverse Bayesianism: A Choice-Based Theory of Growing Awareness,” *American Economic Review* **103**(7), 2790–2810 (2013).
- **[ES03]** Larry G. Epstein and Martin Schneider, “Recursive multiple-priors,” *Journal of Economic Theory* **113**(1), 1–31 (2003).
- **[T07]** Matthias C. M. Troffaes, “Decision making under uncertainty using imprecise probabilities,” *International Journal of Approximate Reasoning* **45**(1), 17–29 (2007). DOI: 10.1016/j.ijar.2006.06.001.
- **[PW15]** Arthur P. Pedersen and Gregory Wheeler, “Dilation, disintegrations, and delayed decisions,” (2015).
- **[MMD19]** Enrique Miranda, Itziar Montes, and Sébastien Destercke, “A Unifying Frame for Neighbourhood and Distortion Models,” *Proceedings of Machine Learning Research* **103**, 304–313 (2019).
- **[MVC23]** Enrique Miranda and Arthur Van Camp, “A Study of Jeffrey’s Rule With Imprecise Probability Models,” *Proceedings of Machine Learning Research* **215**, 344–355 (2023).
- **[dCH08]** Gert de Cooman and Filip Hermans, “Imprecise probability trees: Bridging two theories of imprecise probability,” *Artificial Intelligence* **172**(11), 1400–1427 (2008). DOI: 10.1016/j.artint.2008.03.001.
- **[SV01]** Glenn Shafer and Vladimir Vovk, *Probability and Finance: It’s Only a Game!* Wiley (2001).
- **[C21]** Esther Anna Corsi, Tommaso Flaminio, and Hykel Hosni, “When Belief Functions and Lower Probabilities are Indistinguishable,” *Proceedings of Machine Learning Research* **147**, 83–89 (2021).
- **[W91]** Peter Walley, *Statistical Reasoning with Imprecise Probabilities*, Chapman and Hall (1991).
