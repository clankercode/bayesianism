# λ-Bayesianism v4: Rectangular Event-Tree Semantics, Conservative Refinement, and Honest Convergence Criteria

*This is the next research iteration after the uploaded v2/v3 notes. It tries to move from “interesting reformulation” to actual new mathematics while staying honest about what is borrowed from the literature and what seems genuinely new.*

## 0. What is actually new in this iteration

There are two different kinds of material in this note.

### Imported structure from the literature

- **Open-minded Bayesianism with a catch-all and ratio-preserving expansion** is already in Wenmackers and Romeijn [WR16].
- **Truth-convergence failure and the need for a forward-looking repair** are already in Sterkenburg and de Heide [SdH22].
- **Rectangular process semantics and dynamic consistency** come from Epstein and Schneider [ES03].
- **Event-tree / imprecise-process recursion** comes from Walley-style imprecise probability and the de Cooman–Hermans bridge to imprecise probability trees [W91; dCH08].
- **Awareness-growth / reverse-Bayesian proportional-shift ideas** come from Karni and Vierø [KV13].

### Candidate original contributions of this iteration

The pieces below look to me like genuine additions specific to the λ-project:

1. An **exact reachable history-likelihood interval theorem** for rectangular λ-processes on finite event trees.
2. A **conservative refinement theorem**: replaying old evidence after introducing a new hypothesis only redistributes the **old catch-all posterior**; it creates no support ex nihilo.
3. A **maximal admissible shave-off coefficient**
   \[
   \mu_{\max}(K;Q)=\inf_{\omega:K(\omega)>0}\frac{Q(\omega)}{K(\omega)},
   \]
   which turns the previously free \(\mu\) into a measure-domination bound.
4. A sharp **truth-indistinguishable obstruction theorem** showing exactly why posterior concentration on the named truth can fail even after the truth becomes explicit.
5. A matching **uniform domination criterion** giving a sufficient condition for lower posterior convergence to the explicit truth.

I would still **not** call the overall framework a new foundational alternative to Bayesianism. But these five items are now strong enough to investigate as potentially publishable mathematical refinements of the open-minded / credal picture rather than a mere rebranding of it [WR16; SdH22].

---

## 1. Setup: finite-horizon process λ-Bayes on an event tree

To keep the mathematics clean, work on a finite horizon \(T\) and a finite observation alphabet \(\mathcal X\). The set of terminal paths is

\[
\Omega_T := \mathcal X^T.
\]

A history is a finite string \(h=x_{1:t}\in \mathcal X^t\), with \(t\le T\). Write \(|h|=t\), and let \(he\) denote concatenation with the next observation \(e\in\mathcal X\).

There are two kinds of models.

### 1.1 Explicit hypotheses

The explicitly conceived hypotheses are \(H_1,\dots,H_n\), with prior masses \(p_1,\dots,p_n\), and each \(H_i\) comes with a precise law \(P_i\) on \(\Omega_T\). For any history \(h\), define the explicit history-likelihood

\[
L_i(h):=P_i(h),
\]

and the explicit evidence mass

\[
D_h := \sum_{i=1}^n p_i L_i(h).
\]

### 1.2 The catch-all as a rectangular credal process

Let the catch-all prior mass be \(u>0\). At each nonterminal history \(h\), specify a nonempty compact convex set

\[
K_h\subseteq \Delta(\mathcal X)
\]

of admissible one-step predictive distributions for the catch-all. This induces a **rectangular** set \(\mathcal Q\) of catch-all processes:

\[
\mathcal Q := \Big\{Q_q : Q_q(x_{1:T}) = \prod_{t=0}^{T-1} q_{x_{1:t}}(x_{t+1}),\ \ q_h\in K_h\text{ for every history }h\Big\}.
\]

This is the cleanest process-level version of λ-Bayesianism. It replaces a free-floating sequence \((\lambda_t)\) by local forecast sets on an event tree. That is the right way to respond to the dynamic-incoherence criticism pressed by Sterkenburg and de Heide [SdH22] and to the rectangularity requirement stressed by Epstein and Schneider [ES03].

For a fixed \(Q\in\mathcal Q\), posterior updating on the coarse partition \(\{H_1,\dots,H_n,H_c\}\) is ordinary Bayes:

\[
P_Q(H_i\mid h)=\frac{p_iL_i(h)}{D_h+uQ(h)},
\qquad
P_Q(H_c\mid h)=\frac{uQ(h)}{D_h+uQ(h)}.
\]

---

## 2. Exact history-likelihood reachability under rectangularity

The first task is to replace the stagewise-\(\lambda\) picture by an exact event-tree theorem.

For a realized history \(h=x_{1:t}\), define the lower and upper one-step catch-all forecasts along that realized path by

\[
\underline\lambda(x_s\mid x_{1:s-1})
:= \min_{q\in K_{x_{1:s-1}}} q(x_s),
\qquad
\overline\lambda(x_s\mid x_{1:s-1})
:= \max_{q\in K_{x_{1:s-1}}} q(x_s).
\]

Then define recursively

\[
\underline q(\emptyset)=\overline q(\emptyset)=1,
\]

and for \(h=x_{1:t}\),

\[
\underline q(h):=\prod_{s=1}^t \underline\lambda(x_s\mid x_{1:s-1}),
\qquad
\overline q(h):=\prod_{s=1}^t \overline\lambda(x_s\mid x_{1:s-1}).
\]

### Theorem 1 (Exact reachable history-likelihood interval)

For every realized history \(h\),

\[
\{Q(h):Q\in\mathcal Q\} = [\underline q(h),\overline q(h)].
\]

#### Proof

Fix \(h=x_{1:t}\). Any \(Q\in\mathcal Q\) has the chain-rule form

\[
Q(h)=\prod_{s=1}^t q_{x_{1:s-1}}(x_s),
\qquad q_{x_{1:s-1}}\in K_{x_{1:s-1}}.
\]

Because each \(K_{x_{1:s-1}}\) is compact, the minimum and maximum values of the coordinate map \(q\mapsto q(x_s)\) are attained, so each factor lies in the closed interval

\[
q_{x_{1:s-1}}(x_s)\in [\underline\lambda(x_s\mid x_{1:s-1}),\overline\lambda(x_s\mid x_{1:s-1})].
\]

Therefore every reachable \(Q(h)\) lies in \([\underline q(h),\overline q(h)]\).

Conversely, because each \(K_{x_{1:s-1}}\) is convex and the coordinate map \(q\mapsto q(x_s)\) is linear, the set of attainable values of \(q(x_s)\) is exactly the full interval \([\underline\lambda,\overline\lambda]\). The choices at different histories are independent by rectangularity. Hence

\[
\{Q(h):Q\in\mathcal Q\}
= \Big\{\prod_{s=1}^t z_s : z_s\in [\underline\lambda(x_s\mid x_{1:s-1}),\overline\lambda(x_s\mid x_{1:s-1})]\Big\}.
\]

The product map is continuous and monotone on the nonnegative box of factor values, so its image is exactly the interval with endpoints given by all-lower and all-upper choices, namely \([\underline q(h),\overline q(h)]\). ∎

### Corollary 1 (Exact posterior bands)

For any explicit hypothesis \(H_i\),

\[
P(H_i\mid h) \in
\left[
\frac{p_iL_i(h)}{D_h+u\overline q(h)},
\frac{p_iL_i(h)}{D_h+u\underline q(h)}
\right],
\]

and the interval is exact. Likewise

\[
P(H_c\mid h) \in
\left[
\frac{u\underline q(h)}{D_h+u\underline q(h)},
\frac{u\overline q(h)}{D_h+u\overline q(h)}
\right].
\]

#### Proof

For fixed \(h\), \(P_Q(H_i\mid h)\) is monotone decreasing in \(Q(h)\), and \(P_Q(H_c\mid h)\) is monotone increasing in \(Q(h)\). Apply Theorem 1. ∎

### Corollary 2 (Precise explicit Bayes factors)

For all \(Q\in\mathcal Q\),

\[
\frac{P_Q(H_i\mid h)}{P_Q(H_j\mid h)}
= \frac{p_iL_i(h)}{p_jL_j(h)}.
\]

So the relative ordering of explicitly conceived hypotheses is exact, not interval-valued.

This is the most stable theorem in the whole project, and it remains true for arbitrary precise catch-all processes \(Q\), not just for rectangular ones.

---

## 3. Bellman recursion on the catch-all tree

The event-tree literature already shows that local imprecision induces recursive lower and upper expectations [W91; dCH08]. In the λ-setting the specialization is straightforward and useful.

For a nonterminal history \(h\), let \(\mathcal Q\vert h\) denote the set of continuation processes on the subtree rooted at \(h\). For any bounded terminal payoff \(f:\Omega_T\to\mathbb R\), define the lower continuation value

\[
\underline E_h[f] := \inf_{Q\in\mathcal Q\vert h} E_Q[f\mid h].
\]

### Theorem 2 (Rectangular Bellman recursion)

If \(h\) is terminal, then \(\underline E_h[f]=f(h)\). If \(h\) is nonterminal, then

\[
\underline E_h[f]
=
\inf_{q\in K_h}
\sum_{e\in\mathcal X} q(e)\,\underline E_{he}[f].
\]

The analogous upper recursion is

\[
\overline E_h[f]
=
\sup_{q\in K_h}
\sum_{e\in\mathcal X} q(e)\,\overline E_{he}[f].
\]

#### Proof

Fix a nonterminal history \(h\). Any continuation process in \(\mathcal Q\vert h\) is determined by a first-step forecast \(q\in K_h\) and, for each \(e\in\mathcal X\), an arbitrary continuation process \(Q_e\in\mathcal Q\vert he\). Therefore

\[
E_Q[f\mid h] = \sum_{e\in\mathcal X} q(e) E_{Q_e}[f\mid he].
\]

Taking the infimum over all branchwise continuation choices yields

\[
\inf_{\{Q_e\}} \sum_e q(e)E_{Q_e}[f\mid he]
=
\sum_e q(e)\inf_{Q_e\in\mathcal Q\vert he} E_{Q_e}[f\mid he]
=
\sum_e q(e)\underline E_{he}[f],
\]

because the branches are independent and the coefficients \(q(e)\) are nonnegative. Finally infimize over \(q\in K_h\). ∎

### Why this matters

This is the dynamic-programming fact the older λ-notes were missing. It is not a new general theorem — it is a specialization of standard imprecise-process recursion [dCH08] — but it is the right mathematical answer to the criticism that the old \(\lambda_t\)'s were just sequential knobs with no process semantics. In this formulation, they are local coordinates of a rectangular event-tree model.

---

## 4. Expansion as **refinement** of the catch-all, not ex nihilo creation

The old \(\mu\)-step treated the introduction of a new hypothesis as a partially free redistribution of catch-all mass. The right mathematical repair is to model expansion as a **refinement** of the catch-all process.

### Definition 1 (\(\mu\)-refinement)

Fix a precise catch-all process \(Q\) on \(\Omega_T\). A proposed new explicit hypothesis \(K\) is **\(\mu\)-refinable from \(Q\)** if there exists a residual process \(R\) such that

\[
Q = \mu K + (1-\mu)R
\]

as probability measures on \(\Omega_T\), for some \(\mu\in[0,1]\).

Interpretation: \(K\) was already “inside” the old catch-all as a genuine submodel of weight \(\mu\), and the expansion simply makes it explicit.

This is much more conservative than allowing arbitrary retrospective replay. It is also the closest process-level analogue I can see to the “shaving off from the catch-all” picture in Wenmackers–Romeijn [WR16] and the proportional-mass-shift spirit of reverse Bayesianism [KV13].

### Theorem 3 (Conservative refinement / posterior conservation)

Assume \(K\) is \(\mu\)-refinable from \(Q\), so \(Q=\mu K+(1-\mu)R\). Before expansion, the posterior catch-all mass after history \(h\) is

\[
C_h(Q) := \frac{uQ(h)}{D_h+uQ(h)}.
\]

After expansion into the refined partition

\[
\{H_1,\dots,H_n,K,H'_c\}
\]

with priors \(p_1,\dots,p_n,\mu u,(1-\mu)u\), replay of the old evidence yields

\[
P(K\mid h)=\frac{\mu u K(h)}{D_h+uQ(h)},
\qquad
P(H'_c\mid h)=\frac{(1-\mu)u R(h)}{D_h+uQ(h)}.
\]

Hence

\[
P(K\mid h)+P(H'_c\mid h)=C_h(Q).
\]

So expansion preserves the **total** old catch-all posterior exactly; it only repartitions it internally.

#### Proof

Because \(Q=\mu K+(1-\mu)R\) on terminal paths, summing over all descendants of \(h\) gives

\[
Q(h)=\mu K(h)+(1-\mu)R(h).
\]

The replay posteriors are then ordinary Bayes posteriors on the refined partition with denominator

\[
D_h + \mu u K(h) + (1-\mu)u R(h) = D_h + uQ(h).
\]

Adding the two refined catch-all pieces gives

\[
\frac{\mu uK(h)+(1-\mu)uR(h)}{D_h+uQ(h)}
=
\frac{uQ(h)}{D_h+uQ(h)}
=
C_h(Q).
\]

∎

### Corollary 3 (Old-evidence confirmation = redistribution of old catch-all support)

Under the same assumptions,

\[
P(K\mid h)
=
\alpha_h(K;Q,\mu)\, C_h(Q),
\qquad
\alpha_h(K;Q,\mu):=\frac{\mu K(h)}{Q(h)}.
\]

Moreover \(0\le \alpha_h(K;Q,\mu)\le 1\).

#### Proof

The formula is immediate from Theorem 3. Also,

\[
Q(h)=\mu K(h)+(1-\mu)R(h)\ge \mu K(h),
\]

so \(\alpha_h\le 1\). ∎

### Interpretation

This is, I think, the cleanest honest answer to the old-evidence issue.

A newly introduced hypothesis can indeed receive retrospective confirmation from old data, but only by appropriating a portion of the **already existing catch-all posterior reservoir**. That portion is determined by its explanatory share \(\alpha_h\). The new hypothesis does **not** get to conjure confirmation from nowhere.

This is stronger and cleaner than the earlier “expansion + replay” story.

---

## 5. The largest coherent \(\mu\): a domination coefficient

The next question is whether a proposed \(\mu\) is coherent. On a finite path space there is an exact answer.

### Theorem 4 (Maximal admissible shave-off coefficient)

Let \(Q\) be a precise catch-all process and \(K\) a proposed new precise hypothesis on the finite path space \(\Omega_T\). Then a residual probability measure \(R\) satisfying

\[
Q = \mu K + (1-\mu)R
\]

exists **iff**

\[
\mu \le \mu_{\max}(K;Q)
:=
\inf_{\omega\in\Omega_T:K(\omega)>0}\frac{Q(\omega)}{K(\omega)}.
\]

#### Proof

(**Necessity**) If \(Q=\mu K+(1-\mu)R\), then for every terminal path \(\omega\),

\[
Q(\omega)=\mu K(\omega)+(1-\mu)R(\omega)\ge \mu K(\omega).
\]

So whenever \(K(\omega)>0\),

\[
\mu \le \frac{Q(\omega)}{K(\omega)}.
\]

Taking the infimum over such \(\omega\) proves necessity.

(**Sufficiency**) Assume \(\mu\le \mu_{\max}(K;Q)\). Define

\[
R(\omega):=\frac{Q(\omega)-\mu K(\omega)}{1-\mu}.
\]

By the assumed bound, each numerator is nonnegative, so \(R(\omega)\ge 0\). Also

\[
\sum_{\omega\in\Omega_T} R(\omega)
=
\frac{1-\mu}{1-\mu}=1.
\]

Hence \(R\) is a probability measure and \(Q=\mu K+(1-\mu)R\). ∎

### Definition 2 (Dominated refinement coefficient)

Call \(\mu_{\max}(K;Q)\) the **dominated refinement coefficient** of \(K\) relative to \(Q\).

This is the main repair to the old free-\(\mu\) problem. The new hypothesis can only be shaved off with weight up to the amount by which the old catch-all actually dominates it path by path.

### Corollary 4 (Past-history necessary bounds)

If \(K\) is \(\mu\)-refinable from \(Q\), then for every history \(h\),

\[
\mu \le \frac{Q(h)}{K(h)}
\quad\text{whenever }K(h)>0.
\]

#### Proof

Sum the terminal-path inequality \(Q(\omega)\ge \mu K(\omega)\) over all \(\omega\) extending \(h\). ∎

This gives an immediate anti-overfitting test: a hypothesis that assigns far too much mass to the already observed history cannot be shaved off with a large prior weight from the old catch-all.

### Proposition 5 (Existential versus robust admissibility for a credal catch-all)

Now let the catch-all be credal: \(\mathcal Q\) instead of a single \(Q\). Define

\[
\mu_{\max}^{\exists}(K;\mathcal Q)
:= \sup_{Q\in\mathcal Q} \mu_{\max}(K;Q),
\qquad
\mu_{\max}^{\forall}(K;\mathcal Q)
:= \inf_{Q\in\mathcal Q} \mu_{\max}(K;Q).
\]

Then:

- \(\mu\le \mu_{\max}^{\exists}(K;\mathcal Q)\) iff \(K\) is refinable from **at least one** admissible catch-all process.
- \(\mu\le \mu_{\max}^{\forall}(K;\mathcal Q)\) iff the same \(\mu\)-refinement can be performed **prior-by-prior for every** admissible catch-all process.

This splits the old \(\mu\)-problem into two transparent notions: **existential admissibility** and **robust admissibility**.

---

## 6. Truth-convergence: one sharp obstruction and one real sufficient condition

The most serious criticism in the literature is still the truth-convergence problem [SdH22]. The next two propositions clarify exactly what a repaired λ-framework must and must not do.

### Proposition 6 (Truth-indistinguishable obstruction)

Suppose the true explicit hypothesis is \(H_*\) with prior mass \(p_*>0\). If the catch-all credal set still contains some \(Q^*\in\mathcal Q\) such that along the realized history \(h\),

\[
Q^*(h)=L_*(h),
\]

then

\[
P_{Q^*}(H_*\mid h)
=
\frac{p_*L_*(h)}{D_h+uL_*(h)}
\le
\frac{p_*}{p_*+u}.
\]

Therefore, if such truth-indistinguishable catch-all processes remain admissible indefinitely, lower posterior concentration on the **named** truth is impossible.

#### Proof

Insert \(Q^*(h)=L_*(h)\) into Bayes’s rule:

\[
P_{Q^*}(H_*\mid h)
=
\frac{p_*L_*(h)}{p_*L_*(h)+\sum_{i\ne *}p_iL_i(h)+uL_*(h)}
\le
\frac{p_*L_*(h)}{p_*L_*(h)+uL_*(h)}
=
\frac{p_*}{p_*+u}.
\]

∎

### Why Proposition 6 matters

This isolates the real obstruction. It is **not** merely that the catch-all exists. It is that the catch-all may still contain processes observationally indistinguishable from the newly explicit truth. Unless those are removed or their mass is transferred, posterior concentration on the named true hypothesis cannot happen.

This also explains why predictive weak merger and posterior concentration are different targets: predictive probabilities can merge while the explicit truth and the residual catch-all remain observationally tied.

### Proposition 7 (Uniform domination criterion for lower posterior convergence)

Assume the true explicit hypothesis is \(H_*\), and let \(h_t\) be the length-\(t\) realized history. Suppose that, \(H_*\)-almost surely,

1. for every false explicit \(H_i\neq H_*\),
   \[
   \frac{L_i(h_t)}{L_*(h_t)} \to 0,
   \]
2. and the catch-all upper history-likelihood satisfies
   \[
   \frac{\overline q(h_t)}{L_*(h_t)} \to 0.
   \]

Then

\[
\underline P(H_*\mid h_t)
:=
\inf_{Q\in\mathcal Q} P_Q(H_*\mid h_t)
\to 1.
\]

#### Proof

By Corollary 1,

\[
\underline P(H_*\mid h_t)
=
\frac{p_*L_*(h_t)}{\sum_{i=1}^n p_iL_i(h_t)+u\overline q(h_t)}.
\]

Divide numerator and denominator by \(p_*L_*(h_t)\):

\[
\underline P(H_*\mid h_t)
=
\frac{1}{1+
\sum_{i\ne *}\frac{p_iL_i(h_t)}{p_*L_*(h_t)}
+
\frac{u\overline q(h_t)}{p_*L_*(h_t)}}.
\]

By assumptions (1) and (2), both extra terms vanish, so the denominator tends to 1 and the fraction tends to 1. ∎

### Interpretation

Proposition 7 does **not** solve the truth-convergence problem in the full generality addressed by Sterkenburg and de Heide [SdH22]. It gives a transparent sufficient condition instead:

> posterior concentration on the explicit truth is restored once false explicit models and the **upper envelope** of the residual catch-all both become asymptotically negligible relative to the true likelihood.

That is the cleanest current roadmap I can see for a repaired convergence theorem.

---

## 7. A small worked example of the new \(\mu\)-theory

Take \(\Omega_2=\{00,01,10,11\}\). Suppose the pre-expansion catch-all process is

\[
Q=(0.40,0.10,0.10,0.40),
\]

and a proposed new explicit hypothesis is

\[
K=(0.70,0.10,0.10,0.10).
\]

Then

\[
\mu_{\max}(K;Q)
=
\min\Big\{\frac{0.40}{0.70},\frac{0.10}{0.10},\frac{0.10}{0.10},\frac{0.40}{0.10}\Big\}
=
\frac{4}{7}.
\]

So the new hypothesis can be shaved off coherently, but with weight at most \(4/7\), not arbitrarily close to 1.

If the observed history so far is \(h=0\), then

\[
Q(h)=0.50,
\qquad
K(h)=0.80.
\]

Under the maximal admissible shave-off,

\[
\alpha_h(K;Q,\mu_{\max})
=
\frac{(4/7)\cdot 0.80}{0.50}
\approx 0.914.
\]

So replay can move about \(91.4\%\) of the **old catch-all posterior at history \(0\)** into the new explicit hypothesis — a lot, but still not more than the old catch-all posterior itself.

This is exactly the right qualitative behavior: a strong retrodictor can inherit most of the old catch-all support, but not manufacture more support than the catch-all previously had.

---

## 8. Criticisms, and how much of each is now actually repaired

### Criticism A: “The old \(\lambda_t\)’s were just incoherent stagewise knobs.”

**Status:** substantially repaired.

The right answer is the event-tree formulation of Sections 1–3. A stagewise \(\lambda_t\) is no longer a free variable; it is the realized coordinate of a local model \(q_h\in K_h\) inside a rectangular process class. This is exactly the sort of process semantics demanded by dynamic-consistency work [ES03] and by imprecise probability trees [dCH08].

### Criticism B: “The old \(\mu\)-step was arbitrary.”

**Status:** partially repaired.

Theorem 4 replaces “pick a \(\mu\)” by a sharp coherence bound \(\mu\le \mu_{\max}(K;Q)\). This is a genuine mathematical improvement. But it does **not** yet tell us which \(K\) should be admitted in the first place. That remains an awareness/complexity/anti-overfitting problem.

### Criticism C: “Retrospective replay lets overfitters steal arbitrary posterior mass.”

**Status:** substantially repaired if refinement admissibility is imposed.

Theorem 3 and Corollary 3 show that once expansion is required to be a genuine refinement of the old catch-all, replay can only redistribute previously existing catch-all support. Theorem 4 then limits how much prior mass can be moved. Arbitrary memorizing overfitters typically fail the domination test \(Q\ge \mu K\).

### Criticism D: “Open-minded Bayesianism loses truth-convergence.”

**Status:** clarified, not fully solved.

Proposition 6 gives a sharp obstruction. Proposition 7 gives a strong sufficient condition. But a full weak-merger theorem for the repaired λ-framework is still open.

### Criticism E: “This is still derivative of imprecise probability.”

**Status:** true, but no longer fatal.

The framework is still best interpreted as a **structured credal / imprecise-process model**, not as a new foundational calculus [WR16; W91; dCH08]. The point of this iteration is narrower and more defensible: the λ-project now has a few specific theorems that are genuinely tailored to open-hypothesis catch-all refinement.

---

## 9. What I would claim, and what I would not claim, in a paper

### Claims I would now defend

1. **Rectangular process λ-Bayes** is the right process-level semantics for the original λ-idea.
2. The old scalar collapse picture survives, but only as an **event-history likelihood interval** inside a rectangular tree.
3. **Replay after awareness growth should be modeled as a conservative refinement of the catch-all.**
4. The resulting theory yields a principled **dominated refinement coefficient** \(\mu_{\max}\).
5. The truth-convergence problem can be split into a sharp **obstruction** and a real **sufficient condition**.

### Claims I would not defend

1. That λ-Bayesianism is a new foundational alternative to Bayesianism.
2. That the truth-convergence problem is fully solved.
3. That the \(\mu\)-problem is solved in the sense of giving a unique expansion rule.
4. That the framework yet has a complete dynamic decision theory.

---

## 10. Research queue: directions to come back to later

These are the directions that now look highest value.

### Priority 1: extend the new theorems

1. **Infinite-horizon refinement theorem.** Replace the finite-path \(\mu_{\max}\) by a Radon–Nikodym / essential-infimum version on cylinder \(\sigma\)-fields.
2. **Weak-merger theorem for rectangular λ-Bayes.** Try to strengthen Proposition 7 from posterior concentration under a strong domination condition to a predictive weak-merger theorem closer to the Sterkenburg–de Heide target [SdH22].
3. **Robust refinement over a credal catch-all.** Work out when robust admissibility \(\mu\le \mu^{\forall}_{\max}(K;\mathcal Q)\) is tractable and not vacuous.

### Priority 2: awareness and anti-overfitting

4. **Complexity-weighted admission of new hypotheses.** Combine refinement admissibility with an MDL/Kolmogorov-style penalty so that a new hypothesis must be both catch-all-compatible and not gratuitously tailored to old data.
5. **Forward-looking compatibility.** Compare the dominated-refinement rule here with the Sterkenburg–de Heide rule that new hypotheses inherit the agent’s own past predictive assignment on old data [SdH22].

### Priority 3: structural bridges

6. **Belief-function boundary.** Characterize exactly when the λ-posterior lower/upper probabilities are belief/plausibility functions rather than generic lower probabilities.
7. **Imprecise Markov λ-Bayes.** Specialize the rectangular tree to a finite-state imprecise Markov chain and derive sharper computational results.

### Priority 4: paper strategy

8. **Most honest paper title right now:**
   *“Conservative catch-all refinement in open-minded Bayesianism”*
   or
   *“Rectangular process semantics and refinement bounds for open-minded Bayesianism.”*

That would be honest: not “a new theory of Bayesianism,” but a mathematically specific development inside the existing open-minded / credal literature.

---

## 11. Bottom line

This is the first iteration where I think the project has real mathematical content that is not just a renaming of known ideas.

The genuinely promising core is no longer “use λ as a mysterious new value type.” It is this:

> represent the catch-all by a **rectangular credal process** on an event tree, treat awareness-growth as **conservative refinement** of that process, and control the new-hypothesis mass by a **dominated refinement coefficient**.

That package is honest about its debts to the literature, but it also contains several specific theorems that are not already sitting verbatim in Wenmackers–Romeijn, Sterkenburg–de Heide, Epstein–Schneider, or the imprecise-probability texts.

---

## References

- **[WR16]** Sylvia Wenmackers and Jan-Willem Romeijn, “New Theory about Old Evidence: A Framework for Open-Minded Bayesianism,” *Synthese* **193**(4): 1225–1250 (2016). DOI: 10.1007/s11229-014-0632-x.
- **[SdH22]** Tom F. Sterkenburg and Rianne de Heide, “On the Truth-Convergence of Open-Minded Bayesianism,” *Review of Symbolic Logic* **15**(1): 64–100 (2022). DOI: 10.1017/S1755020321000022.
- **[ES03]** Larry G. Epstein and Martin Schneider, “Recursive Multiple-Priors,” *Journal of Economic Theory* **113**(1): 1–31 (2003). DOI: 10.1016/S0022-0531(03)00097-8.
- **[dCH08]** Gert de Cooman and Filip Hermans, “Imprecise Probability Trees: Bridging Two Theories of Imprecise Probability,” *Artificial Intelligence* **172**(11): 1400–1427 (2008). DOI: 10.1016/j.artint.2008.03.001.
- **[KV13]** Edi Karni and Marie-Louise Vierø, “Reverse Bayesianism: A Choice-Based Theory of Growing Awareness,” *American Economic Review* **103**(7): 2790–2810 (2013). DOI: 10.1257/aer.103.7.2790.
- **[W91]** Peter Walley, *Statistical Reasoning with Imprecise Probabilities*. Chapman and Hall, 1991.
