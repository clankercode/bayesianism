## 5. The Catch-All: Underdetermined or Uncomputable

This section sharpens the catch-all problem from our earlier result into a computational one. The companion catch-all paper showed that, once an open-world residual hypothesis $H_c$ is admitted, varying $P(E \mid H_c)$ within physically defensible bounds can move the posterior of a leading named theory from 22.4% to 59.3%. The evidence-individuation paper showed a parallel fragility on the evidence side: a misdescribed input can distort posteriors by more than 95 percentage points while every standard self-consistency check still passes. The present point is deeper. In open-world scientific inference, the catch-all likelihood is not merely unknown. The conclusion of this section is disjunctive: the open-world catch-all is either underdetermined by Bayesian norms alone, or, under the strongest natural attempt to make it determinate (universal completion over computable alternatives), uncomputable. Either horn is fatal to the claim that Bayesian epistemology can supply the required likelihood from its own resources.

The claim must be stated carefully. Not every residual probability term is uncomputable. If a statistician works inside a fixed model class and defines a residual event within that class, the relevant quantity may be perfectly ordinary. Our target is the *open-world* catch-all: the hypothesis that none of the currently conceived theories is correct, where the omitted alternatives are not merely unnamed members of a fixed algebra but genuinely unconceived possibilities. For that case, the Bayesian owes either a principled rule for determining $P(E \mid H_c)$ or an admission that the value is supplied from outside Bayesian norms. We argue that the strongest natural attempt to provide such a rule makes the catch-all uncomputable.

### 5.1 From Catch-All Collapse to the Computational Question

The epistemic problem is already familiar. Earman's complaint about theory choice under unconceived alternatives is precisely that the negation of a theory, treated as the residual possibility space, is too poorly understood to support well-informed probability assignments (Earman 1992, p. 57). Our earlier catch-all result made that qualitative point quantitative: if the named hypotheses have fixed priors and likelihoods while the catch-all likelihood $\lambda = P(E \mid H_c)$ varies, the posterior of the leading named theory can span a 37-percentage-point range. The effect is not washed out by merely adding more evidence; in the sequential case, agents who differ only in their catch-all assignments can diverge toward radically different posteriors.

That result establishes underdetermination. It does not yet establish uncomputability, and it is important not to slide from one diagnosis to the other. The raw open-world catch-all does not come with a uniquely specified function to compute. "None of my current theories is correct" does not, by itself, determine a predictive distribution over evidence. So the first question is not "is the catch-all computable?" but "what would have to be added to make it a determinate computable target?"

The natural Bayesian reply is to say: add more structure. Specify a space of possible alternatives, specify a weighting over them, and aggregate their predictions. Once that is done, the catch-all likelihood is no longer mysterious:

$$
P(E \mid H_c) = \sum_{h \in \mathcal{H}_c} w(h) P_h(E),
$$

where $\mathcal{H}_c$ is the set of alternatives covered by the catch-all, $w(h)$ is their weight inside the residual, and $P_h(E)$ is the evidential prediction made by alternative $h$.

This formula reveals the fork in the road. If $\mathcal{H}_c$ is finite and explicitly given, then the catch-all reduces to finite model averaging. If $\mathcal{H}_c$ is open-ended enough to represent unconceived alternatives, then the agent must evaluate the predictions of a potentially unbounded space of candidate theories. The first case yields intractability. The second yields uncomputability.

### 5.2 Finite Residuals: Hard, but Not Uncomputable

Begin with the easier case. Suppose the "catch-all" really means a residual over a fixed, finite family of explicitly represented alternatives:

$$
\mathcal{H}_c = \{R_1, \ldots, R_m\}.
$$

Then

$$
P(E \mid H_c) = \sum_{j=1}^m P(E \mid R_j) P(R_j \mid H_c).
$$

As a bare algebraic expression, this is trivial. If all $m$ likelihoods have already been computed and the weights are given, summing them is easy. So one must not overstate the claim. A toy finite residual is not uncomputable, and not even hard.

But this toy case is not the philosophically relevant one. In realistic finite model classes, each $P(E \mid R_j)$ is itself an inference problem. Exact probabilistic inference in expressive Bayesian networks is NP-hard (Cooper 1990), and the exact computation problem is #P-complete in the stronger sense established by Roth (1996). So a finite residual class does not rescue the general case. Once the alternatives are rich enough to model realistic scientific structure, evaluating the residual likelihood inherits the same intractability as exact Bayesian inference elsewhere in the paper. The correct moral is therefore conditional:

1. Finite residuals inside fixed model classes can be perfectly well-defined.
2. In the general expressive case, computing their exact likelihoods is still computationally intractable.
3. This is a hardness result, not an uncomputability result.

That distinction matters because an objector can rightly point out that ordinary Bayesian statistics often works with computable residual terms. We concede that. Our claim about *uncomputability* begins only when the residual is meant to stand for genuinely unconceived alternatives in an open world.

### 5.3 Open-World Completion and Rice's Theorem

To turn the open-world catch-all into a determinate function, the most natural move is to model candidate theories as programs or computable semimeasures over evidence strings. Let $\mathcal{N} = \{H_1, \ldots, H_n\}$ be the named hypotheses already under consideration, and let $\mathcal{C}$ be the class of computable alternatives representable in the agent's language. Then a completed open-world catch-all takes the form

$$
\Lambda(E; \mathcal{N}) = \sum_{p \in \mathcal{C} \setminus \mathcal{N}} w(p)\, P_p(E),
$$

for some effective weight function $w$.

This is the determinate function the debate-tree warning demanded. If the section is to speak of "uncomputability," it must be a claim about some such $\Lambda$, not about a vague gesture toward ignorance. Once the function is stated, the computational obstacle becomes visible. To compute $\Lambda$ exactly, one must determine, for each omitted alternative $p$, whether and how strongly it predicts the evidence $E$.

But the property

$$
\mathrm{Pred}_E(p) := [P_p(E) > 0]
$$

is a non-trivial semantic property of the function or semimeasure computed by $p$. Some programs predict $E$; some do not. The property is extensional: it depends on what the program computes, not on its surface syntax. By Rice's theorem, every non-trivial extensional property of partial computable functions is undecidable (Rice 1953; Sipser 2013, Thm. 5.22). Hence there is no general procedure that, given an arbitrary candidate program $p$, decides whether $p$ contributes positive evidential mass to the catch-all.

The halting-problem intuition is immediate. Fix an evidence string $e$. Given any Turing machine $M$, construct a program $q_M$ that simulates $M$ and outputs $e$ iff $M$ halts. Then:

$$
P_{q_M}(e) > 0 \quad \text{iff} \quad M \text{ halts}.
$$

So if an agent had a general decision procedure for whether a candidate omitted theory predicts $e$, the agent would thereby solve the halting problem. Rice's theorem tells us that this is not an accident of one coding trick. "Predicts $E$" is exactly the kind of non-trivial semantic property that cannot be decided in general.

This matters because the catch-all is an *aggregate over precisely such alternatives*. The point is not that every individual program must be checked in isolation before summing. The point is stronger: even the component-level question required by any exact completion rule is already undecidable. A procedure cannot recover the exact open-world catch-all by logical inspection of omitted hypotheses when the relevant semantic predicate is itself undecidable.

### 5.4 From Component Undecidability to Aggregate Uncomputability

Rice's theorem gives the right diagnosis for the parts. To establish uncomputability of the aggregate, however, one wants a direct result about the sum itself. Here the cleanest route is Solomonoff's universal prior. Solomonoff's proposal assigns prior weight to all computable hypotheses at once by summing over the programs of a universal Turing machine (Solomonoff 1964a, pp. 1-22; Solomonoff 1964b, pp. 224-254). In modern notation, this yields a universal semimeasure $M(x)$ that serves as a canonical open-world Bayesian completion: every computable alternative is already in the prior, weighted by description length.

For present purposes, the important fact is not the convergence theorem but the computability status of the mixture itself. Hutter states the result succinctly: Solomonoff's $M$ is enumerable but "not finitely computable" (Hutter 2003, p. 298). That is the exact profile one should expect from the catch-all. The universal mixture is well-defined. It can be approximated from below. But no Turing-computable procedure returns its exact value on all inputs.

This is the open-world catch-all in its most charitable and mathematically complete form. If one says that the residual over unconceived alternatives should be handled by a universal algorithmic prior, then the catch-all becomes determinate at the price of uncomputability. If one refuses that move and keeps the residual open-ended without a universal weighting rule, then the value remains underdetermined. Either way, the hoped-for self-sufficient Bayesian completion fails.

The dialectical importance of Solomonoff's construction is that it blocks an easy escape route. A Bayesian might say: "The catch-all is only a philosophical embarrassment because you have not completed the hypothesis space. In principle we can include *all* computable alternatives." The reply is: yes, and when you do, the completion is uncomputable. The very move that makes the function determinate also makes it unavailable to any bounded agent, and indeed unavailable to any ordinary algorithm whatsoever.

This also clarifies the relation to Section 4. The No-Escape Theorem showed that exact coherence and exact evidence-responsiveness are jointly intractable for tractable agents in unrestricted domains. Section 5 isolates a sharper failure at one particular point in the Bayesian machinery. The open-world denominator does not merely demand a hard computation. In its natural universal completion, it demands an uncomputable one.

#### Objection: Isn't the Catch-All Underdetermined Rather Than Uncomputable?

That objection is correct against an incautious formulation. The raw open-world catch-all is underdetermined. Bayesian norms by themselves do not specify the class $\mathcal{H}_c$, the weights $w$, or the predictive content of unconceived alternatives. If a subjective Bayesian simply stipulates $P(E \mid H_c)$, Rice's theorem is beside the point. Mere stipulation is not computation.

#### Response

The right conclusion is disjunctive, not monolithic.

1. At the level of ordinary open-world Bayesian epistemology, the catch-all is underdetermined unless extra structure is added from outside the formalism.
2. Under the strongest natural attempt to add that structure, by treating unconceived alternatives as an effectively generated space of computable hypotheses and aggregating their predictions, the resulting catch-all becomes uncomputable.

So the computational argument does not replace the catch-all collapse result. It deepens it. Our earlier paper established that the framework cannot internally fix the needed likelihood. This section adds that the most principled way of trying to fix it, by universal completion over computable alternatives, produces a quantity no bounded agent can compute exactly. The choice is not between an easy epistemic problem and a hard computational problem. It is between external stipulation and uncomputable idealization.

That is also why the present argument does not target all probabilistic reasoning. Closed-world probability calculations, finite Bayes nets, and residual terms inside explicitly specified model classes may be tractable, or at worst merely intractable. The argument instead targets Bayesianism as a *general epistemology of open-world theory choice*, where the framework needs a likelihood for what has not yet been conceived. In that setting, the catch-all is either not internally determined or not computable.

### 5.5 What This Section Establishes

The catch-all collapse argument already showed that open-world Bayesian posteriors can be dramatically sensitive to the value assigned to $P(E \mid H_c)$. This section explains why that sensitivity is not just a regrettable practical nuisance. The open-world catch-all sits exactly where Bayesianism tries to convert unconceived possibilities into a determinate denominator. In a fixed finite residual class, that denominator can be well-defined, but exact evaluation inherits the intractability of exact Bayesian inference. In the genuinely open-world case, the raw quantity is underdetermined unless further structure is imposed. And once that structure takes the natural form of a universal mixture over computable alternatives, the quantity becomes uncomputable.

The upshot is deliberately narrower than the title slogan of the paper. We are not claiming that every probability calculation is uncomputable, nor that every Bayesian model contains an occult halting problem. We are claiming something more specific and more damaging to Bayesian universality: when Bayesian epistemology is asked to do the open-world work that motivated the catch-all in the first place, it cannot supply the required likelihood from its own resources. Either the value is stipulated from outside the theory, or the ideal completion that would determine it is uncomputable. Section 6 will show that the evidence term is infected by a parallel difficulty. The catch-all, however, is where the computational failure of open-world Bayesianism is most explicit: the theory asks for a denominator that no bounded agent can, in general, recover.

### References

- Cooper, G. F. (1990). "The Computational Complexity of Probabilistic Inference Using Bayesian Belief Networks." *Artificial Intelligence*, 42(2-3), 393-405. DOI: https://doi.org/10.1016/0004-3702(90)90060-D
- Earman, John (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. Cambridge, MA: MIT Press.
- Hutter, M. (2003). "On the Existence and Convergence of Computable Universal Priors." In *Algorithmic Learning Theory* (ALT 2003), 298-312. Springer. URL: https://www.hutter1.net/ai/unipriors.htm
- Rice, H. G. (1953). "Classes of Recursively Enumerable Sets and Their Decision Problems." *Transactions of the American Mathematical Society*, 74(2), 358-366. DOI: https://doi.org/10.2307/1990888
- Roth, D. (1996). "On the Hardness of Approximate Reasoning." *Artificial Intelligence*, 82(1-2), 273-302. DOI: https://doi.org/10.1016/0004-3702(94)00092-1
- Sipser, M. (2013). *Introduction to the Theory of Computation* (3rd ed.). Cengage.
- Solomonoff, R. J. (1964a). "A Formal Theory of Inductive Inference. Part I." *Information and Control*, 7(1), 1-22. DOI: https://doi.org/10.1016/S0019-9958(64)90223-2
- Solomonoff, R. J. (1964b). "A Formal Theory of Inductive Inference. Part II." *Information and Control*, 7(2), 224-254. DOI: https://doi.org/10.1016/S0019-9958(64)90131-7
