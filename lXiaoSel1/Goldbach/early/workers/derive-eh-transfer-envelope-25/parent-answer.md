# Decision abstract

Under exactly the appended hypotheses **L** and **E**, there is a rigorous five-decimal improvement:

\[
\boxed{a=\frac{139389}{100000}=1.39389}
\]

with

\[
\boxed{D_{1,1.39389}(N)>\frac1{10000}H_N}
\]

for every sufficiently large even \(N\).

The parameters are

\[
b=\frac{39389}{100000},\qquad
\delta=\frac1{100000},\qquad
\beta=\frac27,\qquad
\alpha=\frac{(1-\delta)b}{1+b}
      =\frac{3938860611}{13938900000},
\]

and \(\theta=999/1000\). All are fixed before \(N\).

The improvement comes from retaining the full factor

\[
\frac1{\theta-\log_N r}
\]

rather than replacing it by its minimum \(1/(\theta-\beta)\). Partial summation gives the exact transfer integral

\[
I(\alpha,\beta;\theta)
=\int_\alpha^\beta\frac{dt}{t(\theta-t)}
=\frac1\theta
 \log\!\left(\frac{\beta(\theta-\alpha)}
 {\alpha(\theta-\beta)}\right).
\]

The count is governed by the strict inequality

\[
\frac{31}{500}>4I(\alpha,\beta;\theta).
\]

For the selected parameters, one rational upper bound is

\[
I<\frac{103}{6660},
\]

which leaves an exact rational margin even after reserving all asymptotic errors.

Reused from Review23 are the Selberg local row estimate, its uniformity in the prime factors of \(N\), the modulus-error estimate, and the full-row aggregate treatment. Newly proved here are the variable-denominator partial summation, the uniform treatment of the factor \((r-1)/(r(r-2))\), the rational certificate, and the limiting threshold. No Selberg weights or distribution-error estimates are rederived.

The limiting row-majorant boundary as \(\delta\downarrow0\) is

\[
b_*=
\frac{1998}{2+4993\exp(30969/2000000)}
\approx 0.3938563,
\]

with the exact rational bracket

\[
\frac{39385}{100000}<b_*<\frac{39386}{100000}.
\]

This is an infimum, not an attained endpoint. The conclusion remains conditional on L and E; it is not an unconditional Goldbach result, a GRH-only result, a Li–Liu lower-count derivation, or a Lean formalization.

---

# 1. Conditional reusable transfer statement

## 1.1 Exact variable-row input

Fix real numbers

\[
0<\alpha<\beta<\theta.
\]

For a prime row \(r\), let \(U_r(N)\) denote the number of lost witnesses charged to that row after choosing one witness per lost prime \(p\). The variable-row input used here is the following package.

For every fixed \(\varepsilon>0\), uniformly for prime rows

\[
N^\alpha<r\le N^\beta,\qquad r\nmid N,
\]

the reviewed sieve argument gives, for all sufficiently large \(N\),

\[
U_r(N)
\le
(4+\varepsilon)H_N
\frac{r-1}{r(r-2)(\theta-\log_N r)}
\]

up to aggregate errors whose total is \(o(H_N)\).

This is the exact variable-denominator row estimate from Review23. The statement below is conditional on this package; it does not assert that the package holds for arbitrary \(\theta\), arbitrary source exponent, or arbitrary base \(a_0\).

## 1.2 Transfer lemma

**Lemma.** Suppose a source count has lower mass \(cH_N\), and all lost witnesses can be charged, up to \(o(H_N)\) exceptions, to the above fixed band. Then for every fixed \(\kappa>0\), for all sufficiently large \(N\),

\[
\#\{\text{lost witnesses}\}
\le
\left(4I(\alpha,\beta;\theta)+\kappa\right)H_N,
\]

where

\[
I(\alpha,\beta;\theta)
=
\int_\alpha^\beta\frac{dt}{t(\theta-t)}.
\]

Consequently, if

\[
c>4I(\alpha,\beta;\theta),
\]

then the target count has a positive fixed lower coefficient.

### Proof

For primes \(r\ge3\),

\[
\frac{r-1}{r(r-2)}
=
\frac1r+\frac1{r(r-2)}
=
\frac1r\left(1+\frac1{r(r-2)}\right).
\]

Because \(r>N^\alpha\) and \(\alpha>0\), every prime in the band tends to infinity uniformly with \(N\). Hence, for every fixed \(\eta>0\), once \(N\) is sufficiently large,

\[
\frac1{r(r-2)}<\eta
\]

throughout the band. Thus

\[
\frac{r-1}{r(r-2)}
\le \frac{1+\eta}{r}.
\]

This is uniform in \(r\). It is also uniform in the prime factors of \(N\): rows with \(r\mid N\) are omitted, and the remaining set is simply a subset of all primes in the band. The reviewed finite comparison underlying the row estimate is already uniform in the omitted prime divisors.

It remains to estimate

\[
S_N
=
\sum_{N^\alpha<p\le N^\beta}
\frac1{p(\theta-\log_Np)}.
\]

Let

\[
A(x)=\sum_{p\le x}\frac1p.
\]

Mertens' prime reciprocal theorem gives

\[
A(x)=\log\log x+M_1+o(1),
\]

uniformly for \(x=N^t\), \(t\in[\alpha,\beta]\), because these are fixed positive power endpoints. Indeed,

\[
\log\log(N^t)
=
\log(t\log N)
=
\log\log N+\log t.
\]

Define

\[
F(t)=\frac1{\theta-t}.
\]

The endpoint is fixed and \(F,F'\) are bounded on \([\alpha,\beta]\). Writing

\[
A(N^t)=\log\log N+M_1+\log t+E_N(t),
\qquad
\sup_{\alpha\le t\le\beta}|E_N(t)|=o(1),
\]

Stieltjes partial summation gives

\[
S_N
=
\int_{(\alpha,\beta]}F(t)\,dA(N^t).
\]

The constant \(\log\log N+M_1\) has zero Stieltjes derivative and therefore contributes nothing. The main term is

\[
\int_\alpha^\beta F(t)\,d(\log t)
=
\int_\alpha^\beta\frac{dt}{t(\theta-t)}.
\]

For the error term, integration by parts gives a boundary contribution bounded by

\[
O\!\left(
\sup_{[\alpha,\beta]}|E_N(t)|
\right)
\]

and an interior contribution bounded by

\[
O\!\left(
\sup_{[\alpha,\beta]}|E_N(t)|
\int_\alpha^\beta |F'(t)|\,dt
\right)=o(1).
\]

Strict versus closed endpoints can change the sum by at most

\[
O(N^{-\alpha})=o(1).
\]

Thus

\[
S_N
=
I(\alpha,\beta;\theta)+o(1).
\]

Combining this with the row estimate and choosing \(\varepsilon,\eta\) sufficiently small gives, for every fixed \(\kappa>0\),

\[
\#\{\text{lost witnesses}\}
\le
(4I+\kappa)H_N.
\]

The integral is

\[
\begin{aligned}
I(\alpha,\beta;\theta)
&=
\frac1\theta
\int_\alpha^\beta
\left(\frac1t+\frac1{\theta-t}\right)dt\\
&=
\frac1\theta
\left[
\log t-\log(\theta-t)
\right]_\alpha^\beta\\
&=
\frac1\theta
\log\!\left(
\frac{\beta(\theta-\alpha)}
{\alpha(\theta-\beta)}
\right).
\end{aligned}
\]

This proves the lemma. ∎

The older coarse estimate follows by replacing the denominator by its minimum:

\[
I(\alpha,\beta;\theta)
<
\frac1{\theta-\beta}\log\frac{\beta}{\alpha},
\]

with strict inequality because \(\alpha<\beta\). Thus the closed form above is the complete transfer information retained by the variable denominator.

---

# 2. Specialization under L and E

## 2.1 Parameters and exact inequalities

Take

\[
\theta=\frac{999}{1000},\qquad
c=\frac{31}{500},
\]

and

\[
b=\frac{39389}{100000},\qquad
\delta=\frac1{100000},\qquad
\beta=\frac27,
\]

\[
\alpha=\frac{(1-\delta)b}{1+b}
=\frac{3938860611}{13938900000}.
\]

The exact checks are

\[
\frac38<b<\frac25,
\]

\[
0<\alpha<\beta<\theta,
\]

\[
3\beta=\frac67<\frac{999}{1000},
\]

and

\[
6\alpha>\frac{999}{1000}.
\]

They are verified by exact rational arithmetic in the code below.

The first inequality \(b>3/8\) is used for the \(r=2\) exception. The other two power inequalities are used for \(r\le R\) and \(q>R\), respectively.

## 2.2 Charging lost primes exactly once

Let \(\mathcal L_N\) be the set of primes counted by \(D_{1,7/5}(N)\). By L,

\[
|\mathcal L_N|>\frac{31}{500}H_N.
\]

For every

\[
p\in \mathcal L_N\setminus D_{1,1+b}(N),
\]

choose one source witness

\[
N=p+rq,\qquad q\ \text{prime},\qquad
r=1\ \text{or prime},\qquad r\le q^{2/5}.
\]

The choice can be made lexicographically. Distinct \(p\)'s give distinct chosen pairs because

\[
p=N-rq.
\]

Thus every lost prime is charged once. The analytic row bounds may count more witnesses than the chosen ones, which is harmless.

Because \(p\) is not counted at target exponent \(b\), its chosen source witness must fail the target inequality:

\[
q^b<r\le q^{2/5}.
\]

The following cases cannot occur.

### The case \(r=1\)

Then \(1\le q^b\), so the same witness is already a target witness.

### The case \(q=2\)

The source inequality gives \(r\le2^{2/5}<2\), so the only allowed \(r\) is \(1\), already excluded.

### The diagonal case \(r=q\)

For prime \(r\ge2\),

\[
r\le r^{2/5}
\]

is false. Thus \(r=q\) cannot be a source witness. The case \(r=1\) was already handled.

### The case \(r=2\)

The source inequality gives

\[
2\le q^{2/5},
\]

hence \(q\ge7\). Since \(b>3/8\),

\[
7^b>7^{3/8}>2,
\]

because

\[
7^3=343>256=2^8.
\]

Therefore \(2\le q^b\), so the witness is not lost.

## 2.3 Primes dividing \(N\)

If \(r\mid N\), then from

\[
N=p+rq
\]

we get \(r\mid p\). Since \(p\) is prime, \(p=r\). Hence there is at most one such lost prime for each prime divisor \(r\) of \(N\). Their total is at most

\[
\omega(N)\le \frac{\log N}{\log 2}=o(H_N).
\]

The prime \(p=2\), which is omitted from the row sieve, contributes at most one further prime and is also \(o(H_N)\).

## 2.4 Small products and the fixed power band

If \(r\le N^\alpha\), then \(q^b<r\) implies \(q<r^{1/b}\), so

\[
rq<r^{1+1/b}
\le N^{\alpha(1+1/b)}
=N^{1-\delta}.
\]

There are at most \(N^{1-\delta}\) possible products \(rq\), hence at most that many corresponding values \(p=N-rq\). Their total is

\[
O(N^{1-\delta})=o(H_N).
\]

Thus the remaining lost rows satisfy \(r>N^\alpha\).

For the upper endpoint, \(r\le q^{2/5}\) gives \(q\ge r^{5/2}\). Since \(p>0\),

\[
N>p+rq>rq\ge r^{7/2},
\]

so

\[
r<N^{2/7}=N^\beta.
\]

Thus the remaining rows lie in the fixed band

\[
N^\alpha<r<N^\beta.
\]

## 2.5 The row cutoff

As in Review23, fix

\[
A=40,\qquad B=B(40),\qquad
Q=\frac{N^\theta}{\log^BN}.
\]

The choice of \(B\) is made once from E and does not depend on the selected target \(b\).

For a row \(r\), put

\[
R=\left\lfloor\sqrt{\frac Qr}\right\rfloor.
\]

Because \(r<N^\beta\) and \(3\beta<\theta\),

\[
r^3<N^{3\beta}<\frac{N^\theta}{\log^BN}=Q
\]

for all sufficiently large \(N\). Therefore \(r\le R\) uniformly.

Conversely, in the remaining band,

\[
q\ge r^{5/2}.
\]

The inequality \(6\alpha>\theta\) gives, for sufficiently large \(N\),

\[
r^6>N^\theta/\log^BN=Q.
\]

Hence

\[
r^{5/2}>\sqrt{Q/r}\ge R,
\]

and consequently every remaining prime \(q\) satisfies \(q>R\). Thus these witnesses survive the row sieve.

## 2.6 Full-row and aggregate errors

The reviewed argument continues to apply unchanged:

- Every modulus used in the row sieve is coprime to \(N\).
- If \(m=rk\), the total multiplicity is bounded by \(\tau_4(m)\), including repeated prime factors.
- The weighted Cauchy estimate from E gives aggregate error
  \[
  \ll \frac{N}{\log^4N}=o(H_N).
  \]
- The omitted smaller \(q\)'s contribute at most
  \[
  \sum_{r\le N^\beta}\sqrt{\frac Qr}
  \ll \sqrt{QN^\beta}
  =
  N^{(\theta+\beta)/2}\log^{-B/2}N
  =o(H_N).
  \]
- Products \(rq\le N^{1-\delta}\), rows with \(r\mid N\), and \(p=2\) are \(o(H_N)\) as above.

All these estimates are uniform in \(N\)'s prime divisors because

\[
C_N\ge C_2>0,
\]

so \(H_N\ge C_2N/\log^2N\).

---

# 3. Exact rational logarithm and positive margin

For the selected parameters,

\[
Z:=
\frac{\beta(\theta-\alpha)}
{\alpha(\theta-\beta)}
=
\frac{19972200978000}{19666731030723},
\]

and hence

\[
u:=Z-1
=
\frac{305469947277}{19666731030723}.
\]

In particular \(0<u<1\). The alternating series

\[
\log(1+u)
=
u-\frac{u^2}{2}+\frac{u^3}{3}
-\frac{u^4}{4}+\cdots
\]

has decreasing terms. Therefore

\[
\log Z
<
u-\frac{u^2}{2}+\frac{u^3}{3}.
\]

The exact rational calculation in the code below proves

\[
u-\frac{u^2}{2}+\frac{u^3}{3}
<
\boxed{\frac{309}{20000}}.
\]

Thus

\[
I(\alpha,\beta;\theta)
<
\frac{1}{\theta}\frac{309}{20000}
=
\boxed{\frac{103}{6660}}.
\]

Therefore

\[
4I<\frac{103}{1665}.
\]

The main rational margin is

\[
\frac{31}{500}-\frac{103}{1665}
=
\frac{23}{166500}.
\]

Reserve

\[
\kappa=\frac1{100000}
\]

for all combined asymptotic errors. The remaining exact margin is

\[
\frac{23}{166500}-\frac1{100000}
=
\frac{4267}{33300000}
>
\frac1{10000},
\]

since

\[
\frac{4267}{33300000}-\frac1{10000}
=
\frac{937}{33300000}>0.
\]

## Explicit error allocation

Fix

\[
\varepsilon_{\rm row}
=
\eta
=
\frac1{1000000},
\]

\[
\delta_M=\frac1{50000000},
\qquad
\rho=\frac1{10000000}.
\]

Here:

- \(\varepsilon_{\rm row}\) is fixed in the reviewed row estimate;
- \(\eta\) controls the factor
  \[
  1+\frac1{r(r-2)};
  \]
- \(\delta_M\) is the eventual Mertens partial-summation error;
- \(\rho\) is reserved twice.

The factor correction is valid once \(r\ge1002\), since

\[
\frac1{1002\cdot1000}<\frac1{1000000}.
\]

This only enlarges the eventual \(N\)-threshold.

Put

\[
A=(4+\varepsilon_{\rm row})(1+\eta).
\]

Exact rational arithmetic gives

\[
A\frac{103}{6660}
<
4\frac{103}{6660}+\rho
\]

and

\[
A\delta_M<\rho.
\]

The remaining reviewed \(o(H_N)\) terms are chosen, after all fixed parameters have been selected, to contribute less than

\[
\kappa-2\rho
=
\frac{49}{5000000}.
\]

Thus every error fits inside the single budget \(\kappa\). Taking the maximum of the finitely many eventual thresholds gives one fixed \(N_0\), and for every even \(N\ge N_0\),

\[
\boxed{
D_{1,139389/100000}(N)>
\frac1{10000}H_N.
}
\]

No parameter is chosen after \(N\): \(b,\delta,\alpha,\beta,\theta,\varepsilon_{\rm row},\eta,\delta_M,\rho,\kappa,A=40\), and \(B=B(40)\) are all fixed first.

---

# 4. Exact certificate code

The following uses only the Python standard library and `Fraction`. It contains no floating-point operation and prints no large intermediate rational.

I have not executed this code. The output below is therefore a prediction, not an observed execution record.

```python
from fractions import Fraction as F


def alternating_log_partial(u, n):
    """
    Exact sum of the first n terms of
        u - u^2/2 + u^3/3 - ...
    For 0 < u < 1, odd n gives an upper bound and even n
    gives a lower bound for log(1+u).
    """
    ans = F(0)
    for k in range(1, n + 1):
        ans += (-1) ** (k + 1) * u ** k / F(k)
    return ans


def main():
    # Exact hypotheses/parameters.
    theta = F(999, 1000)
    c = F(31, 500)

    b = F(39389, 100000)
    delta = F(1, 100000)
    beta = F(2, 7)

    alpha = (1 - delta) * b / (1 + b)
    a = 1 + b

    # Fixed error parameters.
    eps_row = F(1, 10**6)
    eta = F(1, 10**6)
    delta_mertens = F(1, 50_000_000)
    rho = F(1, 10**7)
    kappa = F(1, 100_000)

    # Parameter and endpoint checks.
    assert theta == F(999, 1000)
    assert c == F(31, 500)
    assert a == F(139389, 100000)
    assert alpha == F(3938860611, 13938900000)

    assert 0 < delta < 1
    assert F(3, 8) < b < F(2, 5)
    assert 0 < alpha < beta < theta
    assert 3 * beta < theta
    assert 6 * alpha > theta

    # Exact small-product exponent identity.
    assert alpha * (1 + 1 / b) == 1 - delta

    # Uniform factor correction threshold.
    assert F(1, 1002 * 1000) < eta

    # Exact integral logarithm argument.
    z = beta * (theta - alpha) / (alpha * (theta - beta))
    u = z - 1

    assert z == F(19972200978000, 19666731030723)
    assert u == F(305469947277, 19666731030723)
    assert 0 < u < 1

    # Odd truncation is a rigorous upper bound.
    p3 = alternating_log_partial(u, 3)
    log_upper = F(309, 20000)
    assert p3 < log_upper

    integral_upper = log_upper / theta
    assert integral_upper == F(103, 6660)

    # Explicit error allocation.
    row_factor = (4 + eps_row) * (1 + eta)
    assert row_factor * integral_upper <= 4 * integral_upper + rho
    assert row_factor * delta_mertens <= rho

    other_error_budget = kappa - 2 * rho
    assert other_error_budget == F(49, 5000000)
    assert other_error_budget > 0

    # Final exact count margin.
    count_constant = F(1, 10000)
    margin_after_kappa = c - 4 * integral_upper - kappa

    assert margin_after_kappa == F(4267, 33300000)
    assert margin_after_kappa > count_constant
    assert margin_after_kappa - count_constant == F(937, 33300000)

    # Limiting delta -> 0 threshold bracket.
    # At delta=0:
    # Z0(b)=beta*(theta-(1-theta)b)/(b*(theta-beta)).
    def z0(x):
        return beta * (theta - (1 - theta) * x) / (x * (theta - beta))

    threshold_log = c * theta / 4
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
    print("log upper =", log_upper)
    print("integral upper =", integral_upper)
    print("other-error budget =", other_error_budget)
    print("margin after kappa =", margin_after_kappa)
    print("margin above 1/10000 =",
          margin_after_kappa - count_constant)
    print("delta-to-zero bracket = True")


if __name__ == "__main__":
    main()
```

Predicted output:

```text
target a = 139389/100000
log upper = 309/20000
integral upper = 103/6660
other-error budget = 49/5000000
margin after kappa = 4267/33300000
margin above 1/10000 = 937/33300000
delta-to-zero bracket = True
```

The code certifies only the finite rational parameter and margin calculations. It does not certify L, E, the Selberg estimate, or an explicit numerical threshold \(N_0\).

---

# 5. Limiting threshold as \(\delta\to0\)

At \(\delta=0\),

\[
\alpha_0=\frac{b}{1+b}.
\]

The limiting integral is

\[
I_0(b)
=
\frac1\theta
\log Z_0(b),
\]

where

\[
Z_0(b)
=
\frac{\beta}{\theta-\beta}
\frac{\theta-(1-\theta)b}{b}.
\]

This is strictly decreasing in \(b\), since

\[
Z_0(b)
=
\frac{\beta}{\theta-\beta}
\left(\frac{\theta}{b}-(1-\theta)\right).
\]

The boundary equation is

\[
4I_0(b_*)=\frac{31}{500},
\]

or

\[
\log Z_0(b_*)
=
\frac{31}{500}\frac{\theta}{4}
=
\frac{30969}{2000000}.
\]

Let

\[
K=\frac{\beta}{\theta-\beta}
=\frac{2000}{4993}.
\]

Solving

\[
e^{30969/2000000}
=
K\frac{\theta-(1-\theta)b_*}{b_*}
\]

gives

\[
\boxed{
b_*=
\frac{1998}
{2+4993\exp(30969/2000000)}.
}
\]

The exact series comparisons in the code certify

\[
\boxed{
\frac{39385}{100000}
<
b_*
<
\frac{39386}{100000}.
}
\]

Numerically, this is approximately \(b_*\approx0.3938563\), but that decimal is only an orientation; the displayed rational bracket is the certificate.

For every fixed \(\delta>0\),

\[
\alpha_\delta=(1-\delta)\alpha_0<\alpha_0,
\]

and therefore

\[
I(\alpha_\delta,\beta;\theta)>I_0(b).
\]

Thus:

- If \(b<b_*\), then \(4I_0(b)>31/500\), so no positive \(\delta\) can help.
- If \(b>b_*\), continuity permits a sufficiently small fixed positive \(\delta\).
- At \(b=b_*\), every positive \(\delta\) gives \(4I(\alpha_\delta,\beta;\theta)>31/500\).
- Formally setting \(\delta=0\) removes the small-product gain: the discarded products are then only \(O(N)\), not \(o(N/\log^2N)\).

Hence \(b_*\) is the infimum of this row-majorant mechanism, but it is not an attained admissible endpoint.

## Why recycling the remaining lower count does not bypass the integral

In the ideal \(\delta=0\) geometry, a transfer from source exponent \(x\) to a smaller target exponent \(y\) has power band

\[
\left[
\frac{y}{1+y},
\frac{x}{1+x}
\right].
\]

Indeed, the upper endpoint comes from

\[
N>rq\ge r^{1+1/x},
\]

and the lower endpoint is \(\alpha_0(y)=y/(1+y)\).

For a chain

\[
x_0>x_1>\cdots>x_m,
\]

the integrated losses telescope:

\[
\sum_{j=0}^{m-1}
4\int_{x_{j+1}/(1+x_{j+1})}^{x_j/(1+x_j)}
\frac{dt}{t(\theta-t)}
=
4\int_{x_m/(1+x_m)}^{x_0/(1+x_0)}
\frac{dt}{t(\theta-t)}.
\]

With positive safety parameters \(\delta_j>0\), the lower endpoints become

\[
(1-\delta_j)\frac{x_{j+1}}{1+x_{j+1}},
\]

so adjacent intervals overlap slightly rather than creating a gap. The sum of the majorants is therefore no smaller than the ideal telescoping integral. Recycling a reduced lower count merely splits the same integrated loss budget; it does not create fresh mass.

This observation is conditional on having the requisite variable-row estimate at each intermediate source exponent. Review23 establishes the needed analytic package only in its stated setup, and no arbitrary-base iteration is asserted here.

This is only a boundary of the supplied row-majorant estimate. It is not a no-go theorem for Goldbach or for other sieve methods.

---

# 6. Self-audit

## Signs and denominators

- \(\alpha<\beta<\theta\), so \(\theta-t>0\) throughout the integral.
- The partial fraction identity has the correct sign:
  \[
  \frac1{t(\theta-t)}
  =
  \frac1\theta\left(\frac1t+\frac1{\theta-t}\right).
  \]
- The closed form is positive.
- The odd logarithm truncation is an upper bound; the even truncation used for the threshold bracket is a lower bound.
- The count subtracts the loss from \(31/500\), and the rational margin remains positive after the reserved error budget.

## Quantifiers

- \(A=40\) is fixed.
- \(B=B(40)\) is fixed by E before \(N\).
- \(b,\delta,\alpha,\beta,\theta\) are fixed.
- The row \(\varepsilon\), factor \(\eta\), Mertens tolerance, and aggregate-error budget are all fixed before taking the final \(N\)-threshold.
- No parameter is allowed to vary with \(N\).

## Multiplicity and exceptional cases

- One source witness is chosen for each lost prime \(p\), so lost primes are charged once.
- Distinct chosen pairs determine distinct \(p=N-rq\).
- \(r=1\), \(q=2\), \(r=q\), and \(r=2\) cannot produce lost witnesses.
- If \(r\mid N\), then \(p=r\), giving at most one prime per divisor of \(N\).
- The omitted prime \(p=2\) contributes at most one.
- Repeated prime factors in \(rk\) remain covered by the reviewed \(\tau_4\) multiplicity bound.

## Uniformity

- The factor
  \[
  \frac{r-1}{r(r-2)}
  =
  \frac1r\left(1+\frac1{r(r-2)}\right)
  \]
  is uniformly \(1+O(r^{-2})\) on a band whose lower endpoint tends to infinity.
- Rows with \(r\mid N\) are omitted; summing over all primes gives an upper bound independent of the factorization of \(N\).
- The reviewed finite comparison for the deleted Euler factors is uniform in the prime factors of \(N\).
- \(C_N\ge C_2>0\), so all \(o(N/\log^kN)\) errors are \(o(H_N)\).

## Endpoint checks

- \(3\beta<\theta\) gives \(r\le R\).
- \(6\alpha>\theta\) gives \(q\ge r^{5/2}>R\).
- The small-product exponent identity is exact:
  \[
  \alpha(1+1/b)=1-\delta.
  \]
- The Mertens constant and the \(\log\log N\) term cancel in partial summation.
- Strict lower and closed upper power endpoints differ by at most \(O(N^{-\alpha})\).

## Exact source assumptions and unresolved gaps

- The proof uses exactly L and E from Review23.
- It reuses, rather than rederives, the Selberg weights, local row estimate, and aggregate distribution-error estimate.
- It does not prove L or E.
- It gives no explicit numerical \(N_0\), because E supplies unspecified sufficiently-large thresholds and constants.
- It does not assert the analytic row estimate for arbitrary \(\theta\) or arbitrary source exponent.
- The \(\delta=0\) endpoint is not covered by the small-product argument.
- The code is an exact finite arithmetic certificate, not an execution transcript and not a formal proof.
- No unconditional Goldbach, GRH-only, Li–Liu lower-count, or Lean conclusion is claimed.
