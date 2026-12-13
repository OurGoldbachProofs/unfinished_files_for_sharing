# R59b · Sharp-scale lower tests at the small moduli

**Classical inputs only.** Use [fixed-residues §1](fixed-residues.md), now hiding the full window. In fact this note permits \(0<\alpha<\theta<1\) for its lower bounds. Set
\[
 W=\log U=L^\alpha,\qquad T_0=\frac{\log Z}{\log U}=L^{\theta-\alpha},
 \qquad s=\log T_0,\qquad \epsilon=e^{-s}=1/T_0.
\]
Use \(D_d\) from [R58 cyclic §1](../../round58/lead/cyclic.md): joint TV of the two exterior records and the hidden count J modulo d against \(M\otimes\mathrm{Unif}_d\). Here \(M=\mathcal L(B_*,T(N))\) with independent records. Then
\[
 \begin{aligned}
 D_4&\ge\left(\frac{2}{\pi|\Gamma(i)|}+o(1)\right)s\epsilon,\\
 D_d&\ge\big(\log d+\gamma+e^{-\gamma}/d+o(1)\big)\epsilon
                          \quad (d=2,3).                             \tag{1}
 \end{aligned}
\]
The first constant is about 1.22060 and applies to **any** exterior comparison independent of a uniform residue. The next two constants are about 1.55109 and 1.86298; here the specific comparison matters. These are lower estimates, not matching upper constants. As in R58, \(s-\sigma=O_A(L^{-A})\) at every fixed A.

## 1. A scale statistic accessible from the records

Write \(C=C(p-h)\) for the full hidden part, \(B C T=p-h\), and
\[
            x=\log C/W,\qquad \widehat x=\log(X/(BT))/W .
\]
The two differ by \(O_h(1/W)\) everywhere. For the joint law of x and J, a classical prime calculation permits a coupling to the sum y and count k of the Poisson process of intensity \(du/u\) on \((1,T_0]\), with
\[
        J=k,\qquad |x-y|\le L^{-A}
\]
outside probability \(O_A(L^{-A})\) for each fixed A. This step does **not** couple the full exterior.

Here are details. Let I be the set of distinct hidden primes dividing \(p-h\). For any bounded test \(|f|\le1\) of I, retain each element of I with probability v independently and evaluate the expected f on the thinned subset. The Taylor coefficient at \(v=0\) of order j is the sum over j-subsets D of I of
\(\sum_{E\subseteq D}(-1)^{j-|E|}f(E)\). Each summand is bounded by \(2^j\). The order-r remainder at \(v=1\), after using terms through \(r-1\), is bounded by \(2^r\binom{|I|}{r}\): differentiate the multilinear interpolation along its diagonal, leaving unselected coordinates at a common parameter in \([0,1]\). For \(r=\lceil C_A\ell\rceil\), compare these terms and the r-th factorial moment to independent Bernoulli membership with probabilities \(1/(l-1)\) for the hidden primes l. As in [R57 sharp §2](../../round57/lead/sharp.md), the squarefree product of the selected primes times m gives distinct moduli \(\le m Z^r=X^{o(1)}\). Bombieri–Vinogradov with maximal reduced-class error and sufficiently high fixed precision pays the coefficient bounds, both endpoints and the interval/progression normalization. The independent remainder is at most \((2e(\sigma+O(1))/r)^r\), negligible at the required precision when \(C_A\) is sufficiently large, as is the cost of hidden squares.

Now pass to independent Poisson counts of means \(1/l\), costing \(O(1/U)\) in TV by summing \(O(1/l^2)\) per prime. The cumulative intensity on the scale \(\log l/W\) differs from \(\log y\) for \(1\le y\le T_0\) by \(O_B(L^{-B})\) uniformly at every fixed B, by prime number theorem partial summation. Use a common unit-rate Poisson process on the cumulative intensity coordinate as in [exact-count §3](../../round58/correlation/exact-count.md). The count is \(\le\ell^2\) except for an arbitrarily small inverse log-power tail, and the continuous inverse has derivative at most \(T_0\). This proves the coupling on increasing B. No assumption from the rest of exact-count is needed here.

For any complex z with \(|z|\le1\) put
\[
 H_z(u)=\sum_{k\ge0}\frac{z^k}{k!}
    \int_{\substack{y_j\ge1\\\sum_{j=1}^k y_j\le u}}
              \prod_{j=1}^k \frac{dy_j}{y_j}\qquad(u\ge0).
\]
The empty term is one. For \(0\le u\le T_0\),
\[
 \mathbb E[z^k1_{\{y\le u\}}]=\epsilon H_z(u),\qquad
 H_z=1\ (0\le u\le1),\qquad uH_z'(u)=zH_z(u-1)\ (u>1).               \tag{2}
\]
The differential equation follows by weighting the density of the sum by its value, singling out one summand, and cancelling that summand's reciprocal. Boundary values have zero continuous mass. Also \(H_1(u)\le\max(1,u)\) by dropping the sum constraint and keeping each term at most u; hence the real y density on \([1,T_0]\) is at most \(\epsilon\). This upper density bound holds also for \(y>T_0\) up to the same comparison with the unrestricted integrals. Only the atom at zero is not included.

Consequently any bounded test of \(J\bmod d\) and \(\widehat x\) piecewise constant in the latter on \([1,T_0]\) with \(O(1+s)\) endpoints, zero outside, may be evaluated on \(k\bmod d,y\) with error \(o(\epsilon)\). Indeed the boundary probability is \(O(\epsilon(1+s)/W)+O_A(L^{-A})\). In particular the proxy error must be charged against the small boundary mass, not just an unconditional Lipschitz loss.

## 2. The fourth character over a full gap

For \(z=i\) the solution satisfies
\[
 H_i(u)=\frac{e^{-i\gamma}}{\Gamma(1+i)}u^i+O(1/u)\qquad(u\ge2).     \tag{3}
\]
To see this, initially \(|H_i(u)|\le\max(1,u)\), giving \(|H_i'|\le1\) above one. For \(u>2\),
\[
       (u^{-i}H_i(u))'=i u^{-1-i}(H_i(u-1)-H_i(u)).
\]
Thus \(H_i=O(1+\log u)\). Reinserting in (2) bounds the last derivative of \(u^{-i}H_i\) by \(O((1+\log u)/u^2)\) for \(u>3\). In particular \(H_i\) is bounded; a final iteration gives \(u^{-i}H_i(u)=c+O(1/u)\). By integrating the defining series,
\[
 v\int_0^\infty e^{-vu}H_i(u)\,du
   =\exp\left(i\int_1^\infty e^{-vy}\,\frac{dy}y\right)
   =v^{-i}e^{-i\gamma}(1+o(1))\qquad(v\downarrow0).
\]
The last step follows by integration by parts or the Euler constant integral. On the other hand the asymptotic just proved gives \(c\Gamma(1+i)v^{-i}+o(1)\). This proves (3).

Thus for \(2\le u\le T_0\) the complex density in (2) for z equal to i is
\[
   \epsilon H_i'(u)
        =\epsilon\left(c_* u^{i-1}+O(u^{-2})\right),\qquad
                      c_*=\frac{e^{-i\gamma}}{\Gamma(i)} .
\]
Test only on \(2\le\widehat x\le T_0\), with
\[
 \operatorname{sgn}(\Re(c_*\widehat x^i))\Re(i^J)
       +\operatorname{sgn}(\Im(c_*\widehat x^i))\Im(i^J).
\]
Its absolute value is at most one, its mean is zero under every independent uniform residue, and its number of endpoints is \(O(1+s)\). By §1 the true mean is
\[
 \epsilon |c_*|\int_{\log 2}^s
 \big(|\cos(v+\arg c_*)|+|\sin(v+\arg c_*)|\big)\,dv+O(\epsilon)
      =\epsilon |c_*|(4s/\pi+O(1)).
\]
This proves the first inequality of (1) after dividing by two. The value follows from \(|\Gamma(i)|^2=\pi/\sinh\pi\).

## 3. A separate payment on exactly one hidden prime

This time the comparison is specifically \(M\otimes\mathrm{Unif}_d\). For any fixed \(c>1\), the event \(1\le\widehat x\le c,\ J\equiv1\bmod d\) has true probability at least
\((\log c+o(1))\epsilon\), by the exact-one term in §1. We need its **comparison** probability, not the true marginal probability of that size band.

Under M discard \(B_*>U^{C_0\ell}\) at cost \(o(\epsilon)\) by Rankin as in R56 exterior §3 (the fixed \(\theta<1\) here suffices). At any remaining \(B_*=b\), the t range is
\[
                X/(bU^c)\le t\le X/(bU).
\]
The number of ordinary N with \(T(N)=t\) is at most \(H/t+O(1)\) and zero unless t is Z-rough. Here \(H/t\gg U L^{-\beta}\to\infty\). Hence the comparison probability of this size range is bounded by
\[
 (1+o(1))\sum_{\substack{X/(bU^c)\le t\le X/(bU)\\P^-(t)>Z}}\frac1t
      =(1+o(1))\,e^{-\gamma}(c-1)\epsilon .
\]
Indeed both endpoints are \(X^{1-o(1)}\); the ordinary Bonferroni count to order \(C\ell\), with \(Z^{C\ell+3}=X^{o(1)}\), gives the product density up to \(O_A(L^{-A})\), followed by partial summation and Mertens. This upper estimate is uniform in the retained b. Multiply by \(1/d\) for the residue.

Take the union with the disjoint empty-window test \(BT\in\mathcal J,\ BT+h\) prime. Its true probability is \((1+o(1))\epsilon\); its comparison probability is \(o(\epsilon)\) by R57 sharp §§2–3. Thus
\[
      D_d\ge \epsilon\left(1+\log c-\frac{e^{-\gamma}}d(c-1)+o(1)\right).
\]
Maximizing at \(c=d e^\gamma\) proves the second line of (1).

**Optional refinement.** For any fixed \(A>1\), define \(b_j(u)\) on \(1<u<A\) by grouping the terms of the density \(H_1'(u)\) in (2) according to the index \(k\equiv j\bmod d\) of their original series. Then
\[
 \liminf_{X\to\infty}D_d/\epsilon\ \ge\
 1+\sum_{j\bmod d}\int_1^A\big(b_j(u)-e^{-\gamma}/d\big)_+\,du .
\]
Indeed for any finite union of intervals in this range the true density formula and the surrogate upper estimate just proved apply interval by interval. Approximate the positive regions by finite interval unions, independently for each residue, only then taking X large. This uses no assumption on the behavior of \(b_j\) at infinity.
