# R95c · A separate roughness decision for every actual prime mark

**Scope.** Paper calculation for each fixed \(h=+2,-2\), conditional only on the cited earlier **inputs** as paper proofs. Denote by
\([f]=H^{-1}\sum_{X<n\le2X}f(n)1_{\mathbb P}(n+h)\), with
\(H=\mathfrak S_2 X/\log^2 X\) as in [R95a](overlap.md). Keep its
\(a=.182,\ b=.206,\ F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2\),
\(B=[1_{\mathbb P}]\), \(V_j(I)=[F1_{\mu^2(n)=1,\ \Omega(n)=j,\ \log_X P^-(n)\in I}]\),
\(V_j=V_j((0,1])\), and
\[
 W=V_2((0,a])+V_2((b,1])+V_3((0,a]).
\]
This replaces a price on triples, **not** the total lower bound of [LD31 (1)](../long-divisors/phase.md). Its extra test only uses *non-target* rows, on the actual integers, including orders higher than three. Unlike the 274 fixed bins of R95a it permits different decisions even at consecutive primes, for an unbounded number of decisions. It does not prove any twin-prime lower bound.

## 1. Statistic and conclusions

Put \(J=(b,1/4],\ K=3.243310,\ v=\log_X p,\ d\xi(v)=dv/(v(1-v))\). For each **prime** p with \(v\in J\), set
\[
 \sigma_p=\frac{1}{(p-1)(1-v)},\quad
 \Lambda(v)=\log\frac{1-v-b}{b},\quad
 d(v)=K\Lambda(v)+(10/3-K)\log(2-3v),\quad
 w(v)=4v^2-8(v-.228)^2 .
\]
Use these unweighted-by-F counts, each already divided by H:
\[
 \begin{split}
 C_p&=[1_{\{p\mid n,\ \mu^2(n)=1,\ \Omega(n)=3,\ P^-(n)>X^b\}}],\\
 N_{p,s}&=[1_{\{p\mid n,\ P^-(n/p)>X^{(1-v)/(2s)}\}}],\qquad 3\le s\le5,\\
 E_{p,s}&=N_{p,s}-C_p,\qquad
 c(s)=4\left(1+\int_1^{s-2}\frac{\log t}{1+t}\,dt\right).
 \end{split}
\]
Here the cofactor test is made only after divisibility. Since \((1-v)/6<b\), E is a **nonnegative** count. To compute E directly, take the indicated rough quotients but skip every squarefree triple with all prime factors above \(X^b\). In particular no \(C_p\) measurement is needed as input. A semiprime with mark p is included in E; other examples are triples with one lower prime, and squarefree 4-or-more-factor rows with rough enough quotient. No prime n is eligible. If n has two marks, it can contribute in two different rows.

Define
\[
 A_p=\max\{0,\ \sup_{3\le s\le5}(E_{p,s}-(c(s)-d(v))\sigma_p)\},
 \qquad \mathcal A=\sum_{p:\,v\in J}w(v)A_p.                         \tag{1}
\]
For the two signs separately, the result is
\[
 \begin{array}{c|rr}
 {\rm allowed\ input}&\liminf(B+W-\mathcal A)>&T_h\\ \hline
 {\rm either}&2.80557878&2.80920440\\
 h=-2\ \text{with R93r-A (1)}&2.80629611&2.80948143
 \end{array}                                                        \tag{2}
\]
In the last column, \(\liminf(B+W^\natural)>T_h\), with
\[
 W^\natural=W-\max\left\{
 W-W_\diamond,\
 (\mathcal A-\varepsilon_h)_+,\
 \sum_{\ell=206}^{249}(\mathcal A_\ell-e_\ell)_+
 \right\},\qquad
 \varepsilon_h=\begin{cases}.00362562&\text{either},\\
                              .00318532&\text{minus with source}.
              \end{cases}                                         \tag{3}
\]
Here \(W_\diamond\) is [R95a (2)](overlap.md); \(\mathcal A_\ell\) restricts (1) to \(\ell<1000v\le\ell+1\); the directed fees \(e_\ell\) of §4 sum to .00665720250905. Thus the old floor for \(W_\diamond\) is retained while testing a **pointwise no larger** quantity. A liminf of \(W^\natural\) at most \(T_h\) for the corresponding sign would suffice for positive \(\limsup B\). This remains open.

## 2. Two positive-variation estimates

The essential estimates are
\[
 \sum_p(C_p-d(v)\sigma_p)_+=o(1),\qquad
 \sum_p\sup_{3\le s\le5}(N_{p,s}-c(s)\sigma_p)_+=o(1).              \tag{4}
\]
Here and below sums over p are on J. These are **not** assertions that every p has small relative error. We give details since a box bound on \(\log p/\log X\) alone cannot yield (4).

For the first estimate, put an arbitrary coefficient \(0\le b_p\le1\) on the marked p and write \(n=pqr,\ q<r\), with q,r the other two primes. Always use **q**, never the arbitrarily weighted p, as the Siegel–Walfisz axis. Its exponent y lies in \(b<y\le(1-v)/2+o(1)\le.397+o(1)\).

* For \(y\le1/3\) apply the [R76c](../../round76/correlation/cap.md) upper construction at level .6 with its second through fifth replacements, through cutoff .2 as in [R84c §1](../../round84/lead/joint.md). Every detached improvement has remaining square-prefix capacity \(>1/3\) and so admits this particular SW axis, regardless of whether it is least. The base list is unchanged. Opposed primes are at most \(X^{.2}\); all original factors exceed \(X^b\). Price per ordinary input mass is at most K.
* For \(1/3<y\le .397+o(1)\) deliberately pay the full \(10/3\). Use the unmodified upper list of level \(.6-50\delta\) and cutoff tending to .2 from below at level/cut ratio 3. Its odd cubic prefix tests imply the square tests. In [Pascadi v2, Prop. 4.4 (4.15), pp. 20–21](https://arxiv.org/pdf/2505.00653v2#page=20) fill slots 1,2 of capacities \(y-\delta,\ .6-y-49\delta\) greedily, keeping slot 3 empty. The tests give \(.6+y-49\delta<1,\ 3-3y-245\delta<2\); the small presieve modulus in slot 1 of exponent at most \(\delta/10\) leaves slack. This is the two-slot assignment of [R27 §4](../../round27/correlation/axis-lower.md), now on an **upper** list. No bound for a generic well-factorable sequence with an axis above \(3/8\) is used.

On product rectangles the q sequence is a genuine prime interval. The complementary pr sequence has multiplicity at most two, also after weighting by \(b_p\); this is the arbitrary leg in Prop. 4.4. One may divide by two before the estimate. Use the fixed large-prime cutoff, clipping of product/order boundaries and separation of remaining modulus comparisons of [CI §3](../../round20/sieve/CI-folded.md) and R27. In particular q,r order is first fixed by boxes, not encoded by placing an arbitrary phase on q. All boundary remainders for nonnegative coefficients are bounded by their versions with coefficients 1; a common thin neighborhood of dyadic exponent faces may be removed by the coarse unweighted product caps. Repeated factors cost a power saving. The main term needs no prime number theorem for the sequence \(b_p\): for each p separately, PNT on q and r gives ordinary mass
\[
 \frac{1}{p}\int_b^{(1-v)/2}\frac{dy}{y(1-v-y)}
 =\frac{\Lambda(v)}{p(1-v)}
\]
in units \(X/\log X\), up to \(o(1/p)\) uniformly, and the part \(y>1/3\) replaces \(\Lambda(v)\) by \(\log(2-3v)\). Indeed for fixed q the r interval has endpoints \(X/(pq),2X/(pq)\), with the order restriction affecting only an \(O(1/\log X)\) layer at the top. All powers are uniformly positive. Replacing p in the denominator by \(p-1\) is negligible in total. The two prices consequently give \(\sum b_p C_p\le\sum b_p d(v)\sigma_p+o(1)\) uniformly in the entire vector; choose the signs of the positive deviations.

For the second estimate, fix s first. Reverse orientation: take the genuine prime at \(n+h\) as input, and put p, with arbitrary coefficient \(b_p\), in **modulus slot 2**. Use the basic upper suffix on the quotient through \((1-v)/(2s)\), at level tending to \(d_0=(1-v)/2\). A medium HB3 axis \(\rho\le1/3+\delta\) allows slots \(1,3\) of capacities \(\rho-\delta,d_0-\rho-49\delta\), with \(2d_0+v=1,\ 2d_0+5v=1+4v\le2\). The suffix has square prefixes, p lies strictly above its cutoff, and the total level tends to at most \(5/8\). In the absence of such an axis use [R27 §3](../../round27/correlation/axis-lower.md): the long-axis absolute remainder is uniform in the bounded marked coefficient. Take lower levels and slightly smaller cutoffs on fixed v cells, use the standard small presieve, then let the margins and mesh tend to zero; the compact parameter range makes the price continuous. At \(v=1/4\) the level reduction supplies the required slack. The prime input is in class h modulo the product of odd labels; p has local factor \(1/(p-1)\). Thus [R95b §2](radial.md)'s dimension-one price \(2/d_0\) times the bracket in \(c(s)/4\) gives the stated \(c(s)\sigma_p\). The endpoints of the prime-input dyad may be translated by h at negligible cost. This proves the positive-variation estimate at fixed s by choosing the coefficient vector afresh. For a fixed finite s mesh, a maximum is bounded by a sum of the positive parts. To fill between mesh points use the **next higher** endpoint, since \(N_{p,s}\) increases with s. The accumulated price error is bounded by the modulus of continuity of c times \(\sum\sigma_p=O(1)\); refine after taking the limsup. This proves (4), with no growing union of error terms.

## 3. Paying for two simultaneous incidences

Let \(D_3=8xy-2(1-2z)_+^2\) at ordered exponents \(x\le y\le z,\ x+y+z=1\), \(d\nu=dx\,dy/(xyz)\). Use \(\log_n\) in D and \(\log_X\) in the cuts and w; the difference in limiting weight is \(o(1)\) by the coarse cap. On \(x>b\), at most two coordinates are in J. With two, \(z\ge.5\) and
\[
 D_3-w(x)-w(y)=4(x+y-2\cdot.228)^2.
\]
With only one, \(D_3\ge 8b^2>1/4\ge w(v)\), by monotonicity in y at fixed x and the minimum at equal first two factors. Hence \(D_3-\sum_{v\in J}w(v)\) on the individual triple is nonnegative. This last sum means incidences, not an integral.

For every p, writing \(l_p=\sup_s(N_{p,s}-c(s)\sigma_p)_+\),
\[
 C_p+A_p\le d(v)\sigma_p+(C_p-d(v)\sigma_p)_++ l_p.                \tag{5}
\]
Indeed when the nonzero branch of the supremum is used, \(C_p+E_{p,s}=N_{p,s}\). Thus the aggregate of all weighted left sides is at most \(\int_J w d\,d\xi+o(1)\) by (4). For the residual triple weight use just the unmarked K cap on the whole region \(x>b\), by the true **least** SW prime. The ordinary measure of incidence at v is \(\Lambda(v)d\xi(v)\), since the remaining two primes are ordered once. The K components cancel against the corresponding subtractions in the residual. We obtain
\[
 \limsup\big(V_3((b,1])+\mathcal A\big)
 \le K M_3(b)+(10/3-K)\int_Jw(v)\log(2-3v)d\xi(v),
 \qquad M_3(b)=\int_{x>b}D_3d\nu.                                    \tag{6}
\]
For minus only one may deduct the additional
\( (30/49)(K m_3(2/7)-3/20)\)
as in R95a §3, with \(m_3\) unweighted. This sector has no marked factor. The same R95a receipt is **not** also deducted. Subtract (6) and the middle-band joint charge .372103761 from 3.85059995 for the first column of (2); the middle charge is .374572497 reduced by more than .0024687369 in [fractional §3](../../community/batch30/fractional.md). Even when an E row includes some lower triple, the signed subtraction is of that actual count; we have not subtracted a second saving on its ordinary price.

## 4. Retaining the old threshold and a local option

The original bill for high triples in R95a §4, combined with the same middle charge and LD31, gives the last column with \(W_\diamond\). The global option in (3) follows by subtracting the first-column lower bound from \(T_h\), rounding the difference up (use the **unrounded** expression (6)). For the local option take any subcollection of the 44 bins. In the proof of (6) perform the marking only there and charge the **residual** weight by R95a's original density \(K_{\rm old}-\omega\), not by K. Wherever a marked coordinate can occur this old price density is at least 3.14 (R95a checks \(0\le\omega<.1\)); it is not a lower bound on the true count. The source sector is untouched. Thus compared with the old **unmarked** bill the increase is at most the sum over selected bins of
\[
 e_\ell^*=\int_{\ell/1000}^{(\ell+1)/1000}
 w(v)\{(K-3.14)\Lambda(v)+(10/3-K)\log(2-3v)\}\,d\xi(v).
\]
Indeed the old integrated weight with its full piecewise density was already below the directed unmarked bill, before changing the weight. A bin remains valid even if another mark of the same triple goes in a second selected bin, by the square identity above. Round these fees up to \(e_\ell\) as specified below. There are finitely many choices and selecting the bins with positive net gain gives the sum in (3). Taking a **maximum**, not a sum, combines the three tests, all with coefficient 1 on B.

## 5. Reproduction and diagnostics

Run **py -3 -B adaptive95.py --fees**. The script imports the pinned rational \(M_3,m_j\) routines from LD13/R84. In \(R=10^5\) mesh cells, w and \(v(1-v)\) increase, while \(\Lambda,\log(2-3v)\) decrease. It bounds each separately by the appropriate endpoint; scale \(10^{20}\). For the two logs take the atanh series through odd power 65, propagating upper and lower integer powers; the upper tail costs less than one unit at this scale since the parameter is at most \(1/2\). Each group of 100 fee cells is rounded up to \(10^{-14}\). Their 44 numerators sum to 665720250905. The extra integral including \(10/3-K\) is below .001266787043; the whole right side of (6) is below .672917404 and the optional source credit exceeds .0007173255.

To illustrate the different sufficient tests, take an **abstract** ordinary prime-factor profile and, separately, one with twice the ordinary mass on even orders and zero on odd orders. No claim is made that either is an integer prime correlation. In these profiles use just the fixed decision \(s=5\) on every mark. With \(m_1=1,\ m_2(t)=\log((1-t)/t)\) and the same unordered higher product masses \(m_j(t)\), the E densities relative to \(d\xi\) are respectively
\[
 \sum_{j=1}^{9}m_j(.1)-\Lambda(v),\qquad
 2\sum_{1\le j\le9,\ j\ \rm odd}m_j(.1).
\]
The cofactor has size exponent \(1-v\); its relative cut is \(1/10\). The tenth layer has zero limiting volume. The resulting lower estimates on \(\mathcal A\) are .11779359 and .16996443 respectively, before the global fee. Even using only the raw semiprime incidences in place of E gives .01532819 and .06704205. These continuous-profile calculations make no assertion about fluctuations at individual primes. The parity stress value of W is 3.808 and even the indicated fixed \(s=5\) correction is far from excluding it. The open task is a signed estimate on the **actual** residual test, not the derivation of (4).
