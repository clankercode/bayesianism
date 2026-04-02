# λ-Bayesianism: Partial-Order Credences for Open Hypothesis Spaces

## The core mathematical problem

Standard Bayesianism requires computing:

$$P(H_i|E) = \frac{P(E|H_i) \cdot P(H_i)}{\sum_j P(E|H_j) \cdot P(H_j) + P(E|H_c) \cdot P(H_c)}$$

where $H_c$ is the catch-all hypothesis. The term $P(E|H_c)$ — the catch-all likelihood — is indeterminate: it refers to the averaged prediction of all unconceived theories, weighted by an unknown internal distribution. Standard Bayesianism treats this as a missing *value*. We propose it is a missing *type*: the catch-all likelihood is not an unknown real number but a fundamentally different kind of mathematical object.

This document develops **λ-Bayesianism**, a conservative extension that:

- Reduces to standard Bayesianism when no catch-all is present
- Propagates catch-all indeterminacy through calculations via free parameters
- Induces a partial order over hypotheses (some pairs genuinely incomparable)
- Has well-defined update and expansion rules

We then explore whether combinatorial game theory provides the right algebraic language for the resulting structure.

---

## 1. The λ-Calculus: Parameterized Posteriors

### Setup

A **credence state** is a tuple $(p_1, \ldots, p_n, u)$ where:

- $p_i = P(H_i) \geq 0$ for each conceived hypothesis $H_i$
- $u = P(H_c) \geq 0$ for the catch-all
- $\sum_i p_i + u = 1$

For conceived hypotheses, the likelihoods $\ell_i = P(E|H_i)$ are known reals in $[0,1]$. For the catch-all, we introduce a **free parameter** $\lambda = P(E|H_c) \in [0,1]$.

### Update rule

Given evidence $E$, define the **conceived evidence mass**:

$$D = \sum_j \ell_j \cdot p_j$$

This is a known real number — it depends only on conceived hypotheses. The posteriors are then *functions of λ*:

$$p_i'(\lambda) = \frac{\ell_i \cdot p_i}{D + \lambda u}$$

$$u'(\lambda) = \frac{\lambda u}{D + \lambda u}$$

These are well-defined for all $\lambda \in [0,1]$ (the denominator $D + \lambda u > 0$ whenever any conceived hypothesis has nonzero likelihood, or $\lambda > 0$).

### What these functions look like

For a conceived hypothesis $H_i$:

- $p_i'(\lambda)$ is a **decreasing hyperbola** in $\lambda$
- At $\lambda = 0$: $p_i'(0) = \ell_i p_i / D$ (catch-all contributes nothing, conceived split everything)
- At $\lambda = 1$: $p_i'(1) = \ell_i p_i / (D + u)$ (catch-all maximally competitive)

For the catch-all:

- $u'(\lambda)$ is an **increasing function** of $\lambda$, starting at 0 and rising to $u / (D + u)$
- Its shape: $u'(\lambda) = \frac{\lambda u}{D + \lambda u}$, which is concave

The **interval posterior** for each conceived hypothesis is:

$$P(H_i|E) \in \left[\frac{\ell_i p_i}{D + u},\;\frac{\ell_i p_i}{D}\right]$$

The lower bound assumes the catch-all is maximally competitive ($\lambda = 1$); the upper bound assumes it contributes nothing ($\lambda = 0$).

---

## 2. The Partial Order: Robust Ranking vs. Confusion

### Definition

Given evidence $E$ and credence state $(p_1, \ldots, p_n, u)$, define:

- $H_i \succ_E H_j$ ("$H_i$ **robustly dominates** $H_j$") iff $p_i'(\lambda) > p_j'(\lambda)$ for all $\lambda \in [0,1]$
- $H_i \sim_E H_j$ ("$H_i$ **tied with** $H_j$") iff $p_i'(\lambda) = p_j'(\lambda)$ for all $\lambda$
- $H_i \| H_j$ ("$H_i$ **confused with** $H_j$") iff neither robustly dominates and they're not tied

### Theorem 1: Conceived hypotheses are never confused with each other

For any two conceived hypotheses $H_i, H_j$:

$$\frac{p_i'(\lambda)}{p_j'(\lambda)} = \frac{\ell_i p_i}{\ell_j p_j}$$

The denominators $(D + \lambda u)$ cancel. **The ratio is constant in $\lambda$.** Therefore one always dominates the other (or they're tied), regardless of the catch-all's likelihood.

This is a clean and significant result: the catch-all's indeterminacy *never infects the relative ordering of conceived hypotheses*. All the confusion is between conceived hypotheses and the catch-all.

### Theorem 2: The catch-all is confused with a specific band of conceived hypotheses

$H_i \succ_E H_c$ (robustly dominates catch-all) iff $p_i'(\lambda) > u'(\lambda)$ for all $\lambda \in [0,1]$.

Evaluating at $\lambda = 1$ (the hardest case for $H_i$):

$$\frac{\ell_i p_i}{D + u} > \frac{u}{D + u} \iff \ell_i p_i > u$$

Since $\ell_i p_i \geq 0$ and $u'(0) = 0$, we have $p_i'(0) > u'(0)$ always (when $\ell_i p_i > 0$).

So the catch-all is **confused with** $H_i$ whenever $0 < \ell_i p_i < u$. That is: whenever a conceived hypothesis has moderate support relative to the catch-all's prior mass.

Strong hypotheses ($\ell_i p_i > u$) robustly dominate the catch-all.
Weak hypotheses ($\ell_i p_i < u$) are confused with it — depending on how good the unconceived alternatives actually are, the weak hypothesis might be better or worse than the catch-all.

### Theorem 3: No conceived hypothesis is ever robustly dominated by the catch-all

$H_c \succ_E H_i$ would require $u'(\lambda) > p_i'(\lambda)$ for all $\lambda$, including $\lambda = 0$, where $u'(0) = 0$. Since $p_i'(0) = \ell_i p_i / D > 0$ for any hypothesis with nonzero prior and likelihood, this is impossible.

The catch-all can never *robustly* beat a conceived hypothesis. This makes sense: in the best case for $H_i$ (the unconceived theories predict nothing), $H_i$ wins. The catch-all can only compete when it happens to contain theories that predict $E$ well, which corresponds to high $\lambda$.

---

## 3. Sequential Updating: Dimensionality Growth

### Two pieces of evidence

After $E_1$ with parameter $\lambda_1$, the state is $(p_1'(\lambda_1), \ldots, p_n'(\lambda_1), u'(\lambda_1))$.

Now $E_2$ arrives with likelihoods $\ell_i^{(2)} = P(E_2|H_i)$ and new catch-all parameter $\lambda_2$.

$$p_i''(\lambda_1, \lambda_2) = \frac{\ell_i^{(2)} \cdot p_i'(\lambda_1)}{D_2(\lambda_1) + \lambda_2 \cdot u'(\lambda_1)}$$

where $D_2(\lambda_1) = \sum_j \ell_j^{(2)} p_j'(\lambda_1)$.

This is now a function of **two** free parameters. After $k$ evidence observations, posteriors are functions of $k$ parameters $(\lambda_1, \ldots, \lambda_k)$.

### Key property: conceived ratios remain λ-independent

$$\frac{p_i''(\lambda_1, \lambda_2)}{p_j''(\lambda_1, \lambda_2)} = \frac{\ell_i^{(2)} p_i'(\lambda_1)}{\ell_j^{(2)} p_j'(\lambda_1)} = \frac{\ell_i^{(2)} \ell_i^{(1)} p_i}{\ell_j^{(2)} \ell_j^{(1)} p_j}$$

**Still independent of all λ's.** The relative ordering of conceived hypotheses is determined entirely by their priors and cumulative likelihoods, regardless of what the catch-all does. This holds for any number of evidence steps.

### The confusion zone grows in dimensionality but not in scope

After $k$ evidence steps, the catch-all's position relative to each conceived hypothesis is a function $\mathbb{R}^k \to \mathbb{R}$. The "confused" zone (where $H_i \| H_c$) doesn't necessarily grow — strong evidence can push $\ell_i^{(1)} \cdots \ell_i^{(k)} p_i$ above $u$ regardless of the $\lambda$'s, achieving robust dominance.

But the *internal structure* of the confusion grows: with more evidence, there are more independent dimensions of ignorance about the catch-all. This captures something real — with more evidence, we know more about what the conceived theories predict but not more about what the *unconceived* theories predict. The framework quantifies this asymmetry precisely.

---

## 4. Hypothesis Space Expansion

When a new hypothesis $H_{n+1}$ is "conceived" and shaved off the catch-all, the state must transform. We need a rule for this non-evidence-driven change.

### The ratio-preservation rule

Proposed by Wenmackers and Romeijn (2016): keep probability ratios among existing conceived hypotheses fixed.

Before expansion: $(p_1, \ldots, p_n, u)$
After expansion: $(p_1, \ldots, p_n, p_{n+1}, u')$

Constraints:
- $p_i$ unchanged for all $i = 1, \ldots, n$
- $p_{n+1} + u' = u$ (mass comes from catch-all only)
- $p_{n+1} \in (0, u)$ (must be nontrivial)

The free parameter here is $\mu = p_{n+1}/u \in (0,1)$ — the fraction of the catch-all's mass assigned to the new hypothesis. This introduces *another* free parameter, but of a fundamentally different kind than the λ's:

- **λ-parameters** represent ignorance about what unconceived theories predict
- **μ-parameters** represent ignorance about how to distribute mass when conceiving new theories

### Tracking both kinds of indeterminacy

A credence state in the full framework is:

$$\mathcal{C} = (p_1, \ldots, p_n, u, \Lambda, M)$$

where $\Lambda = (\lambda_1, \ldots, \lambda_k)$ records the free parameters from $k$ evidence observations, and $M = (\mu_1, \ldots, \mu_m)$ records the free parameters from $m$ hypothesis space expansions.

Posteriors are functions $P(H_i | E_1, \ldots, E_k) : [0,1]^k \times [0,1]^m \to [0,1]$.

The partial order becomes: $H_i \succ H_j$ iff the inequality holds for **all** values of **all** free parameters.

---

## 5. Connection to Combinatorial Game Theory

### Why standard CGT doesn't directly apply

In CGT, a game $G = \{G^L \mid G^R\}$ has Left options and Right options. The theory classifies games into four outcome classes: positive (Left wins), negative (Right wins), zero (second player wins), and fuzzy (first player wins). The fuzzy class provides the "confused with zero" structure.

Direct application fails because:

1. Probabilities are in $[0,1]$, but games range over all of $\mathbb{R}$ and beyond
2. Probability measures must be normalized (sum to 1), which has no CGT analogue
3. CGT's algebraic operations (disjunctive sum) don't correspond to Bayesian operations

### Where the structural analogy holds

The analogy is at the level of the **partial order**, not the algebra. Here's the precise mapping:

| CGT | λ-Bayesianism |
|-----|---------------|
| Game value $G$ | Posterior credence function $p_i'(\vec{\lambda})$ |
| $G > 0$ (positive) | $H_i \succ H_c$ (robustly dominates catch-all) |
| $G < 0$ (negative) | $H_c \succ H_i$ (impossible, by Theorem 3) |
| $G = 0$ (zero) | $H_i \sim H_c$ (tied — degenerate case) |
| $G \| 0$ (fuzzy) | $H_i \| H_c$ (confused with catch-all) |

CGT's key insight is that fuzzy values aren't "unknown numbers" but a distinct *kind* of value with its own calculus. λ-Bayesianism makes the analogous move: the catch-all's position isn't an unknown probability but a parameterized family of probabilities, and the resulting partial order is the correct representation.

### A game-valued construction (speculative)

Can we go further and assign actual game values to credences? Here is one candidate construction.

**Definition.** For a conceived hypothesis with known likelihood $\ell$ and prior $p$, define its **support** as the real number $s_i = \ell_i p_i$.

For the catch-all with prior mass $u$, define its support as the **game**:

$$s_c = \{0 \mid u\}$$

In CGT, $\{0|u\}$ is a *number*: specifically $\{0|u\} = u/2$ when $u$ is a dyadic rational (and similar for other values). This is actually just a number, not fuzzy.

That doesn't capture what we want. We need a fuzzy game. Try instead:

**Definition (fuzzy catch-all).** Define the catch-all's support as:

$$s_c(\lambda) = \lambda u$$

for $\lambda \in [0,1]$, and represent this as the game:

$$\hat{s}_c = \{0 \mid u\} + * = u/2 + *$$

The value $u/2 + *$ is fuzzy: it is confused with $u/2$. Its "temperature" (thermographic value indicating strategic ambiguity) is positive, capturing the irreducible uncertainty.

Under this scheme:
- $H_i$ robustly dominates the catch-all iff $s_i > u/2 + *$, i.e., $s_i > u/2$ (since reals dominate star-shifted values when strictly greater). Actually: $s_i > u/2 + *$ iff $s_i > u/2$, since $* = \{0|0\}$ is infinitesimal in the sense that any positive number exceeds it.

Hmm, this gives a sharp cutoff at $s_i = u/2$ rather than at $s_i = u$. The λ-parameterized approach gives robust dominance at $s_i > u$, which is different. So the game-valued construction doesn't faithfully represent the λ-calculus — it collapses some of the confusion zone.

**Alternative: interval-game hybrids.** Instead of a single game value, represent the catch-all as:

$$\hat{s}_c = \{0 \mid u\}_{\text{hot}}$$

a "hot game" with temperature proportional to $u$. In CGT, hot games are genuinely contested: both players benefit from moving in them. The temperature measures how much they benefit. A hypothesis with support near $u/2$ is in the "contested zone" where the catch-all's actual value (determined by which unconceived theories are true) could swing the comparison.

The thermographic analysis of games provides a natural tool here. The **thermograph** of the catch-all traces out its value as a function of "tax rate" (analogous to our λ). The confusion zone corresponds to the temperature range where the game is still hot.

This connection is suggestive but not yet a full construction. The key missing piece: **how do game-valued credences compose under conditionalization?** In standard CGT, games compose under disjunctive sum ($G + H$). In Bayesian updating, credences compose multiplicatively (likelihood × prior / evidence). There's no established way to multiply game values in a way that preserves the combinatorial structure.

---

## 6. Testing Against Known Pathologies

### Test 1: Does λ-Bayesianism handle old evidence correctly?

**Setup:** Evidence $E$ is already known ($P(E) = 1$ in current state). A new hypothesis $H_2$ is conceived that entails $E$.

**Standard Bayesianism:** $P(H_2|E) = P(H_2)$ — no confirmation. Old evidence problem.

**λ-Bayesianism:** When $H_2$ is conceived (an expansion, not an evidence update), we use the expansion rule: $H_2$ gets mass $\mu \cdot u$ from the catch-all.

The question "does E confirm H_2?" is now reformulated: we compare the *current* state (H_2 recently conceived, evidence history includes E) against a counterfactual (H_2 conceived with the same mass, but E not yet observed).

In the λ-framework, we can answer this by computing what the posterior *would be* if we replayed evidence $E$ against the expanded space starting from equal mass. The computation is well-defined because the likelihoods $P(E|H_1)$ and $P(E|H_2)$ are known, and the catch-all contribution is parameterized by λ.

**Verdict:** Partial resolution. The old evidence problem is reframed as an expansion + replay problem. The replay is well-defined (no circularity), but the expansion's μ parameter is still free. The framework doesn't fully solve the problem but renders it precisely parameterized rather than undefined.

### Test 2: Does it avoid convergence to false certainty?

**Setup:** True hypothesis $H_{\text{true}}$ is inside the catch-all. Evidence stream $E_1, E_2, \ldots$ arrives.

**Standard Bayesianism with fixed P(E|Hc):** As shown earlier, wrong fixed likelihoods cause systematic drift toward false conceived hypotheses.

**λ-Bayesianism:** After $k$ evidence steps, the posterior on each conceived $H_i$ is:

$$P(H_i | E_1, \ldots, E_k) \in \left[\frac{\prod_t \ell_i^{(t)} \cdot p_i}{\sum_j \prod_t \ell_j^{(t)} p_j + u}, \; \frac{\prod_t \ell_i^{(t)} \cdot p_i}{\sum_j \prod_t \ell_j^{(t)} p_j}\right]$$

The upper bound (λ = 0 each time) grows as if the catch-all doesn't exist — this is the "overconfidence" scenario. The lower bound (λ = 1 each time) keeps the catch-all competitive.

Crucially, the **interval never collapses to a point** as long as $u > 0$. The framework permanently represents the uncertainty introduced by the catch-all. False certainty in a conceived hypothesis requires the interval's upper bound (the worst-case for the catch-all) to approach 1, which requires all conceived hypothesis except one to have vanishing cumulative likelihood. Even then, the lower bound stays below 1.

**Verdict:** λ-Bayesianism *provably cannot* converge to certainty in any conceived hypothesis while a catch-all remains. The catch-all acts as a permanent uncertainty reservoir. This is a feature, not a bug.

### Test 3: Partition dependence

**Setup:** Agent A uses space $\{H_1, H_2, H_c\}$; Agent B uses $\{H_1, H_{2a}, H_{2b}, H_c\}$ where $H_2 = H_{2a} \lor H_{2b}$.

**Standard Bayesianism with equal priors:** A gives $H_2$ prior 1/3; B gives $H_{2a}$ and $H_{2b}$ each 1/4. Einstein gets different total prior depending on how finely you describe GR.

**λ-Bayesianism:** The framework doesn't prescribe specific priors, so it doesn't resolve this directly. But it provides a diagnostic: compute whether the conclusions that change across partitions are *robust* (holding for all λ) or *confused* (λ-dependent).

If the ordering $H_1 \succ H_2$ is robust for Agent A, it remains robust when $H_2$ is split — because Theorem 1 (conceived hypotheses' relative order is λ-independent) extends: $H_1 \succ H_2$ iff $\ell_1 p_1 > \ell_2 p_2$, and splitting $H_2$ into $H_{2a}, H_{2b}$ preserves $\ell_1 p_1 > \ell_{2a} p_{2a}$ and $\ell_1 p_1 > \ell_{2b} p_{2b}$ individually (assuming the split preserves total likelihood-weighted mass).

**Verdict:** Partial resolution. λ-Bayesianism doesn't eliminate partition dependence in priors but ensures that robust conclusions survive repartitioning. Confused conclusions (inherently dependent on catch-all assumptions) are flagged as such.

### Test 4: The regularity-additivity trilemma

**Standard problem:** Can't have regularity + countable additivity in uncountable spaces.

**λ-Bayesianism:** The framework operates at the level of hypothesis spaces, which in practice are finite (finitely many conceived hypotheses + one catch-all). The uncountable-space problems arise inside the catch-all, but since we don't assign a measure *within* the catch-all, we don't face the trilemma directly.

The catch-all absorbs the regularity problem: instead of assigning probability 0 to each of infinitely many unconceived alternatives (violating regularity), we assign positive mass to their union (the catch-all) and decline to decompose it.

**Verdict:** Dissolves the trilemma by refusing to assign individual probabilities to unconceived alternatives. The catch-all serves as a "regularity reservoir" — its positive mass ensures no possible hypothesis gets probability 0, while avoiding the need to distribute over uncountable alternatives.

### Test 5: Grue

**Setup:** All observed emeralds are green ($E$). $H_G$ = all emeralds are green. $H_R$ = all emeralds are grue (green if observed before time $T$, blue otherwise). Both entail $E$, so $\ell_G = \ell_R = 1$.

**Standard Bayesianism:** $P(H_G|E) > P(H_R|E)$ iff $P(H_G) > P(H_R)$. The whole debate reduces to priors.

**λ-Bayesianism:** Same reduction, but with an additional observation. Since $\ell_G = \ell_R = 1$, both conceived hypotheses gain equally from $E$ relative to the catch-all. Their ordering is robustly determined by priors regardless of λ.

So λ-Bayesianism says: "Grue isn't a catch-all problem. It's a prior problem. Our framework can't help with it, and correctly identifies it as outside its scope."

**Verdict:** Honest non-resolution. The framework correctly diagnoses grue as a prior problem, not a catch-all problem, and doesn't pretend to solve it.

---

## 7. Properties of the Framework: Summary

### What λ-Bayesianism provides

1. **A total order on conceived hypotheses** (Theorem 1) — the catch-all's indeterminacy doesn't infect comparative evaluation of conceived theories

2. **A partial order between conceived hypotheses and the catch-all** (Theorems 2-3) — with "confused" as a genuine third category, not a deficiency

3. **A robustness criterion** — conclusions that hold across all λ-values are catch-all-proof; those that don't are flagged as catch-all-sensitive

4. **Permanent uncertainty preservation** — the catch-all's mass never reaches 0 unless explicitly expanded away, preventing false certainty

5. **Clean separation of evidence updates and hypothesis expansion** — λ-parameters for the first, μ-parameters for the second, neither conflated

### What it doesn't provide

1. **Unique posteriors** — outputs are intervals or partial orders, not point estimates
2. **A solution to the prior problem for conceived hypotheses** — priors over $H_1, \ldots, H_n$ are still required and still unjustified
3. **Guidance on when to expand** — no rule for when new hypotheses should be conceived
4. **Convergence guarantees** — without fixed λ, there's no analogue of Doob's theorem
5. **Game-theoretic algebra** — the partial order mirrors CGT's structure, but a full game-valued probability calculus remains unbuilt

### The key trade-off

Standard Bayesianism produces precise answers from unjustified inputs. λ-Bayesianism produces imprecise answers that are honest about what is and isn't determined by the evidence. The *width* of the interval posterior measures exactly how much your conclusions depend on assumptions about unconceived alternatives.

---

## 8. Relation to Existing Frameworks

### Imprecise probability (Walley 1991)

λ-Bayesianism can be viewed as a *specific structured instance* of imprecise probability where:

- The imprecision has a known source (the catch-all)
- The imprecision has a known dimensionality (one λ per evidence step)
- The imprecision has a known structure (the functions $p_i'(\lambda)$ are rational functions of λ)

Standard imprecise probability allows arbitrary sets of probability functions. λ-Bayesianism constrains the set to a one-parameter family (per evidence step), which is far more tractable.

### Dempster-Shafer theory

DS theory distinguishes belief (lower probability) from plausibility (upper probability), with the gap representing ignorance. λ-Bayesianism's interval posteriors provide exactly this: the lower bound is the belief function, the upper bound is the plausibility function, and the gap is precisely the catch-all's influence.

Unlike DS theory, the source and magnitude of the gap is fully characterized.

### Robust Bayesianism (Berger 1984)

Robust Bayesianism studies how posterior inferences vary over a class of priors. λ-Bayesianism is a specific form of this where the class of "priors" is generated by varying the catch-all's likelihood rather than the priors themselves.

---

## 9. Open Problems and Directions

### Can the λ-parameters be constrained?

After $k$ evidence steps, we have $k$ free parameters. But they're not truly independent — they all represent the same catch-all, and its predictions about $E_1, \ldots, E_k$ are correlated through its (unknown) internal structure.

**Conjecture:** If you model the catch-all as an unknown distribution over theories, each generating correlated predictions, then the $k$-dimensional λ-space collapses to a lower-dimensional manifold. The dimensionality of the manifold depends on the "complexity" of the catch-all's internal structure.

This connects to the model class / Kolmogorov complexity approach: a "simple" catch-all (containing only simple theories) generates lower-dimensional correlation structure than a "complex" one.

### Can game-valued credences be made to work?

The key missing piece: a multiplication operation on game values that corresponds to Bayesian updating ($\text{posterior} \propto \text{likelihood} \times \text{prior}$).

CGT has a well-defined multiplication for surreal numbers, but it doesn't extend naturally to all games (fuzzy games don't multiply cleanly). A possible approach: define a restricted class of "probability games" that are closed under a Bayes-like update operation, and show this class includes the natural representations of catch-all credences.

### Decision-theoretic integration

The partial order means some decisions are not determined — when the expected utilities under $H_i$ and $H_c$ are "confused," no single action is uniquely rational. This connects to existing work on decision-making under ambiguity (Ellsberg paradox, maximin, maximax, Hurwicz). The λ-framework provides precise characterization of *which* decisions are ambiguity-affected and which are robust.

### Hierarchy of catch-alls

When a new hypothesis $H_{n+1}$ is shaved off the catch-all, the remaining catch-all $H_c'$ is different from the original $H_c$ — it's "everything unconceived *except* $H_{n+1}$." In principle, one could maintain a *tree* of catch-all decompositions, tracking which hypotheses were shaved off when. The μ-parameters at each expansion step create a tree-structured family of credence states. This is reminiscent of CGT's recursive game tree structure, where each game position branches into Left and Right options.
