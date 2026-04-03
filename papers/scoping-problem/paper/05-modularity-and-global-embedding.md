## 5. Modularity and Global Embedding

The second formal payoff concerns modular reasoning. In practice, inquiry is often partitioned into local models: one for medical causes, another for environmental causes, perhaps another for pharmacological mechanisms. This modular structure is attractive because it makes reasoning manageable. The question is whether apparently reasonable local posteriors determine a unique globally coherent epistemic state once cross-domain residual overlap is admitted.

### 5.1 A Minimal Overlap Model

Consider six mutually exclusive global states:

- `M1`, `M2`: ordinary medical causes,
- `H1`, `H2`: ordinary housing/environmental causes,
- `X`: a shared hidden cross-domain cause,
- `R`: a residual remainder.

Now form two local partitions.

The medical model uses:

- `M1`,
- `M2`,
- $C_M = H_1 \cup H_2 \cup X \cup R$.

The housing model uses:

- `H1`,
- `H2`,
- $C_H = M_1 \cup M_2 \cup X \cup R$.

Suppose the local posteriors are:

$$
P_M(M_1)=0.35,\quad P_M(M_2)=0.25,\quad P_M(C_M)=0.40,
$$

and

$$
P_H(H_1)=0.20,\quad P_H(H_2)=0.10,\quad P_H(C_H)=0.70.
$$

Each local posterior is perfectly coherent on its own.

### 5.2 Non-Unique Global Embedding

The global distribution must satisfy:

$$
H_1 + H_2 + X + R = 0.40
$$

and

$$
M_1 + M_2 + X + R = 0.70.
$$

Given the fixed local masses on `M1`, `M2`, `H1`, and `H2`, both equations reduce to:

$$
X + R = 0.10.
$$

So the local posteriors do not determine the values of `X` and `R` separately. There are infinitely many global embeddings consistent with the same local summaries.

For example:

- Embedding A: $X = 0.10$, $R = 0.00$
- Embedding B: $X = 0.02$, $R = 0.08$

Both reproduce exactly the same local posteriors, yet they differ materially in how much mass is assigned to the shared hidden cross-domain cause.

### 5.3 Why This Matters

Now suppose the agent receives new evidence `h` that is strongly diagnostic for the shared hidden mechanism `X`. Then the posterior of `X` differs sharply across the two embeddings, even though the pre-update local posteriors were identical. So the local modular summaries are not enough to determine a unique globally coherent update once overlapping hidden residual structure is admitted.

This is not a theorem that everything updates everything else. It is a narrower non-uniqueness result. Modular local posteriors can underdetermine the global state when the local catch-alls overlap through hidden cross-domain structure.

The numerical illustrations behind this toy result were checked in [check_d_overlapping_residual.py](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/checks/check_d_overlapping_residual.py).

### 5.4 The Obvious Reply

The immediate Bayesian reply is that uniqueness can be restored by adding more structure. That is correct. One can:

- deny overlap by fiat,
- specify the full global ontology from the start,
- add a completion rule such as an equal split or maximum-entropy allocation,
- introduce a coupling parameter,
- or gather new cross-domain evidence that constrains the overlap directly.

But this reply concedes the central point. The local modular posteriors themselves do not determine the unique global state. Uniqueness, if it is restored, comes from added ontological structure, completion principles, or new empirical constraints. In other words, the apparent sufficiency of modular local reasoning depends on hidden upstream decisions about how domains overlap.

#### Objection: There was always a single global model in the background

A natural Bayesian reply is that the section attacks an artifact of modular exposition. Strictly speaking, there is always one richer global model in the background; local models are only summaries, marginals, or practical approximations. If so, the failure of local summaries to determine a unique embedding is not a defect in Bayesianism. It is just a reminder not to confuse fragments with the whole.

#### Response

That reply is coherent, but it yields exactly the conclusion this section needs. If a unique global state exists only because a richer background model was already supplied, then modular local posteriors were never epistemically sufficient on their own. The section therefore does not show that Bayesian global modeling is impossible. It shows that modular sufficiency depends on prior coupling and overlap decisions not encoded in the local posteriors themselves.

### 5.5 Connection Back To Scoping

This is where the result joins the paper's main line. The reasoner must decide whether the medical and housing models are genuinely separate modules or whether they share hidden structure. That is a scoping/coupling judgment. Bayesianism does not by itself determine when that judgment should be made. Once the overlap is admitted, modular sufficiency disappears.

So the point of the section is not merely that local partitions can fail to glue uniquely. It is that open-world inquiry cannot assume that modular local posteriors compose cleanly unless a scoping decision has already been made about overlap, coupling, and shared residual structure.
