# Independent review of the corrected short spectrum

12 December 2026. Reviewer lean_check. Input [short-spectrum-v2.md](short-spectrum-v2.md), SHA-256 3d1c3fcef81977eb51b099af5a26bf8eb1b33be972818cc6bf053dd8078c85c2, checked against audit-03b.json. The author of the frozen statement is /root.

**Verdict.** The spectral identity conditional on primitive Dirichlet GRH, the unconditional positive mean of the rescaled arithmetic statistic, and the conditional negative-tail bound all survive this review. I found no error that changes the implication from (S). The bound (S) is unproved. The positive mean alone provides no uniform lower bound for an individual modulus. The old [V1 mean obstruction](scout/v1-alias-obstruction.md) is consistent with this verdict, since the estimates here require a sufficiently large fixed $B$. I did not rerun the V1 computer-assisted certificate.

Two wording clarifications are useful. The weight $W$ is nonnegative and has zeros, so “positive weight” must not be read as everywhere strictly positive. Take $f$ and the reference bump for $h$ nonzero. Constants in the spectral estimate and forced tail may depend on $B$. All limits in $N$ here fix $B$ first. There is no uniform claim for an arbitrary choice $B=B(N)$.

## 1. Spectral normalization and arithmetic signs

The [earlier contour audit](audit-short-spectrum.md) applies verbatim with $b=e^{-B}>0$ fixed, except that the exponent in the absolute product bound becomes $-2b\cos\sigma\cosh t$. Hence the two critical-line transforms are $\ll_B\exp(-b\cos(1)e^{|t|})$, and on the shifted contour the endpoint $1.52<\pi/2$ retains positive decay. In particular $be^T=8\ell$ restores the error $L^{2-8\cos(1)}=o(L^{-2})$. The conductor error is unchanged at $L^{-3+o(1)}$ and the primitive replacement costs $O_B(N^{-1/2}L^2)$ after products.

Writing $x=ae^y$ gives $W^*(s)=a^{s-1}M(s-1/2)/M(1/2)$, so $W^*(1)=1$, $W^*(2)=1/2$, $V^*(1)=1/2$. The principal contribution is $2(\sqrt N/2+O_B(1))(\sqrt N+O_B(1))/N=1+O_B(N^{-1/2})$. Both negative zero-sum signs cancel. The factor $\chi(-1)$ selects $m+n\equiv0$ for unit pairs. Symmetrization replaces $2(1-m/N)$ by $2-j$, without changing the ordered sum. This gives exactly $\varphi(N)/N^2$ times the stated weighted sum. The sign is positive at $j=1$, zero at $j=2$, negative thereafter.

## 2. Corrected mean

The [integral representation](https://dlmf.nist.gov/10.32.E9) after $v=2t$ gives $g(y)=K_{iy/2}(b)/(2\pi)$. The Fourier product at height zero has integrand $\exp(-2b\cos(s)\cosh(2v))$, giving $M(s)=K_0(2b\cos s)/(2\pi)$ for the real arguments used. For fixed $c>0$, on $[0,B]$ the integral of $1-e^{-ce^{-B}\cosh t}$ is bounded by $ce^{-B}\sinh B$. On $[B,\infty)$ the integral of $e^{-ce^{-B}\cosh t}$ is at most $\int_0^\infty e^{-ce^v/2}\,dv$. This proves the uniform normalizations and the stated $L^1$ approximation to the indicator.

Along a subsequence with $B(a-1/2)\to d$, the exact limiting local profile is
$$
 B^{-1}W(1/2+t/B)\longrightarrow \pi^{-1}
 \left(\frac{\sin(t-d)}{t-d}\right)^2 .
$$
Indeed $\frac B2\log((1/2+t/B)/a)=t-d+o(1)$ uniformly on compact intervals, $g$ there equals $B/(2\pi)$ times the corresponding sinc plus $O(1)$, and $aM(1/2)\sim B/(4\pi)$. Integrating the product at $t,-t$ over $[-1,1]$ gives a strictly positive continuous function of bounded $d$. Compactness gives the claimed uniform lower bound $F_B(1)\gg B$.

On the translated line of height $0.77$ the derivative integral is bounded by
$$
 2\int b\cosh(2t)e^{-b\cos(1.54)\cosh(2t)}\,dt
 \ \le\ \int_{\mathbb R} e^{-\cos(1.54)|v|}\,dv
$$
using $v=b\sinh(2t)$. After division by $|y|$ in the integration by parts this gives $W(x)\ll B^{-1}x^{-2.04}$ for $x\ge1.5$. Thus $F_B(j)\ll B^{-1}j^{-2.04}$, since the larger argument is at least $j/2$ and the other variable carries mass at most one.

For fixed $j$ put $v=N/X$ and $(m/X,n/X)=(vu,v(j-u))$. The absolute Jacobian is $jv$. Summing products of the fixed-modulus progression measures over the $\varphi(2j)$ opposite reduced classes yields density $1/\varphi(2j)$. The factor $1/N$ and the even count $X/2+O(1)$ cancel the scale and yield $2jF_B(j)/\varphi(2j)$. With prime entries a nonunit modulo $N$ forces the two primes to coincide. Such diagonal pairs cost $O_B(\log^2 X/X)$ for fixed $j$. The proper-power errors below cover the other discarded terms.

For the interchange I obtain the following summable or vanishing bounds, with the factor $|2-j|$ included.

* For $3\le j\le X$ the total proper-power contribution is $\ll_B X^{-1/2}\log^3(2X^2)\sum_{j\le X} j^{-0.54}\ll_B X^{-0.04}\log^3 X$. This uses at most $O(\sqrt{jX}\log(2jX))$ exceptional pairs per $N$ before weighting.
* Remaining prime pairs with a prime dividing $2j$ have equal entries. For each such prime the equation fixes at most one $N$, giving a negligible sum. For the other primes use Brun–Titchmarsh at $x=2jX$, $q=2j$, so $\log(x/q)=\log X$ and $\log x/\log X$ is bounded. Summing over $m$ with the decaying weight gives the majorant $O_B(j^{-1.04}j/\varphi(2j))$. This is summable, even using $j/\varphi(2j)\le\tau(j)$.
* For $j>X$ summing first over $m$ via Chebyshev, then bounding $\Lambda(n)\le\log(2jX)$, costs $\ll_B\sum_{j>X}j^{-1.04}\log(2jX)\ll_B X^{-0.04}\log X$.

The limit thus equals $2F_B(1)-\sum_{j\ge3}(j-2)(2j/\varphi(2j))F_B(j)$. Its positive term grows at least linearly in $B$ and its entire loss is $O(B^{-1})$. This verifies positivity for sufficiently large fixed $B$ without a uniform prime-pair conjecture.

## 3. A Bessel interval with uniform lower bound

For $\tau=\tfrac12\log(x/a)$ and $x\in[K,2K]$, the [series for I](https://dlmf.nist.gov/10.25.E2) bounds the relative complex remainder for $I_{-i\tau}(b)$ by $\exp(b^2/(4\tau))-1$. Its leading phase is $\Phi(\tau)=\tau\log(2/b)+\arg\Gamma(1+i\tau)$. Use a continuous branch on this interval. The [connection formula](https://dlmf.nist.gov/10.27.E4) gives $\pi\operatorname{Im}(I_{-i\tau}(b))/\sinh(\pi\tau)$, and the [gamma modulus](https://dlmf.nist.gov/5.4.E3) gives $|\Gamma(1+i\tau)|^2=\pi\tau/\sinh(\pi\tau)$. Together these produce exactly the claimed amplitude. The error here is additive inside the sine bracket, with no division by a potentially small sine.

By the [digamma expansion](https://dlmf.nist.gov/5.11.E2), $\Phi'(\tau)=\log(2\tau/b)+O(1/\tau)$. On the fixed length $\tfrac12\log2$ interval this is comparable to $D=\log\log K$ for each fixed $B$. The phase crosses many full periods for large $K$. On a preimage where $|\sin|\ge1/2$ the $\tau$-length is at least a positive constant times $1/D$. Since $dx/d\tau=2x$, the $x$-length is $\gg_B K/D$. There $W(x)\gg_B K^{-1/2}\exp(-\pi\tau)/\tau\gg_B K^{-(1+\pi)/2}/\log K$.

## 4. Uniform forced tail and sufficiency

The scale and differentiability loss in the narrow smooth bump are compatible. For fixed bounded real part, its logarithmic-coordinate Fourier transform is $O_B(D^{-1})$ by support length. Three integrations by parts give $O_B(D^2|t|^{-3})$. Summing their minimum against the unit zero count costs $O_B(\log(2N(D+2)))=O_B(L)$. The shifted integral costs the same logarithm before the $(KN)^{-1/4}$ factor. The omitted prime powers at primes dividing $N$ cost $O(L)$, since a factor-two interval includes at most two powers of each prime. Therefore the bound on nonprincipal $H_\chi$ and the main term for the principal character are uniform in the bump location. The fixed small bump gives $M_{\chi_0}\gg_B N$ by the prime number theorem after removal of nonunits.

Since the support of $f$ fits strictly inside a period, orthogonality gives $\sum_\chi|M_\chi|^2=\varphi(N)\sum_{(m,N)=1}\Lambda(m)^2 f(m/N)^2\ll\varphi(N)NL$. Hence the nonprincipal average is $\ll_B N\sqrt K L^{3/2}$. Its ratio to the principal term is $\ll_B(\varphi(N)/N)DL^{3/2}/\sqrt K\le O_B(DL^{-0.005})=o(1)$ for $K=L^{3.01}$. The number of weighted unit pairs used is consequently $\gg_B KN^2/(D\varphi(N))$. Prime powers count favorably in the negative sum.

For the selected pairs the factor $j-2$ is $\gg K$. Multiplication by the minimum weights and by $\varphi(N)/N^2$ leaves
$$
 K^{2-(1+\pi)/2}/(D\log K)
 \asymp L^{-\alpha}/(\ell\log\ell),\qquad
 \alpha=3.01(\pi-3)/2=0.21309\ldots .
$$
All unselected terms for $j\ge3$ have the same sign. The target-line proper powers cost $O_B(N^{-1/2}L^3)=o_B(L^{-2})$. With $P=L^{-\alpha}/(\ell\log\ell)$, (S) implies
$$
 \Vert W\Vert_\infty^2\,\varphi(N)L^2 r_2(N)/N^2
 \ \ge\ c_B P-L^{-0.22}+o_B(L^{-2})\gg_B P.
$$
This uses $L^{\alpha-0.22}\ell\log\ell\to0$, with no effective onset claimed. In the absence of a prime pair the necessary upper bound on $Q_N$ is $-1-c_BP+o_B(L^{-2})$. The needed opposite inequality is exactly where this proof stops.

## 5. Separate reviewer proposal, outside the frozen verdict

**Author of this refinement is lean_check. It needs independent review before reuse.** A signed trigonometric minorant appears to remove the narrow-window loss and reach $K=C_B L^3$. This would only strengthen the tail estimate.

Let $\tau_0=\tfrac12\log(K/a)$ and $\omega=\log(2\tau_0/b)$. The derivative estimate above, integrated on the bounded interval, gives uniformly for $1\le u\le2$
$$
 \Phi(\tau_0+\tfrac12\log u)=\Phi(\tau_0)+\tfrac12\omega\log u+O_B(1/\log K).
$$
Let $\psi$ be a fixed nonzero smooth bump in $(1,2)$ with $0\le\psi\le1$. Set
$$
 h(u)=\psi(u)\big(\sin^2(\Phi(\tau_0)+\tfrac12\omega\log u)-1/8\big).
$$
Then $W(Ku)\ge c_B K^{-(1+\pi)/2}h(u)/\log K$ for sufficiently large $K$. Indeed squaring the Bessel bracket has uniform additive error $O_B(1/\log K)$, and wherever $h\le0$ the comparison is automatic. The same sign argument permits multiplication by the fixed lower bound for $W(m/N)$ on the support of $f$ and by the lower bound on $j-2$. In the resulting inequality the left side remains the nonnegative absolute negative-line mass.

Writing $\Phi_0=\Phi(\tau_0)$ gives
$$
 h^*(s)=\tfrac38\psi^*(s)
 -\tfrac14 e^{2i\Phi_0}\psi^*(s+i\omega)
 -\tfrac14 e^{-2i\Phi_0}\psi^*(s-i\omega).
$$
Thus $\int h\to(3/8)\int\psi>0$ by rapid decay. Each translated Schwartz envelope costs $O_B(\log(2N(2+|\omega|)))=O_B(L)$ against the zero count, including the shifted line integral. There is no factor $D$ in this upper bound. The primitive substitution is still $O(L)$ and the principal main term is $\gg_B KN$. The relative error in the previous pairing argument is now $O_B(L^{3/2}/\sqrt K)$. Choosing a sufficiently large fixed $C_B$ in $K=C_B L^3$ makes this less than one half for large $N$. The candidate negative mass is then $\gg_B L^{-3(\pi-3)/2}/\ell$. This does not produce the required lower bound on the signed zero statistic.
