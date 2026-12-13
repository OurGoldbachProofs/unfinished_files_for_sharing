# R28 · Actual fixed-shift floors for ZZ and its joint price with PF

**Status.** Paper deduction with directed arithmetic and the existing distribution inputs of [CI](../../round20/sieve/CI-folded.md), especially Pascadi v2, Prop. 4.4. We give partial lower estimates for [batch 05, ZZ and PF](../../community/batch05/arithmetic-targets.md), not a twin-prime conclusion. These are true integer inputs; no product-of-marginals model is used for the two endpoints. There is no stand-alone positive lower bound on PF here.

Adopt the precise definitions of that note §§1–2, including \(H\), the smooth nonnegative V of unit integral, \(a=.144,b=.272\), \(P,T,k,C,K,E,F,L,Z\) and \([A,B]\). Here \(L\) always denotes the **witness count**, \(L_2\) its length-two part, \(F\) the four-prime indicator with three marks, \(Z=C+L/2\), \(C=K+E-P\), and \({\cal P}=[P,F]+[F,P]\). Use \(\langle A,B\rangle=([A,B]+[B,A])/2\). Then on the original shift
\[
\begin{split}
  \liminf ([Z,Z]-[P,P]) &> 2.21580,\\
  \liminf ([Z,Z]+{\cal P}/2-[P,P]) &> 2.44927,\\
  \liminf [E,L_2],\ \liminf[L_2,E] &> .00006969.                    \tag{1}
\end{split}
\]
The second line is the joint lower price, **not an increment to add to the first**. By positivity of the prime square, the first two bounds hold also without subtracting it. The proved unconditional lower floors for ZZ and the joint price thus still fall short of 3.53 and 3.6099879500324 by about 1.3142 and 1.16072, respectively. The term involving \(L_2\) is included in both, and not to be charged again. These are estimates in the same paper framework as the prior rounds, not a check of every external theorem or a claim of optimality.

## 1. Reverse the majorization and retain the positive square

Use the **unmodified** \(W\) of batch 05 §2, not the smaller-mean improved sieve of R26. In particular the remaining level at a mark q is the stated
\(t(q)=.6-q\) for \(q\le .2\) and \(\min((1-q)/2,1-5q/2)\) above .2. We have
\[
 D=W-K-L/2\ge0,\qquad R=W+E-Z=P+D\ge P.
\]
This uses exactly the witness charges of batch 05, including the earlier test with 3.1 at length four. The first positive term below is therefore at least the full prime square, not a square of a signed error. For \(g=m_X(W),z=m_X(Z),e=m_X(E)\), linearity and the common transfer give
\[
 [Z,Z]=g(2z-g-2e)+[R,R]-[E,E]+2\langle E,Z\rangle+\mathrm{err}.          \tag{2}
\]
Indeed expand \(R=W+E-Z\), using the W transfer for W, E and Z in both orientations. The extension to Z costs no further distribution assumption: C is a true prime-product input; both witness counts have a number of factors bounded at the fixed cutoff .01 by batch 05 §2. Count each distinguished tuple with its multiplicity, sort the remaining primes, and use the same true box transfer of [R26 §2](../../round26/lead/two-slots.md). The tests on the finitely many log coordinates and their linear sums are fixed polyhedral cuts, with boundary strips treated before and after HB3 as in CI §3. Repeated primes are negligible on the fixed rough support by summing square divisibilities with bounded weights (including W at fixed auxiliary choices). Neither the true mass of Z nor the event of a witness is replaced by a product of probabilities across the shift. Take X first, then the presieve accuracy, slack, and cell and strip limits of that proof.

In the first use of (2), retain \(2\langle E,Z\rangle\ge\langle E,L_2\rangle\), since \(C\ge0\). In the second use \(Z=K+E-P+L/2\), set \(A=E-F/2\ge0\), and add \({\cal P}/2=\langle P,F\rangle\). This gives
\[
 [Z,Z]+{\cal P}/2-[P,P]\ \ge\
 g(2z-g-2e)+2\langle E,K\rangle - 2\langle P,A\rangle
       +\langle E,L_2\rangle+\mathrm{err} .                             \tag{3}
\]
Here the coefficient of \([E,E]\) was **positive one** before discarding it. This step avoids charging either the entire E mass as a prime input or a second copy of the ordered overlap.

## 2. True signed lower input and the remaining prime cost

Write \(e_\infty=\lim e,\ f=\lim m_X(F)\). In either orientation,
\[
 \liminf[E,K]\ge k_* e_\infty,\qquad
 \limsup[P,A]\le(10/3)(e_\infty-f/2),
\]
where
\[
 k_*=\frac{10}{3}\log\frac{.6-a}{a}
 -2\log\frac{1-a}{3a}-\log\frac{3b}{2-5b}>2.23162.                     \tag{4}
\]
For the second inequality apply the positive Rosser test through .210 at level tending to .6 against the genuine nonnegative product boxes of A. The elementary upper price \(2/.6\) applies since \(1<.6/.210<3\); this is just the unmodified positive support transfer of [R17](../../round17/repository/product-refund.md) as used in [R21 §2](../../round21/correlation/e-mass.md). The endpoints need no extra primality criterion on A. Its least factor has exponent in \([a,.25+o(1)]\), as E requires at least four factors since \(3b<1\).

For (4) follow [R24 §3](../../round24/lead/rough-pairs.md) using \(K=T(1-k/2)\) and the present cutoffs. Against the true E input, the subtracted whole-mark cost in units of ordinary input mass is at most
\[
  \int_a^b\frac{2\,dv}{v x(v)}=
      4\log\frac{1-a}{3a}+2\log\frac{3b}{2-5b},\qquad
  x(v)=\min((1-v)/2,1-5v/2).
\]
Indeed \(2a<.320\le x\le .428<3a\), so this is the upper profile through a. The least true axis is smaller than x; the detached mark goes into slot 2, the remaining upper list into slots 1 and 3. The coefficient in K is one half. Here the detached x is used across the entire band, not the t of W.

For the positive T part use negative Rosser support at level tending to .6. At \(s=.6/a>4\) the first expression in (4) is **a lower bound**, not an asserted equality: \(sF_{\rm lin}(s)\) is nondecreasing from \(2e^\gamma\), hence \(sf_{\rm lin}(s)\ge2e^\gamma\log(s-1)\) by integration. Use [NS §5](../../community/batch04/negative-slots.md) for the genuine least prime axis \(r\in[.15,.25]\). For \(a<r<.15\), the generic middle-axis statement alone would not suffice. Work first on a compact interior and scale by \(\lambda<1\) close enough to 1 that \(a/\lambda<r\). In the scaled outer list the largest \(v_1\) thus fits slot 1. Put it there and complete the two-bin assignment of NS §2 greedily. In the rest bin of capacity \(.6-r\), if there are at most two large entries they split into .2 and \(.4-r\) directly. After the reduction of NS §2 there are at most four large entries there; if the largest two sum to more than \(4/15\), the first three globally sum to more than .4, impossible with a fourth large entry by the even cubic at 4. A sum in \([.2,4/15]\) gives slot 2 directly. A sum below .2 leaves at most two others totaling less than .2, so NS rule 2 applies since \(.4-r>.25\). This verifies just the required narrower input range **with the first cutoff below the axis**, not an extension of NS to all lists. Return the slot capacities, not the actual SW axis, to the original scale. The omitted thin input strips in the T lower estimate may be dropped by nonnegativity and restored in the ordinary mass limit; the mark upper estimate covered all inputs independently. This completes (4).

## 3. Paying actual least-prime witnesses against E

For either orientation the following calculation uses one genuine least prime of the E input and counts complete witnesses on the opposite integer:
\[
        \liminf[E,L_2]\ \ge\ .00108835149\,e_\infty.                    \tag{5}
\]
Take the least E prime as SW axis of exponent \(u\in[a,.25]\). Above .25 all four factors would be confined to a bounded ratio of \(X^{.25}\), hence \(O(X/\log^4 X)\) inputs, and may in any case be dropped for a lower bound. On the other integer n choose a mark and two lower prime divisors of exponents \(q,p,r\), with
\[
 a<q\le b,\qquad .058<r<p\le a,\qquad q+p+3r>q+t(q).
\]
We require in addition no prime **smaller than** the last one. This keeps its true least-prime condition; the other factors of n need not be prime or have any imposed ordering beyond this cutoff. Each distinguished tuple occurs once; allowing other choices at the same n uses precisely the multiplicity allowed in the measurement. One may discard perfect-power coincidences at these prime sizes.

Divide the three output labels into slots with exponent sums \(x,y,z_3\). Set
\[
 d_*=\min(1-u-z_3,\ .4+.6(u+z_3)),\quad
 x<u,\quad y<d_*-u-z_3,\quad q+p+3r<d_* .
\]
On compact interior boxes choose d tending to the lower bound for \(d_*\) on that box. The remaining negative Rosser list through r at level \(D=d-q-p-r>2r\) has square prefixes, by its first bound and the subsequent even cubic tests. Pack that list into two slots of limiting capacities \(u-x,\ d-u-z_3-y\), whose sum is D. At positive slack reserve \(\delta\) in the first slot, lower d by \(50\delta\) and use residual level reduced by \(50\delta\) in all; put the second capacity at its limiting value less \(49\delta\). Freeze dyadic upper endpoints for the charged labels and use the actual dyadic u for the split. The tests of Pascadi Prop. 4.4 are exactly
\[
 d+u+z_3\le1,\qquad 5d-3(u+z_3)\le2
\]
before reserving slack, hence strict afterwards. The small presieve component fits in the first slot. The inequality \(D/r<4\) holds on the retained boxes since \(d_*\le .625,\ q+t(q)\ge.592,\ r>.058\). The true small cutoff and its removal, ordered comparison of r with the new list members, and the residue of either sign are handled by the same CI transfer. In particular the multiplier at the true E input is its ordinary mass; the opposite contribution per \(dq\,dp\,dr/(qpr)\) is at least
\[
 \frac2D\log\frac{D-r}{r}\ \ge\ \frac{4(D-2r)}{D^2}.
\]
This is the ordinary lower linear-sieve bound in its range \(2<D/r<4\); the second inequality retains the first term of the positive odd log series. The determinant or joint primality of the remaining cofactors has **not** been assumed.

Run [real_witness.py](real_witness.py) with Python 3 and NumPy, assertions on. Use cells of width \(1/N=1/1000\) and denote their lower integer indices by the same letters in the implementation. The script first retains 21,476 boxes for \((q,p,r)\), using the upper bound for \(q+t(q)\) on each box. For each u cell and all \(3^3\) slot choices, use lower u and upper x, and upper \(u+z_3\) and y for capacity tests. For d take the better certified value **once** per cell; each is the minimum of the two lower bounds in units \(1/(10N)\). Use the lower numerator \(d-10(q+p+3r+5)\), upper denominator \(d-10(q+p+r)\) and harmonic lower factor \(1/((q+1)(p+1)(r+1))\). Rounding down after multiplication by \(40N\cdot10^{11}\) gives the integer in the code. Numerators, divisors and final sums are range-checked. The minimum is 108835149 in units of \(10^{-11}\), at u index 215. The choice is made separately for each actual input and output box before Fourier separation. This proves (5), not an estimate with arbitrary signs on E.

## 4. Directed arithmetic

Use the original batch 05 calibration, [R26 detached density](../../round26/lead/detached.py), and [wide prefix](../../community/batch05/prefix-wide.md):
\[
 m(C)>1.72318,\quad f>.10639,\quad .064041<e_\infty<.06404624,\quad
 G=3.049255,\quad q_*=.019955259905 .
\]
Here \(m(C)\) is the ordinary limiting mass. The unmodified W has limiting upper coefficient G; \(g\ge z-e\) since \(R\ge0\). The overlap has \(\limsup[E,E]\le q_*\). The original lower bound .22762 for \(m(L/2)\) used the constant .55 for Buchstab's function at arguments above 3. It may everywhere be multiplied by \(.5608/.55\). Indeed check \(s\omega(s)=1+\log2+\int_2^{s-1}\omega(v)\,dv\) for \(3\le s\le4\). The minimum on any subinterval of \([2,3]\) is at an endpoint by the explicit formula \((1+\log(v-1))/v\) and its single interior maximum. On the \(1/500\) mesh use the smaller endpoint lower bound over the cell. The affine lower integral divided by s is smallest at a cell endpoint, giving \(>.56080527\); the lower bound .5608 persists by integration over successive unit intervals. This changes no question or calibration, only tightens the single lower estimate used here.

Consequently put \(z_0=1.72318+.22762(.5608/.55)\), \(e_*=.06404624,\ w=.00108835149\). In (2) and (3) replace g by G since \(g(2z-g-2e)\) decreases on \(g\ge z-e\); as usual use \(G+\epsilon\) first and then remove the slack. The directed lower estimates for the first two lines of (1), respectively, are
\[
 G(2z_0-G-2e_*)+w(.064041)+
 \begin{cases}
    -q_* ,\\
    2k_* e_*-\frac{20}3(e_*-.10639/2).
 \end{cases}
\]
The coefficient of \(e_\infty\) in the second line before substitution was \(-2G+2k_*-20/3<0\). [zz_floor.py](zz_floor.py) uses rational bounds for the logarithms, with the geometric tail after degree 61, and returns 2.21580313479 and 2.44927172344 as diagnostic decimals. All prices require the same V and normalization.
