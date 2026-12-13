# R6: a strict loss against the actual first moment and a cross-row charge

**Paper derivation for independent review.** Use the normalization and the actual ordered raw and leave-one-out capped statistics in [R5 lead §§1–4](../../round05/lead/adaptive-debit.md); all inputs are the previously derived prime estimates, not random labels. No claim of unproved decorrelation or of solving the twins problem. There are two comparisons below. **They are not additive to each other.**

Write \(a=7/40,\ I=(X,2X], L=\log X,S=\mathfrak S_2,M_0=X/L,H=SM_0/L,\ E=E_2\cup E_3\) where \(E_j=\{m\in I:P^-(m)>X^a,\Omega(m)=j\}\). Let \(q=P^-(m),u=\log_X q\), \(M_q=|\{m\in E:P^-(m)=q\}|\), \(w_q=M_q/M_0\). Put \(x=x_q=\sum_{m\in E,\ P^-(m)=q}\Lambda(m+2)/(SM_q)\), and use \(y=y_q\) for the same sum extended to all rough inputs of that row. Thus \(0\le x\le y\). Let \(N(F)\) count \(m\in F\) with \(m+2\) prime. As in R5, each such hit contributes at least \(1/H\) to the corresponding weighted sum. Proper powers and replacing \(\log(m+2)\) by \(L\) cost \(o(1)\) in any of the fixed bands below. The diagonal cost for the capped statistic is negligible by Lipschitz continuity, not by independence. Write \(K_0=12/5\).

## 1. A strict improvement on 2.4 times the true first moment

The low-row inputs are \(g=(1+\log(1/u-2))/(1-u)\), \(b=2\log(.6/u-2)/(.6-u)\), \(\ell=b/g,\ f_B=2/((4/7-u)g)\). We have \(w_q=(g+o(1))/q\), uniformly bounded x, and
\[
 \sum_{a<u<.2}w_q[(\ell-y)_++(x-f_B)_+]=o(1).
\]
On \(a<u\le.178\), the R5 lower estimate with fixed upper endpoint .178 yields \(\sum wy\ge 1.49\log(178/175)-o(1)\). For this comparison only, remove the higher shells to bound true x. The cofactor \(m/q\) in the removed part has three or four primes greater than \(X^a\) and its upper exponent relative to X is \(1-u+o(1)\). Put \(v=a/(1-a)=7/33\). By [the ordered prime box mass formula](../../round01/repository/two-shell.md) its mass is bounded, in units \(M_0/q\), by
\[
 \frac{c_3(v)+c_4(v)+o(1)}{.822},
 \quad c_3(v)=\frac12\int_v^{1-2v}\log((1-v-s)/v)\frac{ds}{s}<.329,\quad
 c_4(v)\le\frac{(1-4v)^3}{36v^3}<.011 .
\]
Here the denominator is bounded away from zero, and \(a/(1-u)\ge v\); these c-functions decrease with v by inclusion of their domains. The four-factor simplex bound uses \(s_i\ge v\) on the three free factors. To convert mass to an upper bound on shifted-prime hits use [R4 repository §§2–3](../../round04/repository/adaptive-double-hit.md) with the small distinguished prime q as the SW coordinate, the cofactor in the other variable. Equivalently, relax the cofactor cutoff to \(X^a\), which makes the variables independent apart from the product interval. The cofactor indicator is bounded and has no dependence on q. This gives
\[
 \sum_{a<u\le.178}w_q(y-x)\le \frac{10}3\frac{.340}{.822}\log(178/175)+o(1)<1.379\log(178/175)+o(1).
\]
On this band \(f_B\le f_B(.178)<1.84\). Indeed \(g\) decreases up to .22, since the numerator of its derivative has sign \(1+\log(1/u-2)-(1-u)/(u(1-2u))<0\). Hence
\[
 \liminf\left(K_0\frac{N(E)}H-\frac{\mathcal P_{K_0}}{S^2M_0}\right)
 \ge .56(1.49-1.379)\log(178/175)>.0010. \tag{1}
\]
This uses \(x(K_0-x)_+\ge .56x-x(x-f_B)_+\) in the band and nonnegativity elsewhere. It is a loss relative to the **actual** first moment, not relative to an upper bound on all rough hits.

## 2. A separate improvement over the R5 pooled envelope

Use \(K=K_0,\ \phi(x)=x\min(x,K_0)\) for the capped target, or \(K=10/3,\ \phi(x)=x^2\) for the raw target. On low rows \(a<u\le t=.2\), the slack in R5 is at least
\[
 \Delta=\ell^2+K(y-\ell)-x^2.
\]
On middle rows \(t<u\le V=.22\) it is \(\Delta=Ky-\phi(x)\). No change to the treatment of larger rows. On the middle band the R5 BFI upper argument (upper weight only) is still valid: \(V<2/7\), \(1<(4/7-V)/t<3\), with small fixed slack. Thus \(\sum_{\rm mid}w_q(x-f_B)_+=o(1)\), and \(f_B(V)<2.30\).

**An additional count.** Mark each prime \(X^t<r\le X^V\) dividing an input m with \(P^-(m)>X^a\) and \(m+2\) prime, counting each distinct r once, not requiring it to be least. Let C be the number of these marked hits. [R5 detached-mark §§1–2](../../round05/sieve/r5-detached-mark.md) extends to this band: choose \(\kappa\uparrow .39=(1-V)/2\) with \(2\kappa+V<1,\ 2\kappa+5V<2,\ \kappa>2a>1/3\). In the negative unmarked prefix every first square is at most \(X^{.35}\); the other squares follow from the even cubic tests. Thus the same two-bin split works for \(X^{2\delta}\le N\le X^{1/3+\delta}\) with \(d_2=r,\ d_1\le N X^{-.9\delta},\ d_3\le X^{\kappa+\delta}/N\). The two [Pascadi (4.15)](https://arxiv.org/html/2505.00653v2#S4) exponents are bounded by \(V+2\kappa+2\delta\) and \(5V+2\kappa+2\delta\). Choose \(\delta\) strictly inside both margins before passing to the limit. The remaining one- and two-long-coordinate arguments are unchanged as the modulus is now \(<X^{.611}\); the mark always exceeds the sieve range. Therefore
\[
 C/H\ge\frac2{.39}\log\frac{.39-a}{a}\log(1.1)-o(1)>1.055\log(1.1)-o(1). \tag{2}
\]

**Price of the overlaps.** Let \(z_q\) be the normalized, marked part of x in low rows. Such a mark can only occur in a triple \(m=qrs\) with s prime of exponent at least .58. It is unique there, so \(z_q\le x\). Put
\[
 D=\frac{10}3\frac{\log(1.1)}{.58},\qquad d(u)=D/g(u).
\]
Then
\[
 \sum_{\rm low}w_q(z_q-d(u))_+=o(1).
\]
Indeed for arbitrary selected low q, [R4 repository §3](../../round04/repository/adaptive-double-hit.md) applies with r the SW coordinate and the selected \(qs\) as the other coefficient. The smaller prime q and the large s are uniquely determined by their product. The mass of triples is at most \(\sum_{\rm selected}q^{-1}\cdot \log(1.1)/.58+o(1)\) in \(M_0\) units by PNT on s then prime harmonic measure on r. Select precisely the rows violating the target. Consequently \(\sum_{\rm low}w_qd=D\log(8/7)+o(1)<.768\log(1.1)+o(1)\). A tail hit in a low row has at most four distinct marks because at most five prime factors fit and q is not marked. A middle x-hit has at most two marks as three marked factors have product at most \(X^{.66}\); a middle tail hit has at most five.

**Using the same allowance twice would be wrong.** Instead take \(p=.048\). We have \(d(u)\ge D/g(a)>.195>4p\). The *joint* inequality in each low row is
\[
 \Delta\ \ge\ p\{\min(x,d)+4(y-x)\}-pd. \tag{3}
\]
To verify it assume \(x\le f_B,\ y\ge\ell\). If \(x\ge\ell\), use \(\Delta=K(y-x)+(K-x-\ell)(x-\ell)\ge K(y-x)\) by R5. Otherwise the minimum over y is at \(y=\ell\), as \(K>4p\). The difference of the sides is then
\[
 \ell^2-x^2-p\{\min(x,d)+4(\ell-x)\}+pd.
\]
It is concave on each side of d. At \(x=0\) its value is \((\ell-2p)^2+pd-4p^2\ge0\); at \(x=\ell\) it is \(p(d-\min(\ell,d))\ge0\); at \(x=d\le\ell\) it is \((\ell-d)(\ell+d-4p)\ge0\). This removes the activation penalty of charging only \(y-x\) while separately paying the full triple overlap. In the middle band \(\Delta\ge .10x+K(y-x)\ge p\{2x+5(y-x)\}\). The aggregate errors for these comparisons are \(o(1)\): replace x by \(\min(x,f_B)\), y by \(\max(y,\ell)\) on low rows, bound the changes by bounded multiples of the corresponding positive parts, and use \(z_q\le\min(x,d)+(z_q-d)_+\). Middle rows only require clipping x.

Every marked hit lies in one of these two bands by its least prime. Thus (2) and (3) give
\[
 \liminf\sum_{\rm low,mid}w_q\Delta\ \ge p(1.055-.768)\log(1.1)>.00129.
\]
Subtracting this **once** from the independent [R5 envelopes](../../round05/sieve/r5-audit-and-budget.md) gives
\[
 \limsup\frac{\mathcal P_{2.4}}{S^2M_0}<8.048205,\qquad
 \limsup\frac{\mathcal P}{S^2M_0}<11.633631.
\]
These numbers are nowhere near the sufficient 3.25. The new input is the incompatibility of an allocation saturating the old envelope with the forced marked counts and the actual possible overlaps. It is not an estimate of decorrelation after fixing two different cofactors.

**Checks.** Run **py -3 -B check_debit.py**. The script imports rational upper and lower log routines from R5 and uses 1024 outer-sum intervals for the decreasing three-prime integral. Only deterministic constants are checked. All endpoint inequalities have slack; as usual take X to infinity before removing smoothing, distribution and fixed-band margins.
