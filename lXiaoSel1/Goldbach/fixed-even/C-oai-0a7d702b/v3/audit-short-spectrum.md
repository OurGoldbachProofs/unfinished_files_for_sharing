# Independent audit of the short-spectrum parity reduction

12 December 2026. Reviewer lean_check. The frozen source [short-spectrum.md](short-spectrum.md) has SHA-256 01a3cf0cefe5c7f4947922b016c120739f29287d638ebb0d63b8b5e6212499ef, matching audit-01.json. The author is /root. This review covers the mathematical implication only. The source was left unchanged.

**Verdict.** The two stated sufficient conditions follow under Dirichlet GRH for the primitive inducing characters, including RH at conductor one. I found no defect in the sign, normalization, convergence, or uniform error budgets. The signed lower bound (G), its power-scale variant, and the Goldbach conclusion without that extra input all remain open in this argument. This review gives no Lean acceptance or priority verdict.

## 1. Independent Fourier and Mellin check

Using the positive-sign Fourier transform of $g$, multiplication by $e^{\sigma y/2}$ moves its Fourier argument to $v-i\sigma/2$. For $|b|<\pi/4$ the integral of $|h(v+ib)|$ is finite, and the vertical ends of the translating rectangles vanish for each fixed $y$. Real evenness follows by conjugation and changing $v$ to $-v$. The bound at $b=0.77$ gives $g(y)^2\ll e^{-1.54|y|}$. Taking $b$ arbitrarily close to $\pi/4$ proves the claimed open strip for $M$. Also $g(0)>0$ and continuity makes both normalizing moments strictly positive.

The product formula has factor $1/(2\pi)$. The identity
$$
\cosh(2v)+\cosh(2t-2v)=2\cosh t\cosh(2v-t)
$$
gives a bound $C(\cos\sigma\cosh t)^{-1/2}\exp(-2\cos\sigma\cosh t)$ on compact substrips. This retains the full coefficient $\cos(1)$ on the critical line for the shifted moment in $V^*$. At the right contour, $\Re(s+1-1/2)=1.52<\pi/2$, so the same argument gives positive uniform decay throughout the rectangle.

Direct substitution $x=ae^y$ gives precisely the factor $a^{s-1}/M(1/2)$ and $W^*(2)=1/2$. Thus $W^*(1)=1$ and $V^*(1)=1/2$. More specifically, both weights are $O(x^{1.04})$ at zero. At infinity $W=O(x^{-2.04})$ and $V=O(x^{-1.04})$. These stronger exponents matter: a bound only of order $x^{-1.02}$ would not justify absolute Mellin integration at $1.02$. The stated choice of $b$ supplies the missing margin. Absolute convergence also holds after multiplication by the logarithmic weights in the arithmetic sums. For Mellin inversion the logarithmic-coordinate function and its transform on the line are integrable, and the function is continuous.

## 2. Arithmetic identity and prime powers

For a unit pair the character sum is $\varphi(N)$ when $-m\equiv n\pmod N$ and zero otherwise. Nonunits vanish. The two square-root normalizations and outer factor yield $2\varphi(N)/N^2$. Averaging the term with its transposition converts $(1-m/N)$ into $(2-(m+n)/N)/2$. Taking the real part does not change the resulting real sum. The ordered-pair convention, including $m=n$, is preserved.

The coefficients for $k=(m+n)/N=1,2,3,\ldots$ are $1,0,-1,\ldots$. For the upper bound one may discard $k\ge3$ before extending the $k=1$ sum to all positive pairs. Extending the nonunit terms before this step would require care. On $k=1$ the number of ordered pairs with at least one proper prime power is at most $2\sum_{2\le j\le\log_2 N} N^{1/j}=O(\sqrt N\log N)$. Multiplication by $\Vert W\Vert_\infty^2 L^2\varphi(N)/N^2$ gives $O(N^{-1/2}L^3)$. No estimate on the prime powers on the negative lines is needed.

## 3. Contour justification including uniformity

Here is a direct justification of the local estimates in the frozen proof. It avoids any zero-spacing assumption. Use $F(s)=L(s,\psi)$ for a primitive nonprincipal character of conductor $d$ and $F(s)=(s-1)\zeta(s)$ at conductor one. For the former $A(x)=\sum_{n\le x}\psi(n)$ is periodic, bounded by $d$, and has period mean $a_0$. Hence $B(x)=\int_1^x(A(v)-a_0)\,dv$ is $O(d^2)$. Two partial summations give
$$
 L(s,\psi)=a_0+s(s+1)\int_1^\infty B(x)x^{-s-2}\,dx,\qquad \Re s>-1.
$$
For zeta, separate $\lfloor x\rfloor=x-\{x\}$, giving $s/(s-1)$ plus the analogous formula for mean $-1/2$ and a bounded primitive. Both disk suprema on $|s-(2+it)|\le 2.9$ are polynomial in $d(2+|t|)$, and the Euler product bounds $|F(2+it)|$ below by $1/\zeta(2)$.

Write $D=\log(2d(2+|t|))$. Jensen's formula gives $O(D)$ zeros counted with multiplicity in radius $2.7$, since the outer radius is fixed and larger. This includes each critical-strip zero with $|\gamma-t|\le1$. For a radius $r\in(2.5,2.6)$ missing all zeros, divide $F(2+it+z)$ by the disk Blaschke factors $r(z-\alpha)/(r^2-\overline{\alpha}z)$ for the zeros inside $r$. The quotient has a holomorphic logarithm, the same boundary modulus as $F$ and at least its original central modulus. Subtract the value of this logarithm at the center. Borel–Carathéodory and Cauchy's bound give derivative $O(D)$ for $|z|\le2.25$. Each removed factor has logarithmic derivative $1/(z-\alpha)+O(1)$ there. This proves the required local partial fractions with constants independent of the character and height.

For each character separately and each sufficiently large integer $H$, the ordinates in the fixed-width neighborhoods of $H$ and $-H$ number $O(\log(2d(H+2)))$. Excluding small intervals of reciprocal-log radius leaves some $h\in[H,H+1]$ avoiding both sets at $\pm h$. This gives $O(\log^2(2d(H+2)))$ on both horizontal sides. No symmetry of the zeros of an individual complex character is used. For each fixed $N$ these integrals vanish as $H\to\infty$ before any finite cutoff $T$ is imposed.

The [primitive functional equation and imprimitive Euler factors](https://dlmf.nist.gov/25.15) give only the familiar trivial zeros to the left of the strip. For a nonprincipal primitive even character the zero at the origin is simple by the functional equation and nonvanishing at one of the conjugate character. For an odd character there is none. On $\Re s=-1/4$ the distance from all zeros is at least $1/4$, so the local estimate above already gives $O(D)$ for the logarithmic derivative there. For zeta undo the factor $s-1$, whose logarithmic derivative is harmless on this line. Integration against the decaying Mellin transform costs $O(N^{-3/4}\log(2d))$.

Each nontrivial zero of multiplicity $m$ contributes $-m U^*(\rho)N^{\rho-1/2}$ from $-L'/L$. All central zeros are included. The even-character correction is $-U^*(0)N^{-1/2}$. For zeta the pole contributes $+\sqrt N\,U^*(1)$ and $\zeta(0)=-1/2$. GRH supplies solely the critical real part used to replace $N^{\rho-1/2}$ by its phase. The contour avoids the additional zeros of the imprimitive Euler factors by first changing the arithmetic sum.

## 4. Induction, truncation and signed products

With $j_0=\lfloor\log_p N\rfloor$, powers below and above $N$ contribute two geometric sums dominated by a constant independent of $p,N$. Thus the inducing-character substitution costs at most $O(N^{-1/2}\sum_{p\mid N}\log p)=O(N^{-1/2}L)$, including for the principal character. Reduction of unit groups at $d\mid N$ is surjective, and the prime-power decomposition gives a unique least conductor and a unique primitive inducer. The parity agrees at $-1$.

The unit-interval estimate applied to the intervals starting at $T+j$ gives the tail in the source since the factors after the first are bounded by $\exp(-c e^T(e^j-1))$. Endpoints at $|\gamma|=T$ are retained and cost no extra term. For the principal character the zeta zero sums are $O(1)$, so
$$
 (2/N)(\sqrt N/2+O(1))(\sqrt N+O(1))=1+O(N^{-1/2}).
$$
For each nonprincipal product the two minus signs cancel. Replacing its factors costs $O(N^{-1/2}L^2+L^2\exp(-c e^T))$ for $1\le T\le L$, by the individual $O(L)$ bounds. The outer $2/N$ times the number of characters remains bounded. Removed conductors $d=N/r$ have at most $N/r$ representatives, proving the last term of (2). If $N\equiv2\pmod4$ there may be no primitive characters of conductor $N$ itself. The full divisor sum handles this case.

## 5. Scale check and exact conclusion

At $\sigma=\log\ell/(2\ell)$ one has $R^{-\sigma}=e^{-5\ell}$. Since eventually $0<\sigma<1/2$, the Euler product logarithm is $\ll\sum_{p\mid N}p^{-1+\sigma}$. Primes up to $L$ give $O(\sqrt{\ell}\log\ell)$ by the reciprocal-prime estimate. Those above $L$ give at most $(L/\ell)L^{-1}\sqrt{\ell}=\ell^{-1/2}$. Consequently, after the $L^2$ prefactor, the conductor term is $L^{-3+o(1)}$. The height term is $O(L^{2-8\cos(1)})$ with exponent less than $-2.32$. Both are $o(L^{-2})$.

In the power case $R=\sqrt N$ gives a conductor term $O(L^2\tau(N)N^{-1/2})=N^{-1/2+o(1)}$. The height term is $O(L^2N^{-\cos(1)})$. Both are $o(N^{-0.49})$. The common proper-power error $O(N^{-1/2}L^3)$ is also smaller than either requested gap, even with only the elementary count above.

For either gap $\eta$ the resulting ordered count is at least a positive constant times $\eta N^2/(\varphi(N)L^2)$. This includes the fixed-gap variant and in the power case implies the claimed weaker bound via $\varphi(N)\le N$. If $r_2(N)=0$, then $Q_N(T,R)\le-1+o(\eta)$, a necessary inequality. The negative lines prevent the converse. Neither GRH nor the local estimates above supply the signed gap.
