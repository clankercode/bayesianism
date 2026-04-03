# Proof of the Confidence Inflation Conjecture

## Statement

**Confidence Inflation Conjecture.** Under the latent common-cause model with binary $H$, latent $Z \sim \mathrm{Bernoulli}(p)$ under $H$ and $Z \sim \mathrm{Bernoulli}(q)$ under $\lnot H$, observations $X_i = Z \oplus \mathrm{Bernoulli}(\delta)$ with $\delta \in (0, 0.5)$, and $p > q > 0$, suppose $p + q \geq 1$. Then for all $n \geq 1$ and all-positive observations $\mathbf{X} = \mathbf{1}$:

$$\mathrm{LR}_{\mathrm{Bob}}(n) \geq \mathrm{LR}_{\mathrm{Alice}}(n)$$

where

$$\mathrm{LR}_{\mathrm{Alice}}(n) = \frac{p(1-\delta)^n + (1-p)\delta^n}{q(1-\delta)^n + (1-q)\delta^n}, \qquad \mathrm{LR}_{\mathrm{Bob}}(n) = \left(\frac{r_H}{r_{\lnot H}}\right)^n$$

with $r_H = p(1-\delta) + (1-p)\delta$ and $r_{\lnot H} = q(1-\delta) + (1-q)\delta$.

Equivalently, Bob's posterior is at least as far from the prior as Alice's: $|P_{\mathrm{Bob}}(H \mid \mathbf{X}) - \pi| \geq |P_{\mathrm{Alice}}(H \mid \mathbf{X}) - \pi|$.

## Proof

### Step 1: Reformulation via Mobius transformations

Write $a = 1 - \delta$, $b = \delta$, $R = a/b = (1-\delta)/\delta > 1$.

**Alice's likelihood ratio**, after factoring $a^n$ from both numerator and denominator:

$$\mathrm{LR}_{\mathrm{Alice}}(n) = \frac{p \cdot a^n + (1-p) \cdot b^n}{q \cdot a^n + (1-q) \cdot b^n} = \frac{p + (1-p)(b/a)^n}{q + (1-q)(b/a)^n} = \frac{p + (1-p) R^{-n}}{q + (1-q) R^{-n}}$$

Equivalently, multiplying numerator and denominator by $R^n$:

$$\mathrm{LR}_{\mathrm{Alice}}(n) = \frac{p \cdot R^n + (1-p)}{q \cdot R^n + (1-q)}$$

**Bob's likelihood ratio**:

$$\mathrm{LR}_{\mathrm{Bob}}(n) = \left(\frac{pa + (1-p)b}{qa + (1-q)b}\right)^n = \left(\frac{pR + (1-p)}{qR + (1-q)}\right)^n$$

Define the Mobius transformation:

$$\Phi(T) = \frac{pT + (1-p)}{qT + (1-q)}, \qquad T > 0$$

Then:
- $\mathrm{LR}_{\mathrm{Alice}}(n) = \Phi(R^n)$
- $\mathrm{LR}_{\mathrm{Bob}}(n) = \Phi(R)^n$

**The conjecture becomes: $\Phi(R)^n \geq \Phi(R^n)$ for all $n \geq 1$.**

Note that $\Phi(1) = 1$, so at $n = 0$ both sides equal 1, and at $n = 1$ both sides equal $\Phi(R)$.

### Step 2: Reduction to concavity

Define:

$$\Psi(t) = \log \Phi(R^t) = \log(p R^t + 1 - p) - \log(q R^t + 1 - q)$$

for $t \geq 0$. Note $\Psi(0) = \log \Phi(1) = \log 1 = 0$.

The conjecture in terms of $\Psi$ is:

$$n \cdot \Psi(1) \geq \Psi(n)$$

Since $\Psi(0) = 0$, this is equivalent to:

$$\frac{\Psi(n)}{n} \leq \frac{\Psi(1)}{1} = \Psi(1)$$

That is, $\Psi(t)/t$ is non-increasing for $t \geq 0$. A standard sufficient condition: **if $\Psi$ is concave on $[0, \infty)$ with $\Psi(0) = 0$, then $\Psi(t)/t$ is non-increasing**.

*Proof of the standard fact:* For a concave function $f$ with $f(0) = 0$ and $0 < s \leq t$, write $s = (s/t) \cdot t + (1 - s/t) \cdot 0$. By concavity: $f(s) \geq (s/t) f(t) + (1 - s/t) f(0) = (s/t) f(t)$. Thus $f(s)/s \geq f(t)/t$.

### Step 3: Compute $\Psi''(t)$

Let $U = R^t \geq 1$ (since $R > 1$ and $t \geq 0$). Then $\frac{dU}{dt} = U \log R$.

$$\Psi(t) = \log(pU + 1 - p) - \log(qU + 1 - q)$$

First derivative:

$$\Psi'(t) = \frac{pU\log R}{pU + 1 - p} - \frac{qU\log R}{qU + 1 - q} = U \log R \left[\frac{p}{pU + 1 - p} - \frac{q}{qU + 1 - q}\right]$$

Second derivative (verified symbolically with SymPy):

$$\Psi''(t) = U (\log R)^2 \left[\frac{p(1-p)}{(pU + 1 - p)^2} - \frac{q(1-q)}{(qU + 1 - q)^2}\right]$$

*Derivation:* Write $\Psi'(t) = U \log R \cdot (F - G)$ where $F = p/(pU+1-p)$, $G = q/(qU+1-q)$. Then:

$$\Psi''(t) = U(\log R)^2 (F - G) + U^2(\log R)^2\left(\frac{dF}{dU} - \frac{dG}{dU}\right)$$

Using $\frac{dF}{dU} = \frac{-p^2}{(pU+1-p)^2}$ and similarly for $G$:

$$\Psi''(t) = U(\log R)^2 \left\{\frac{p}{pU+1-p} - \frac{Up^2}{(pU+1-p)^2} - \frac{q}{qU+1-q} + \frac{Uq^2}{(qU+1-q)^2}\right\}$$

$$= U(\log R)^2 \left\{\frac{p(1-p)}{(pU+1-p)^2} - \frac{q(1-q)}{(qU+1-q)^2}\right\}$$

where we used $\frac{p}{pU+1-p} - \frac{Up^2}{(pU+1-p)^2} = \frac{p[(pU+1-p) - Up]}{(pU+1-p)^2} = \frac{p(1-p)}{(pU+1-p)^2}$.

### Step 4: The key polynomial inequality

Since $U > 0$ and $(\log R)^2 > 0$, concavity $\Psi''(t) \leq 0$ reduces to:

$$\frac{p(1-p)}{(pU + 1 - p)^2} \leq \frac{q(1-q)}{(qU + 1 - q)^2} \qquad \text{for all } U \geq 1$$

Cross-multiplying (both denominators are positive):

$$p(1-p)(qU + 1 - q)^2 \leq q(1-q)(pU + 1 - p)^2 \qquad \text{for all } U \geq 1 \tag{$\star$}$$

**Expand both sides.** Denote the right side minus the left side as $D(U)$.

$$D(U) = q(1-q)(pU+1-p)^2 - p(1-p)(qU+1-q)^2$$

Expanding (confirmed by SymPy):

$$D(U) = (p - q)\left[pqU^2 - (1-p)(1-q)\right]$$

Equivalently (expanding $(1-p)(1-q) = 1 - p - q + pq$):

$$D(U) = (p - q)\left[pq(U^2 - 1) + (p + q - 1)\right]$$

### Step 5: Sign analysis

Since $p > q$, the factor $(p - q) > 0$. For $D(U) \geq 0$, we need:

$$pq(U^2 - 1) + (p + q - 1) \geq 0 \qquad \text{for all } U \geq 1$$

- **At $U = 1$:** The expression equals $0 + (p + q - 1) = p + q - 1 \geq 0$ by hypothesis.
- **For $U > 1$:** We have $U^2 - 1 > 0$ and $pq > 0$, so $pq(U^2 - 1) > 0$. Adding the non-negative term $p + q - 1 \geq 0$ gives a strictly positive sum.

Therefore $D(U) \geq 0$ for all $U \geq 1$, with equality only at $U = 1$ when $p + q = 1$.

### Step 6: Assembling the proof

1. $\Psi''(t) \leq 0$ for all $t \geq 0$ (by Steps 3--5, since $U = R^t \geq 1$). So $\Psi$ is concave on $[0, \infty)$.
2. $\Psi(0) = 0$ (verified directly).
3. By the concave function lemma (Step 2), $\Psi(t)/t$ is non-increasing.
4. For integer $n \geq 1$: $\Psi(n)/n \leq \Psi(1)/1 = \Psi(1)$, i.e., $\Psi(n) \leq n \cdot \Psi(1)$.
5. Exponentiating: $\Phi(R^n) \leq \Phi(R)^n$, i.e., $\mathrm{LR}_{\mathrm{Alice}}(n) \leq \mathrm{LR}_{\mathrm{Bob}}(n)$. $\square$

### Equality conditions

Equality holds if and only if $\Psi$ is linear, which requires $\Psi''(t) = 0$ for all $t \geq 0$. Since $\Psi''(t) = 0$ requires $D(R^t) = 0$, and $D(U) = 0$ only at $U = 1$ (unless $p + q = 1$ and $U = 1$), equality for all $n$ requires $R = 1$, i.e., $\delta = 0.5$. But $\delta \in (0, 0.5)$ by assumption, so $R > 1$, and for $n \geq 2$ the inequality is **strict**: $\mathrm{LR}_{\mathrm{Bob}}(n) > \mathrm{LR}_{\mathrm{Alice}}(n)$.

At $n = 1$, both agents compute the same marginal likelihood ratio, so equality holds trivially.

## Role of the condition $p + q \geq 1$

The condition $p + q \geq 1$ is necessary and sufficient for the polynomial inequality ($\star$) to hold at $U = 1$. The factored form $D(U) = (p-q)[pq(U^2 - 1) + (p+q-1)]$ shows exactly why:

- When $p + q > 1$: $D(U) > 0$ for all $U \geq 1$, giving strict concavity of $\Psi$ everywhere.
- When $p + q = 1$: $D(1) = 0$ and $D(U) > 0$ for $U > 1$. At $t = 0$ (i.e., $U = 1$) we have $\Psi''(0) = 0$, but $\Psi$ is still concave (weakly at $t = 0$, strictly for $t > 0$). The proof goes through.
- When $p + q < 1$: $D(1) = (p-q)(p+q-1) < 0$, so $\Psi''(0) > 0$ and $\Psi$ is locally convex near $t = 0$. The concavity argument fails, and indeed numerical counterexamples with $p + q < 1$ can sometimes violate the conjecture for specific $n$ and $\delta$.

The condition has a natural interpretation: $p + q \geq 1$ ensures that the latent cause is "more likely to be present than absent" when averaging across hypotheses, which holds whenever the observations are genuinely diagnostic.

## What about Jensen's inequality?

The initial Jensen's inequality approach (Approach 1 from the paper) observes that since $x \mapsto x^n$ is convex for $n \geq 2$:

- Alice's numerator $= \mathbb{E}_H[X^n] \geq (\mathbb{E}_H[X])^n =$ Bob's numerator (Jensen)
- Alice's denominator $= \mathbb{E}_{\lnot H}[X^n] \geq (\mathbb{E}_{\lnot H}[X])^n =$ Bob's denominator (Jensen)

Here $X$ is the random variable taking value $a = 1-\delta$ with probability $p$ (resp. $q$) and value $b = \delta$ with probability $1-p$ (resp. $1-q$).

This tells us that both Alice's numerator and denominator are at least as large as Bob's. But for the ratio comparison $\mathrm{LR}_{\mathrm{Alice}} \leq \mathrm{LR}_{\mathrm{Bob}}$, having both numerator and denominator inflated is **not sufficient** -- the ratio could go either way.

The successful proof route does not use Jensen directly. Instead, it:

1. Reformulates the ratio comparison as a concavity question about $\Psi(t) = \log \Phi(R^t)$.
2. Computes $\Psi''(t)$ explicitly.
3. Reduces the sign of $\Psi''(t)$ to a polynomial inequality in $U = R^t$.
4. Verifies the polynomial inequality using the condition $p + q \geq 1$.

The connection to Jensen is indirect: Jensen tells us the components are inflated; the Mobius-transform / concavity analysis tells us the ratio is deflated. The underlying mechanism is that the denominator (under $\lnot H$, which has lower signal probability $q$) is inflated *more* than the numerator (under $H$, with higher $p$). The polynomial inequality quantifies exactly why: the "excess inflation" in the denominator is controlled by $p(1-p)$ vs $q(1-q)$, and $p + q \geq 1$ ensures $p(1-p) \leq q(1-q)$ (since $x(1-x)$ is symmetric around $x = 0.5$, and $p + q \geq 1$ means $q \geq 1 - p$, placing $q$ at least as close to $0.5$ as $1-p$ is).

## Summary of the proof structure

| Step | Content | Key tool |
|------|---------|----------|
| 1 | Reformulate via $\Phi(T) = (pT+1-p)/(qT+1-q)$ | Algebra |
| 2 | Reduce to concavity of $\Psi(t) = \log\Phi(R^t)$ | Standard concave function lemma |
| 3 | Compute $\Psi''(t)$ | Calculus (verified by SymPy) |
| 4 | Reduce sign of $\Psi''$ to polynomial inequality $(\star)$ | Algebra |
| 5 | Verify $(\star)$ using $p + q \geq 1$ | Factoring (verified by SymPy) |

## Numerical verification

The proof has been verified numerically in several ways:

1. **Exhaustive sweep**: 31,250+ parameter configurations with $p + q \geq 1$, $\delta \in (0, 0.5)$, $n$ from 2 to 100: zero violations of $\mathrm{LR}_{\mathrm{Bob}} \geq \mathrm{LR}_{\mathrm{Alice}}$.
2. **Concavity of $\Psi$**: For all tested configurations, $\Psi''(t) \leq 0$ numerically for $t \in [0, 50]$.
3. **Monotonicity of $\Psi(n)/n$**: Verified non-increasing for $n = 1, \ldots, 200$ across all configurations.
4. **SymPy symbolic verification**: The second derivative formula and the polynomial factorisation have been confirmed symbolically.

See `confidence-inflation-proof-jensen.py` in this directory for the full verification code.

## Remark: Generalization to non-integer $n$

The proof establishes the result for all real $t \geq 0$, not just integers. In the continuous extension where $n$ is replaced by $t$, Bob's likelihood ratio $(r_H/r_{\lnot H})^t$ dominates Alice's likelihood ratio $\Phi(R^t)$ for all $t \geq 1$, with equality at $t = 1$.

---

*Date: 2026-04-03*
*Status: Complete proof. The Confidence Inflation Conjecture is now a theorem for the all-positive observation case under $p + q \geq 1$.*
