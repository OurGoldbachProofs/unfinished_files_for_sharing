# R52 · Paying a moving small factor in the possible exceptional character

**Status.** Paper argument for a modified transfer, not an application of a published theorem with varying constants. We use the [Hughes v1 proof](https://arxiv.org/html/2612.15815v1), and cite equations there by their original numbers. There is one separate analytic input, the growing-parameter **off-major** comparison specified in §1. The claim here does not require a Siegel–Walfisz theorem with a moving log-power exponent and does not rule out an exceptional zero.

The point is to keep the restriction on the complementary variable **twice in the quadratic form**, as well as in the outer Cauchy factor. This will pay for summing over all admissible small factors u at the end. Dropping those restrictions and multiplying an ineffective fixed-power estimate by the number of u would not suffice.

## 1. Transfer to be proved and its off-major interface

Set \(L=\log x,\ \ell=\log L,\ H\to\infty,\ H=o(\ell)\), and use
\[
  F=M_0H,\quad \mathfrak f=L^F,\quad Z_s=\exp(L^{.98}),\
  U_s=x^{1/5},\quad E=x^{.01},\quad
  A_0=4000H,\quad E_*=3000H,\quad w=L^{B_0H}.
\]
Here H is a precision parameter, not an interval length. As in [R50 §§2–3](../../round50/lead/ordinary.md), take \(B_0=7000+10|C_2|\) for the fixed Type I divisor exponent there and \(M_0>10^{12}(1+B_0+1/c_z)\) for the constant \(c_z=c(1/6,2)\) of Hughes Lemma 33. Allow \(\nu=\pm2\). For each odd \(u\le L^H\), take any one permitted family \(\mathcal A_u\) of products of one prime per disjoint slot as in [R51, §§2–3](../../round51/lead/wide.md), now with \(k\le2\ell,\ U_{\log}:=\sum_i w(i)\le L^{.6}/3,\ 0<V_i\le1,\ P_0=\prod_i V_i^{-1}\le L^{200}\), and all primes \(>\mathfrak f\). The families may vary with u, using zero masks on missing rows. Then, for any fixed \(D>0\), the target is
\[
 \sum_{\substack{u\le L^H\\u\ {\rm odd}}}
 \left|\sum_{\substack{a\in\mathcal A_u,\ n\ge1,\ u\mid n\\ x<an-\nu\le2x}}
  \xi_u(a)\gamma_u(n)(\Lambda-\Lambda_w)(an-\nu)\right|
                        \ll_D xL^{-D},                              \tag{1}
\]
with arbitrary independent 1-bounded masks and \(\Lambda_w(v)=1_{P^-(v)>w}\prod_{p\le w}(1-1/p)^{-1}\). The estimate is uniform for such choices. In particular (1) can be used with a maximum over profiles and good colorings **inside** the sum over u; a fixed log-power cost of summing over profiles or removing colors is harmless.

The needed off-major input on the product families is the following. Use the smooth active scale \(a\asymp Y\) of Hughes §8 and dyadic \(m\sim M,\ k'\sim N,\ X=MN\asymp x,\ M,N\ge x^{1/6}\). To avoid collision with the slot count, write \(j\) for the second long variable \(k'\). Let \(\alpha_m,\beta_j\) be the rough coefficients of R50 ordinary §3, with common Perron twist \(v,\ |v|\le x\):
\[
 \alpha_m=1_{m>U_s}\mu(m)R_{Z_s}(m)m^{iv},\qquad
 \beta_j=1_{j>U_s}R_{Z_s}(j)c_{U_s}(j)j^{iv},\qquad
 0\le c_{U_s}(j)=\sum_{\substack{d\mid j\\d>U_s}}\Lambda(d)\le\log j .
\]
Here \(R_{Z_s}=1_{P^->Z_s}\). With \(\xi=\xi_u\), write
\[
  F_\chi(n)=P_0\sum_{a,m,j:\,an=mj+\nu}
     \xi(a)\psi_0(a/Y)\alpha_m\beta_j\chi(mj)
\]
for the active sum on that dyad, where \(\chi\bmod u\). Require the difference between \(\sum_n F_\chi(n)\overline{F_{\chi'}(n)}\) and its major term, as at Hughes (8.1), (8.12)–(8.13), to be
\[
                              \ll XY L^{-2200H}.                    \tag{2}
\]
The sum includes **all n**. This is just the off-major estimate with bounded character twists on the four long coefficients. For the mixed term, the endpoint attached to \((P,G)\) with \(P=(D_s b m,s)^t\) uses \(\alpha_m\chi(m)\overline{\beta_s\chi'(s)}\), and the other endpoint with \((D_s a r,j)^t\) uses \(\alpha_r\chi'(r)\overline{\beta_j\chi(j)}\), as in (8.3). Here \(D_s\) is the shared product; the short coefficient is on the edge as in [R49 §2](../../round49/repository/tensor-rows.md). This uses only the two endpoint norm bounds in (8.4), (8.11), which do not require the two functions to coincide. Equivalently one can polarize the off-major form after allowing a sum of two product endpoints. Character twists do not change the roughness or primitivity tests. The input (2) is **before** using Hughes Lemma 30; the analysis below supplies the missing major estimate.

The Type I terms can be taken directly with error \(O(xL^{-900H})\) for each u, because no constant depending arbitrarily on H is needed there. In detail, for the unnormalized shifted test the mass, progression count (3.1), and fixed divisor bounds use \(\sum 1/a\le1,\ \#\mathcal A_u\le\exp(2U_{\log})=x^{o(1)}\). The proof of Hughes Lemmas 21–22 uses the ordinary large sieve, \(O(L)\) dyadic factors and fixed divisor moments, all with absolute constants for these masks. In Lemma 23, (3.2) and the rough Vaughan argument (Hughes §3, extraction lines 528–538, 567–605), the exponentially small errors are at most \(L^{O(1)}\exp(-c L^{.02})\), before factors \(L^{O(H)}\), since \(w< Z_s\) and the cutoff \(E\) is unchanged. With \(R_0=L^{(3000+3|C_2|)H}\) the two costs in R50 ordinary §2 are \(O(xL^{C_2+1}R_0^{-1/3})\) and \(O(xR_0L^3(1/w+1/Z_s))\). This proves the asserted Type I error even for moving H. The discarded small-prime powers have size \(x^{o(1)}\) with all divisor factors. The only remaining term is the displayed Type II family, with \(O(L^2)\) dyadic blocks, \(O(L)\) active scales, and a Perron integral costing \(O(L)\) and endpoint errors \(x^{o(1)}\) as in [R47 §3](../../round47/correlation/thin-transfer.md).

## 2. A uniform Möbius estimate except at one primitive character

The following statement will be used uniformly over all u at the same x. Put
\[
       Q_*=\exp(\ell^3),\qquad T_*=\exp(2\ell^3),\qquad
       \delta=L^{-4/5}.
\]
There is at most one exceptional primitive real character \(\chi_*\) of conductor \(f\le Q_*\). When present, \(f>L^B\) eventually for every fixed B. For every character \(\eta\) of modulus \(\le Q_*\), every \(|t|\le x^3\), and every subinterval \(\mathcal I\subset[D_1,2D_1]\), \(x^{1/6}\le D_1\le2x\),
\[
     \left|\sum_{m\in\mathcal I}\mu(m)R_{Z_s}(m)\eta(m)m^{it}\right|
                 \ll D_1\exp(-\ell^3/3),                            \tag{3}
\]
unless \(\eta\) is induced by \(\chi_*\) **and** \(|t|\le T_*\).

Here are details of the dependence. Use [Khale, Theorem 1.1](https://arxiv.org/pdf/2210.06457#page=1) at heights \(10\le|\Im s|\le x^4\), and the [Landau–Page theorem, Ford–Green–Konyagin–Maynard–Tao, Lemma 7.1](https://arxiv.org/pdf/1412.5029#page=32) at smaller heights for primitive conductors \(\le Q_*\). Since \(\ell^3+L^{2/3}\ell^{1/3}=o(1/\delta)\), the strip \(\Re s\ge1-2\delta\) has no zeros in that height range except possibly a real zero of a single real primitive character and its lifts. The principal case uses the zeta function (or the principal character modulo 3 at high heights). Call a character exceptional only if it has a zero in this strip. The conductor assertion is the ineffective Siegel bound. For clarity it follows already from the classical estimate used in [Hughes, proof of Lemma 29](https://arxiv.org/html/2612.15815v1#S8), extraction line 790: \(\sum_{n\le y}\mu(n)\chi_*(n)\ll_B\sqrt f\,y(\log(2y))^{-B}\). Split the partial summation formula for \(1/L(1,\chi_*)\) at \(y=\exp(f^\epsilon)\); the trivial bound below and any fixed \(B>1+1/\epsilon\) above give \(1/L(1,\chi_*)\ll_\epsilon f^\epsilon\). On the real segment \([1-2\delta,1]\) the derivative is \(O((1+\log f)^2)\) by splitting at f and using periodicity, since \(\delta\log f=o(1)\). A zero there implies \(2\delta\gg_\epsilon f^{-\epsilon}/(1+\log f)^2\), giving the required assertion by taking \(\epsilon\) sufficiently small.

In the nonexceptional case \(1/L(s,\eta)\ll L^{O(1)}\) for \(\Re s\ge1-\delta/4,\ |\Im s|\le 2x^3\); the same holds for the exceptional family at heights \(>11\). To justify the absolute exponent, use the disc of radius \(\delta\) centered at \(1+\delta/4+i\Im s\). On it \(|L(s,\eta)|\ll L^2\) at high heights by the Hurwitz estimate in Hughes Lemma 29 (lines 793–797), since \(Q_*^\delta\) and \((x^4)^{4.45\delta^{3/2}}\) are bounded. For nonprincipal characters at bounded heights use the trivial partial sum up to their modulus and the period bound beyond it. The log at the center is \(O(\ell)\) by the Euler product. Borel–Carathéodory gives the asserted bound on the half disc; to its right the Euler product suffices. At bounded height for a principal character, the reciprocal zeta function is bounded near the pole and on the remaining compact strip for large x; the omitted Euler factors cost \(O((1+\log Q_*)^2)\) by Mertens and \(\delta\log Q_*=o(1)\).

For \(x^{1/12}/2\le y\le4x\), Perron for the unroughened Möbius sum, at height \(\exp(\ell^3)\) and line \(1+1/\log y\), has error \(O(yL\exp(-\ell^3)+1)\). Shift the line to \(1-\delta/4\) as in Hughes Lemma 29; with an exceptional twist but \(|t|>T_*\) the integration always stays above height 11 in modulus. The bound is
\(O(yL^{O(1)}(\exp(-\ell^3)+\exp(-cL^{1/5})))\).
To restore roughness use \(\mu R_{Z_s}=\mu*1_{\{P^+\le Z_s\}}\) as in Hughes Lemma 30. The sum of the small smooth reciprocals is \(O(L)\); their tail above \(\sqrt{D_1}\) is \(O(L\exp(-cL^{.02}))\) by Rankin at \(1/\log Z_s\). This proves (3). All uses of an arbitrary fixed power in the conductor lower bound are **after** the exceptional family has been isolated, not a uniform Siegel–Walfisz assertion at the moving height.

## 3. Two copies of the same congruence

For a given u, write \(T_{u,Y}\) for the Type II pairing at one dyadic choice, twist and active scale, before applying Cauchy. The short products are coprime to u, and u is odd. The number of candidate complementary inputs n divisible by u is \(O(x/(uY))\). On \(an=mj+\nu\), the restriction \(u\mid n\) is **equivalent** to \(mj\equiv-\nu\bmod u\), regardless of a. Hence
\[
 \begin{split}
 |T_{u,Y}|^2&\ll\frac{x}{uY}P_0^{-2}\mathcal Q_u,\\
 \mathcal Q_u&=\sum_n\left|\frac1{\varphi(u)}
                    \sum_{\chi\bmod u}\overline{\chi(-\nu)}F_\chi(n)\right|^2 .
 \end{split}                                                        \tag{4}
\]
In particular the two characters \(\chi,\chi'\) after expansion range independently. We do not relax the exact character average into an average of squares. By (2) the error from discarding the off-major part is \(O(XY L^{-2200H})\) in \(\mathcal Q_u\). Thus its contribution to (4) is already small enough to sum in u.

Use major coordinates \(\theta=h/q+\lambda/Y,\ (h,q)=1,\ q\ll L^{A_0},\ |\lambda|\ll L^{A_0}\). The actual arc subsets may depend on the numerator. All four long variables are rough above q, all short primes also exceed q, and \(u q<Q_*\). Write \(\mathrm e(t)=\exp(2\pi i t)\). On this support the rational factor is the product of
\[
 \mathrm e(h b m j/q)\,\mathrm e(h\nu b/q)
 \quad\text{and}\quad
 \overline{\mathrm e(h a r s/q)\,\mathrm e(h\nu a/q)},
\]
where \(a,b\) are the two short products. Unlike the six-character majorization of Hughes, expand only
\[
         \mathrm e(h b m j/q)=\sum_{\psi\bmod q}
              \frac{\tau_q(\bar\psi)}{\varphi(q)}
                 \psi(h)\psi(b)\psi(m)\psi(j)
\]
and use its conjugate analogue with \(\psi'\) on the other side. Here \(|\tau_q(\bar\psi)|\le\sqrt q\) by the ordinary primitive Gauss formula and induction (for conductor g the sum at frequency 1 is zero or has modulus \(\sqrt g\)); q=1 is included. **Keep** the two rational factors involving \(\nu\) in the short sums.

In (8.13) write \(s'\) for the second Fourier variable, \(t\) for the first, and \(F_\lambda(t/X,s')\) for the kernel. The first short polynomial is
\[
 B_{h,\psi,\lambda}(t)=\frac{P_0}{Y}
    \sum_b\bar\xi(b)\psi_0(b/Y)\psi(b)
                  \mathrm e(h\nu b/q+\lambda\nu b/Y)b^{it}.
\]
The other uses a, conjugate short weights and characters, negative phases and frequency \(s'-t\). In both, the coefficients \(\psi(h)\) or \(\bar\psi'(h)\) of modulus one are external. Let
\[
 M_\eta(t)=M^{-1}\sum_m\alpha_m\eta(m)m^{it},\quad
 N_\eta(t)=N^{-1}\sum_j\beta_j\eta(j)j^{it},\qquad
 \eta=\chi\psi\bmod [u,q].
\]
On the second side we use the coefficients \(\bar\alpha_r,\bar\beta_s\) with twist \(\overline{\chi'\psi'}\). After division by \(XY\), each term is an integral over its \(\lambda\)-range and \(dt\,ds'\) of the kernel, the two short polynomials, the respective long pairs, and a unit phase, exactly as at (8.13). This expansion is on **all** \(a,b\), including any overlaps, as in the original major term. No extra CRT dependence on the numerator was included in the masks.

## 4. Discarding terms far from the possible exceptional frequency

First restrict to
\[
                   |s'|\le L^{2A_0},\qquad |t|\le X L^{2A_0}.
\]
The kernel bound of (8.13) is
\[
 |F_\lambda(t/X,s')|\ll_n
     (1+|t|/(XL^{A_0}))^{-n}(1+|s'|/L^{A_0})^{-n}
\]
for each fixed n. In particular **one fixed** \(n=100\) suffices. Indeed on any interval of t of length \(T\ge1\), (8.14) by the mean value theorem gives
\(\int |M_\eta N_\eta|^2\ll L^7(1+T/X)\), likewise on the second side, and the short suprema are \(O(1)\) by harmonic normalization. On the one or two discarded tails the decay contributes at least \(L^{-98A_0}\) beyond the two \(O(L^{A_0})\) scale costs in \(s'\) and t, by dyadic summation. The price for the q, h, two \(\psi\)'s and \(\lambda\) is \(O(L^{5A_0})\) even using the trivial individual Gauss coefficient bound 1. The u-characters are averaged with total absolute mass one. The discarded cost fits \(O(L^{-2200H})\) on the divided scale.

Call a first factor resonant when \(\eta\) induces the character \(\chi_*\) of §2 and \(|t+v|\le T_*\); call a second factor resonant when \(\chi'\psi'\) induces \(\chi_*\) and \(|s'-t-v|\le T_*\). The possible character is real. Off the first resonance we have
\[
 \int_{\substack{|t|\le 2XL^{2A_0}\\\text{not resonant}}}
 |B_{h,\psi,\lambda}(t)M_\eta(t)N_\eta(t)|^2\,dt
                              \ll L^{-2\cdot10^6H}.                \tag{5}
\]
The second factor satisfies the same inequality in its own frequency. For completeness, use the proof of [Hughes Lemma 34 and (8.15)](https://arxiv.org/html/2612.15815v1#S8) with \(A_s=3\cdot10^6H\), band minimum \(L^F\), and height \(4X L^{2A_0}\). Freeze all slots but the first, using Minkowski as in [R49 §2](../../round49/repository/tensor-rows.md). Extracting the first prime by Mellin inversion costs \(O(L^{2A_0+1+200})\) in norm: the extra rational phase at \(h\nu b/q\) simply joins the arbitrary unit coefficient once the other primes are frozen. For the polynomial on a dyadic prime scale P, the high power in Lemma 34 is
\[
  j_0=\left\lfloor\frac{\log( 8 X L^{2A_0})}{\log(2P)}\right\rfloor
             \le (1+o(1))L/(F\ell).
\]
The logarithm of the exceptional interval count is at most
\((2A_s+2)L/F+o(L)\), by the same mean-value proof: the added terms are \(O(j_0+\log(2P)+\ell)\) with \(\log(2P)\le L^{.6}\); the height perturbation is only \(O(H\ell)\) on the log scale. By the choice of \(M_0\) this is \(<c_z L/3\). Hence the proof using Lemma 33 for the long beta polynomial yields a sum of squared unit-interval suprema \(O(L^{2C+1})\) with \(C=2\), using only the fixed long coefficients' absolute bound. It is uniform in the characters (one absorbs them into the coefficients), extraction shifts and remaining frozen slots. The small polynomial values give \(O(L^{-2A_s+7+2A_0})\) by (8.14), the rest \(O(L^{2C+1}\exp(-2\ell^3/3))\) by (3). This proves (5) after the extraction cost; no exceptional interval union over the other slots is needed.

If either factor is nonresonant, apply Cauchy in t at fixed \(s'\), using (5) for that factor and the unrestricted (8.14) with \(T\ll XL^{2A_0}\) for the other. Integrating \(s'\), summing over the arcs and the characters with the same crude budget as above, gives \(O(L^{-2200H})\) on the divided scale. Thus only the double resonance needs a different estimate.

## 5. Paying the double resonance through the numerator

This part is absent if there is no exceptional character. On its support \(|t/X|\ll1\) since \(|v|\le x,\ X\asymp x\) and \(T_*=x^{o(1)}\). We have the stronger uniform bound
\[
       |F_\lambda(t/X,s')|\ll (1+|\lambda|+|s'|)^{-4}.              \tag{6}
\]
Indeed the kernel before Fourier transformation in (8.13) has fixed compact support in \(z,\zeta\), and its only \(\lambda\)-oscillation is
\(\mathrm e(\lambda X e^z(e^{\zeta/X}-1))\). Change \(\zeta\) to \(v'=X e^z(e^{\zeta/X}-1)\); the derivative and inverse derivative are bounded and all fixed-order derivatives of the inverse are uniformly bounded there. The factor \(\exp(-it\zeta/X)\) now joins the smooth amplitude with bounded derivatives. Fourier decay in \((v',z)\) proves (6). In particular the \(\lambda,s'\) integral costs only a constant here.

For each denominator q the number of pairs \((\chi\bmod u,\psi\bmod q)\) inducing the one character is at most \(\varphi((u,q))\), and there are none unless \(f\mid[u,q]\). Indeed ratios of two representations are inverse characters lifted to \([u,q]\) from both moduli and thus factor through \((u,q)\) by CRT. This applies separately on both sides. For each fixed choice and fixed \(\lambda,t\), additive Parseval on the numerator gives
\[
     \sum_{h\bmod q}^{*}|B_{h,\psi,\lambda}(t)|^2
       \ll \frac{qP_0^2}{Y^2}
                   \#\{b,b'\asymp Y:q\mid\nu(b-b')\}
       \ll P_0^2.                                                   \tag{7}
\]
Here the h-sum can be enlarged to all residues for the squares, \(q\ll L^{A_0}\ll Y\), and \(|\nu|=2\). The opposite short factor satisfies the same estimate. The long polynomials are independent of h once the characters are fixed. Thus Cauchy over the available numerators at each \(\lambda\) gives \(O(P_0^2)\) for the sum of absolute products of the short factors. Cauchy over \(|t|\ll X\) using (8.14) costs \(O(L^7)\) for the long pairs uniformly in \(s'\); one can drop the resonance indicators **after** invoking (6). This leaves only the convergent integral in (6).

Combining the character counts, both Gauss coefficients and the **two** normalizers of the congruences in (4), the resonant contribution to \(\mathcal Q_u/(XY)\) is at most
\[
 \begin{split}
 &\ll \frac{L^7 P_0^2}{\varphi(u)^2}
           \sum_{\substack{q\ll L^{A_0}\\ f\mid[u,q]}}
                       \frac{q (u,q)^2}{\varphi(q)^2}\\
 &\ll L^{C_3}\frac{\tau(u)}u\frac{(u,f)}f                           \tag{8}
 \end{split}
\]
with an **absolute** fixed \(C_3\). For the last step, \(r/\varphi(r)\ll1+\log\log(3r)\) and \(\log(L^{A_0})\ll\ell^2\) cost only fixed powers of L. For \(g=(u,q)\), write \(q=g v'\); then \(f\mid u v'\) forces \(f/(u,f)\mid v'\). Consequently the sum of \(g^2/q=g/v'\) at this g is \(\ll (1+\ell^2)g(u,f)/f\), and \(\sum_{g\mid u}g\le u\tau(u)\). This handles common prime powers without any squarefree assumption on u.

By (4) and (8), with the second term omitted in the absence of an exceptional character,
\[
 |T_{u,Y}|\ll xL^{-1100H}
              +xL^{C_3}\frac{\sqrt{\tau(u)}}u
                             \sqrt{\frac{(u,f)}f}.
\]
There is a **single** f for the entire sum at this x. Thus the second term after summing u has cost
\[
 \begin{split}
 \sum_{u\le L^H}\frac{\sqrt{\tau(u)}}u\sqrt{\frac{(u,f)}f}
   &\le \frac1{\sqrt f}\sum_{d\mid f}\frac{\tau(d)}{\sqrt d}
                       \sum_{v'\le L^H}\frac{\tau(v')}{v'}\\
   &\ll \ell^4 f^{-1/2+o(1)} .
 \end{split}
\]
This beats every fixed inverse power of L by §2, ineffectively. The first term summed over u and the Type I errors still beat every fixed log power since \(H\to\infty\). The remaining dyadic and Perron costs are fixed log powers. This proves (1) under (2).

## 6. Scope of the moving precision

The result is an aggregate over u at a **fixed height**, and sacrifices the saving of order \(L^{-cH}\) on the possible exceptional contribution. It does not yield such a saving for all u individually. Ordinary-model Bonferroni products now have moduli \(\le w^{100\ell+3}=\exp(O(\ell^3))\), still \(x^{o(1)}\). In a prime-row application at prime scale \(x^{1-o(1)}\), ordinary Bombieri–Vinogradov to an arbitrarily large **fixed** log saving suffices **after** accounting for u by (1), since the model itself can be evaluated separately for every original row. Its unsigned reciprocal sum is \(O(\log\ell)\) at the prime-event level. One must use a grid with a fixed log-power number of endpoints for a fixed target accuracy and interval length, not the grid \(L^{200H}\) from R50 with a moving H. With a finite collection of cutoffs, this ordering applies at each cutoff and then by a finite union. No conclusion about a specified multiplier, in particular 1, is implied.


**Scope clarification for §1.** The general size bounds in the transfer are conditional on (2). The separate proof [mixed-offmajor §§1–3](../lead/mixed-offmajor.md) supplies (2) for **only**
\(H\le10^{-12}\ell,\ .2\ell\le k\le\ell,\ \sum m_j^2\le6\ell,\ W_*=\sum_iw(i)\le10^{-7}\sqrt{HL\ell}\)
and the slots specified there. In particular the weaker cut \(U_{\log}\le L^{.6}/3\) alone does not justify (2). See [moving-cover](moving-cover.md) for the ordinary multiplier application that meets these bounds.
