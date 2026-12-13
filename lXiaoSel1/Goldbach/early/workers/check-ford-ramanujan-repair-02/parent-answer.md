## Decision card

| Component | Repaired status |
|---|---|
| Finite benchmark correlation | **Proved:** \(\displaystyle \sum_{x/2<n\le x}\Lambda(n)H_Q(N-n)=\frac{x}{2}C_Q(N)+o(x)\), uniformly in even \(N\), using short-modulus Siegel–Walfisz. |
| Uniform positivity | **Proved directly:** \(\displaystyle C_Q(N)\ge 1-\pi^2/24>0\) for every \(Q\ge1\) and even \(N\). No uniform singular-series tail estimate is needed. |
| Full-tail estimate | **Not claimed.** The earlier \(3^{\omega(N)}\) divisor-sum error was miscomputed, and the asserted uniform tail is not established here. |
| Type I, coprime moduli | **Proved modulo standard divisor-weighted Bombieri–Vinogradov.** Choosing \(L\) after the requested logarithmic exponent controls the cutoff loss. |
| Type I, common divisors | **Fails for the assigned \(H_Q\).** The single-\(p\) example is invalid, but an aggregate construction using many \(N\)-supported divisors gives an \(\gg_L x\) lower bound. |
| Type II | **Fails for the assigned \(H_Q\)** by the same aggregate construction, with allowed weights of absolute value \(1\). |
| Dispersion literature | The quoted Lichtman/Pascadi results do not cover arbitrary two-factor \(\xi,\kappa\); no exponent of distribution is substituted for the required operator norm. |
| Benchmark change | Not needed for the positive local correlation. It is necessary if one wants to continue this Ford–Maynard comparison route, because increasing the logarithmic cutoff does not repair the common-divisor aggregate obstruction. |
| \(G(1)\) | **Not proved.** |

Throughout, let \(B_0\) denote the requested logarithmic exponent, to distinguish it from other constants.

---

# 1. Exact finite local calculation

Put
\[
I=(x/2,x]\cap\mathbb Z,\qquad N=2x,\qquad
H_Q(k)=\sum_{d\le Q}\frac{\mu(d)c_d(k)}{\phi(d)}.
\]
For squarefree \(d\), Ramanujan sums satisfy
\[
c_d(k)=\prod_{p\mid d}c_p(k),\qquad
c_p(k)=
\begin{cases}
p-1,&p\mid k,\\
-1,&p\nmid k.
\end{cases}
\]

For \(y\asymp x\), define
\[
A_d(y)=\sum_{n\le y}\Lambda(n)c_d(N-n).
\]
Residue classes give
\[
A_d(y)=\sum_{r\bmod d}c_d(N-r)\psi(y;d,r).
\]
For reduced residues, Siegel–Walfisz gives, uniformly for \(d\le(\log y)^A\),
\[
\psi(y;d,r)=\frac{y}{\phi(d)}
+O_A\!\left(y e^{-c_A\sqrt{\log y}}\right).
\]
The exact reduced-residue identity is
\[
\sum_{r\bmod d}^{*}c_d(N-r)
=\sum_{u\bmod d}^{*}e(uN/d)
 \sum_{r\bmod d}^{*}e(-ur/d)
=\mu(d)c_d(N).
\]
Thus the reduced residues contribute
\[
\frac{y\mu(d)c_d(N)}{\phi(d)}
+O_A\!\left(\phi(d)^2y e^{-c_A\sqrt{\log y}}\right).
\]

For a nonreduced residue, every nonzero \(\Lambda(n)\) term has
\[
(n,d)>1,\qquad n=q^k,\quad q\mid d.
\]
This includes \(k=1\), which should not be silently omitted. The total such contribution is bounded by
\[
\phi(d)\sum_{q\mid d}\sum_{\substack{k\ge1\\q^k\le y}}\log q
\ll \phi(d)\bigl(\log(2d)+\sqrt y\bigr).
\]
After multiplication by \(1/\phi(d)\) and summation over \(d\le Q\), these errors are
\[
O\!\left(Q\sqrt x\log(2x)+Q\log(2Q)\right).
\]

Taking the difference between \(y=x\) and \(y=x/2\), and then summing over \(d\le Q\), gives
\[
\boxed{
\sum_{n\in I}\Lambda(n)H_Q(N-n)
=
\frac{x}{2}C_Q(N)
+O_A\!\left(
xQ^2e^{-c_A\sqrt{\log x}}
+Q\sqrt x\log(2x)
\right),
}
\]
where
\[
C_Q(N):=\sum_{d\le Q}\frac{\mu^2(d)c_d(N)}{\phi(d)^2}.
\]
Choose the Siegel–Walfisz parameter \(A\ge L\). Since \(Q=(\log x)^L\), the error is \(o(x)\), uniformly in even \(N\).

The signs are
\[
\frac{\mu^2(p)c_p(N)}{\phi(p)^2}
=
\begin{cases}
\dfrac1{p-1},&p\mid N,\\[1ex]
-\dfrac1{(p-1)^2},&p\nmid N.
\end{cases}
\]

---

# 2. Direct uniform positivity of \(C_Q(N)\)

No comparison with the infinite singular series is needed.

Let
\[
F_N(y):=
\sum_{\substack{s\le y\\s\ {\rm squarefree}\\(s,N)=1}}
\frac{(-1)^{\omega(s)}}{\phi(s)^2},
\qquad y\ge1.
\]
Because \(N\) is even, every prime occurring in \(s\) is odd.

Separate positive and negative terms in \(F_N(y)\). For every negative term \(s>1\), let \(P(s)\) be its largest prime factor and write
\[
s=P(s)t.
\]
Then \(t\) is a positive-sign term. Grouping all negative terms according to \(t\), their total magnitude attached to \(t\) is at most
\[
\frac1{\phi(t)^2}
\sum_{\substack{p\ \mathrm{prime}\\p\ {\rm odd}}}
\frac1{(p-1)^2}.
\]
Moreover,
\[
\sum_{p\ {\rm odd}}\frac1{(p-1)^2}
\le \sum_{j\ge1}\frac1{(2j)^2}
=\frac{\pi^2}{24}<1.
\]
Consequently,
\[
F_N(y)\ge
\left(1-\frac{\pi^2}{24}\right)
\sum_{\substack{s\le y\\s\ {\rm squarefree}\\(s,N)=1\\
\omega(s)\ {\rm even}}}
\frac1{\phi(s)^2}
\ge 1-\frac{\pi^2}{24}.
\]

Now write every squarefree \(d\) uniquely as \(d=rs\), where
\[
r\mid\operatorname{rad}N,\qquad (s,N)=1.
\]
Then
\[
C_Q(N)
=
\sum_{\substack{r\mid\operatorname{rad}N\\r\le Q}}
\frac1{\phi(r)}
F_N(Q/r).
\]
Every summand is nonnegative, and the \(r=1\) term alone gives
\[
\boxed{
C_Q(N)\ge 1-\frac{\pi^2}{24}>0.
}
\]
Thus, uniformly for even \(N\),
\[
\boxed{
\sum_{x/2<n\le x}\Lambda(n)H_Q(N-n)\gg x.
}
\]

For completeness, the corresponding infinite product is
\[
C_\infty(N)
=
2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}.
\]
It is absolutely convergent for each fixed \(N\), but no uniform finite-tail estimate is used above. In particular, the earlier identity
\[
\sum_{r\mid\operatorname{rad}N}\tau(r)=3^{\omega(N)}
\]
does not justify the claimed uniform tail.

A useful elementary bound is
\[
|H_Q(k)|
\le \sum_{d\le Q}\frac{\mu^2(d)}{\phi(d)}.
\]
For squarefree \(d\),
\[
\frac1{\phi(d)}\le \frac{\tau(d)}d,
\]
because \(d/\phi(d)=\prod_{p\mid d}p/(p-1)\le2^{\omega(d)}=\tau(d)\). Hence
\[
|H_Q(k)|\ll \sum_{d\le Q}\frac{\tau(d)}d
\ll(\log(2Q))^2.
\]
The immediate \(O(Q)\) bound also suffices for all estimates below.

Finally, in the physical correlation
\[
\sum_{n\in I}\Lambda(n)\Lambda(N-n),
\]
proper prime powers contribute
\[
O(\sqrt N\log N).
\]
Indeed,
\[
\sum_{\substack{q^k\le N\\k\ge2}}\log q\ll\sqrt N,
\]
and the other von Mangoldt factor is at most \(\log N\). Thus positive weighted correlation would remove prime powers at negligible cost. The obstruction is not here.

---

# 3. Type I

## 3.1 Exact progression mean

For fixed \(m\),
\[
\frac1d\sum_{n\bmod d}c_d(N-mn)
=
\begin{cases}
c_d(N),&d\mid m,\\
0,&d\nmid m.
\end{cases}
\]
Therefore, uniformly in the interval \(J\),
\[
\sum_{n\in J}H_Q(N-mn)
=
|J|h_Q(N,m)+O(Q^2),
\]
where
\[
h_Q(N,m)
=
\sum_{\substack{d\le Q\\d\mid m}}
\frac{\mu(d)c_d(N)}{\phi(d)}.
\]
The complete divisor sum would be
\[
\sum_{d\mid m}\frac{\mu(d)c_d(N)}{\phi(d)}
=
\begin{cases}
m/\phi(m),&(N,m)=1,\\
0,&(N,m)>1.
\end{cases}
\]
The cutoff is precisely where the common-divisor issue enters.

## 3.2 Coprime moduli

If \((N,m)=1\), then \(c_d(N)=\mu(d)\) for every squarefree \(d\), so
\[
h_Q(N,m)
=
\sum_{\substack{d\mid m\\d\le Q}}\frac{\mu^2(d)}{\phi(d)}
=
\frac m{\phi(m)}
-\sum_{\substack{d\mid m\\d>Q}}\frac{\mu^2(d)}{\phi(d)}.
\]
The prime progression has mean
\[
\sum_{n\in J}\Lambda(N-mn)
=
\frac{m|J|}{\phi(m)}+\text{BV error}.
\]
The standard divisor-weighted maximum Bombieri–Vinogradov estimate applies because
\[
m\le x^{49/100}<x^{1/2}.
\]
The cutoff mismatch is bounded by
\[
\begin{aligned}
x\sum_{m\le x^{49/100}}\frac{\tau(m)^{B_0}}m
\sum_{\substack{d\mid m\\d>Q}}\frac{\mu^2(d)}{\phi(d)}
&\ll_{B_0}
x(\log x)^{C_{B_0}}
\sum_{d>Q}\frac{\tau(d)^{B_0}}{d\phi(d)}\\
&\ll_{B_0}
\frac{x(\log x)^{C'_{B_0}}}{Q}.
\end{aligned}
\]
The periodic errors contribute
\[
x^{49/100}Q^2(\log x)^{C_{B_0}}.
\]
Thus the coprime part is \(O(x/\log^{B_0}x)\) after choosing \(L\) sufficiently large.

## 3.3 Exact common-divisor boundary

If \(p\mid(N,m)\), pair every squarefree divisor \(d\mid m\), \(p\nmid d\), with \(pd\). Since
\[
\frac{\mu(pd)c_{pd}(N)}{\phi(pd)}
=
-\frac{\mu(d)c_d(N)}{\phi(d)},
\]
all pairs with \(d,pd\le Q\) cancel. Hence
\[
\boxed{
h_Q(N,m)
=
\sum_{\substack{Q/p<d\le Q\\d\mid m\\p\nmid d}}
\frac{\mu(d)c_d(N)}{\phi(d)}.
}
\]

The earlier choice \(N=2p^3,m=p\) does not falsify Type I or II: it gives approximately \(p^2=x^{2/3}\), but
\[
\frac{p^2}{x/\log^{B_0}x}
=\frac{\log^{B_0}(p^3)}p\longrightarrow0.
\]
A genuine aggregate construction is needed.

## 3.4 Aggregate Type I falsifier

Fix an integer \(L\ge1\), chosen as large as desired. For large \(y\), let
\[
N_y:=2\prod_{y<p\le3y}p,\qquad x_y:=N_y/2.
\]
Then
\[
\log x_y=\vartheta(3y)-\vartheta(y)\sim2y,
\qquad
Q=(\log x_y)^L\sim(2y)^L.
\]
Set
\[
a_L=2\,2^{-1/(2L)},\qquad
b_L=2\,2^{-1/(4L)}.
\]
Thus \(1<a_L<b_L<2\). Let \(\mathcal R_y\) be the set of products of \(L\) distinct primes in \([a_Ly,b_Ly]\). Every \(r\in\mathcal R_y\) divides \(\operatorname{rad}N_y\), and
\[
\frac{Q}{2}<r<Q
\]
for sufficiently large \(y\). Moreover, every proper divisor of \(r\) is less than \(r/(a_Ly)<Q/2\). By Mertens' theorem in fixed-ratio intervals,
\[
\sum_{r\in\mathcal R_y}\frac1r\gg_L1.
\]
Distinctness can be enforced by discarding repeated ordered tuples, whose reciprocal contribution is lower order.

For each \(r\in\mathcal R_y\), let
\[
\mathcal P_r=
\left\{\ell\ {\rm prime}:
\frac{x^\theta}{2r}<\ell\le\frac{x^\theta}{r}
\right\},
\qquad \theta=\frac{24}{100},
\]
and put \(m=2r\ell\). Then
\[
x^\theta\le m\le2x^\theta<x^{49/100},
\]
so these are Type I moduli. Also \(\ell>Q\) and \(\ell>3y\). Since \(2\mid N_y,m\), pair using \(p=2\). The only odd divisor of \(m\) in \((Q/2,Q]\) is \(r\); divisors containing \(\ell\) exceed \(Q\), and proper divisors of \(r\) are below \(Q/2\). Hence
\[
h_Q(N_y,2r\ell)
=\frac{\mu(r)c_r(N_y)}{\phi(r)}
=\mu(r)=(-1)^L.
\]

Furthermore, \(\gcd(N_y,m)\) is divisible by \(2r\), which has at least two distinct prime divisors. Thus \(N_y-mn\) cannot be a prime power, and
\[
\Lambda(N_y-mn)=0
\]
throughout the allowed interval.

For the full allowed interval
\[
J_m=\left(\frac{x}{2m},\frac{x}{m}\right]\cap\mathbb Z,
\]
the progression lemma gives
\[
\sum_{n\in J_m}w_{mn}
=
-(-1)^L|J_m|+O(Q^2).
\]
All signs are the same. Also
\[
|J_m|=\frac{x}{4r\ell}+O(1),
\]
and, uniformly in \(r\),
\[
\sum_{\ell\in\mathcal P_r}\frac1\ell\sim\log2.
\]
Therefore
\[
\sum_{r\in\mathcal R_y}\sum_{\ell\in\mathcal P_r}
\left|\sum_{n\in J_{2r\ell}}w_{(2r\ell)n}\right|
\gg_L x.
\]
The accumulated periodic error is harmless: the number of supported \(m\)'s is \(O(x^\theta)\), so it is
\[
O(x^\theta Q^2)=o\!\left(\frac{x}{\log^{B_0}x}\right).
\]
Finally, every \(m=2r\ell\) is squarefree with \(L+2\) prime factors, so
\[
\tau(m)^{B_0}=2^{(L+2)B_0},
\]
a fixed constant. Thus
\[
\boxed{\text{the assigned }w_n=\Lambda(N-n)-H_Q(N-n)\text{ fails Type I}.}
\]
Increasing \(L\) does not repair this construction.

---

# 4. Exact Type II residual and its falsification

The exact factorization
\[
H_Q(k)
=
\sum_{\substack{g\mid k\\g\ {\rm squarefree}\\g\le Q}}
\mu(g)
\sum_{\substack{e\le Q/g\\(e,k)=1}}
\frac{\mu^2(e)}{\phi(e)}
\]
follows from \(d=ge\), \((d,k)=g\), and
\[
c_d(k)=\mu(e)\phi(g)
\]
for squarefree \(d\).

Define
\[
\mathcal T_{N,Q}(\xi,\kappa)
=
\sum_{\substack{(x/2)^\theta<m\le x^{\theta+\nu}\\
x/2<mn\le x}}
\xi_m\kappa_n
\bigl(\Lambda(N-mn)-H_Q(N-mn)\bigr),
\]
and
\[
\|\xi\|_{\tau,B_0}
=\sup_m\frac{|\xi_m|}{\tau(m)^{B_0}},
\qquad
\|\kappa\|_{\tau,B_0}
=\sup_n\frac{|\kappa_n|}{\tau(n)^{B_0}}.
\]
The exact all-sequence requirement would be
\[
\boxed{
\sup_{\substack{\|\xi\|_{\tau,B_0}\le1\\
\|\kappa\|_{\tau,B_0}\le1}}
|\mathcal T_{N,Q}(\xi,\kappa)|
\le \frac{x}{\log^{B_0}x}.
}
\]
Equivalently, the benchmark part is exactly
\[
\sum_{d\le Q}\frac{\mu(d)}{\phi(d)}
\sum_{u\bmod d}^{*}e(uN/d)
\sum_{m,n}\xi_m\kappa_n e(-umn/d),
\]
with the same ranges. The signs and bilinear coupling must be retained.

For the preceding \(N_y\), use the same moduli \(m=2r\ell\), set
\[
\xi_m=
\begin{cases}
\mu(r),&m=2r\ell,\ r\in\mathcal R_y,\ \ell\in\mathcal P_r,\\
0,&\text{otherwise},
\end{cases}
\qquad
\kappa_n=1.
\]
These satisfy the required pointwise bounds. The prime part is identically zero, while \(\xi_m\mu(r)=1\), so the preceding calculation gives
\[
\boxed{
|\mathcal T_{N_y,Q}(\xi,1)|\gg_L x.
}
\]
The periodic errors remain \(O(x^\theta Q^2)\). Hence Type II is also false for this benchmark.

The quoted Lichtman exponent
\[
\frac{5-7/32}{8}=\frac{153}{256}
\]
and the quoted Pascadi exponents \(5/8,3/5\) are irrelevant here: their stated well-factorable or sieve-weight hypotheses do not cover arbitrary \(\xi,\kappa\), and in any event the concrete norm is directly falsified.

---

# 5. Consequences and dependencies

The positive benchmark calculation is unconditional, but the Ford–Maynard comparison interface cannot be invoked because both concrete axioms fail for this \(H_Q\). Thus no Goldbach conclusion follows.

A replacement benchmark is not needed for the local positive correlation. It is needed for this comparison route unless another mechanism cancels every common-divisor boundary divisor. Merely increasing \(Q=(\log x)^L\) is insufficient.

Dependencies used here are:

1. Siegel–Walfisz for polylogarithmic moduli.
2. Standard divisor-weighted maximum Bombieri–Vinogradov for the coprime Type I part.
3. The prime number theorem and Mertens estimates in fixed-ratio intervals for the aggregate falsifier.
4. No use of Ford–Maynard Theorem 2.1 or Theorem 2.2, and no use of the abstract parity examples.
5. No use of the quoted Lichtman or Pascadi theorems.

I have not authenticated the arXiv/PDF source texts or their exact theorem statements; source-specific claims are treated only as quoted inputs. No computation was executed. The integers \(N_y\) above are not exceptional Goldbach integers: they are ordinary even integers showing that this particular truncated benchmark fails the proposed sieve interface.
