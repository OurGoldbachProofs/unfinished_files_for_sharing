# R23 — Opposite-parity matching on actual shifted primes, with all off-window prime powers fixed

This is a **paper implication** of the second bound in [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10) and ordinary distribution inputs, not an independent verification of that preprint. The shift is fixed and no dilation is introduced. The unmatched set is large enough to contain the entire fixed-power rough sample. No fixed-power parity saving follows.

## 1. The matching problem

Write \(L=\log X,\ \ell=\log L,\ \nu\in\{-2,2\}\) fixed. Fix \(0<\alpha<\theta<1/2\) and \(D\ge1\). Allow
\[
   \exp(L^\alpha)\le z<y\le\exp(L^\theta),\qquad 1\le z_0\le z,\qquad
   W=\frac{\log z}{\log(2z_0)}.
\]
Take the actual vertices
\[
  X<m\le2X,\quad m+\nu\ \text{prime},\quad P^-(m)>z_0.
\]
Put \(s(m)=\prod_{z<p\le y}p^{v_p(m)}\), \(h(m)=m/s(m)\). Partition each h-row into at most \(L^D\) intervals of m, and inside each into residue classes modulo a positive integer at most \(L^D\). This partition, including the moduli, may be chosen separately on every h-row after seeing the sample. Match disjoint pairs inside each cell, with opposite \(\lambda(m)=(-1)^{\Omega(m)}\). The minimum number U of unmatched vertices is exactly the sum of the absolute signed counts over all cells. Then uniformly
\[
   \frac{XW}{L\log y}\ll U \ll \frac{XW\,\ell^{C}}{L\log y} .                 \tag{1}
\]
The constants (including C) can depend on the three fixed parameters. In particular with \(z=\exp(L^\alpha), y=\exp(L^\theta)\) the optimum unmatched fraction is \(L^{\alpha-\theta+o(1)}\), sharp in the exponent, both for all shifted primes and for the z-rough sample. The matched integers have exactly the same prime powers outside the window (not merely the same number or parity of these factors); one can require them to be within \(X/L^d\) of each other and congruent modulo a prescribed modulus up to \(L^d\), for any fixed d, by increasing D. They are **not** a pair of primes at distance 2 from each other.

If \(s(m)=1\), h=m exceeds X, so that row has only this vertex. The number of these vertices is
\[
 (1+o(1))\frac X L
 \prod_{\substack{p>2\\p\le z_0\ \mathrm{or}\ z<p\le y}}(1-1/(p-1)).
\]
The total count is given by the same formula with only \(p\le z_0\). These estimates follow by prime BV with the odd sieve classes \(m+\nu\equiv\nu\bmod p\): truncate the product inclusion-exclusion at the two parities around \(1000\ell\), so the moduli are \(\le y^{1000\ell+2}=X^{o(1)}\), uniquely indexed by their prime factors. The elementary symmetric tail is bounded by \((\ell+O(1))^j/j!\) at order j and is \(O(L^{-100})\) there. Use prime BV with common endpoints and Mertens, noting \(p=2\) is automatically avoided. This proves the lower bound, the normalization, and the exclusion of **every** original \(P^-(m)>X^{.265}\) vertex.

## 2. Transfer, in total variation, to a small sieve

Write \(\Lambda_w(n)=1_{P^-(n)>w}/\prod_{p\le w}(1-1/p)\), with the endpoint convention of the input (take w nonintegral). First work with the sum of \(\lambda(m)(\Lambda-\Lambda_w)(m+\nu)\) on odd m with \(P^-(m)>z_0\) and arbitrary complex multipliers bounded by one, constant on each of the cells above, defined also on nonprime outputs. This weighted error is
\[
      \ll XW\ell^{C}/\log y.                                                 \tag{2}
\]
Choose \(c=2,\ \theta<\vartheta<1/2,\ 0<\kappa<\min(\alpha,\vartheta,(1-2\vartheta)/3)\), \(A=100+10D\). Use the four starts \(w_1=2^jL^\kappa/16\), \(0\le j\le3\), allowed by Theorem 36, with the same fixed \(K=K_0,B,C_\flat\), and take \(w\asymp L^{|B|+2}\) admissible for all. The bands \((\exp(a),\exp(2a)]\) of one color have successive a's in ratio 16. Together these colors tile the range under consideration. Keep only bands wholly contained in \((z,y]\). The omitted ends have bounded reciprocal-prime mass. There are \(O(\ell)\) bands.

On the light set each color has fewer than K occupied retained bands. Union over \(O((1+\ell)^{4K})\) possible lists of exceptions, deleting those bands in full from the no-factor test of §1. Each costs a bounded factor. Thus the absolute \(\Lambda\) part is as in (2), counting proper powers trivially, and so is the model part by integer inclusion-exclusion with local densities \(1/p\), and \(\Lambda_w\ll\ell\). No loss from the number of cells occurs here.

Otherwise take the first heavy color and its first K occupied retained bands. Write \(m=ut\), choosing one prime per selected band in u. Off multiples of squares of window primes, restore multiplicity with
\(\prod_{i\ {\rm selected}}(1+\omega_i(t))^{-1}\), where \(\omega_i\) counts distinct band primes. The exception costs \(O(XL^{O(1)}/\sqrt z)\) even after expansion by Cauchy, since at most \(O(X/z)\) integers are exceptional and the number of choices is at most \(\tau(m)\). All tests for the other bands, the outside label \(h(m)=h(t)\), oddness and roughness are carried by t, as is \(\lambda(m)=(-1)^K\lambda(t)\).

Here are details for the moving partition. Sum over interval index and modulus \(d\le L^D\), restricting t to labels with this assignment. Since u is a unit mod d, for each t the multiplier as a function of \(u\bmod d\) is a bounded function on the unit group, with character coefficients of modulus at most one; **no** unit condition on t is needed. A cutoff \(ut\le T_{h(t)}\) is separated by ordinary Perron at \(\lfloor T_{h(t)}\rfloor+1/2\), real part \(1/L\), height \(X^4\), with pointwise error \(O(X^{-3})\) for \(ut\asymp X\) and kernel absolute integral \(O(L)\). Its u factor \(u^{-1/L-i\tau}\chi(u)\) is a product of allowed prime weights, its remaining factor is bounded on the t-range. The second estimate of Theorem 12, at shift \(-\nu\), therefore gives \(O(XL^{-A})\) per separated sum: the absolute outer sum absorbs all t factors. Changing \(X<m+\nu\le2X\) to \(X<m\le2X\) costs only a bounded number of endpoint integers before expansion. The \(O(L^{3D+1})\) loss and \(O((1+\ell)^K)\) band choices are harmless. This proves (2).

## 3. A small-modulus cancellation lemma with an initial gap

Let \(R_r(n)=1_{P^-(n)>r}\), \(T\ge Z=z^{\ell^3}\), \(T\le 2X\). For every fixed \(A_1,C_1>0\) and any **one common** interval \(I\subset(0,T]\),
\[
 \sum_{d\le\exp(C_1\ell^2)}\max_{(b,d)=1}
   \left|\sum_{q\in I,\ q\equiv b\bmod d}\lambda(q)R_z(q)\right|
       \ll_{A_1,C_1} T L^{-A_1}.                                             \tag{3}
\]
Use \(\lambda R_z=\lambda*(\mu^2\,1_{P^+\le z})\), from the Euler factors. For a squarefree z-smooth convolution divisor \(j>\sqrt T\), even paying all moduli trivially, the reciprocal tail saves
\[
  T^{-1/(2\log z)}\prod_{p\le z}(1+p^{-1+1/\log z})
       \ll \exp(-\ell^3/2)L^{O(1)}.
\]
For \(j\le\sqrt T\), invert j on units (otherwise there are no solutions). Apply the [R12 uncentred BV estimate for \(\lambda\)](../../round12/literature/gap-two-sign-projection.md), using [Granville–Shao, Theorem 1.1(b)](https://arxiv.org/pdf/1706.05710#page=2). Indeed for \(Y=T/j\) the part below \(\sqrt Y\) is trivial, and dyadic intervals above it have log lengths of their dyadic scales at least \(\tfrac14 L^\alpha\); the moduli are smaller than the available level for every fixed required log saving. Endpoints of the intersections with \(I/j\) are common to all d for this j. Sum over j at the cost \(\sum 1/j=O(L)\), increasing the logarithmic saving first. This proves (3).

## 4. The complete model in the moving cells

It remains to bound the signed model sum as in (2), independently of any occupancy test. Write \(h=h_0h_1\), with \(P^+(h_0)\le z,\ R_y(h_1)=1\), both odd, and \(R_{z_0}(h_0)=1\). Truncate the full y-smooth part \(h_0s\le Y_*=y^{\ell^2}=X^{o(1)}\): Rankin with exponent \(1/\log y\) as in §3 costs \(O_A(XL^{-A})\) for every fixed A, so \(h_1>X/Y_*\). We have
\[
 \sum_{h_0}1/h_0\ll W,\qquad
 \sum_{X/Y_*<h_1\le2X,\ R_y(h_1)=1}1/h_1\ll1+\ell^2.
\]
The first is Mertens; the second follows by dyadic summation of \(\sum_{n\le V}R_y(n)\ll V/\log y\) for \(V\ge y\), the elementary upper sieve (it suffices to sieve to \(y^{1/4}\) by the Selberg square).

Use the exact convolution
\[
 \lambda(s)1_{\{p\mid s\Rightarrow z<p\le y\}}
       = ((\lambda R_z)*(\mu^2R_y))(s).
\]
Indeed for \(p>y\) the two Euler factors cancel. Write \(s=qv\) in the expansion. The cell parameters must now be evaluated at the fixed **index** h and the integer \(hqv\); do not recompute the outside part of \(hqv\). Terms for which \(qv\) is not supported on the window cancel with these exact same parameters. All interval, parity and cutoff restrictions used after expansion refer to those formal variables.

For \(q\le Z\) bound the cell multiplier by one, \(\Lambda_w\ll\ell\), and use \(\sum_{q\le Z}R_z(q)/q\ll1+\ell^3\) by Mertens. If \(v>1\) then \(v>y\); for each h,q there are \(O(X/(hq\log y))\) choices by the same upper sieve. If \(v=1\) sum over \(h_1\) last instead, at cost \(O(X/(h_0q\log y))\) whenever the range is nonempty. Both contribute at most \(XW\ell^{O(1)}/\log y\). No cell multiplicity is charged.

For \(q>Z\), fix h,v and a cell, let \(T=2X/(hv)>Z\). Its intervals along with \(h_0qv\le Y_*\) cut out one interval in q. The congruence modulo d reduces, if possible, to one class modulo \(d'=d/(d,hv)\). Expand the small-prime avoidance in \(\Lambda_w(hvq+\nu)\) by inclusion-exclusion to \(\lceil1000\ell\rceil\) factors. Even with arbitrary signs, the error before normalization is bounded by the next elementary symmetric sum of the divisibility indicators. There is one forbidden class for each odd prime not dividing hv and none for the other primes on odd q. Thus the error per h,v,cell is at most
\[
 T\frac{(\log\log w+O(1))^j}{j!}+w^j,\qquad j=\lceil1000\ell\rceil+1,
\]
which is \(O_A(T L^{-A})\) for every fixed A since \(w^j=\exp(O(\ell^2))\) and \(T>Z\). Combining a retained sieve modulus r with the cell gives at most one class modulo \([r,d']\). Nonreduced classes are empty by \(R_z(q)=1\) since \([r,d']<z\); each resulting modulus occurs at most \(\tau(d')\) times since r is squarefree. Apply (3) with the one common interval, paying this multiplicity, \(O(\ell)\) for model normalization and \(O(L^{2D})\) for the cells per h. Finally \(\sum_{hv\le2X}1/(hv)\ll L^2\); all these fixed log powers are absorbed. This proves the full model bound.

## 5. Return to actual primes

Choose the cell constants to give the absolute value of each actual signed count, assigning arbitrary bounded constants to empty cells. From (2) and §4 the resulting \(\Lambda\)-weighted sum is \(O(XW\ell^C/\log y)\). Removing higher prime powers costs \(O(\sqrt X L^2)\); replacing the log of the prime by L costs \(O(X/L)\) by the PNT. Both are negligible at this scale. Division by L proves (1). Opposite parity follows by matching the two signs arbitrarily within each cell, including if the rowwise partition was chosen to be worst possible.

For example \(z=\exp(L^{1/10}), y=\exp(L^{.49}), z_0=z\) gives unmatched fraction \(L^{-.39+o(1)}\). The absolute unmatched count is nevertheless at least a constant times \(X/L^{1.49}\), much larger than \(H=SX/L^2\). This is why the genuine matched parity statement must not be used as an estimate for the fixed-power singleton core.
