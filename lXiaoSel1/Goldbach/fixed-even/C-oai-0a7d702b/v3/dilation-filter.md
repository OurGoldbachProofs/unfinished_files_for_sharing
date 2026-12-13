# Deleting the Mellin resonance with a fixed dilation filter

C1 × C3. 12 December 2026. Paper derivation. This note uses the [small-box calculation](ratios/small-box.md) with a different test and verified changes detailed below. Its arithmetic input for non-target multiples is only the classical uniform upper-bound sieve. Its zero and contour estimates use Dirichlet GRH. The signed off-band inequality in §5 is **open**. This note removes a singular integration loss and an entire shrinking neighborhood from a sufficient condition. It does not prove that the resulting derivative estimates are available or follow from a known ratios conjecture.

## 1. The choice of multiplier

Write $L=\log N,\ \ell=\log L$ for even $N$, $T=B+\log(8\ell)$, $R=\exp(10\ell^2/\log\ell)$. Take $W=W_B$ from [the concentrated window](short-spectrum-v2.md), with $B$ one sufficiently large fixed constant. In particular
$$
 \|W\|_\infty\ll B,\quad W(u)\ll B^{-1}u^{-2.04}\quad(u\ge1),\quad
 F(1)\gg B,\qquad F(r)=\int_0^r W(u)W(r-u)\,du .
$$
The bounds have absolute constants for large $B$. The range $u\ge1$ uses $a=1/2+O(1/B)$, so $\log(u/a)>1/2$ there for large $B$. For the global bound on $W$ use $\int|h_B|\ll B$ on the center and the integration-by-parts bound at both ends.

Define, for $|w|<1$, with the branch positive on real $w<1$,
$$
 P(w)=\exp(1-(1-w)^{-1/2})=\sum_{j\ge0}p_j w^j,\qquad
 A(z)=P(2^{-z}).
$$
Here $p_0=1$. All $p_j$ are real and $\sum_j |p_j|<\infty$. Indeed $\Re(1-w)^{-1/2}\ge |1-w|^{-1/2}/\sqrt2$ on the open disk. Every boundary derivative at $1$ extends by zero, and the rest of the unit circle has analytic continuation locally. Integrating by parts in the boundary Fourier coefficients gives $|p_j|\ll_k(1+j)^{-k}$ for all fixed $k$. At $\Re z\ge0$ use boundary continuity and $|1-2^{-z}|\le(\log2)|z|$ to get
$$
 |A(z)|\le e\exp(-c_0 |z|^{-1/2}),\qquad c_0=1/\sqrt{2\log 2}.
 \tag{1}
$$
The kernel on the arithmetic side is
$$
 H(u,v)=\sum_{j\ge0}p_j\,2^j W(2^j u)W(2^j v),\qquad
 F_H(r)=\int_0^r H(u,r-u)\,du=\sum_{j\ge0}p_j F(2^j r).
$$
Its double Mellin transform for $\Re s,\Re t\in[1/2,1.02]$ is $A(z)W^*(s)W^*(t)$, $z=s+t-1$. The integral of absolute values is dominated by a constant times $\sum|p_j|2^{-j\Re z}$. This explains the direction of the rescalings. The series need not be bounded at the joint origin, which is never sampled at $r\ge1$.

## 2. Why the arithmetic sign is affordable

Define
$$
 D_N=\frac{\varphi(N)}{N^2}\sum_{\substack{m,n\ge1,\ N\mid m+n\\(mn,N)=1}}
 \Lambda(m)\Lambda(n)H(m/N,n/N),\qquad
 P_N=\frac{\varphi(N)}N\sum_{k\ge1}\mathfrak S(kN)F_H(k).
$$
The main term $P_N$ is deterministic and does not require the Hardy–Littlewood conjecture. We need the following two statements with constants uniform in $B$:
$$
 P_N\ge c_1 B,\qquad
 D_N\le C_1+C_2 B^2\frac{\varphi(N)L^2}{N^2}r_2(N)+o_B(1).
 \tag{2}
$$
For $m+n=kN$, if $(j,k)\ne(0,1)$ then at least one of $2^jm/N,2^jn/N$ is at least $2^{j-1}k\ge1$. Thus
$$
 2^j W(2^jm/N) W(2^jn/N)\ll 2^{-1.04j} k^{-2.04}.
 \tag{3}
$$
The full von Mangoldt convolution up to $x=kN$ is $\ll x^2/\varphi(x)$ for even integers $x$. This follows from the ordinary Selberg upper bound $r_2(x)\ll (x/\varphi(x))x/\log^2 x$ and $O(\sqrt x\log^3 x)$ for higher prime powers. See [the uniform-source check](../correlation-audit.md) and [the source statement](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/SieveUniformPairs.lean#L31-L35). The usual upper sieve here simply sieves the two forms $m,x-m$ with one residue excluded at $p\mid x$ and two at the other primes. No assumption on a lower bound is used.

After normalization, every omitted product in (3) costs at most $O(2^{-1.04j}k^{-1.04}k/\varphi(k))$ before $|p_j|$. These costs sum to an absolute constant $C_1$. For the remaining term $(0,1)$ use $\sup W\ll B$ and bound higher prime powers separately. This proves the upper bound in (2). For the deterministic expression, integrate (3) over an interval of length $k$ and use $\mathfrak S(kN)/\mathfrak S(N)\ll k/\varphi(k)$. All terms other than $(0,1)$ again cost $O(1)$ after normalization. Since $F(1)\gg B$ and $(\varphi(N)/N)\mathfrak S(N)$ is bounded above and below by absolute positive constants on even integers, (2) follows. This avoids any inference from a positive conjectured average to a positive actual count.

## 3. The projected identity for this kernel

Use exactly the definitions $E_q,U,D,d,k_0$ of [the two-derivative calculation, §§1–3](ratios/small-box.md), with $\eta=1/L$, $s=1/2+\eta+ix,\ t=1/2+\eta+iy,\ z=s+t-1$. The letter $D$ without subscript denotes the conductor-weighted reflected derivative error there. Put
$$
 \mathcal J_N(\Omega)=\frac{1}{2(2\pi)^2}\Re\int_\Omega
 N^z W^*(s) W^*(t) A(z)\frac{2D-k_0U}{d}\,dx\,dy .
$$
The factor $1/2$ is essential. The two errors were normalized with $2/N$ and the kernel is now one product instead of $2V^*(s)W^*(t)$. Then
$$
 D_N=P_N+\mathcal J_N([-T,T]^2)+o_B(1).
 \tag{4}
$$

Here are the transfer details. First apply them to a finite partial sum of $H$, calling its multiplier $A_J$. Character orthogonality and the logarithmic derivative Dirichlet series on $\Re s=\Re t=1.02$ apply absolutely. Alternatively apply character orthogonality term by term to the product at scale $X=N/2^j$ normalized by $X^{-1/2}$. For each nonprincipal character the primitive sum on the moving line is bounded by $O_B(L\ell)$ for $X\le N$ by the local zero expansion in the two-derivative calculation. One can replace an inducing character by the character modulo $N$ at that scale at cost $O_B(L/\sqrt{X})$ for $X\ge1$, or $O_B(X^{1.54}L)$ for $X<1$ by the tail of $W$. The first bound is not summably small in $N$ for all $j$ by itself. For $j\le(\log_2 N)/2$ it gives $O_B(LN^{-1/4})$ and for the remaining $j$ use the uniform $O_B(L)$ and $\sum_{j>(\log_2 N)/2}|p_j|\ll_A L^{-A}$ for every fixed $A$. For the principal character the contribution is $\sum_j p_j2^{-j}=A(1)$ up to $o_B(1)$ by the same split, the explicit formula for zeta on $X\ge1$ and absolute convergence for $X<1$. These bounds are uniform in the finite partial sum, with the corresponding truncation of $A(1)$.

In the explicit-model evaluation replace the convolution Mellin transform by $\widetilde F(z)A_J(z)$. This follows either by convolution or by scaling, and gives the same Mellin–Barnes identity since $\Re z>0$. The bound $|A_J(z)|\le\sum|p_j|$ holds throughout the contour move to $1.02$ and back to $1/4$. The subtracted conductor-one residue is $A_J(1)$ and cancels the arithmetic principal term. The one-variable derivative correction in (5) of the two-derivative calculation is multiplied by $A_J(z)/2$, analytic and bounded throughout its contour move. Height and small-conductor errors there are uniform in $J$ since $W^*$ has no worse vertical decay than $V^*$ and $A_J$ is uniformly bounded. Thus passage to the infinite sum uses (3) on the arithmetic side and dominated convergence on the spectral side. Formula (4) holds without any assumed estimate on the ratios errors. The determinant factorization is [GWX (3.4)](https://arxiv.org/html/2611.18825v1#S3.SS1).

## 4. An entire shrinking band can be discarded

Let $\beta=10^{-3}$ and
$$
 \Omega_N=\{(x,y)\in[-T,T]^2:\ |x+y|>\beta/\ell^2\}.
$$
In the complementary band $|z|\le 2\beta/\ell^2$ eventually. Equation (1) gives $|A(z)|\le e L^{-18}$ because $c_0/\sqrt{2\beta}>18$. To justify removal **before** estimating $U,D$ separately, insert the exact functional-equation identity (5) of the two-derivative calculation. On the moving lines the local logarithmic derivative is $O((L+\log(3+T))L)=O(L^2)$ throughout the box, by GRH and the unit zero count. Thus the normalized $A_q^-$ terms cost $O(L^4)$ in total, the explicit $M_q^-$ terms $O_B(L^2\ell^{O(1)})$, and the normalized first-derivative corrections cost at most
$O_B(L^3 e^{\pi T}(1+T)^C(1+\eta^{-1}))=O_B(L^4\ell^{O(1)})$.
All bounds are polynomial in $L$ of exponent less than 18, including the area. Hence
$$
 D_N=P_N+\mathcal J_N(\Omega_N)+o_B(1).
 \tag{5}
$$
The removed width is much larger asymptotically than $1/\log N$. It is not a fixed positive width.

## 5. What is and is not gained

Take fixed $B$ large enough that $c_1B>4(C_1+1)$. It suffices for every sufficiently large even $N$ to prove the one-sided inequality
$$
 \tag{P}\mathcal J_N(\Omega_N)\ge-P_N/2.
$$
Equations (2) and (5) then give $r_2(N)\gg_B N^2/(\varphi(N)\log^2N)$. This is stronger than mere existence. The following alternative input also suffices: for any fixed $M\ge0$, there exists a constant $\epsilon_{B,M}>0$ such that it is enough to have
$$
 \tag{C} |U|+|D|\le \epsilon_{B,M}(1+|x|+|y|)^M
 \quad\text{on }\Omega_N .
$$
Indeed $d=-4(2\pi)^{-z-1}\Gamma(s)\Gamma(t)\sin(\pi z/2)$. The envelope in §4 of the two-derivative calculation has only the singular loss $1/|z|$ besides ordinary exponentials, and (1) makes $|A(z)|/|z|$ uniformly bounded. Thus the absolute integral in (5) is at most $C_{B,M}\epsilon_{B,M}$ with constant independent of $N$. One can take any $\epsilon_{B,M}<c_1 B/(2 C_{B,M})$. This avoids the factor $\ell$ in the prior absolute-value test and does not require a saving tending to zero. It does require a uniform small constant for the **aggregated** derivatives, and not just a bound with an unspecified large constant. No such estimate has been proved, and the constant allowed may be very small. Neither (P) nor (C) is asserted to follow from a ratio estimate at fixed distance from the critical line.

The gain is a removal of the diagonal band and a change of the absolute sufficient input. The unresolved part is an oscillatory integral for each individual integer in the rest of the box. We have not bounded that part by averaging over $N$ or by treating derivative errors as independent random variables.
