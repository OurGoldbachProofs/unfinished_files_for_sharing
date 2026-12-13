# R9 red | A local fourth moment at the full near-diagonal packet scale

**Paper theorem for independent review.** This strengthens [R8b §3](../../round08/red/positive-tube.md). There the fourth moment was paid only for a fixed macroscopic smooth law in \((s,\tau/X)\). Here the same moments hold in **each prescribed narrow packet** of the scale of R8b (4). The extra estimate uses the actual scarcity of nearby doubly rough integers and an oscillatory second derivative in the center. No Gaussian limit, twin-prime lower bound, or independence assumption is used.

## 1. Statement

Let \(I=(X,2X]\), \(L=\log X,\ S=\mathfrak S_2,\ H=SX/L^2\), and \(R_a(m)=1_{P^-(m)>X^a}\), \(a=.175\). Use any two bounded real arrays f and b supported on
\[
 \mathcal S=\{m\in I:R_a(m)R_a(m+2)=1\}.
\]
The arrays can depend on all the arithmetic data including the true outputs, but not on the auxiliary coordinates s and u. Put
\[
 F=H^{-1}\sum f^2,\quad G=H^{-1}\sum b^2,\quad r=H^{-1}\sum fb.
\]
For fixed \(0<c<C\), let \(\kappa\in[c,C]\) be an arbitrary constant, even varying with X. Fix a nonnegative smooth probability density \(v(s,u)\) compactly supported in \((1,2)\times(-1,1)\), and take
\[
 \tau=X(\kappa+u/T),\quad 2/c\le T=o(L^2),\qquad y_m=s+m/X.
\]
In particular \(T=L^2/\omega(X)\) with \(\omega\to\infty\) arbitrarily slowly is allowed. For
\[
 A=H^{-1/2}\sum f(m)y_m^{i\tau},\quad B=H^{-1/2}\sum b(n)y_n^{i\tau},
 \qquad Y+iZ=A\overline B ,
\]
the following hold **uniformly over the stated choices** (with constants depending on the fixed density, coefficient bound and c,C):
\[
\begin{split}
 \mathbb E(Y+iZ)&=r+O(T/L^2),\\
 \mathbb E|A|^4&=2F^2+O(\mathcal E),\qquad
 \mathbb E|B|^4=2G^2+O(\mathcal E),\\
 \mathbb E Y^2&=(FG+3r^2)/2+O(\mathcal E),\\
 \mathbb E Z^2&=(FG-r^2)/2+O(\mathcal E),\qquad
 \mathbb E YZ=O(\mathcal E),\\
 \mathcal E&=\sqrt T/L^2+T^{3/2}/L^3+X^{-.05}=o(1).
\end{split}                                                       \tag{1}
\]
The statement concerns smooth fixed shapes rescaled to the packet, not arbitrary adaptive densities therein. It permits deleting any data-dependent subset of probability \(o(1)\) in **that same packet** in the mean, by Cauchy. In original coordinates this includes any subset with ordinary area \(o(X/T)\). There is no claim that the deleted fourth moment is negligible under only that assumption.

The mean in (1) follows at once by integrating in u. Off-diagonal displacements \(h=m-n\) have kernel \(O((1+|h|/T)^{-2})\), so [R8b (3)](../../round08/red/positive-tube.md) gives \(O(T/L^2)\). In fact for a constant center integrating first in s yields \(O(L^{-2})\), since the difference of the two simple log derivatives has magnitude \(\asymp |h|/X\) and the frequency is \(\asymp X\). Only the weaker version is needed.

## 2. Two simultaneous gains in the oscillatory kernel

For the four integer positions i,j,k,l put
\[
 P(s)=(s+i/X)(s+j/X),\quad Q(s)=(s+k/X)(s+l/X),\quad
 h(s)=\log(P(s)/Q(s)),
\]
\[
 P-Q=\alpha s+\beta,\qquad \Delta=|\alpha|+|\beta|
       =|i+j-k-l|/X+|ij-kl|/X^2.
\]
For every fixed D,
\[
 \left|\iint v(s,u)e^{iX(\kappa+u/T)h(s)}\,ds\,du\right|
 \ll_D(1+X\Delta)^{-1/2}(1+X\Delta/T)^{-D}.                          \tag{2}
\]
The second decay alone is insufficient to reach the asserted packet size.

**Proof.** On the fixed compact s range, h and all its derivatives are \(O_j(\Delta)\), and \(|h|+|h'|\gg\Delta\) as in [R8 lead §2](../../round08/lead/averaged-window.md). There is an additional nondegeneracy:
\[
 h''+(P'/P+Q'/Q)h'=2/P-2/Q,\quad
 \alpha=Ph'+(Q'/Q)(P-Q),\qquad \beta=P-Q-\alpha s.
\]
Hence \(|h'|+|h''|\gg\Delta\). The estimate is trivial at \(\Delta=0\) or \(X\Delta\le1\). Otherwise split the s integral into a bounded number of fixed-small intervals with a smooth partition: on each, either \(|h'|\gg\Delta\), or both \(|h|\gg\Delta\) and \(|h''|\gg\Delta\). Such intervals have uniformly bounded cutoff derivatives by the derivative bounds after dividing by \(\Delta\) and choosing their diameter sufficiently small.

On the first type integrate by parts repeatedly in s, using \(\kappa+u/T\ge c/2\). On the second type apply the second-derivative test in s to get \(O((X\Delta)^{-1/2})\). When \(X\Delta>T\), **first** integrate by parts D times in u. The phase is linear in u, so the new amplitude on this piece is a constant times \((T/(X h(s)))^D\partial_u^D v\) with the same s cutoff, for integer D. Its supremum and s-variation are \(O_D((T/(X\Delta))^D)\). The second-derivative test on the remaining s integral gives the product of savings in (2). Integrate the resulting bound over bounded u. One may take D arbitrarily large but fixed.

## 3. Local arithmetic count off the permutation diagonals

Define \(\mathcal D(h)\) for nonzero h as in [R8b (3)](../../round08/red/positive-tube.md), taking the absolute Euler-factor constant sufficiently large. The same upper sieve works in **any** interval of length \(X^{1/3}\le V\le 2X\):
\[
 \#\{m\in J:m,m+h\in\mathcal S\}\ll V L^{-4}\mathcal D(h),\qquad
 \sum_{0<|h|\le Y}\mathcal D(h)^2\ll Y .                             \tag{3}
\]
For the first statement sieve the four roots to \(V^{.01}\le X^a\); \(\log V\asymp L\). For \(h=\pm2\) there is no admissible triple of consecutive odd terms modulo 3. For the second apply the same Hölder argument as there to the sixth instead of the third powers of the individual factors on \(h,h-2,h+2\), omitting the exceptional shifts. Their squarefree divisor coefficients are still \(O_\epsilon(d^{-1+\epsilon})\). The constants are uniform in the locations and nonzero shifts.

Let \(1\le D\le X^{1/50}\). We claim
\[
 \#\{(i,j,k,l)\in\mathcal S^4: X\Delta\le D,\ \{i,j\}\ne\{k,l\}\}
 \ll H^2\left(\frac D{L^2}+\frac{D^2}{L^3}+X^{-.08}\right),          \tag{4}
\]
with unordered pairs including multiplicity. The near-product inequalities are
\[
 |i+j-k-l|\le D,\qquad |(k-i)(k-j)|\le3XD.
\]

* When \(t=|i-j|\le 2X^{1/3}\), the nearest of i and j is within \(O(\sqrt{XD})\) of k. Counting trivially gives \(O(X^{1+1/3+1/2}D^{3/2})\), covered by the last term of (4) for all sufficiently large X.
* Any equality between a positive and a negative index (e.g. \(i=k\)) forces the other two indices to differ by a **nonzero** shift of size at most D. Summing (3) over it and allowing the common index \(O(X/L^2)\) choices costs \(O(H^2D/L^2)\) overall.
* In the remaining range take a dyad \(V\le t<2V\), \(V\ge X^{1/3}\). By symmetry in i and j suppose k is closer to i. Write \(k=i+x,\ l=j+y\). Then \(x,y\ne0\),
\[
                         |x|\le 6XD/V,\qquad |x+y|\le D .
\]
For fixed x,y, select \(i,i+x\in\mathcal S\) first at cost \(\ll X L^{-4}\mathcal D(x)\). For each i, j is in at most two intervals of length V, so (3) bounds \(j,j+y\in\mathcal S\) by \(O(VL^{-4}\mathcal D(y))\). For each fixed integer \(d=x+y\), Cauchy and (3) give
\[
 \sum_{\substack{0<|x|\le 6XD/V\\d-x\ne0}}
                   \mathcal D(x)\mathcal D(d-x)\ll XD/V,
\]
since \(|d|\le D\le XD/V\) for the dyads needed. Summing over d gives \(O(X^2D^2/L^8)\) per dyad and \(O(H^2D^2/L^3)\) in total. No pointwise upper bound on the singular products by a fixed constant was assumed.

This proves (4). Its essential extra saving is to sieve **two displaced pairs separately** before summing the allowed displacements. No lower bound for shifted primes, including twins, has entered (3) or (4).

## 4. Summation and actual local saturation

For \(X\Delta\le1\) apply (4) with \(D=1\); for dyadic \(D/2<X\Delta\le D\) use the bound \(O(D^{-1/2}(1+D/T)^{-5})\) in (2). After normalization by \(H^2\) the nonpermutation contribution at \(D\le X^{1/50}\) is
\[
 \ll \sum_{D\ {\rm dyadic}}D^{-1/2}(1+D/T)^{-5}
              (D/L^2+D^2/L^3+X^{-.08})
 \ll \sqrt T/L^2+T^{3/2}/L^3+X^{-.08}.
\]
For \(X\Delta>X^{1/50}/2\) take exponent 200 in (2) and the trivial \(X^4\) count. This costs \(o(X^{-.05})\) after normalization. The remaining permutations give
\[
 \mathbb E|A\overline B|^2=FG+r^2+O(\mathcal E),\qquad
 \mathbb E(A\overline B)^2=2r^2+O(\mathcal E)
\]
by the two possible pairings; every all-equal overcount is \(O(1/H)\). These two formulas give (1).

Take the **actual** arrays
\[
 b(m)=R_a(m)1_{\mathbb P}(m+2),\qquad
 f_0(m)=R_{.265}(m)(\lambda(m)-.14)R_{.25}(m+2).
\]
For the first one alone, \(G\ge 2.88049+o(1)\) by the [R6 lower count at .175](../../round06/red/cap-and-biparity.md). Thus, with no no-twin assumption,
\[
 \mathbb E|B|^2=G+o(1),\qquad
 \mathbb E|B|^4=2G^2+o(1),\qquad
 \Pr(|B|^2> G/2)\ge1/8+o(1).                                      \tag{5}
\]
The last follows by Cauchy applied to the part above half the mean target. This is a true-label local saturation witness: the whole fourth moment is explained by permutations, and a fixed fraction of **every prescribed packet** must already be active. It is not a random-label construction. With \(f_0\) as the first array the mixed signed mean is the R7 parity target \((D_{.265}-.14T_{.265})/H\). A parallel \(1/8+o(1)\) activity bound for its own transform follows from (1) once the mass is bounded below: on \(R_{.265}(m)\) with \(m+2\) prime the squared coefficient is at least \(.86^2\), and the [R6 lower bound at .265](../../round06/lead/rough-parity-gate.md) is \(>.745H\). No knowledge of the sign of the mixed mean follows just from these two activities.

For the opening E arrays of [R8b](../../round08/red/positive-tube.md), the conditional numeric comparisons there hold now **locally in the packet** as well: cessation of twins forces \(\mathbb E Y^2\ge14.8456+o(1)\), \(\mathbb E Y^2-\mathbb E Z^2\ge14.6048+o(1)\) and \(\Pr(Y>0)>.3399+o(1)\). These are not known contradictions. The quantity \(2r^2\) remains an equal-index term. What this calculation actually excludes is a proposed resolution by controlling off-permutation quartets in these packets or by supposing all of their mass sits in an exceptional subwindow of vanishing relative area.
