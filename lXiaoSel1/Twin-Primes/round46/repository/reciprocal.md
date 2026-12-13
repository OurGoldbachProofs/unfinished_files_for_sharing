# R46 · Reciprocal completion for a larger common multiplier

**Paper extension of [R45 micro-dispersion](../../round45/repository/micro-dispersion.md).** We combine the ratio classes in [R45a](../../round45/repository/ratio-classes.md) with completion on the *other* modulus (suggested by the correlation team). The underlying inequality is still the ordinary Weil bound for classical Kloosterman sums, [Maynard I, Lemma 13.3](https://arxiv.org/pdf/2006.06572#page=37). We keep the prime-pair conclusion of [R45 one-pool](../../round45/lead/one-pool.md) strictly distinct from a twin-prime result.

## 1. Dispersion range

In R45 micro-dispersion (1), let \(0\le\gamma\le.1\), \(e\le x^{\gamma+o(1)}\), and replace the bounds on r,s by \(x^\rho,x^\sigma\), respectively. Here \(\rho,\sigma>0,\ d=\rho+\sigma\in(1/2,.6)\). Assume
\[
                 \sigma>\gamma+2d-1,\qquad \rho>4(2d-1).               \tag{1}
\]
The same arbitrary-log estimate holds, uniformly with fixed slack. In particular
\[
      \gamma=.09,\quad \rho=.36325,\quad \sigma=.182,\quad d=.54525
\]
are admissible. All upper bounds on e of the form above mean a uniform prescribed \(o(1)\); e is still odd.

The projection and discard proof in R45 §§1–2 applies verbatim: \(M/(jrs)\ge x^{.4-o(1)}\), the removed primes of e in the n interval number \(O(L)\), and \(emn-a\le x^{1.1+o(1)}<x^{10/9}\). Thus the proof of [R44 (3)](../../round44/repository/powered.md) still has at most nine prime factors above \(x^{1/9}\), and at most ten blocks of the smaller factors, each \(\le x^{2/9}\). There is no power cost of e in the high conductor bound.

Retain \(j,n_1,n_2,\ c=n_1r_2s_2,\ f=(n_1-n_2)/j\ne0\), dyadic \(r_i\sim R,s_i\sim S\), \(H=C_0 L^6 J R^2 S^2/M\) and R45 (3). The neglected first phase still contributes negligibly since \(H\le x^{2d-1+o(1)}\) and its size per frequency is \(O(L^6/(ex))\).

## 2. Joint frequency classes

Work at fixed \(j,n_1,n_2\) and one sign of h at a time, with \(1\le |h|\le H\) (empty if \(H<1\)). Normalize as in R45 §3 but do not first sum absolute values over h. Apply partial summation jointly in \(s_1/S\) and \(|h|/H\): the smooth transform with its normalized amplitude has sup norm and all derivatives of order at most one per variable bounded by \(O(1+L^{12})\), by \(HM/(j r_1 S r_2s_2)\ll L^6\). The two endpoint evaluations and mixed integral reduce to common cutoffs independent of the outer data as in R45a. Split the inner pair \(s=s_1,h\) by
\[
                             \xi=h\bar s\bmod e.
\]
This fixes the third phase of R45 (3) after multiplication by h; \(\xi\) need not be a unit. Cauchy just as in R45 (4), with \(b=r_1\), bounds the resulting normalized sum \(\mathcal V\), including h, by
\[
 |\mathcal V|^2\ll x^{o(1)} eR^2 S
 \sum_{\substack{c\asymp NRS\\(c,e n_2)=1}}
 \sum_{\substack{b\sim R\\(b,ec)=1}}\sum_{\xi\bmod e}
 \left|\sum_{\substack{s\sim S,\ (s,ec)=1\\1\le |h|\le H,\ h\equiv\xi s\bmod e}}
 \nu'_{s,h}\,{\rm e}\!\left(\frac{ahf\,\overline{e n_2 b s}}{c}\right)\right|^2. \tag{2}
\]
We explicitly retain \((b,e)=1\). The bounded coefficients include the cutoffs and one sign restriction, and are independent of b,c. All restrictions are as in R45 except that the class change is joint; the multiplicity \(\tau(c)\) was absorbed *before* expanding the square, to keep c free for completion.

For inner pairs \((s,h),(t,h')\), set \(U=ht,V=h's\), changing both signs if needed to count by positive magnitudes. Both products are \(\ll HS\), and necessarily \(U\equiv V\bmod e\). Each quadruple is counted for at most one \(\xi\). If \(U=V\) there are \(\ll x^{o(1)}HS\) quadruples by the divisor bound. This diagonal contributes \(\ll x^{o(1)}R^2S^2 H\) to the sum after the outside factor in (2).

## 3. Complete c, not b

For \(U\ne V\) put
\[
              z=a f(ht-h's)/e\ne0,\qquad Q=n_2 b s t .
\]
The phase after expansion in (2) is exactly \({\rm e}(z\bar Q/c)\). There is no divisibility assumption on f; the frequency classes have already paid the entire denominator e. Since \((Q,c)=1\), reciprocity gives
\[
            \frac{z\bar Q}{c}\equiv-\frac{z\bar c}{Q}+\frac z{Qc}
                              \pmod1 .
\]
The last smooth term is uniformly \(\ll x^{o(1)}H/(R^2 S^2)=x^{-1+o(1)}\). It can be retained by partial summation in c at bounded cost. At fixed \(b,s,t,h,h'\), the c range has length \(O(NRS)\ll Q\), including \(S\asymp1\). Retain \((c,Q)=1\) and remove the extra condition \((c,e)=1\) by Möbius summation. Each divisor of e is a unit at Q, since \((e,n_2 b s t)=1\). Thus completion of each shorter interval in c and the ordinary Weil bound give
\[
        \left|\sum_c {\rm e}(z\bar Q/c)\right|
            \ll x^{o(1)}\sqrt{Q\,(Q,z)} .
\]
This is the unweighted c sum from the enlarged square; there is no remaining coefficient from \(r_2,s_2\). Partial summation, Fourier interval cost and all divisor factors fit in \(x^{o(1)}\).

Use \((Q,z)\le n_2(b,z)(st,z)\) and
\(\sum_{b\sim R}\sqrt{(b,z)}\ll R\tau(|z|)\). Summing the bound over b gives
\[
                  \ll x^{o(1)} R^{3/2}S\sqrt{(st,z)}.                 \tag{3}
\]
To sum the gcd without a loss, let \(g_0\) be the largest divisor of \((U,V)\) coprime to e. We have
\[
  \sqrt{(st,z)}\le \sqrt{|af|}\,g_0.
\]
Indeed \(st\mid UV\) and \((st,e)=1\); at each prime outside e, if the valuations of U and V differ then the valuation of their difference is the smaller one, and if equal then the valuation of \(UV\) is twice that smaller one. This proves the displayed bound, even for repeated factors and nonprimitive frequencies.

For fixed U,V the number of representations is \(x^{o(1)}\). Bound \(g_0\) by \(\sum_{g\mid U,V,\,(g,e)=1}g\). For each such g the distinct integers \(U/g,V/g\ll HS/g\) must coincide modulo e, so there are \(O((HS/g)^2/e)\) possibilities: if the interval is too short there is no distinct pair. Since \(f=x^{o(1)}\) in magnitude, the total gcd factor in (3) costs \(\ll x^{o(1)}H^2 S^2/e\). The entire off-diagonal inside (2) is therefore
\(\ll x^{o(1)}R^{3/2}S^3 H^2/e\).
Together with the diagonal, the squared ratio to the target after restoring all exterior factors is
\[
 \frac{\sup|\mathcal V|^2}{R^4S^4}
 \ll x^{o(1)}\left(\frac{eH}{S}+\frac{H^2}{\sqrt R}\right)
 \ll x^{o(1)}\left(\frac{eR^2 S}{x}+\frac{R^{7/2}S^4}{x^2}\right).
\]
Both terms increase with R,S. Their worst exponents are \(\gamma+2d-1-\sigma\) and \(4d-2-\rho/2\), negative by (1) and respectively \(-.0015,-.000625\) at the displayed choices. This proves §1.

## 4. Same-pool consequence and scope

Use the conclusion of §1 at level \(x^d\), split at \(x^\rho,x^\sigma\), in [strict-micro §§1–3](../../round45/lead/strict-micro.md). The extra small presieve modulus is still \(<N^{.1}\), i.e. entirely in its own slot. The ratio of the missing Euler factors is still \(G(e)(1+o(1))\): in this wider range \(\sum_{\ell\mid e,\ell\ge w}1/\ell\ll L/w\) suffices. Testing primes exceed \(x^{d/2}\), the logarithmic error budget is unchanged and \(F(2)=e^{\gamma_{\rm E}}\) as before. Thus the coefficient \(200/51\) there becomes \(2/d\), including in the normalized relative-cell bound; no factor \(1/(1+\gamma)\) is gained on that upper bound.

The assertion of [one-pool §1](../../round45/lead/one-pool.md) holds with each exponent .0147 increased to **.0825**, leaving all other claims there unchanged. Indeed use its §2 with \(\delta=.09\) for the auxiliary prime and the same \(\alpha=1/(100n)\) for the n small labels. Use the four displayed parameters of §1 above and
\[
                R_0=10^6,\quad \tau=.00005,\quad
                \lambda=.000005,\quad \zeta=.1
\]
where \(R_0\) means the fixed small-prime cutoff in one-pool, not the modulus scale R. Increase n as in one-pool §2 for this \(\tau\). Then \(e=X^{.09+o(1)}\le (XY_i)^{.09+o(1)}\), and the normalized true means are \(1/1.09+o(1)\). The Hughes, BV, narrow-cell and moment arguments there use only disjoint factor scales, fixed powers of logarithms in tuple counts and fixed-degree divisor control; \(.09\) still lies strictly between the subpower scales and the power 1. The fraction product lower bound on each putatively sign-separated rectangle is now at least
\[
   (1/1.09-\tau-4\lambda)\,\frac{.54525}{2}
                  -\frac1{10^6-2}-o(1)>.250094.
\]
This exceeds \(1/4\), yielding the same contradiction. The auxiliary prime scale \(X^{.09}=Z^{9/109+o(1)}\) beats \(Z^{.0825}\) even after fixed log losses; \(\log Z\sim1.09\log X\) preserves the other stated size and grid bounds. As in one-pool, length three uses its additional Kelley–Meka input and longer progressions require the corresponding separate bound.

More generally **any fixed exponent below \(1/12\)** can replace .0825 for sufficiently large fixed n depending on the chosen exponent. Choose \(0<\gamma<1/11\) such that \(\gamma/(1+\gamma)\) exceeds the requested exponent. It is then possible to take
\[
         (1+\gamma)/2< d < (5-\gamma)/9,\qquad
          \gamma+2d-1<\sigma<4-7d,\qquad \rho=d-\sigma .
\]
These ranges give (1) with strict slack. Since \(d/(2(1+\gamma))>1/4\), first choose the tolerances and reciprocal cutoff small enough, then n sufficiently large and fixed. The assertions are for either sign at *distinct* replacement primes. No conclusion for a prescribed multiplier or the value 1 follows.
