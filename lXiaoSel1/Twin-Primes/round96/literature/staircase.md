# R96-L3 · Shared sieve factors and an adaptive staircase

## 1. Scope and result

Fixed \(h=2,-2\) separately. Keep [L1](two-sides.md)'s \(H=\mathfrak S_2 X/\log^2 X,\ [f]=H^{-1}\sum_{X<n\le2X}f(n)1_{\mathbb P}(n+h)\), \(F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2\). Let \(V\) be as in the table, \(a=1/V,\ U=V/2,\ Y=X^a,\ G=[1_{P^-(n)>Y}F]\), \(J(u)=2\int_u^\infty (t-u)\rho(t)dt\), with Dickman \(\rho\). Then
\[
 \limsup_X |G-(4-8a+4ae^{-\gamma}J(U))|\le E .                         \tag{1}
\]
The table gives **upper \(10^{12}E\)**. Choose one column, never add gains across columns. M uses [Maynard I v2 Thm 1.1, p.3 (1.3)–(1.5)](https://arxiv.org/pdf/2006.06572v2#page=3); I and II use the **distinct preprint statements**, not independent reproofs, of [Li v2, Thm 1.1, (7) and (8)](https://arxiv.org/html/2611.29075v2#S1.SS2) (see L1 for source audit). All use Iwaniec's well-factorable remainder. This replaces L1's front, not a second saving.

|V|M|I|II|
|:-|--:|--:|--:|
|50|34553971768|28712135599|16233993307|
|55|26185527843|21393860735|11358981181|
|60|19990426961|16089642587|8064568490|
|65|15365685883|12213108691|5826144142|
|70|11891547180|9360910697|4295037177|
|75|9267634076|7251683529|3240494128|
|80|7277828552|5683571927|2508175387|
|90|4608276361|3629866170|1627445908|
|100|3040092009|2455444512|1163649734|

For a separately established upper bound \(C_V\) on the **rough** positive part at odd layers \(k\ge7\), the lower bound for \(\liminf(B+V_2((a,1])+V_3((a,1])) )\) is \(4-8a-E-C_V\), by [LD32 §1](../../round95/long-divisors/coarse.md) (same cancellation and repeated-prime estimate for any fixed a). E.g. with the [LD35](../long-divisors/cube.md) value \(C_{75}=.069796294\), the three floors exceed 3.81426940, 3.81628535 and 3.82029654. If one instead inputs LD36's \(C_{75}=.069465546\), they exceed 3.81460015, 3.81661610 and 3.82062729. No positive lower bound on B alone follows.

## 2. Sharing the signed remainder between both slots

On a squarefree, Y-rough d from F with \(d\le\sqrt X\), define \(r=.5-\log_X d\). Take fixed constants \(\lambda>\max(2\delta,a)\) satisfying, according to the branch,
\[
\begin{array}{ll}
 M,I: &7\delta+5\lambda<.5,\quad k\delta+\lambda<.5,\quad k=19,17\ {\rm respectively};\\
 II: &16\delta+91\lambda<12.5,\quad \delta<1/30 .
\end{array}
\]
Write \(A=\prod_{\ell\mid d,\,\ell\le X^\lambda}\ell,\ \alpha=\log_X A,\ \eta=\min(\delta,r+\alpha)\).
A sieve level \(X^z\) with \(z=r+\eta-\sigma\) is admissible for fixed sufficiently small \(\sigma>0\) when \(r>\sigma\). **There is no \(+a\) guard on \(2\delta\)** and no change of rule at \(r=.0314,.09\).

Indeed take \(A'\mid A\) reaching \(m=(\eta-r)_+\): for \(m=0\) use 1, else one prime if large enough, otherwise a shortest prefix crossing m, of exponent \(<2m\). This is possible by \(\alpha\ge m\), and \(u=\log_X A'\le\lambda\). Assign to the small slot \(A'\) and the portion \(X^j\) of the sieve level, with \(j=\min(z,(2\eta-u)_+)\); to the other slot assign \(d/A'\) and level \(X^{z-j}\). For endpoint exponents \(T=.5+\eta-\sigma,\ w=u+j\) we have
\[
 2\eta-\sigma\le w\le\max(2\eta,u)\le\lambda,\qquad
 2T-w\le1-\sigma.
\]
The lower bound uses \(u+z\ge2\eta-\sigma\) when j is capped. The remaining inequalities in the cited theorems are increasing in the two slot exponents. The small slot is the **first** in M, the **second** in I and II.

Here is the reason the level can be split although arbitrary sieve-modulus signs need not factor. In each fixed ordered d-box as in L1 §2, apply [Iwaniec's sieve, as stated in Lichtman, Def.2.1 p.5, (2.3)–(2.5) and Thm 2.10 p.8](https://arxiv.org/pdf/2109.02851#page=8), to the nonnegative sequence with multiplicity \(\sum_{d\mid n,\ d\text{ in box}}1\) on \(n+h\) prime. Use density \(1/\phi(e)\) at odd squarefree e dividing the sifting product of odd primes up to Y. The dimension condition is [R2-BFI §2](../../round02/sieve/r2-bfi.md). For \(z/a>1\) use that ratio; for \(0<z/a\le1\) only upper-sieve to \(X^{z/2}\) at ratio 2 and take zero lower. With fixed sieve tolerance \(\epsilon\), **each of the bounded number of signed remainder sequences**, not its absolute value, is well-factorable at \(X^z\). Split at \(X^j,X^{z-j}\). Replace the exact mass in the remainder by \((\pi(2X+h)-\pi(X+h))\sum_d1/\phi(d)\) at a cost negligible even after the \(O(\log X)\) absolute sum of main densities: BV applies to the d-box at \(d\le X^{.5-\sigma/2}\). Thus the residual is a weighted sum of prime progression errors at de.

For clarity, restrict e to allowed primes by a completely multiplicative indicator. If needed enforce squarefreeness by \(\sum_{b^2\mid e}\mu(b)\) and the valuation Fourier device in R2-BFI §2: on \(b\le\log^8 X\) the total coefficient cost per b is \(\le3^{\omega(b)}\) in completely multiplicative twists, and the tail is \(O_a(X\log^2 X/\log^8 X)=o(H)\) per well-factorable summand. Indeed its original coefficient has modulus at most one, the discrepancy is \(\ll X\log X/(de)\), and \(\sum_{d\ {\rm rough}}1/d=O_a(1)\). The small twists factor across both level portions. The selected primes of d lie in disjoint fixed intervals above Y; in each slot one recovers its d part uniquely by discarding primes \(\le Y\). The two complementary lists of intervals are independent, so each slot coefficient is 1-bounded before the external Fourier costs. The progression theorem at both endpoints applies, in particular **without** any absolute value inside branch II.

For the fixed boxes one chooses the subset and j for a representative, using the common z and both slot ceilings from that box with perturbations \(o(\sigma)\); first take the mesh small for the fixed strict margins. Keep \(d=1\) separately. Discarded same-interval pairs have vanishing total cost, by the integer upper bound in §3 and finite prime-product integration. The maximum level among a **fixed finite** number of \((\delta,\lambda)\) options can be taken on each representative: the assigned factorization still works throughout that box and the limiting level is continuous off the finitely many cut faces. All mass and F-weight replacements therefore work as in L1. Let \(X\to\infty\) first, then remove tolerances and mesh and take \(\sigma\downarrow0\); no uniformity in the number of boxes or sieve summands is needed.

## 3. The incremental charge

Use the two nonnegative, nonincreasing directional costs of L1 §3 in the unit \(1/(a\phi(d))\), replacing the short plateau \(6/5\) by \(1.23\). Their sum is \(2g(v)\), where
\[
 g(v)=\min(1.23,1/v)\quad(0\le v\le1),\qquad
 g(v)=\rho(v-1)/v\quad(v>1)
\]
with \(g(0)=1.23\). The integer upper bound of L1 at radius \(X^{.249}\) is applicable since \(.562/(.249-.02)<2.46\). This also disposes of \(r\le\sigma\) and \(d\le\sqrt{2X}\) beyond the root by taking \(\sigma\downarrow0\). The prime-product limits of LD32 §3 are unchanged for fixed \(a\le.02\): expanding the harmonic measure gives at most \(V/2\) primes, each with limiting law \(du/u\) in \(u=\log_Y p\ge1\) and the factorial for unordered products. Thus signed measure \(d\rho\), absolute measure \(\delta_0+\omega_{\mathcal B}(u)du\) and the integrated baseline in (1) hold; no extension of LD32's numerical error formula is being used.

Let \(0=\delta_0<\delta_1<\dots<\delta_k\) be the chosen ladder (subscript 0 here means zero level increment). Put \(D_i=V\delta_i,\ t=Vr,\ s_i=V\log_X A_i\), with \(A_i\) at cutoff \(\lambda_i\). The ratio attained in the limit is
\(v_*=\max_i\min(t+D_i,2t+s_i)\).
Compare to the formal reference \(t+D_k\), not claimed as a distribution estimate. With either directional cost b and separately for each sign of \(\mu(d)\),
\[
 b(v_*)-b(t+D_k)
 \le \sum_{i=1}^k
  \big(b(\max(2t+s_i,t+D_{i-1}))-b(t+D_i)\big)_+.              \tag{2}
\]
Indeed cut at each \(t+D_i\). In the i-th interval the segment above \(v_*\) can begin no earlier than the clamped \(2t+s_i\). This is **not** an assumption that the A sets at different levels are independent.

The reference charge with \(c_0=.284\) is at most \(8c_0J(D_k)/V+28/\lfloor U-7\rfloor!\), as in L1 (\(D_k\ge1\)). For \(u\ge5\) each sign density is at most .284: \(\omega_{\mathcal B}\le.566\) beyond 3 by L1 and \(|\rho'|\le\rho(4)/5<.002\) from the grid. Use the small-u fallback on \(u<6\). On any positive increment \(t+s_i<D_i\), so \(d/A_i\) has exponent \(>.5-\delta_i\). At cutoff \(\lambda_i\) below, \((.5-\delta_i)/\lambda_i>5\) in M and I, and \(>3.55\) in II, giving respectively \(c_i=.284,.302\) by L1. In \(\log_X(d/A_i)\), each sign density is at most \(c_i/\lambda_i\). Integrate as in L1 (3) against \(a\,dt\) for the residual and the absolute A majorant (atom 1 at 0 plus \(1_{s\ge1}ds\)). Summing the two directional **increments** for the two possible signs of the residual gives the difference of \(2g\)'s, since both decrease and the interval exists independently of the sign. Consequently
\[
 E\le {8c_0\over V}J(D_k)+{28\over\lfloor U-7\rfloor!}
 +{8\over V^2}\sum_{i=1}^k w_i\{Q(D_i)-Q(D_{i-1})\},\qquad w_i=c_i/\lambda_i,    \tag{3}
\]
where
\[
 Q(D)=\int_0^D t^2[g(2t)-g(t+D)]dt
   +\int_0^{(D-1)_+} t^2[\rho(1+2t)-\rho(t+D)-(D-1-t)g(t+D)]dt.
\]
Indeed the second term is the \(s\ge1\) part with \(s<D-t\), and the difference removes exactly the preceding interval, with the **same** integration majorant at this i. For the reference use \(t^2g(t+D_k)\) integrated by parts. The argument bounds both directions of (1).

## 4. Reproduction

Run [staircase.py](staircase.py), Python 3, assertions on. The lists in charge() are \(10^4\delta_i\), with last entries 238,263,333 respectively, and
\[
 \lambda_i= \begin{cases}
 \min(.1-1.4\delta_i,.5-k'\delta_i)-10^{-5}, & k'=19,17\ (M,I),\\
 \min((12.5-16\delta_i)/91,(.5-\delta_i)/3.55)-10^{-5},& II.
 \end{cases}
\]
All \(\lambda_i\) decrease. Sum by parts in (3), using an upper rectangle bound on \(Q(D_k)\) and lower bounds on all \(Q(D_i), i<k\), since the latter coefficients are \(w_i-w_{i+1}\le0\). In t-cells replace \(t^2\), g, \(\rho\), and \(D-1-t\) separately by extrema in the indicated directions. Negative lower bounds on either nonnegative bracket are replaced by zero. Dickman recursion, J-tail and directed rounding are as in L1 §4. Output lists V, mode, last increment, upper bounds for reference, surcharge and total in \(10^{-12}\), and the floor using the indicated **separate** LD36 caps at that same scale. Changing caps cannot change (1).
