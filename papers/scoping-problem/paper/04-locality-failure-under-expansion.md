## 4. Locality Failure Under Honest Expansion

This section develops the first formal payoff of the scoping problem. The guiding thought is intuitive: if later evidence primarily concerns a newly explicit neighboring domain, then previously local hypotheses should remain approximately stable. The toy model shows that this natural locality thought cannot be maintained in any strong form once model expansion is handled honestly.

### 4.1 Setup

Suppose the agent begins in a local medical space with three hypotheses:

- `M1`: one ordinary medical cause,
- `M2`: another ordinary medical cause,
- `C`: a local catch-all covering "some other medically framed cause."

After observing cough evidence `c`, the agent has posterior:

$$
P(M_1 \mid c) = p_1,\quad
P(M_2 \mid c) = p_2,\quad
P(C \mid c) = p_c
$$

with all three values positive and summing to one.

The agent later recognizes that part of the catch-all should be refined into a newly explicit neighboring-domain hypothesis:

- `E`: an environmental cause such as mold, shared toxin, or HVAC contamination,
- `R`: the residual remainder of the old catch-all.

So the refinement satisfies:

$$
P(E \mid c) = \alpha p_c,\qquad
P(R \mid c) = (1-\alpha)p_c
$$

for some $\alpha \in (0,1]$.

This captures honest expansion while preserving stability under pure refinement: simply refining the catch-all does not itself change the already-formed posteriors for `M1` and `M2`.

### 4.2 New-Domain Evidence

Now suppose the agent receives a new piece of evidence `h` that is strongly diagnostic for the newly explicit environmental hypothesis. For simplicity:

$$
P(h \mid E) = 1,\qquad
P(h \mid M_1) = P(h \mid M_2) = P(h \mid R) = \delta,
$$

where $\delta$ is small and positive.

Intuitively, `h` is something like:

- symptoms worsen only at home,
- multiple residents are affected,
- mold is directly discovered in the walls.

The crucial point is that `h` is not just more of the original medical evidence. It is evidence about the neighboring domain that has now been made explicit.

### 4.3 The Locality Lemma

Under this setup:

$$
P(M_i \mid c,h)
=
\frac{p_i \, \delta}{\alpha p_c + \delta(1-\alpha p_c)}
$$

for each old local hypothesis `M_i`. Hence, as $\delta \to 0$,

$$
P(M_i \mid c,h) \to 0
$$

and therefore

$$
\left|P(M_i \mid c,h) - P(M_i \mid c)\right| \to p_i.
$$

So no nontrivial strong locality bound can hold uniformly for the old local hypotheses once the refinement assigns positive mass to the newly explicit neighboring-domain hypothesis and the later evidence strongly favors it.

### 4.4 What The Lemma Does And Does Not Show

The lemma does not show that Bayesianism is incoherent. It shows something narrower and more useful.

If we require:

1. stability under pure refinement,
2. genuine expandability, so that the neighboring-domain hypothesis gets positive mass,
3. ordinary Bayesian updating in the refined space,

then any strong absolute locality principle fails. Later evidence about the newly explicit neighboring domain can drive the old local hypotheses arbitrarily close to zero.

So the old local posterior was not robust in the intuitive everyday sense. It was provisional on the neighboring domain remaining hidden inside the catch-all.

The algebra reported in this section was also checked numerically in [check_b_toy_model.py](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/checks/check_b_toy_model.py), which reproduces the collapse of old local mass as the new-domain evidence becomes more diagnostic.

### 4.5 The Surviving Escape

The cleanest Bayesian escape is ratio-locality. In the toy model, because the old local hypotheses receive the same likelihood for the new-domain evidence, their ratio is preserved even as their total mass collapses:

$$
\frac{P(M_1 \mid c,h)}{P(M_2 \mid c,h)}

=
\frac{p_1}{p_2}.
$$

This is a real survival result, and it matters because it marks the strongest sophisticated retreat currently visible in the model. But it is also much weaker than the locality intuition that motivated the problem. Ratio-locality preserves only comparative internal structure among the old local hypotheses. It does not preserve robust local confidence, substantial retained old-block mass, or anything like the idea that neighboring-domain evidence should leave the earlier local posterior largely intact.

#### Objection: Ratio-locality is the only locality Bayesians need

A defender may reply that the section targets the wrong notion of locality. What matters, on this reply, is preserving comparative judgment among the old local hypotheses. If $M_1$ remains twice as plausible as $M_2$ after the new-domain evidence, then the local structure has been preserved in the only sense Bayesian rationality requires.

#### Response

That reply identifies a genuine escape, but it changes the subject. The motivating locality thought was not merely that old hypotheses preserve their internal ranking. It was that evidence primarily about a newly explicit neighboring domain should not automatically drain almost all confidence from the old local block. Ratio-locality is therefore a real but weaker notion of locality. It saves comparative order inside the old block while conceding the failure of robust local confidence.

### 4.6 Philosophical Significance

Taken in isolation, the lemma might look like a technical fact about refinement. Its importance comes from the scoping problem. The agent had to decide that the environmental domain had become live. Bayesianism did not itself determine that widening. Once the widening was performed honestly, the localist picture many Bayesians rely on turned out not to be secure in any strong sense.

The moral is not that every observation globally erodes every belief. The moral is narrower: when open-world inquiry requires neighboring-domain expansion, strong locality can fail, and the surviving Bayesian notion of locality is substantially weaker than ordinary practice often suggests.
