# R97-L1. Forcing one or two primes after a specified large divisor

Paper calculation on the integer twin-prime line. Same upstream status as R27 and R96-L5. Not a lower bound on twins and not a claim of priority. In particular, [Lewulis, Thm 1.3](https://arxiv.org/pdf/1601.02873v4#page=1) concerns a progression with small modulus coprime to the two forms, with the *undivided* neighbour almost prime. Here the mark is a growing divisor of the neighbour, and the *remaining quotient* has one or two prime factors.

## 1. A summed deficit on the true shifted-prime axis

Fix either \(h=+2\) or \(h=-2\), \(X<n\le2X\), and use
\[
 H=2\prod_{\ell>2\ {\rm prime}}(1-1/(\ell-1)^2)X/\log^2X,\qquad
 [g]_d=H^{-1}\sum_{X<dk\le2X}1_{\mathbb P}(dk+h)g(k).
\]
Let \(\epsilon>0\) be fixed. Take **all** squarefree \(1<d<X^{1/4}\) with \(P^-(d)>X^\epsilon\), or any subset. Put \(\beta=\log_X d,\ W=X/d,\ \sigma_d=1/((1-\beta)\phi(d))\). Use the following limiting levels and exponents, with \(D=\theta-\beta,\ t=D/(1-\beta),\ \zeta=(1-\beta)a\). The last column is rounded **down** for the conclusion, not for the sieve levels.

|mark exponent \(\beta\)|\(\theta\)|\(a\)|\(c\)|
|:--|:--|:--|:--|
|A: \(0<\beta<1/15\)|.56| \(.17/(1-\beta)\) |.530|
|B: \(1/15\le\beta<2/15\)|.6|.19|.605|
|C: \(2/15\le\beta<.17\)|.6|.19|.461|
|D: \(.17\le\beta<.25\)|\((1+\beta)/2\)|.18|.336|

Then
\[
 \sum_d\left(c\,\sigma_d-
  [1_{P^-(k)>W^a,\ \mu^2(k)=1,\ (k,d)=1,\ 1\le\Omega(k)\le2}]_d\right)_+=o(1).
 \tag{1}
\]
Neither a relative assertion on every d nor a choice between a prime and a semiprime is implied. For every fixed loss on c the exceptional marks at each sign have vanishing total \(\sigma_d\), so the two conclusions hold outside the union of two such sets; the quotients need not agree. We may work on compact interior intervals, then exhaust: by Mertens and boundedly many prime factors the total \(\sigma_d\) is bounded and the mass of endpoint neighbourhoods tends to zero. For a deficit only the model cost matters there.

## 2. Lower sieve with the entire mark in one slot

For any selection \(0\le b_d\le1\) put the d coefficient in one modulus slot. Lower-sieve the quotient through \(X^\zeta\) on the progression of primes \(n+h\equiv h\bmod d\), at residual level tending to D. We first give the placements for the true-prime HB3 expansion; the analytic inputs are [R27 §§2–3](../../round27/correlation/axis-lower.md), [CI §3](../../round20/sieve/CI-folded.md) and the transfer in [square-cap §§1–2](../../community/batch30/square-cap.md). Write \(u\in[0,1/3]\) for the design exponent of the medium axis. We must supply loads at most \(u,Y,Z\) with \(2u+Y+2Z\le1,\ 2u+5Y+2Z\le2\).

For the descending lower list \(w_i\le\zeta\), the even prefix tests \(\sum_{j<i}w_j+3w_i\le D\) and \(2\zeta<D\) imply every square test \(\sum_{j<i}w_j+2w_i\le D\). Prepending \(\beta\) gives all square tests at \(\theta\), since \(2\beta\le\theta\). They persist after sorting (adjacent exchange). A list with these tests packs greedily into **any two** bins of combined capacity at least the test level: overflow of both contradicts the next test.

**A.** Split into \(u\) and \(R=.56-u\). If \(R\le.29\) use \(Y=R,Z=0\); otherwise take entries in R to reach .12 or exhaust them, padding to .12 as necessary, and take Z the remainder of the capacity. Then \(.12\le Y\le.29\) since the largest entry is \(\le.17\); \(1.12-Y\le1,\ 1.12+3Y<2\). The same proof allows maximum .171 and upper endpoint .291.

**B, C.** Multiply all exponents by 15 in this paragraph, including u. Let \(m=15\beta\in[1,2.55]\), and write \(A\ge B\ge C\ge E\) for the first suffix entries **above 1**, using 0 where absent. Here \(A\le.19(15-m)\); we prove the placement even at \(.191(15-m)\). Seek loads
\[
     L\le u,\qquad M\le4,\quad R\le6-u,\quad M+R\le9-u.
\]
Then \(Y=\max(3,M), Z=9-u-Y\) suffice, in scaled units. If the largest pair including the possibility of m sums to at most 4 use square-cap §1. Otherwise \(A+m>4\) or \(A+B>4\), and \(E=0\): the fourth cubic would give \(m+A+B+C+3E\le9\), impossible since \(m\ge1\). Count m as a large item even at 1. It is enough to place the large items: allocate remaining small items to L or the combined M,R by the square tests, feeding M up to the first crossing of 3 and then feeding R. This is the completion rule of [R95-L1 §1](../../round95/literature/strong-quotient.md).

* \(1\le m\le2\). Then \(2<A<2.75,\ B\le2\) by \(A+3B+m\le9\). If C is absent put A in M. The remaining m,B fit the two other bins by square tests at 6. Otherwise put the two largest of m,B,C in M, and let \(s=\min(m,C)\). The two leftover items A,s pass the square tests at \(\min(6,9-M)\): \(2A<6,\ A+2s\le(9+A)/2<6\) by \(4s\le 9-A\); \(A+2s+M=A+m+B+C+s\le9\). Finally \(2A+M\le 9\), since for \(m\le B\) we have \(M\le 2(8-A)/3\), and for \(m\ge B\) we have \(M=m+B\le2+(7-A)/3\).
* \(2<m\le2.55\). Then \(A<2.5,\ A+m>4,\ 2A\ge m\), and \(B<5/3<m\). If C is absent put A in M. The remaining m,B pass at 6: \(2m\le6,\ m+2B\le6\) by \(m+3B+A\le9\) and \(2A\ge m\). Otherwise put \(M=A+B\le(2A+9-m)/3<4\), leaving m,C. They still pass at 6, and \(2m+M\le(5m+2A+9)/3<9,\ m+2C+M\le9\).

In each use of two bins their capacities are u and \(\min(6,9-M)-u\), nonnegative as \(u\le5\). The proof kept the **even** cubic conditions on the suffix, not on the resorted list.

**D.** Reserve slot 2 for the intact mark of exponent \(\beta\), splitting the suffix by square tests into \(u,D-u\), since \(D\ge.375\). We have \(2D+\beta=1,\ 2D+5\beta\le2\).

In applying these limiting packings choose a small margin \(\delta>0,\ \alpha=1-100\delta\). For a true medium HB3 exponent \(2\delta\le v\le1/3+\delta\) use design \(u=v-\delta\) **without** dividing u by \(\alpha\), entries divided by \(\alpha\), and the levels at \(\beta/\alpha\). Multiply capacities back by \(\alpha\). The actual first-slot reserve is at least \(\delta\) and the two other tests have upper bounds \(1-(1-\alpha)(1-2u)+2\delta,\ 2-(1-\alpha)(2-2u)+2\delta\), respectively. This pays the initial presieve of exponent at most \(\delta/10\) and dyadic endpoint losses. On sufficiently fine fixed compact cells take the infimum residual \(\alpha D(\beta/\alpha)\) with a further arbitrarily small reduction and the supremum requested cutoff. This is feasible without lowering that cutoff: use the .171 and .191 slack above and \(2\zeta<D\) strictly. Keep \(\beta/\alpha\) on the same branch. Let cell size and the margins tend to zero.

Use exactly the distribution transfer in R27: no-medium terms use the CI alternative at total level below \(5/8\) after reductions. This is **not** a claim of level \(5/8\) for arbitrary modulus weights. Choose the packing on a witnessing dyadic tuple; Fourier-separate the order and original prefix comparisons, not new comparisons on the sorted list. Within a slot the original d has boundedly many possible factorizations out of the product because all its primes have exponent \(>\epsilon\). Thus \(b_d\) stays a bounded coefficient, never on the SW axis. No atomization of \(b_d\) over the prime factors of d is required. Omit primes of d from the auxiliary sieve list, enforcing cross exclusions as in square-cap §2 (or discarding repeated moduli by the same absolute bound). Their model factors change the result by \(O_\epsilon(X^{-\epsilon})\) relatively. On actual rows \(p^2\mid n\) at a marked or rough prime costs \(O(X^{1-\epsilon'+o(1)})\) before division by H for some \(\epsilon'>0\), by the integer count and bounded multiplicities. The prime 2 is automatic.

For \(2<t/a<4\), the [linear lower function](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/) gives \(e^{-\gamma}f(t/a)=2\log(t/a-1)/(t/a)\). Thus with summable deficits the entire rough quotient has lower price \(2\log(t/a-1)/t\) per \(\sigma_d\): the progression gives \(1/\phi(d)\) and the odd primes supply the same twin singular series as H. The worst selection of \(b_d\) on each cell gives the summed assertion.

## 3. Remove the three-or-more quotient by an independent real prime axis

On each ordered prime-product box with \(\Omega(k)\ge3\), use the smallest prime of k as the genuine SW axis. Its exponent is positive and \(\le(1-\beta)/3+o(1)\). Put the **whole** coefficient \(b_d\) on the complement. All factors are of fixed positive exponent, so recovering d from it costs only bounded multiplicity. This is the marked version of [R96-L5 §2](../../round96/literature/directional.md) using [R76c](../../round76/correlation/cap.md)'s sieve on the shifted integer and [LD12 §3](../../round89/long-divisors/riesz.md)'s genuine-axis extension. As there, write \(K=3.24331\). For fixed d the ordinary PNT measure of the whole rough quotient, in the units \(\sigma_d\), is \(\omega(1/a)/a\), where \(\omega\) is Buchstab's function. Indeed the last-prime density has denominator \(\log W=(1-\beta)\log X\) and \(1/d=(1+o(1))/\phi(d)\); no additional \(1/(1-\beta)\) occurs. The one-prime term is 1; the two-prime term is \(\int_a^{1/2}du/(u(1-u))=\log(1/a-1)\). Uniformity follows on compact boxes by finite mesh refinement; use the unweighted upper cap for vanishing boundary strips. This uses no PNT for the arbitrary d selector.

Consequently the upper price for the discarded cells, with summable excesses, is
\[
 K\bigl(\omega(1/a)/a-1-\log(1/a-1)\bigr).
\]
This subtraction is **within the ordinary model** whose \(\Omega\ge3\) density alone is then upper-sieved, not the difference of two true upper bounds.

[forced.py](forced.py) uses \(\omega(s)\le.562\) for \(5\le s<6\). On cells \([i/N,(i+1)/N)\) take upper integers \(H_i=\lceil(QN+\sum_{j=N}^{i-N}H_j)/i\rceil\), \(N=20000,Q=10^{18}\), by \(s\omega(s)=1+\int_1^{s-1}\omega(v)dv\) (zero integral at \(s\le2\)). The script overcovers the right endpoint; the largest \(H_i/Q\) on the stated range is .561473859226252273. Use 45 positive atanh terms for each lower logarithm. The rough lower price increases in t and decreases in a here; the upper tail with .562 decreases in a. Thus A is certified on 400 cells with the lower price at the right and the upper at the left. In B,C take the right endpoint; D is constant. The four net lower floors in units \(10^{-10}\) are 5386845255, 6055012819, 4613972105, 3364169998. They imply (1). Run `py -3 -B forced.py` here. The extra placement checks exercise 6,245 grid cases, 1,385 outside the largest-pair condition. A widened finite sample at \(X=2^{18}\), \(.19\) common exponent on W and eight small labels counts 3981/5322/1370 and 4084/5168/1443 squarefree rough one/two/other quotient hits for the signs −/+; these are not the asymptotic assertion.

## 4. Pay back positive slack on a second, forced-small prime

Use [B32 §3 (6)](../../community/batch32/descent.md) and a cellwise choice of \(\lambda=0,.54,.55,.56\), taking a valid true quotient price \(C_F\) for each nonzero choice. In addition to the ranges there, the following correction applies whenever \(x\le.109\) and the same hypotheses are verified there. Keep only rows \(x=\log_Xp\in (c_0,1/7]\) with nonzero \(\lambda\) and \(x\le.109\), for fixed \(c_0>0\). For each pair of primes \(p<q\), set
\[
 u=\log_{X/p}q\le.14,\quad d=pq,\quad \beta=x+(1-x)u,\qquad
 m_{pq}=[1_{k\ {\rm prime}}]_{pq}/\sigma_{pq}.
\]
Only such pairs are summed below. We have \(\beta<.25\) and \(u/(1-u)<.17\), so \(q<W^{a}\) and the forced k has q as the unique second prime in n. In particular k prime always qualifies. Define
\[
 s_2=(4\lambda u(1-u)-2u)_+,\quad
 J_X=\sum_{p,q}4x(1-x)\sigma_{pq}
       \{s_2\max(m_{pq},c)+.48u(c-m_{pq})_+\}.
 \tag{2}
\]
Here c is the lower constant of (1) at \(\beta\), not the cutoff \(c_0\).

One may add \(J_X\) to the **left** of B32 (6), leaving both original pair-only corrections there. Indeed B32 already pays the positive part of \(F(n/p)\) with coefficient \(\lambda\) before using the excess \(g=(\rho-\lambda f)_+\) on triples, in units \(D_2=4x(1-x)\). On k prime, \(f=4u(1-u)\) and \(\rho=2u\) on our range, leaving exactly \(s_2\) unused. On k a forced semiprime the four-prime n is not in the target or either pair-only correction. The smallest two coordinates of \(n/p\) are u and at least \((1-u)a\); its largest is at least \((1-u)/2\). Hence \(\lambda F(n/p)_+\) leaves at least
\[
 s_3=\lambda u (8a(1-u)-2u),\qquad s_3-s_2\ge.48u.
\]
For \(s_2=0\) use \(.54(8\cdot.17\cdot.86-.28)>.48\); otherwise use \(2-.56(4-8\cdot.17)>.48\). Base changes from n to X and \(n/p\) to \(X/p\) give only \(o(1)\) in total by the fixed compact product caps. The shortfall of triple density \(m_{pq}\) below c forces at least \((c-m_{pq})_+\) semiprime k in these units up to the summed error in (1). Thus the available credit is at least the summand in (2). This acts **before** B32's Abel step; it does not claim new savings from recombining caps on the same set.

For an unconditional example on a fixed choice, assume the nonzero selection is held at one value throughout \(.025<x<.05\). On the box \(.054<u<.070\) we have \(p<q,\ 1/15<\beta<2/15,\ c=.605\). Mertens sends \(4x(1-x)\sigma_{pq}\) to \(4\,dx\,du/[u(1-u)]\). Even discarding the observed shortfall term, the liminf of \(J_X\) is therefore at least
\[
 4\cdot .025\cdot .016\cdot .605\,(4\lambda\cdot .93-2)
 = .0000085184,\ .0000445280,\ .0000805376
\]
at \(\lambda=.54,.55,.56\), respectively. This compares with the **same** selection, not an independently optimized one. More generally integrate just on applicable cells, or keep the observed term (2); do not count the same row again in a separate subtraction. There is not yet a positive twin lower bound here.
