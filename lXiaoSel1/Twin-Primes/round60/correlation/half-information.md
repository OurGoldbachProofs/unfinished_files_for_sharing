# R60 · Critical residue, sharp with half-scale arithmetic information on T

This paper argument uses classical prime estimates only for §§1–4. Section 5 separately records what is and is not obtained for the **full** exterior. No fixed-coefficient prime-pair conclusion follows.

## 1. Statement

Use the full hidden interval and notation of [R59b low-scales](../../round59/correlation/low-scales.md). We allow fixed
\(0<\alpha<\theta<1,\ \beta,\tau\ge0,\ h\ne0\) an integer. Thus \(L=\log X,\ \ell=\log L,\ W=\log U=L^\alpha,\ V=\log Z=L^\theta,\ \epsilon=W/V,\ s=\log(1/\epsilon)\). The prime p is uniform on \((X,X+H]\), \(X/L^\beta\le H\le X\), in a reduced residue class \(a\bmod m,\ m\le L^\tau\). Put
\[
 n=p-h=BCT,\qquad J=\Omega(C),\qquad x_t=\log(X/t)/V,
\]
with B,C,T the full parts on primes \(\le U,(U,Z],>Z\), respectively. Compare to the independent records \(B_*\sim\pi\) of [R56 exterior §1](../../round56/lead/exterior.md), \(T(N)\) for N a uniform integer in \(\mathcal J=(X-h,X+H-h]\), and an independent uniform residue modulo d. TV is the supremum over events, half the absolute mass of a difference of probabilities.

Fix \(A\ge3\). Instead of T itself observe
\[
                (T\bmod q,\ \mathcal P(x_T)),
\]
where the partition \(\mathcal P\) uses at most \(L^A\) intervals on \([-\log(3)/V,L/V]\) and the largest width is at most \(C_1\epsilon\), for fixed \(C_1>0\). Endpoints and partitions may depend on X, q, B and the observed class modulo q. Denote by \(D_d(q,\mathcal P)\) the joint TV after this mapping, retaining B and the residue of J. Then
\[
 \boxed{\quad D_4(q,\mathcal P)=\frac{2}{\pi|\Gamma(i)|}\,s\epsilon+O(\epsilon),
 \qquad D_d(q,\mathcal P)\ll\epsilon\quad(d=2,3).\quad}              \tag{1}
\]
For \(d=4\) the same first-order result holds when the partition is chosen without B and B is then dropped.

More precisely, given \(A_0>0\) and \(0<\delta<1/2\), (1) holds in **every** dyadic block \(Q\le q<2Q\), \(1\le Q\le X^{1/2-\delta}\), outside at most \(O_{A_0,\delta}(Q L^{-A_0})\) moduli, uniformly for all such partitions. It holds for **all** \(q\le L^{C_2}\), for any fixed \(C_2\), by choosing \(A_0>C_2+1\). The constants may depend on the fixed data. No simultaneous observation of the vector of residues over all good q is meant. A single q is observed.

## 2. Prime-to-model comparison with an extra modulus

Let \(w=L^R\) for sufficiently large fixed R; put \(\Lambda_w(v)=1_{P^-(v)>w}\prod_{l\le w}(1-1/l)^{-1}\) over primes. Use the two measures
\[
 \mu_{\rm p}(n)=\frac{\varphi(m)}H\log(n+h)\,1_{\{n+h\ {\rm prime}\}},
 \qquad \mu_w(n)=\frac{\varphi(m)}H\Lambda_w(n+h)
\]
on \(n\in\mathcal J,\ n\equiv a-h\bmod m\), zero elsewhere. The first differs in absolute mass from the uniform prime law by \(O(1/L)\), by the prime number theorem in the given small progression. This is \(o(\epsilon)\).

For fixed q allow **any** test of modulus at most one on \((B,C,T\bmod q,x_T)\), piecewise constant in the last variable on at most \(L^A\) intervals separately for each choice of the others, with no restriction on interval lengths. For every fixed N, choosing R sufficiently large after N, we have
\[
 \frac1Q\sum_{Q\le q<2Q}\ \sup_{\rm tests}
       \left|\sum_n (\mu_{\rm p}-\mu_w)(n)\,{\rm test}(n)\right|
                          \ll_N L^{-N}.                              \tag{2}
\]
The full hidden table in (2) is allowed; this is not merely an assertion about an averaged count. Here and throughout Q may be rounded at the ends of its dyadic block.

To prove (2) retain \(bc=BC\le Z^{C_3\ell}\); its split is unique by prime support. The omitted mass is negligible to the required precision by counting multiples with the weight \(O(\varphi(m)L/H)\). Indeed Rankin with exponent \(1/V\) bounds the omitted harmonic sum by \(O(Ve^{-C_3\ell})\), as
\(\prod_{l\le Z}(1-l^{-1+1/V})^{-1}\ll V\) by Mertens and \(\sum_{l\le Z}(\log l)/l\ll V\). For \(n=bc\,t\) impose \(P^-(t)>Z\) by truncating inclusion-exclusion on \(d'\mid t,\ d'\) squarefree, \(P^+(d')\le Z\), before order \(r=\lceil C_4\ell\rceil\). The absolute error is bounded by the sum of the order-r indicators. After summing over t-classes and all intervals the normalized cost is
\[
 \ll \frac{X\varphi(m)L}{H}\sum_{bc}\frac1{bc}
            \frac{(\sum_{l\le Z}1/l)^r}{r!}\ll_N L^{-N}
\]
on choosing \(C_3,C_4\) large enough. Here even the prime bound needs no distribution input.

For each remaining tuple and \(t\equiv v\bmod q\) the compatible congruences give one progression \(n\equiv c_0\bmod D\), with
\[
                            D=[m,bc\,[q,d']] .
\]
A test interval gives one ordinary subinterval of \(\mathcal J\), say length H'. For primes the local main term is
\[
          \frac{H'\varphi(m)}{H\varphi(D)}
                 1_{\{(c_0+h,D)=1\}}.                               \tag{3}
\]
A nonunit class contains no sampled prime since \(D\le X^{1/2-\delta/2}\) for large X. For the errors let \(E(D)\) be the maximal endpoint and reduced-class Chebyshev prime error up to \(3X+O_h(1)\); prime powers may be removed by the usual trivial estimate in Bombieri–Vinogradov. The number of tuples \((q,bc,d')\) giving D is at most \(\tau(D)^3\) since all three divide D. The at most \(2Q\) choices of v are paid by averaging over q, even though each may take its own worst endpoint. The average total price is therefore
\[
 \ll \frac{\varphi(m)L^A}H
     \sum_{D\le X^{1/2-\delta/2}}\tau(D)^3 E(D)
                    \ll_N L^{-N}
\]
by maximal Bombieri–Vinogradov, \(E(D)\ll XL/D\), Cauchy and
\(\sum_{D\le X}\tau(D)^6/D\ll L^{64}\) (e.g. \(\tau^6\le\tau_{64}\)). There is no extra price per possible value of B or C.

For the model let \(D_w\) be the w-smooth part of D. Its local main term is
\[
       \frac{H'\varphi(m)}{H D}\,
       \frac{D_w}{\varphi(D_w)}1_{\{(c_0+h,D_w)=1\}} .               \tag{4}
\]
Indeed reject forced failures and use two adjacent Bonferroni truncations of order \(C_5\ell+O(1)\) for the remaining roots modulo primes through w. They cost \(O_N(L^{-N})\) in total if \(C_5\) is sufficiently large: the sum of local probabilities is \(O_R(1+\log\ell)\), and the total main weights before sieving for fixed q are bounded by
\[
  \varphi(m)\sum_{bc,d'}\frac1{[m,bc\,d']}\ll\varphi(m)V^2.
\]
In fact the compatible v partition the underlying progression, and interval lengths sum to at most H. The multiplier from the w-sieve is \(O(\log w)\). The total number of floor errors per q is \(O(QX^{o(1)})\), since \(bc,d'\le X^{o(1)}\), the extra sieve moduli are \(\le w^{C_5\ell+3}=X^{o(1)}\), and there are at most \(L^A\) intervals per class. This is negligible after normalization.

To compare (3) and (4), the Euler factor on primes \(l>w\) dividing D costs \(O(L/w)\) relatively. Any extra forbidden nonunit must occur at such a prime dividing q but not \(mbc\,d'\), since \(w>m+|h|\) and \(bc\,d'\mid n\). For fixed \(q,bc,d'\) it affects exactly a \(1/l\) fraction of compatible v when the underlying progression exists, by CRT. Even assigning H to the sum of the lengths for each such class costs in total at most
\(O(\varphi(m)V^2(\log w)L/w)\). Taking R large proves (2), and Markov gives an \(O(L^{-2})\) discrepancy for each good modulus with the exception count in §1.

## 3. The model on the full discrete exterior

We need an improvement on the translation estimate used in [R58 exact-count §§2–3](../../round58/correlation/exact-count.md). For the short analysis below, t is still an **integer with all its bits**. Use the weights and kernel there:
\[
 w_t=\frac{\prod_{l\le Z}(1-1/l)^{-1}}{Vt}
          1_{\{\sqrt X\le t\le3X,\ P^-(t)>Z\}},\qquad
 f_z(x)=\sum_{k\ge1} z^k h_{s,k}(x),\quad |z|=1 .
\]
Here \(h_{s,k}(x)\,dx\) is the subprobability law of the sum of points of a Poisson process of intensity \(dy/y\) on \((\epsilon,1]\), on count k. Write \(F_z=\epsilon\delta_0+f_z\,dx\). Use zero densities on negative arguments. This notation is local: these are finite-cutoff densities, not the infinite-process density.

For a test of \((b,t)\), weight the model by \(z^J\), yielding the complex table \(\mu_{w,z}(b,t)\). The model part of [R57 interlaced (3)–(4)](../../round57/correlation/interlaced.md) and the coupling in R58 exact-count §3 give
\[
 \sum_{b,t}\left|\mu_{w,z}(b,t)-
    \pi_b w_t \frac1H\int_{\mathcal J}
       f_z\left(x_t+\frac{\log(u/X)-\log b}{V}\right)\,du\right|
                      \ll\epsilon .                                  \tag{5}
\]
For ordinary N replace \(\pi_b\) by the independent ordinary geometric law \(\pi_b^0=\prod_{l\le U}(1-1/l)/b\) on U-smooth b. In (5) **do not** pass through the unrestricted Hughes step of R57 §2 or delete the shift band by band.

Here are details on the range and precision of this use. For the positive model or ordinary integers, \(C=1\) costs \(O(\epsilon)\) by the same truncation and local calculation as in §2 with \(q=1\), or the direct upper sieve in R57 §2. Repetitions above U cost \(O_N(L^{-N})\) by direct counting. For \(C>1\) mark a prime of the highest occupied log-doubling band, with reciprocal multiplicity of that band. Its variable is removed by prime BV in the w-sieve and the fixed progression, with arbitrary inverse-log precision: on a dyad of size Y all moduli are \(\le mw^{O_N(\ell)}=Y^{o(1)}\) since \(\log Y\gg L^\alpha\); the other factors admit \(O(X/Y)\) choices by their disjoint supports as in R57 §3. The averaged local multiplier is the small-table likelihood ratio to the ordinary law, with ordinary marginals after w; its difference from \(\pi\) costs \(O(1/w)\) in small-table mass. Terms \(t<\sqrt X\) are negligible by the smooth harmonic tail \(O(V\exp(-.4L/V))\). Ordinary rough t have
\[
           \sum_{t:\ x_t\in I}w_t=|I|+O_N(L^{-N})                     \tag{6}
\]
on every interval in \([-\log(3)/V,L/(2V)]\), by Bonferroni with \(Z^{O_N(\ell)}=X^{o(1)}\) as in R58 (5). Thus all these model steps still hold for \(\theta<1\). R58 (6) and the cumulative-intensity coupling are uniform under the retained shift: the total sampling cost of displacing \(1_{(a_i,b_i]}(x)/x\) by d is \(\ll(|d|+O_N(L^{-N}))/a_i\) by (6), with \(a_i\ge\epsilon,\ b_i/a_i\le2\), allowing arbitrary fixed precision before summing. The same bound for its integral without displacement is \(O(1)\); the sum of the top-band coefficients \(b_i\) is bounded. This proves (5), accounting for the local replacement after w. Formula (6) never identifies a discrete law with a continuous one in TV.

We now show that for \(z=1,i,-i,-1,e^{\pm 2\pi i/3}\),
\[
  \|f_z\|_\infty+\mathrm{Var}(f_z)\ll1,\qquad
                 \int_1^\infty|f_z(x)|\,dx\ll\epsilon\quad(z\ne1). \tag{7}
\]
Here Var means total variation of a function on the real line. Singling out a point in the sum gives the density identity
\[
            x f_z(x)=z\int 1_{\{\epsilon<x-v\le1\}}\,F_z(dv).
\]
For \(x\le1\) the density is \(H_z'(x/\epsilon)\) with \(H_z\) as in [R59b (2)](../../round59/correlation/low-scales.md), i.e.
\(H_z=1\) on \([0,1]\), \(uH_z'(u)=zH_z(u-1)\) thereafter. In particular the primitive including the atom on \([0,x]\) is \(\epsilon H_z(x/\epsilon)\). For the imaginary z, \(H_z\) is bounded by R59b (3) and its conjugate. For \(\Re z<0\) on our list, the initial estimate \(|H_z'|\le1\) and
\[
 (u^{-z}H_z(u))'=z u^{-1-z}(H_z(u-1)-H_z(u))
\]
give \(H_z=O(1)\). Reinsert \(H_z'=O(1/u)\) to obtain
\(H_z=O(u^{-1/2})\) for the third roots and \(O((1+\log u)/u)\) at \(-1\), for \(u\ge2\). Thus for all nontrivial z listed, \(H_z''(u)=(zH_z'(u-1)-H_z'(u))/u=O(u^{-2})\) above 3. For \(z=1\) the same second derivative is initially \(O(1/u)\); reinsert this estimate into the difference of first derivatives to obtain \(O(u^{-2})\). This proves the first bound in (7) up to 1, including the jump at \(\epsilon\).

For \(x>1\), the part of the density identity with \(v\le1\) is \(O(\epsilon)\) for the nontrivial characters, supported on \(1<x\le2\). The part with \(v>1\), after dividing by x and integrating absolute values, costs at most
\(\int_1^\infty |f_z(v)|\log(1+1/v)\,dv\).
The factor is at most \(\log 2<1\); this gives the tail in (7). The density on \(x>1\) is bounded by 1 since \(\|F_z\|_1\le1\); its derivative there is
\((z(f_z(x-\epsilon)-f_z(x-1))-f_z(x))/x\) almost everywhere, of absolute integral at most 3. Together with the possible jump at 1 this finishes (7).

Both small-table laws have mean \(\log b=O(W+\log m)=O(W)\) by their local factors. Consequently (6)–(7) and the ordinary BV translation inequality now remove the full shift in (5) at total cost \(O(\epsilon)\). In particular
\[
 \sum_{b,t}|\mu_{w,z}(b,t)-\pi_b w_t f_z(x_t)|\ll\epsilon,\qquad
 \sum_t|\Pr(T(N)=t)-w_t f_1(x_t)|\ll\epsilon .                     \tag{8}
\]

## 4. Reading the critical coefficient

First use the model on full T. By (7) and the estimates for \(H_z'\) the nontrivial second- and third-root densities have absolute integral \(O(\epsilon)\); (6) transfers this to the sampled measure. Hence the Fourier inversion of (8) at d equal to 2 or 3 costs \(O(\epsilon)\) even on the full discrete model exterior.

At d equal to 4 the terms with z equal to \(i,-i\) contribute
\(\pi_b w_t\Re(i^{-j} f_i(x_t))/2\) at residue j. The remaining terms after subtraction of the uniform comparison cost \(O(\epsilon)\) in absolute mass. Thus half the absolute mass of the difference on the full model exterior is
\[
       \frac12\int_{\mathbb R}(|\Re f_i|+|\Im f_i|)\,dx+O(\epsilon).
\]
Here (6) and (7) control the quadrature and upper tail. On \(2\epsilon\le x\le1\) use R59b (3):
\[
             f_i(x)=\frac{e^{-i\gamma}}{\Gamma(i)}
                           (x/\epsilon)^{i-1}+O((x/\epsilon)^{-2}).
\]
Changing variable to \(\log(x/\epsilon)\) gives (1), since the mean of
\(|\cos v|+|\sin v|\) is \(4/\pi\), with bounded primitive after subtracting that mean. The lower part \(x<2\epsilon\) costs \(O(\epsilon)\).

Coarsening to the displayed record changes this main term by \(O(\epsilon)\). Indeed, for either real component and fixed b, within each class-interval cell the loss in absolute mass from summing before taking the absolute value is at most twice the oscillation in that interval times its \(w_t\) mass. Even for different partitions for different classes, write the oscillation as the variation measure of that interval. A given point of the variation measure charges only t within \(C_1\epsilon\) of the point, whose **total** weight over all classes is \(O(\epsilon)\) by (6). Integrating gives \(O(\epsilon)\) by (7); the standard one-sided versions at jumps, or charging both one-sided jumps separately, give the same bound. Sum against \(\pi_b\). When B is omitted, first sum the product measure in (8) over b. Finally (2) transfers the coarsened, but not the unrestricted, computation to actual primes. This proves (1).

## 5. The residual for full T identities

For \(\theta<1/2\) we can use the printed Hughes input of R57, picking R large enough also for that argument. Let \(\mathcal F\) be the no-selection event of R57 §2: none of its four colors has K occupied complete bands. For \(z=1,i,-i,-1\) put
\[
 \mathcal R_z(b,t)=
    \sum_{\substack{n\in\mathcal F\\B(n)=b,\ T(n)=t}}
       z^{\Omega(C(n))}(\mu_{\rm p}(n)-\mu_w(n)).
\]
On the complement of \(\mathcal F\), R57 §2 gives \(O(L^{-2})\) in these absolute-mass tests using the selected tags, including the negligible square costs. On the no-selection event with \(J=0\) the price is only \(O(\epsilon)\). It follows from (8) and Fourier inversion that on **unrestricted** T
\[
 \left|D_4-\frac{2}{\pi|\Gamma(i)|}s\epsilon\right|
             \ll\epsilon+\sum_{z=1,i,-i,-1}\|\mathcal R_z\|_1.      \tag{9}
\]
In fact the lower inequality at cost \(O(\epsilon)\) alone already follows from the coarsened test with \(q=1\). The known bound for the rightmost sum is \(O_K(\epsilon(1+s)^{4K})\), not \(o(s\epsilon)\). By (2) its signed projections onto the stated coarsenings are negligible for the good moduli, since even the no-selection indicator is determined by C. In particular, almost-half-scale modular observations are not by themselves a way to bound the full norm. We do not assert the unrestricted upper asymptotic.
