# R46 · A sharp four-capacity variance and fewer small factors

**Scope.** This replaces the large lower cutoff on the number of slots in [R45 one-pool](../../round45/lead/one-pool.md) by a multiple of the *external* band count K in [Hughes v1, Thm. 36](https://arxiv.org/html/2612.15815v1#S10). K itself is not evaluated here. The result is about two possibly different replacement primes, not about twins. The analytic inputs are those of one-pool and [R46 reciprocal §§1–4](reciprocal.md). The finite calculation is independent; its exact certificate is [four_quadratic.py](four_quadratic.py).

## 1. Statement and the averaged test

Choose K for \(A=50,c=2,\vartheta=1/3,\kappa=1/20\) as in one-pool. It is enough to take
\[
                  n\ge K+1,\qquad n>12.10(K-1).                     \tag{1}
\]
For each such n one obtains the conclusion of R45 one-pool §1 with .0147 replaced by some fixed \(c'>0\) (depending on the slack). In particular the multiplier a has \(n+1\) distinct prime factors. If the extra power-sized prime and the demand for a **power-sized** multiplier are both omitted, one may instead have \(\Omega(a)=n\), more than \(\exp(J/3)\) such multipliers exceeding \(\exp(J/2)\), and the same one-pool partner and fixed-length grid conclusions. The extra external assumptions for lengths beyond three are unchanged.

Write \(\gamma\) for the exponent of the extra prime (or zero with this prime absent), \(D=1/(1+\gamma)\), and let \(d\) denote an admissible sieve level exponent from reciprocal §4 with \(d>(1+\gamma)/2\). Set \(k=2/d\). In the one-pool experiment denote by z the **full**, nonnegative normalized count in a uniformly chosen one of the four rectangles, with the same normalization \(\log(XY_i)/S_W\) and including randomness in i and the remaining primes and classes. We have
\[
 \mathbb E z=D+o(1),\qquad
 \mathbb E z^2\le D^2+\frac{K-1}{n}(4D-D^2)+o(1).                    \tag{2}
\]
Indeed in one-pool §2 take the whole small sign vector and macro class fixed; average F over the single deleted slot i, with the other slots and the extra prime still random. Its squared distance to D, averaged over i, is at most \((K-1)/n\) times that for F, plus \(o(1)\), by the same orthogonal decomposition. The K-slot conditional means hold in squared average by the uniform \(4+o(1)\) upper bound on F. The change \(\log X\to\log(XY_i)\) is negligible. Now averaging over the signs, including the sign at i and the macro class, selects exactly the distribution of z. There is **no** rectangle union bound or Chebyshev loss. When the extra prime is absent, omit it also in the definition of F and the outside cofactor, and take \(Z(1+1/(3J))=X\prod_iY_i\). Tuple density only improves. The proof uses 4, not k, for F: the arbitrary-selector estimate requires a free micro axis and is not an upper bound for F with that axis fixed.

Suppose no cell contains a positive proportion, on a positive proportion of the samples, of vertices with both scores above a small fixed threshold. Quantitatively, assume the probability that some cell has more than \(\lambda^2/C_0\) such vertices is \(\le\lambda\), where \(C_0\) is the uniform second-moment bound from one-pool §3 and the score threshold is \(\lambda>0\). In the other samples color by the higher score. The loss on each cell pair is at most \(4\lambda\), and the arbitrary-selector bound gives, up to cyclic ordering, four inequalities
\[
   z_i\le k\,u_i(1-u_{i+1})+\epsilon,\qquad
   0\le u_i\le1,\quad u_5=u_1,\qquad
   \epsilon=4\lambda+k/(R_0-2)+o(1).                                  \tag{3}
\]
Here \(R_0\) is the fixed prime cutoff for W. Indeed the two signs alternate, giving capacities \(xz,yw,(1-x)(1-w),(1-y)(1-z)\) for the four proportions \(x,y,z,w\) (the z in this list alone denotes a color fraction). One may use \(u=(x,1-z,y,1-w)\). In the exceptional samples all counts are bounded by \(4+o(1)\) via F. Define \(q_i=(z_i-\epsilon)_+/k\) off the exception, zero on it. Their first and second moments differ from those of \(z_i/k\) by \(O(\lambda+1/(R_0-2))+o(1)\).

A quick bound needs no certificate. By AM–GM the sum of the four \(\sqrt{q_i}\) is at most 2. Thus \(E\sqrt q\le1/2\); by Hölder \(E q^2\ge4(E q)^3\). Consequently (2) must allow \(E z^2\ge4D^3/k\) up to arbitrarily small fixed tolerance. As \(\gamma\downarrow0,\ d\uparrow5/9,\ k\downarrow18/5\), this already suffices for \(n>27(K-1)\). We improve this below.

## 2. Sharp quadratic inequality

For any four nonnegative numbers \(q_i\le u_i(1-u_{i+1})\), let \(t_*\) solve \((1+t)(1-t)^3=1/4\) in \((0,1)\). It is unique by strict decrease. Then
\[
 \sum_i q_i^2\ge \tfrac14+C_*\Big(\sum_i q_i-1\Big),\qquad
 C_*=2+\frac{(1-t_*)^4-1/4}{t_*^2}\in(1.216575,1.216576).           \tag{4}
\]
The slope is optimal. Take \(u=(0,1,1-t_*,t_*)\) and the four full capacities, which have sum \(1+t_*^2>1\) and squared sum \(2t_*^2+(1-t_*)^4\). Equal halves attain equality at total 1. These examples may be rotated randomly, so requiring four equal means does not exclude them.

Here is the proof, with a finite exact exhaustion away from the equality neighborhoods. For total \(\sum q_i\le1\), Jensen gives the result at any slope at least \(1/2\). For other totals an increased slope is a stronger assertion. At slope C, minimization in each q amounts to choosing \(\min(C/2,u_i(1-u_{i+1}))\); (4) at this slope is equivalent to
\[
    \sum_i (C/2-u_i(1-u_{i+1}))_+^2\ge(C-1/2)^2.                     \tag{5}
\]
We use \(C=6083/5000=1.2166>C_*\) away from four corner regions. The rational enclosure follows by bracketing \(t_*\) between .44245599 and .44245601 and evaluating numerator and denominator outward as in the script.

*Central region.* If \(v_i=u_i-1/2,\ |v_i|\le1/8\), no term clips. Subtract the right side from the left in (5). The quadratic part is
\(\tfrac12\sum v_i^2+(C-1)\sum v_i v_{i+1}\), hence at least \((1.5-C)\sum v_i^2\). The cubic part is \(-\sum(v_i-v_{i+1})v_i v_{i+1}\), bounded below by \(-\tfrac14\sum v_i^2\); the quartic part is nonnegative. The linear part cancels. This proves (5) here.

*Corner regions.* Cyclically suppose \(u_1\le1/16,\ u_2\ge15/16,\ u_3\in[1/2,5/8],\ u_4\in[3/8,1/2]\). Use \(C=C_*\). All capacities are at most \(1/2\). The left side of (5) decreases on moving \(u_1\) down to zero and \(u_2\) up to one: for either motion the favorable half-derivative is at least \((C/2-.5)(3/8)\), larger than the adverse \(C/32\). The remaining three capacities are \(a=1-u_3,b=u_4,(1-a)(1-b)\). Holding \(a+b\) fixed, replacing a,b by their mean t decreases the first two squared costs in aggregate and increases the last capacity by AM–GM, hence decreases its cost too. It suffices that
\(2+((1-t)^4-1/4)/t^2\ge C_*\).
The derivative has the sign of \(1/4-(1+t)(1-t)^3\), proving this bound.

## 3. Exact enclosure on the complement

The script starts with \([0,1]^4\), subdividing a box into 16 equal children if not yet certified. On an axis the endpoints are \(a/D_0,(a+1)/D_0\). The degree-two Bernstein control values for that coordinate are \((2a,2a+1,2a+2)/(2D_0)\), and for its square are \((a^2,a(a+1),(a+1)^2)/D_0^2\). For the complemented next coordinate use the corresponding reversed list with lower endpoint numerator \(b=D_0-1-a_{\rm next}\). If \((a+1)(b+1)/D_0^2>C/2\), lower-bound the entire edge contribution by zero. Otherwise it is a polynomial, and at the two control indices its coefficient after multiplication by \(4Q^2D_0^4\), \(C=P/Q\), equals
\[
       P^2 D_0^4-PQ D_0^2 u v+4Q^2 y z ,
\]
with u,v the integer linear numerators and y,z the integer square numerators just listed. The script sums these coefficients cyclically, minimizing over the second and fourth indices independently at fixed first and third. If the minimum is at least \((2P-Q)^2D_0^4\), nonnegativity and partition of unity of the Bernstein basis prove (5) throughout the box. The script never continues past its safety depth without raising an error. It terminates with **137 splits, 2026 polynomial leaves, 14 central leaves and 16 corner leaves**, all exact integers. This completes the sharp bound.

## 4. Arithmetic consequence

Taking the uniform four-way average in (4), (2)–(3) would force
\[
       D^2+\frac{K-1}n(4D-D^2)
           \ \ge\ k C_*D+\frac{k^2}4(1/4-C_*)
\]
up to arbitrarily small fixed errors. At the limiting point \(D=1,\ k=18/5\) the right side minus 1 equals
\[
                .36 C_*-.19>.247967-10^{-9}>3/12.10 .
\]
The strict excess over \(3/12.10\) is all that is needed. Therefore under (1) choose \(\gamma>0\) sufficiently small and \(d<(5-\gamma)/9\) sufficiently close to \(5/9\) to keep a strict gap, or take \(\gamma=0\) in the version without an auxiliary prime. Then choose \(R_0\) sufficiently large and \(\lambda\) sufficiently small, and finally take X sufficiently large. This contradicts the stated exception bound and yields a fixed positive proportion of successes.

The extraction and grid proof now follow exactly as in one-pool §4, taking any \(0<c'<\gamma/(1+\gamma)\) when the auxiliary prime is used. If it is not used the n base coordinates are the \(n-1\) remaining small primes and one successful vertex, all still in disjoint intervals of log-length \(>.9J\). The count of distinct multipliers and each of the two partner counts exceed \(\exp(J/3)\) by the same density argument. No preassigned multiplier, or the case \(n=1\), is obtained by this choice of parameters.
