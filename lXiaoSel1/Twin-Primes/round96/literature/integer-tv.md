# R96-L2 · Integer markers: a signed quotient profile and a positive two-layer envelope

## 1. What is conditioned on

This is an internal paper estimate. Keep one shift \(h=2\) or \(-2\) fixed,
\[
 L=\log X,\quad H=\mathfrak S X/L^2,\quad \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\qquad
 [f]=H^{-1}\sum_{X<n\le2X} f(n)1_{\mathbb P}(n+h)
\]
(products indexed by p are over primes). For **any odd integer** A, let
\[
 x=\log_X A,\qquad S(A)=\prod_{p\mid A}(p-1)/(p-2),\qquad
 M_A=\frac{S(A)}{A(1-x)},\qquad
 [f]_A=[1_{A\mid n}f(n/A)].
\]
The argument of f will be denoted by m. In particular \(A\mid n\) does **not** require \((A,m)=1\), and no multiplicative condition on A is required. Choose one set of inputs:

| mode | \(\xi\) in \(1\le A\le X^\xi\) | primary input for (1) |
|---|---|---|
| M | 1/21 | [Maynard I, v2, Thm 1.1, p. 3](https://arxiv.org/pdf/2006.06572v2#page=3) |
| I | 1/19 | [Li v2, Thm 1.1 (I), (7)](https://arxiv.org/html/2611.29075v2#S1.SS2) |
| II | 1/15 | [Li v2, Thm 1.1 (II), (8)](https://arxiv.org/html/2611.29075v2#S1.SS2) |

See [L1](two-sides.md) for the preprint status and upstream references of I and II. In II only bilinear errors are available. Let \(0\le b_A\le1\) be **arbitrary** with \(\sum b_A M_A=O(1)\). These tests include individual moving bands of primes, products of any fixed number of primes in fixed positive exponent bands and, e.g., all odd integers in one dyad, with any subset retained. Indeed \(S(A)=\sum_{d\mid A}\mu^2(d)\prod_{p\mid d}(p-2)^{-1}\) gives a bounded mean on dyads. For all A at once divide by \(1+\sum M_A=O(L)\). These are total variation estimates, not relative control of the rarest individual rows.

For \(1/3\le v\le1/2\), set
\(R_v(m)=\sum_{d\mid m}\mu(d)(v-\log_m d)_+\),
\(T_v(m)=\sum_{d\mid m}\mu(d)(v-\log_m d)_+^2\),
\(F=4T_{1/2}\). Then
\[
 \sum_A b_A\sup_v\left(\left|[R_v]_A-M_A\right|
             +\left|[T_v]_A-2vM_A\right|\right)=o(1).                 \tag{1}
\]
In particular even the cutoff in each row can be chosen after observing the data. A different, nonnegative price follows from (1) and the earlier compact product and upper sieve inputs:
\[
 Z(m)=1_{\mathbb P}(m)+
       \sum_{\substack{qr=m,\ q<r\\q,r\ \rm prime}}2\log_m q,
 \quad
 \sum_A b_A\left([Z]_A-D(x)M_A\right)_+=o(1),
 \qquad D(x)=.55(4.563423663)+.9\frac{1-x}{.6-x}+.028357322<4.113240337.       \tag{2}
\]
The raw full-semiprime case A=1 is allowed, but does not force a positive twin count. The double-even profile \(2+0\) on the prime and pair rows of the conditional comparison remains below D. Here and below a positive-part estimate with an explicit constant includes its rounding slack.

## 2. Bilinear separation, small prime factors and adaptive parameters

First take \(T_c\) with any \(c=c_A\in[.3,.5-\delta]\) for fixed small \(\delta>0\). The introduced modulus is \(A d\) with d odd, \(d\le (2X/A)^{.5-\delta}\). At \(x=\log_X A\), write \(z=(.5-\delta)(1-x)\). For M, the three exponents are \(x+2z,12x+7z,20x+19z\) against \(1,4,10\); for I replace the third by \(18x+17z\) against 9. At \(\delta=0\) the last two limiting third exponents are \(9.5+10.5x,\ 8.5+9.5x\), respectively. For II take \(q_1=d,q_2=A\); the tests are
\[
      2z+x<1,\qquad 16z+107x<41/2,\qquad z+x<8/15 .
\]
At equality of the limiting cutoff, the middle expression is \(8+99x\le14.6\). Hence all tests have strict margins at \(\delta>0\) on the respective ranges, even after splitting into sufficiently narrow fixed x intervals and taking the larger end for A, the smaller for the d limit. The margins also cover all common endpoints \(y+h,\ X\le y\le2X\). Neither theorem requires \((A,d)=1\).

Here are details for II, which also suffice for the other two. Use dual coefficients \(b_A\epsilon_A\), \(|\epsilon_A|\le1\). With \(V=\log_X(y/A)> .9\), the coefficient depending on both variables is
\[
   (c_A-\log_{y/A}d)_+^2=V^{-2}\Phi(c_A V-\log_X d)
\]
where \(\Phi(w)=w_+^2\) on \([-1,1]\), extended by multiplying by a smooth compact cutoff equal to one there. Its Fourier transform is \(O((1+|t|)^{-3})\), by a finite third distributional derivative. Thus at fixed y we have a separated integral with factors \(b_A\epsilon_A V^{-2}\exp(itc_AV)\) and \(\mu(d)d^{-it/L}\). After differentiating in y, the former factor costs \(O((1+|t|)/y)\), still integrable against the transform. Partial summation with the fixed common endpoints proves a total discrepancy \(O_{\delta,N}(X L^{-N})\) for every N, with either the d and A supports imposed separately or enlarged to the common box just specified. There is no application of an absolute error bound to the individual \(A d\). The resulting principal integral against \(d\pi(y+h)\) can use \(dy/\log(y+h)\) by PNT and the same derivative bound, since the sum of the absolute progression densities here is at most a fixed log power.

For the local correction put \(w(d)=\mu(d)/\phi(d)\) on odd integers. For each A,
\[
 \frac{\phi(A)\mu(d)}{\phi(A d)}=(w*c_A^*)(d),\qquad
 c_A^*(p^j)=1_{p\mid A}\frac{1}{p(p-1)^j}\quad(j\ge1)
\]
with \(c_A^*\) multiplicative. Indeed the Euler factor of the left side at \(p\mid A\) is \(1-p^{-s}/p\), not \(1-p^{-s}/(p-1)\). Hence
\[
     \sum c_A^*(l)l^{1/4}\ll1,\qquad
     \phi(A)^{-1}\sum c_A^*(l)=S(A)/A .
\]
The first follows by taking the product over all odd primes. Apply the odd Möbius moments [LD1 (3)](../../round86/long-divisors/ledger.md) to the w sum with cutoff exponent \(c_A-\log_{y/A}l\). For \(l\le(y/A)^{.1}\) this is bounded away from zero, giving \(2\mathfrak S(c_A-\log_{y/A} l)/\log(y/A)+O(L^{-2})\) uniformly. Larger l contribute power-small even with the trivial log bound. The \(c_A^*\)-weighted first log moment is uniformly bounded. Thus after integration and division by H,
\[
 \sum b_A\big|[T_{c_A}]_A-2c_A M_A\big|=o_\delta(1).
\]

To reach the endpoint, [R95-L2 §2](../../round95/literature/marker-tv.md)'s uniform \(R_v\) estimate and Hölder estimate hold on this range with the factor 3 there replaced by \(S(A)\), on compact cutoff subintervals of \((0,1)\). Indeed in [LD14](../../round90/long-divisors/linear.md) just the last true pair of forms \(q,AMq+h\) entry changes, by the factor at most \(S(A)\prod_{\ell\mid M,\ell>2}(\ell-1)/(\ell-2)\ll S(A)(1+\omega(M))\). Its lengths and two-root residue counts are independent of the size of A; the other exceptional estimates are absolute on \(m\asymp X/A\). Thus for fixed rowwise constants \(v,w\in[.3,.5]\),
\[
 [|R_v|]_A\ll M_A,\qquad [|R_v-R_w|]_A\ll_\beta |v-w|^\beta M_A,\quad
 0<\beta<3/2-\sqrt2 .
\]
Use \(T_{v-\delta}\) for \(T_v\) and \((T_{v-\delta}-T_{v-2\delta})/(2\delta)\) for \(R_v\). These cost \(O(\delta M_A)\) and \(O_\beta(\delta^\beta M_A)\) respectively by the fundamental theorem of calculus. Choose the worst v in each row for each supremum separately (continuity), take X large first and then \(\delta\downarrow0\). This proves (1).

## 3. The positive envelope for the same actual rows

It suffices to prove the integrated bound \(\sum b_A[Z]_A\le\sum b_A D(x) M_A+o(1)\) for all allowed coefficients, since they can be chosen zero on any other rows. The first ingredient is
\[
 \sum b_A[F_+]_A\le4.563423663\sum b_A M_A+o(1).                    \tag{3}
\]
The main signed coefficient is 4 by (1). For the negative part use [R95-L3 §2 (3)](../../round95/literature/conditional.md), \(K=3.243310,\ K\sum_j\int(-D_j)_+d\nu_j<.563423663\), in its notation on the quotient m. We spell out the two transfers for integer A.

* [LD12 §2](../../round89/long-divisors/riesz.md)'s absolute high-layer and small-factor estimates remain uniform on \(m\asymp X/A\) up to a factor \(S(A)\) in that normalization: as above only the last-prime two-root sieve changes. Thus the tails after normalization are summable against \(b_A\), and repeated-prime rows can be discarded (first compactify from below, then bound repetitions by reciprocal squares). The negative parts needed on compact simplices have at least five primes.
* For every fixed \(j\ge3\) use the least prime of m as the SW input, on compact simplex boxes of m. In units of \(\sum b_A M_A\), the upper bound is K times the ordinary mass \(\int d\nu_j\), also with any fixed continuous positive weight. The same holds for \(j=2\) on compact boxes where the lesser exponent to base m is at most .16. To check this, follow [LD12 §3](../../round89/long-divisors/riesz.md) with the [R76c](../../round76/correlation/cap.md) upper sieve on \(A m+h\). The chosen genuine SW prime has exponent to base X between a fixed positive power and \(1/3+o(1)\). The complementary product includes A, with arbitrary coefficient \(b_A\), and all the other primes of m. For a fixed value of that product there are boundedly many choices of these indicated primes since each exceeds a fixed power of X, and A is then determined. In [Pascadi v2 Prop. 4.4 (4.15)](https://arxiv.org/pdf/2505.00653v2#page=20), only the SW leg needs the lower prime-factor cutoff. Use the dyadic routing and comparison separation of [CI §3](../../round20/sieve/CI-folded.md) and [R76c §2](../../round76/correlation/cap.md); A can first be divided into multiplicative intervals of ratio \(1+L^{-C}\), retaining the arbitrary coefficient on its own support. The box and product boundary losses are as in CI: fix A and all but one large prime, so the relative count costs \(O(L^{-C}+X^{-c})\) for a fixed \(c>0\), summed with weight \(1/A\) or bounded by an additional power of L. Before recombination, the integer endpoint estimates also allow fixed divisor moments from decompositions of n. No roughness of A is imposed.
* For the last comparison, in the small-prime sieve for \(A m+h\) every odd \(\ell\mid A\) has zero density; other odd primes have density \(1/(\ell-1)\). Indeed the principal coprimality factor in (4.15) enforces precisely this, since the primes of m exceed the small cutoff. This gives the extra factor \(S(A)\), once only. Primes of A or m beyond the small cutoff \(X^\gamma\) change the recombined means negligibly (boundedly many, relative cost \(O_\gamma(X^{-\gamma})\)). The relative small-sieve error in CI is uniform after deleting any forbidden primes, since each interval sum used to bound the error can only decrease and the local survival factor can only increase. In this paragraph one first fixes the compact prime minimum, then the upper-sieve and small-prime parameters, with \(\gamma\) below that minimum. The ordinary box term is \(\frac{X}{A\log(X/A)}\int d\nu_j\) by the same ordered PNT computation as LD12, uniform as \(X/A\to\infty\); multiplication by \(\mathfrak S S(A)/L\) and division by H gives precisely \(M_A\int d\nu_j\). Thus applying the cap on the negative part first at fixed j is legal.

The second ingredient is an upper sieve in the other orientation. Set \(d=.6-x,\ c=d/(1-x),\ t_s=\log(s/c-1)\). Let \(C_A(t)\) be the bracket \([\,\cdot\,]_A\) of m prime or \(m=qr\) with \(q<r\) prime and \(\log(\log r/\log q)\le t\). For every fixed \(3\le s\le4\) we have
\[
 \sum b_A\left(C_A(t_s)-\frac{2(1+G(s))}c M_A\right)_+=o(1),\qquad
 G(s)=\int_3^s\frac{\log(v-2)}{v-1}\,dv.                             \tag{4}
\]
Indeed, start with \(n+h\) prime and, after imposing \(A\mid n\), upper-sieve m through \(X^{d/s}\). Every row demanded is included since \(\log_m q\ge c/s\). Use the actual upper suffix of [R95-L1 §2](../../round95/literature/strong-quotient.md), at residual level just below d. In the routing lemma A is one **undivided item**, not necessarily a prime. Its exponent satisfies \(x\le1/15,\ 2x+d/s<.4\) with margin. The zero item \(A=1\) can just be omitted. The proof carries over with the following details.

1. Split A into fixed narrow exponent cells for the residual levels and cutoffs; approach the cutoff from below. Regard A and the large primes in the usual dyadic decomposition, route A as a single factor and keep its arbitrary coefficient there. It participates in no prime comparisons. If A is smaller than the presieve cutoff, it is still routed as this item; the actual small-sieve modulus goes to slot 1. The reserves in [square-cap §2](../../community/batch30/square-cap.md) are unchanged. All three modulus slots in (4.15) need only be odd for \(h=\pm2\), not mutually coprime or squarefree. The case without a medium axis uses the prime-input case of [R27 §3](../../round27/correlation/axis-lower.md).
2. Coincidences with factors of A are **not** removed from the m-polynomial. In the occupied slot of size Q the coefficient can now have multiplicity; each decomposition of its product comes from boundedly many factors (fixed parameters), so is bounded by a fixed power of the divisor function. Clip each such sequence at \(L^C\) and normalize as in the complementary-argument clipping in CI. Explicitly, at modulus \(D\le X^{.6}\) summed over decompositions, the discarded coefficient in absolute value is \(O(L^{-C}\tau(D)^{O(1)})\), by charging a second copy of the divisor bound. Both the actual count and the principal count on the original prime input are \(O(X\tau(D)/D)\) by counting integers and using \(D/\phi(D)\le\tau(D)\). More directly, fix each HB3 dyadic box and its routing; the discarded terms on the HB3 input are bounded on summation over D by
\[
 L^{-C}\sum_{X<n\le2X}\tau(n+h)^{O(1)}
       \big(\tau(n)^{O(1)}+L^{O(1)}\big)\ll X L^{O(1)-C}.
\]
Indeed in the actual term \(D\mid n\), and in the comparison term sum \(\tau(D)^{O(1)}/\phi(D)\). All charges apart from C are fixed before choosing C. Fixed logarithmic decompositions are harmless, and estimates with arbitrary log saving pay for the normalization. Thus no coefficient bound independent of the number of divisors of A has been silently assumed.
3. For a squarefree odd sieve modulus e on m the progression density is \(1/\phi(Ae)\), so after \(1/\phi(A)\) the local density at \(\ell\mid A\) is **\(1/\ell\)**, not zero, and otherwise \(1/(\ell-1)\). This differs from the orientation in (3). The survival correction is \(\prod_{\ell\mid A}(\ell-1)^2/(\ell(\ell-2))\), converting \(1/\phi(A)\) to \(S(A)/A\). As before the small-sieve error is uniform by domination and large overlaps change the means negligibly. The remaining linear sieve upper coefficient is \(2(1+G(s))/d\), giving (4), since \(d=c(1-x)\). The small cut and fixed margins can be removed after summation because \(\sum b_A M_A=O(1)\). Arbitrary positive-deviation selection uses only A, not the opposed SW prime.

Finally subtract .55 times (3) on the coefficient side. For m prime this leaves .45. On a pair put \(t=\log(\log r/\log q),u=1/(1+e^t)\); \(F(m)=4u(1-u)\) leaves a residual majorized by
\(g(t)=(2u-2.2u(1-u))_+\).
Discarding all other rows of \(F_+\) is safe. This g is nonincreasing, \(g(0)=.45\), and \(g=0\) when \(u\le1/11\). Integrate the cumulative cap (4) by parts as in [R95-L3 §3](../../round95/literature/conditional.md). Up to \(t_3\) use \(2M_A/c\); on \([t_3,t_4]\) use (4); after \(t_4\) add slope \(K M_A\) by the genuine pair-box bound above, since \(u\le c/4\le.15\) there. These are integrated statements: use any fixed mesh of s and take the total positive errors in (4), then refine. For the slope divide x into sufficiently narrow cells first and cover the moving strip up to an arbitrarily small enlargement by fixed compact pair cells within \(1/11-o(1)\le u\le.16\). The lost charge is at most a constant times mesh width times \(\sum b_A M_A\) by the same positive box bounds. There is no assumption of convergence in variation to a nonatomic distribution on individual m.

The endpoint cost is \(.9M_A/c\), and the moving and terminal costs together at most
\[
 M_A\left\{
 4\int_3^4\frac{\log(s-2)}{s(s-1)}
       \left(1-1.1(1-.6/s)\right)ds
 +\frac{1.1K}{1-3/20}(3/20-1/11)^2\right\}
 <.028357322 M_A
\]
by R95-L3's directed arithmetic. This proves (2). No estimate for a conditional prime term alone was used.

## 4. Direct tests

For \(A=p\) prime, \(x=\log_Xp\), select only rows where p is least and n a squarefree pair or triple. The original \(F(n)/(4\log_np(1-\log_np))\) is 1 on pairs, at most \(2\log_{n/p}q\) on triples where q is the next prime. Therefore for \(U(I)=V_2(I)+V_3(I)\) in [L1](two-sides.md)'s notation, (2) gives the cost \(4\int_I D(x)dx\) within \([0,\xi]\), by Mertens and removing the very bottom via LD12 (5). Equivalently apply (2) with \(b_p=x(1-x)\) right down to 3; changing \((\log_n p)(1-\log_n p)\) to \(x(1-x)\) costs a relative \(O(1/L)\). Using II on \([0,1/15]\) and **replacing** R95-L3 there (then R95-L1 only above \(1/15\)) gives
\[
\begin{array}{c|cccc}
 e&1/15&.163&.169&.182\\\hline
 \limsup U((0,e])<&1.086472&2.604683&2.698670&2.902064 .
\end{array}
\]
The old last two upper certificates were 2.708574 and 2.911969. The new estimates still exceed what is needed. One must not combine this price on the bottom with a second payment for deleting exactly those layers.

[integer_tv.py](integer_tv.py) uses the directed primitives in R95-L3 and R95-L1. It integrates \(1/c\) exactly before rounding the logarithm up. In the old moving and terminal parts the lower x cut is now \(1/15\), below every nonzero full-width incidence for the first Fubini branch. The 90000 odd Euler checks allow repeated factors. As a separate finite stress test at \(X=2^{17}\), \(1\le A<200\) odd (deliberately much wider than the asymptotic range), 43061 and 43268 marked rows include 7802 and 7884 noncoprime quotients on minus and plus, with 1158 and 1113 negative F rows. This checks signs and marker bookkeeping, not the limiting distribution estimates.
