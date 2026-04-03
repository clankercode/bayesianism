# Proof of the Confidence Inflation Conjecture

## Statement

**Conjecture (Confidence Inflation).** Under the binary latent-cause model of Section 3.1, suppose $p > q$, $\delta \in (0, 1/2)$, and $p + q \geq 1$. Then for all $n \geq 2$ and all-positive observations $\mathbf{X} = \mathbf{1}$, Bob's likelihood ratio exceeds Alice's:

$$\text{LR}_{\text{Bob}}(n) \geq \text{LR}_{\text{Alice}}(n)$$

Since both agents share the same prior, this implies Bob's posterior is at least as far from the prior as Alice's (confidence inflation).

## Setup and Notation

Set $a = 1 - \delta$ and $b = \delta$, so that $a > b > 0$ and $a + b = 1$. Define $r = a/b > 1$.

**Alice's likelihood ratio** (correct, marginalising over $Z$):
$$\text{LR}_A(n) = \frac{p \cdot a^n + (1-p) \cdot b^n}{q \cdot a^n + (1-q) \cdot b^n}$$

Dividing numerator and denominator by $b^n$ with $t = r^n$:
$$\text{LR}_A(n) = \frac{p \cdot t + (1-p)}{q \cdot t + (1-q)} = f(t) \quad \text{where } t = r^n$$

**Bob's likelihood ratio** (naive, independence-assuming):
$$\text{LR}_B(n) = \left(\frac{p \cdot a + (1-p) \cdot b}{q \cdot a + (1-q) \cdot b}\right)^n = \left(\frac{p \cdot r + (1-p)}{q \cdot r + (1-q)}\right)^n = [f(r)]^n$$

Here $f$ is the **Mobius transformation**:
$$f(t) = \frac{p \cdot t + (1-p)}{q \cdot t + (1-q)}$$

Note $f(1) = 1$ (when $t = 1$, both numerator and denominator equal 1).

## The Inequality to Prove

The conjecture reduces to:

$$\boxed{[f(r)]^n \geq f(r^n) \quad \text{for all } n \geq 1, \; r > 1, \; p > q > 0, \; p + q \geq 1}$$

(The case $n = 1$ is trivially an equality. The conjecture concerns $n \geq 2$.)

## Proof via Concavity of the Log-Mobius Function

### Step 1: Reparametrisation

Define $h : [0, \infty) \to [0, \infty)$ by
$$h(s) = \log f(e^s) = \log \frac{p \cdot e^s + (1-p)}{q \cdot e^s + (1-q)}$$

Setting $u = \log r > 0$, we have:
- $\text{LR}_A(n) = f(r^n) = f(e^{nu}) = e^{h(nu)}$
- $\text{LR}_B(n) = [f(r)]^n = [f(e^u)]^n = e^{n \cdot h(u)}$

So the inequality $[f(r)]^n \geq f(r^n)$ becomes:
$$n \cdot h(u) \geq h(nu) \quad \text{for all } n \geq 1, \; u > 0$$

### Step 2: Key properties of $h$

**Property (a): $h(0) = 0$.**

Since $f(1) = 1$, we have $h(0) = \log f(e^0) = \log f(1) = \log 1 = 0$. $\checkmark$

**Property (b): $h(s) > 0$ for $s > 0$.**

For $t > 1$ and $p > q$: $f(t) = (pt + 1-p)/(qt + 1-q) > 1$ because $pt + 1-p > qt + 1-q \iff (p-q)t > (p-q) \iff t > 1$. $\checkmark$

**Property (c): $h$ is concave on $[0, \infty)$ when $p + q \geq 1$.**

This is the heart of the proof. We compute $h''(s)$ and show it is non-positive.

### Step 3: Computing $h''(s)$

Write $t = e^s$, and let $A(t) = qt + 1-q$, $B(t) = pt + 1-p$, so $f(t) = B/A$.

**First derivative.** Since $h(s) = \log f(e^s) = \log B(t) - \log A(t)$, the chain rule gives:
$$h'(s) = \frac{d}{ds}\log B - \frac{d}{ds}\log A = \frac{B'(t) \cdot t}{B(t)} - \frac{A'(t) \cdot t}{A(t)} = \frac{pt}{pt + 1-p} - \frac{qt}{qt + 1-q}$$

This can be rewritten as:
$$h'(s) = \frac{(p-q) \cdot t}{(qt + 1-q)(pt + 1-p)}$$

Since $p > q$ and $t > 0$, we have $h'(s) > 0$ for all $s > 0$ (confirming $h$ is strictly increasing).

**Second derivative.** Differentiating $h'(s)$ with respect to $s$ (using $dt/ds = t$):

Let $N(t) = (p-q) \cdot t$ and $D(t) = (qt + 1-q)(pt + 1-p)$. Then $h'(s) = N/D$ and:

$$h''(s) = \frac{d}{ds}\left(\frac{N}{D}\right) = \frac{N'_s \cdot D - N \cdot D'_s}{D^2}$$

where $N'_s = (p-q) \cdot t$ and $D'_s = qt \cdot (pt + 1-p) + pt \cdot (qt + 1-q)$.

Expanding the numerator of $h''(s) \cdot D^2$:

$$N'_s \cdot D - N \cdot D'_s = (p-q)t \cdot \bigl[(qt + 1-q)(pt + 1-p) - t(q(pt + 1-p) + p(qt + 1-q))\bigr]$$

Expanding the bracket:

$$(qt + 1-q)(pt + 1-p) = pqt^2 + (p + q - 2pq)t + (1-p)(1-q)$$

$$t[q(pt + 1-p) + p(qt + 1-q)] = t[2pqt + (q - pq) + (p - pq)] = 2pqt^2 + (p + q - 2pq)t$$

Subtracting:

$$(1-p)(1-q) - pqt^2$$

Therefore:

$$\boxed{h''(s) = \frac{(p-q) \cdot t \cdot [(1-p)(1-q) - pq \cdot t^2]}{[(qt + 1-q)(pt + 1-p)]^2}}$$

### Step 4: Sign analysis of $h''(s)$

The denominator is always positive. The factor $(p-q) \cdot t$ is always positive (since $p > q$ and $t > 0$). So the sign of $h''(s)$ is determined by:

$$(1-p)(1-q) - pq \cdot t^2$$

This expression is non-positive if and only if:

$$t^2 \geq \frac{(1-p)(1-q)}{pq}$$

At $s = 0$ (i.e., $t = 1$), the expression equals:

$$(1-p)(1-q) - pq = 1 - p - q + pq - pq = 1 - p - q$$

**When $p + q \geq 1$:** this is $\leq 0$ at $t = 1$.

Since $(1-p)(1-q) - pq \cdot t^2$ is strictly *decreasing* in $t$ for $t > 0$, if it is non-positive at $t = 1$, it is strictly negative for all $t > 1$ (and hence for all $s > 0$).

**Conclusion:** When $p + q \geq 1$, we have $h''(s) \leq 0$ for all $s \geq 0$, with equality only at $s = 0$ when $p + q = 1$ exactly. **$h$ is concave on $[0, \infty)$.** $\square$

### Step 5: From concavity to the inequality

We need: $n \cdot h(u) \geq h(nu)$ for all $n \geq 1$ and $u > 0$.

This is a well-known consequence of concavity through the origin. We give the short proof for completeness.

**Lemma.** *If $h : [0, \infty) \to \mathbb{R}$ is concave and $h(0) = 0$, then $h(s)/s$ is non-increasing on $(0, \infty)$.*

*Proof of Lemma.* Take $0 < s_1 < s_2$. Since $h$ is concave, for any $\lambda \in (0,1)$:
$$h(\lambda s_2 + (1-\lambda) \cdot 0) \geq \lambda \cdot h(s_2) + (1-\lambda) \cdot h(0) = \lambda \cdot h(s_2)$$

Setting $\lambda = s_1/s_2 \in (0,1)$:
$$h(s_1) \geq \frac{s_1}{s_2} \cdot h(s_2)$$

Dividing by $s_1 > 0$:
$$\frac{h(s_1)}{s_1} \geq \frac{h(s_2)}{s_2} \qquad \square$$

**Applying the Lemma.** For $n \geq 1$ and $u > 0$, set $s_1 = u$ and $s_2 = nu$ (so $s_2 \geq s_1$). The lemma gives:

$$\frac{h(u)}{u} \geq \frac{h(nu)}{nu}$$

Multiplying both sides by $nu > 0$:

$$n \cdot h(u) \geq h(nu) \qquad \square$$

### Step 6: Assembling the proof

Under the hypotheses ($p > q > 0$, $p + q \geq 1$, $\delta \in (0, 1/2)$):

1. $h(0) = 0$ (Step 2, Property (a)).
2. $h$ is concave on $[0, \infty)$ (Steps 3--4).
3. Therefore $n \cdot h(u) \geq h(nu)$ for all $n \geq 1$, $u > 0$ (Step 5).
4. Exponentiating: $[f(r)]^n = e^{n \cdot h(u)} \geq e^{h(nu)} = f(r^n)$.
5. That is: $\text{LR}_B(n) \geq \text{LR}_A(n)$ for all $n \geq 1$.

Since both agents share the same prior $\pi$, it remains to show that a higher likelihood ratio implies a posterior farther from the prior. The posterior given prior $\pi$ and likelihood ratio $\Lambda$ is:

$$P(H \mid \mathbf{X}) = \frac{\pi \Lambda}{\pi \Lambda + (1-\pi)}$$

The distance from prior is:

$$d(\Lambda) = P(H \mid \mathbf{X}) - \pi = \frac{\pi(1-\pi)(\Lambda - 1)}{\pi \Lambda + (1-\pi)}$$

Since $f$ is strictly increasing and $f(1) = 1$, both $\text{LR}_A = f(r^n)$ and $\text{LR}_B = [f(r)]^n$ exceed 1 for $r > 1$, so both posteriors exceed $\pi$. Moreover:

$$d'(\Lambda) = \frac{\pi(1-\pi)}{(\pi \Lambda + 1-\pi)^2} > 0$$

so $d$ is strictly increasing in $\Lambda$. Therefore $\text{LR}_B \geq \text{LR}_A > 1$ implies $d(\text{LR}_B) \geq d(\text{LR}_A)$, i.e., Bob's posterior is at least as far from the prior as Alice's. **$\blacksquare$**

## Strictness

The inequality is strict for $n \geq 2$.

**When $p + q > 1$:** $h''(s) < 0$ for all $s \geq 0$, so $h$ is *strictly* concave. The lemma's inequality is strict for $s_1 < s_2$, so $n \cdot h(u) > h(nu)$ for $n \geq 2$.

**When $p + q = 1$:** $h''(0) = 0$ but $h''(s) < 0$ for $s > 0$. Thus $h$ is strictly concave on $(0, \infty)$ (though not at $s = 0$). Since $u > 0$ and $nu > u > 0$ for $n \geq 2$, the concavity of $h$ on the interval $[u, nu] \subset (0, \infty)$ is strict, and the inequality is again strict.

## Discussion of the condition $p + q \geq 1$

The condition $p + q \geq 1$ is equivalent to requiring that the critical point where $h''$ changes sign satisfies $t^* \leq 1$ (i.e., $s^* \leq 0$). Since we only need concavity for $s \geq 0$ (i.e., $t \geq 1$, corresponding to $r > 1$), the condition $p + q \geq 1$ is exactly the threshold ensuring $h$ is concave on the relevant domain.

When $p + q < 1$, there exists a region near $s = 0$ where $h''(s) > 0$ (the function is locally convex). In this regime, for $r$ close to 1 (i.e., $\delta$ close to $1/2$), the inequality *can* fail --- the Mobius transform is locally convex, and $f(r^n)$ can exceed $[f(r)]^n$. This is consistent with the paper's observation that "below $p + q = 1$, violations can occur for sufficiently large $\delta$."

The condition has a natural interpretation: $p + q \geq 1$ means $\mathbb{E}[Z \mid H] + \mathbb{E}[Z \mid \neg H] \geq 1$, i.e., the latent cause $Z$ is "on balance more likely present than absent" when averaged over both hypotheses. In diagnostic settings where observations are selected precisely because they are informative, this is the generic case.

## Monotonicity of the gap

As a corollary, the function $g(n) = n \cdot h(u) - h(nu)$ is non-decreasing in $n$ for $n \geq 1$.

**Proof.** $g'(n) = h(u) - u \cdot h'(nu)$. Since $h$ is concave with $h(0) = 0$:

1. Concavity implies $h'$ is non-increasing, so $h'(nu) \leq h'(u)$ for $n \geq 1$.
2. Concavity through the origin implies $h(u)/u \geq h'(u)$ (the secant from the origin has slope at least as large as the tangent).
3. Chaining: $h(u) \geq u \cdot h'(u) \geq u \cdot h'(nu)$.

Therefore $g'(n) \geq 0$ for all $n \geq 1$. $\square$

This means the confidence inflation gap $\text{LR}_B(n) / \text{LR}_A(n) = e^{g(n)}$ is non-decreasing in $n$. The more observations Bob accumulates, the *more* his confidence exceeds Alice's.

## Asymptotic behaviour

As $n \to \infty$:
- $h(nu) \to \log(p/q)$ (since $f(t) \to p/q$ as $t \to \infty$).
- $n \cdot h(u)$ grows linearly.
- So $g(n) \sim n \cdot h(u) - \log(p/q)$, confirming $O(n)$ growth of the log-ratio gap.

## Summary

| Step | Claim | Method |
|------|-------|--------|
| Reformulation | $[f(r)]^n \geq f(r^n)$ iff $n \cdot h(u) \geq h(nu)$ | Change of variables $t = e^s$ |
| $h(0) = 0$ | $f(1) = 1$ | Direct computation |
| $h$ concave | $h''(s) \leq 0$ when $p + q \geq 1$ | Exact formula for $h''$; sign analysis |
| Inequality | $n \cdot h(u) \geq h(nu)$ | Concavity through the origin lemma |
| Strictness | Strict for $n \geq 2$ | Strict concavity on $(0, \infty)$ |
| Gap monotonicity | $g'(n) \geq 0$ | Chain: $h(u)/u \geq h'(u) \geq h'(nu)$ |

## Symbolic Verification

The exact formula for $h''(s)$ was independently confirmed using SymPy symbolic algebra. SymPy computes:

$$h''(s) = \frac{-(p-q)(pq \cdot e^{2s} - pq + p + q - 1) \cdot e^s}{(pe^s - p + 1)^2(qe^s - q + 1)^2}$$

The inner factor $pq \cdot e^{2s} - pq + p + q - 1 = pq \cdot t^2 - (1-p)(1-q)$, matching our derivation (with opposite sign convention absorbed by the leading minus sign). At $s = 0$, SymPy gives $h''(0) = -(p-q)(p+q-1)$, confirming $h''(0) \leq 0$ iff $p + q \geq 1$.

## Numerical Verification

The proof structure has been verified computationally across 609,700 parameter configurations (see `verification/verify_confidence_inflation_proof.py`). All nine verification tests pass:

1. **Reformulation** -- $f(r^n) = \text{LR}_A$ and $[f(r)]^n = \text{LR}_B$ confirmed.
2. **Concavity** -- $h''(s) \leq 0$ for all $s \geq 0$ across 10 representative $(p,q)$ pairs with $p + q \geq 1$.
3. **$g(n) \geq 0$** -- Minimum of $g(n)$ is positive for $n \in [2, 200]$ across 8 configurations.
4. **$h(s)/s$ non-increasing** -- Verified on $s \in (0, 30]$ across 6 configurations.
5. **$h(0) = 0$** -- $f(1) = 1$ confirmed to machine precision.
6. **Exact $h''$ formula** -- Matches numerical differentiation to relative error $< 10^{-8}$.
7. **$g'(n) \geq 0$** -- Verified across 5 configurations; the chain $h(u)/u \geq h'(u) \geq h'(nu)$ confirmed.
8. **$n = 2$ base case** -- Direct algebraic verification across fine grid of $(p, q, r)$.
9. **Extensive sweep** -- 609,700 configurations with $p + q \geq 1$, $n$ up to 500: zero violations.
