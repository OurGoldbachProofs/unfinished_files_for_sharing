## Verdict and scope

The proposed dual survives the audit. In the specified admissible subregion, uniformly for every odd squarefree \(m\in[M,1.05M]\),

\[
\langle R_m,D\rangle_J\gg \frac1{\log x},
\qquad
\|D\|_\infty\ll1,
\]

and every permitted interval-period atom satisfies

\[
\left|\left\langle 1_{J_i}K_i(\bmod q_i),D\right\rangle_J\right|
\ll \frac1P+\frac{Pq_i}{H}.
\]

Consequently, an approximation to the actual \(R_m\) with

\[
\frac1H\sum_{n\in J}|R_m(n)-g_m(n)|\le \log^{-3}x
\]

must have atom charge

\[
\sum_i|a_i|\gg \frac{x^{.16}}{\log x}.
\]

Thus no polylog atom budget is possible for this particular approximation bridge, even allowing each row its own constants, intervals, periods and kernels. This is a lower bound on the cost of representing \(R_m\) in the stated norm. It is **not** a lower bound on the original signed bilinear sum, and it does not rule out cancellation across \(m\), across primes, or through the actual \(\mu(m)\) signs.

The all-even parent \(G(1)\) remains **OPEN**, and no numerical value of the parent parameter \(a\) follows from this restricted test.

---

## 1. Exact support, parity, and endpoint audit

Put

\[
N=2^j,\qquad x=N/2,\qquad M=x^{.35},
\]
\[
A=.64\,x/M=.64x^{.65},\qquad B=.80\,x/M=.80x^{.65}.
\]

The finite odd interval is

\[
J=\{n\in\mathbb Z_{\rm odd}:A\le n\le B\}.
\]

Writing odd integers as \(n=2r+1\), its exact cardinality is

\[
H=
\max\!\left(
0,\,
\left\lfloor\frac{B-1}{2}\right\rfloor
-\left\lceil\frac{A-1}{2}\right\rceil+1
\right),
\]

hence

\[
H=\frac{B-A}{2}+O(1)=.08x^{.65}+O(1).
\]

All subsequent floor errors are \(O(1)\); no endpoint asymptotic is being hidden.

For \(m\in[M,1.05M]\) and \(n\in J\),

\[
.64x\le mn\le 1.05\cdot.80x=.84x.
\]

Therefore

\[
mn\in[.64x,.84x]\subset(x/2,x]=I.
\]

This also gives strict separation from both endpoints of \(I\).

### Even \(n\)

Since \(m\) is odd, \(n\) even implies \(h=mn\) even. Therefore \((h,N)>1\), so the mask in \(b_h^*\) vanishes. Moreover,

\[
N-h\in[.58N,.68N]\subset(N/2,N).
\]

The only even integers with nonzero von Mangoldt function are powers of \(2\), and there is no power of \(2\) strictly between the consecutive powers \(N/2\) and \(N\). Hence

\[
\Lambda(N-h)=0.
\]

Thus for even \(n\),

\[
w_{mn}=0.
\]

For odd \(n\), \(mn\) is odd and hence coprime to \(N=2^j\), so the mask is genuinely active. Therefore, for fixed odd \(m\), sums over the odd \(J\) can be replaced by sums over all integers in \([A,B]\) without losing any nonzero terms. This is an exact identity, not an assumption.

### Test band

For the chosen \(m\)-block,

\[
Y_m=\frac{x^{.49}}m\in
\left[\frac{x^{.14}}{1.05},x^{.14}\right].
\]

Hence, for sufficiently large \(x\),

\[
Y_m<P=x^{.16}<2P<V=x^{.24}.
\]

Also,

\[
P^2=x^{.32}>V.
\]

Thus every prime \(p\in(P,2P]\) occurs as a divisor \(d=p\) in \(R_m\), while no \(p^k\), \(k\ge2\), for such a prime can occur in the range \(d\le V\).

---

## 2. Folding the Type I pieces

The identity

\[
\kappa(n)
=
\frac{\log n}{\log x}
-\frac1{\log x}\sum_{\substack{d\mid n\\d\le V}}\Lambda(d)
\]

splits into the smooth logarithmic term, divisors \(d\le Y_m\), and the stated hard column

\[
R_m(n)=\frac1{\log x}
\sum_{\substack{Y_m<d\le V\\d\mid n}}\Lambda(d).
\]

### Smooth logarithmic term

For fixed \(m\), the parity audit permits replacement of the odd interval by the full integer interval:

\[
\sum_{n\in J}\log n\,w_{mn}
=
\sum_{A\le n\le B}\log n\,w_{mn}.
\]

Let

\[
F_m(t)=\sum_{A\le n\le t}w_{mn}.
\]

Since \(h=mn\in I\) throughout the interval, the Type I hypothesis bounds every such prefix sum. Discrete partial summation with

\[
f(t)=\frac{\log t}{\log x}
\]

gives

\[
\left|\sum_{A\le n\le B}f(n)w_{mn}\right|
\ll
\left(\sup_{[A,B]}f+\operatorname{Var}_{[A,B]}f\right)
\max_t|F_m(t)|.
\]

Here

\[
\sup f\ll1,\qquad
\operatorname{Var}f
=\frac{\log(B/A)}{\log x}
=\frac{\log(5/4)}{\log x}\ll1.
\]

Thus the logarithmic piece is bounded by the Type I maximum for the actual row \(a=m\). Since

\[
m\le1.05x^{.35}\le x^{.49}
\]

for large \(x\), it is covered by the stated Type I estimate.

### Divisors \(d\le Y_m\)

If \(d\mid n\) with \(n\) odd, then \(d\) is odd. Write \(n=dk\), so \(k\) is odd. The cutoff gives

\[
a=md\le mY_m=x^{.49}.
\]

The interval in \(k\) is exactly

\[
\frac A d\le k\le\frac B d.
\]

It can be replaced by the full integer interval because even \(k\) make \(ak=mdk\) even, and those \(w_{ak}\) vanish by the preceding power-of-two audit. Every such \(ak\) remains in \(I\), since \(dk\in[A,B]\) and \(m\in[M,1.05M]\).

Different factorizations \(a=md\) may occur. Their total absolute coefficient is bounded by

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

Thus divisor multiplicity is absorbed exactly, with no extra divisor power. Each factorization may have a different interval \(J/d\), but the Type I maximum over intervals dominates each one. Hence this entire \(d\le Y_m\) block is bounded by a constant multiple of

\[
\sum_{a\le x^{.49}}\tau(a)^B
\max_{\mathcal J}
\left|\sum_{\substack{ak\in I\\k\in\mathcal J}}w_{ak}\right|.
\]

Therefore the smooth term and all \(d\le Y_m\) terms are Type I-affordable. The remaining column is precisely \(R_m\), up to the overall sign from \(\kappa\) and the factor \(\mu(m)\).

---

## 3. The dual has bounded norm

For \(p\in(P,2P]\), define the exact empirical mean

\[
\alpha_p
=
\mathbb E_J1_{p\mid n}
=
\frac1H\#\{n\in J:p\mid n\}.
\]

Since \(J\) is an odd interval and \(p\) is odd, enumeration of \(J\) as \(n_0+2r\) gives one residue class modulo \(p\). Hence

\[
\alpha_p=\frac1p+O\!\left(\frac1H\right),
\]

uniformly in the band. Set

\[
D(n)=\sum_{P<p\le2P}\bigl(1_{p\mid n}-\alpha_p\bigr).
\]

The centering is exact:

\[
\mathbb E_JD=0.
\]

Also,

\[
\sum_{P<p\le2P}\alpha_p\ll
\sum_{P<p\le2P}\frac1p+\frac{\pi(2P)}H\ll1.
\]

For any \(n\in J\), the number of distinct primes in the band dividing \(n\) is at most

\[
\frac{\log n}{\log P}
\le \frac{\log x}{.16\log x}+O(1)\ll1.
\]

Therefore

\[
\boxed{\|D\|_\infty\ll1.}
\]

No PNT is needed for this upper bound.

---

## 4. Pairing with the actual \(R_m\)

For odd \(r\), write

\[
\beta_r=\mathbb E_J1_{r\mid n}.
\]

The odd-residue progression argument gives

\[
\beta_r=\frac1r+O\!\left(\frac1H\right).
\]

For even \(r\), the indicator is identically zero on \(J\).

The von Mangoldt function is supported on prime powers. If \(d\) is an odd prime power in \((Y_m,V]\) and \(p\in(P,2P]\), then:

- \(d=p\) is the diagonal term;
- \(d=p^k\), \(k\ge2\), is impossible because \(p^2>P^2>V\);
- otherwise \(d=\ell^k\) with \(\ell\ne p\), so \((d,p)=1\);
- even prime powers contribute zero because every \(n\in J\) is odd.

Thus

\[
\langle R_m,D\rangle_J
=
\frac1{\log x}
\sum_{P<p\le2P}
\sum_{\substack{Y_m<d\le V\\\Lambda(d)\ne0}}
\Lambda(d)
\bigl(\beta_{\operatorname{lcm}(d,p)}-\beta_d\alpha_p\bigr).
\]

### Diagonal contribution

For \(d=p\),

\[
\beta_p-\beta_p^2=\alpha_p-\alpha_p^2.
\]

Since \(p/H=x^{-.49+o(1)}\), the floor error is much smaller than \(1/p\). For large \(x\),

\[
\alpha_p-\alpha_p^2\ge \frac1{4p},
\]

say. Therefore

\[
\frac1{\log x}
\sum_{P<p\le2P}
\log p\,(\alpha_p-\alpha_p^2)
\ge
\frac1{4\log x}
\sum_{P<p\le2P}\frac{\log p}{p}.
\]

By the permitted PNT input,

\[
\sum_{P<p\le2P}\frac{\log p}{p}\asymp1,
\]

so the diagonal contribution is \(\gg1/\log x\).

### Full off-diagonal floor error

For odd coprime \(d,p\),

\[
\beta_{dp}=\frac1{dp}+O(H^{-1}),
\]
\[
\beta_d\alpha_p
=
\left(\frac1d+O(H^{-1})\right)
\left(\frac1p+O(H^{-1})\right)
=
\frac1{dp}+O(H^{-1}).
\]

Thus every off-diagonal covariance is \(O(H^{-1})\), uniformly. Its total absolute contribution is bounded by

\[
\ll
\frac1{H\log x}
\#\{p:P<p\le2P\}
\sum_{d\le V}\Lambda(d).
\]

Using the elementary bound

\[
\sum_{d\le V}\Lambda(d)
\le \sum_{d\le V}\log d
\ll V\log V
\]

and \(\#\{p:P<p\le2P\}\ll P\),

\[
\text{off-diagonal error}
\ll
\frac{PV\log V}{H\log x}
\ll
x^{.16+.24-.65}
=x^{-.25}.
\]

This is \(o(1/\log x)\). Consequently, uniformly in \(m\),

\[
\boxed{\langle R_m,D\rangle_J\ge \frac{c}{\log x}}
\]

for some absolute \(c>0\) and all sufficiently large \(x\).

This calculation includes every prime-power divisor in the actual \(R_m\); no prime-power term was silently discarded.

---

## 5. Correlation with one interval-period atom

Let

\[
S=J\cap J_i,
\qquad h=\#S.
\]

Because both are intervals, \(S\) is again an interval of odd integers. Put

\[
B_K=\sum_{n\in S}K(n\bmod q).
\]

For \(p\ne q\), let

\[
A_{p,K}=\sum_{\substack{n\in S\\p\mid n}}K(n\bmod q).
\]

### Odd \(q\), \(p\ne q\)

The \(p\)-multiples in \(S\) are \(n=pk\), with \(k\) odd. These \(k\)'s form an odd interval. Since \(p\) and \(q\) are distinct odd primes, the sequence

\[
K(pk\bmod q)
\]

over odd \(k\) runs through a complete residue system modulo \(q\) every \(q\) odd steps. If

\[
T_K=\sum_{r\bmod q}K(r),
\]

then

\[
B_K=\frac hqT_K+O(q),
\]
\[
A_{p,K}=\frac{h_p}{q}T_K+O(q),
\qquad
h_p=\frac hp+O(1).
\]

Therefore

\[
A_{p,K}-\frac1pB_K=O(q).
\]

The empirical mean is over \(J\), not \(S\), but

\[
\alpha_p=\frac1p+O(H^{-1})
\]

and \(|B_K|\le h\le H\), so replacing \(1/p\) by \(\alpha_p\) costs only \(O(1)\). Hence, for every \(p\ne q\),

\[
\left|
\frac1H
\sum_{n\in S}K(n\bmod q)
\bigl(1_{p\mid n}-\alpha_p\bigr)
\right|
\ll \frac qH.
\]

There is no factor \(p\) in this error.

### The case \(q=2\)

On odd \(n\), \(K(n\bmod2)=K(1)\) is constant, but the interval indicator is not. This atom is not discarded. Directly,

\[
h_p=\frac hp+O(1),\qquad
\alpha_p=\frac1p+O(H^{-1}),
\]

so the same bound holds with \(q=2\).

### Resonance \(p=q\)

If \(q\in(P,2P]\), then on \(q\mid n\),

\[
K(n\bmod q)=K(0).
\]

Thus

\[
\left|
\frac1H
\sum_{n\in S}K(n\bmod q)
\bigl(1_{q\mid n}-\alpha_q\bigr)
\right|
\ll \frac1q+\frac1H
\ll \frac1P.
\]

If \(q\) is not in the prime band, there is no resonant term.

### Global sum over \(p\)

There are \(O(P)\) primes in the band, so for every prime \(q\le x^{.30}\),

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

This is uniform in the interval, the bounded kernel \(K\), and \(q\). Repeated periods cause no issue: every repeated atom is charged separately.

A direct combined-modulus count would have period \(pq\) and would give the weaker error \(O(P^2q/H)\). The requested exponent check is

\[
2(.16)+.30=.62<.65,
\]

so even that crude error is

\[
\frac{P^2q}{H}\ll x^{-.03}.
\]

It would still suffice to rule out a polylog budget, but the \(p\)-multiple reparametrization gives the sharper \(Pq/H\) bound.

---

## 6. Lower bound on the atom budget

Let

\[
g_m(n)=c_0+\sum_{i=1}^r a_i1_{n\in J_i}K_i(n\bmod q_i)
\]

be any allowed approximant, with \(q_i\le x^{.30}\), and suppose

\[
\mathbb E_J|R_m-g_m|\le\log^{-3}x.
\]

Because \(\mathbb E_JD=0\), the constant \(c_0\) has zero pairing. Since \(\|D\|_\infty\ll1\),

\[
|\langle R_m-g_m,D\rangle_J|
\ll \log^{-3}x.
\]

For every atom,

\[
\frac1P+\frac{Pq_i}{H}
\ll x^{-.16}+x^{.16+.30-.65}
=x^{-.16}+x^{-.19}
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

For sufficiently large \(x\),

\[
\boxed{
\sum_i|a_i|\gg \frac{x^{.16}}{\log x}.
}
\]

This holds for every \(m\) in the selected block. Allowing row-dependent constants, kernels, intervals, coefficients and repeated periods does not change it.

The exponent \(.16\) is also the natural scale of the number of primes in \((P,2P]\), namely \(P/\log P\), although the result is a bound on total absolute coefficient charge, not an assertion that every representation must literally use one atom per prime.

---

## 7. Separate general-\(N\) absolute cleanup

This is not needed for the power-of-two norm argument, but it clarifies what can and cannot be discarded crudely at general even \(N\).

Use the stipulated bound

\[
|w_h|\ll W:=\log^{L+O(1)}x.
\]

For any positive \(d\),

\[
\#\{n\in J:d\mid n\}\le \frac Hd+1.
\]

There are \(O(M)\) admissible \(m\), and \(MH\asymp x\).

### Prime powers \(d=p^k\), \(k\ge2\)

Throughout the block,

\[
d>Y_m\ge Z:=x^{.14}/1.05.
\]

Since \(\Lambda(p^k)=\log p\),

\[
\sum_{\substack{k\ge2\\Z<p^k\le V}}\frac{\log p}{p^k}
\ll Z^{-1/2}\log Z+\frac{\log V}{Z}.
\]

Also,

\[
\sum_{\substack{k\ge2\\p^k\le V}}\log p
\ll \sqrt V\log V.
\]

Consequently, the total absolute contribution of these prime powers is

\[
\ll
\frac{W}{\log x}
\left(
MH\,Z^{-1/2}\log Z
+
M\sqrt V\log V
\right)
\ll
W\left(x^{.93}+x^{.47}\right).
\]

This is \(o(x/\log^A x)\) for every fixed \(A\). Thus all \(p^k\), \(k\ge2\), in this subrange are removable by a crude absolute estimate, independently of \(N\).

### Prime divisors \(d=p\mid N\)

If \(p\mid N\) and \(p\in(Y_m,V]\), then \(p>Z\). Since the product of the distinct primes dividing \(N\) divides \(N\),

\[
\sum_{p\mid N}\log p\le\log N\ll\log x.
\]

The total absolute contribution is therefore

\[
\ll
\frac{W}{\log x}
\left(
MH\sum_{\substack{p\mid N\\p>Z}}\frac{\log p}{p}
+
M\sum_{\substack{p\mid N\\p>Z}}\log p
\right)
\ll
W\left(\frac{x}{Z}+M\right)
\ll W x^{.86}.
\]

Thus prime \(d\mid N\) in this range are also absolutely removable.

No corresponding claim is being made for the remaining prime divisors \(p\nmid N\). Those are the genuine moving-period columns, and the norm test deliberately retains them. In particular, no small-prime estimate at a moving exponent has been assumed.

At a general \(N\), the power-of-two identity \(w_{mn}=0\) for even \(n\) is unavailable, so the parity extension used in the Type I folding cannot be repeated silently.

---

## 8. Exponent ledger

| Quantity | Exponent / inequality | Consequence |
|---|---:|---|
| \(U=V\) | \(.24\) | fixed throughout |
| \(M\) | \(.35\) | \(M>U\), and \(M<x^{.76}\) |
| \(Y_m\) | \(.14\) | below the test band |
| \(P\) | \(.16\) | \(P>Y_m\) |
| \(2P\) | \(.16\) | \(2P<V\) |
| \(P^2\) | \(.32\) | \(P^2>V\), no resonant \(p^2\) in \(R_m\) |
| \(H\) | \(.65\) | size of the odd \(n\)-interval |
| Type I row cap | \(.49\) | rows \(md\) with \(d\le Y_m\) fit |
| \(mP\) | \(.51\) | prime rows \(mp\) exceed the Type I cap |
| \(m\sqrt P\) | \(.43\) | below \(x^{1/2}\) |
| \(u+\lambda/2\) | \(.35+.08=.43\) | admitted with fixed positive margin |
| Largest norm period | \(.30\) | allowed in the superset norm test |
| \(Pq_{\max}/H\) | \(.16+.30-.65=-.19\) | refined atom correlation |
| \(P^2q_{\max}/H\) | \(.32+.30-.65=-.03\) | crude combined-period fallback |
| \(PV/H\) | \(.16+.24-.65=-.25\) | off-diagonal pairing error |
| \(M\sqrt V\) | \(.47\) | prime-power floor term |
| \(Z^{-1/2}\) | \(-.07\) | reciprocal prime-power tail |

The full range \(m>x^{1/2}\) is outside the row interface used here; this test says nothing about it.

---

## 9. Comparison with the proposed per-prime estimates

For the natural band \(q\asymp P=x^{.16}\), the source condition is satisfied:

\[
.35+\frac{.16}{2}=.43<.5.
\]

However, individual estimates for single periods do not automatically give an affordable triangle:

- There are \(\asymp P/\log P=x^{.16}/\log x\) primes in the band.
- If each period contributes \(O_A(x/\log^A x)\), summing by the triangle gives
  \[
  O_A\!\left(\frac{xP}{\log^{A+1}x}\right),
  \]
  which is not \(O(x/\log^C x)\) for any fixed \(A\).
- The provisional mismatch
  \[
  O\!\left(\frac{x\log^C x}{q}\right)
  \]
  sums over the band to
  \[
  x\log^C x\sum_{P<p\le2P}\frac1p
  \asymp x\log^{C-1}x,
  \]
  not an arbitrary logarithmic saving.

The optional direct-GRH bookkeeping has the same issue. If one divisibility column costs

\[
M\sqrt x\,\log^C x=x^{.85}\log^C x
\]

and the normalized weighted number of band-prime columns is

\[
\sum_{P<p\le2P}\frac{\Lambda(p)}{\log x}
\asymp \frac P{\log x},
\]

then the triangle cost is

\[
x^{.85}\frac{x^{.16}}{\log x}\log^C x
=
x^{1.01}\log^{C-1}x,
\]

which is not below \(x\). Without the \(1/\log x\) normalization, it is \(x^{1.01}\log^C x\). This is only a triangle-cost comparison, not a lower bound on the signed sum.

---

## 10. What is and is not proved

### Proved

For the admissible \(N=2^j\) subsequence and every \(m\) in the chosen block:

1. The Type I folding of the smooth term and all \(d\le Y_m\) terms is valid, including variable cutoffs, intervals \(J/d\), divisor multiplicity, and partial summation.
2. The actual hard column \(R_m\), including all its prime-power terms, has
   \[
   \langle R_m,D\rangle_J\gg1/\log x.
   \]
3. The dual is uniformly bounded.
4. The requested interval-atom estimate is true uniformly over all allowed kernels and periods.
5. No approximation of \(R_m\) to mean absolute error \(\log^{-3}x\) can have polylog atom charge; the quantitative lower bound is \(x^{.16}/\log x\).

### Not proved

1. No lower bound is obtained for
   \[
   \sum_m\mu(m)\sum_nR_m(n)w_{mn}.
   \]
   The factors \(\mu(m)\) and \(w_{mn}\) may still produce signed cancellation.
2. No individual single-period estimate is disproved.
3. No direct estimate using the actual Möbius signs, a weighted fit across the prime sequence, or cancellation across primes is ruled out.
4. No claim is made for arbitrary Type II sums or for the full \(m>x^{1/2}\) range.
5. The source’s proposed analytic estimates, especially uniform estimates for moving \(\lambda\) near zero, remain unproved here.
6. Nothing numerical about the parameter in \(G(1)\) follows.
