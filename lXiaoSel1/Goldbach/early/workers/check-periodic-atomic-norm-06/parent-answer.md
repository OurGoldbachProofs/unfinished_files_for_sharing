## Decision card

**Verdict: ACCEPT, with one harmless bookkeeping repair.**

- For \(N=2^j\), the physical parity mask is correctly handled: every even \(n\) gives \(w_{mn}=0\), while every odd \(n\) has the active coprimality mask.
- The smooth logarithmic term and all divisors \(d\le Y_m\) fold legitimately into the admitted Type I estimate, including variable cutoffs, different intervals, repeated rows, and partial summation.
- For every odd squarefree \(m\in[x^{.35},1.05x^{.35}]\), the actual remaining column
  \[
  R_m(n)=\frac1{\log x}\sum_{\substack{Y_m<d\le x^{.24}\\d\mid n}}\Lambda(d)
  \]
  satisfies
  \[
  \langle R_m,D\rangle_J\gg \frac1{\log x},\qquad \|D\|_\infty\ll1.
  \]
- Every permitted interval-period atom, including \(q=2\) and the resonance \(q=p\), has response
  \[
  \left|\left\langle 1_{J_i}K(\bmod q),D\right\rangle_J\right|
  \ll \frac1P+\frac{Pq}{H}.
  \]
- Hence mean absolute error \(\le \log^{-3}x\) forces charge
  \[
  \sum_i|a_i|\gg \frac{x^{.16}}{\log x}
  \]
  for every such row. This rules out a fixed-polylog atom budget for this particular triangle bridge.
- **Repair:** after quoting a two-term prime-power reciprocal tail, the candidate omits the contribution of its \((\log V)/Z\) term. That contribution is \(O(Wx^{.86})\), which is absorbed by the retained \(Wx^{.93}\). A sharper elementary proof below avoids the omitted term entirely. No extra fixed logarithm is actually needed.
- This does **not** bound the signed bilinear sum, does not rule out cancellation across \(m\), primes, or the actual \(\mu(m)\) signs, and does not rule out a \(w\)-weighted approximation. No estimate for \(G(1)\), and no numerical claim for any \(G(a)\), follows.

---

# 1. Physical support, endpoints, and parity

Set
\[
N=2^j,\qquad x=N/2,\qquad M=x^{.35},
\]
and
\[
A=.64\,\frac{x}{M}=.64x^{.65},\qquad
B=.80\,\frac{x}{M}=.80x^{.65}.
\]
Let
\[
J=\{n\in\mathbb Z_{\rm odd}:A\le n\le B\}.
\]
Writing odd integers as \(2r+1\), the exact cardinality is
\[
H=
\max\!\left(
0,
\left\lfloor\frac{B-1}{2}\right\rfloor
-\left\lceil\frac{A-1}{2}\right\rceil+1
\right),
\]
and therefore
\[
H=\frac{B-A}{2}+O(1)=.08x^{.65}+O(1).
\]

For
\[
m\in[M,1.05M],\qquad n\in J,
\]
one has
\[
.64x\le mn\le 1.05\cdot .80x=.84x.
\]
Thus
\[
mn\in[.64x,.84x]\subset(x/2,x]=I.
\]

Since \(N=2x\),
\[
N-mn\in[.58N,.68N]\subset(N/2,N).
\]

If \(n\) is even, then \(m\) is odd and \(h=mn\) is even. Hence
\[
(h,N)>1,
\]
so the mask in \(b_h^*\) vanishes. Also \(N-h\) is even and lies strictly between \(N/2\) and \(N\). The only even prime powers are powers of two, and there is no power of two strictly between the consecutive powers \(N/2\) and \(N\). Therefore
\[
\Lambda(N-h)=0.
\]
Consequently,
\[
w_{mn}=0\qquad(n\ {\rm even}).
\]

If \(n\) is odd, then \(mn\) is odd and therefore \((mn,N)=1\); the physical mask is active. Thus, for fixed odd \(m\), sums over odd \(n\in J\) may be replaced by sums over all integers in \([A,B]\) because the added even terms are exactly zero.

The cutoff
\[
Y_m=\frac{x^{.49}}m
\]
satisfies
\[
\frac{x^{.14}}{1.05}\le Y_m\le x^{.14}.
\]
Hence, for large \(x\),
\[
Y_m<P=x^{.16}<2P<V=x^{.24}.
\]
Moreover,
\[
P^2=x^{.32}>V.
\]
Thus every prime \(p\in(P,2P]\) appears as the divisor \(d=p\) in \(R_m\), while no \(p^k\), \(k\ge2\), for such a prime can occur in \(R_m\).

---

# 2. Legitimacy of the folded Type I comparison

The identity
\[
\kappa(n)=\frac{\log n}{\log x}
-\frac1{\log x}\sum_{\substack{d\mid n\\d\le V}}\Lambda(d)
\]
is split at \(Y_m\).

## 2.1 Smooth logarithmic term

For fixed \(m\), the parity result gives
\[
\sum_{n\in J}\frac{\log n}{\log x}w_{mn}
=
\sum_{A\le n\le B}\frac{\log n}{\log x}w_{mn}.
\]
Put
\[
F_m(t)=\sum_{A\le n\le t}w_{mn}.
\]
Every term has \(mn\in I\), so \(F_m(t)\) is covered by the Type I maximum for the actual row \(a=m\). With
\[
f(t)=\frac{\log t}{\log x},
\]
discrete partial summation gives
\[
\left|\sum_{A\le n\le B}f(n)w_{mn}\right|
\ll
\left(\sup_{[A,B]}f+\operatorname{Var}_{[A,B]}f\right)
\max_t|F_m(t)|.
\]
Here
\[
\sup f\ll1,\qquad
\operatorname{Var}f=\frac{\log(B/A)}{\log x}
=\frac{\log(5/4)}{\log x}\ll1.
\]
Also
\[
m\le1.05x^{.35}<x^{.49}.
\]
Summing over the admissible \(m\) is therefore dominated by the weighted Type I sum, since \(\tau(m)^B\ge1\).

## 2.2 Divisors \(d\le Y_m\)

If \(n\in J\) is odd and \(d\mid n\), then \(d\) is odd. Writing \(n=dk\), the quotient \(k\) is also odd, and
\[
\frac Ad\le k\le\frac Bd.
\]
The row is
\[
a=md\le mY_m=x^{.49}.
\]
The interval can be replaced by the full integer interval in \(k\): an even \(k\) makes \(mdk\) even, while
\[
mdk\in[.64x,.84x]\subset I,
\]
so the preceding power-of-two argument gives \(w_{mdk}=0\).

Different factorizations can produce the same row \(a=md\), but their total absolute coefficient is bounded by
\[
\frac1{\log x}
\sum_{\substack{md=a\\m\in[M,1.05M]\\d\le Y_m}}
|\mu(m)|\Lambda(d)
\le
\frac1{\log x}\sum_{d\mid a}\Lambda(d)
=
\frac{\log a}{\log x}
\le .49.
\]
This is bounded by the permitted divisor weight \(\tau(a)^B\). Each factorization may produce a different interval \([A/d,B/d]\), but the Type I maximum over arbitrary intervals dominates all of them.

Thus the smooth term and all \(d\le Y_m\) terms are Type I-affordable. The remaining column is exactly
\[
R_m(n)=\frac1{\log x}
\sum_{\substack{Y_m<d\le V\\d\mid n}}\Lambda(d),
\]
up to the known minus sign in the identity for \(\kappa\) and the outer factor \(\mu(m)\).

---

# 3. Exact odd progression counts and the bounded dual

Let \(n_0\) be the smallest odd integer in \(J\), so
\[
J=\{n_0+2r:0\le r<H\}.
\]
For every odd positive integer \(t\), the congruence
\[
t\mid n_0+2r
\]
selects exactly one residue class modulo \(t\), because \(2\) is invertible modulo \(t\). Hence
\[
\#\{n\in J:t\mid n\}=\frac Ht+O(1)
\]
and
\[
\beta_t:=\mathbb E_J1_{t\mid n}
=\frac1t+O(H^{-1}).
\]
For even \(t\), the indicator is identically zero on \(J\).

For each prime \(p\in(P,2P]\), define the exact empirical mean
\[
\alpha_p=\mathbb E_J1_{p\mid n}.
\]
Then
\[
\alpha_p=\frac1p+O(H^{-1}).
\]
Define
\[
D(n)=\sum_{P<p\le2P}\bigl(1_{p\mid n}-\alpha_p\bigr).
\]
Its centering is exact:
\[
\mathbb E_JD=0.
\]

The upper bound on the means requires no PNT:
\[
\sum_{P<p\le2P}\alpha_p
\ll
\sum_{P<p\le2P}\frac1p+\frac{\#\{p:P<p\le2P\}}H
\ll1,
\]
because there are \(O(P)\) integers in the band, \(1/p\le1/P\), and \(P/H=x^{-.49}\).

For fixed \(n\in J\), the number of distinct band primes dividing \(n\) is at most
\[
\frac{\log n}{\log P}
\le \frac{\log x}{.16\log x}+O(1)\ll1.
\]
Therefore
\[
\boxed{\|D\|_\infty\ll1.}
\]

---

# 4. Pairing with the complete actual column

Expansion gives
\[
\langle R_m,D\rangle_J
=
\frac1{\log x}
\sum_{P<p\le2P}
\sum_{\substack{Y_m<d\le V\\\Lambda(d)\ne0}}
\Lambda(d)
\left(
\beta_{\operatorname{lcm}(d,p)}-\beta_d\alpha_p
\right).
\]

Every \(d\) here is an odd prime power, since every \(n\in J\) is odd.

## 4.1 Diagonal

If \(d=p\), then
\[
\beta_{\operatorname{lcm}(p,p)}-\beta_p\alpha_p
=\alpha_p-\alpha_p^2.
\]
Now
\[
\frac1H\ll\frac1p
\]
because \(p/H\asymp x^{-.49}\). Thus, for sufficiently large \(x\),
\[
\frac1{2p}\le\alpha_p\le\frac2p,
\]
and, since \(p\) is large,
\[
\alpha_p-\alpha_p^2\ge\frac1{4p}.
\]
Consequently the diagonal is at least
\[
\frac1{4\log x}
\sum_{P<p\le2P}\frac{\log p}{p}.
\]
By the permitted PNT input,
\[
\sum_{P<p\le2P}\frac{\log p}{p}\asymp1,
\]
so the diagonal is
\[
\gg\frac1{\log x}.
\]

## 4.2 Complete off-diagonal sum

If \(d\ne p\), then \(d\) cannot be \(p^k\) with \(k\ge2\), because
\[
p^2>P^2>V.
\]
Thus \((d,p)=1\). Both are odd, so
\[
\beta_{dp}=\frac1{dp}+O(H^{-1}),
\]
while
\[
\beta_d\alpha_p
=
\left(\frac1d+O(H^{-1})\right)
\left(\frac1p+O(H^{-1})\right)
=
\frac1{dp}+O(H^{-1}).
\]
Therefore every off-diagonal covariance is \(O(H^{-1})\), uniformly.

Its complete absolute contribution is at most
\[
\ll
\frac1{H\log x}
\#\{p:P<p\le2P\}
\sum_{d\le V}\Lambda(d).
\]
Using only
\[
\#\{p:P<p\le2P\}\ll P
\]
and
\[
\sum_{d\le V}\Lambda(d)
\le\sum_{d\le V}\log d
\ll V\log V,
\]
this is
\[
\ll\frac{PV\log V}{H\log x}.
\]
Since \(\log V=.24\log x\),
\[
\frac{PV\log V}{H\log x}
\ll x^{.16+.24-.65}=x^{-.25}
=o(1/\log x).
\]
This includes every odd prime-power divisor in the actual \(R_m\); no term has been discarded.

Hence, uniformly in the chosen \(m\)-block,
\[
\boxed{\langle R_m,D\rangle_J\gg\frac1{\log x}.}
\]

---

# 5. Response of one interval-period atom

Let
\[
S=J\cap J_i,\qquad h=\#S.
\]
Then \(S\) is an interval of odd integers. Let
\[
B_K=\sum_{n\in S}K(n\bmod q).
\]

## 5.1 Odd \(q\), \(p\ne q\)

Because \(q\) is odd, the residues of odd \(n\) run through a complete residue system modulo \(q\) every \(q\) odd steps. Thus, with
\[
T_K=\sum_{r\bmod q}K(r),
\]
we have
\[
B_K=\frac hqT_K+O(q).
\]

Let
\[
h_p=\#\{n\in S:p\mid n\}.
\]
The same odd-progression count gives
\[
h_p=\frac hp+O(1).
\]
Writing \(n=pk\), the admissible \(k\)'s form an odd interval. Since \(p\ne q\) are odd primes, multiplication by \(p\) permutes residues modulo \(q\), and odd \(k\)'s again run through all residues modulo \(q\). Therefore
\[
A_{p,K}:=
\sum_{\substack{n\in S\\p\mid n}}K(n\bmod q)
=
\frac{h_p}{q}T_K+O(q).
\]
Since \(|T_K|\le q\),
\[
A_{p,K}-\frac1pB_K=O(q).
\]
Also
\[
\alpha_p=\frac1p+O(H^{-1})
\]
and \(|B_K|\le h\le H\), so
\[
\left|\left(\frac1p-\alpha_p\right)B_K\right|\ll1.
\]
Therefore
\[
\left|
\frac1H\sum_{n\in S}
K(n\bmod q)\bigl(1_{p\mid n}-\alpha_p\bigr)
\right|
\ll\frac qH.
\]

## 5.2 The period \(q=2\)

On odd \(n\),
\[
K(n\bmod2)=K(1)
\]
is constant, but the interval indicator remains nontrivial. Directly,
\[
h_p=\frac hp+O(1),\qquad
\alpha_p=\frac1p+O(H^{-1}),
\]
so
\[
|h_p-\alpha_p h|\ll1.
\]
Thus
\[
\left|
\frac1H\sum_{n\in S}
K(n\bmod2)\bigl(1_{p\mid n}-\alpha_p\bigr)
\right|
\ll\frac1H\ll\frac qH.
\]

## 5.3 Resonance \(p=q\)

If \(q\in(P,2P]\), then on \(q\mid n\),
\[
K(n\bmod q)=K(0).
\]
Let \(h_q=\#\{n\in S:q\mid n\}\). Then
\[
h_q=\frac hq+O(1).
\]
Using \(|K|\le1\),
\[
\begin{aligned}
\left|
\sum_{n\in S}K(n\bmod q)
\bigl(1_{q\mid n}-\alpha_q\bigr)
\right|
&\le h_q+\alpha_q h\\
&\ll \frac hq+1+\frac hH.
\end{aligned}
\]
After division by \(H\),
\[
\left|\left\langle 1_{J_i}K(\bmod q),D_q\right\rangle_J\right|
\ll\frac1q+\frac1H
\ll\frac1P.
\]
If \(q\notin(P,2P]\), there is no resonant band prime.

## 5.4 Sum over all band primes

There are \(O(P)\) band primes. Therefore, for every prime \(q\le x^{.30}\),
\[
\boxed{
\left|
\left\langle
1_{J_i}K(\cdot\bmod q),D
\right\rangle_J
\right|
\ll
\frac1P+\frac{Pq}{H}.
}
\]
This is uniform in the interval, the bounded kernel, and \(q\). Repeated periods cause no issue because each repeated atom is charged separately.

The sharper reparametrization is important: a direct combined period \(pq\) would give the weaker total error \(O(P^2q/H)\). Even that remains sufficient because
\[
2(.16)+.30=.62<.65.
\]
The refined exponent is
\[
.16+.30-.65=-.19.
\]

---

# 6. Charge lower bound

Suppose
\[
g_m(n)=c_0+\sum_i a_i1_{n\in J_i}K_i(n\bmod q_i)
\]
satisfies
\[
\mathbb E_J|R_m-g_m|\le\log^{-3}x.
\]
Because \(\mathbb E_JD=0\),
\[
\langle c_0,D\rangle_J=0.
\]
Since \(\|D\|_\infty\ll1\),
\[
|\langle R_m-g_m,D\rangle_J|\ll\log^{-3}x.
\]
For every atom,
\[
\frac1P+\frac{Pq_i}{H}
\ll
x^{-.16}+x^{.16+.30-.65}
=
x^{-.16}+x^{-.19}
\ll x^{-.16}.
\]
Therefore
\[
|\langle g_m,D\rangle_J|
\ll x^{-.16}\sum_i|a_i|.
\]
Combining this with the positive pairing gives
\[
\frac{c}{\log x}
\le
\frac{C}{\log^3x}
+
Cx^{-.16}\sum_i|a_i|.
\]
For sufficiently large \(x\), the first error is at most half the main term, and hence
\[
\boxed{\sum_i|a_i|\gg\frac{x^{.16}}{\log x}.}
\]
The constants are uniform in \(m\), so this holds for every odd squarefree row in the selected block, even when every row is allowed its own constants, intervals, kernels, periods, coefficients, and repeated periods.

---

# 7. Separate general-\(N\) absolute cleanup

This part is auxiliary and is not used in the norm theorem.

Let
\[
|w_h|\ll W:=\log^{L+O(1)}x.
\]
There are \(O(M)\) admissible \(m\), and \(MH\asymp x\). For every \(d\),
\[
\#\{n\in J:d\mid n\}\le\frac Hd+1.
\]

## 7.1 Reciprocal prime-power tail

Set
\[
Z=\frac{x^{.14}}{1.05},
\]
so \(Y_m\ge Z\). Consider
\[
T(Z,V)=
\sum_{\substack{k\ge2\\Z<p^k\le V}}\frac{\log p}{p^k}.
\]

This tail can be proved without PNT.

If \(p>\sqrt Z\), then
\[
\sum_{k\ge2}\frac{\log p}{p^k}
\ll\frac{\log p}{p^2},
\]
and summing over all integers gives
\[
\sum_{p>\sqrt Z}\frac{\log p}{p^2}
\le
\sum_{n>\sqrt Z}\frac{\log n}{n^2}
\ll\frac{\log Z}{\sqrt Z}.
\]

If \(p\le\sqrt Z\), let \(k_0\ge3\) be the least exponent with \(p^{k_0}>Z\). Then
\[
\sum_{\substack{k\ge k_0}}\frac{\log p}{p^k}
\ll\frac{\log p}{Z}.
\]
Therefore, trivially,
\[
\sum_{p\le\sqrt Z}\frac{\log p}{Z}
\ll\frac{\sqrt Z\log Z}{Z}
=\frac{\log Z}{\sqrt Z}.
\]
Hence
\[
\boxed{
T(Z,V)\ll\frac{\log Z}{\sqrt Z}.
}
\]
This is slightly sharper than the candidate's displayed bound
\[
T(Z,V)\ll Z^{-1/2}\log Z+\frac{\log V}{Z}.
\]

If one follows that two-term estimate literally, the second term contributes
\[
\frac{W}{\log x}MH\frac{\log V}{Z}
\ll Wx^{1-.14}
=Wx^{.86}.
\]
The candidate omitted this line. It is smaller than the retained \(Wx^{.93}\), so the final conclusion remains correct. No extra fixed logarithm is needed; even a cruder estimate with one would still be harmless.

Also,
\[
\sum_{\substack{k\ge2\\p^k\le V}}\log p
\ll\sqrt V\log V.
\]
Indeed, for each \(k\), \(p\le V^{1/k}\), and
\[
\sum_{p\le V^{1/k}}\log p
\le V^{1/k}\log V.
\]
The \(k=2\) term is \(\ll\sqrt V\log V\), while the remaining terms are
\[
\ll V^{1/3}\log^2V\ll\sqrt V\log V.
\]

Thus the total absolute contribution of prime powers \(p^k\), \(k\ge2\), is
\[
\ll
\frac W{\log x}
\left(
MH\frac{\log Z}{\sqrt Z}
+
M\sqrt V\log V
\right).
\]
Since \(\log Z\asymp\log x\),
\[
\frac{MH\log Z}{\sqrt Z\log x}
\ll xZ^{-1/2}\ll x^{.93},
\]
and
\[
\frac{M\sqrt V\log V}{\log x}
\ll x^{.35+.12}=x^{.47}.
\]
Therefore
\[
\boxed{
E_{\rm pp}\ll W(x^{.93}+x^{.47})\ll Wx^{.93}
=o\!\left(\frac{x}{\log^A x}\right)
}
\]
for every fixed \(A\).

## 7.2 Prime divisors \(d=p\mid N\)

For \(p\mid N\) and \(p>Z\),
\[
\sum_{p\mid N}\log p\le\log N\ll\log x.
\]
The corresponding absolute contribution is
\[
\ll
\frac W{\log x}
\sum_m
\sum_{\substack{p\mid N\\p>Z}}
\log p\left(\frac Hp+1\right).
\]
Hence
\[
\ll
\frac W{\log x}
\left(
MH\frac1Z\sum_{p\mid N}\log p
+
M\sum_{p\mid N}\log p
\right)
\ll
W\left(\frac{x}{Z}+M\right).
\]
Since \(Z\asymp x^{.14}\),
\[
\boxed{
E_{p\mid N}\ll W(x^{.86}+x^{.35})\ll Wx^{.86}.
}
\]

This removes only the large prime powers and the large prime divisors of \(N\) in this subrange. It does not discard small primes at a moving exponent. At general \(N\), the power-of-two identity for even \(n\) is unavailable, so the parity extension in the Type I fold cannot be repeated.

---

# 8. Exponent ledger

| Quantity | Exponent or inequality | Consequence |
|---|---:|---|
| \(U=V\) | \(.24\) | hard cutoff |
| \(M\) | \(.35\) | \(M>U\), \(M<x^{.76}\) |
| \(H\) | \(.65\) | odd interval length |
| \(Y_m\) | \(.14\) | below test band |
| \(P\) | \(.16\) | test-prime scale |
| \(2P\) | \(.16\) | \(2P<V\) |
| \(P^2\) | \(.32\) | \(P^2>V\) |
| Type I row cap | \(.49\) | \(md\le x^{.49}\) for \(d\le Y_m\) |
| \(mP\) | \(\ge .51\) | natural prime rows exceed Type I cap |
| \(m\sqrt P\) | \(\le .43\) | below \(x^{1/2}\) |
| \(u+\lambda/2\) | \(.35+.08=.43\) | source region has margin \(.07\) |
| \(q_{\max}\) | \(.30\) | norm-test superset |
| \(Pq_{\max}/H\) | \(.16+.30-.65=-.19\) | refined atom error |
| \(P^2q_{\max}/H\) | \(.32+.30-.65=-.03\) | crude fallback |
| \(PV/H\) | \(.16+.24-.65=-.25\) | off-diagonal pairing error |
| \(xZ^{-1/2}\) | \(1-.07=.93\) | reciprocal prime-power tail |
| \(x/Z\) | \(1-.14=.86\) | omitted two-term-tail contribution |
| \(M\sqrt V\) | \(.35+.12=.47\) | prime-power floor term |

The range \(m>x^{1/2}\) is outside the row interface considered here and is not addressed.

---

# 9. Triangle-cost arithmetic only

For the natural band \(q\asymp P=x^{.16}\),
\[
.35+\frac{.16}{2}=.43<.5,
\]
so the source's stated region condition is satisfied. This audit does not prove the source estimate.

Even granting an estimate
\[
O_A(x/\log^A x)
\]
for each individual period, there are
\[
\asymp \frac P{\log P}\asymp\frac{x^{.16}}{\log x}
\]
band primes. Summing by the triangle gives
\[
O_A\!\left(\frac{x^{1.16}}{\log^{A+1}x}\right),
\]
which cannot become \(O(x/\log^C x)\) by choosing a fixed \(A\). The normalized total weight
\[
\sum_{P<p\le2P}\frac{\Lambda(p)}{\log x}
\asymp\frac P{\log x}
\]
gives the same obstruction.

Likewise,
\[
\sum_{P<p\le2P}\frac1p\asymp\frac1{\log x},
\]
so a principal mismatch
\[
O\!\left(\frac{x\log^C x}{q}\right)
\]
sums to
\[
O(x\log^{C-1}x),
\]
not an arbitrary logarithmic saving.

For the optional GRH bookkeeping, if one divisibility column costs
\[
M\sqrt x\,\log^C x=x^{.85}\log^C x,
\]
then multiplying by the normalized number of band-prime columns gives
\[
x^{.85}\log^C x\cdot\frac{x^{.16}}{\log x}
=
x^{1.01}\log^{C-1}x.
\]
This is not below \(x\). This is only a triangle-cost comparison, not a lower bound on the signed sum and not a proof or disproof of the GRH-character estimate.

---

# 10. Scope and self-audit

## What is proved

For \(N=2^j\) and every odd squarefree \(m\in[x^{.35},1.05x^{.35}]\):

1. The physical even-\(n\) terms vanish exactly.
2. The smooth and \(d\le Y_m\) pieces fold into the stated Type I estimate.
3. The complete actual remaining column satisfies
   \[
   \langle R_m,D\rangle_J\gg1/\log x.
   \]
4. The dual is uniformly bounded.
5. Every allowed interval-period atom, including \(q=2\) and resonance, has the claimed response.
6. Mean absolute error \(\log^{-3}x\) forces charge
   \[
   \gg x^{.16}/\log x.
   \]

## What is not proved

- No lower bound on
  \[
  \sum_m\mu(m)\sum_nR_m(n)w_{mn}.
  \]
- No obstruction to cancellation across rows or across primes.
- No obstruction to using the actual Möbius signs.
- No obstruction to a \(w\)-weighted fit or to savings special to a particular atom.
- No disproof of any individual single-period estimate.
- No result for arbitrary Type II sums or for the full \(m>x^{1/2}\) range.
- No resolution of the parent \(G(1)\), and no numerical claim for any \(G(a)\).

## Short self-audit

- All progression counts were made on the finite odd interval, with endpoint error \(O(1)\) before normalization and \(O(H^{-1})\) afterward.
- The empirical mean in \(D\) is over all of \(J\), not over \(J_i\); the replacement error is \(O(1)\) before dividing by \(H\).
- The resonance \(p=q\) was separated; it supplies the \(1/P\) term.
- \(q=2\) was handled separately; no periodic-residue argument modulo \(2\) was misused on odd integers.
- The off-diagonal sum includes every prime-power divisor in the actual \(R_m\).
- The only PNT input in the norm proof is the permitted diagonal estimate
  \(\sum_{P<p\le2P}(\log p)/p\asymp1\).
- The general-\(N\) prime-power tail was proved directly, not imported. The candidate's omitted \(x^{.86}\) bookkeeping term is harmless and does not affect the valid norm conclusion.
