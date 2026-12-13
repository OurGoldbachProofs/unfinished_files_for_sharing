# R56 · Subtraction of the exceptional direction before the final Cauchy inequality

**Status and dependency.** This is a project paper argument, not an invocation of the printed statement with moving exponents; in particular it depends on [R52 mixed-offmajor](../../round52/lead/mixed-offmajor.md) and the admissible extension in [R55 §2](../../round55/correlation/multiplier-moduli.md). Below, **ER** denotes [R52 exceptional-rows](../../round52/correlation/exceptional-rows.md); references to Hughes are to [v1](https://arxiv.org/html/2612.15815v1). The issue is that the Page direction cannot simply be discarded with a moving logarithmic gain. We compare the surviving major-arc energy with a **full local Gram matrix**, and verify its mixed moment with the real convolution separately.

## 1. A uniform transfer and the scales of its exceptions

Use ER §1 at \(Z\le x\le8Z,\ L=\log x,\ \ell=\log L,\ L_0=\log Z,\ \ell_0=\log L_0\), with \(H\to\infty,\ H=o(\ell)\). Keep \(A_0=4000H,\ F=M_0H,\ w=L^{B_0H},\ Z_s=\exp(L^{.98}),\ U_s=x^{1/5}\) and all bounds on the permitted active families \(\mathcal A\), including \(P_0=\prod_i V_i^{-1}\le L^{200}\). Use only profiles and parameters for which the off-major estimate ER (2) was supplied in mixed-offmajor or R55 §2. Choose
\[
 \delta=L_0^{-4/5},\qquad \mathcal E=\exp(\ell_0^3).
\]
If there is a primitive real nonprincipal character of conductor \(f\le\exp(\ell_0^6)\) with zero \(\beta\ge1-2\delta\), denote it by \(\chi_*\). It and its zero are unique if present. When absent take \(f=1\) and set all terms with \(\chi_*\) to zero. Put
\[
 \mathcal P=\{p:p\le w\text{ or }p\mid f\},\quad
 c=\prod_{p\in\mathcal P}(1-1/p)^{-1},\quad
 \Lambda_{\mathcal P}(r)=c\,1_{p\nmid r\ (\forall p\in\mathcal P)},\quad
 g(r)=\chi_*(r)\Lambda_{\mathcal P}(r).
\]
In particular \(c\ll L\) and \(\mathcal P\subset[2,Z_s]\) for large x. We claim, for independent arbitrary 1-bounded masks \(\xi(a),\gamma(n)\) and \(\nu=\pm2\),
\[
 \left|\sum_{\substack{a\in\mathcal A,\ n\ge1\\ x<r=an-\nu\le2x}}
 \xi(a)\gamma(n)
 \{\Lambda(r)-\Lambda_{\mathcal P}(r)+g(r)r^{\beta-1}\}\right|
                  \ll x L^{-500H}.                                 \tag{1}
\]
It is important that there is no u in the major-arc calculation: constraints such as \(u\mid n\) may be placed on \(\gamma\) *after* (1) is proved. We will use the saving in (1) to sum over u, rather than applying an ineffective fixed-exponent bound to each u.

The extra primes \(p\mid f,\ p>w\), as well as products a sharing a prime with f, are harmless in the **untwisted** main term. The latter products have total reciprocal sum \(\ll k\omega(f)L^{-F}\) by the product structure and \(\prod_{i\ne j}V_i\le1\). They can be discarded in (1), since the functions are \(O(L)\) and \(a=x^{o(1)}\). Also \(\Lambda_w\) may be changed to \(\Lambda_{\mathcal P}\) in (1): its normalizer changes relatively by \(O(\omega(f)/w)\), and each new divisibility condition has at most \(O(x/(ap)+1)\) hits for each remaining a. These costs fit (1). We now assume \((a,f)=1\).

### Character estimates used below

The proof of ER §2 applies with the same shape of error \(\ll M\mathcal E^{-1/3}\) for the rough Möbius polynomial on any interval at length scale \(M\ge x^{1/6}\), modulus \(\le\exp(\ell_0^6)\), and frequency \(|t|\le x^3\), unless the character induces the direction \(\chi_*\) (i.e. has primitive ancestor \(\chi_*\)) and \(|t|\le\mathcal E^2\). Indeed here \(\ell_0^6=o(L^{.8})\); the Perron height is still \(\mathcal E\). The facts about the strip used there follow from [Khale, Theorem 1.1](https://arxiv.org/pdf/2210.06457#page=1) and [Ford–Green–Konyagin–Maynard–Tao, Lemma 7.1](https://arxiv.org/pdf/1412.5029#page=32). To check simplicity and uniqueness even within one real primitive L-function, for \(\sigma>1\) near 1 logarithmically differentiate its completed Hadamard product and take real parts:
\[
 \sum_\rho\Re\frac1{\sigma-\rho}
 =\tfrac12\log(f/\pi)+\tfrac12(\Gamma'/\Gamma)((\sigma+a_\chi)/2)
     +L'(\sigma,\chi)/L(\sigma,\chi)
 \le \tfrac12\log f+\frac1{\sigma-1}+O(1).
\]
Here \(a_\chi\in\{0,1\}\) is its parity; the real constant after writing the symmetric zero sum is zero by the functional equation (pair about \(1/2\), removing a central zero if necessary), and the last inequality uses the absolute Euler series. At \(\sigma=1+10\delta\) two such zeros with multiplicity would contribute \(\ge1/(6\delta)\), impossible.

If \(\chi_*\) is present, the wider modulus range \(\le\exp(\ell_0^{11})\) still has no other primitive exceptional character by the same Page argument. On this larger range nonexceptional rough Möbius sums have the stronger error \(O(M\exp(-\ell_0^{10}))\), by ER §2 at Perron height \(\exp(2\ell_0^{10})\); the logarithm of the new modulus bound is still negligible compared with \(L^{.8}\). In particular the smooth tail \(\exp(-c_1 L^{.02})\) remains more than sufficient. We also need the following prime estimate for any character \(\vartheta\) of a modulus \(\le\exp(\ell_0^6)\), or \(\le\exp(\ell_0^{11})\) **if the chosen exception exists**:
\[
 \sum_{t\in I}\Lambda(t)\vartheta(t)
   = 1_{\vartheta\ {\rm principal}}|I|
       -1_{\vartheta\ {\rm lifts}\ \chi_*}\int_I t^{\beta-1}\,dt
       +O(Y_1\exp(-\ell_0^{10})),\qquad I\subset[Y_1,2Y_1],\
                      x^{1/6}\le Y_1\le4x.                          \tag{2}
\]
For clarity, Perron on \(-L'/L\) at the latter height has endpoint error \(O(Y_1 L^2\exp(-2\ell_0^{10})+L)\). Subtract its simple fractions \(1/(s-1)\) or \(-1/(s-\beta)\) as appropriate before shifting to \(1-\delta/8\); their full integrals are \(y-1\) and \(-(y^\beta-1)/\beta\) at endpoint y. For the remainder the bound \(L^{O(1)}\) suffices. This follows by Cauchy on the log in the zero-free discs of ER §2. At bounded height first divide the exceptional L-function by \(s-\beta\), or multiply the principal one by \(s-1\); the modified function has polynomial-in-L upper bound on those discs by the maximum principle or the derivative bound on a slightly larger disc. The central log remains \(O(\ell)\) by the Euler product and the distance \(\gg\delta\) on the right. The omitted Euler factors for lifts cost at most polynomial-in-L, also for the logarithmic derivative. This proves (2) by the same contour estimates. No absence of a real zero is assumed.

## 2. A local template for a long dyad

For \(\alpha_m,\beta_j\) of ER §1 use the **untwisted** pair \(v=0\) on \(m\sim M,\ j\sim N,\ MN=X\asymp x\); both lengths are \(\ge x^{1/6}\). Put
\[
 T(r)=\sum_{mj=r}\alpha_m\beta_j,\qquad T_*(r)=T(r)\chi_*(r).
\]
These coefficients are supported on \(Z_s\)-rough numbers and \(|T(r)|\le 2L\tau(r)\). Let \(\Phi\) be a nonnegative smooth function of integral one supported on \([-1,1]\), and let \(K(y)=\mathcal E^{100}\Phi(\mathcal E^{100}y)\). Define
\[
     \rho(v)=\frac1v\sum_r T_*(r)K(\log(v/r)),\qquad
     B(r)=g(r)\rho(r).
\]
All profiles are zero in the absence of the exceptional direction. Their supports are in \([X/2,8X]\), and
\[
        |(v\partial_v)^j\rho(v)|\ll_j L^2\mathcal E^{100j}.         \tag{3}
\]
Indeed the divisor sum on an interval of length \(O(X/\mathcal E^{100})\) at scale X is \(O(X L/\mathcal E^{100}+\sqrt X)\), by retaining a divisor at most \(\sqrt{8X}\).

For real t use \(D(t)=X^{-1}\sum_r T_*(r)r^{it}\) and \(D_\rho(t)=X^{-1}\int\rho(v)v^{it}dv\). Then
\[
 D_\rho(t)=D(t)\int K(y)e^{ity}dy,\qquad
  \|D-D_\rho\|_{L^2(|t|\le \mathcal E^{200})}
      +\|D_\rho\|_{L^2(|t|>\mathcal E^{200})}\ll\mathcal E^{-1/4}.   \tag{4}
\]
For \(|t|\le\mathcal E^2\) use the factor \(1+O(\mathcal E^{-98})\) and Hughes (8.14). From \(\mathcal E^2\) up to \(\mathcal E^{200}\) the first long polynomial of D has sup norm \(\ll\mathcal E^{-1/3}\) by §1. The second has squared integral \(O(L^2)\) on this entire interval by the Dirichlet polynomial mean-value theorem, since \(N\gg\mathcal E^{200}\). Beyond that range use \(|D|\ll L^2\) and the arbitrary fixed-order decay of the transform of K. The same argument shows \(\|D_\rho\|_{2}\ll L^4\).

One useful consequence, uniform in \(\lambda\asymp1,\ |\mu|\ll1\), is
\[
 \sum_r T_*(r)\overline{\rho(\lambda r+\mu)}
 =\int\rho(v)\overline{\rho(\lambda v+\mu)}\,dv
                          + O(X\mathcal E^{-1/5}).                   \tag{5}
\]
Apply Fourier inversion in \(\log v\) to the conjugated test after multiplying by a smooth cutoff of \(v/X\) equal to one on \([1/2,8]\). Its transform has \(L^2\) norm \(O(L^2)\) by (3); above \(\mathcal E^{200}\) its \(L^1\) tail is \(O(\mathcal E^{-10})\) by four integrations by parts. This proves (5) without estimating the translated test pointwise at the smoothing scale.

## 3. From the restricted arcs to a complete Gram matrix

Write \(c_a=\xi(a)\psi_0(a/Y)\), with the active scale Y of Hughes §8, and
\[
 \mathcal Q(V)=\sum_n\left|\sum_a c_a V(an-\nu)\right|^2 .
\]
There is no \(P_0\) in this convention: divide ER (2) by \(P_0^2\ge1\). Define
\[
  J_{ab}=\int_{\mathbb R}\rho(at-\nu)\overline{\rho(bt-\nu)}\,dt,
  \qquad G_{ab}=\mathbb E_{n\bmod W}g(an-\nu)\overline{g(bn-\nu)},
  \quad W=[f,\prod_{p\in\mathcal P}p],
  \quad \mathcal G=\sum_{a,b}c_a\bar c_b J_{ab}G_{ab}.             \tag{6}
\]
The large integer W is used for a **formal complete average**, not as a distribution modulus. We will show
\[
                    \mathcal Q(T)\le \mathcal G
                             + O(XY L^{-2000H}).                    \tag{7}
\]

Use ER (2) with no characters on the n-variable, then ER §§3–4 with \(u=1,v=0\). This uses the arithmetic major term at [Hughes (8.1), (8.13)](https://arxiv.org/html/2612.15815v1#S8), before absolute values. The rational points here form the complete sets of reduced numerators h at each
\[
        q/(q,2)\le L^{A_0},\qquad
        \theta=h/q+\lambda/Y,\qquad |\lambda|\le L^{A_0}.
\]
This follows from the definition before Hughes (4.1) and the pullback by \(-\nu\), since \(|\nu|=2\); the arcs are disjoint. If there is no exceptional character all the major terms are negligible by ER §4. Otherwise discard all terms except those in which **both** characters on the long variables are lifts of \(\chi_*\), so \(f\mid q\). In each surviving term both long products are units modulo q. The rational factors outside \(T_*(r)\overline{T_*(s)}\) are
\[
 C_q(h,b)\overline{C_q(h,a)},\qquad
 C_q(h,b)=\frac{\tau_q(\bar\chi_q)}{\varphi(q)}
             \chi_q(hb)\,\mathrm e(h\nu b/q),
\]
with \(\chi_q\) the lift and \(\mathrm e(z)=\exp(2\pi i z)\). The first long product has index r and corresponds to \(an=r+\nu\), thus the determinant involves **b** times r. The discarded part costs \(O(XY L^{-2200H})\) by ER §4, valid also with the cutoff \(\mathcal E^2\) of §1 by the same proof.

We may now use the smoothed density \(\rho\) instead of the discrete \(T_*\) on both sides and extend their Mellin frequencies to all of \(\mathbb R\). Indeed in (8.13) the two polynomials are \(D(t)\) and \(\overline{D(t-s')}\), with their respective resonance indicators \(|t|,|t-s'|\le\mathcal E^2\). Each may be replaced in \(L^2(dt)\) by the corresponding \(D_\rho\) with error \(O(\mathcal E^{-1/4})\), by (4) and the middle-range argument there. All other short factors have bounded sup norms after division by Y. At fixed \(s'\), Cauchy in t suffices; the \(s'\) integral of the supremum of the kernel is \(O(L^{A_0})\) by (8.13). The previously truncated \(s'\) tail is negligible by its fixed-order decay, and the t truncation was automatic on the resonances. These costs, the \(\lambda\)-range, the number of fractions and a fixed log power are \(L^{O(H)}=\mathcal E^{o(1)}\); thus the replacement fits (7). The auxiliary cutoff in (8.13) can be chosen equal to one on the slightly enlarged support before either application.

Undo Fourier inversion. For fixed \(a,b,h,q\) the real integral which now multiplies \(C_q(h,b)\overline{C_q(h,a)}\) is
\[
 \int_{|\lambda|\le L^{A_0}}\iint
 \rho(v)\overline{\rho(v')}\psi_\nu((bv-av')/Y)
       \mathrm e\!\left(\lambda\frac{b(v+\nu)-a(v'+\nu)}Y\right)
                         \,dv\,dv'\,\frac{d\lambda}{Y}.            \tag{8}
\]
The inner integral is \(O_j(XL^4(1+|\lambda|)^{-j})\): at fixed v' the v-support has length \(O(1)\), the derivative of the phase divided by \(\lambda\) is \(b/Y\asymp1\), and (3) bounds all fixed-order derivatives in v by \(O_j(L^2)\). Thus extending \(\lambda\) to the full real line fits (7) even after \(O(Y^2)\) pairs and \(O(L^{2A_0})\) fractions (use \(j=8\)). At equality \(b(v+\nu)=a(v'+\nu)\), the auxiliary \(\psi_\nu\) is one by the defining plateau of Hughes (8.1). Fourier inversion therefore gives \(a^{-1}\int\rho(v)\overline{\rho((b/a)(v+\nu)-\nu)}\,dv=J_{ab}\), with no extra length factor.

Finally let \(g_a(n)=g(an-\nu)\) on the W-cycle. For \(q\mid W,\ f\mid q\), averaging over units, using \((a,W)=1\), gives
\[
 \mathbb E_{n\bmod W} g_a(n)\mathrm e(h'n/q)
   =\mathrm e(h'\bar a\nu/q)
        \frac{\tau_q(\bar\chi_q)}{\varphi(q)}\chi_q(h'\bar a).
\]
A reduced denominator q in the surviving ranges which is not a divisor of W has zero Gauss coefficient: \(q/f\) must be squarefree and coprime to f, and every prime of q is \(<w\). For each pair a,b **permute the complete numerator sum** by \(h'=abh\bmod q\). Then the two displayed Fourier coefficients are exactly \(C_q(h,b)\) and \(C_q(h,a)\). At each frequency the fully summed expression including \(J_{ab}\) is a nonnegative integral of a square. Hence enlarging to **all** W-frequencies is an upper bound. Parseval gives exactly \(\mathcal G\). This proves (7); it was essential to finish the common real integral before permuting the numerators.

## 4. A mixed moment in the integer variable

To use (7) we also need the two identities
\[
 \begin{split}
 \mathcal Q(B)&=\mathcal G+O(XY L^{-2000H}),\\
 \sum_n\left(\sum_a c_a T(an-\nu)\right)
      \overline{\left(\sum_b c_b B(bn-\nu)\right)}
       &=\mathcal G+O(XY L^{-2000H}).                               \tag{9}
 \end{split}
\]
They are trivial without the exceptional direction. Assume it is present.

Use squarefree inclusion-exclusion through order \(J=\lceil\ell_0^3\rceil\) on \(\mathcal P\). Its moduli d have size and total count at most \(f w^J\le\exp(2\ell_0^6)\). The same bound with constant 3 applies through order \(2J+2\). These do **not** include the possible common character modulus f a second time. The sum of individual forbidden probabilities in n for either one or both forms is \(O(1+\log\ell_0)\), by Mertens and \(p\mid f\Rightarrow p\le\exp(\ell_0^6)\). Thus the absolute omitted Bonferroni error has mean \(O(\mathcal E^{-100})\), both on the complete cycle and on any containing interval of n of length \(\asymp X/Y\). This follows from the adjacent factorial bounds. In fact the same holds for the square of the first omitted binomial: a union of two subsets of size \(J+1\) has size \(j\in[J+1,2J+2]\), with at most \(3^j\) choices on that union. The resulting expectation is bounded by the tail of \(\sum_j(3\sum_p 2/p)^j/j!\) over the stated primes. The floor errors are \(\ll\exp(O(\ell_0^6))\) before normalization, even with two roots per prime. For the mixed moment use this mean-square error against T by Cauchy; \(\sum_{n\asymp X/Y}|T(an-\nu)|^2\ll(X/Y)L^5\) by the divisor bound immediately before Hughes (8.1). More explicitly \(\tau^2\le\tau_4\), and any ordered four-factor decomposition leaves a product \(d'\ll X^{3/4}\) after dropping a largest factor. Necessarily \((d',a)=1\), giving the bound on summing \(4\tau_3(d')(O(X/(Yd'))+O(1))\). Thus all the truncation costs fit (9).

For \(\mathcal Q(B)\) sieve the union of the two forbidden sets in n, retaining both characters. On each term the periodic weight has period \([d,f]\le\exp(3\ell_0^6)\), and its average is its W-cycle average. Summation by parts against \(\rho(an-\nu)\overline{\rho(bn-\nu)}\), with total variation \(O(L^4\mathcal E^{100})\) from (3), costs at most \(\exp(O(\ell_0^6))\) per pair including all moduli. This is negligible relative to \(X/Y\). Returning to the full cycle proves the first identity in (9).

For the mixed moment sieve only the b-form. With \(P=[d,f]\) let h run through the residues modulo P satisfying \(d\mid bh-\nu\), at most \(P/d\) of them. Pull out \(c\,\mu(d)\overline{\chi_*(bh-\nu)}\). The remaining sum is
\[
   \sum_{r\equiv a h-\nu\ (aP)}
         T(r)\overline{\rho\big((b/a)(r+\nu)-\nu\big)}.             \tag{10}
\]
All primes of \(aP\) are below \(Z_s\), so (10) vanishes unless \((ah-\nu,P)=1\). In the latter case expand the residue by multiplicative characters modulo \(aP\); \(a\) is coprime to both P and \(\nu\). We claim that after summing absolute errors over a at fixed P, the cost of all characters **other than** the one induced by \(\chi_*\) in (10) is at most \(X\exp(-\ell_0^8)\), uniformly even if each residue or the smooth test is chosen separately for each a within these constraints.

For primitive conductors \(\le R_*=\exp(\ell_0^9)\), every lift agrees with its primitive character on the support. The nonexceptional estimate of §1 on the first factor of T, followed by trivial summation on the second, suffices on every prefix of the r-sum. The price of variation is \(O(L^2\mathcal E^{100})\); there are at most \(R_*^2\) such characters for each modulus, and \(\sum_{a\asymp Y}1/\varphi(aP)\ll L^2\). This proves the claimed bound for these conductors. For conductor \(l\sim R> R_*/2\), the total lift weight satisfies
\[
 \sum_{\substack{a\asymp Y\\ l\mid aP}}\frac1{\varphi(aP)}
       \ll \frac{L^2(l,P)}{Pl}\ll \frac{L^2}R.
\]
Indeed a must be divisible by \(l/(l,P)\). After taking suprema of prefix sums by Perron at half-integer endpoints (height \(x^4\), line \(1/\log x\), common absolute integral budget \(O(L)\)), the bound for a fixed dyadic R before that budget and the variation is
\[
 \ll \frac{L^2}R
       \sqrt{(R^2+M)M(R^2+N)N L^2}\ll \frac{XL^3}R.               \tag{11}
\]
This is the multiplicative large sieve on each long factor and Cauchy over identical primitive characters, using \(R\ll YP=x^{o(1)}\). In using the common Perron envelope, the endpoint to its complex power has bounded modulus, and the half-integer truncation error per primitive sum is \(O(XL^2 x^{-3})\), negligible even with all lifts. The real Mellin powers are bounded on both factors. Summing the dyadic prices and restoring the variation establishes the claim. This is an **average over a**, not an individual large-modulus progression estimate. The cost still fits (9) after all \(b,d,h\) sums: at most \(O(Y)\exp(O(\ell_0^6))\) choices.

The remaining character in (10) has coefficient \(\chi_*(ah-\nu)/\varphi(aP)\). Apply (5) and substitute \(r=at-\nu\) in the integral. The resulting expression is
\[
   \frac{a}{\varphi(a)}\,J_{ab}\,
         \frac{1_{(ah-\nu,P)=1}\chi_*(ah-\nu)}{\varphi(P)}.         \tag{12}
\]
The errors in (5) sum absolutely with only fixed log powers beyond \(XY\mathcal E^{-1/5}\), because
\[
         \sum_d \frac{P/d}{\varphi(P)}
             \ll L^2\prod_{p\in\mathcal P}(1+1/p)\ll L^3.
\]
The local meaning of (12) is exact: conditioned on \(n=h\bmod P\) in the W-cycle, the conditional mean of \(g(an-\nu)\), multiplied by the probability \(1/P\), is its final fraction. Indeed \(f\mid P\); for every \(p\in\mathcal P,\ p\nmid P\) the remaining sieve factor has mean one by \((p,a)=1\). Reinserting the b-weights and undoing the Bonferroni cutoff therefore recovers \(G_{ab}\), with the stated small truncation error. The extra \(a/\varphi(a)=1+O(k L^{-F})\) is harmless after recombination, since \(|G_{ab}|\le c^2\) and \(|J_{ab}|\ll (X/Y)L^4\). This proves (9).

## 5. Recovering the bias and the original cutoff

By (7), (9) and positivity we have
\[
                   \mathcal Q(T-B)\ll XY L^{-2000H}.
\]
Cauchy over the \(O(X/Y)\) possible n gives the desired linear error \(O(X L^{-1000H})\) per active and long dyad **for arbitrary independent masks**. Insert \(x<an-\nu\le2x\) only now: Perron on **an**, at the two half-integer transition points and height \(x^4\), contributes \(O(L)\) and changes only the a- and n-masks by separate normalized factors. The truncation error is negligible by (3) and the same divisor estimate as in §4. In particular this argument never requires smoothing a convolution with a large imaginary twist.

Sum over \(O(L)\) active scales and all \(O(L^2)\) long dyads whose product intervals meet \([x/2,4x]\). Take the dyadic indices in a full disjoint partition, restricted by \(m,j>U_s\); all these long variables have scale \(\ge x^{1/6}\). For \(v\in(x,2x]\), the sum \(\rho_{\rm all}(v)\) therefore smooths **the entire** \(T_3\) coefficient of the rough Vaughan identity in [Hughes §3, after (3.2)](https://arxiv.org/html/2612.15815v1#S3), multiplied by \(\chi_*\). It has sign **plus** in \(\Lambda=T_1-T_2+T_3\) away from small-base powers. If the exceptional character exists then on every subinterval of \([x/2,4x]\),
\[
      \sum_r T_3(r)\chi_*(r)=-\int t^{\beta-1}dt
                                 +O(x\mathcal E^{-300}).          \tag{13}
\]
Here \(T_3(r)\) means the coefficient at r, and the integral has the same endpoints as the sum. For (13) use (2). Both Type I parts contribute within the error: in the free variable k expand \(R_{Z_s}(k)\) by squarefree inclusion-exclusion with divisors \(\le x^{.01}\). The discarded contribution is \(\ll xL^{O(1)}\exp(-.01 L^{.02})\) by Rankin at \(1/\log Z_s\) and the harmonic sums over the other factors. In the retained terms complete multiplicativity and the nonprincipal period bound cost \(O(f L)\) in the free variable, hence \(O(x^{.41}f L^{O(1)})\) altogether, including partial summation for the log. The small-base prime powers cost \(x^{o(1)}\). This proves (13) with the minus sign.

Smoothing (13) gives \(\rho_{\rm all}(v)=-v^{\beta-1}+O(\mathcal E^{-90})\), since the smoothing test has variation \(O(\mathcal E^{100}/x)\), and averaging \(v^{\beta-1}\) on this relative interval, including the logarithmic Jacobian, changes it by \(O(\mathcal E^{-100})\). If the exceptional direction is absent all the templates vanish. ER §1 bounds the original shifted Type I difference from \(\Lambda_w\) by \(O(xL^{-900H})\) for our masks. Summing the preceding errors and using the harmless model adjustment in §1 proves (1).

**What changed.** The exceptional twist is a correction, not a hypothesis that the exceptional conductor is small enough for a fixed log saving. The output of (1) is an absolute gain stated against a two-factor mask. It does not yet identify a density in a thin multiplier class; that further step has to retain the possible bias on the **input primes** as well. No assertion at the singleton multiplier 1 follows.
