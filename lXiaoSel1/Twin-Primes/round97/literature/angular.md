# R97-L19 · Angular law for the sharp Möbius sum and its exponentially thin middle transition

**Result type.** A simplex law and a true fixed-order upper comparison, not a signed estimate. The main example is the discontinuous degree-zero jump in [R97-L18](low-pivots.md). Unlike a pointwise oscillatory double integral, a single Plancherel integral in the **relative breakpoint** is absolutely convergent even at degree zero. Higher integer degrees are included to give a common normalization and an independent comparison with the analysis of the lead seat. No priority claim.

## 1. A sharp parity window

Fix an integer \(r\ge0\). Use \(x_+^0=1_{x>0}\), not \(1_{x\ge0}\), and put
\[
 D_y(a)=\sum_{S\subseteq[j]}(-1)^{|S|}(a-y_S)_+^r,
 \quad y_S=\sum_{i\in S}y_i,\quad d\nu_j(y)=\frac1{j!}\prod_i\frac{dy_i}{y_i}.
\]
On the positive simplex \(\sum y_i=1\) use \(d\mu_j^1=\prod_{i<j}dy_i/(j!\prod_{i\le j}y_i)\). For \(l\ge r+2,\ 0<a<1\) let
\[
 K_l(a)=\int |D_x(a)|^2d\mu_l^1(x),\qquad
 q=r+1/2,\quad \beta=1/q,\quad
 c_r=\frac{(r!)^2}{2\pi(2r)!\,q},
 \qquad \mathcal K_r(a)=\frac{c_r}{\mathrm B(q,q)}[a(1-a)]^{q-1}.
\]
Write \(\Phi\) for the standard normal cdf and take \(\log(1/0)=+\infty\). Uniformly as \(l\to\infty\) on any compact subinterval of \((0,1)\),
\[
 \boxed{\quad
 \beta^{-l} K_l(a)=\mathcal K_r(a)
 \left[1+(-1)^{l+r+1}\Phi\!\left(
          \frac{2q\log(1/|1-2a|)-l}{\sqrt l}\right)\right]+o(1).\quad}    \tag{1}
\]
The error is **additive**, including at a vanishing bracket. At \(r=0\) the envelope is \(1/(\pi^2\sqrt{a(1-a)})\). At \(a=1/2\), even sharp orders vanish exactly and on odd orders the ordinary integral is asymptotic to \((4/\pi^2)2^l\). A distance comparable to \(e^{-l}\) from the centre retains **half** the parity contrast in degree zero, not none or all. The Gaussian regime is linear in the log-distance, with width \(\sqrt l\) on that scale.

## 2. Relative rotations of the two breakpoints

For \(j>r\), \(D_y(a)\) vanishes outside \([0,\sum y_i]\) since the difference kills polynomials of degree r. For a sequence \(\tau_j>0\) in a compact subinterval of \((0,\infty)\), form signed measures on \([0,1]\)
\[
  dM_j^\tau(v)=\beta^{-j}\left(\int D_x(v)D_x(\tau_j v)d\mu_j^1(x)\right)dv,
  \qquad b_j=\frac{2q\log(1/|1-\tau_j|)-j}{\sqrt j}.
\]
Then for every continuous test \(\psi\),
\[
 \int\psi\,dM_j^\tau
  =\Phi(b_j)\int_0^1\psi(v)\mathcal K_r(v)\,dv+o(1).                   \tag{2}
\]
Here is a proof including the exact transform. Use any \(s,t>0,\ \tau=\tau_j\). For each y integrate
\(D_y(a)D_y(\tau a)e^{-ta}\) over the whole breakpoint line; also give y the weight \(e^{-s\sum y_i}d\nu_j\). On rescaling \(\sum y_i=R,\ a=Rv\), the y radial measure is \(dR/R\), the a measure contributes R and the two differences contribute \(R^{2r}\). Thus the result is
\[
 (2r)!\,\beta^j \int_0^1\frac{dM_j^\tau(v)}{(s+tv)^{2r+1}}.
\]
On the other hand, at \(z=t/2+i\xi\) the transform of \(e^{-ta/2}D_y(a)\) is
\(r!\prod_i(1-e^{-z y_i})/z^{r+1}\). For the other factor use \(D_y(\tau a)=\tau^r D_{y/\tau}(a)\). Plancherel therefore makes the same result
\[
 \frac{(r!)^2\tau^r}{2\pi j!}\int_{\mathbb R}
 \frac{\Lambda_\tau(\xi)^j}{|\xi^2+t^2/4|^{r+1}}d\xi,\qquad
 \Lambda_\tau=\log(s+z)+\log(s+\bar z/\tau)-\log(s+z+\bar z/\tau)-\log s .
                                                                    \tag{3}
\]
Use principal logs on the right half-plane; the combination is obtained by integrating \((1-e^{-z y})(1-e^{-\bar z y/\tau})e^{-s y}dy/y\) with its phases. The exchanges are justified at each fixed j even when \(r=0\): on the diagonal the one-coordinate absolute-square integral is \(O_{s,t,\tau}(1+\log(1+|\xi|))\) by splitting at \(1/(1+|\xi|)\); the frequency denominator then gives integrability. Apply Cauchy for the mixed terms, both to the original pair and before interchanging frequency with the y coordinates. In particular the diagonal defines a finite positive measure, and the mixed one is finite as well.

## 3. The Gaussian switch in (3)

Write \(A=s(s+t)\), \(B_\tau=s+t(1+1/\tau)/2\). Use \(\xi=\sqrt A\,e^{w/2}\), \(w\ge1\), pairing positive and negative frequencies by taking real parts. The bounded frequencies omitted have price \(O_{s,t,r}(C^j/j!)\), with constants also depending on the compact range of \(\tau\). The two-sided frequency density becomes
\[
 A^{-q}e^{-qw}(1+O_{s,t,r}(e^{-w}))\,dw .
\]
Uniformly at large w,
\[
 \Lambda_\tau(\xi)=w+\log\frac{s+t}{\tau B_\tau}
 -\log\left(1+\frac{i(1-1/\tau)\xi}{B_\tau}\right)+O(e^{-w/2}).
                                                                    \tag{4}
\]
In particular \(|\Lambda_\tau|\le w+C\): the real part is between \(w/2-C\) and \(w+C\), with bounded imaginary part. Normalize the w-integral by \(j!/q^{j+1}\). Outside \(j/(2q)\le w\le 2j/q\) the result is \(o(1)\): majorize by \((w+C)^j e^{-qw}\) and translate w by C in the Gamma integral. Inside that interval the modulus of \((\Lambda_\tau/w)^j\) is bounded, and \(q w\) under the normalized weight \(w^j e^{-qw}\) has Gamma law of shape \(j+1\), rate 1.

Put \(B=2q\log(1/|1-\tau|)\). If \(qw<B-j^{1/4}\), both \(|1-\tau|\) and \(|1-\tau|\xi\) tend uniformly to zero there, so \((\Lambda_\tau/w)^j=1+o(1)\). If \(qw>B+j^{1/4}\), the subtracted logarithm in (4) has real part at least \(j^{1/4}/(2q)-O(1)\), so \(|\Lambda_\tau/w|^j=o(1)\). The intermediate strip has probability \(O(j^{-1/4})\) by the Gamma density bound \(O(j^{-1/2})\). The central limit theorem for the sum of \(j+1\) independent mean-one exponentials gives probability \(\Phi(b_j)+o(1)\) on the first part, including moving endpoints, since the limiting cdf is continuous. The prefactor \(\tau^r\) may be dropped at this precision: either \(\tau\to1\) or the switch is zero in the limit along subsequences bounded away from 1.

Combining (3)–(4) gives
\[
 \int_0^1 \frac{dM_j^\tau(v)}{(s+tv)^{2r+1}}
       = c_r\,A^{-q}\Phi(b_j)+o(1).
\]
This is (2) for the displayed tests: the beta integral is \(\mathrm B(q,q)A^{-q}\), by the substitution \(v/(1-v)\). The diagonal \(\tau=1\) is positive, so these tests bound its total mass uniformly in j; Cauchy and \(u=\tau v\) give the uniform variation bound for all mixed measures. The tests determine finite measures on \([0,1]\), as seen by differentiating in t at \(0+\) for fixed s. Compactness now proves (2) for every continuous test.

## 4. From slices to a pointwise sharp cut

For \(a,b\) in a fixed compact subinterval of \((0,1)\), let
\[
 J_j(a,b)=\int_{\sum y_i<1}D_y(a)D_y(b)d\nu_j(y).
\]
Radial integration gives **exactly**
\[
 \beta^{-j}J_j(a,b)
     =a^{2r}\int_a^1 v^{-2r-1}\,dM_j^{\,b/a}(v).                       \tag{5}
\]
The moving threshold in this integral is legitimate in (2). Indeed any interval of length tending to zero has uniformly vanishing diagonal mass in the large j limit, by weak convergence to the non-atomic beta density. Cauchy applies to the other factor on the dilated interval, so the same holds for the mixed variation there. Working on convergent subsequences of \(a,b\), then using compactness, proves uniformity. Since
\[
 \int_a^1 v^{-2r-1}[v(1-v)]^{q-1}dv
      = \frac1q\left(\frac{1-a}{a}\right)^q ,
\]
we have
\[
 \beta^{-j}J_j(a,b)
 =\frac{c_r}{q\,\mathrm B(q,q)}a^{q-1}(1-a)^q
        \Phi\!\left(\frac{2q\log(1/|a-b|)-j}{\sqrt j}\right)+o(1).    \tag{6}
\]
The ratio \(b/a\) changes the logarithm in this cdf by only \(O(1)\).

On the simplex of size l, use \(1=\sum_i x_i\) by symmetry to eliminate the last reciprocal and its factorial. Put \(j=l-1,\ s_y=\sum y_i\). The last coordinate is \(1-s_y\), so
\(D_x(a)=D_y(a)-(-1)^{l+r}D_y(1-a)\)
by reflection \(D_y(s_y-u)=(-1)^{j+r+1}D_y(u)\). When \(r=0\) this is an almost-everywhere identity; all subset boundaries have measure zero for fixed interior a. It follows that
\[
 K_l(a)=J_j(a,a)+J_j(1-a,1-a)-2(-1)^{l+r}J_j(a,1-a).
\]
Substitute (6): replacing j by l in the cdf has vanishing cost even at unbounded normalized distance, and in the mixed term \(2(1-a)\) may be replaced by 1 since the cdf tends to zero away from \(a=1/2\). This proves (1).

## 5. What transfers to genuine primes

As in [R97ℓ](../lead/annulus.md), fix \(h=\pm2\) separately, \(H=2\prod_{p>2}(1-(p-1)^{-2})X/\log^2X\) over primes and \([F]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)F(n)\). Write \(A_a(n)=\sum_{d\mid n,\ d<n^a}\mu(d)\) on squarefree integers. By the fixed-order compact cap [LD12 (6)](../../round89/long-divisors/riesz.md), with \(K=3.243310\),
\[
 \limsup_X [1_{\mu^2(n)=1,\ \Omega(n)=l}A_a(n)^2]\le K K_l(a)
                                                                  \tag{7}
\]
at \(r=0,\ l\ge3\). On compact cuts the finitely many subset boundaries are null by the same box cap, and \(\log_X n\to1\) uniformly. To exhaust, pair at the smallest coordinate t as in [L18 §2](low-pivots.md); for \(t<\eta\ll\min(a,1-a)\) each surviving subset without that coordinate has sum in \([a-t,a)\), leaving two pivots bounded below in terms of a and l. The square costs at most \(2^l\) times that incidence count. Thus its discarded limiting cost tends to zero at fixed a and l, as required, before varying either. This is not the same as a uniform box theorem with l growing as X grows.

In particular, for the actual odd-order central sharp sum A, (7) gives
\[
 \limsup_{\substack{l\to\infty\\l\ \rm odd}} 2^{-l}
   \limsup_X[1_{\mu^2(n)=1,\,\Omega(n)=l}A(n)^2]\le 4K/\pi^2 .
\]
Even orders there vanish identically. Neither the ordinary limit nor this upper comparison gives a matching true lower bound or the sign of the odd sharp sum. In particular it is not an estimate of the high annular contribution in the twin-prime criterion.

Check: angular97.py verifies the normalization, moments, reflection and a complex relative-transform identity independent of the prime comparison.
