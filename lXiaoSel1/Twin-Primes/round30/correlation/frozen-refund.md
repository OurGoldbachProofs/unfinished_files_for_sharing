# R30 · Recovering cost on the entire frozen lower-sieve error

**Paper result, same inputs as [R29](../../round29/lead/balance.md).** At the original rough cutoff .265, for either fixed smooth nonnegative unit-mass weight in the dyad or the sharp interval, use its \(P,F,G,Y,N,b,Q,Z,\bar D,\bar T,H\). In particular \(Q=\langle F,P\rangle\) is the symmetric price, not either individual observed orientation. We get
\[
\begin{aligned}
 \limsup N&<5.746222,\\
 \limsup\{Q+(b+[F,F]+Z+\langle F,G\rangle)/2\}&<2.829163,\\
 \limsup(\bar D-.26346\bar T)/H&<2.083792 .
\end{aligned}                                                       \tag{1}
\]
No prime-pair lower bound follows. The method distinguishes a **pointwise nonnegative integer error** of the lower test from a gain in an averaged sieve price.

## 1. Which input may be routed?

Use L of [R29 §2](../../round29/lead/balance.md), without the R28 genuine two-position supplement. Let \(B=Y-L\ge0,\ m=m_X(Y),\ \ell=m_X(L)\). Freeze L with its true small presieve and all its actual cutoffs first. On that presieve the tested interval of eligible primes starts above the fixed small cutoff and ends at the rough threshold. The initial lower sum screens to exponent \(1/7\) and then subtracts a sum indexed by \(q>1/7\) (allowing the standard vanishing level margins). Here and below prime letters in inequalities denote their exponents to base X. The subtraction for q tests survival below q on the quotient. On the exact indicator level this is just exclusion according to the actual least prime.

The error B splits into nonnegative **copies** indexed by decreasing distinct selected exponents \(q=q_1>p=q_2>\cdots>q_j\), j even. Each copy ends at the first missing positive term on its branch and counts exact survival below the last exponent, so the last exponent is the actual least one. This follows by iterating
\(1_{\text{survive}}=1-\sum_s1_{\text{survive below }s}\)
over eligible divisors. When a positive term is omitted the entire genuine child is part of the error. When it is retained continue the expansion with alternating signs; on the negative steps a full majorant retains the next expansion's constant term. A smaller upper cutoff in the first subtraction only means that the extra positive children have all been omitted. The finite Rosser trees, including replacements in positions 2, 3 and 4, have exactly this form by [R15 §2](../../round15/lead/two-mark-gate.md), [third mark §1](../../round16/repository/third-mark.md) and [fourth mark §1](../../round16/repository/fourth-mark.md). Distinct choices may contribute on the same integer; their multiplicity belongs to B. Off the true presieve B is zero. We may neglect repeated prime factors at a power cost at each fixed cutoff.

Put
\[
 s(q)=\min((1-q)/2,1-5q/2),\qquad B_0(q)=\max(4/7,q+s(q)).
\]
Two facts follow for the **full unrefunded** L, not for its numeric mean alone:

* At j=2 the limiting rejection region is \(1/7<q\le.265,\ s(q)/3<p<q\). Indeed the first cutoff \(\min(q,s(q)/2)\) exceeds the cube threshold \(s(q)/3\), and any p above that cutoff is also omitted. At \(q\le1/7\) the condition \(q+3p\ge4/7\) has no interior. Later replacements act only inside strict accepted pairs. In particular the price below may be charged on the rejected region because **the .00345842 genuine supplement was not taken**.
* At \(j\ge4\), \(p\le1/7+o(1)<.144\) by the first acceptance. The failure implies \(q+\sum_{i=2}^j q_i+2q_j\ge4/7-o(1)\): the ordinary even cube failure has its full selected prefix, and all the inserted prefixes have limiting levels at least \(B_0\ge4/7\). Here the small error is in the auxiliary limits. Thus \(\sum_{i=2}^j q_i\ge(3/5)(.570-.265)>.18\) for small enough margins. If any of these exponents exceeds .09 use that one; otherwise accumulate until first reaching .09. This supplies a proper subproduct in \([.09,.18]\) for **every such copy**, regardless of tree depth.

Use compact interiors with strict margins first. In j=2 moving guard strips have vanishing ordinary weight by the genuine least-prime density below on fixed powers (in particular \(p>.11\) throughout for sufficiently small slack). The higher-depth estimate uses the uniform .570 margin instead of a sum of discarded boundary widths.

## 2. Applying the other test to frozen inputs

Let \(K,E,G_*,e_*,A_0,t,m_+\) be as in R29:
\[
 K=T_{.144}(1-k/2),\quad E=T_{.144}(k/2-1)_+,\quad
 G_*=3.039989,\ e_*=.05674309,\ A_0=10/3-.06501144,\
 t=.87941985,\ m_+=2.11765021.
\]
Here k counts distinct marks of exponent in \((.144,.265]\) and \(Y\le K+E\). Against the genuine portions of B we can upper-bound K by the [R26 adaptive block test](../../round26/repository/adaptive-surplus.md), shortened to .265 as in [R29 lower §2](../../round29/correlation/joint-floor.md). In particular this is **not** an adaptive modification of L. All auxiliary choices of that second comparison are independent once L is frozen; take their limits before removing the L parameters. At each fixed cutoff B and its copies are bounded functions of finitely many ordered genuine primes. The SW input may use a proper subproduct, by [R27 §2](../../round27/repository/dual-failure.md) and its cited fixed-factor argument: one true prime in that product varies in fixed boxes, the rest are convolution coefficients, and any ordering and support restrictions are imposed by the finite cuts. For each block one chooses an available axis and replaces the **entire** old block only if its guaranteed price is better. Use of \(\sigma\) as an axis for the improved block requires \(P(\sigma)>.6\) or \(P(\sigma+v)>.6\), \(P(x)=\min(1-x,.4+.6x)\), hence the selected exponent is less than .4. The original unchanged price is available through the least selected true prime of exponent at most .265. No sign-adapted SW assertion is used.

all_failures.py imports the shortened R29 block table of first positions \(25\le i\le52\), with scales \(1/6000\) on the input and \(1/(2\cdot10^{15})\) for savings. Every true axis in \([.09,.245]\) gives total guaranteed saving at least \(\gamma=.00104\) per unit of ordinary mass. This covers all higher-depth copies and all two-position copies except \(p>.245\). The latter have total mass at most
\[
        J=\frac{.57\cdot .020^2}{2\cdot .245^3}<.007752.                 \tag{2}
\]
Indeed the ordinary mass of a genuine two-label copy, with terminal least p and remaining primes unrestricted above p, is
\[
      \omega((1-q-p)/p)\frac{dq\,dp}{qp^2}.
\]
This is the same fixed-product density as [R27 §2](../../round27/repository/dual-failure.md). The Buchstab argument is at least \(94/53\); on \([94/53,2]\) its reciprocal is between .50 and .57, on \([2,3]\) the bounds follow from \((1+\log(v-1))/v\), and thereafter \(.558\le\omega\le.57\) as in that note. The area of the exceptional triangle is \(.020^2/2\). Even on these copies the original G price remains available.

## 3. Credits above the uniform price, not in addition to an overlapping test

For a coarse cell of width \(d/N_0\) with \(N_0\mid6000\), take each block's minimum certified saving over its \(6000d/N_0\) full fine subcells. This is safe: the actual subproduct may be refined in advance with the common genuine input partition, so the containing subcell gives at least that value. Take a maximum among alternative axes separately in each block and sum the resulting savings; denote that **certified** price by s. Use the following three nonnegative increments above the payment of §2.

1. For the j=2 region use a mesh \(1/1500\), axes \(q,p,q+p\), and charge \((s-\gamma)_+\). The partner product is nonempty since \(q+p\le.53\). With i,j the lower q,p indices, strict cells satisfy \(7i>N_0,\ j+1\le i,\ 6j>\min(N_0-i,2N_0-5i)\). Multiply by the lower ordinary mass \(N_0 c/((i+1)(j+1)^2)\) with \(c=.558\) if \(N_0-i-j-2\ge3(j+1)\), and .50 otherwise. Even for the exceptional part in (2), where no initial payment is certain, using the positive excess over \(\gamma\) is safe.
2. On the same retained cells, if the remainder consists of exactly two primes \(p<w<z\) with \(z=1-q-p-w\) in the limit, add the axes \(w,z,q+w,p+w\). Charge only \((s_{\rm new}-\max(s,\gamma))_+\). At index k for w keep \(k\ge j+1,\ N_0-i-j-k-3\ge k+1\), so the z price spans three cells. Take the ordinary lower mass \(N_0/((i+1)(j+1)(k+1)(N_0-i-j-k))\). There is no hidden factor of two: w,z are ordered, and q is the designated first label even if w is larger than q.
3. For a disjoint j=4 part use a mesh \(1/500\) and descending \(q>p>w>r\) with \(r\ge.05\) the genuine least, a strict accepted first pair \(q+3p<B_0(q)\), and \(q+p+w+3r>.625\). Every selected w appears as a negative term after an accepted pair; no fourth replacement can reach the last displayed threshold. Hence these are actual first failures. The script enforces the upper bound on p at the lower total price over the cell and uses the lower corner for rejection. Among all fifteen nonempty subsets of the four positions take the per-block maximum, charging \((s-\gamma)_+\) only. There is always unlabelled mass at least \(1-.265-3/7>.30\). The density is \(\omega((1-q-p-w-r)/r)\,dq\,dp\,dw\,dr/(qpwr^2)\); its argument is above two. Use the same .558/.50 rule at the adverse corners.

Polyhedral equality boundaries are removed by inner approximation. All denominators are evaluated at their separate upper endpoints; volume and harmonic factors are combined before flooring. Sums are over labelled copies, not a partition by the number of possible choices of a label. The three integer totals in \(2\cdot10^{15}\) units are
\[
 \begin{array}{c|rr}
 &\text{cells}&\text{lower numerator}\\\hline
 2&19416&20378472474188\\
 2\text{ with two remaining primes}&3566487&3666993323607\\
 4&238246&5079182300919.
 \end{array}
\]
Write \(\delta_*=.014562324049357\) for their combined price. The result, orientation by orientation, is
\[
             [B,K]\le (G_*-\gamma)(m-\ell)+\gamma J-\delta_*+\mathrm{err}. \tag{3}
\]
Here (2) was used once to extend the uniform base; it is not a moment assumption on B.

## 4. Endpoints

As in [R29 §§3–4](../../round29/lead/balance.md), use \([L,Y]=\ell m+\mathrm{err}\) and \([B,E]=[Y,E]-[L,E]\le(A_0-\ell)e+\mathrm{err}\). Thus
\[
 N\le m_+t+(G_*-\gamma)(m_+-t)+(A_0-t)e_*+\gamma J-\delta_*+\mathrm{err}
   <5.746222+\mathrm{err}.
\]
After using \(m-\ell\ge0\), the coefficient of \(\ell\) is negative, and \(\ell\le m<A_0\). The exact arithmetic gives 5.746221965866 or less. Deducting the R27 true \(\langle G,Y\rangle>.08789716\) once, dividing by two and applying the R29 signed identity gives (1). Use smooth comparison on the terminal nonnegative quantities before deriving the signed statement on the sharp interval. Reproduce with Python 3, NumPy and assertions enabled.
