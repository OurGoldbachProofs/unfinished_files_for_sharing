RIGOROUS_PARTIAL_RESULT

# Mixed-cusp estimate for a moving index and the second dispersion square

12 December 2026. First assignment of batch 41, synthesis_audit. All five bound inputs matched. The [proposal](../scout/three-sevenths-proposal.md) has SHA-256 `90733bdf9c55972ed874bca8a8de4238948dbf6826af844c28d058779e8e7109`.

The estimate (M) holds with the stated powers for the two squarefree levels in the proposal. Sections 1–5 prove it. Sections 6–7 give the consequence **starting at the separated second square**, including both diagonals and the wider exponent range. The reduction to that square and the combinatorial use of the resulting range require separate proofs. This is a paper derivation, with no GRH or Selberg eigenvalue conjecture.

## 1. Statement and sources

Let $r,u$ be coprime positive integers with $D=ru$ squarefree, $r>1$, and let $A$ be a positive integer coprime to $D$. Let $V,L,C\ge1$. All these parameters are polynomially bounded in $x$. Use arbitrary complex arrays $a_n,b_k$ on positive indices, $|b_k|\le1$, and a smooth weight $W$ supported inside a fixed compact box in $(0,\infty)^3$. Write $M_{15}$ for the maximum sup norm of its partial derivatives of total order at most 15, including order zero. Use
\[
 S(m,n;c)=\sum_{\xi\bmod c}^{*}e((m\xi+n\bar\xi)/c),
 \qquad Y=\frac{4\pi\sqrt{AVL}}{C\sqrt r},\qquad \theta=7/64.
\]
Suppose $Y\le x^{o(1)}$. For either sign,
\[
\begin{aligned}
 &\left|\sum_{n,k}a_n b_k
     \sum_{\substack{u\mid c\\(c,r)=1}}
       W(n/V,k/L,c/C)\,S(A n\bar r,\pm k;c)\right|\\
 &\quad\ll x^{o(1)}M_{15}\, C\sqrt r\,\|a\|_2\sqrt L
       \left(1+\frac{\sqrt A}{D}\right)^{1/2}
       \left(1+\frac{VL}{D}\right)^{1/2}
       \left(1+\frac{C^2r}{AVL}\right)^\theta . \tag{M}
\end{aligned}
\]
Here $x^{o(1)}$ allows $O_\eta(x^\eta)$ for every fixed $\eta>0$ with fixed polynomial parameter bounds. The proof below also gives $O_\eta(x^\eta(1+Y)^4)$ in place of that subpower. This permits fixed sufficiently small losses in frequency truncations. The arrays may depend on every fixed parameter of the block. Their product may not carry an arbitrary dependence on the running modulus $c$. No coprimality between $n,k$ and $A,D$ is imposed.

The method adapts [Lin, §4 (Sp.1)–(Sp.15)](https://zenodo.org/records/24635812/files/SpectralFiveElevenths_UnconditionalTruncatedGoldbach.pdf#page=14), especially extracting the large unramified index **before** combining the two remaining Hecke sequences. The same-cusp assertion alone would not imply (M). I use the following spectral inputs.

* [Kıral–Young, §§2.2–2.3](https://arxiv.org/pdf/1710.00914v1#page=4), here called KY, gives the exact scaling, action on oldforms and double-coset evaluation. [Their JEMS paper, Theorem 3.5 and §§3.4–3.5](https://ems.press/content/serial-article-files/32518#page=9) gives the two-sign trace formula and oldspace conventions.
* [Pascadi v3, §§3.2–3.4, Lemma B, Theorem C, Proposition E, Lemmas G and H](https://arxiv.org/pdf/2404.04239v3#page=13) gives the mixed trace formula and the fixed-index and large-sieve bounds in compatible normalizations. See also [Topacogullari, Theorem 2.6 and Lemma 2.7](https://arxiv.org/pdf/1512.05770v2#page=9) with character conductor 1.
* [Blomer–Harcos–Michel, pp. 703–704, (2.2), (2.5), (2.7)–(2.10)](https://numdam.org/item/10.1016/j.ansens.2007.05.003.pdf#page=7) gives the newform Hecke laws, spectral gap and transform conventions.

## 2. Exact geometry and Bessel parameter

Choose $\sigma_\infty=I$ and, for $r r'-u b=1$, choose
\[
 \sigma_{1/u}=\begin{pmatrix}1&b\\u&rr'\end{pmatrix}
             \begin{pmatrix}\sqrt r&0\\0&1/\sqrt r\end{pmatrix}.
\]
This is the normalized Atkin–Lehner operator $W_r$. In KY (2.9) and (2.13)–(2.14) their pair $(r,s)$ is $(u,r)$ here. The moduli are exactly $\gamma=c\sqrt r$ with $u\mid c$ and $(c,r)=1$ and
\[
 S_{\infty,1/u}(m,n;c\sqrt r)=S(\bar r m,n;c).
\]
For example the top left, lower left and bottom right entries of a representative in $\Gamma_0(D)\sigma_{1/u}$ are $a\sqrt r,c\sqrt r,d\sqrt r$ with $rad\equiv1\bmod c$. The phase is $(ma+nd)/c$, consistent with summing $a=\bar r\,\bar d$ over units $d$. There is no modulus-dependent additive phase. The cusps are inequivalent since $r>1$.

Put $\alpha=n/V$, $\beta=k/L$, $\zeta=4\pi\sqrt{Ank}/\gamma$. For $z=\zeta/Y$ use
\[
 F(\alpha,\beta,z)=\frac{\sqrt{\alpha\beta}}{z}\,
      W\left(\alpha,\beta,\frac{\sqrt{\alpha\beta}}{z}\right),\qquad
 \phi_{\xi,\xi'}(\zeta)=\iint F(\alpha,\beta,\zeta/Y)
                          e(-\alpha\xi-\beta\xi')\,d\alpha\,d\beta .
\]
The factor in front of $W$ equals $c/C$. Fourier inversion therefore leaves $C\sqrt r$ outside the trace formula with summand $S_{\infty,1/u}(An,\pm k;\gamma)\phi(\zeta)/\gamma$. The new phases are separate and of modulus one. Retain the original proportional ranges of $n,k$. The functions have support $\zeta\asymp Y$ and
\[
 \max_{j\le5}Y^j\|\phi^{(j)}\|_\infty
  \ll M_{15}(1+|\xi|)^{-3}(1+|\xi'|)^{-3}=:\mathcal A .
\]
This follows by differentiating on a fixed compact set and integrating by parts three times in each Fourier variable when needed.

Here are sufficient transform bounds, including the small spectral-parameter limits. For regular Maass and continuous parameters $T=|\tau|$ and holomorphic weights $T=\kappa$, the transforms of KY (3.18)–(3.20) after this substitution are
\[
 \ll \mathcal A(1+|\log Y|)
        \min\{1,((1+Y)/(1+T))^4\}. \tag{1}
\]
Indeed the integral against $e^{-wy}\phi(y)\,dy/y$, $\Re w\ge0$, is bounded by $\mathcal A\min(1,(Y|w|)^{-1})$ by one integration by parts. Integer-order $J$ is bounded. For the positive-sign regular kernel use
\[
 \frac{i(J_{2i\tau}(y)-J_{-2i\tau}(y))}{2\sinh(\pi\tau)}
       =\frac{K_{2i\tau}(iy)+K_{2i\tau}(-iy)}{\pi}.
\]
In the $K$ integral the boundary values give $w=\pm i\cosh v$. For the other sign, shift the $K$ integral to $v+i\pi/2$ for $\tau\ge0$. This costs $\cosh(\pi\tau)e^{-\pi\tau}\le1$ and gives $w=i\sinh v$. The shift first to height below $\pi/2$ and the right half-plane limits are justified after integration in $y$ by the preceding bound, since $|\cosh(v+i\omega)|\ge|\sinh v|$. The resulting majorants in $v$ integrate to $O(1+|\log Y|)$. For $T>1$ transfer the Bessel operator $(y\partial_y)^2\pm y^2$ twice to the test function in $dy/y$. Its eigenvalue on the respective kernel is $(\kappa-1)^2$ or $-4\tau^2$. The new first-derivative bound is $O((1+Y)^4\mathcal A)$, giving (1). This proof uses only the standard integral and connection formulas as in Lin §4.3.

For exceptional Maass parameters $\tau=\pm i\lambda$, $0<\lambda\le\theta$, both transforms are bounded by
\[
 \ll \mathcal A(1+|\log Y|)(1+Y^{-2\theta}). \tag{2}
\]
For $y\le1$ the $K$ integral split at $\log(2/y)$ gives $O((1+|\log y|)y^{-2\lambda})$. For $J$ divide the order difference by $\sin(\pi\lambda)$ using an order derivative on $[-2\lambda,2\lambda]$. The convergent series gives the same bound uniformly down to zero. For $y\ge1$ the $K$ integral and the order derivative in Schläfli's formula for $J$ are bounded uniformly, since the nonoscillatory derivative integral is dominated by a constant times $\int_0^\infty(1+v)e^{2\theta v-\sinh v}dv$. The scale in (2) is the original geometric scale throughout.

## 3. The cuspidal sums at primitive level

Use Petersson norm with measure $y^{\kappa-2}dx\,dy$, with $\kappa=0$ for Maass forms. Write $R_F(n)$ for the coefficient of $\sqrt y K_{i\tau}(2\pi|n|y)e(nx)$ on the Maass side. For holomorphic forms put
\[
 R_F(n)=\left(\frac{(\kappa-1)!}{(4\pi)^{\kappa-1}}\right)^{1/2}
           n^{-(\kappa-1)/2}\psi_F(n)
\]
where $\psi_F(n)$ multiplies $e(nz)$. With these choices the Maass pairing carries $1/\cosh(\pi\tau)$ and the holomorphic pairing has no further weight apart from the transform, fixed constants and phases. Indeed $W_{0,i\tau}(4\pi|n|y)=2\sqrt{|n|y}K_{i\tau}(2\pi|n|y)$ in the JEMS normalization. These are the quadratic weights of Pascadi (3.25)–(3.26) and Lemmas G and H. Use a real-valued parity basis on the Maass side. Negative Fourier indices at infinity introduce only a parity sign there. Complex conjugation of a column is harmless in the bounds below. Holomorphic forms arise only for the positive sign.

Let $d\mid D$ and take a primitive newform $F$ of level $d$ with norm one there. At positive indices $R_F(n)=R_F(1)\lambda_F(n)$. The Hecke law in the preceding sources, valid at **all** indices for newforms with trivial nebentypus, gives
\[
 \lambda_F(i)\lambda_F(j)
    =\sum_{\substack{v\mid(i,j)\\(v,d)=1}}\lambda_F(ij/v^2).
\]
The eigenvalues are real. For example, at a prime dividing the squarefree level the eigenvalue is real by the Atkin–Lehner relation, and the unramified operators are self-adjoint. Since $(A,d)=1$ we have
\[
 \lambda_F(A m)=\sum_{z\mid(A,m)}
             \mu(z)\lambda_F(A/z)\lambda_F(m/z). \tag{3}
\]
In fact the coefficient of $\lambda_F(Am/h^2)$ after expanding the right side is $\sum_{z\mid h}\mu(z)$ for $h\mid(A,m)$.

To handle dilations let $i,j\mid D/d$, independently. After restricting to $i\mid n$, $j\mid k$ and using (3) at $m=n/i$, fix $z\mid A$ and set $\alpha_l=a_{izl}$, $\beta_v=b_{jv}$ including the independent Fourier phases. Conjugate a sequence if the column requires it. The part of the product remaining after extraction of $\lambda_F(A/z)$ is
\[
 \sum_h D_h\lambda_F(h),\qquad
 D_h=\sum_{\substack{w\ge1\\(w,d)=1}}
          \ \sum_{l'v'=h}\alpha_{wl'}\beta_{wv'} .
\]
It has support $h\ll VL/(ijz)$. For fixed $w$, Cauchy using at most $\tau(h)$ factorizations gives the square norm bound $x^{o(1)}\|\alpha_{w\cdot}\|_2^2\|\beta_{w\cdot}\|_2^2$. Sum the norms by the triangle inequality and use Cauchy over $w$. This gives
\[
 \|D_h\|_2
 \le x^{o(1)}
 \left(\sum_l \tau(l)|\alpha_l|^2\right)^{1/2}
 \left(\sum_v \tau(v)|\beta_v|^2\right)^{1/2}
 \le x^{o(1)}\|a\|_2\sqrt{L/j}. \tag{4}
\]
For the last bound a nonempty block has $L/j\gg1$, and the $j$-multiples have cardinality $O(L/j)$. There is no density saving assumed for the arbitrary first sequence.

For a spectral cutoff $K\ge2$, write $w_F=|R_F(1)|^2/\cosh(\pi\tau_F)$ for Maass forms and $w_F=|R_F(1)|^2$ for holomorphic forms. Take absolute values form by form and use Cauchy. The two resulting estimates are
\[
 \begin{aligned}
 \sum_F w_F|\lambda_F(A/z)|^2
 &\ll_\eta (xK)^\eta(K^2+\sqrt A/d),\\
 \sum_F w_F\left|\sum_h D_h\lambda_F(h)\right|^2
 &\ll_\eta (xK)^\eta(K^2+VL/(ijd))\|D_h\|_2^2 .
 \end{aligned} \tag{5}
\]
Here and below $\eta>0$ can be taken arbitrarily small. In the first line embed the primitive nonnegative sum at level $d$ into the full spectrum at that level and use the singleton estimate of Lemma G at infinity. Its gcd factor is 1 since $(A/z,d)=1$ and $\mu(\infty)=1/d$ in the cusp notation. In the second line embed the corresponding nonnegative square and use Lemma H at infinity on dyads, absorbing logarithmically many intervals. The indices $h$ need not be coprime to $d$. Both bounds apply to the exceptional subfamily with $K=2$ since the inequalities include $|\tau_F|\le K$. For holomorphic forms the cutoff is on the weight. The coefficient $D_h$ is independent of $F$, essential for (5).

## 4. Restoring the level at the other cusp

Let $I(q)=q\prod_{\ell\mid q}(1+1/\ell)$ over primes. On lifting $F$ to level $D$ the normalization is $(I(d)/I(D))^{1/2}$. The [orthonormal basis statement on JEMS pp. 247–248](https://ems.press/content/serial-article-files/32518#page=11), using Blomer–Milićević, expresses each member of its oldspace as that common normalization times a combination of $F|i=i^{\kappa/2}F(iz)$ with $i\mid D/d$ and coefficients $O_\eta(D^\eta)$. The number of basis elements and the number of terms per element are divisor bounded. At infinity the normalized Fourier coefficient of this dilation at $n$ is $\sqrt i\,R_F(n/i)$ if $i\mid n$ and zero otherwise. This follows directly from the two definitions of $R_F$.

By KY Lemma 2.5, (2.11), or [JEMS Lemma 3.7](https://ems.press/content/serial-article-files/32518#page=12), applying $W_r$ permutes this dilation list up to signs. For squarefree level, at $\ell\mid r$ with $\ell\mid d$ the action has the primitive sign. At $\ell\mid r$ with $\ell\mid D/d$ it toggles membership of $\ell$ in the dilation divisor. Thus the coefficient at $1/u$ is a combination with the same bounds and the same primitive form. This applies to both parities and to the even-weight slash action. Either column can therefore be estimated as a dilation evaluated at infinity.

After expansion, call the two dilation divisors $i$ on the $An$ side and $j$ on the $k$ side. The test $i\mid An$ is exactly $i\mid n$. The multiplier in their product is bounded by $x^{o(1)}(d/D)\sqrt{ij}$. The oldspace coefficients can vary with $F$ and the weight. Bound their moduli **outside the inner arithmetic polynomial for each form**, before (5). The reindexed sequences in (4) then remain independent of $F$. All $d,i,j,z$ and basis choices cost only divisor factors after summing.

Using (4) and (5), after removing $\|a\|_2^2 L$ and $K^{4+O(\eta)}x^{O(\eta)}$ the remaining squared cost is at most a constant times
\[
 \frac{d^2 i}{D^2}
 \left(1+\frac{\sqrt A}{d}\right)
 \left(1+\frac{VL}{ijd}\right)
 \ \le\
 \left(1+\frac{\sqrt A}{D}\right)
 \left(1+\frac{VL}{D}\right). \tag{6}
\]
Indeed $di\le D$, $d/j\le D$, $j\ge1$ control the four terms separately. The permutation on the second column has caused no additional power loss. This also covers $d=D$.

## 5. Continuous spectrum and summation

One can avoid a change of Eisenstein basis here. Squarefreeness of $D$ means every cusp is equivalent to $1/d$ for exactly one $d\mid D$, by Pascadi (3.5). Use the Atkin–Lehner scaling at each such cusp, with the identity at infinity. In the notation of Pascadi (3.16), let
\[
 \Phi_{\mathfrak a\mathfrak b}(m,z)
   =\sum_{\gamma\in\mathcal C_{\mathfrak a\mathfrak b}}
       \gamma^{-2z} S_{\mathfrak a\mathfrak b}(0,m;\gamma).
\]
In KY Theorem 2.7, take $H$ to be the product of primes where the two cusp denominators agree in divisibility, and $J=D/H$ the product where they differ. Thus $H=pq$ and $J=uv$ in the notation of that theorem. For the trivial character every character factor on the allowed support is one. Equations (2.15)–(2.16) give
\[
 \Phi_{\mathfrak a\mathfrak b}(m,z)=J^{-z}
       \sum_{\substack{H\mid c\\(c,J)=1}}\frac{S(0,m;c)}{c^{2z}} .
\]
This also gives the same answer for $-m$. At infinity one may use $1/D$ since the scaling there differs from the identity by a group element.

Initially $\Re z>1$. Put $w=2z$. At $\ell\nmid D$ the Euler factor is
\[
 P_\ell=(1-\ell^{-w})\sum_{j=0}^{v_\ell(m)}\ell^{j(1-w)}
\]
by the Ramanujan sum formula. At $\ell\mid H$ the factor is $P_\ell-1$ and at $\ell\mid J$ it is 1. Extract $1/\zeta(w)$, leaving finitely many local factors, then continue to $w=1+2i\tau$. At $\ell\mid H$ with $\ell\nmid m$, the local factor $P_\ell-1$ is $-\ell^{-w}$, giving a saving $1/\ell$. At primes dividing $m$ the local sum costs at most a fixed constant times $1+v_\ell(m)$. The reciprocals $(1-\ell^{-w})^{-1}$ at primes of $D$ cost at most $D/\phi(D)$. With the classical bound $1/\zeta(1+2i\tau)\ll\log(2+|\tau|)$, interpreted by continuity at zero, this proves for $|\tau|\le K$
\[
 |\Phi_{\mathfrak a\mathfrak b}(m,1/2+i\tau)|
 \ll_\eta (xK)^\eta\,\frac{(H,m)}{\sqrt{DH}}. \tag{7}
\]
These are the coefficients in Pascadi (3.27) up to unit index powers, conjugation and absolute constants. Equivalently, KY JEMS (3.10)–(3.12) gives the same absolute values up to a constant using $|\Gamma(1/2+i\tau)|^2=\pi/\cosh(\pi\tau)$. In particular there is no positive exponential in the spectral parameter.

For $m=An$, $(H,A)=1$ and
\[
 \sum_{n\asymp V}(H,n)^2
 \le\sum_{b\mid H}b^2\lfloor c_0 V/b\rfloor
 \ll V H\tau(H).
\]
Here $c_0$ is a fixed upper support constant. Thus the two coefficient vectors in (7) have squared norms $\ll_\eta (xK)^{O(\eta)}V/D$ and $\ll_\eta (xK)^{O(\eta)}L/D$ on the respective ranges, with possibly different $H$ for the two columns. By Cauchy, integration to $K$ and summation over divisor-many cusps, the continuous cost is bounded by
\[
 \ll_\eta (xK)^{O(\eta)}K\|a\|_2\sqrt L\,\frac{\sqrt{VL}}{D}.
\]
This fits (6) after taking square roots. The argument works with either placement of conjugates or the negative sign.

For the regular spectra sum in dyadic cutoffs $K$ starting at 2. The bounds preceding the transforms cost $K^{2+O(\eta)}$ times the arithmetic right side of (M) without $C\sqrt r$ or the exceptional factor. Multiply by (1) and sum, at cost at most $O_\eta((1+Y)^4)$ and logarithms for small $\eta$. The exceptional spectrum uses only $K=2$ and (2), giving $(1+C^2r/(AVL))^\theta$ up to constants and logarithms. Integrate in $\xi,\xi'$ using the displayed bound for $\mathcal A$ and restore $C\sqrt r$. This proves (M).

## 6. Application to the second square

In this section $Q$ is the size of the original $q$, $T$ the size of the modulus primes, $e\asymp E$ the auxiliary prime, $P$ the first bilinear length, $M=x/P$, $A\asymp x$. Use the [proposal, §§2–3](../scout/three-sevenths-proposal.md), with the following precise hypotheses for this step. Put
\[
 F\asymp P/(QE),\quad H\asymp QT^2/M,\quad
 C=PT,\quad L_0=ET,\quad Z_0=P^2T^3/E .
\]
Allow subpower enlargements of $H,L_0$ and subpower costs in the separated weights. Here $F,H\ge1$, $H=o(T)$, and $s,s_1,s_1'$ are primes $\asymp T$ with $s\ne s_1,s_1'$, all coprime to $Ae$, and $(A,e)=1$. Take $0<|f|\ll F$, $0<|h|,|h'|\ll H$.

The required input after expansion and Poisson is, up to sign changes, a sum over these variables with prefactor $P/(eC)$, modulus condition $s\mid c$, $(c,r)=1$ minus the same sum with $se\mid c$, additive twist $e(k\bar s/e)$, and Kloosterman entry $S(A f\Delta\bar r,k;c)$. The notation $e(\cdot)$ denotes the exponential even though the auxiliary prime is also denoted by $e$. Here
\[
 (r,\Delta)=
 \begin{cases}
 (s_1s_1',hs_1'-h's_1),&s_1\ne s_1',\\
 (s_1,h-h'),&s_1=s_1'.
 \end{cases}
\]
The second line cancels the common $s_1$ in numerator and denominator of the unit phase. In each case the two levels $rs,rse$ are squarefree. At fixed $r,s$ the first array collects coefficients on $f,h,h',s_1,s_1'$ of subpower size. The second contains the displayed twist and any other bounded $k$-weight independent of those labels. Require the remaining weight on $n=|f\Delta|, |k|, c$ to be smooth as in (M). These conditions allow a superposition with subpower total cost. In particular a transformed factor $\widehat\Psi(kP/(ec))$ has the required derivatives by Schwartz decay on proportional boxes. The denominator $1/c$ from Poisson is handled by putting $C/c$ in the smooth weight. Take $|k|\ll L_0$ up to the truncation loss. A smooth Poisson tail beyond $L_0x^\delta$ costs arbitrarily small powers for fixed $\delta>0$ by repeated integration by parts.

**Zero terms.** For $\Delta=0$ necessarily $s_1=s_1'$ and $h=h'$ by primality and $H=o(T)$. Use the original square before Poisson, with at most $O(P^2/E)$ choices of $n_1,n_2$ by $n_1\equiv n_2\bmod e$ and $P\gg E$. The cost is
\[
 \ll x^{o(1)}T^2HF P^2/E,\qquad \text{ratio to }Z_0\ \ll x^{o(1)} FH/T .
\]
For $k=0$, $\Delta\ne0$ put $m=A f\Delta$. By $|S(m\bar r,0;c)|\le(m,c)$, writing $c=s n_1$, the modulus sum costs $\ll (m,s)P\tau(|m|)$. Indeed $(m,s n_1)\le(m,s)(m,n_1)$, and summing the latter gcd by divisors suffices. For fixed $f,h,h',s_1,s_1'$ the integer $m$ is independent of $s$. Hence $\sum_{s\asymp T}(m,s)\ll T\tau(|m|)$ even on all integer labels. Bounding the two level sums separately and counting at most $O(T^2)$ ordered pairs $s_1,s_1'$ gives
\[
 \ll x^{o(1)}\frac{P}{EC}T^2FH^2\,TP,\qquad
 \text{ratio to }Z_0\ \ll x^{o(1)} \frac{FH^2}{PT}. \tag{8}
\]

**Distinct primes and nonzero frequencies.** Split signs and dyadic blocks $n\asymp V\ll V_0=FHT$, $|k|\asymp L\ll L_0$. For fixed $r,s$ there are at most two orders of its two prime factors. For a given order, $\Delta$ determines $h,h'$ by reduction modulo $s_1,s_1'$ since the allowed intervals have length smaller than either prime. The nonzero $f$ is a signed divisor of $n$. Hence each coefficient has size at most $x^{o(1)}$. The support has size $O(\min(FH^2,V))$ per pair $r,s$, so
\[
 \sum_{r,s}\|a\|_2^2\ll x^{o(1)}T^3\min(FH^2,V).
\]
We have $A V_0 L_0\asymp C^2T^2$ before the truncation losses. Apply (M) with $D\gg T^3$, multiply by $P/(EC)$ and use Cauchy over $O(T^3)$ choices of $r,s$. The squared ratio to $Z_0$ is at most
\[
 x^{o(1)}
 \frac{T^2L\min(FH^2,V)}{P^2}
 \left(1+\frac{\sqrt A}{T^3}\right)
 \left(1+\frac{VL}{T^3}\right)
 \left(1+\frac{V_0 L_0}{VL}\right)^{7/32}.
\]
The $L$-dependence is increasing. Bound the middle length factor at $V_0,L_0$ and maximize the norm times the exceptional factor at $V=FH^2$, using $7/32<1$. The resulting bound is
\[
 x^{o(1)}\frac{T^3 E F H^2}{P^2}
 \left(1+\frac{\sqrt A}{T^3}\right)
 \left(1+\frac{V_0L_0}{T^3}\right)(T/H)^{7/32}. \tag{9}
\]

**Repeated prime and nonzero frequencies.** Now $V_1=FH$, $A V_1 L_0\asymp C^2T$, $r\asymp T$, $D\gg T^2$. At a given nonzero difference $h-h'$ at most $O(H)$ pairs occur. Each $f$ is still a signed divisor. Thus
\[
 \sum_{r,s}\|a\|_2^2\ll x^{o(1)}T^2 H^2\min(FH,V).
\]
There are $O(T^2)$ choices of $r,s$. In the squared ratio the leading factor is now $L H^2\min(FH,V)/(P^2T)$. The maximum with the exceptional factor occurs at $V=V_1,L=L_0$, where this latter factor is bounded. The squared ratio is at most
\[
 x^{o(1)}\frac{E F H^3}{P^2}
 \left(1+\frac{\sqrt A}{T^2}\right)
 \left(1+\frac{V_1 L_0}{T^2}\right). \tag{10}
\]

## 7. Exponents and consumer

Write $p,\lambda,t,\epsilon_e$ for the exponents of $P,Q,T,E$. Now $d=\lambda+t$ is the total modulus exponent. Write $f_*=p-d+t-\epsilon_e$ and $h_*=p+d+t-1$ for the exponents of $F,H$. The two length losses in (9) and (10) both have exponent $B=(2p+t-1)_+$. In our ranges $3t<.5$ and $h_*<t$. Dropping subpower errors, the four relative exponents are
\[
\begin{array}{c|l}
 \Delta=0 &2p+t-\epsilon_e-1\\
 k=0,\ \Delta\ne0 &2p+d+2t-\epsilon_e-2\\
 \text{distinct primes, squared ratio (9)}
   &p+d+3t-1.5+B+\tfrac7{32}(1-p-d)\\
 \text{repeated prime, squared ratio (10)}
   &2p+2d+2t-2.5+B .
\end{array}
\]
In particular the exceptional multiplier in the third row is based on $T/H$, with exponent $1-p-d$. The last row has no such multiplier.

The following are upper endpoints rounded towards zero. For the first range use the proposal at $p=3/7$, $\epsilon_e=.010$, $\lambda\in[.35120,.35122]$, $t\in[.149,.14901]$. For the next two use $t\ge.14868$, $.500001\le d\le.547$ and $p\ge.5-t/2-.00002$.

| Additional restrictions | $\Delta=0$ | $k=0,\ \Delta\ne0$ | (9) squared | (10) squared |
|---|---:|---:|---:|---:|
| Proposal | $-.00384714$ | $-.35460714$ | $-.10244102$ | $-.33822428$ |
| $t\le.151,\ p\le.435,\ \epsilon_e=.026$ | $-.005$ | $-.307$ | $-.0400625$ | $-.213$ |
| $t\le.156,\ p\le.438,\ \epsilon_e=p-.401$ | $-.005$ | $-.302$ | $-.01171875$ | $-.186$ |

The exponents are nondecreasing in the indicated free variables even after the subtraction in the third row. Thus simultaneous upper endpoints give upper bounds. In the second range $f_*\in[.00132,.059999]$, $h_*\in[.074321,t-.018]$. In the last range choose $E=P x^{-.401}$ at the dyad, so $\epsilon_e\in[.02098,.037]$, $f_*=.401+t-d\in[.00268,.056999]$, $h_*\in[.074321,t-.015]$. The prime $e$ stays fixed within the dyad. No subdivision based on individual values of $n$ is needed.

For the last range the worst nonsquared exponent from (9) is $-.005859375$. Thus in both larger ranges, including all zero terms and summing dyadic blocks,
\[
                Z\ll_\eta Z_0 x^{-\eta}\qquad(0<\eta<.005).
\]
For the initial proposal any fixed $0<\eta<.00384714$ works. The strict inequalities reserve room for all subpower losses.

I checked the input interface in [the parallel dispersion deduction, (9) and (12)–(13)](moving-dispersion.md). Its $X_2$ is $Z_0$ here. Its complete sum agrees by inversion of the unit variable. Its coefficient $\xi(h,s_1)\overline{\xi(h',s_1')}$ has the required independence of $k,c$. After Poisson the twist is independent of $c$ and the extension to $e\mid c$ used in the two level sums is identical. Its remaining smooth weight is $(C/c)\Psi_1(c/(sP))\widehat\Psi_2(kP/(ec))$ and satisfies the scaled derivative conditions uniformly, with the $n$ restriction put directly into the array. Therefore this proves the required terminal bound for that square. **Taking that separate reduction as input**, the bilinear discrepancy (2) there saves arbitrary powers of $\log x$ under its stated hypotheses, including its independent arrays and the roughness and character bounds on the $P$ sequence. Here only the largest two ranges employ the floor $.0676$ of that reduction. A transfer to a prime-factor partition must still verify those hypotheses on its own blocks.

## Source identifiers

The links above point to the papers used in the argument. SHA-256 values from the PDFs checked here are recorded for reproducibility.

| Source | SHA-256 |
|---|---|
| Lin, local extraction, source PDF | `fd46fa5dc8fb7bd24a5654e775c4efe2c0e7b84145c228f2868e741b9e4c4567` |
| KY, local extraction, source PDF | `b2ebf4bbfbf68d8e8f16d775fd882e04697a0b06a51f6cbc8be355cfec539d0d` |
| Pascadi v3, local extraction, source PDF | `8b7466f5df8ceb6ce7fef2e37fc03b990ca37b8e70906ec92568ac5a2f7487a8` |
| KY, JEMS | `01f97dc675efa51be4641410d4c89ea83e74272c6ffae09218e3f162c77b7a4e` |
| Blomer–Harcos–Michel | `7a07387f1f9da1dcd20d9dda329d0ee02d6d8df5aa3af885227545cbc4149fb5` |
| Topacogullari, additive divisor problem | `e8fbdac17f0d84d0c99675498977957cfd73db73b5b87ce667a364326dd04388` |
