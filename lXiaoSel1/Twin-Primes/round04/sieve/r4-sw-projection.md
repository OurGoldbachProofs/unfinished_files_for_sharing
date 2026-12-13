# R4: moving the small-conductor test to the long prime by projection

**Paper derivation, pending independent review.** This is a variant proved below, not the stated conclusion of Pascadi's Proposition 4.4. We invoke his **Lemma 4.2** with unrestricted bounded coefficients and specialize to the range where both modulus factors are smaller than the short prime. No distribution claim is made for a general pair of rough coefficients. The output being estimated is a progression discrepancy, **not** the simultaneous primality of two outputs.

## 1. The projected two-factor estimate

Write \(L=\log x,\ NM\asymp x,\ N,M\ge x^{c}\) for some fixed \(c>0\). Let \(a=-2\), and take a small fixed \(\varepsilon>0\). Assume \(Q,P\ge1/2\) and
\[
 Q\le Nx^{-\varepsilon},\quad P\le Nx^{-\varepsilon},\quad
 N^2P\le x^{1-15\varepsilon},\quad N^2P^5\le x^{2-40\varepsilon}. \tag{1}
\]
Let \(\alpha_n\) be arbitrary complex coefficients of modulus at most one on **primes** \(N<n\le2N\); let \(\beta_m\) be the indicator of primes on a subinterval of \((M,2M]\). For arbitrary 1-bounded odd-supported modulus coefficients \(\gamma_j,\nu_\ell\) we claim, for every fixed A,
\[
 \sum_{j\sim Q,\ell\sim P}\gamma_j\nu_\ell
 \sum_{n,m}\alpha_n\beta_m
 \left(1_{mn\equiv a\ (j\ell)}-\frac{1_{(mn,j\ell)=1}}{\varphi(j\ell)}\right)
      \ll_A x/L^A .\tag{2}
\]
Constants may also depend on the fixed parameters. Here \(j\sim Q\) means \(Q<j\le2Q\), including \(Q=1/2,j=1\). The special hypotheses give \(QP\ll Mx^{-16\varepsilon}\); this strict room makes a single smoothed progression harmless. In this range \(n>j,\ell\) and \(m>j\ell\) for the primes in (2), hence all the displayed coprimality conditions are automatic on their support.

**Why not just use [Pascadi, Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4)?** Its short sequence must satisfy Siegel–Walfisz (SW); an arbitrary row sign times the prime indicator need not. The point is to subtract *all* common low-conductor modes in the smooth second moment, not just the principal frequency as in the ordinary dispersion proof. The actual long prime pays these modes in the original bilinear statistic. For comparison the point where the usual proof uses short-variable SW is [Maynard I, arXiv version, (14.7)](https://arxiv.org/pdf/2006.06572#page=49). We prove the needed second-moment reduction directly below.

## 2. Smoothing and choice of projection

Put \(z_0=x^{1/(\log\log x)^3},\ y_0=x^{1/\log\log x}\). Factor \(\ell=dr\) uniquely, d the part composed of primes \(<z_0\), \(P^-(r)\ge z_0\). The terms \(d>y_0\) are negligible: the prime product \(nm\) has at most two such representations, so the absolute discrepancy at a modulus \(j\ell\) is \(O(xL/(j\ell))\). With \(t=1/\log z_0\) the smooth harmonic tail is
\[
 \sum_{d>y_0,\ P^+(d)<z_0}1/d
 \le y_0^{-t}\prod_{p<z_0}(1-p^{-1+t})^{-1}
 \ll \exp(-(\log\log x)^2)L^{O(1)}.
\]
The product bound uses \(p^t\le e\) and Mertens (handle the first few primes separately). Work in a dyadic cell \(d\sim D,\ r\sim R,\ DR\asymp P\) with \(D\le y_0\). The coefficient \(\eta_{d,r}\) includes all these restrictions and \(\nu_{dr}\); importantly it is independent of j. Only \(O(L^2)\) cells occur. Set \(s=jd,\ S_0=QD\), so \(S_0\ll Nx^{-\varepsilon/2},\ R\ll Nx^{-\varepsilon},\ S_0R\ll Mx^{-16\varepsilon}\). These comparisons hold with harmless absolute factors also on a fixed enlargement of j.

Define
\[
 F_{j,d}(m)=\sum_{r\sim R}\eta_{d,r}\sum_n\alpha_n 1_{mn\equiv a\ (sr)},\qquad
 U_{s,d}(\chi)=\sum_{r\sim R}\frac{\eta_{d,r}}{sr}
                  \sum_n\alpha_n\overline{\chi(a\bar n)}
\]
with the character and inverse modulo s. For \(T=L^B\) (B chosen sufficiently large), put
\[
 G_{j,d}(m)=\frac{s}{\varphi(s)}
       \sum_{\substack{\chi\bmod s\\\operatorname{cond}(\chi)\le T}}U_{s,d}(\chi)\chi(m).
\]
All j,d considered are odd. If \(s=1\) the character group has its usual single member. The principal term of G is \(\sum_r\eta_{d,r}\sum_n\alpha_n/(r\varphi(s))\), matching the desired centering with relative denominator correction \(1+O(L/z_0)\), since every prime of r is large. The absolute total correction after summation in j,d,m is \(O(xL^{O(1)}/z_0)\). Every nonprincipal character here is induced from a nonprincipal character modulo \(f\le T\), without any missing long primes since \(m>s\). By SW on the prime interval, \(\sum_m\beta_m\chi(m)\ll_C M L^{-C}\) for every fixed C, uniformly over this range (e.g. [Zorin-Kranich, Thm. 5.4](https://arxiv.org/pdf/1403.4085#page=17) and partial summation). Since there are at most \(O(T^2)\) such characters per s, \(|U|\ll N/s\), and \(s/\varphi(s)\ll L\), taking C large pays all these terms. Thus replacing the centering by G in (2) costs \(O_A(x/L^A)\). The conductor need only divide s: it is precisely the *common* modulus, not the full varying product, in the ensuing dispersion.

Take nonnegative smooth compact cutoffs \(\Psi,\Phi\) equal to one on \([1,2]\), supported on \([1/2,5/2]\). Cauchy in j,d,m reduces the result to
\[
 W=\sum_{\substack{j\ {\rm odd}\\d\sim D,\ d\ {\rm odd}}}\Psi(j/Q)
         \sum_m\Phi(m/M)|F_{j,d}(m)-G_{j,d}(m)|^2
     \ll_A \frac{MN^2}{S_0 L^A} \tag{3}
\]
for arbitrarily large A; the prefactor before taking the square root is \(O(S_0M)\). This enlargement of j loses the arbitrary coefficient \(\gamma_j\), not \(\eta_{d,r}\).

Write \(I_\Phi=\int\Phi\). Summing the cross term in m over its progression modulo sr gives
\[
 \sum_m\Phi(m/M)F_{j,d}(m)\overline{\chi(m)}
     =MI_\Phi U_{s,d}(\chi)+O_C(x^{-C}).
\]
Indeed \(\chi(m)\) is constant on that class and \(M/(sr)\gg x^{16\varepsilon}\), so Poisson and smooth decay give arbitrary power savings. Similarly the scalar product of two characters with this smooth weight is \(MI_\Phi(\varphi(s)/s)1_{\chi=\chi'}+O_C(x^{-C})\), by counting residue classes modulo s. Consequently W equals the raw smooth \(|F|^2\) sum minus
\[
 MI_\Phi\sum_{j,d}\Psi(j/Q)\frac{s}{\varphi(s)}
              \sum_{\operatorname{cond}(\chi)\le T}|U_{s,d}(\chi)|^2 \tag{4}
\]
up to a negligible error. All later sums in j,d use the same oddness and ranges.

## 3. Raw smooth square: the full family of characters

We prove that this raw sum equals (4) with **all** characters in place of the low conductors, up to the right side of (3). The details ensure that no SW assumption enters through a black-box dispersion estimate.

Write \(A_i=mn_i-a\). In the expanded square both \(sr_i\mid A_i\). Thus \(n_1\equiv n_2\bmod s\). We may discard the following tuples:
\[
 |n_1-n_2|<N/L^{C_0},\qquad (r_1,r_2)>1,\qquad (r_2,s)>1,
 \tag{5}
\]
where \(C_0\) is large in terms of A. Here are elementary bounds. At fixed \(m,n_1,n_2,s\) the possible weights in absolute value after summing the divisor choices are at most \(\tau(s)\tau(A_1)\tau(A_2)\). The sum of their squares over the base tuples \(s\asymp S_0,\ s\mid A_1,A_2\) is \(O((MN^2/S_0)L^{O(1)})\): use symmetry and AM–GM to bound by a fixed power of \(\tau(A_i)\) on one side, then count possible s dividing that side and \(O(N/S_0+1)\) choices in the other congruence. For every fixed k,
\(\sum_{m\asymp M,n\asymp N}\tau(mn-a)^k\ll_k xL^{O_k(1)}\), by grouping the products with multiplicity at most \(\tau(mn)\), Cauchy and the elementary divisor moments (\(\tau(v)^b\le\tau_{2^b}(v)\) for integral b).

For the first bad set in (5), the number of choices in the other congruence drops to \(O(N/(S_0L^{C_0})+1)\). For the second, some prime \(p\ge z_0\) has \(sp\mid A_1,A_2\), so after choosing \(p\mid A_1\) it drops to \(O(N/(S_0 z_0)+1)\). For the third, \(p^2\mid A_2\) for some \(p\ge z_0\). There are \(O(x/z_0)\) possible integer values of \(A_2\) by \(\sum_{p\ge z_0}1/p^2\ll1/z_0\); counting their factorizations \(mn_2\) and s choices costs at most \(O(x L^{O(1)}/\sqrt{z_0})\) by Cauchy and the same moments. Thus all three unweighted restricted tuple counts save enough powers of L. Cauchy against the preceding sum of squares proves the discard claim; the terms with \(+1\) are harmless since \(S_0/N\ll x^{-\varepsilon/2}\).

Outside (5) the two congruences give a single class \(m_0\bmod sr_1r_2\) exactly when \(n_1\equiv n_2\bmod s\). After Poisson in m, the zero frequency is
\[
 MI_\Phi\sum_{j,d}\Psi(j/Q)
 \sum_{r_1,r_2}\frac{\eta_{d,r_1}\overline{\eta_{d,r_2}}}{sr_1r_2}
 \sum_{n_1\equiv n_2\ (s)}
                \alpha_{n_1}\overline{\alpha_{n_2}}, \tag{6}
\]
up to acceptable error. In (6) the restrictions (5) have been restored: close pairs save \(O(L^{-C_0}+S_0/N)\), the harmonic sum over pairs \(r_1,r_2\sim R\) sharing a prime \(\ge z_0\) is \(O(1/z_0)\), and that over \(r_2\) sharing such a prime with s is \(O(L/z_0)\). Orthogonality modulo s shows (6) equals (4) with all characters, since all n are prime and larger than s.

### Nonzero frequencies and their exact parameters

This step uses [Pascadi v2, Lemma 4.2 and (4.5)](https://arxiv.org/html/2505.00653v2#S4.E5), **not** Prop. 4.4. With the notation \(e(t)=\exp(2\pi i t)\),
\[
 \frac{m_0}{sr_1r_2}\equiv
 \frac{a}{n_1sr_1r_2}
 +\frac{a(n_1-n_2)\overline{n_2r_1s}}{n_1 r_2}\pmod1. \tag{7}
\]
Indeed write \(m_0 n_1=a+k sr_1\). The second congruence is equivalent, together with integrality, to
\(k n_2 r_1\equiv a(n_1-n_2)/s\bmod n_1r_2\).
The inverses exist by (5), primality, and \(n_i>s,r_i\).

Nonzero frequencies h have weight
\(\widehat\Phi(hM/(sr_1r_2))e(hm_0/(sr_1r_2))\), following the outside factor \(M/(sr_1r_2)\). Truncate to smooth dyadic ranges \(|h|\asymp H\), \(1\ll H\le x^{o(1)}S_0 R^2/M\). More precisely one may take \(\Phi\) with derivatives \(O(C^{j+1}(j!)^2)\) (a Gevrey-2 cutoff), and retain complete dyadic pieces through \(L^6S_0R^2/M\) by the resulting \(O(e^{-c\sqrt{|t|}})\) Fourier decay. Alternatively an arbitrary fixed smooth \(\Phi\) works by choosing a slowly increasing integer \(J(x)\to\infty\) for which the constant in the integration-by-parts bound \(|\widehat\Phi(t)|\le C_{J(x)}|t|^{-J(x)}\) is \(\le x\), then taking the cutoff \(x^{100/J(x)}S_0R^2/M\). The tail is negligible by summing that bound. The first term of (7) may be omitted at an absolute cost \(O(x^{-1+o(1)})\) per frequency in the phase, as \(NM\asymp x\). Since \(S_0R^2/M\ll R\ll x^{1/2}\), even after counting frequencies the loss is negligible against (3), by the absolute estimate for (6).

Fix d. Separate the smooth transform by
\[
 \widehat\Phi(hM/(sr_1r_2))=
 \int_{\mathbb R}\frac{sr_1r_2}{S_0R^2}
 \Phi\!\left(\frac{v sr_1r_2}{S_0R^2}\right)
 e(-vhM/(S_0R^2))\,dv.
\]
Here \(v\asymp1\); partial summation in \(j,r_1,r_2\) pays bounded total cost because the remaining smooth weight is a fixed smooth function of the scaled variables. The frequency \( \omega=-vM/(S_0R^2)\) satisfies \(H|\omega|\ll x^{o(1)}\), hence the required \(T_H(\omega)\ll x^{o(1)}\). Negative h are treated by changing the signs of a and \(\omega\).

Use the lemma with its \(Q\) a dyadic j scale comparable to our Q, its \(R\) the singleton scale \(1/2\) (variable equal to 1), its \(S\) our R, and its \(d\) our d. The factors called \(s_i\) there are our \(r_i\); the lemma's coefficients are 1 on the singleton, \(\eta_{d,r}\) on the other factor and \(\alpha_n\) on n. The bounds \(B_i\) handle the two partial-summation cutoffs. For the condition on \(\mathscr N\), color every prime in \((N,2N]\) independently red or blue and take the set of pairs \((u,v)\) for which **every** prime divisor of u in that interval is red and v is a blue prime in it. All cross-coprimalities hold. For \((u,v)=(n_1r_2,n_2)\) the probability is exactly \(1/4\) since \(r_2<N\) and \(n_1,n_2\) are distinct. Average four times the restricted sums, using uniformity in the set.

The three bounds in (4.5), with \(\theta=7/32\), follow from (1) with spare powers. The first is \(N^2R\ll x^{1-15\varepsilon}\); the second is bounded using
\[
 N^{71/50}R^{93/50}=(N^2R)^{169/400}(N^2R^5)^{115/400};
\]
the third is bounded by \(N^2R^5\) up to constants since \(Q\le N\). The frequency scale is admissible since \(D\le y_0=x^{o(1)}\). Thus for each fixed d the absolute nonzero-frequency bound per smooth piece is \(O(MN^2/(dQx^\varepsilon))\) (reduce \(\varepsilon\) by a fixed factor if needed for endpoint constants). Summing d harmonically and paying dyadic losses gives (3)'s desired accuracy because \(D=x^{o(1)}\). This finishes the raw-square calculation.

## 4. High-conductor tail

Subtracting (4) leaves just the contribution of \(\operatorname{cond}(\chi)>T\) to (6), plus acceptable errors. Since \(n>s,r\),
\[
 |U_{s,d}(\chi)|\ll s^{-1}\left|\sum_n\alpha_n\chi(n)\right|.
\]
Hence it suffices to bound
\[
 \ll\frac{ML}{S_0^2}\sum_{s\asymp S_0}\tau(s)
 \sum_{\substack{\chi\bmod s\\\operatorname{cond}(\chi)>T}}
             \left|\sum_n\alpha_n\chi(n)\right|^2 .\tag{8}
\]
Here \(\tau(s)\) covers the choices of \(j,d\) and \(s/\varphi(s)\ll L\). On \(\tau(s)>L^J\) use the trivial orthogonality estimate \(O(\varphi(s)N(N/s+1))=O(N^2)\) for the inner sum and \(\sum_{s\asymp S_0}\tau(s)^2\ll S_0 L^3\). Take J sufficiently large. Otherwise pay \(L^J\) and group primitive conductors \(f\asymp F>T/2\). Each occurs for \(O(S_0/F)\) possible s, and induction changes no term since n is prime and larger than s. The [multiplicative large sieve, Drappeau Lemma 3.3](https://arxiv.org/pdf/1504.05549#page=8), gives
\[
 \sum_{F\ {\rm dyadic}}\frac{S_0}{F}(N+F^2)N
       \ll S_0 N(N/T+S_0).
\]
After (8) the cost is \(O((MN^2/S_0)L^{J+1}(1/T+S_0/N))\), adequate since \(S_0/N\ll x^{-\varepsilon/2}\). Choose B large in terms of J and the desired saving, then invoke SW in section 2 with sufficiently large C. This proves (3), and so (2).

## 5. Intended sieve interface

In each separated prime box of a semiprime row \(q h\) with \(u=\log q/\log x\in[1/3,1/2)\), take \(N\) the q scale and \(M\) the h scale, \(\alpha_n=\xi_n 1_{\mathbb P}(n)\) restricted to the q box for **any** 1-bounded row coefficient, \(\beta_m\) the h-prime box. For
\[
 d_0\le\min(1-u,(2+3u)/5),\qquad d_0>1/2
\]
uniformly in a fixed band, choose small fixed \(\delta>0,\ \varepsilon=\delta/100\), \(D_{\rm sieve}=x^{d_0-\delta}\) and take the Iwaniec two-factor split
\[
 D_1=N x^{-2\varepsilon},\qquad D_2=D_{\rm sieve}/D_1 .
\]
Then \(D_2/N\le x^{.4-1.4u-\delta+2\varepsilon+o(1)}\ll x^{-1/16}\). The other three conditions (1) follow by the same exponent check as in [R2 two-factor](../../round02/literature/pascadi-two-factor.md). Apply (2) on the dyadic factors. Imposing the odd squarefree small-prime support by the same gcd split is legitimate since it only gives separate restrictions in j and \(\ell\) and a negligible absolute tail. Thus the R2 product upper sieve on nonnegative row-selected boxes has local coefficient \(2/d_0\) **even for an arbitrary selected subset of q**, while maintaining the true prime h. No extrapolation to arbitrary weights in both coordinates or to all levels \(d_0>1/2\) is intended.
