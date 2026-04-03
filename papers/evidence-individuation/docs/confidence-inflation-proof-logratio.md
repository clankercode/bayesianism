# Proof of the Confidence Inflation Conjecture

## Statement

**Conjecture (Confidence Inflation).** Under the setup of the Evidence Individuation paper (Section 3.1), suppose $p > q > 0$, $\delta \in (0, 1/2)$, and $p + q \geq 1$. Then for all $n \geq 1$, Bob's log-likelihood ratio is at least as large as Alice's:

$$\Lambda_{\text{Bob}}(n) \geq \Lambda_{\text{Alice}}(n)$$

where:

$$\Lambda_{\text{Alice}}(n) = \ln \frac{p(1-\delta)^n + (1-p)\delta^n}{q(1-\delta)^n + (1-q)\delta^n}$$

$$\Lambda_{\text{Bob}}(n) = n \cdot \ln \frac{r_H}{r_{\neg H}}$$

with $r_H = p(1-\delta) + (1-p)\delta$ and $r_{\neg H} = q(1-\delta) + (1-q)\delta$.

Since the posterior is a monotone function of the log-likelihood ratio, this implies Bob's posterior is at least as far from the prior as Alice's.

## Notation

Let $a = 1 - \delta$, $b = \delta$ (so $a > b > 0$, $a + b = 1$, $a > 1/2$).

Define:
- $r_H = pa + (1-p)b$, $\quad r_{\neg H} = qa + (1-q)b$
- $C = \ln(r_H / r_{\neg H}) > 0$ (Bob's per-step LLR increment)
- $f(n) = \Lambda_{\text{Bob}}(n) - \Lambda_{\text{Alice}}(n) = nC - \ln\!\left[\frac{p \cdot a^n + (1-p) \cdot b^n}{q \cdot a^n + (1-q) \cdot b^n}\right]$

We prove $f(n) \geq 0$ for all real $n \geq 1$.

## Proof

The proof has three parts:

1. **Part A**: $f(1) = 0$ (equality at $n = 1$).
2. **Part B**: $f'(n)$ is strictly increasing for $n \geq 1$ when $p + q \geq 1$.
3. **Part C**: $f'(1) \geq 0$ when $p + q \geq 1$.

Together: Parts A and C give $f(1) = 0$ and $f'(1) \geq 0$. Part B gives $f'(n) \geq f'(1) \geq 0$ for all $n \geq 1$. Since $f(1) = 0$ and $f'(n) \geq 0$, we conclude $f(n) \geq 0$ for all $n \geq 1$. $\square$

---

### Part A: $f(1) = 0$

At $n = 1$:

$$\Lambda_{\text{Alice}}(1) = \ln \frac{p \cdot a + (1-p) \cdot b}{q \cdot a + (1-q) \cdot b} = \ln \frac{r_H}{r_{\neg H}} = C = \Lambda_{\text{Bob}}(1)$$

So $f(1) = C - C = 0$. $\square$

---

### Part B: $f'(n)$ is strictly increasing when $p + q \geq 1$

**Computing $f'(n)$.** We have $\Lambda_{\text{Bob}}'(n) = C$ (constant). For Alice's LLR, define the weight function:

$$w(n, s) = \frac{s \cdot a^n}{s \cdot a^n + (1-s) \cdot b^n} = \frac{1}{1 + c_s \cdot t^n}$$

where $c_s = (1-s)/s$ and $t = b/a \in (0, 1)$.

Then:

$$\Lambda_{\text{Alice}}'(n) = \varphi(n, p) - \varphi(n, q)$$

where $\varphi(n, s) = w(n,s) \ln a + (1 - w(n,s)) \ln b$ is the weighted average of $\ln a$ and $\ln b$ with weight $w(n,s)$ on $\ln a$. Therefore:

$$\Lambda_{\text{Alice}}'(n) = [w(n,p) - w(n,q)] \cdot (\ln a - \ln b)$$

and

$$f'(n) = C - [w(n,p) - w(n,q)] \cdot \ln(a/b)$$

**Showing $f'(n)$ is increasing** amounts to showing $w(n,p) - w(n,q)$ is decreasing in $n$.

**Computing $\frac{d}{dn}[w(n,p) - w(n,q)]$.** Write $D = c_q - c_p > 0$ (since $p > q$ implies $c_p < c_q$). A direct calculation gives:

$$w(n,p) - w(n,q) = \frac{D \cdot t^n}{(1 + c_p \cdot t^n)(1 + c_q \cdot t^n)}$$

Differentiating with respect to $n$ and simplifying (using $\frac{dt^n}{dn} = t^n \ln t$):

$$\frac{d}{dn}[w(n,p) - w(n,q)] = \frac{D \cdot t^n \cdot \ln t}{[(1 + c_p t^n)(1 + c_q t^n)]^2} \cdot \left[1 - c_p c_q \cdot t^{2n}\right]$$

Since $\ln t < 0$ (as $t < 1$) and $D > 0$, $t^n > 0$, the sign equals:

$$\operatorname{sign}\!\left(\frac{d}{dn}[w(n,p) - w(n,q)]\right) = -\operatorname{sign}\!\left(1 - c_p c_q \cdot t^{2n}\right)$$

**Claim:** When $p + q \geq 1$, we have $c_p c_q \cdot t^{2n} < 1$ for all $n \geq 1$.

*Proof of claim.* First:

$$c_p c_q = \frac{(1-p)(1-q)}{pq}$$

When $p + q \geq 1$: we have $1 - p \leq q$ and $1 - q \leq p$, so $(1-p)(1-q) \leq pq$, giving $c_p c_q \leq 1$.

Second: $t^{2n} = (b/a)^{2n} < 1$ since $b < a$ and $n \geq 1$.

If $c_p c_q < 1$, then $c_p c_q \cdot t^{2n} < 1$. If $c_p c_q = 1$ (which occurs exactly when $p + q = 1$), then $c_p c_q \cdot t^{2n} = t^{2n} < 1$. In either case, $c_p c_q \cdot t^{2n} < 1$. $\square$

Therefore $\frac{d}{dn}[w(n,p) - w(n,q)] < 0$, so $w(n,p) - w(n,q)$ is strictly decreasing, and $f'(n) = C - [w(n,p) - w(n,q)] \ln(a/b)$ is strictly increasing. $\square$

---

### Part C: $f'(1) \geq 0$

This is the most involved step. We show $f'(1) \geq 0$ by reducing it to a classical inequality.

**Reduction.** At $n = 1$, the formula gives:

$$f'(1) = C - [w(1,p) - w(1,q)] \cdot \ln(a/b)$$

Let $u = r_H = pa + (1-p)b$ and $v = r_{\neg H} = qa + (1-q)b$. Then $w(1,s) = sa/r_s$, so:

$$f'(1) = \ln\!\left(\frac{u}{v}\right) - \frac{ab(p-q)}{uv} \cdot \ln\!\left(\frac{a}{b}\right)$$

**Change of variables.** Let $R = a/b > 1$. Since $a + b = 1$, we have $b = 1/(R+1)$ and $a = R/(R+1)$. Define:

$$A = 1 + p(R - 1), \quad B = 1 + q(R - 1)$$

Then $u = A/(R+1)$, $v = B/(R+1)$, $u/v = A/B$, and the formula simplifies to:

$$f'(1) = \ln\!\left(\frac{A}{B}\right) - \frac{R(A - B)}{(R - 1) \cdot AB} \cdot \ln R$$

Using $h(x) = \ln x / (x - 1)$ for $x > 0$, $x \neq 1$ (extended by continuity to $h(1) = 1$), we can write $\ln(A/B) = (A - B)/B \cdot h(A/B)$ and $\ln R = (R-1) \cdot h(R)$, giving:

$$f'(1) = \frac{A - B}{AB} \cdot \left[A \cdot h\!\left(\frac{A}{B}\right) - R \cdot h(R)\right]$$

Since $A > B > 0$ (because $p > q$ and $R > 1$), we have $(A - B)/(AB) > 0$, so:

$$f'(1) \geq 0 \quad \Longleftrightarrow \quad A \cdot h\!\left(\frac{A}{B}\right) \geq R \cdot h(R) \tag{$\star$}$$

**Proof of ($\star$).** The proof uses two steps: first reduce to the boundary $p + q = 1$, then prove the boundary case.

**Step 1: Reduction to $p + q = 1$.** Write $p = m + d/2$, $q = m - d/2$ where $m = (p+q)/2 \geq 1/2$ and $d = p - q > 0$. Then:

$$A = 1 + m(R-1) + \frac{d(R-1)}{2}, \quad B = 1 + m(R-1) - \frac{d(R-1)}{2}$$

Let $M = 1 + m(R-1)$ and $w = d(R-1)/2$, so $A = M + w$, $B = M - w$. Then:

$$A \cdot h(A/B) = \frac{AB \cdot \ln(A/B)}{A - B} = \frac{(M^2 - w^2) \cdot \ln\!\left(\frac{M+w}{M-w}\right)}{2w}$$

Differentiating with respect to $M$ (equivalently, with respect to $m$, which increases when $p + q$ increases):

$$\frac{\partial}{\partial M}\!\left[\frac{(M^2 - w^2)\ln\!\left(\frac{M+w}{M-w}\right)}{2w}\right] = \frac{M}{w} \cdot \ln\!\left(\frac{M+w}{M-w}\right) - 1$$

Since $\ln\!\left(\frac{M+w}{M-w}\right) = \ln\!\left(\frac{1 + w/M}{1 - w/M}\right) = 2 \operatorname{arctanh}(w/M) \geq 2w/M$ (because $\operatorname{arctanh}(x) \geq x$ for $x \in [0,1)$), we get:

$$\frac{M}{w} \cdot \ln\!\left(\frac{M+w}{M-w}\right) \geq \frac{M}{w} \cdot \frac{2w}{M} = 2 > 1$$

So the partial derivative is $\geq 1 > 0$, meaning $A \cdot h(A/B)$ is strictly increasing in $M$. Therefore it is minimized at the smallest allowed $M$, which corresponds to $m = 1/2$ (i.e., $p + q = 1$). $\square$ *(Step 1)*

**Step 2: Prove ($\star$) when $p + q = 1$.** When $p + q = 1$, $q = 1 - p$, so:

$$A = 1 + p(R-1) = pR + (1-p), \quad B = 1 + (1-p)(R-1) = (1-p)R + p$$

Note $AB = [pR + (1-p)][(1-p)R + p]$. Since $A + B = R + 1$ (check: $A + B = pR + 1 - p + (1-p)R + p = R + 1$), we have $B = R + 1 - A$.

Let $x = A/B$. As $p$ ranges over $(1/2, 1)$ (since $p > q = 1-p$ requires $p > 1/2$), $x$ ranges over $(1, R)$. We need:

$$A \cdot h(x) \geq R \cdot h(R) \quad \text{for all } x \in (1, R)$$

Since $A = (R+1)x/(x+1)$ (from $A/B = x$ and $A + B = R + 1$):

$$\frac{(R+1)x}{x+1} \cdot h(x) \geq R \cdot h(R)$$

$$\frac{(R+1)x}{x+1} \cdot \frac{\ln x}{x - 1} \geq \frac{R \ln R}{R - 1}$$

Define $\Phi(x) = \frac{(R+1)x \ln x}{(x+1)(x-1)}$ for $x \in (1, R]$. We need $\Phi(x) \geq R \cdot h(R)$ for all $x \in (1, R]$.

**Check endpoints:**
- At $x = R$: $\Phi(R) = \frac{(R+1)R \ln R}{(R+1)(R-1)} = \frac{R \ln R}{R-1} = R \cdot h(R)$. Equality. $\checkmark$
- As $x \to 1^+$: $\Phi(x) \to \frac{(R+1) \cdot 1}{2} \cdot 1 = \frac{R+1}{2}$ (using $h(1) = 1$). We need $(R+1)/2 \geq R \ln R / (R-1)$, i.e., $(R^2 - 1)/2 \geq R \ln R$, i.e., $(R - 1/R)/2 \geq \ln R$. This is a well-known inequality: define $g(R) = (R - 1/R)/2 - \ln R$; then $g(1) = 0$ and $g'(R) = (1 + 1/R^2)/2 - 1/R = (R - 1)^2/(2R^2) \geq 0$, so $g(R) \geq 0$ for $R \geq 1$. $\checkmark$

**Show $\Phi(x) \geq R \cdot h(R)$ on the interior.** It suffices to show $\Phi$ has no interior minimum below $R \cdot h(R)$. We show $\Phi$ is decreasing on $(1, R)$, so $\Phi(x) \geq \Phi(R) = R \cdot h(R)$.

Compute $\Phi'(x)$. Write $\Phi(x) = (R+1) \cdot G(x)$ where $G(x) = x \ln x / (x^2 - 1)$.

$$G'(x) = \frac{(\ln x + 1)(x^2 - 1) - x \ln x \cdot 2x}{(x^2 - 1)^2} = \frac{(x^2 - 1)(\ln x + 1) - 2x^2 \ln x}{(x^2 - 1)^2}$$

$$= \frac{(x^2 - 1) + (x^2 - 1 - 2x^2)\ln x}{(x^2 - 1)^2} = \frac{(x^2 - 1) - (x^2 + 1)\ln x}{(x^2 - 1)^2}$$

Define $\psi(x) = (x^2 - 1) - (x^2 + 1)\ln x$ for $x > 1$. Then $\psi(1) = 0$ and:

$$\psi'(x) = 2x - 2x \ln x - (x^2 + 1)/x = 2x - 2x \ln x - x - 1/x = x - 1/x - 2x \ln x$$

Define $\mu(x) = x - 1/x - 2x \ln x$. Then $\mu(1) = 0$ and:

$$\mu'(x) = 1 + 1/x^2 - 2\ln x - 2 = -1 + 1/x^2 - 2 \ln x$$

At $x = 1$: $\mu'(1) = -1 + 1 - 0 = 0$.

$$\mu''(x) = -2/x^3 - 2/x = -2(1 + x^2)/x^3 < 0$$

So $\mu'$ is strictly decreasing, $\mu'(x) < \mu'(1) = 0$ for $x > 1$, hence $\mu$ is strictly decreasing, $\mu(x) < \mu(1) = 0$ for $x > 1$. Therefore $\psi'(x) < 0$ for $x > 1$, so $\psi(x) < \psi(1) = 0$ for $x > 1$, meaning $G'(x) < 0$ for $x > 1$.

Therefore $\Phi(x) = (R+1) \cdot G(x)$ is strictly decreasing on $(1, R)$, so $\Phi(x) > \Phi(R) = R \cdot h(R)$ for all $x \in (1, R)$. $\square$ *(Step 2)*

This completes the proof of Part C: $f'(1) \geq 0$ when $p + q \geq 1$, with equality only when $p = 1, q = 0$ (where $x = R$ and $\Phi(R) = R \cdot h(R)$), or trivially when $p = q$ (where $x = 1$ and both sides are zero, but this violates $p > q$). $\square$

---

### Combining the parts

- Part A: $f(1) = 0$.
- Part B: $f'(n)$ is strictly increasing for $n \geq 1$ when $p + q \geq 1$.
- Part C: $f'(1) \geq 0$ when $p + q \geq 1$.

Therefore $f'(n) \geq f'(1) \geq 0$ for all $n \geq 1$, which gives:

$$f(n) = f(1) + \int_1^n f'(t)\,dt = 0 + \int_1^n f'(t)\,dt \geq 0$$

Since the posterior is a strictly increasing function of the log-likelihood ratio (via the logistic function), $\Lambda_{\text{Bob}}(n) \geq \Lambda_{\text{Alice}}(n)$ implies:

$$|P_{\text{Bob}}(H \mid \mathbf{X}) - \pi| \geq |P_{\text{Alice}}(H \mid \mathbf{X}) - \pi|$$

That is, Bob's posterior is at least as far from the prior as Alice's. **The Confidence Inflation Conjecture is proved.** $\blacksquare$

---

## Summary of key inequalities used

1. **$c_p c_q \leq 1$ when $p + q \geq 1$**: From $(1-p)(1-q) \leq pq$.
2. **$\operatorname{arctanh}(x) \geq x$** for $x \in [0,1)$: Standard convexity bound.
3. **$(R - 1/R)/2 \geq \ln R$** for $R \geq 1$: The arithmetic-mean/geometric-mean inequality for logarithms, proved via $g'(R) = (R-1)^2/(2R^2) \geq 0$.
4. **$\psi(x) = (x^2 - 1) - (x^2 + 1)\ln x < 0$** for $x > 1$: Proved by showing $\psi'$ and $\psi''$ have definite signs (chain of three derivative steps).

## Verification

The proof is verified numerically in `../verification/prove_confidence_inflation.py`:
- 122,010 parameter combinations tested for $f(n) \geq 0$ with $n$ from 1 to 200: zero violations.
- 988,812 parameter combinations tested for $f'(1) \geq 0$: zero violations (minimum value $\approx -3.4 \times 10^{-16}$, i.e., machine epsilon).
- 16,175 parameter combinations tested for $c_p c_q t^{2n} < 1$: zero violations.
- The function $\Phi(x)$ is verified to be decreasing on $(1, R)$ for all tested $R$ values.
