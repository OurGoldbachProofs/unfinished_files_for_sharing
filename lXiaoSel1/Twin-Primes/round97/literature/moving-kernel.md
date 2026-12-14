# R97-L27 · True shifted-prime transfer of the sharp two-cut kernel at growing orders

**Result type.** Fixed \(h=\pm2\), genuine \(1_{\mathbb P}(n+h)\). Takes [Hughes, arXiv:2612.15815v1, Theorem 12 second display](https://arxiv.org/html/2612.15815v1#S1) as a preprint input, not a proof of that input or a Lean check. The central result is for the **square** of a signed sharp divisor count, not for its unsigned square, a fixed small order, or a twin-prime count. The order of limits differs from L19.

## 1. Statement

Use the sample and notation from [L25](true-centre.md): \(L=\log X,\ \ell=\log L,\ H=\mathfrak S_2 X/L^2,\ \mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2)\),
\[
 [F]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)F(n),
 \quad I_j=1_{\mu^2(n)=1,\ \Omega(n)=j},
 \quad D_a(n)=\sum_{d\mid n,\ d<n^a}\mu(d).
\]
Write \(D_x(a)=\sum_{S\subseteq[j]}(-1)^{|S|}1_{x_S<a}\), \(x_S=\sum_{i\in S}x_i\). On the positive simplex \(\sum x_i=1\) use \(d\mu_j^1(x)=\prod_{i<j}dx_i/(j!\prod_i x_i)\). Fix \(0<\epsilon<1/2,\ 1/2<\alpha<\beta<1\). Uniformly over **all integers** \(j\in[\alpha\ell,\beta\ell]\) and all \(a,b\in[\epsilon,1-\epsilon]\), for some \(c>0\) depending only on the fixed parameters,
\[
  \boxed{\quad 2^{-j}
  \left\{[I_j D_aD_b]-\int D_x(a)D_x(b)\,d\mu_j^1(x)\right\}
          =O(L^{-c}).\quad}                                         \tag{1}
\]
Consequently the ordinary two-cut formula of [R97p.2](../lead/sharp-transition.md), including its \(O_\epsilon(1/j)\) additive error after normalization, transfers to this true sample. Even using just [L19 (1)](angular.md) one gets, for \(a=b\),
\[
  2^{-j}[I_j D_a^2]=
   \frac{1+(-1)^{j+1}\Phi((\log(1/|1-2a|)-j)/\sqrt j)}
        {\pi^2\sqrt{a(1-a)}}+o(1).
\]
The centre has exact even zero and odd leading constant \(4/\pi^2\). A gap \(|2a-1|=e^{-j}\) retains half the contrast. No lower-order generalization by analytic continuation is intended.

## 2. A family of negligible exceptions for the squared kernel

Choose \(1-\alpha<\theta_0<\theta<1/2\), then \(0<\kappa<\min(1-\beta,\theta,(1-2\theta)/3)\). Choose a sufficiently small fixed \(\lambda>0\) with
\[
 1-\alpha+2\lambda<\theta_0,\qquad 1-\beta-2\lambda>\kappa.
\]
Use the retained segment of [L26 §2](incidence-law.md), i.e. log-prime bands \((w_i,2w_i]\), \(w_i=16^{i-1}L^\kappa,\ w_i\ge L^{\theta_0},\ 2w_i\le L^\theta\), and fixed K from Hughes with log saving 10. On a list of log-primes \(\log p_i\), call a row **good** when
\[
 \left|\log\frac{L}{\min_i\log p_i}-j\right|\le\lambda\ell
       \quad\text{and at least K retained bands are occupied}.         \tag{2}
\]
On the simplex use \((\log N)x_i\) in place of \(\log p_i\), for any \(X\le N\le2X\). We prove uniformly in N that the true and ordinary contributions
\[
       [I_j1_{\rm bad}|D_a|^2],\qquad
       \int 1_{\rm bad}|D_x(a)|^2d\mu_j^1(x)
                 \quad\text{are both }O(2^jL^{-c_1})                 \tag{3}
\]
for some \(c_1>0\). This step cannot use the absolute incidence bound [L25 §6](true-centre.md) multiplied by \(2^j\); that loss can exhaust the band saving.

**Two pivots without losing all signs.** Write \(p=P^-(n),\ t=\log_Xp,\ v=\log(1/t)\). Pair at p: the oriented divisors of \(n/p\) contributing to \(D_a\) have log in
\([a\log n-\log p,a\log n)\).
Their complementary divisors of \(n/p\) obey the corresponding window for \(1-a\), with endpoints reversed, and a common sign ratio \((-1)^{j-1}\). Both sides have log at least \(\epsilon L/2\) because \(t\le2/j\). In each split orient the side with **smaller largest prime** first. Denote the two largest primes by \(q<r\), one per side; assign the breakpoint \(a'=a\) or \(1-a\) according to the orientation. Each has \(\log_X\ge d=\epsilon/(3j)\). All primes of
\(G=n/(pqr)\) larger than q are forced to the second side; the others can be assigned arbitrarily. Put \(k=j-3\). Up to a unit sign, for these fixed pivots the sum is
\[
 T(z)=\sum_{S\subseteq{\cal I}}(-1)^{|S|}
             1_{z-t\le y_S<z},\qquad
 z=a'\log_X n-\log_X q,\qquad
 {\cal I}=\{l\mid G:\ l\ {\rm prime},\ l<q\},\quad y_l=\log_X l.
\]
The alternative endpoint convention is allowed. By Cauchy the square is bounded by \(2j^2\) times the sum of \(|T|^2\) over pairs and both breakpoint choices. Whenever the fixed-pivot side conditions fail that group is zero.

For fixed p,G there are at most \(k+1\) possibilities for \({\cal I}\): either all primes of G, or those below a threshold s which is the *first* prime of G above q. In the latter case \(y_s\ge d\). Sum the **nonnegative squares** over these possibilities, dropping the other ordering restrictions on q,r. Pivots are always above the retained bands, so the bad-row test depends only on p,G. The same holds for the continuous version. Ties are null there; in the discrete case n is squarefree.

**Passing from actual pairs to a line integral.** For this upper bound only, partition the two log-coordinates \((\log_X q,\log_X r)\) into cells of side \(\Delta=L^{-24}\). In a contributing cell let Q and R denote the lower prime sizes. They exceed \(X^{d/2}\) for large X and \(QR\asymp X/(pG)\). There are \(\ll j Q\Delta\) primes q in the cell. At each fixed q there are at most
\[
        \ll \mathcal S(pG)\, j^2 R\Delta/L,\qquad
        \mathcal S(m)=\prod_{l>2,\ l\mid m,\ l\ {\rm prime}}(l-1)/(l-2)
\]
primes r for which \(pGqr+h\) is prime. Indeed the interval lengths are comparable to \(Q L\Delta,R L\Delta\) with logs at least a constant times \(L/j\). Use the one- and two-root upper sieves of [L25 §6](true-centre.md) at a small fixed power of the interval length, not of X: the CRT remainder per squarefree sieve divisor u is at most \(2^{\omega(u)}\), prime values exceed the sifting threshold, and the factor at q is bounded. The sharpened cell estimates therefore have absolute constants apart from the fixed \(\epsilon\).

After dividing by H the cell price is \(\ll j^3 \mathcal S(pG)L\Delta^2/(pG)\). Write \(b'=\log_X n\). Transform the area variables to \(b',z\) with absolute determinant 1; all cells together have \(b'\) in an interval of width \(O(1/L)\). The supremum of \(|T|^2\) on a cell equals its point value except possibly where z lies within \(4\Delta\) of one of at most \(2^{k+1}\) discontinuities; bound the difference there by \(4^k\). Therefore the charge for this p,G and threshold, before the \(2j^2\) multiplier, is at most
\[
   \ll \frac{j^3\mathcal S(pG)}{pG}
            \left(\int_{\mathbb R}|T(z)|^2dz+O(8^k\Delta)\right).       \tag{4}
\]
Endpoint conventions do not affect the integral. The total additive error is negligible even after all polynomial factors in j, since \(\sum_p1/p\ll\ell\), \(\sum_{G}\mathcal S(G)/G\ll(\ell+C)^k/k!\ll L\) for products of k distinct primes at most X, and \(8^k\le L^{\log8}\).

In the continuous counterpart take \(t=x_{\min}\), the pivot coordinates as \(x_q,x_r\), and \(z=a'-x_q\). At fixed t and k non-pivots the constraint \(\sum x_i=1\) supplies \(x_r\), and \(dx_q/(x_qx_r)\ll j^2 |dz|\). The choices of minimum and ordered pivots leave exactly \(1/k!\) against the labelled remaining measures \(\prod dy_l/y_l\); the minimum costs \(dt/t\). Thus (4) applies without the mesh error and without \(\mathcal S\), with harmonic integration in place of sums. The bands are on \(y_l\log N\); for the minimum \(\log(L/(t\log N))=v+O(1/L)\).

## 3. Plancherel price of an omitted band

For each threshold,
\[
       \int |T|^2 dz=\frac1{2\pi}\int_{\mathbb R}
           \frac{|1-e^{i\xi t}|^2}{\xi^2}
            \prod_{l\in{\cal I}}|1-e^{i\xi y_l}|^2\,d\xi .                \tag{5}
\]
For discrete primes discard \(|\xi|>L^{12}\) by \(O(4^kL^{-12})\) using the same crude reciprocal bound as in (4); keep all frequencies in the continuous case.

If all G labels are selectable put \(u=1,\ k'=k\). Otherwise sum the single threshold label s with \(y_s\ge d\) at reciprocal cost \(O(1+\log j)\) and put \(u=y_s,\ k'=k-1\). There are at most k choices of its index in a labelled list. Ignoring further coincidences for the nonnegative integral, the remaining k' labels cost at most \(W^{k'}/k'!\), with
\[
 W=\sum_{p<l\le X\ {\rm allowed}}\frac{\mathcal S(l)}l
       \left(1_{y_l<u}|1-e^{i\xi y_l}|^2+1_{y_l\ge u}\right) .         \tag{6}
\]
The continuous W has \(dy/y,\ t<y<1\). Use all labels for the first failure of (2); given a central minimum but fewer than K occupied bands, allow at most \(K-1\) specified bands, forbidding the others. The number of choices is \(O(\ell^K)\). The minimum lies below all these bands, u above them, for sufficiently large X.

Uniformly over thresholds and the retained frequencies,
\[
              W\le 2\{v+C\log(2+\ell)-c_2\ell\,1_{\rm omitted}\},       \tag{7}
\]
where \(c_2>0\) is fixed, the last term used only in the central case with bands forbidden. In fact, replacing each selectable factor by \(2-2\cos(\xi y)\), the cosine integral over any interval with the indicated bands removed is bounded below by a negative absolute constant. Below \(1/|\xi|\) the cosine is nonnegative. Above it the full interval costs \(O(1)\) by integration by parts. The first removed piece costs \(O(1)\) and subsequent ones form a convergent geometric bound \(O(1/(|\xi| y_{\rm left}))\). Each removed band has harmonic length \(\log 2\) and there are \(\asymp\ell\) such bands. In the discrete case \(\mathcal S(l)-1\) costs a bounded sum. Primes with \(\log l\le \ell^4\) cost \(O(\log(2+\ell))\) trivially. For the others the classical PNT remainder \(O(x e^{-c\sqrt{\log x}})\) and partial summation replace the sum by the integral with \(o(1)\) total error, even after a polynomial in \(\ell\) times \(L^{12}\) for variation and endpoints. This proves (7).

The remaining frequency integral of \(|1-e^{i\xi t}|^2/\xi^2\) costs \(O(t)\), exactly canceling the minimum's harmonic singularity. Up to powers of \(\ell\), after division by \(2^j\) we have merely
\[
   \sum_{a_0\ge0}
       e^{-a_0}\,
       \frac{(a_0+1+C\log(2+\ell)-c_2\ell\,1_{\rm omitted})_+^{k'}}{k'!}
\]
over the relevant unit intervals \(a_0\le v<a_0+1\). Here the actual minimum charge uses \(\sum_{p\le X^\sigma}\log p/(pL)\ll \sigma\); the continuous one uses \(dt\). Shrink \(c_2\) so the shifted argument in the central region is positive. For central omitted bands, shifting into the Gamma density as in [L26 §2](incidence-law.md) gives \(e^{-c_2\ell}\) times a power of \(\ell\). For the other failure the shift is \(O(\log\ell)\) and the Gamma integral outside distance \(\lambda\ell/2\) from \(k'+1\) is exponentially small in \(\ell\) by its elementary exponential moment \((1-s)^{-k'-1}\). Polynomial losses are absorbed. This proves (3).

## 4. Two band phases, then all prime coordinates

For the joint good part, write \(n=Ag\) using [L26 §3](incidence-law.md) with one selected prime per band and first-occupied weight \(\rho_T(g)\). The minimum belongs to g and recovers the central test; assume g squarefree with \(j-K\) factors. Dropping and restoring \((A,g)=1\) costs \(O(X L^{O(1)}e^{-L^{\theta_0}})\) exactly as there: even here \(4^j\le L^{\log4}\). A direct use of both full divisor expansions is now possible.

For each breakpoint replace the step \(1_{\log d-a\log n<0}\) by a tent convolution on scale \(\eta=L^{-24}\) in **natural logs**, truncating the step first to \([-3L,0)\). The same for b. This changes the weighted sums by \(o(HL\,L^{-2})\), even before the \(2^{-j}\) discount. Indeed any discrepancy requires some \(d\mid n\) with \(|\log d-a\log n|\le\eta\) or the b analogue. There are \(O_\epsilon(X\eta+X^{1-\epsilon})\) such integers: \(d\asymp X^a\), and the complementary integer lies in an interval of length \(O_\epsilon(X^{1-a}\eta)\) by the log constraint. Bound the remaining weight by \(4^j O(L)\). Moving the endpoints by h or dropping output prime powers costs \(O(X^{1/2}L^{O(1)})\).

The two Fourier transforms have \(L^1\) norms \(O(\log(L/\eta))\) each. Assign each band label to either or both or neither of the two divisor subsets. At each frequency pair \((\xi,\zeta)\) its phase at a prime l in band i is
\[
 l^{\,\sqrt{-1}(\xi(1_{i\in S}-a)+\zeta(1_{i\in S'}-b))}.
\]
This is a single permitted multiplicative band weight. The remaining factor on g, including both signs and all choices of its subsets, has absolute value \(\le4^j\). Thus Hughes pays \(O(XL^{-10}4^{j+K}\ell^{K+2})\) to replace \(\Lambda(n+h)\) by \(\Lambda_z(n+h)\) with \(z=L^{\max(B,30)}\), as in L26. This is \(O(HL\,L^{-2})\). Reassemble all marked terms. This step does not put an arbitrary joint constraint on the selected band primes.

It remains to compute the model with the test (2). Every coordinate has **log at least** \(L^\kappa\). Use a grid of side \(\eta\) in each log coordinate \(u_i=\log p_i\), including all ordered lists divided by \(j!\). Repeated coordinates from equal primes have negligible total charge by the square-multiple bound with \(\exp(L^\kappa)\) as lower cutoff. In every full cell meeting the constraints, uniformly,
\[
 \sum_{\text{prime list in cell}}\Lambda_z(p_1\cdots p_j+h)
    =(\mathfrak S_2+O(L^{-10})+O(1/z))
             \int_{\rm cell} e^{\sum u_i}\prod_i\frac{du_i}{u_i}.     \tag{8}
\]
The common choice \(z=L^{\max(B,30)}\) makes the \(1/z\) error harmless. For a fixed list except the last prime use [L25 §5](true-centre.md) on that last interval, of length comparable to \(P\eta\) at size P with \(\log P\gg L^\kappa\). Bonferroni moduli \(z^{O(\ell^2)}=P^{o(1)}\) have bounded coefficients, hence maximal BV for the two endpoints saves any fixed power of L relative to the interval main term by increasing its saving parameter. The forbidden class is a unit at every odd small prime; the omitted Euler tail costs \(O(1/z)\). Apply PNT independently in all other full cells, choosing an extra two log powers to absorb \(j=O(\ell)\). The same argument holds on boundary cells counted in full.

Indeed every boundary cell lies in a width \(O(j\eta)\) neighborhood of one of \(O(j\ell+2^j)\) planes: a product endpoint, a threshold from (2), or a divisor cut. In the last case the coefficients are \(1_{i\in S}-a\) or \(1_{i\in S}-b\); each has absolute value at least \(\epsilon\). In all cases there is a coefficient bounded away from zero. On these cells \(\sum u_i=L+O(1)\), all \(u_i\gg L^\kappa\). Integrate first in that one coordinate; the others have harmonic length \(\le\ell+O(1)\). Thus, with the \(1/j!\) and the crude \(4^j\) bound, their charge is
\(O_\epsilon(X\,4^j (j\ell+2^j)j\eta\, L)\).
For all cells combined the charge before the relative error in (8) is \(O(X\,4^j L)\) by the same harmonic bound. Both errors are \(O(HL\,L^{-2})\).

Finally let \(N=\exp(\sum u_i)\), \(x_i=u_i/\log N\). Then
\[
       \frac{e^{\sum u_i}}{j!}\prod_i\frac{du_i}{u_i}
           =\frac{dN}{\log N}\,d\mu_j^1(x).
\]
The test (2) is exactly its simplex version at N. By (3) and Cauchy it can be removed at both the true and ordinary ends at normalized cost \(O(L^{-c_1})\). For prime outputs the conversion of \(\Lambda\) to L, and the averaging of \(1/\log N\) on \(X<N\le2X\), cost \(O(1/L)\) in (1). To justify the first conversion for signed products, apply the proof first with equal cuts: positivity on the true side and the \(O(2^j)\) ordinary bound of L19 give the same true upper bound. Then use Cauchy for different cuts. This proves (1).

**Check.** `py -3 -B moving-kernel97.py` tests the signed grouping at arbitrary cutpoints, strict inequalities at ties, the two-pivot line integral and normalization. The result is a transfer for the full moving **composite** kernel, not an estimate at \(j=1\).
