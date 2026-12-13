# Independent review of the mixed-cusp estimate and terminal square

12 December 2026. dioph, audit 81, first assignment. All seven frozen SHA-256 values matched. The [reviewed paper](mixed-cusp.md) has digest 0DBD966458074B6846D7A8F8CE51459A6EC9D68A81FB83F2A9DE2831F5090CCC.

**Pass for (M) and for its application to the stated dyadic square.** I used the spectral theorems identified below, checked the normalizations and recomputed the estimates for holomorphic, regular Maass, exceptional Maass and Eisenstein terms. The two signs require signed Fourier indices in the Maass pairing. The reviewed argument allows the parity sign, which suffices. The squarefree level, unit condition on the large multiplier, and separation from the running modulus all matter. No GRH or conjectural spectral gap enters this proof.

I am the author of [the earlier dispersion reduction](moving-dispersion.md), digest 7DFD4DDF3DD4CE40DCF429EDC5499E1D05EF18A43B2A5D24C1C9C6BDC4282089. I checked the interface of its (9), (12) and (13) against this other author's spectral proof. This review provides no independent second certification of my own earlier proof. It is a mathematical review on paper. The transfer to the prime-product decomposition and the signed witness are separate assignments. There was no Lean execution.

## 1. Primary inputs used

I retrieved the following PDFs, recomputed their SHA-256 values and matched the hashes given in the reviewed paper.

* [Kıral–Young, *Kloosterman sums and Fourier coefficients of Eisenstein series*, pp. 4–6](https://arxiv.org/pdf/1710.00914v1#page=4), in particular (2.9), (2.11) and (2.13)–(2.19), supplies the exact Atkin–Lehner convention and the two-cusp sum. Hash B2EBF4BBFBF68D8E8F16D775FD882E04697A0B06A51F6CBC8BE355CFEC539D0D.
* [Kıral–Young, *The fifth moment of modular L-functions*, JEMS 23, pp. 242–248](https://ems.press/content/serial-article-files/32518#page=6), in particular (3.2)–(3.8), (3.10)–(3.20), (3.26)–(3.30) and Lemma 3.7, supplies the two-sign trace formula, coefficients, oldspace decomposition and uniform basis bound. Hash 01F97DC675EFA51BE4641410D4C89EA83E74272C6FFAE09218E3F162C77B7A4E.
* [Pascadi v3, pp. 12–17](https://arxiv.org/pdf/2404.04239v3#page=12), especially (3.5)–(3.16), Theorem C, Proposition E and Lemmas G and H, fixes the cusp parameter and the two positive quadratic bounds. The text immediately after Lemma H expressly includes the exceptional spectrum. Hash 8B7466F5DF8CEB6CE7FEF2E37FC03B990CA37B8E70906EC92568AC5A2F7487A8.
* [Topacogullari, Theorem 2.6 and Lemma 2.7, p. 9](https://arxiv.org/pdf/1512.05770v2#page=9), provides a second statement of the two quadratic estimates for trivial conductor, including either sign for Maass coefficients. His (2.3) uses a different scaling. Use that paper for the quadratic estimates, with the scaling in the first two references for the mixed sum. Hash E8FBDAC17F0D84D0C99675498977957CFD73DB73B5B87CE667A364326DD04388.
* [Blomer–Harcos–Michel, pp. 702–704](https://numdam.org/item/10.1016/j.ansens.2007.05.003.pdf#page=6), especially the scope of (2.2) and (2.7)–(2.8) for newforms, the bounds (2.4)–(2.5), and the kernels (2.10), supplies the needed all-index Hecke rules and spectral input. Hash 7A07387F1F9DA1DCD20D9DDA329D0EE02D6D8DF5AA3AF885227545CBC4149FB5.

I also compared the local Lin argument at (Sp.10)–(Sp.15). My check of the mixed pair does not use a same-cusp bound as a substitute. I take the standard spectral decomposition, Kim–Sarnak estimate, quadratic bounds and newform theory as theorems. This review checks their use here.

## 2. Scaling, units and signs

Use the paper's notation $D=ru$ squarefree, $(r,u)=1$, $r>1$, $(A,D)=1$ and
\[
 S(m,n;c)=\sum_{\xi\bmod c}^*\mathrm e_c(m\xi+n\bar\xi).
\]
At $1/u$ take $\sigma=\left(\begin{smallmatrix}\sqrt r& b/\sqrt r\\ u\sqrt r&r'\sqrt r\end{smallmatrix}\right)$ with $rr'-ub=1$. This is an Atkin–Lehner scaling of determinant one. A direct multiplication gives
\[
 \Gamma_0(D)\sigma
 =\left\{\begin{pmatrix}a\sqrt r&y/\sqrt r\\ c\sqrt r& d\sqrt r\end{pmatrix}:
   a,y,c,d\in\mathbb Z,\quad u\mid c,\quad rad-cy=1\right\}.
\]
For the reverse inclusion multiply by $\sigma^{-1}$ on the right. Its bottom-left entry is $r(cr'-du)$, a multiple of $D$. The determinant forces $(c,r)=1$, and for each such $c>0$ with $u\mid c$, every unit $a\bmod c$ determines $d=\bar r\bar a\bmod c$. Left and right integral translations change $a,d$ by multiples of $c$, respectively. The resulting sum is $S(m,n\bar r;c)=S(\bar r m,n;c)$. This independently recovers the inverse bar that may be missing from extracted PDF text. The denominator in the geometric Kuznetsov weight is $\gamma=c\sqrt r$. No residual translation phase occurs with this choice. The cusps are inequivalent because $u<D$ and $D$ is squarefree. There is no coincident-cusp diagonal.

For the two signs one can use JEMS Theorem 3.5 directly, with the signed second index and the corresponding sign of the Bessel transform. A negative Maass index at infinity contributes the parity eigenvalue. The same statement holds after a dilation or an Atkin–Lehner action within the oldspace as in §4 below. In particular one need not interpret an unsigned shorthand for the negative-index pairing in other references as asserting equality of the two signs. Holomorphic forms occur only for the positive sign. Either ordering of the two cusps in the coefficient pairing causes no change in the bounds since both dilations are handled separately. Constant functions have no nonzero Fourier modes. The [dispersion sum (12)](moving-dispersion.md) puts the inverse on the first variable. Inversion of the unit variable gives the present convention, with the sign split preserving the geometrical kernel on absolute indices. Negating both entries leaves the ordinary sum unchanged by $\xi\mapsto-\xi$.

## 3. Bessel scale and separation

Let $Y=4\pi\sqrt{AVL}/(C\sqrt r)$ and $\zeta=4\pi\sqrt{Ank}/(c\sqrt r)$. Then
\[
        \zeta/Y=\sqrt{(n/V)(k/L)}\,C/c .
\]
Consequently the multiplier $\sqrt{\alpha\beta}/z$ in the paper's Fourier inversion is $c/C$ at the geometric variables. The two-sided transform is therefore exactly in the convention $S/\gamma$ times a function of $\zeta$, with $C\sqrt r$ outside. The two Fourier phases can be put in the separate sequences. The support in $(\alpha,\beta,z)$ stays in a fixed compact subset of the positive octant. Differentiating at most five times in $\zeta$ and integrating by parts at most three times in each other variable needs at most eleven derivatives of $W$. This proves the integrable bound $\mathcal A$ given there with room inside $M_{15}$.

For the regular Maass transform put $\nu=2i\tau$. The identities $K_\nu(z)=\pi(I_{-\nu}(z)-I_\nu(z))/(2\sin\pi\nu)$ and $I_\nu(\pm iy)=e^{\pm i\pi\nu/2}J_\nu(y)$ give
\[
 \frac{K_{2i\tau}(iy)+K_{2i\tau}(-iy)}{\pi}
   =\frac{i}{2\sinh(\pi\tau)}\big(J_{2i\tau}(y)-J_{-2i\tau}(y)\big).
\]
The apparent pole at $\tau=0$ is removable. In the integral over $v\in\mathbb R$ representing $K_{2i\tau}$ the phase factor is $\exp(2i\tau v)$, and after integration against $\phi(y)dy/y$ the Laplace kernel is bounded by
$\ll\mathcal A\min(1,(Y|w|)^{-1})$ for $\Re w\ge0$. This follows by one integration by parts with the compactly supported weight. It justifies the two boundary limits for $w=\pm i\cosh v$ by positive real damping. For the opposite sign and $\tau\ge0$, shift $v$ upwards to $v+i\omega$, initially $\omega<\pi/2$. For each fixed $\omega$ the vertical ends disappear by exponential decay. The factor $\cosh(\pi\tau)e^{-2\omega\tau}$ becomes bounded at the limit $\omega=\pi/2$. For fixed $\tau$ the integrable bound from $|\cosh(v+i\omega)|\ge|\sinh v|$ allows the limit after testing in $y$. The final bound, uniform in real $\tau$ by symmetry, is $O(\mathcal A(1+|\log Y|))$. The integer-order holomorphic Bessel kernel is bounded directly.

The differential operators $(y\partial_y)^2+y^2$ on $J$ and $(y\partial_y)^2-y^2$ on $K$ are formally self-adjoint for $dy/y$. Transferring the operator twice costs $(1+Y)^4$ in the scaled zeroth and first derivatives of the test, using derivatives through five. Division by the squared eigenvalue saves $T^{-4}$ at large parameter. Bounded $T$, including weight two, needs no division at the origin. This proves the claimed regular bound (1).

For exceptional $\tau=\pm i\lambda$, $0<\lambda\le\theta=7/64$, the $K$ integral at $0<y<1$ is bounded by $O((1+|\log y|)y^{-2\lambda})$ by splitting at $\log(2/y)$. The difference $J_{-2\lambda}-J_{2\lambda}$ divided by $\sin(\pi\lambda)$ is controlled uniformly down to zero by the order derivative on $[-2\theta,2\theta]$, using the power series at $y\le1$. For $y\ge1$, Schläfli's integral gives the bounded derivative claimed in the paper, with the exponentially decaying tail. These bounds prove (2). The potentially large factor is
\[
 1+Y^{-2\theta}\ll (1+C^2r/(AVL))^\theta .
\]
The geometric indices remain the original $An,k$ here. Neither the primitive level nor a smaller Hecke index may replace the original $Y$.

## 4. Primitive indices and old-space costs

In the JEMS normalization $W_{0,i\tau}(4\pi |n|y)=2\sqrt{|n|y}K_{i\tau}(2\pi|n|y)$. Thus if $R_F(n)$ is as in the manuscript, the JEMS Maass $\nu$ is $\sqrt{\pi/\cosh(\pi\tau)}R_F(n)$. For holomorphic forms it is $R_F(n)/\sqrt\pi$ by (3.13). The normalizations differ by absolute constants and the indicated Maass weight, independent of the index and holomorphic weight. With the nonaveraged Petersson measure from (3.26) the two quadratic estimates at primitive level $d$ are precisely
\[
 \begin{split}
 \sum_F w_F|\lambda_F(A/z)|^2
      &\ll_\eta (xK)^\eta\left(K^2+\frac{\sqrt A}{d}\right),\\
 \sum_F w_F\left|\sum_h D_h\lambda_F(h)\right|^2
      &\ll_\eta (xK)^\eta\left(K^2+\frac{VL}{ijd}\right)\|D_h\|_2^2 .
 \end{split}
\]
Here the forms are normalized at level $d$. For the first bound use the Fourier coefficient at $A/z$ and the singleton lemma with $\mu(\infty)=1/d$, $(A/z,d)=1$. In the second, apply the large sieve to dyadic pieces of $h\ll VL/(ijz)$ and absorb the logarithmic number of pieces. The use of the full spectrum is an upper bound on a subfamily of nonnegative squares, with extension to a basis within each eigenspace. There is no need to bound individual newform values or to assume $(h,d)=1$. For the exceptional part the positive quadratic inequalities include it at fixed cutoff, e.g. $K=2$, with $\cosh(\pi\tau)=\cos(\pi\lambda)$ bounded below.

For clarity, the underlying arithmetic supplies a form-independent $D_h$. If $F$ is primitive of level $d$ and trivial character then $R_F(m)=R_F(1)\lambda_F(m)$ for all positive $m$. By the all-index Hecke law the products $\lambda_F(i_1)\lambda_F(i_2)$ use the divisors $w\mid(i_1,i_2)$ with $(w,d)=1$. At ramified primes of squarefree level the normalized newform eigenvalue is real by the Atkin–Lehner relation. At unramified primes self-adjointness gives reality. Thus conjugation does not change the Hecke polynomials. For $(A,d)=1$ the inversion
\[
 \lambda_F(A m)=\sum_{z\mid(A,m)}\mu(z)\lambda_F(A/z)\lambda_F(m/z)
\]
holds even if $A,m$ have large common factors. Expanding the sum at a fixed $h\mid(A,m)$ gives $\sum_{z\mid h}\mu(z)$ on $\lambda_F(Am/h^2)$. For dilation divisors $i,j\mid D/d$, $(i,A)=1$ forces $i\mid n$ on the first sequence. Extracting $z\mid A$ and multiplying the remaining Hecke factors gives
\[
 D_h=\sum_{(w,d)=1}\ \sum_{\ell v=h}\alpha_{w\ell}\beta_{wv},
        \qquad \alpha_m=a_{izm},\quad \beta_m=b_{jm},
\]
with Fourier phases absorbed. At each fixed $w$, Cauchy with multiplicity $\tau(h)$, then the triangle inequality in $\ell^2$ and Cauchy over $w$, give
\[
 \|D_h\|_2\le x^{o(1)}
     \Big(\sum_m\tau(m)|\alpha_m|^2\sum_m\tau(m)|\beta_m|^2\Big)^{1/2}
     \ll x^{o(1)}\|a\|_2\sqrt{L/j}.
\]
The last count uses at most $O(L/j)$ multiples of $j$ when the restricted interval is nonempty. We concede no saving from the arbitrary $a$ array being sampled on multiples of $i$. The first coefficient array could concentrate entirely on those multiples.

The squarefree dilation list is preserved up to signs by the scaling matrix of §2. For each prime dividing $r$ and the primitive level the action is the primitive sign, and for each prime dividing $r$ outside that level the corresponding dilation is toggled. This is the $\beta=0,1$ specialization of Kıral–Young (2.11). It holds for both even-weight slash actions and weight zero. The common lift normalization is $(I(d)/I(D))^{1/2}$, since integrating the same norm density over the smaller group multiplies the squared norm by $I(D)/I(d)$. Each dilation has coefficient $\sqrt i R_F(n/i)$ if $i\mid n$ at infinity. For the holomorphic case the factor is $i^{\kappa/2}$ times $i^{-(\kappa-1)/2}$, with no remaining growth in $\kappa$. The oldspace coefficients are $O_\eta(D^\eta)$ by the uniform orthonormal-basis statement on JEMS pp. 247–248, after applying that common normalization.

As a cross-check of the basis bound one can compute the Gram matrix directly here. For each $\ell\mid D/d$ the normalized Gram factor on absence or presence of $\ell$ in a dilation is
\[
       \begin{pmatrix}1& a_\ell\\a_\ell&1\end{pmatrix},\qquad
       a_\ell=\frac{\sqrt\ell\,\lambda_F(\ell)}{\ell+1}.
\]
Indeed if both dilations contain $\ell$, apply the unitary toggle to both. If neither does, descending the level removes the index factor $\ell+1$ in the unnormalized pairing. If exactly one does, trace that dilation down from level $m\ell$ to $m$ for $\ell\nmid m$. The left cosets in the double coset of $\operatorname{diag}(\ell,1)$ give the trace $\sqrt\ell T_\ell$ in the normalized Hecke convention, and the other dilation already has level dividing $m$. The remaining dilations commute with $T_\ell$ since their multipliers are prime to $\ell$. Division by $\ell+1$ yields this off-diagonal entry. Iteration gives the tensor product of the displayed matrices. By the prime-power Hecke recurrence and the bound $|\lambda_F(\ell^j)|\le(j+1)\ell^{j\theta}$, both reciprocal Satake roots have modulus at most $\ell^\theta$ by the radius of convergence of $(1-\lambda_F(\ell)z+z^2)^{-1}$. Thus
\[
  |a_\ell|\le\frac{\ell^\theta+\ell^{-\theta}}{\sqrt{\ell}+1/\sqrt{\ell}}<1 .
\]
The supremum over primes is strictly below one, and the inverse Gram norm is bounded by a fixed constant to the power $\omega(D)=o(\log D)$ as $D$ grows. This rules out a large cost from a nearly dependent pair of oldforms, including the prime 2.

After expanding the two oldforms and taking the absolute value of each complete arithmetic polynomial for a fixed form, the product multiplier is $\ll x^{o(1)}(d/D)\sqrt{ij}$. It may depend on the form but is independent of the two arithmetic indices. This order of operations avoids applying the large sieve to a sequence varying with $F$. The combined squared cost after division by $K^{4+O(\eta)}x^{O(\eta)}\|a\|_2^2 L$ is bounded by
\[
 \frac{d^2 i}{D^2}\left(1+\frac{\sqrt A}d\right)
                       \left(1+\frac{VL}{ijd}\right)
 \le \left(1+\frac{\sqrt A}D\right)\left(1+\frac{VL}{D}\right).
\]
The four coefficients on the left are $d^2i/D^2,di/D^2,d/(jD^2),1/(jD^2)$ on $1,\sqrt A,VL,\sqrt A VL$. The inequalities follow individually from $di\le D$ and $j\ge1$. This includes the extreme cases $i=D/d,j=1$ and $d=D$. The possible choices of levels, dilation labels and $z$ cost only divisor powers.

## 5. Continuous spectrum

There are $\tau(D)$ cusps for squarefree $D$. For two denominator labels of cusps let $H$ be the product of the primes with the same membership in the two labels and $J=D/H$. With the above scalings, (2.15)–(2.19) of the first reference give lower-left entries $c\sqrt J$ with $H\mid c$, $(c,J)=1$. The determinant condition fixes one of the two units once the other is chosen. At first index zero this is a Ramanujan sum, independently of which column contains the index. Therefore the Dirichlet series for the Fourier coefficient has the form
\[
 J^{-z}\sum_{\substack{H\mid c\\(c,J)=1}} S(0,m;c)c^{-2z}.
\]
At $w=2z$ the unrestricted local factor follows by summing $S(0,m;c)=\sum_{a\mid(c,m)}a\mu(c/a)$, giving
\[
 P_\ell=(1-\ell^{-w})\sum_{j=0}^{v_\ell(m)}\ell^{j(1-w)}.
\]
Replace $P_\ell$ by $P_\ell-1$ on $H$ and by $1$ on $J$. This computation starts at $\Re z>1$ and continues by dividing out the common factor $1/\zeta(w)$, leaving finitely many local ratios. If $\ell\mid H$ and $\ell\nmid m$, the replacement is $-\ell^{-w}$ with absolute value $1/\ell$ on the spectral line. If $\ell\mid m$ the finite series is bounded by $1+v_\ell(m)$ there. Thus the outstanding ratios, up to divisor powers and $D/\varphi(D)$, yield
\[
 \frac1{\sqrt J}\frac{(H,m)}{H}
             =\frac{(H,m)}{\sqrt{DH}} .
\]
The classical inverse-zeta bound on $\Re w=1$ costs $\ll\log(2+|\tau|)$ and the reciprocal has a zero at $w=1$. In converting JEMS (3.10) to (3.12), $|\Gamma(1/2+i\tau)|^2=\pi/\cosh(\pi\tau)$ cancels the hyperbolic factor and $|m|^{-1/2}$ cancels the index square root. This agrees with the magnitude of Pascadi (3.16) and (3.27) up to fixed constants. No exponential or growing index factor survives.

For $m=An$, $(A,D)=1$ gives $(H,m)=(H,n)$. Using $(H,n)^2\le\sum_{b\mid H,\ b\mid n}b^2$ and counting multiples up to a fixed multiple of $V$ gives $\sum_{n\asymp V}(H,n)^2\ll V H\tau(H)$. Thus the two coefficient vectors have squared norms at most $(xK)^{O(\eta)}V/D$ and $(xK)^{O(\eta)}L/D$, even though the two pairs of cusps can have different $H$. Cauchy against the arrays, integration over $|\tau|\le K$ and summation over cusps cost
\[
             \ll (xK)^{O(\eta)}K\|a\|_2\sqrt L\,\frac{\sqrt{VL}}D .
\]
The last factor is at most $(1+VL/D)^{1/2}$, so this is covered by the cuspidal upper bound. A potential failure from $A$ having many common prime factors with the level is explicitly excluded.

Summing the dyadic regular bounds against the transform from §3 is legitimate because $K^{2+O(\eta)}K^{-4}$ is summable on dyads for small enough $\eta$. The exceptional bound uses one block at $K=2$. Integrating the Fourier parameters is absolutely convergent. Restoring $C\sqrt r$ gives (M), with at most the advertised $(1+Y)^4$ and logarithms absorbed when $Y\le x^{o(1)}$. Polynomial parameter bounds give $|\log Y|\ll\log x$. The argument does not require any uniform bound on an individual oldform coefficient at the moving index.

## 6. Connecting to Poisson without changing the arrays

Use $s$ for the outer prime in the second square and $s_1,s'_1$ for the inner pair. In [the dispersion calculation (13)](moving-dispersion.md), $c=s n_1$, $C=PT$, $s\nmid r$, and $r=s_1s'_1$ before canceling repetitions. The two conditions $s\mid c$ and $se\mid c$ occur with opposite signs, each with $(r,c)=1$. The extension to $e\mid c$ takes place after all inverses of $e$ modulo $c$ have disappeared. Thus the additive phase is $\mathrm e_e(k\bar s)$ in both extensions. A remaining $\bar c\bmod e$ would invalidate this step. Here $n_1\bar c\equiv\bar s\bmod e$ before extension by $c=s n_1$ and $(n_1,e)=1$.

At fixed $r,s,e$ the coefficients from $f,h,h',s_1,s'_1$ are independent of $c,k$. Split the sign of $f\Delta$ and that of $k$ separately. On their dyadic blocks the endpoints can be included in the one-variable arrays. Smooth cutoffs equal to one on the dyads can be used for the first two slots of $W$. The factor
\[
            (C/c)\Psi_1(c/(sP))\widehat{\Psi_2}(kP/(ec))
\]
is supported on $c\asymp C$ and has uniform normalized derivative bounds of every fixed order in $c/C$ and $|k|/L$. This follows by the chain rule and Schwartz decay, even if the last argument lies near a growing truncation. The first cutoff is independent of the other labels after $s$ is fixed. The signed twist has modulus one and belongs entirely to $b_k$.

In the repeated case $s_1=s'_1$, on $(c,s_1)=1$ one has
\[
         (hs'_1-h's_1)\,\overline{s_1s'_1}
                    \equiv (h-h')\bar s_1\bmod c .
\]
Use $r=s_1$ after this cancellation. Both $D=rs$ and $D=rse$ are then squarefree in both cases by primality, distinctness of the outer labels, and $e\ll T^{1-\delta}$ in the asserted ranges. The restrictions give $(A,D)=1$ for both. No assertion $(A,c)=1$ is needed. These are exactly the hypotheses used in §§2–5.

## 7. Dyad costs and numerical check

Let $F,H$ denote the dispersion lengths, $L_0=ET$ and $Z_0=P^2T^3/E$. For $\Delta=0$, $H=o(T)$ gives equal inner primes and $h=h'$. Counting $O(P^2/E)$ pairs in the original congruence class and $O(T^2HF)$ label choices gives ratio $FH/T$ to $Z_0$. For $\Delta\ne0$, $k=0$, bound the complete sum by $(m,c)$ for $m=Af\Delta$. Summing first over $c=s n_1$ costs $O((m,s)P\tau(|m|))$. The additional estimate $\sum_{s\asymp T}(m,s)\ll T\tau(|m|)$ is valid inside the absolute bound because $m$ is independent of $s$. The prefactor is $P/(eC)$, so the ratio is $\ll x^{o(1)}FH^2/(PT)$. This is stronger than the crude separate estimate in the dispersion paper.

For nonzero frequencies, the following accounting suppresses subpower factors. Let $V$ be the scale of $|f\Delta|$ after any repetition cancellation and $L$ the scale of $|k|$. In the distinct case put $V_0=FHT$ and in the repeated case put $V_1=FH$. The limiting identities are $AV_0L_0\asymp C^2T^2$ and $AV_1L_0\asymp C^2T$ before subpower truncation. They follow from $PM\asymp x\asymp A$ and $FH\asymp PT^2/(ME)$. Thus the assumption on $Y$ is met.

| Case | Number of $r,s$ | Bound for $\sum_{r,s}\|a\|_2^2$ | Leading squared ratio before the three spectral factors |
|---|---:|---:|---:|
| Distinct | $O(T^3)$ | $T^3\min(FH^2,V)$ | $T^2L\min(FH^2,V)/P^2$ |
| Repeated | $O(T^2)$ | $T^2H^2\min(FH,V)$ | $LH^2\min(FH,V)/(P^2T)$ |

Indeed at fixed distinct primes the residues of the difference modulo $s_1,s'_1$ determine $h,h'$ since the signed ranges have width smaller than the primes. The two orders cost a constant and $f$ divides the nonzero index. For equal primes a fixed difference has multiplicity $O(H)$ and there are $O(H)$ possible differences. This gives both norm bounds. Multiplying $P/(eC)$ by $C\sqrt r\sqrt L$ from (M), using Cauchy over $r,s$ and dividing by $Z_0$ gives the last column after squaring.

The three remaining factors in the squared estimate are bounded by
\[
  (1+\sqrt A/D_{\min})(1+VL/D_{\min})
                          (1+V_i L_0/(VL))^{7/32},
\]
where $D_{\min}\asymp T^3$ or $T^2$. This uses the **smaller** level in the first two factors and the actual $r$ in the Bessel factor. Apart from subpower losses one can maximize in $L$ at $L_0$ since the first power of $L$ dominates the exponent $7/32$. Taking the length factor at its upper endpoint, the remaining $V$ dependence is a minimum times $V^{-7/32}$. It is maximized at $FH^2$ for distinct primes and $FH$ for repetitions. Only the first incurs $(T/H)^{7/32}$. This verifies both (9) and (10), including the difference in exceptional cost.

For the exponents let $d=\lambda+t$, $B=(2p+t-1)_+$, $F$ of exponent $p-d+t-\epsilon_e$ and $H$ of exponent $p+d+t-1$. The leading exponents for the last two rows after maximizing and before spectral factors are $p+d+6t-2$ and $2p+2d+4t-3$. Adding $.5-3t$ or $.5-2t$, adding $B$ in each case, and adding $(7/32)(1-p-d)$ only in the first case reproduces the manuscript's expressions. I evaluated these independently at the simultaneous upper endpoints. Each displayed function is nondecreasing on the given ranges, including when $\epsilon_e=p-.401$.

| $p,d,t,\epsilon_e$ at the upper endpoint | $\Delta=0$ | $k=0,\Delta\ne0$ | Distinct squared | Repeated squared |
|---|---:|---:|---:|---:|
| $3/7,.50023,.14901,.010$ | $-.0038471428\ldots$ | $-.3546071428\ldots$ | $-.1024410267\ldots$ | $-.3382242857\ldots$ |
| $.435,.547,.151,.026$ | $-.005$ | $-.307$ | $-.0400625$ | $-.213$ |
| $.438,.547,.156,.037$ | $-.005$ | $-.302$ | $-.01171875$ | $-.186$ |

The nonzero spectral rows must be halved as exponents for $Z/Z_0$, giving the weakest terminal spectral saving $.005859375$ on the widest layer. The zero-difference term limits the overall claim to any fixed exponent less than $.005$ there. This leaves exactly the stated room for subpower losses. Further Cauchy steps in the dispersion reduction take further square roots. The resulting arbitrary inverse-log saving in its signed discrepancy is consistent with those losses.

## 8. Scope of the verdict

The conclusion is a mixed-cusp estimate on the stated smooth family and a saving for the separated second square. The proof requires the **primitive** level for the singleton and large sieve, the **full** level and actual pair of scalings for the geometric kernel, and the unchanged auxiliary congruence prime at fixed dyad. A modulus-dependent array remaining in the spectral sum, a nonunit moving index at the level or an uncanceled repeated prime would change these checks. None appears at the specified input. This conclusion alone does not supply the combinatorial passage to every intended prime-product configuration, the signed small-factor inequality, or the Goldbach assertion.
