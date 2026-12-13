# R5 red: a two-sided rough phase, a certified negative subband and near-critical support rigidity

**Scope.** Paper-only. No proof of a new prime-pair bound or claim of priority. This extends [R4 red](../../round04/red/detectors-and-repair.md), and contrasts the [R4 global PSD test](../../round04/literature/multiplicative-sidon-row-bridge.md). The negative subband below is genuine but priced by the same inputs as [R4 lead §5](../../round04/lead/sign-safe-combination.md); it cannot be added a second time.

Use the [R2 definitions](../../round02/lead/handoff.md): \(I=(X,2X]\), \(m\in I,\ n=m+2\), \(L=\log X,\ H=S X/L^2\), \(a=.175,\ E=E_2(a)\cup E_3(a)\), \(\theta(n)=(\log n)1_{\mathbb P}(n)\). Use \(R_b(v)=1_{P^-(v)>X^b}\). Write \(C=\lim |E|L/X\), so \(2.1548<C<2.155\) by [independent constants](../../round02/lead/two-shell-independent.json). Let \(N(E)\) be the number of prime n with \(m\in E\), and B the dyadic twin count. The budget \(B>2.6479H-N(E)\) is used without assuming any stronger sieve.

## 1. One explicit purely multiplicative-phase target

On this interval \(\Omega(m)\in\{1,\ldots,5\}\) when \(R_a(m)=1\), hence
\[
 b(m)=1_E(m)=\tfrac12 R_a(m)\,[1-\Re((1-i)i^{\Omega(m)})].
\]
Set \(z=1/8\), \(\phi(n)=2\pi(\Omega(n)-1)/5\),
\[
 D=\sum_{m\in I} b(m)R_z(n),\qquad
 V=\sum_{m\in I} b(m)R_z(n)\,[2\cos\phi(n)+2\cos(2\phi(n))].
\]
This use of V is local to this note. The output phase is 4 for \(\Omega(n)\equiv1\bmod 5\), otherwise \(-1\); the only positive classes among surviving outputs are 1 and 6. Thus, exactly,
\[
 D+V=5(N(E)+J_6),\qquad
 J_6=\#\{m\in E:R_z(n)=1,\ \Omega(n)=6\}.                 \tag{1}
\]
There is no prime indicator in V on either side, nor a Liouville phase. There is still an exact projection onto the prime class **plus a sparse nuisance class**; this is not a reason to assume V is small.

Apply the [product BV and upper linear sieve](../../round01/repository/two-shell.md) to E at level \(X^{1/2}/L^B\) (here B in the exponent denotes a sufficiently large fixed constant only), sieving the output to \(X^{1/8}\). At limiting argument \(s=4\), the upper coefficient is \(4(1+I_*)\), with
\[
 I_*=\int_3^4\frac{\log(t-2)}{t-1}\,dt.
\]
This follows by integrating \((sF(s))'=f(s-1)\) from 3 to 4 and using the explicit lower function; see [Lichtman (2.5)](https://arxiv.org/pdf/2109.02851#page=8). Write \(y=(t-3)/(t-1)\), so \(0\le y\le1/3\) and \(\log(t-2)=2\operatorname{atanh} y\). Then
\[
 2(\log(3/2)-1/3)\le I_*
 \le 2(\log(3/2)-1/3)+\tfrac34(\log(3/2)-1/3-1/18-1/81)<.1475 .
\]
Indeed \(2y\le2\operatorname{atanh}y\le 2y+3y^3/4\) and \(dt/(t-1)=dy/(1-y)\); \(.40546<\log(3/2)<.40547\) follows from \(2\operatorname{atanh}(1/5)\) through the seventh power with geometric tail. It follows that \(D<9.892 H\) eventually. Consequently the **open single upper bound**
\[
                  V\le 3.30 H                                           \tag{2}
\]
on unbounded scales would imply \(N(E)<2.6384H\) and \(B>.0095H\). Neither the multiplicative notation nor existing global shifted estimates establish (2).

## 2. A genuinely negative contribution, and its exact limitation

Reverse the product-BV argument: on the six-factor n shell sieve \(n-2\) to \(X^{.175}\), dropping all other conditions on m. The allowed odd class is +2, and \(s= .5/.175<3\) in the limit, hence \(F(s)=2e^\gamma/s\) and the upper coefficient is again 4. The symmetric simplex integral has volume \((1-6z)^5/5!\), and \(\prod_{j=1}^6 u_j\ge z^5(1-5z)\) by minimizing the concave sum of logarithms on its vertices. Therefore
\[
 J_6\le(4c_6(z)+o(1))H,\quad
 c_6(z)\le\frac{(1-6z)^5}{6!5!z^5(1-5z)}<.000988 .          \tag{3}
\]
The opposite sign of the shift does not change the coprimality correction or the progression estimates. Fixed prime-product boxes are as in [R1 §2](../../round01/repository/two-shell.md). The shift in the interval endpoints is negligible.

Let \(D_0,V_0\) denote the same sums restricted to \(X^{1/8}<p=P^-(n)\le X^{1/6}\). In this region n is composite. The [actual least-prime lower sieve](../../round04/lead/sign-safe-combination.md), now used on the whole open range, gives
\[
 \liminf D_0/H\ge C e^{-\gamma}\int_{1/8}^{1/6}f(1/(2u)-1)\,\frac{du}{u^2}=4CI_* .
\]
Explicitly, condition on \(p\mid n\), sieve away primes below p at depth \(X^{1/2}/(pL^B)\); the squarefree moduli pd each occur once since p is their greatest prime. Product BV controls all errors together, and the main factors are \(1/(p-1)\), \(S e^{-\gamma}/\log p\), and \(f(\log(X^{1/2}/(pL^B))/\log p)\). One may first stop below \(1/6\) by a fixed margin then let it shrink by positivity. Substitute \(t=1/(2u)\) to evaluate the integral.

In particular, the true fixed-shift phase has
\[
 V_0\le5J_6-D_0<-1.22H                                           \tag{4}
\]
eventually, by (3), \(I_*>.14425\) and \(C>2.1548\). This is a quantitative anti-bias on a positive-width fixed-power subband. But its origin is removal of composites with a certified least factor. In fact \(D-D_0\le (4C+o(1))H\) by the upper sieve at \(s=3\), and \(4(1+I_*)C-4I_*C=4C\); this is the same classical subtraction, **not** an extra gain on top of it. On \(P^-(n)>X^{1/6}\) the six-factor case costs \(o(H)\) even without the m condition: all factors must lie in \((X^{1/6},(2+o(1))X^{1/6}]\). Hence the residual phase is just \(5N(E)-(D-D_0)+o(H)\), which exposes the remaining gap.

## 3. The output support density needed to repair an adversarial table

Put \(0\le Y(n)\le\log n\). This includes all log-Boolean assignments and fractional means. A subpower W-presieve may be imposed throughout; the power support below is stronger up to the leakage. For a set of outputs define leakage by the sum of Y on it. Fix an integer \(k\ge2\), let \(\beta=1/k-\delta\) with \(\delta\ge0,\ \delta=o(1)\). Use two tests:

* Non-unit leakage \(\sum_{P^-(n)\le X^\beta}Y(n)\). It is bounded by the sum over the non-unit prime zero classes up to \(X^\beta\).
* For \(k\ge3\), phase leakage \(\sum Y(n)(1-\cos(2\pi(\Omega(n)-1)/(k-1)))\). For \(k=2\) omit this test. When \(k=3\) the multiplier is \(1+\lambda(n)\). For fixed k the mass violating the corresponding residue condition is at most a fixed multiple of the phase leakage, by the finite gap from 1. Both tests are exactly zero for \(\theta\).

Outside the two exceptional sets the only possible composites have exactly k prime factors for large X. In fact \((k+1)\beta>1\), and the surviving positive integer multiplicities below \(k+1\) are 1 and k. Every such k-factor composite has each prime factor in
\[
 (X^\beta,\ (2+o(1))X^{1-(k-1)\beta}].
\]
The reciprocal prime mass in this range is \(O_k(\delta+1/L)\) by partial summation and the PNT upper bound (the endpoint term is \(O_k(1/L)\)). Fix the first \(k-1\) factors with product d and count the final prime r in \(( (X+2)/d,(2X+2)/d]\). Admissible d have \(X/d\gg X^\beta\); without primality of m there are \(O_k(X/(dL))\) such r. With \(P^-(dr-2)>X^a\) there are \(O_k(X/(dL^2))\), by the dimension-two upper sieve applied to \(r,dr-2\) at a small fixed power below both a and \(\beta\). The two roots are distinct at odd primes and d is coprime to every sieving prime, so the bound is uniform. Thus the numbers of allowed composite n satisfy
\[
 \#\{\text{all}\}\ll_k (X/L)(\delta+1/L)^{k-1},\quad
 \#\{R_a(m)=1\}\ll_k (X/L^2)(\delta+1/L)^{k-1}.          \tag{5}
\]
The implied constants can also depend on a, fixed here.

**Rigidity on a fixed rough input.** If both tests are \(o(X/L)\), then for *every* subset \(A\subseteq\{R_a(m)=1\}\), including one selected after seeing the outcomes,
\[
 \sum_{m\in A}(Y(n)-\theta(n))_+ =o(X/L) .
 \tag{6}
\]
All true-prime excesses vanish by the height cap. *There is no bound in the opposite direction without additional mass information.* In particular, requiring synthetic \(E_2\) mass \((2c_2+o(1))SX/L\) forces actual \(N(E_2)\ge(2c_2-o(1))H\) with \(2c_2=2\log(33/7)>3.1011\), not merely saturation elsewhere. Requiring zero prime-input labels and agreement in total on \(R_a\) to \(o(X/L)\) forces \(B=o(H)\). If the full family passes non-unit tests to every fixed \(\beta<1/k\), take limsup at each sufficiently small fixed \(\delta\), then \(\delta\downarrow0\); (5) is uniform for these \(\delta\). In this last argument the endpoint identity \((k+1)\beta>1\) is retained.

**Global rigidity at the critical aperture.** Suppose also \(\sum(Y-\theta)=o(X/L)\) on the whole interval, as in the d=1 part of an arbitrary-log BV claim. If \(\delta=o(L^{-1/(k-1)})\), the first estimate of (5) gives \(\sum (Y-\theta)_+=o(X/L)\), hence \(\sum |Y-\theta|=o(X/L)\). This permits the same conclusion on B without assuming agreement specifically on \(R_a\). Examples: the ordinary Liouville-sign test and non-unit data to \(X^{1/3}\), or a third-root test and non-unit data to \(X^{1/4}\). Taking a fifth-root test at .175 actually gives \(\Omega(n)\le5\), so there is no composite remainder at all: in that case the label test is just another encoding of genuine support.

## 4. Transfer to the row objective, including pair pseudomoments

Use the [R3 genuine least-prime rows](../../round03/lead/true-row-moment.md), not the rotated q. Each output i is a number n with \(m\in E\). Write \(x_i=Y(i)/\log i\) and let \(0\le z_{ij}\le\min(x_i,x_j)\) be any putative joint moments for distinct i,j, with no assumption that they factor. Define
\[
 F(z)=\sum_{q:M_q>0}\frac1{M_q}
 \sum_{i\ne j\ {\rm in\ row}\ q} z_{ij}\log i\log j .
\]
Here \(M_q\) is the full number of inputs in the row. Let \(F_{\mathbb P}\) use the actual prime-prime products. Assume non-unit leakage \(o(X/L^2)\) and phase leakage \(o(X/L)\) on this universe, with \(\beta=1/k-o(1)\) as above. Then
\[
                         F(z)\le F_{\mathbb P}+o(X/L).             \tag{7}
\]
In particular a claimed \(F(z)>4.46S^2 X/L\) under these tests would require an equally large true objective up to \(o(X/L)\). Compare [R4 literature §5](../../round04/literature/multiplicative-sidon-row-bridge.md): the tests used here are different from PSD and ratio-clique constraints.

**Proof.** Pairs touching a non-rough output cost \(O(L)\) times the total non-unit leakage by \(z_{ij}\le x_i\) at that endpoint and the denominator \(M_q\). Remove them first. In the remaining universe the number of possible neighbors in a row is \(O(M_q/L)\), except for negligible short rows. Indeed, for \(q\le\sqrt X\) the interval \(X/q<h\le2X/q\) contains \(\gg X/(qL)\) primes, all valid h for \(m=qh\in E_2\) because \(h>q\). For \(q>\sqrt X\) all h in the row are primes in \([q,2X/q]\); write \(\Delta=2X/q-q\). If \(\Delta\ge\sqrt X/L^5\), PNT with a classical log-power remainder gives \(M_q\gg\Delta/L\). For shorter intervals the total \(M_q\) is \(O(X/L^5+\sqrt X)\) even trivially over q, at most \(o(X/L)\) contribution after multiplying by \(O(L^2)\). In the other rows, h and \(qh+2\) are both free of primes up to a fixed small power of X, since \(h\ge q,\ P^-(h)\ge q>X^a\) and surviving outputs are \(\beta\)-rough. The dimension-two upper sieve on these two forms gives \(O((X/q)/L^2)\) or \(O(\Delta/L^2)\) respectively since the lengths exceed \(X^{.49}\) eventually. As before there are two roots at every odd sieving prime and one at 2, so no variable singular factor is lost.

Thus after the first removal the bound for pairs touching any remaining composite i improves to \(O(1)\) times its Y weight, summed over i. Equation (5) on the rough inputs and the phase-leakage bound make that total \(o(X/L)\). Prime-prime pairs are individually bounded by their true values. This proves (7) even for the stated local pair relaxation, without invoking independence or any global positivity. The proof has not estimated \(F_{\mathbb P}\) itself.

## 5. Fixed-exponent versions of the one-sided mass obstruction

Use only E2 and the mass (1) of [R4 red](../../round04/red/detectors-and-repair.md), not any presumed true upper on \(N(E_2)\). Allow \(o(X/L)\) weight in each leakage.

* A cubic test with \(\beta=.175\) leaves \(\Omega(n)=1,4\). The reverse product sieve of §2 and \(c_4(.175)<.053214\) bound all four-factor interlopers with rough m by \(<.213H\). Thus \(N(E_2)>2.888H\) eventually.
* A Liouville test with \(\beta=.260\) leaves \(\Omega(n)=1,3\). In the simplex for \(c_3\), write \(s=1-3\beta\), \(u_i=\beta+s w_i\) with \(w_1+w_2+w_3=1\), \(A=\beta^2(1-2\beta)\). For \(P=u_1u_2u_3\) we have \(A\le P\le1/27\) by concavity and AM–GM. The secant bound \(1/P\le(A+1/27-P)/(A/27)\), together with uniform simplex averages \(\mathbb E w_iw_j=1/12\) for \(i\ne j\) and \(\mathbb E w_1w_2w_3=1/60\), gives
\[
 c_3(\beta)\le \frac{s^2}{12A}(1-27\beta s^2/4-27s^3/60)<.113148 .
\]
The reverse product sieve thus charges at most \((.452592+o(1))H\). Since \(2\log(33/7)>3.10119\) (e.g. 20 positive terms for \(4\operatorname{atanh}(13/20)\)), this hypothetical repair already requires true \(N(E_2)>2.6485H\). This is above the R2 sufficient threshold for the union, **not** a contradiction, as the needed true upper has never been proved.

The role of these results is to separate limitations of models from genuine arithmetic. The only new signed amount quantified here, (4), lies on a certified composite subband; extending its favorable sign past the paid sieve range, or proving (2) directly, remains the problem.
