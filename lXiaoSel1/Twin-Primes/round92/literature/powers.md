# R92b · Subgroup sixth moments and a uniform gain for polynomial phases

**Paper claim conditional only on the auxiliary estimate in [R91 lead, (1)](../../round91/lead/sidon.md); no conjectural number-theory input.** This is a finite-field tool, not a lower bound for twins. Let \(p\) be odd prime, \(m=p-1\), \(\xi\) primitive, \(\Gamma=\mathbb Z/m\), \(c\in\mathbb F_p^\times\), \(e_r(t)=\exp(2\pi it/r)\). Set
\[
 T(c,f)=\sum_{u\in\Gamma}e_m(f(u))e_p(c\xi^u),\quad
 S(k,l;c)=T(c,k u^2+l u).
\]
Take any absolute \(0<\delta\le1/10\) allowed by R91 (1) (full sixth moment \(\ll p^{11/2-\delta}\)). Uniformly for every \(g\mid m,\ n=m/g\),
\[
 \boxed{\ \sum_{k\in g\Gamma,l\in\Gamma}|S(k,l;c)|^6\ll n p^{9/2-\delta/5},\qquad
 n^{-1}\sum_{k\in g\Gamma}\max_{\ell\in\Gamma,\ b\in\mathbb F_p^\times}|S(k,\ell;b)|
 \ll p^{3/4-\delta/30}.\ }                                               \tag{1}
\]
Consequently for each fixed \(d\ge3\), **all** integer polynomials of degree at most \(d\), no coprimality of the leading coefficient with \(p-1\) required,
\[
 \boxed{\ |T(c,f)|\ll_d p^{1-2^{-d}-\delta/(60\cdot 2^{d-3})}.\ }          \tag{2}
\]
The improvement in this comparison is over [Banks–Shparlinski, §2 pp.68–69, Lemma 1](https://cervantes.erdospublish.org/archive/2007/udt.2007.2.issue-2/UDT.2007.2.00005/BanShpa07.pdf#page=3) for their **complete** sum, not a claim of priority or improvement over every other bound. Their constant term convention is immaterial. [Shparlinski 2013, Thm 4 and remarks](https://projecteuclid.org/journals/rocky-mountain-journal-of-mathematics/volume-43/issue-1/On-some-exponential-sums-with-exponential-and-rational-functions/10.1216/RMJ-2013-43-1-361.pdf#page=11) on rational phases of prime period is a different regime. [Cilleruelo §2.1 Example 3, (2.5)](https://arxiv.org/pdf/1003.3576#page=4) gives the Sidon curve used here. Our step relative to R91 is retaining and cancelling the complete negative term on each primitive projection, before passing to a subgroup average. It does not assume field arithmetic in \(\Gamma\).

## 1. Extreme sizes

The second bound in (1) follows from the first by Hölder: translating \(u\) absorbs any change of nonzero multiplier \(c\) at the cost of a constant phase and a change of the unrestricted linear coefficient, never of k. If \(n\ge p^{1-\delta/2}\), the unrestricted R91 bound suffices. If \(n<p^{1/5}\), \(e_m(k u^2)\) is n-periodic for each of these k. Its normalized Fourier coefficients have absolute sum at most \(\sqrt n\) by Parseval. Pure linear complete sums are at most \(\sqrt p\) by Gauss (the trivial character gives \(-1\)). Thus \(\max_l |S|\le\sqrt{pn}\) and \(\sum_l |S|^2=m^2\), giving \(\sum_l|S|^6\le m^2p^2 n^2\le p^{4.4}\) per k. We can assume \(p^{1/5}\le n\le p^{1-\delta/2}\).

## 2. Signed primitive projections, including the factor 2

As in R91 §1, expand the moment with indices \(v_i+h_i,v_i\) on the two sides. Orthogonality of l makes \(h_3=-h_1-h_2\) in \(\Gamma\). Put \(x=v_1-v_3,\ y=v_2-v_3,\ A=\xi^{h_1},B=\xi^{h_2}\). Summing k over the subgroup imposes precisely
\[
 2(h_1x+h_2y+h_1^2+h_1h_2+h_2^2)=0\bmod n .
\]
Write \(q=q_h=n/\gcd(2h_1,2h_2,n)\). This linear map has image size q; the affine equation always has solution \((x_0,y_0)=(-h_1,-h_1-h_2)\). Thus it admits \(m^2/q\) pairs. Let \(r_h\) count those also satisfying
\[
 D=(A-1)\xi^x+(B-1)\xi^y+(AB)^{-1}-1=0.
\]
Summing \(v_3\) returns \(p1_{D=0}-1\), hence the *exact* sixth moment is
\[
 mn\sum_{h_1,h_2\in\Gamma}\left(p\,r_h-m^2/q_h\right).                 \tag{3}
\]
The all-zero h gives \(r_h=m^2\); exactly one zero gives \(r_h=m\) for each of \(3(m-1)\) increments (directly, the other two indices exchange). Together these cost \(O(p^3)\) inside the outer factor \(mn\).

Otherwise set \(\mathcal P=\{(\log_\xi t,\log_\xi(1-t)):t\ne0,1\}\); \(D=0\) parametrizes it by \(t=(A-1)\xi^x/(1-(AB)^{-1})\). The points \(P_0,P_1\) at \(t_0=B(A-1)/(AB-1),\,t_1=(A-1)/(AB-1)\) have difference \((h_2,-h_1)\); \(P-P_0=(x-x_0,y-y_0)\). Thus h injects into distinct ordered pairs, and \(r_h=r_{\mathcal L}\) counts the points of \(\mathcal P\) on the lifted primitive line through these points, with normal \((2h_1,2h_2)/(n/q)\) modulo q. For q=1 use the whole set. With \(\Delta_\mathcal L=r_\mathcal L-(m-1)/q\) we have
\[
 p r_h-m^2/q=p\Delta_{\mathcal L}-1/q,                               \tag{4}
\]
since \(p(m-1)-m^2=-1\). Dropping the negative term of (3) prematurely would lose this centering when q is small.

## 3. Sum the deviations

Each nonzero difference in \(\mathcal P-\mathcal P\) occurs once: the two ratios \(t/t', (1-t)/(1-t')\) determine distinct t and \(t'\). There are only \(O(m)\) missing differences. Squaring the character sum and completing gives \(|\sum_{\mathcal P}\psi|\ll\sqrt m\) for every nontrivial character of \(\Gamma^2\). Hence \(\max|\Delta|\ll\sqrt m\) for every primitive projection by Fourier inversion. For \(q<p^{1/10}\) the two \(h_i\) satisfy \(n\mid 2q h_i\), with at most \(2mq/n\) choices each. Their total absolute deviation for this q is \(O(m^{5/2}p^{-1/5})\).

For \(p^{1/10}\le q\le p^{1-\delta/2}\), sum over all lifted primitive lines modulo q. Primitive normals up to unit multiples have at most \(q^2/\varphi(q)\le q\tau(q)\) choices; the unit action is free by Bézout. Per normal \(\lambda\), Parseval on the q intercepts gives
\[
 \sum_{b\bmod q}|\Delta_{\lambda,b}|^2
   = q^{-1}\sum_{t=1}^{q-1}\left|\sum_{P\in\mathcal P}e_q(t\lambda\cdot P)\right|^2\ll m .
\]
Indeed even nonunit t gives a nontrivial character by primitivity. Summing directions yields \(\sum_{\mathcal L}|\Delta_{\mathcal L}|^2\ll mq p^{o(1)}\) and
\(\sum_{\mathcal L}r_\mathcal L^2\ll m^2p^{o(1)}\), by adding back the mean. A given line can receive at most \(r_\mathcal L^2\) increments by the injective ordered-pair rule, even if the two points project to the same point. Cauchy now pays
\[
 \sum_{h:q_h=q}|\Delta_{\mathcal L(h)}|
 \le\sum_\mathcal L r_\mathcal L^2|\Delta_\mathcal L|
 \ll (m/q+\sqrt m)(m^2\cdot mq)^{1/2}p^{o(1)}
 \ll p^{5/2+o(1)}(q^{-1/2}+\sqrt{q/m})
 \ll p^{5/2-\delta/4+o(1)} .
\]
Only \(p^{o(1)}\) divisors occur. Substitution into (4),(3) proves (1) after swallowing divisor factors. These counts are for a subgroup through 0; there is no claim here about arbitrary translated k-sets.

## 4. Uniform polynomial bound and limits

For \(f(u)=t u^3+b u^2+l u+a\), expand
\[
 |T(c,f)|^2=m+\sum_{h\ne0}\sum_{u\in\Gamma}
 e_m(f(u+h)-f(u))e_p(c(\xi^h-1)\xi^u).
\]
Every inner nonzero shift has a nonzero multiplier and curvature \(3th\). For \(g=\gcd(3t,m)\) the list over **all** h is uniform on \(g\Gamma\), with multiplicity g. After taking absolute values we can majorize using all h in the maximum of (1) (never putting the actual zero multiplier into that maximum). Thus \(|T|^2\ll m+mp^{3/4-\delta/30}\). For larger fixed d repeat the same identity once per degree, bounding nonzero shifts with the preceding degree estimate. This proves (2), even when the leading coefficient degenerates. It does not give a uniform improvement for all quadratic phases, all flat vectors, or the unstructured complementary integer correlation at shift 2. Completion against any additional periodic weight costs its normalized Fourier \(\ell^1\) norm since l is free, e.g. \(O(\log m)\) for an interval.

Reproduction: powers_check.py checks (3) by direct Fourier sums reduced at a splitting prime (inverting both roots separately for conjugation), (4), the cubic shift identity and exact curvature multiplicities. It checks all 51 subgroup choices for p=7,13,31,37,61,73, including nonunits; it does not test asymptotics. For p=31, splitting prime 1861, full moment residue 1438.
