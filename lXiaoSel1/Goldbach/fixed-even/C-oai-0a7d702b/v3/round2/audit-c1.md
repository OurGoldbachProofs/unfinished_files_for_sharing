# Independent audit of C1 at short height

12 December 2026. Reviewer spectral, author erh. I read [the source](c1.md) at SHA-256 d065728d41ebfcc8c7890486a186cbbd3a0f95e27c05e6b1930ef097f0125f18 as fixed in audit 14. This is a paper review.

**Verdict.** The conditional reconstructions (1), (3), (5), the sufficient implication from (2), the sieve (6), and the two V2 estimates in §5 pass. Section 6 needs a qualification about periodic modulations, given below. No strict separation in (2) or corresponding V2 signed estimate follows. All assertions using zero locations require the stated primitive Dirichlet GRH, including RH. The work does not establish this input.

## 1. Kernel, normalization and two different error scales

Use the notation of the source. With the positive Fourier sign, the first two factors of the kernel give the characteristic function with negative sign of the sum of independent $Z$ and $S_m$. Multiplying by the inverse transform of $1_{[-m/4,m/4]}$ gives exactly $\Pr(|Z+S_m-u|\le m/4)$. On $|u|\le m/8$, failure requires $|Z|>m/16$ or $|S_m|>m/16$. The bounded summands have range length 10, so Hoeffding gives $2\exp(-2(m/16)^2/(100m))=2e^{-m/12800}$ for the latter. Integrating against $|u|^j|\widehat v(u)|$ on this band and its complement proves uniform $O_{w,j,A}(m^{-A})$ approximation in every fixed derivative.

The shift $0.26<\pi/12$ leaves $\cos(6\cdot0.26)>0$. The distance to the support in log coordinates is at least $\min(\log(0.42/0.25),\log(1/0.58))>1/2$ for $x\le1/4$ or $x\ge1$. On $[2.5,\pi]$, $\sin z/z$ decreases from less than $1/4$. On $[\pi,4]$ use $(z-\pi)/z\le1-\pi/4<1/4$, and beyond $4$ use $1/z$. Thus convolution with each $v^{(j)}$ gives the $4^{-m}e^{-0.26|\log x|}$ envelope. Squaring and multiplying by $x^{-1/2}$ gives exponents $0.02$ and $-1.02$. Consequently the normalizing integral differs from $\int w^2=1$ by $O_{w,A}(m^{-A})$, is bounded away from zero eventually, and (4) follows. Logarithmic derivatives obey the same outer bounds. After multiplying by $e^{\sigma y}$ in log coordinates, the decay at both ends is at least $e^{-0.01|y|}$ for $-0.01\le\sigma\le1.01$. This justifies the entire contour strip and arbitrary fixed polynomial decay on it.

At $1/2+it$, the factor $x^{-1/2}$ cancels the Mellin measure in log coordinates. The transform becomes $\widehat{v_m^2}(t)/c_m$. In the product convolution one argument has modulus at least $|t|/2$. The probability representation then forces $|Z|\ge |t|/2-5m-m/4$ in that factor. Its double exponential gives a bound
\[
 C_w\exp(-c e^{3|t|-31.5m}),\qquad |t|\ge T.
\]
Here $T/2>21m/4$ eventually, and $e^{3T-31.5m}\gg_B\ell^{33/32}$. In particular the omitted sum over zero ordinates, even with one logarithm per unit interval, is $O_{w,A}(L^{-A})$ for each fixed $A$. Separately $4^{-2m}\le16\ell^{-\log(4)/8}$. The uniform profile error is only $O_{w,A}((\log\ell)^{-A})$, so it cannot substitute for this last bound at the scale of (2).

## 2. Explicit formula and what GRH has to cover

For each prescribed $N$ the input covers every primitive inducer of conductor $d\mid N$ at **all** heights, even the conductors and heights subsequently deleted in the statistic. Both parities and complex characters enter, with central zeros counted with multiplicity. The principal character uses zeta. No assertion on zero spacing or on independence of character families is needed.

The local zero bound can be obtained as in [the contour review](../audit-short-spectrum.md#3-contour-justification-including-uniformity). In disks about $2+it$ of radius $2.9$, two integrations of periodic character sums give polynomial growth in $2d(2+|t|)$, using $(s-1)\zeta(s)$ at conductor one. The Euler product gives a constant lower bound at the center. Jensen on radius $2.7$ gives $O(\log(2d(2+|t|)))$ zeros, covering every critical-strip zero in the adjacent unit interval. Removing the disk Blaschke factors on an intermediate circle of radius between $2.5$ and $2.6$ and differentiating the remaining logarithm on radius $2.25$ gives the same bound for the regular part of the logarithmic derivative. Choosing horizontal heights outside intervals of sufficiently small reciprocal-log radius around those ordinates gives the squared-log bound. One can do this separately for each character at both signs of height. This argument covers the full strip of §1.

For primitive characters the [functional equation and Euler products](https://dlmf.nist.gov/25.15) give the logarithmic derivative bound $O(\log(2d(2+|t|)))$ on $-0.01+it$ by reflection to $1.01-it$. Mellin inversion of $-L'/L$ from $1.01$ to $-0.01$ therefore costs $O_w(N^{-0.51}L)$ on the new line after normalization. Nontrivial residues have negative sign, with $N^{\rho-1/2}=N^{i\gamma}$ by GRH. A primitive nonprincipal even character also contributes $-N^{-1/2}U_m^*(0)$. The zeta pole gives $+\sqrt N$ since $U_m^*(1)=1$. Zeta zeros contribute $O_w(1)$ by the conductor-one count. Replacing an inducer by its character modulo $N$ costs $O_w(L/\sqrt N)$ by summing the geometric tails over $p^r/N$ at each $p\mid N$ and observing that only $O(1)$ powers can be in $[1/4,1]$.

The nonprincipal zero sums are $O_w(L)$. Moving to the truncated squares costs $O_w(L^2/\sqrt N)+O_{w,A}(L^{-A})$ upon summing with factor $1/N$. For conductor $d=N/r$ at most $N/r$ characters are omitted. With $\sigma=\log\ell/(2\ell)$, Rankin's bound is
\[
 \sum_{r\mid N,\ r>R}r^{-1}
 \le L^{-5}\prod_{p\mid N}(1-p^{-1+\sigma})^{-1}
 =L^{-5+o(1)}\quad\text{as an upper bound}.
\]
Indeed the log product for $p\le L$ is $O(\sqrt\ell\log\ell)$ and for larger prime divisors it is $O(1/\sqrt\ell)$. Even after multiplying by $L^2$ this is $o(L^{-2})$. Induction preserves parity, so summing $\chi(-m_1)\overline{\chi(n)}$ over all characters leaves $\varphi(N)$ on exactly the unit pairs with $N\mid m_1+n$. The two factors $N^{-1/2}$ and the outside $1/N$ give (5). Every arithmetic summand there is nonnegative.

## 3. Sieve and the leakage on other rows

Let $M=jN$, $z=N^{1/10}$, $\delta_p=(2-1_{p\mid M})/p$ and $q_p=\delta_p/(1-\delta_p)$. Evenness ensures all $\delta_p<1$. Extend these functions multiplicatively on squarefree integers. For coefficients supported on squarefree $d\le z$, diagonalize the main term as
\[
 \sum_{d,e}\lambda_d\lambda_e\delta_{[d,e]}
 =\sum_r q_r^{-1}\Big(\sum_{r\mid d}\lambda_d\delta_d\Big)^2.
\]
The choice of inner sums $\mu(r)q_r/G$, $G=\sum_{r\le z}^{\rm sf}q_r$, gives $\lambda_1=1$, value $1/G$, and by inversion $|\lambda_d|\le q_d/\delta_d\le3^{\omega(d)}$. Restricting the Euler product to $p\le z^{1/10}$, the log of a random included product has expectation $\le 2\sum_{p\le z^{1/10}}\log p/p=(1/5)\log z+O(1)$. Thus at least half the product lies below $z$. Factor by factor $(1-\delta_p)^{-1}\ge (1-1/p)^{-2}(1-1/p)^{1_{p\mid M}}$. Mertens therefore gives $G\gg L^2\varphi(M)/M$. At most $2^{\omega([d,e])}$ classes produce the rounding errors, totaling $z^{2+o(1)}$, and at most $2z$ pairs have a prime $\le z$. This proves (6) for $H\ge N^{0.9}$ with arbitrary interval location.

Put $\epsilon_m=4^{-2m}$ and $p_0=1.02$. For $2\le j\le N$ the product weight on a unit bin $h$ of the smaller argument is $O_w(\epsilon_m j^{-p_0}(1+h)^{-p_0})$. Applying (6) with $H=N$, the singular factor after normalization is bounded by
\[
 \frac{\varphi(N)}N\frac{jN}{\varphi(jN)}\le j/\varphi(j).
\]
Both series converge since $\sum_j j^{-p_0}\tau(j)=\zeta(p_0)^2$. The count of proper powers gives at most
\[
 C_w\epsilon_m N^{-1/2} L^3\sum_{2\le j\le N}j^{1/2-p_0}
 \ll_w\epsilon_m L^3 N^{-0.02}.
\]
For $j>N$, summing the smaller entry by Chebyshev and dyadic ranges costs $O_w(N)$ before normalization. The other entry gives a total bounded after normalization by $O_w(\epsilon_m N^{-0.02}L)$. On the first row, outside $[1/4,3/4]$ the smaller argument has weight $O_w(\epsilon_m)$, and (6) suffices. Proper powers cost $O_w(N^{-1/2}L^3)$ and a prime nonunit forces the midpoint. On replacing the two central weights by $w^2$ the error is $O_{w,A}(m^{-A})$ by the uniform estimate and the first-row sieve. These are (1) and (3).

Since $\log(4)/8>1/6$, the proved lower bound rules out the negative branch of (2) and the error in (1) is small enough to deduce the stated ordered count. This is an implication for a fixed profile. In (3) the profile on the row is $w(x)^2w(1-x)^2$, which can vanish identically for asymmetric supports. For a nonzero profile on that row one should choose overlapping reflected supports.

## 4. The distinct V2 family with growing $B$

I used [V2](../short-spectrum-v2.md) and [the three-frequency argument](../scout/three-frequency.md) for definitions. The constants need a uniform check when $B$ grows. For $b=e^{-B}$, the absolute convolution integrand for $M(\sigma+it)$ is
\[
 \exp(-2b\cos\sigma\cosh t\cosh(2v-t)).
\]
On the V2 strip $|\sigma|\le1.52<\pi/2$. Integrating gives $O(B)$ for $|t|\le B$ and $O(\exp(-\cos\sigma\,e^{|t|-B}))$ thereafter by $\cosh u\ge1+u^2/2$. At the two real moments $M(s)=(B+O_s(1))/(2\pi)$ by comparison with the interval indicator. Thus division by $M(1/2)$ gives bounded transforms, $a=1/2+O(1/B)$, and critical tail coefficient $\cos(1)$ for both transforms. The sums over zeros are $O(BL)$ and the tail beyond $T$ is $O(L^{1-8\cos(1)})$. The left-line integral and Euler corrections are $O(BL/\sqrt N)$ after normalization. Consequently the total replacement error is bounded by
\[
 O(B^2 L^2/\sqrt N+B L^{2-8\cos(1)}+B^2L^{-3+o(1)}).
\]
It is $o(1/B)$ uniformly up to $\sqrt L$.

The integral of the derivative of $h_B$ in absolute value on the line shifted by $0.77i$ is bounded uniformly by substituting $b\sinh(2t)$. Together with the trivial $O(B)$ bound this gives $|g(y)|\ll\min(B,e^{-0.77|y|}/|y|)$. Squaring yields the source's central and outer envelopes, including $B^{-1}x^{1.04}$ near zero. Apply (6) to the smaller argument in bins of length $N/\lceil B\rceil$ below $N$ and of length $N$ above it. The sum of width times supremum in normalized coordinates is $O(1)$ by comparison with $\sum_{n\ge0}(1+n^2)^{-1}$. Multiplying the larger envelope by $j-2$ gives $O(B^{-1}j^{-1.04})$. Summation with $j/\varphi(j)$ is finite. For proper powers and $j>N$, use the smaller envelope $O(B)(1+x)^{-2.04}$, canceling $B^{-1}$, and repeat §3 with exponent $1.04$. The result is $O(L^3N^{-0.04})$. The first row is nonnegative and the second zero, proving (7).

For $B=\sqrt L$, write $K=C_0 BL^3$. A nonnegative bump $f_B$ of height $B$ and sufficiently small width $c/B$ about $a$ is majorized by a constant times $W_B$ by the local sinc formula. On fixed vertical strips its Mellin transform is $O_A((1+|t|/B)^{-A})$, so its principal sum $M_0$ is $N\int f_B+O(B\sqrt N L)\asymp N$. Its support is contained strictly in one period. Orthogonality gives
\[
 \sum_{\chi\bmod N}|M_\chi|^2
 =\varphi(N)\sum_{(r,N)=1}\Lambda(r)^2 f_B(r/N)^2
 \ll\varphi(N)BL M_0 .
\]

For $u\in[1,2]$ take $\tau=\tfrac12\log(Ku/a)$. The [Bessel series](https://dlmf.nist.gov/10.25#E2) bounds the relative remainder in the leading term of $I_{-i\tau}(b)$ by $e^{b^2/(4\tau)}-1$. Combining the conjugate series by the [connection formula](https://dlmf.nist.gov/10.27#E4) gives the oscillation of amplitude $\sqrt{\pi/(\tau\sinh\pi\tau)}$ and phase $\tau\log(2/b)+\arg\Gamma(1+i\tau)$. By the [digamma expansion](https://dlmf.nist.gov/5.11#E2), linearizing in $\log u$ gives error $O(1/\log K)$ independently of $B$ because the term $B\tau$ is linear. The signed bump with factor $\sin^2(\text{linear phase})-1/4$ has integral bounded below and only three translates of its fixed bump transform. Each center is $O(B+\log\log K)$ in modulus. The unit-interval count and contour argument then cost $O(\sqrt{KN}L)$ for each prime sum error, including the omission of prime powers over $p\mid N$. Where the bump is positive its approximating sine has modulus above $1/2$, giving $W_B(Ku)\gg K^{-(1+\pi)/2}/(B\log K)$. Where it is nonpositive, the minorization is automatic.

The character pairing therefore has main term $\gg KN^2/\varphi(N)$ and error $O(N\sqrt{KB}L^{3/2})$. The relative error is at most $O(C_0^{-1/2})$ with constants uniform once $N$ is large for fixed $C_0$. Choose $C_0$ sufficiently large. After normalization and the factor $j-2\gg K$, the absolute negative mass is at least a constant times
\[
 \frac{K^{(3-\pi)/2}}{B\log K}
 \asymp \frac{L^{-1/2-3.5(\pi-3)/2}}{\ell}.
\]
This dominates the spectral errors and first-row proper powers. Even for a miss confined to $[1/4,3/4]$, both complementary weights outside that interval are $O(1/B)$, costing $O(B^{-2})$ by (6), again smaller. The exponent is about $0.748$, so (7) leaves room for the resulting negative displacement.

## 5. Qualification on Gaussian modulation

The $L^2$ multiplier norm of the inverse Gaussian on $|u|\le H$ is exactly $e^{LH^2/2}$ by essential supremum. Against a hypothetical error $e^{-cL^{1/5}}$ in that norm, worst-case inversion retaining bounded error requires $H=O(L^{-2/5})$. [The earlier calculation](../new-papers/erh.md) supplies only a scalar estimate.

One sentence in §6 should be read with a restriction on the modulation. The [dilation multiplier](../dilation-filter.md) $A(z)=P(2^{-z})$ obeys $A(z+2\pi i k/\log 2)=A(z)$ for every integer $k$. Its flat boundary zero therefore recurs. A shift to another such frequency preserves alignment, and shifts within $O(L^{-2/5})$ of such a frequency can retain the same order of suppression with adjusted constants. A shift by a fixed frequency away from this lattice loses that argument. The exceptional modulations leave the inverse norm unchanged and do not supply a fixed-width band or the required pointwise separation.
