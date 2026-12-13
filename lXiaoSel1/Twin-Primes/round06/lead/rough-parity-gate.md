# R6. A one-sided parity bias which a twin-free shell would be forced to exhibit

**Paper result and open test.** This is a second route, not an alteration of the R5 pair statistic. It uses genuine primes p and the single bounded multiplicative sign \(\lambda(m)=(-1)^{\Omega(m)}\) at \(m=p-2\). It does not assume a mean-zero asymptotic and it does not establish the required one-sided estimate.

## 1. Precise cutoff, sign and direction

Let \(X\) tend to infinity through integers, \(L=\log X\), \(S=2\prod_{\ell>2}(1-(\ell-1)^{-2})\), \(H=SX/L^2\). At \(1/4\le a<4/15\), put
\[
 \mathcal A_a=\{X+2<p\le2X+2:p\ {\rm prime},\ P^-(p-2)>X^a\},\quad
 T_a=|\mathcal A_a|,\qquad D_a=\sum_{p\in\mathcal A_a}\lambda(p-2).
\]
Write \(C_{j,a}\) for the number in this population with \(\Omega(p-2)=j\), counted with multiplicity. The true twin count \(B=C_{1,a}\) does not depend on a in this range. For all sufficiently large X, \(\Omega(p-2)\le4\) since \(X^{5a}>2X\), hence exactly
\[
 B=(T_a-D_a)/2-C_{3,a}.\tag{1}
\]
At \(a=1/4\), four factors strictly above \(X^{1/4}\) **can** occur because \(p-2\) is allowed up to \(2X\). They all have even parity, so cancel in (1) without any estimate. If wanted separately, each such factor is in \((X^{1/4},2X^{1/4}]\), so the count is \(O(X/L^4)=o(H)\) by PNT. For each fixed \(a>1/4\) the four-factor shell is eventually empty. Nothing treats a square of a prime as having odd parity.

Here are three separate sufficient tests, any **one** of which, if true on an unbounded sequence, would give infinitely many twins:
\[
 D_{.25}\le .09H,\qquad
 D_{.258}\le .10H,\qquad
 D_{.265}\le T_{.265}/8.\tag{2}
\]
For the last statement the allowed share of even-\(\Omega\) inputs is as large as \(9/16\); the odd share need only reach \(7/16\). These are open. In particular an estimate for the unfiltered sign on all primes p with an error \(o(X/L)\) does not imply any of (2).

## 2. A lower bound on all rough hits by moving the least-factor budget

Define
\[
 \mathcal L(a)=\tfrac72\log3-4\log2-
       2\log\!\left(\frac{(3/2)a}{1-(5/2)a}\right).
\]
I claim
\[
 \liminf T_a/H\ge\mathcal L(a).\tag{3}
\]
The \(a=1/4\) value is \((7/2)\log3-4\log2\). A literal BFI lower sieve directly at \(a=1/4\) would give only \((7/2)\log(9/7)\); using that smaller number here would invalidate the positive sign margin.

Start instead at \(b=1/7\). The [R2 BFI lower argument](../../round02/sieve/r2-bfi.md) applies at \(\sigma<4/7\) tending up to \(4/7\), with sieve argument \(\sigma/b\) tending to 4 from below. Its lower bound tends to \((7/2)\log3\). The prime residue is \(+2\); the two prime-progression endpoints are \(X+2,2X+2\). Do not assert distribution at the terminal exponent itself.

The difference \(T_b-T_a\) counts exactly one prime label \(q=P^-(p-2)\) with \(X^b<q\le X^a\). Write \(p-2=qh\), \(P^-(h)\ge q\); equality is permitted. For \(v=\log_X q\), put
\[
 t(v)=\min((1-v)/2,\ 1-5v/2).
\]
The required bound for this difference is
\[
 \limsup (T_b-T_a)/H\le \int_b^a \frac{2\,dv}{v\,t(v)}.\tag{4}
\]
Here the **second branch** \(1-5v/2\) is essential above \(v=1/4\). Continuing \(4/(1-v)\) beyond \(1/4\) would overstate the gain.

### Audit of (4), including the extension down to \(1/7\)

The [moving marked-modulus proof](../../round05/repository/marked-upper-swap.md) is written from .175. The extension needed here is the simpler first routing, valid throughout \(1/7<v<4/15\). For clarity, the input is the [prime support transfer, §§2–3](../../round05/repository/prime-support-transfer.md), using [Pascadi v2, Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4) and [Maynard II v1, Prop. 5.2](https://arxiv.org/pdf/2006.07088v1#page=7), not a blanket distribution theorem at \(5/8\).

1. On a fixed cell \(l<\log_X q\le u\) choose \(t=t(u)>1/3\). For small fixed \(\delta>0\) use large-prime positive Rosser level \(X^{t-50\delta}\), and small-prime upper weight at \(X^{\delta/10}\) as in the transfer. Sieve h below \(z=X^{\min(l,(t-50\delta)/2)}\), with harmless integer rounding. This includes every required h, with q outside the sieve-prime set. The limiting sieve argument s is between 2 and 3 since
\[
 (t-50\delta)/l < (1-u)/(2l)\le (1-b)/(2b)=3.
\]
If needed shorten the exponent of z infinitesimally so \(2<s<3\) at fixed parameters. The normalized upper coefficient tends to \(2/t\) using \(sF(s)=2e^\gamma\). This is an upper estimate only.
2. Let a medium SW axis in the prime decomposition have scale \(N=X^\rho\), \(2\delta\le\rho\le1/3+\delta\). As \(a<4/15\) one can fix \(\delta\) so \(t(a)>1/3+51\delta\). Give q to group 2. Split the remaining large-prime list between groups 1 and 3 of exponents \(\rho-\delta,\ t-50\delta-\rho+\delta\). Both are positive. Any prefix \(p_1\ldots p_{j-1}p_j^2\) is below the large-prime level: use the odd cubic test or the previous odd test for an even j. Thus greedy placement into these two slots works, since otherwise the unused product capacity would be below \(p_j^2\). Attach the small weight to group 1. The last two exponents in (4.15) are bounded by \(2t+u-98\delta\) and \(2t+5u-98\delta\), at most \(1-98\delta\) and \(2-98\delta\). The first slot leaves \(.9\delta\) slack. Dyadic freezing and the finite integer-cut Fourier separation proceed as in the cited transfer. This does not treat the selected q as an SW prime coefficient; it is a modulus label.
3. The threefold Heath-Brown expansion of the **output prime** uses exactly the same rough medium-axis check and two no-medium-axis cases as the cited proof. Here the total modulus exponent \(u+t-50\delta+\delta/10<5/8\) still leaves power room in the one-long rounding bound and in Maynard's two-long absolute discrepancy. The labels are unique up to bounded multiplicity, and q is coprime to every sieve divisor. Thus the main term uses \(1/\varphi(q)\) and the h-sieve local densities \(1/(\ell-1)\) at odd primes. Prime powers cost \(o(H)\). This proves the upper cell cost \((2/t(u))\log(u/l)\) in H units, taking \(X\to\infty\), then the small-prime exponent to zero, then \(\delta\downarrow0\).
4. The cells partition *true least primes* before passing to supersets, so upper-bound overlaps are harmless. Refine the partition only after the estimates on each fixed cell. Mertens' theorem for the labels gives (4).

Finally
\[
 \int_{1/7}^{1/4}\frac4{v(1-v)}\,dv=4\log2,\qquad
 \int_{1/4}^{a}\frac2{v(1-5v/2)}\,dv
 =2\log\!\left(\frac{(3/2)a}{1-5a/2}\right).
\]
Subtracting from the starting lower bound proves (3). There is no need for a presumed lower-sieve distribution exponent .6.

## 3. The genuine triple shell and numerical margins

The [R2 prime-product upper proof](../../round02/repository/pascadi-upper.md) gives
\[
 \limsup C_{3,a}/H\le\tfrac{10}3 c_3(a),\quad
 c_3(a)=\int_a^{1/3}\frac{\log((1-2v)/v)}{v(1-v)}\,dv.\tag{5}
\]
Its application here has **residue \(-2\)** on the product \(m=qrs\), in contrast to \(+2\) on the output prime in §2. The least prime of a triple is \(\le(2X)^{1/3}\), so the SW prime axis remains within \(X^{1/3+\delta}\). Its lower bound is now \(X^a\), stronger than needed. The other two ordered prime factors have multiplicity at most 2. The same positive upper support at \(X^{.6-50\delta}\), with small weight as in R2, is therefore valid by [Pascadi, Props. 4.4 and 5.2](https://arxiv.org/html/2505.00653v2#S5). This is a separate true estimate on the same interval; it is not an assertion that sieving both signs simultaneously has a joint .6 distribution, nor an extension to balanced semiprimes.

The ordinary mass formula follows by summing over \(q=P^-(m)\) and using the two-prime quotient integral from [R3, §2](../../round03/repository/factorial-moment.md), with \(v=\log_X q\). The range from \(X^{1/3}\) to \((2X)^{1/3}\) contributes \(o(M_0)\); repeated prime factors cost \(O(X^{1-a})\). Substituting \(z=1/v-2\), then \(s=(z-1)/(z+1)\), yields
\[
 c_3(a)=\int_1^{1/a-2}\frac{\log z}{1+z}\,dz
 =2\int_0^{(1-3a)/(1-a)}\frac{\operatorname{atanh}s}{1-s}\,ds .
\]
The last interval ends at or before \(1/3\). Exact outward bounds using positive power series and geometric tails are in [ratio-check.py](ratio-check.py). Run **py -3 -B ratio-check.py**.

| a | lower \(\mathcal L(a)\) | upper \(10c_3/3\) | lower \(\mathcal L-20c_3/3\) |
|---|---:|---:|---:|
| .250 | 1.072554288098 | .490735589869 | .091083108361 |
| .258 | .899940480989 | .397669516800 | .104601447390 |
| .265 | .745295440534 | .325031742021 | .095231956493 |

Thus the **unconditional** statement is \(D_a+2B\ge(\mathcal L(a)-20c_3(a)/3+o(1))H\). If there were no twins at a large scale, the signed mean would be forced positive. The three still-open tests (2) each contradict that scenario with slack. In particular the .265 test gives
\[
 B\ge(7\mathcal L(.265)/16-10c_3(.265)/3+o(1))H>(.001+o(1))H.
\]
The .258 test gives \(B>(.0023+o(1))H\). The auxiliary lower bound at .25 on **twins or semiprimes** is \((.5818186982+o(1))H\), not a lower bound on twins alone.

## 4. Where a superficially plausible proof fails

The truth of (2) is not an automatic consequence of the phase being bounded, nor of an unrestricted correlation theorem. On the fixed-power rough shell the only odd possibilities are the unknown prime and the genuine triple product. A local-model first moment, or the fact that \(\lambda\) has equal limiting signs on unrestricted integers, cannot give the needed sign on this population. In the normalization of a logarithmically weighted output, \(D_{.258}\le .10 H\) would require a signed upper bound \((.10 S+o(1))X/L\), not \(o(X)\). The exact fixed shift, positive-power exclusion and this scale must all survive any attempted transference.
