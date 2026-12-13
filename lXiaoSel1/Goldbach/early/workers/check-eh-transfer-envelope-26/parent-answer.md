## Decision abstract

**Literal verdict:** author25 is not PASS as written. Its last factorization of \((r-1)/(r(r-2))\) is false, so the \(r\ge1002\) check does not establish its \(\eta\)-bound; it also calls \(1/(\theta-\beta)\) a minimum reciprocal. Both defects are repairable. **Corrected verdict:** under exactly Review23’s L and E, the local sieve proof remains valid for \(a=139386/100000\), with \(\delta=10^{-8}\), and gives \(D_{1,a}(N)>10^{-6}H_N\) eventually. I rechecked all band inequalities, deleted-prime factors, multiplicity, exceptions, and aggregate errors; the new work is the corrected factor threshold, variable-denominator partial summation, rational terminal certificate, and boundary/recycling analysis. The proof inherits L, E, and Review23’s accepted Selberg/error package; none is proved here. No explicit \(N_0\), unconditional Goldbach, GRH-only, Li–Liu lower-count, or Lean claim follows. The boundary excludes only this row-majorant mechanism, not other methods.

## Corrected conditional theorem

Under the hypotheses **L** and **E** stated in Review23, for every sufficiently large even \(N\),
\[
\boxed{
D_{1,\,139386/100000}(N)>
\frac1{1000000}H_N
}.
\]

Here
\[
H_N=\frac{C_NN}{\log^2N},\qquad
C_N=C_2\prod_{\substack{s\mid N\\s>2}}\frac{s-1}{s-2}.
\]

The proof uses no explicit numerical \(N_0\).

---

## 1. Parameters and band checks

Set
\[
\theta=\frac{999}{1000},\qquad
b=\frac{39386}{100000},\qquad
\delta=\frac1{100000000},\qquad
\beta=\frac27,
\]
and
\[
\alpha=\frac{(1-\delta)b}{1+b}
=\frac{656433326769}{2323100000000}.
\]
The target exponent is
\[
a=1+b=\frac{139386}{100000}.
\]

The exact rational checks are
\[
\frac38<b<\frac25,\qquad
0<\alpha<\beta<\theta,
\]
\[
3\beta=\frac67<\frac{999}{1000}=\theta,
\]
\[
6\alpha>\theta,
\qquad
\theta+\beta=\frac{8993}{7000}<2,
\]
and
\[
\alpha\left(1+\frac1b\right)=1-\delta.
\]

These are all the changed-band dependencies of the local proof:

- \(\alpha>0\) makes every row prime tend uniformly to infinity;
- \(3\beta<\theta\) ensures \(r\le R\);
- \(6\alpha>\theta\) ensures \(q>R\);
- \(\theta+\beta<2\) makes the omitted-small-\(q\) total \(o(H_N)\);
- \(\beta<\theta\) makes \(R\to\infty\) uniformly.

Thus no fixed old value of \(\alpha\) is being treated as an analytic theorem for the enlarged band.

---

## 2. Exact single-witness reduction

By L, the source set counted by \(D_{1,7/5}(N)\) has more than
\[
\frac{31}{500}H_N
\]
members. For every source prime \(p\) not counted at target exponent \(1+b\), choose once and for all one source witness
\[
N=p+rq,\qquad q\ \text{prime},\qquad
r=1\ \text{or prime},\qquad r\le q^{2/5}.
\]
The choice may be lexicographic. Distinct chosen pairs give distinct \(p=N-rq\), so no lost prime is charged more than once.

Because the chosen witness is not a target witness,
\[
q^b<r\le q^{2/5}. \tag{1}
\]

The exceptional cases are as follows.

### \(r=1\)

Then \(1\le q^b\), so the witness is already a target witness.

### \(q=2\)

The source inequality gives \(r\le2^{2/5}<2\), hence only \(r=1\), already excluded.

### \(r=q\)

For every prime \(r\ge2\),
\[
r>r^{2/5},
\]
so a diagonal witness cannot satisfy the source inequality.

### \(r=2\)

From \(2\le q^{2/5}\), one has \(q\ge7\). Since \(b>3/8\),
\[
7^b>7^{3/8}>2,
\]
because \(7^3=343>256=2^8\). Thus \(q^b<2\) is impossible.

### Rows dividing \(N\)

If \(r\mid N\), then \(r\mid p\), so \(p=r\). There is at most one such lost prime for each prime divisor \(r\) of \(N\). Their number is at most
\[
\omega(N)\le\frac{\log N}{\log2}=o(H_N).
\]
The prime \(p=2\) contributes at most one additional exception.

### Small products

If \(r\le N^\alpha\), then (1) gives \(q<r^{1/b}\), hence
\[
rq<r^{1+1/b}\le
N^{\alpha(1+1/b)}
=N^{1-\delta}.
\]
There are at most \(N^{1-\delta}\) distinct positive integer product values \(rq\), hence at most that many corresponding values \(p=N-rq\). Therefore these exceptions contribute
\[
O(N^{1-\delta})=o(H_N).
\]

### Upper endpoint

For every remaining witness,
\[
q\ge r^{5/2},
\]
so
\[
N=p+rq>rq\ge r^{7/2}.
\]
Consequently
\[
r<N^{2/7}=N^\beta.
\]

Thus, apart from \(o(H_N)\) exceptions, every chosen lost witness lies in
\[
N^\alpha<r<N^\beta,\qquad r\nmid N. \tag{2}
\]

---

## 3. Audit of the local Selberg row estimate

Fix
\[
A=40,\qquad B=B(40),\qquad
Q=\frac{N^\theta}{\log^BN}.
\]
For a row \(r\) in (2), put
\[
R=\left\lfloor\sqrt{\frac Qr}\right\rfloor.
\]

Since \(r<N^\beta\) and \(3\beta<\theta\),
\[
r^3<N^{3\beta}<\frac{N^\theta}{\log^BN}=Q
\]
eventually, and hence \(r\le R\).

Conversely, \(6\alpha>\theta\) gives
\[
r^6>Q
\]
eventually. Therefore
\[
q\ge r^{5/2}>\sqrt{Q/r}\ge R. \tag{3}
\]
Thus every remaining prime \(q\) survives the row sieve.

### Congruences and sieve densities

On the prime row \(p\equiv N\pmod r\),
\[
q=\frac{N-p}{r}
\]
is a positive integer. For an allowed squarefree \(k\),
\[
k\mid q
\iff p\equiv N\pmod{rk}.
\]
This remains correct when \(r\mid k\), in which case the modulus contains \(r^2\).

The sieve omits \(2\) and every odd prime dividing \(N\). Removing sieve primes only enlarges the survivor set, so it cannot cause an undercount. It also ensures
\[
(rk,N)=1,
\]
which is needed to apply E. If an omitted prime \(q\mid N\) happens to survive, that is harmless overcounting.

The base row mass is
\[
\frac{\operatorname{Li}(N)}{r-1}.
\]
For an ordinary allowed prime \(s\),
\[
g(s)=\frac1{s-1},\qquad h(s)=\frac{g(s)}{1-g(s)}=\frac1{s-2}.
\]
For the row prime itself,
\[
g(r)=\frac1r,\qquad h(r)=\frac1{r-1},
\]
because the corresponding modulus is \(r^2\).

### Selberg weights and multiplicity

In the normalization used by Review23,
\[
|w_d|
=
\prod_{s\mid d}(1+h(s))
\frac{J_d(R/d)}{J(R)}.
\]
Expanding the product gives
\[
\prod_{s\mid d}(1+h(s))
=
\sum_{a\mid d}h(a).
\]
The numerator is therefore a sum over pairs
\[
a\mid d,\qquad (m,d)=1,\qquad m\le R/d.
\]
The map
\[
(a,m)\longmapsto am
\]
is injective: \(a\) is recovered as the part of \(am\) supported on primes dividing \(d\). Since \((a,m)=1\), the associated term is \(h(am)\), and \(am\le R\). Thus it is a sub-sum of \(J(R)\), proving
\[
|w_d|\le1.
\]

When the quadratic form is grouped by
\[
k=[d,e],
\]
the number of ordered pairs with \([d,e]=k\) is
\[
\prod_{s^\nu\parallel k}(2\nu+1)=\tau_3(k).
\]
A modulus is \(m=rk\). If \(r\mid k\), this correctly includes the repeated factor \(r^2\). Hence the total multiplicity is at most
\[
\sum_{\substack{r\mid m\\r\ {\rm prime}}}\tau_3(m/r)
\le\tau_4(m).
\]

### Deleted divisors and the exact row factor

Let \(J_0(x)\) be the fixed odd-prime model in which every odd prime \(s\), including \(r\), has
\[
h_0(s)=\frac1{s-2}.
\]
Its Dirichlet series is
\[
D_0(z)=\prod_{s>2}\left(1+\frac{s^{-z}}{s-2}\right).
\]
After division by \(\zeta(1+z)\), the value at \(z=0\) is
\[
\frac12
\prod_{s>2}
\left(1+\frac1{s-2}\right)\left(1-\frac1s\right)
=
\frac12
\prod_{s>2}\left(1-\frac1{(s-1)^2}\right)^{-1}
=\frac1{2C_2}.
\]
The remaining coefficients have finite absolute logarithmic moment, giving
\[
J_0(R)=\frac{\log R}{2C_2}+O(1). \tag{4}
\]

For a prime \(s\), split a current \(J\)-sum as
\[
J=A_0+h(s)B_0,
\]
where \(A_0\) contains terms not divisible by \(s\), and
\[
0\le B_0\le A_0.
\]
Deleting \(s\) replaces \(J\) by \(A_0\), and
\[
\frac1{A_0}
=\frac{1+h(s)B_0/A_0}{J}
\le\frac{1+h(s)}{J}.
\]
Thus deleting an odd prime \(s\mid N\) increases \(1/J\) by at most
\[
1+\frac1{s-2}=\frac{s-1}{s-2}.
\]
The product over deleted odd divisors is exactly
\[
\prod_{\substack{s\mid N\\s>2}}\frac{s-1}{s-2}
=\frac{C_N}{C_2}.
\]

For the row prime, compare
\[
h_0(r)=\frac1{r-2},\qquad h_r(r)=\frac1{r-1}.
\]
Writing the two sums as \(A_0+h_0(r)B_0\) and \(A_0+h_r(r)B_0\), the ratio of reciprocals is at most
\[
\frac{1+h_0(r)}{1+h_r(r)}
=
\frac{(r-1)/(r-2)}{r/(r-1)}
=
\frac{(r-1)^2}{r(r-2)}.
\]
This comparison is finite and uniform in the prime factors of \(N\).

Combining the row base mass, (4), the deleted-prime product, and the special \(r\)-factor gives
\[
\frac{\operatorname{Li}(N)}{r-1}\frac1{J_{r,N}(R)}
\le
(4+\varepsilon)H_N
\frac{r-1}{r(r-2)(\theta-\log_Nr)}, \tag{5}
\]
for every fixed \(\varepsilon>0\), uniformly in the band, after enlarging the eventual threshold. Indeed,
\[
2\log R
=(\theta-\log_Nr)\log N-B\log\log N+O(1)
\]
uniformly.

### Aggregate distribution error

Let
\[
E_m=\max_{(v,m)=1}
\left|\pi(N;m,v)-\frac{\operatorname{Li}(N)}{\varphi(m)}\right|.
\]
E with \(A=40\) gives
\[
\sum_{m\le Q}E_m\ll\frac{N}{\log^{40}N}. \tag{6}
\]
Trivially,
\[
E_m\ll \frac{N\tau(m)}m. \tag{7}
\]
Also,
\[
\sum_{m\le Q}\frac{\tau_4(m)^2\tau(m)}m
\ll\log^{32}Q. \tag{8}
\]
Weighted Cauchy, (6), (7), and (8) give
\[
\begin{aligned}
\sum_{m\le Q}\tau_4(m)E_m
&\le
\left(\sum_{m\le Q}\frac{\tau_4(m)^2\tau(m)}m\right)^{1/2}
\left(\sum_{m\le Q}\frac{mE_m^2}{\tau(m)}\right)^{1/2}\\
&\ll
\log^{16}N
\left(N\sum_{m\le Q}E_m\right)^{1/2}
\ll\frac{N}{\log^4N}
=o(H_N).
\end{aligned}
\]

Every prime \(q>R\) survives. If one also completes the full row estimate by adding \(q\le R\), their total is at most
\[
\sum_{r\le N^\beta}R
\ll\sqrt{QN^\beta}
=N^{(\theta+\beta)/2}\log^{-B/2}N
=o(H_N),
\]
because \(\theta+\beta<2\).

This verifies the row package used below.

---

## 4. Correct reusable transfer lemma

The following statement is conditional on the row package just described; it is not asserted for arbitrary \(\theta\), source exponent, or base without that package.

### Transfer lemma

Suppose a source count has lower mass \(cH_N\), and, apart from \(o(H_N)\) exceptions, all lost witnesses can be charged to prime rows
\[
N^\alpha<r\le N^\beta
\]
for which (5) holds uniformly. Then for every fixed \(\kappa>0\), eventually
\[
\#\{\text{lost witnesses}\}
\le
\left(4I(\alpha,\beta;\theta)+\kappa\right)H_N,
\]
where
\[
I(\alpha,\beta;\theta)
=
\int_\alpha^\beta\frac{dt}{t(\theta-t)}
=
\frac1\theta
\log\left(
\frac{\beta(\theta-\alpha)}
{\alpha(\theta-\beta)}
\right). \tag{9}
\]

### Correct row-factor correction

The correct identity is
\[
\frac{r-1}{r(r-2)}
=
\frac1r+\frac1{r(r-2)}
=
\frac1r\left(1+\frac1{r-2}\right). \tag{10}
\]
The last relative correction is \(1/(r-2)\), not \(1/[r(r-2)]\).

Fix
\[
\eta=\frac1{10^9}.
\]
Once
\[
N^\alpha>1{,}000{,}000{,}003,
\]
every row prime satisfies
\[
\frac1{r-2}
<
\frac1{1{,}000{,}000{,}001}
<
\eta,
\]
and hence
\[
\frac{r-1}{r(r-2)}\le\frac{1+\eta}{r}. \tag{11}
\]
This only enlarges the eventual threshold. The candidate’s \(r\ge1002\) check is not used.

### Partial summation

Let
\[
A(x)=\sum_{p\le x}\frac1p.
\]
Mertens’ prime reciprocal theorem gives, uniformly for \(t\in[\alpha,\beta]\),
\[
A(N^t)
=
\log\log N+M_1+\log t+E_N(t),
\qquad
\sup_{t\in[\alpha,\beta]}|E_N(t)|=o(1).
\]
Therefore, with \(F(t)=1/(\theta-t)\),
\[
\begin{aligned}
S_N
&=
\sum_{N^\alpha<p\le N^\beta}
\frac1{p(\theta-\log_Np)}\\
&=
\int_{(\alpha,\beta]}F(t)\,dA(N^t)\\
&=
\int_\alpha^\beta\frac{dt}{t(\theta-t)}+o(1).
\end{aligned}
\]
The boundary contribution from the error is \(o(1)\), and
\[
\int_\alpha^\beta E_N(t)F'(t)\,dt=o(1)
\]
because \(F'\) is bounded on the fixed compact interval. Strict versus closed endpoints change the sum by \(O(N^{-\alpha})=o(1)\).

Combining this with (5) and (11) proves the lemma.

For clarity, on \([\alpha,\beta]\), the reciprocal factor
\[
\frac1{\theta-t}
\]
is increasing. Thus \(1/(\theta-\beta)\) is its **maximum**, not a minimum. The coarse upper bound is nevertheless
\[
I(\alpha,\beta;\theta)
<
\frac1{\theta-\beta}\log\frac{\beta}{\alpha}.
\]

---

## 5. Rational logarithm bound and final constant

For the selected parameters, define
\[
Z=
\frac{\beta(\theta-\alpha)}
{\alpha(\theta-\beta)},\qquad u=Z-1.
\]
Exact arithmetic gives \(0<u<1\). Since the terms \(u^k/k\) decrease,
\[
\log(1+u)
<
u-\frac{u^2}{2}+\frac{u^3}{3}.
\]
The Fraction certificate below proves
\[
u-\frac{u^2}{2}+\frac{u^3}{3}
<
\frac{30967}{2000000}.
\]
Hence
\[
I(\alpha,\beta;\theta)
<
\frac{30967}{1998000}. \tag{12}
\]
Consequently,
\[
4I<
\frac{30967}{499500}.
\]
Since
\[
\frac{31}{500}
=
\frac{30969}{499500},
\]
the exact main margin is
\[
\frac{31}{500}-\frac{30967}{499500}
=
\frac2{499500}. \tag{13}
\]

Choose the fixed parameters
\[
\varepsilon_{\rm row}
=\eta
=\frac1{10^9},
\qquad
\delta_M=\frac1{10^{10}},
\qquad
\rho=\frac1{10^8},
\qquad
\kappa=\frac1{10^6}.
\]
Here \(\delta_M\) is the eventual absolute tolerance in the Mertens partial-summation estimate. The certificate verifies
\[
(4+\varepsilon_{\rm row})(1+\eta)
\left(\frac{30967}{1998000}+\delta_M\right)
\le
4\frac{30967}{1998000}+\rho.
\]
All remaining reviewed \(o(H_N)\) errors can therefore be chosen to contribute less than
\[
\kappa-\rho>0.
\]
Taking the maximum of the finitely many eventual thresholds gives one fixed \(N_0\).

Finally,
\[
\frac2{499500}-\kappa>\frac1{1000000}.
\]
Thus, for every sufficiently large even \(N\),
\[
D_{1,139386/100000}(N)>
\frac1{1000000}H_N.
\]

---

## 6. Limiting threshold and recycling boundary

At the formal value \(\delta=0\),
\[
\alpha_0=\frac{b}{1+b}
\]
and
\[
Z_0(b)
=
\frac{\beta}{\theta-\beta}
\frac{\theta-(1-\theta)b}{b}
=
\frac{2000}{4993}
\left(\frac{999}{1000b}-\frac1{1000}\right).
\]
This is strictly decreasing in \(b\). The equation
\[
4I_0(b_*)=\frac{31}{500}
\]
is
\[
\log Z_0(b_*)=\frac{30969}{2000000},
\]
and therefore
\[
\boxed{
b_*=
\frac{1998}
{2+4993\exp(30969/2000000)}
}.
\]

For \(0<u<1\), the fourth alternating partial sum is a lower bound for \(\log(1+u)\), while the third is an upper bound. The certificate proves
\[
\boxed{
\frac{39385}{100000}
<
b_*
<
\frac{39386}{100000}
}.
\]
Thus \(b=39386/100000\) is the first five-decimal \(b\)-value strictly above the certified boundary. The chosen \(\delta=10^{-8}\) is one explicit positive rational realization; no decimal search is needed.

For every positive \(\delta\),
\[
\alpha_\delta=(1-\delta)\alpha_0<\alpha_0,
\]
so
\[
I(\alpha_\delta,\beta;\theta)>I_0(b).
\]
Hence:

- if \(b<b_*\), no positive \(\delta\) helps;
- if \(b>b_*\), a sufficiently small positive \(\delta\) works;
- at \(b=b_*\), every positive \(\delta\) fails;
- \(\delta=0\) itself is not admissible because the small-product exception becomes \(O(N)\), not \(o(N/\log^2N)\).

Thus \(b_*\) is the infimum of this particular row-majorant mechanism, not an attained endpoint.

### Why recycling does not bypass this integrated budget

In the ideal \(\delta=0\) geometry, transferring from source offset \(x\) to target offset \(y\) gives the band
\[
\left[\frac{y}{1+y},\frac{x}{1+x}\right].
\]
For a chain
\[
x_0>x_1>\cdots>x_m,
\]
the ideal losses telescope:
\[
\sum_{j=0}^{m-1}
4\int_{x_{j+1}/(1+x_{j+1})}^{x_j/(1+x_j)}
\frac{dt}{t(\theta-t)}
=
4\int_{x_m/(1+x_m)}^{x_0/(1+x_0)}
\frac{dt}{t(\theta-t)}.
\]
Positive \(\delta_j\) move the lower endpoints left, causing adjacent intervals to overlap. Their sum is therefore no smaller than the ideal telescoping integral. Recycling a positive residual lower count only splits the same integrated-loss budget; it does not create new mass.

This argument remains conditional on having the requisite row package at every intermediate exponent. It is not a no-go theorem for other sieve methods or for Goldbach.

---

## 7. Fraction-only certificate

The following is a finite rational certificate. It uses no floating-point operation. I do not claim an execution output here.

```python
from fractions import Fraction as F


def alternating_log_partial(u, n):
    """
    Exact first n terms of
        u - u^2/2 + u^3/3 - ...
    For 0 < u < 1, odd n is an upper bound and even n
    is a lower bound for log(1+u).
    """
    ans = F(0)
    for k in range(1, n + 1):
        ans += F((-1) ** (k + 1), k) * u ** k
    return ans


def main():
    # Inherited hypotheses/parameters.
    theta = F(999, 1000)
    c = F(31, 500)

    # Terminal five-decimal choice.
    b = F(39386, 100000)
    delta = F(1, 100000000)
    beta = F(2, 7)
    alpha = (1 - delta) * b / (1 + b)
    a = 1 + b

    # Fixed asymptotic-error parameters.
    eps_row = F(1, 10**9)
    eta = F(1, 10**9)
    delta_mertens = F(1, 10**10)
    rho = F(1, 10**8)
    kappa = F(1, 10**6)
    target_constant = F(1, 10**6)

    # Corrected relative-factor threshold:
    # 1/(r-2) < eta once r >= factor_floor.
    factor_floor = 1_000_000_003

    # Exact parameter checks.
    assert a == F(139386, 100000)
    assert alpha == F(656433326769, 2323100000000)
    assert 0 < delta < 1
    assert F(3, 8) < b < F(2, 5)
    assert 0 < alpha < beta < theta
    assert 3 * beta < theta
    assert 6 * alpha > theta
    assert theta + beta < 2

    # Small-product exponent identity.
    assert alpha * (1 + 1 / b) == 1 - delta

    # Corrected factor check; no floating-point division.
    assert F(1, factor_floor - 2) < eta

    # Exact variable-denominator integral.
    z = beta * (theta - alpha) / (alpha * (theta - beta))
    u = z - 1
    assert 0 < u < 1

    threshold_log = c * theta / 4
    assert threshold_log == F(30969, 2000000)

    # Odd truncation is a rigorous upper bound.
    log_upper = F(30967, 2000000)
    assert log_upper == threshold_log - F(1, 1000000)
    assert alternating_log_partial(u, 3) < log_upper

    integral_upper = log_upper / theta
    assert integral_upper == F(30967, 1998000)

    # Explicit row-factor and Mertens-error allowance.
    row_factor = (4 + eps_row) * (1 + eta)
    assert (
        row_factor * (integral_upper + delta_mertens)
        <= 4 * integral_upper + rho
    )

    other_error_budget = kappa - rho
    assert other_error_budget > 0

    # Exact final positive lower coefficient.
    raw_margin = c - 4 * integral_upper
    assert raw_margin == F(2, 499500)

    final_margin = raw_margin - kappa
    assert final_margin > target_constant

    # Limiting delta -> 0 boundary bracket.
    def z0(x):
        return (
            beta * (theta - (1 - theta) * x)
            / (x * (theta - beta))
        )

    b_low = F(39385, 100000)
    b_high = F(39386, 100000)
    u_low = z0(b_low) - 1
    u_high = z0(b_high) - 1
    assert 0 < u_low < 1
    assert 0 < u_high < 1

    # P4 is a lower bound; P3 is an upper bound.
    assert alternating_log_partial(u_low, 4) > threshold_log
    assert alternating_log_partial(u_high, 3) < threshold_log

    print("target a =", a)
    print("alpha =", alpha)
    print("log upper =", log_upper)
    print("integral upper =", integral_upper)
    print("raw margin =", raw_margin)
    print("final margin =", final_margin)
    print("target constant =", target_constant)
    print("delta-to-zero bracket = True")


if __name__ == "__main__":
    main()
```

---

## 8. Self-audit and scope

- The candidate’s finite Fraction execution does not validate its false prose identity. The literal candidate therefore remains defective.
- The corrected relative factor is \(1/(r-2)\). With \(\eta=10^{-9}\), the proof waits until \(r>1{,}000{,}000{,}003\), not \(r\ge1002\).
- On the band, \(1/(\theta-t)\) is increasing; \(1/(\theta-\beta)\) is its maximum. The candidate’s inequality was correct, but its “minimum reciprocal” description was not.
- All parameters are fixed before the final threshold. In particular, \(B=B(40)\), \(\varepsilon_{\rm row}\), \(\eta\), \(\delta_M\), \(\rho\), and \(\kappa\) do not vary with \(N\).
- The lower endpoint is used only for uniform growth of row primes and the \(q>R\) check. The upper endpoint is used for \(r\le R\) and the small-\(q\) total. All corresponding inequalities were checked explicitly.
- Deleting primes dividing \(N\) enlarges the sieve survivor set and makes every distribution modulus coprime to \(N\); it cannot cause undercounting.
- Repeated factors \(r^2\) in moduli are covered by the special density \(g(r)=1/r\) and the \(\tau_4\) multiplicity bound.
- \(r=1\), \(q=2\), \(r=q\), \(r=2\), \(r\mid N\), \(p=2\), and small products are all accounted for.
- The source is \(D_{1,7/5}\); the target is \(D_{1,1+b}\), with \(b=39386/100000\).
- The proof inherits L, E, and Review23’s accepted Selberg and aggregate-error analysis. It does not prove L or E.
- No explicit \(N_0\) is supplied.
- No unconditional Goldbach, GRH-only result, Li–Liu lower-count proof, or Lean formalization is claimed.
- The limiting boundary is only the boundary of the stated integrated row-majorant method. It does not rule out other arguments.
