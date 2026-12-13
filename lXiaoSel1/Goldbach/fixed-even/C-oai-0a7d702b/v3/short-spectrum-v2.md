# A corrected window and a strictly negative off-target contribution

12 December 2026. Internal C1 paper candidate, version 2. The unscaled choice in [version 1](short-spectrum.md) has a fatal mean-sign obstruction. The implication checked there is valid but its sufficient hypothesis fails. This note keeps the contour arguments and changes the weight. It proves a mean test and an exclusion margin. **The final pointwise bound (S) is not proved.** All sums over prime pairs are ordered.

## 1. Statement

Use the definitions $A_U,B_N,Z_U,Q_N,L,\ell,R$ of [version 1](short-spectrum.md). In *all* these quantities replace $h$ by
$$
 h_B(t)=\exp(-b\cosh(2t)),\qquad b=e^{-B},
$$
and recompute $g,M,a,W,V$ by the same definitions. The parameter $B$ is one sufficiently large fixed real number independent of $N$, and $B_N$ denotes the character expression, not that parameter. Denote the resulting positive weight by $W_B$ or just $W$.

Let $T=B+\log(8\ell)$ and $R=\exp(10\ell^2/\log\ell)$. Under the same primitive Dirichlet GRH input as before, put
$$
 Q_N=\frac2N\sum_{\substack{d\mid N,\ d>1\\ N/d\le R}}\sum_{\chi\bmod d}^{*}
 \chi(-1)\Re\big(Z_V(\chi,T)\overline{Z_W(\chi,T)}\big).
$$
Then

1. $1+Q_N=B_N+o_B(L^{-2})$ uniformly as $N\to\infty$. The arithmetic expression $B_N$ has a strictly positive mean after multiplication by $N/\varphi(N)$ over even integers in $[X,2X]$ for large $X$. The mean statement about $B_N$ is unconditional.
2. For every sufficiently large even $N$ the terms with $m+n\ge3N$ in $B_N$ contribute **at most** $-c_B L^{-\alpha}/(\ell\log\ell)$, where $\alpha=3.01(\pi-3)/2<0.214$, $c_B>0$. This step uses GRH. In particular they cannot all vanish even at an exceptional $N$.
3. Consequently the following **one-sided signed zero estimate** would suffice for all large even integers:
$$
 \tag{S} Q_N\ge -1-L^{-0.22}.
$$
In fact $r_2(N)\gg_B N^2/(\varphi(N)L^{2+\alpha}\ell\log\ell)$ would follow. Any $Q_N\ge-1-o_B(L^{-\alpha}/(\ell\log\ell))$ suffices. The implication uses a signed estimate at a moving height, never an average over moduli. The subtraction of a known off-target part shifts the threshold. It does not by itself show that this new spectral estimate is easier than the original prime correlation.

## 2. Arithmetic and spectral normalization

Write $g(y)=(2\pi)^{-1}\int h_B(t)e^{-ity}\,dt$ and $M(s)=\int e^{sy}g(y)^2dy$. Let
$$
 a=\frac{M(1/2)}{2M(3/2)},\qquad
 W(x)=\frac{(x/a)^{-1/2}g(\log(x/a))^2}{aM(1/2)},\qquad V(x)=(1-x)W(x).
$$
The mass and first moment of $W$ are still $1,1/2$. For fixed $B$, the argument of [version 1, §§2–5](short-spectrum.md) now has $\exp(-b\cos(1)e^T)$ in the critical-line tail, so the stated $T$ restores the same $o(L^{-2})$ bound. In particular
$$
 \tag{1} B_N=1+Q_N+o_B(L^{-2})
   =\frac{\varphi(N)}{N^2}\sum_{j\ge1}(2-j)
   \sum_{\substack{m+n=jN\\(mn,N)=1}}\Lambda(m)\Lambda(n)W(m/N)W(n/N).
$$
The last equality with $B_N$ is exact and unconditional. In this derivation the primitive inducing characters include both parities. The arithmetic principal term is accounted for before truncating any primitive sum.

## 3. Why concentrating the window repairs the sign on average

The modified Bessel formulae used here follow from the integral $K_\nu(x)=\int_0^\infty e^{-x\cosh t}\cosh(\nu t)\,dt$, $x>0$, and the product formula for the Fourier transform. In particular
$$
 g(y)=\frac{K_{iy/2}(b)}{2\pi},\qquad M(s)=\frac{K_0(2b\cos s)}{2\pi}\quad(s\ \text{real},\ |s|<\pi/2).
$$
Thus $M(s)=(B+O_s(1))/(2\pi)$ for fixed real $s$ in this interval and $a=1/2+O(1/B)$. For example the expansion follows directly by comparing the integrand of $K_0(c e^{-B})$ with the indicator of $[0,B]$ in $L^1$, for fixed $c>0$. For the rest of this section implied constants are uniform in large $B$.

Put $F_B(j)=\int_0^j W(u)W(j-u)\,du$. We claim
$$
 \tag{2} F_B(1)\gg B,\qquad F_B(j)\ll B^{-1} j^{-2.04}\quad(j\ge3).
$$
For the second assertion translate the Fourier line a distance $0.77<\pi/4$ in the decaying direction, then integrate by parts once. The $L^1$ norm of $h_B'$ on that line is bounded independently of $B$, since $|\sinh(2t+1.54 i)|\le\cosh(2t)$ and $\int b\cosh(2t)e^{-b\cos(1.54)\cosh(2t)}dt=O(1)$ by putting $v=b\sinh(2t)$. This gives $|g(y)|\ll e^{-0.77|y|}/|y|$ for $|y|\ge1/2$. For $x\ge1.5$ we obtain $W(x)\ll B^{-1}x^{-2.04}$. At least one argument in the convolution is $\ge j/2$ and $\int W=1$.

For the first assertion $h_B$ differs from $1_{[-B/2,B/2]}$ in $L^1$ by $O(1)$. Thus $g(y)=\sin(By/2)/(\pi y)+O(1)$ with the continuous value at zero. Along every sequence $B\to\infty$ pass to a subsequence with $B(a-1/2)\to d$, bounded absolutely. On $u=1/2+t/B$ with $|t|\le1$, $W(u)/B$ converges uniformly to a positive constant times $(\sin(t-d)/(t-d))^2$. For $W(1-u)$ replace $t$ by $-t$. Their normalized product has positive integral on $[-1,1]$ since neither analytic function vanishes identically. The minimum of these integrals on the compact range of $d$ is strictly positive, proving (2).

For any fixed $j$ the mean over even $N\in[X,2X]$ of the inner arithmetic sum in (1) divided by $N$ tends to
$$
 \tag{3} \frac{2j}{\varphi(2j)} F_B(j).
$$
To see this, sum over $m+n$ divisible by $2j$ in $[jX,2jX]$, pair each reduced residue class with its negative, and apply the fixed-modulus prime number theorem to Riemann rectangles. The change $m=Nu,\ n=N(j-u)$ has Jacobian $jN$. The factor $1/N$ cancels $N$, the class density is $1/\varphi(2j)$, and there are $X/2+O(1)$ even indices. Proper prime powers contribute $o(1)$ after normalization for fixed $j$. For primes, nonunits imply $m=n$ and cost $o(1)$ as well.

For clarity, the infinite sum in (3) is justified as follows. For $j\ge3$ take $m\le n$ by symmetry, so $W(n/N)\ll_B j^{-2.04}$, $W(m/N)\ll_B(1+m/X)^{-2.04}$. For $j\le X$, proper powers among either variable cost at most $O_B(j^{-2.04}\sqrt{jX}\log^3(2jX)/X)$ in the normalized mean before the factor $(2-j)$. Their sum with the factor is $o_B(1)$. For prime pairs with $\gcd(m,2j)>1$ also $n=m$, with at most $O(\log(2j))$ choices over the whole block. For each other prime $m$, Brun–Titchmarsh up to $2jX$ in the reduced class $-m\bmod 2j$ bounds the sum of $\log n$ by $O(jX/\varphi(2j))$, uniformly for $j\le X$. Moreover $\sum_{m\ge1}\Lambda(m)(1+m/X)^{-2.04}\ll X$ by Chebyshev and dyadic summation. Dividing by $X^2$ yields a majorant $O_B(j^{-2.04}j/\varphi(2j))$ before the factor. For $j>X$ simply use $\Lambda(n)\le\log(2jX)$ at each $N$, and sum $O_B(j^{-1.04}\log(2jX))$ to get $o_B(1)$. This proves the interchange.

Consequently the mean of $(N/\varphi(N))B_N$ tends to
$$
 2F_B(1)-\sum_{j\ge3}(j-2)\frac{2j}{\varphi(2j)}F_B(j)>0
$$
for large fixed $B$, by (2). Likewise in the singular series model the signed main term divided by $\mathfrak S(N)$ is $F_B(1)+O(B^{-1})$ uniformly, since $\mathfrak S(jN)/\mathfrak S(N)\ll j/\varphi(j)$. The model prediction is not used below.

## 4. A forced negative tail for each individual modulus

Set $K=L^{3.01}$ and $D=\log\log K$. There exists $J\subset[K,2K]$ of length $\gg_B K/D$ throughout which
$$
 \tag{4} W(x)\gg_B K^{-(1+\pi)/2}/\log K.
$$
Here is a verification that accounts for the zeros of the Bessel function. Write $\tau=\tfrac12\log(x/a)$. From the power series for $I_{-i\tau}(b)$, its leading term $(b/2)^{-i\tau}/\Gamma(1-i\tau)$ has relative complex error $O_b(1/\tau)$, by bounding each successive denominator by $\tau$ in modulus. Using the connection formula for $K$ gives
$$
 K_{i\tau}(b)=\sqrt{\frac{\pi}{\tau\sinh\pi\tau}}\,
    \big(\sin(\tau\log(2/b)+\arg\Gamma(1+i\tau))+O_b(1/\tau)\big).
$$
The derivative of the phase is $\log(2/b)+\Re\psi(1+i\tau)=\log(2\tau/b)+O(1/\tau)$ by Stirling. It is comparable to $D$ over a $\tau$-interval of length $\log(2)/2$, so one can choose a subinterval of length $\gg_B 1/D$ with sine bounded away from zero. Squaring and multiplying by $x^{-1/2}$ proves (4). References: [integral](https://dlmf.nist.gov/10.32.E9), [series](https://dlmf.nist.gov/10.25.E2), [connection](https://dlmf.nist.gov/10.27.E4), [digamma](https://dlmf.nist.gov/5.11.E2).

Choose a fixed nonnegative smooth bump $f\le1$ in a closed interval of $(0,1)$ on which $W$ is bounded below by a positive constant. Take a nonnegative bump $h\le1$ contained in $J/K\subset[1,2]$, a translate and rescaling of one fixed smooth bump to width $\asymp_B 1/D$. Thus $\int h\gg_B D^{-1}$. For each character modulo $N$ let
$$
 M_\chi=\sum_m\Lambda(m)f(m/N)\chi(m),\qquad
 H_\chi=\sum_n\Lambda(n)h(n/(KN))\chi(n).
$$
For $\chi\ne\chi_0$, GRH and the ordinary smooth explicit formula give
$$
 |H_\chi|\ll_B\sqrt{KN}\,L.
$$
In detail, on the critical line the Mellin transform of $h$ is $\ll_{A,B}D^{-1}(1+|t|/D)^{-A}$ by differentiation in logarithmic coordinates. Summing the unit-interval zero count gives $O(L)$ with $A=3$. The same Mellin bound holds on $-1/4$ where the logarithmic derivative costs $O(\log(2N(2+|t|)))$. The possible trivial zero and imprimitive terms cost at most $O(L)$ in total. The principal sum satisfies $H_{\chi_0}=KN\int h+O_B(\sqrt{KN}L)$ and $M_{\chi_0}\gg_B N$. Finally $\sum_\chi|M_\chi|^2\ll \varphi(N)NL$ by orthogonality on the single period and Chebyshev. Therefore
$$
 \begin{split}
 \sum_{\substack{N\mid m+n\\(mn,N)=1}}\Lambda(m)\Lambda(n) f(m/N)h(n/(KN))
 &=\frac1{\varphi(N)}\sum_\chi\chi(-1)M_\chi\overline{H_\chi}\\
 &\ge c_B\frac{K N^2}{D\varphi(N)}-O_B(N\sqrt K L^{3/2})\\
 &\gg_B \frac{K N^2}{D\varphi(N)}.
 \end{split}
$$
The ratio of the error to the main term is $O_B(DL^{-0.005})=o(1)$. All pairs in this sum have $j-2\gg K$. By (4) their contribution to the absolute size of the negative part of (1) is at least
$$
 \gg_B K^{(3-\pi)/2}/(D\log K)
 \gg_B L^{-\alpha}/(\ell\log\ell).
$$
All other terms at $j\ge3$ have the same sign. This proves assertion 2 without any binary prime-pair assumption. The lower-bound count permits prime powers, which is legitimate on this negative side.

## 5. Consumer and limitations

The upper bound in (1) of version 1 now improves to
$$
 1+Q_N\le \|W\|_\infty^2\,\frac{\varphi(N)L^2}{N^2} r_2(N)
 - c_B\frac{L^{-\alpha}}{\ell\log\ell}+o_B(L^{-2}).
$$
The $O_B(N^{-1/2}L^3)$ proper prime-power term on the target line is absorbed. Since $\alpha<0.22$, (S) implies assertion 3. No assertion of an effective starting integer is made. Increasing $B$ improves the mean test but worsens some constants and increases the cutoff by $B$. The pair-correlation problem is still present in (S). A genuine advance towards that input needs control on the sign of the short parity statistic at each prescribed modulus.
