# Recovering the signed test from one finite list of imaginary shifts

C3 companion to [the two-point test](small-box.md), 12 December 2026. All notation and the primitive GRH input are as there. This version removes numerator differentiation from the **input**. Neither this version nor its pointwise sufficient condition is established as a ratios estimate.

## 1. Finite data and precision

For a displacement $w$ let $a=s+iw$, $b'=t-iw$, so $a+b'-1=z$ exactly. Define
$$
 U_w=\frac2N\sum_{q\in\mathcal Q} E_q(a,b';s,t),\qquad
 D_w=\frac2N\sum_{q\in\mathcal Q}q^{-z} E_q(1-b',1-a;s,t),
$$
and $d_w,k_w$ by replacing $s,t$ by $a,b'$ in $d,k_0$. Write
$$
 J(w)=\frac1{(2\pi)^2}\int_{[-T,T]^2}
 N^z V^*(s)W^*(t)\frac{2D_w-k_w U_w}{d_w}\,dx\,dy .
$$
Keep the complex integral here. We have $J(0)=0$ and $J(-w)=\overline{J(w)}$ for real $w$ by conjugation of the family and reflection of both integration variables.

Fix $r=1/32$, $n=\lceil C_B L\rceil$ for a sufficiently large constant, $h=r/(4n)$ and
$$
 c_j=\frac{(-1)^{j+1}}{j^2h^2}\frac{(n!)^2}{(n-j)!(n+j)!}\quad(1\le j\le n).
$$
Then
$$
 \tag{7}
 1+Q_N=\mathcal P_N+2\sum_{j=1}^n c_j\,\Re J(jh)+o_B(L^{-2}).
$$
In these $n$ samples, both ordinary numerator real parts equal $1/2+\eta$, both reflected real parts equal $1/2-\eta$, and all heights are at most $T+1/128$. The denominator and height box stay fixed. The sufficient signed threshold for the displayed sum with its factor 2 is $-\mathcal P_N-L^{-0.22}$, by C1 version 2. For example, $\sup_{1\le j\le n}|\Re J(jh)|=o_B(L^{-2})$ would suffice for an $o_B(1)$ error, since $\sum_j |c_j|\ll_B L^2$. A stronger pointwise sufficient condition is
$$
 \sup_{\substack{|x|,|y|\le T\\1\le j\le n}}
 \frac{|U_{jh}|+|D_{jh}|}{(1+|x|+|y|)^A}=o_B(1/(L^2\ell)).
$$
Indeed the integrable envelope of §4 in the main note is uniform in these displacements, because $z$ is unchanged.

## 2. One direction suffices

By [GWX (3.3)–(3.4)](https://arxiv.org/html/2611.18825v1#S3.SS1) applied to the exact errors, $(2D_w-k_wU_w)/d_w$ is precisely the sum of the signed errors $E_{q,0}-E_{q,1}$ with factor $2/N$. There is no singularity of this decomposition on $|w|\le r$. The determinant is
$$
 d_w=-4(2\pi)^{-1-z}\Gamma(a)\Gamma(b')\sin(\pi z/2).
$$
Neither argument of gamma approaches a pole, and $\Re z=2\eta>0$ is fixed during the displacement. The two explicit kernels are analytic on this disk. Their numerator zeta arguments are $1+z$ or $1-z$, and the reciprocal zeta arguments have real part at least $1-r$. At one the reciprocal is taken by continuation. The finite Euler corrections have no poles there. The residual product (2.1) converges locally uniformly, since its local factor minus one is a product of two differences of terms $O(p^{-1+2\eta+r})$ divided by factors bounded away from zero. The actual numerator functions are entire. All denominator $L$-functions have positive distance $\eta$ from their nontrivial zeros.

For $w$ near zero, $[w^2]$ of the actual ratio for a single character is
$$
 Y_\chi(s)Y_{\bar\chi}(t)
 -\tfrac12 L''(s,\chi)/L(s,\chi)
 -\tfrac12 L''(t,\bar\chi)/L(t,\bar\chi).
$$
Both axis derivatives of positive order vanish for the main terms since they are constant on the two axes. Hence the coefficient of the signed model is $M_q^-$, with positive sign because $i(-i)=1$. The last two single-variable terms in the preceding formula are negligible after projection.

For details, a full-line average of the factor $L''/L$ with the $N^{s-1/2}$ prefactor, either Mellin weight and signed conductor sum normalized by $2/N$ is $O_B(N^{-0.495+o(1)})$. Shift that variable to $1.005$ as in §3 of the main note. The Dirichlet coefficients of $L''/L$ are $\chi(m)(\Lambda*\Lambda+\Lambda\log)(m)$, where $*$ here denotes Dirichlet convolution. They vanish at one and have modulus at most $\log^2 m$, by nonnegativity and convolution with the constant-one function. The very same progression sum with $\log^2 m$ gives $O(\tau(q))$. The complementary full-line integral without an $L$-function is $N^{-1/2}W(1/N)$ or $N^{-1/2}V(1/N)$ by Mellin inversion, hence $O_B(N^{-1.54})$.

The unit-strip zero bound and local expansion give $|L''/L|\ll L^4(1+|x|)^2$ on the moving line, using $L''/L=Y_\chi'+Y_\chi^2$ and Cauchy on a disk of radius $\eta/2$ for $Y_\chi'$. Thus the two truncated factors are respectively
$$
 O_B(N^{-0.495+o(1)}+L^4 e^{-0.51 b e^T}),\qquad
 O_B(N^{-1.54}+e^{-0.51 b e^T}).
$$
Their product is $o_B(L^{-2})$, since $e^{-0.51 b e^T}=L^{-4.08}$. The rectangular box allows this factorization exactly. We conclude from (4) that
$$
 \tag{8} 1+Q_N=\mathcal P_N+\Re [w^2]J(w)+o_B(L^{-2}).
$$
In particular a single angular coefficient $\frac1{2\pi\rho^2}\int_0^{2\pi}e^{-2i\theta}J(\rho e^{i\theta})\,d\theta$ suffices for any $0<\rho\le r$. A radius comparable to $1/L$ costs $O(L^2)$ in an absolute estimate, while fixed radius sends one numerator a fixed distance left and may enlarge the ratios. We next avoid requiring ratios **accuracy** at any non-real displacement.

## 3. A crude disk bound with moving denominators

We require only $\sup_{|w|\le r}|J(w)|\le N^{A_B}$ for some constant $A_B$. The moving denominator deserves care. Integrating an $O(L/\eta)$ bound directly would not prove this polynomial estimate.

For a primitive nonprincipal character, GRH gives
$$
 \#\{\gamma:|\gamma-v|\le1/D_0\}\ll_B L/D_0,\qquad
 D_0=\ell/2,\qquad |v|\le T+5.
$$
Here is a proof. Take $f(x)=(\sin(D_0x)/(D_0x))^2$, with value one at zero and $\widehat f(u)=(\pi/D_0)(1-|u|/(2D_0))_+$ in the convention $e^{-iux}$. The completed logarithmic derivative gives
$$
 \begin{aligned}
 \sum_\gamma f(\gamma-v)
 &=\frac1{2\pi}\int_{\mathbb R} f(x-v)
 \left(\log(q/\pi)+\Re\psi((1/2+e+ix)/2)\right)\,dx\\
 &\quad-\frac1\pi\Re\sum_{m\ge2}
 \frac{\Lambda(m)\chi(m)}{m^{1/2+iv}}\widehat f(\log m)
 \end{aligned}
$$
where $\psi=\Gamma'/\Gamma$ and $e$ denotes parity. Indeed integrate the completed logarithmic derivative against $f((s-1/2)/i-v)$ on the boundary from $\Re s=2$ to $-1$ with ordinates avoiding zeros, using the functional equation on the left. The horizontal terms tend to zero by the local zero expansion and the quadratic height decay for each fixed $N$. Moving just the gamma and constant terms to the critical line gives the first integral. Expanding the ordinary logarithmic derivatives on the right and shifting the Fourier integrals termwise gives the second sum, with the conjugate from the left. There is no principal pole. Absolute convergence on the right justifies the initial expansion. GRH makes all summands on the left nonnegative, and $f$ is bounded below for $|x|\le 1/D_0$. The integral is $O_B(L/D_0)$ by Stirling. The prime sum stops at $e^{2D_0}=L$ and is $O(\sqrt L/D_0)$ by Chebyshev. This proves the count.

Integrate the real part of the local logarithmic derivative horizontally from $2+ix$ to $1/2+\eta+ix$. The Euler product bounds the starting logarithm, the regular part costs $O_B(L)$, and the negative log contributed by each nearby zero is at most
$$
 O(1)+\log^+\frac1{\eta+|\gamma-x|}.
$$
For $|\gamma-x|\le1/D_0$, use $O(L/D_0)$ zeros at cost $\log L+O(1)$ each. On the successive shells $j/D_0\le|\gamma-x|<(j+1)/D_0$ up to distance one, the cost is
$$
 \ll (L/D_0)\sum_{1\le j\le D_0}(1+\log(D_0/j))\ll L.
$$
The other local zeros have bounded cost, and trivial zeros stay a fixed distance away. Thus $|L(s,\chi)|^{-1}\le N^{O_B(1)}$, uniformly in the box, and similarly for $t$. This argument requires no simplicity or separation of zeros.

Polynomial growth of the numerator $L$-functions in this fixed strip follows already by partial summation using character partial sums bounded by $q$. The reciprocal zeta factors of §2 are polynomially bounded by horizontal integration of the local expansion for $(s-1)\zeta(s)$ in a fixed right half-strip under RH. The remaining zeta factors have at most the pole loss $O(L)$ times polynomial growth. Finite products at $p\mid q$ cost $N^{O(1)}$ since their individual factors and inverses are bounded here. The gamma factors grow at most polynomially in $N$ on the box. These estimates prove the asserted disk bound, using the signed-error identity of §2. In particular it holds for complex $w$ where the real parts of the numerators differ by a fixed amount. It supplies no small error estimate there.

## 4. Interpolation

For any polynomial $P$ of degree at most $2n$,
$$
 [w^2]P(w)=\sum_{j=1}^n c_j(P(jh)+P(-jh)-2P(0)).
$$
To check it, take the even part, viewed as a polynomial in $w^2$, and differentiate its Lagrange formula at zero using the nodes $0,h^2,4h^2,\ldots,n^2h^2$. The derivative of the $j$th nonzero basis polynomial is $(jh)^{-2}\prod_{1\le k\le n,\ k\ne j} k^2/(k^2-j^2)=2c_j$. The constant polynomial determines the coefficient at zero.

For $P$ the Taylor polynomial of $J$ through order $2n$, the difference $|P-J|$ is $\ll N^{A_B}4^{-2n}$ on $[-r/4,r/4]$ by Cauchy. The total error after interpolation is $\ll_B n^2N^{A_B}4^{-2n}$, which is $O_B(N^{-1})$ if $2C_B\log4>A_B+2$. Substitution in (8) proves (7). The same proof works at $T=B+\log L$, $R=\sqrt N$ with remainder $o_B(N^{-0.49})$, increasing $C_B$ if necessary.

This reduction trades the two derivatives for finitely many values, with explicit loss in the allowed accuracy. The signed finite sum still reconstructs the projected prime correlation. Its size is not controlled by the polynomial disk bound or by holomorphy alone.
