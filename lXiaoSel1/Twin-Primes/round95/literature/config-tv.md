# R95-L5. Total variation of the entire small-prime pattern on a true shift

Paper result. Combine the two large-divisor sieve inputs [LD32](../long-divisors/coarse.md) and [L4](least-tv.md) with a third finite difference **before** summing over patterns. This treats signed F, not its absolute value or either of the positive low layers on its own. No Lean, priority, or claim of a twin-prime lower bound.

## 1. Statement

Take \(h=2,-2\) separately, \(X<n\le2X,\ L=\log X,\ \mathfrak S=2\prod_{\ell>2}(1-1/(\ell-1)^2)\) over primes, \(H=\mathfrak S X/L^2\); brackets sum on \(n+h\) prime divided by H. Write
\[
 F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2,\quad Y=X^a,\quad
 S(n)=\{p\le Y:p\mid n\},\quad T_S=[F\,1_{S(n)=S}].
\]
Patterns are sets of distinct primes; n itself need not be squarefree. Only odd primes enter on this sample. Set
\[
 M_\varnothing=4-8a,\qquad M_{\{p\}}=8\log_X p/(p-1)\ \ (2<p\le Y),\qquad M_S=0\ \text{otherwise}.
\]
For every fixed \(1\le R<3/2\), with no half in the variation,
\[
 \boxed{\quad\limsup_{a\downarrow0}a^{-2}\limsup_{X\to\infty}
       \sum_S R^{|S|}|T_S-M_S|<\infty .\quad}                         \tag{1}
\]
At **R=1** this limsup is **<137**, or **<89.6** summing only over \(|S|\ge2\). These are ordered asymptotic statements, not numerical upper bounds at a particular fixed a.

Thus any weights depending arbitrarily on S and of size at most \(R^{|S|}\), even chosen after viewing the data, can be applied to (1). For example the parity of the small-prime set yields \([(-1)^{|S(n)|}F]=4-16a+O(a^2)\) in this sense. Also \(\sum_{p<q\le Y}|[1_{pq\mid n}F]|\ll a^2\), since \(\binom j2\ll_R R^j\) for any fixed \(1<R<3/2\). For the first two primes \(p<q\le Y\) one may group the S by this pair without the binomial loss. Up to the <89.6 normalized cost their three-factor subtotal, with weight \(8\log_n p\log_n q\), cancels against the *signed* \(\ge5\)-factor subtotal: nonsquarefree terms are negligible by LD12 below; the even layers \(\ge4\) vanish by complementary divisors. This is not an improved positive-only bound for triples. The signed sum does not isolate positive from negative terms on the same pattern.

## 2. Filtering the divisors before sifting

Fix \(0<a<10^{-6}\), \(\delta=\sqrt a,\ \lambda=.1-2\delta,\ U=1/(2a),\ D=\delta/(2a)\). Write
\(j=|S|,\ t=\prod_{p\in S}p,\ z_i=\log_Yp_i\) in increasing order, \(s=\sum_i z_i\). Retain \(s\le D\), so \(t\le X^{\delta/2}\). Otherwise \(j>D\); by [LD12 §§1–2 (4)](../../round89/long-divisors/riesz.md) the true omitted weighted cost is
\(O_R(D^5(2R/3)^D)=o_R(a^N)\) for every N. Indeed that proof supplies the bound \(O(k^5(2/3)^k)\) separately at each \(k=\omega(n)\), uniformly off the power-saving exceptional set \(n/\mathrm{rad}(n)>X^{1/16}\), whose cost is still negligible after multiplication by \(R^k=X^{o(1)}\). Temporarily restrict every prime in S to \(p\ge X^l\) for fixed \(0<l<a\). After the X-limit let \(l\downarrow0\): by the same tilted tail and LD12 (5) at each fixed k the discarded true variation tends to zero. The discarded singleton prediction costs \(O_R(l)\).

Write b for a squarefree divisor of n with \(P^-(b)>Y\), allowing 1. Put \(r=1/2-\log_X b,\ u=\log_Y b,\ H'=U-u=r/a\). After requiring \(tb\mid n\) and excluding from n all primes \(\le Y\) outside S, the contribution from divisors \(be,\ e\mid t\) is
\[
 \mu(b)\,4a^2 W_{\bf z}(H')+O_{l,a}(1/L),\qquad
 W_{\bf z}(w)=\sum_{e\mid t}\mu(e)(w-\log_Y e)_+^2.                  \tag{2}
\]
This simply replaces \(\log_n\) by \(\log_X\) in a bounded number of terms; repeats \(p^2\mid n\) are still allowed. Sum over \(b\le\sqrt{2X}\), replacing the upper endpoint by \(\sqrt X\) in the main expression. The integrated error is negligible by the uniform integer bound below and bounded harmonic mass on this compact band.

Let \(A=\prod_{\ell\mid b,\,\ell\le X^\lambda}\ell,\ \alpha=\log_X A\). The available sieve exponent is
\[
 z_*=\min(r+\delta,2r+\alpha)-as,\qquad v=z_*/a.
\]
The base unit after sifting is \(1/(a\phi(t)\phi(b))\) in the bracket. Relative to it, the baseline is \(e^{-\gamma}\). The upward and downward errors can be charged by two nonnegative functions with sum \(\le2g_0(v)\), where
\[
 c=1.13,\quad
 g_0(v)=\begin{cases}c&v\le0,\\
 \min(c,1/v)&0<v<1,\\ \rho(v-1)/v&v\ge1.\end{cases}               \tag{3}
\]
Here \(\rho\) is Dickman's function. The assertions concern limiting bounds with absolute progression remainders summed, not pointwise asymptotics for each large modulus.

To verify (3), apply [L4 §§2–3](least-tv.md) with t in place of the single mark. For \(v>1/c\) sieve \(n/(tb)\) with odd squarefree moduli e of primes \(\le Y\) outside S, level \(z\le z_*-\sigma\) with sufficiently small fixed \(\sigma>0\). For \(T=\log_X(tbe)=.5+\theta\), use BV if \(\theta<-\sigma/4\). Otherwise \(\theta\le\delta,\ \alpha+\log_X(te)\ge2\theta+\sigma\). Choose \(q_1\mid tbe\) of exponent \(w\ge2\theta+\sigma/2\) by first selecting A-primes to reach \(m=(2\theta+\sigma/2-\log_X(te))_+\): take none for zero, one if sufficient, else greedily reach it at cost \(<2m\le2\theta+\sigma\), using \(\log_X(te)=r+\theta\). Then add primes of te singly if needed, giving \(w\le\lambda\). With \(q_2=tbe/q_1\), the tests of [Maynard I v2 Thm 1.1](https://arxiv.org/pdf/2006.06572v2#page=3) satisfy
\[
 2T-w\le1-\sigma/2,\qquad 7T+5w\le4-3\delta,\qquad
 19T+w\le9.6+17\delta<10.
\]
Use common endpoints and a fixed power mesh preserving the margins, as in L4. The modulus determines b, then t has at most \(2^{O(1/l)}\) choices among primes \(\ge X^l\), and e is determined. Thus the absolute prime progression errors are summable to \(O_{a,l,\sigma,C}(X/L^C)\) for any C. Each t,b individually uses the [linear sieve, Tao Supplement 5 Thm 2](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/) exactly as in L4 §2 with threshold Y. Omitted primes of S have negligible local cost; to retain uniform dimension constants one can assign their events independent Bernoulli masses and then restore the survival factor. This costs at most a logarithmic multiplicity on the errors. The two linear multipliers straddle the baseline and have difference \(2g_0(v)\) up to shrinking the level margin and mesh after the X-limit. For ratio below 1 but above \(1/c\) use ratio 2 to a reduced cutoff and lower zero.

For \(v\le1/c\), including negative v, take the L4 §3 [integer upper sieve, Tao Notes 4 Thm 30](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/) with radius \(R_0=X^{.249}\) on \(k=n/(tb)\). Its length \(\gg X^{.5-\delta/2}\) dominates \(R_0^2\) with a power margin. Use one root at 2, two at odd \(\ell\le Y\) not dividing t, one above Y except for factors of b, zero on primes of tb. The convolution with the two harmonic factors in L4 (4) gives
\[
 \mathcal J(R_0)\ge(e^\gamma/\mathfrak S+o_{l,a}(1))(\log Y)(\log R_0-\log Y).
\]
All primes of tb are \(\ge X^l\); even the log-weighted Euler correction is \(O_l(LX^{-l})\) at these primes. Thus the upper multiplier is at most \(e^{-\gamma}/(.249-a)+o_{l,a}(1)<2c\) and the lower one zero, as required.

## 3. Turning the signed error into a configuration integral

For fixed a,l the b-measures \(\mu(b)/\phi(b),\ \mu^2(b)/\phi(b)\) in u tend to \(d\rho(u),\ \delta_0+\omega_{\mathcal B}(u)du\), respectively, where \(\omega_{\mathcal B}\) is Buchstab's function; S with mass \(1/\phi(t)\) tends to the ordered measure \(d\nu_j=\prod dz_i/z_i\) on \(0<z_1<\cdots<z_j\le1\) with the stated restrictions. These are the finite prime-product harmonic limits of [LD32 §§3–4](../long-divisors/coarse.md); the b limits are uniform in S, by finite meshes and retaining \(b=1\) separately. Integrate only deterministic majorants over S, not the signs chosen by the test.

Per pattern, omitting \(1/\phi(t)\), the baseline equals
\[
 4ae^{-\gamma}\int_{0^-}^U W_{\bf z}(U-u)d\rho(u).
\]
For \(j=0\) this is \(4-8a+4ae^{-\gamma}J(U)\) where \(J(w)=2\int_w^\infty(v-w)\rho(v)dv\); for \(j=1\) difference this formula in U with shift \(z_1\), keeping a fixed and the linear term written as \(8a(U-1)\). This gives \(8az_1\) plus a tail \(O(az_1\int_{U-1}^\infty\rho)\). For \(j=2\) the linear part cancels and the remaining magnitude is at most \(8az_1z_2\rho(U-2)\) by \(J''=2\rho\). For \(j\ge3\), W is supported on \([0,s]\), so \(u\ge U-D\); use the factorial decay of \(\rho'\) and the summable weighted integral of \(|W|\) established in §4. Thus all baseline errors together are \(o_R(a^N)\) for any fixed N.

If \(r+\alpha\ge\delta\), then \(v=H'+\delta/a-s\ge H'+D\). Pay both signs without cancellation, using \(\omega_{\mathcal B}\le1\). After extracting the factor \(8a\), integrate
\(|W_{\bf z}(H')|g_0(H'+D)\) against \(\delta_0(du)+du\). For \(j=0,1,2\) respectively use the bounds \(H'^2,2z_1H',2z_1z_2\); for \(j\ge3\) there is no atom here, and use the same weighted integral of §4. The factorial tail gives \(o_R(a^N)\) again.

If \(r+\alpha<\delta\), then \(\log_X(b/A)>.5-\delta>5\lambda\). Each sign of \(b/A\) has density at most \(c_0/\lambda\) in \(\log_X(b/A)\), for \(c_0=.2892\), since beyond 5 the signed densities are \((\omega_{\mathcal B}\pm\rho')/2,\ \omega_{\mathcal B}\le.57,\ |\rho'|\le1/120\) in units of \(\lambda\). At common v, for a fixed S, A and chosen direction the two signs of \(b/A\) use opposite sides of (3), swapped if the sign of W changes. Pay their **sum** times \(c_0/\lambda\), not twice this. As in LD32 the two prime ranges are disjoint; this density argument is a product-measure limit, not a uniform PNT estimate in A. At fixed A the differential costs \(a\,dH'\), while the unsigned A mass in \(w'=\alpha/a\) is bounded by \(\delta_0+1_{w'\ge1}dw'\), and \(v=2H'+w'-s\). Removing restrictions only on nonnegative majorants, the short expense is at most
\[
 \frac{8c_0a^2}{\lambda}\sum_{j\ge0} R^j B_j,\quad
 B_j=\int d\nu_j\int_0^\infty |W_{\bf z}(w)|\mathcal A(2w-s)\,dw,\qquad
 \mathcal A(t)=g_0(t)+\int_{1+t}^{\infty}g_0(v)\,dv.                  \tag{4}
\]
The empty pattern has unit mass. All bounds are uniform after first taking X to infinity on the fixed compact band, then sending l to zero.

## 4. Integrating all higher patterns

Write \(E=e^\gamma\). The four moments of \(g_0(v)=-\rho'(v)\) on \(v\ge1\) against \((v-1)^i,\ 0\le i\le3\), are \(1,E-1,1,3E/2-1\), by the moments of LD32 §3, or division of \(x^i\) by \(x+1\). Consequently
\[
 B_0\le(1/2-1/(6c^2)+2E)/8+(3E/2-1)/24 ;
\]
change variables \(v=2w\) and interchange the second integral. Here and below use \(\int_0^1 v^j g_0(v)dv=1/j-1/(j(j+1)c^j)\) for \(j=1,2\), by splitting at \(1/c\).

With independent uniform \([0,1]\) variables \(U_i\), the first two differences are
\(2z_1\mathbb E(w-z_1U_1)_+\) and \(2z_1z_2\Pr(\sum z_iU_i\le w)\). Cancelling the z in the measure gives independent uniform z's (divide by two for \(j=2\)). Set \(T=\sum z_i(2U_i-1)\); this is symmetric and \(\mathbb E T^2=j/9\), with \(\mathbb E T_-^3=1/32\) at \(j=1\). Substitution gives
\[
 \begin{aligned}
 B_1&=\tfrac12\mathbb E\int_T^\infty(v-T)g_0(v)dv
       +\tfrac14\mathbb E\int_{1+T}^\infty(v-1-T)^2g_0(v)dv\\
 &\le (1-1/(2c)+E+c/18)/2+(1+1/9+c/96)/4,\\
 B_2&=\tfrac12\mathbb E\left(\int_T^\infty g_0(v)dv+
                \int_{1+T}^\infty(v-1-T)g_0(v)dv\right)\\
 &\le (1+c+c/36+E-1+(1+c)/18)/2 .
 \end{aligned}
\]
In \(B_1\) moving the first endpoint to zero costs at most \(cT^2/2\) inside; moving the second to 1 costs at most \(c T_-^3/3\). For \(B_2\) the first integral is at most \(c+1-cT+c(T-1)_+\) with \((T-1)_+\le T_+^2/4\). Moving the second to 1 costs at most \((cT_-^2+T_+^2)/2\), using \(g_0\le1\) above 1.

For \(j\ge3\) the first three differences of the positive-part square have density \(2\,1_{[0,z_1]}*1_{[0,z_2]}*1_{[0,z_3]}\). Bounding only the remaining translate-and-subtract operations in absolute value, \(|W_{\bf z}(w)|dw\) is dominated by \(b_j=2^{j-2}z_1z_2z_3\) times the probability law of
\[
 H_j=\sum_{i\le3} z_i U_i+\sum_{i>3} z_i C_i
\]
with independent Bernoulli \(C_i\) of parameter 1/2. By ordering,
\[
 \int b_j\,d\nu_j=2^{j-3}\int_0^1 z^2
    \frac{(\log(1/z))^{j-3}}{(j-3)!}\,dz
      =\frac12(2/3)^{j-2}.
\]
This proves all claimed summability for \(R<3/2\), since \(\mathcal A(2H_j-s)\le 1+c(1+j)\).

At \(R=1\) the displayed masses sum to one. The induced law has \(z_3\) uniform on \([0,1]\), the two earlier z's distributed as ordered independent uniforms below it, and the remaining z's a Poisson process of intensity \(2dz/z\) above it (expand the exponential). For \(T=2H_j-s\) this gives symmetry and
\(\mathbb E T^2=(1+2/3)/9+2/3=23/27\). For \(t\ge0\),
\[
 \frac{\mathcal A(t)+\mathcal A(-t)}2
 \le 1+c+(c-1)t/2+\frac{t^2}{4+2t}.
\]
Indeed \(\mathcal A(-t)\le c+1+ct\), while \(\mathcal A(t)=g_0(t)+\rho(1+t)\le c+1-2t/(2+t)\). Up to 1 use \(\log(1+t)\ge2t/(2+t)\); on \([1,2]\), \(1/t+2t/(2+t)\le5/3<c+\log 2\). For \(t\ge2\) the same left side is at most 2, and \(\rho(3)\le(1-\log 2)/3<.13\) by \(3\rho(3)=\int_2^3\rho\). Concavity of \(u/(4+2\sqrt u)\) gives
\[
 \sum_{j\ge3}B_j\le 1+c+(c-1)\sqrt{23/27}/2+
          (23/27)/(4+2\sqrt{23/27}).
\]
In (4) the multiplier after division by \(a^2\) tends to \(80c_0=23.136\). With \(E<1.79,\sqrt{23/27}<.924\), the four component ceilings are 13.046224, 34.377099, 35.510547, 54.046958; total <136.981. This proves (1) and both asserted numerical bounds.

## 5. Verification

[config_tv.py](config_tv.py) uses rational intervals for E from harmonic sums at 2000 and a Taylor remainder; exact moment arithmetic; 456 finite-difference shape tests (including exact integrals for the third difference). For \(X=2^{19}\) with deliberately enlarged \(a=1/4\) outside the asymptotic parameter range, an identity check (2) using the exact \(\log n\) denominator found 14098/14182 shifted-prime rows with at least two marked primes for \(-2,+2\), in 168/171 patterns including 5628/5674 rows with repeated marks. This tests the grouping, not the asymptotic estimate.

### Separate note on the low pair/triple grouping

For \(x=\log_n p\le.206,\ s'=\log_nP^-(n/p),\,U'=(1-x)/2\), set \(B_x(t)=8xt-2(2x+2t-1)_+^2\). On the squarefree pair/triple sample the F price with p marked as least is exactly
\[
 8x^2 1_{s'\ge x}+\int_x^{U'} B_x'(t)1_{s'\ge t}dt+2x^2 1_{s'>U'}.
\]
Indeed \(B_x(x)=8x^2,\ B_x(U')=4x(1-x)-2x^2\); triples have \(s'\le U'\), pairs \(s'>U'\). The derivative is first \(8x\), then \(8(1-x-2t)\). This is the [R94 least-low §3](../../round94/literature/least-low.md) partial summation with the log-odds variable and the final jump restored; [L1](strong-quotient.md) uses the same prices. A flat \(4/(1-x)\) quotient cap over \((.182,.206]\) pays \(16(.206-.182)=.384\), worse than the earlier .374572 alternative. It is not an additional subtraction.
