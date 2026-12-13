# What a progression estimate and a zero-location estimate can miss

C2, batch 08. Supplement to [the progression bound](c2.md). Paper stress test at one prescribed large even $N$. This does not change the arithmetic in the proof of the progression bound. Its modified functions are outside the Dirichlet family. A conclusion about their real-prime supports is a test of the information used by a proposed implication.

## 1. A finite Euler modification

Let $L=\log(2N)$, $\kappa=N/\varphi(N)$, $I_N=[N/3,2N/3]$ and let $\mathcal E$ be the set of unordered genuine prime pairs $\{p,q\}$ in $I_N$ with $p+q=N$. Use the ordinary upper sieve
$$
|\mathcal E|\ll N\kappa/L^2
$$
as in [the previous source check](../dilation-filter.md#2-why-the-arithmetic-sign-is-affordable). The one possible equal pair is allowed. For every distinct pair choose a sign $\epsilon_p=\pm1$ at the smaller member and $\epsilon_q=-\epsilon_p$ at its partner. Set $\epsilon_{N/2}=-1$ for an equal prime pair, and $\epsilon_p=0$ outside the pairs. Each prime occurs in at most one pair. Put
$$
\Lambda_*(p^j)=(1+\epsilon_p)\log p\quad(j\ge1)
$$
and set it to zero off prime powers. For every Dirichlet character $\chi$, this gives the logarithmic derivative coefficients of
$$
L_*(s,\chi)=L(s,\chi)\prod_{p:\,\epsilon_p\ne0}
               (1-\chi(p)p^{-s})^{-\epsilon_p}.
$$
The finite factor is holomorphic and nonvanishing in $\Re s>0$, so all zeros and poles there agree with their originals, including multiplicities. The new weight is nonnegative, is at most $2\Lambda$, and still satisfies the square-sieve identity $U(p)\Lambda_*(p)=\Lambda_*(p)$ for genuine primes $p$ exceeding the square's cutoff. It has no positive prime pair for $N$ in $I_N$. In the normalized Li–Liu arithmetic form the equal pair was already excluded by the unit condition.

## 2. Simultaneous bounds at other centers

For each fixed $A>1$ there is a single choice of signs with all the following properties. Constants may depend on $A$.

* Uniformly for $X\ge2$ and $\alpha\in\mathbb R$,
$$
\left|\sum_n(\Lambda_*-\Lambda)(n)e^{-n/X} e(n\alpha)\right|
 \ll_A\sqrt X\log(2X),\qquad e(t)=\exp(2\pi i t). \tag{1}
$$
* For every character of modulus $d\le N^A$, $\sigma\ge1/2$ and $|t|\le N^A$,
$$
\left|\frac{d}{ds}\log\frac{L_*(s,\chi)}{L(s,\chi)}
           \bigg|_{s=\sigma+it}\right|\ll_A\sqrt{\kappa L}. \tag{2}
$$
Here the ratio means its analytic extension across common zeros or poles.
* Define the arithmetic central form $B_M$ by the right side of [C2 (4)](../spectral/fu-modes-and-central-compression.md) on central tests and extend it to their closure, and $B_M^*$ by the same formula with $\Lambda_*$. In this note the superscript star denotes modification. For every sufficiently large even $M\ne N$,
$$
\|B_M^*-B_M\|_{\rm HS}\ll_A M^{-1/2}\log^2(2M). \tag{3}
$$
The norms use the same Li–Liu test energy. This is a statement about the arithmetic compression only.

**Proof.** Choose independent fair signs on the distinct pairs. For every prefix of the affected primes and phase $a_p$ of modulus at most one, the sign sum $\sum\epsilon_p(\log p)a_p$ is a sum of independent centered variables with sum of squared ranges $O(|\mathcal E|L^2)\ll N\kappa$, up to an equal-pair term $O(L)$. Hoeffding applied to real and imaginary parts gives a simultaneous $O_A(\sqrt{N\kappa L})$ bound for polynomially many such tests. Use every prefix and both families $a_p=e(\alpha p)$ and $a_p=\chi(p)p^{-it}$. A mesh of spacing $N^{-4}$ on the stated ranges, using one period for $\alpha$, costs polynomially many choices. The derivatives of the sums are $O(N^2 L)$ and $O(NL^2)$, respectively, so interpolation costs $o(1)$.

For (1) partial summation on the prime terms introduces a factor at most $e^{-N/(3X)}$. The result is $\ll_A\sqrt X\log(2X)$ since $\kappa\ll\log(2L)$ and the exponential absorbs both $(N/X)^{1/2}$ and extra logarithms when $N>X$. All proper powers together cost $O(\sqrt X\log(2X))$ by dyadic summation. For (2) use partial summation with $p^{-\sigma}\le\sqrt{3/N}$. The remaining prime-power geometric tails cost at most $\sum_{p\in I_N}\log p/(p-\sqrt p)\ll1$.

For (3) first suppose $N/2\le M\le2N$, $M\ne N$. Proper powers of modified primes are outside $I_M$ for large $N$. For each prefix of $I_M$, take the difference between the two **unnormalized** unit-restricted sums of $\Lambda(m)\Lambda(M-m)$ and its modified version. Apart from terms involving the equal-pair deletion, of total cost $O(L^2)$, the expectation of the difference is zero. The two coordinates cannot be opposite endpoints of one sign choice since $M\ne N$, and $m=M/2$ is excluded by coprimality. Changing one sign alters at most four summands, each by $O(L^2)$. Bounded differences and a union bound over $O(N^2)$ choices of $M$ and prefix bound all these differences by
$$
O_A(L^2+\sqrt{|\mathcal E|L^5})\ll_A\sqrt N L^2
$$
with probability tending to one, together with the earlier bounds. Division by $M$ gives the normalized prefix bound. The central embedding used for [C2 (8)](../spectral/fu-modes-and-central-compression.md) only needs a prefix bound on the central band, since the test products vanish at its endpoints. It gives (3). If $M<N/2$ no modification reaches the band. If $M>2N$ only proper powers can change there, at normalized cost $O(M^{-1/2}\log^2(2M))$. This proves the simultaneous assertion.

Under the true GRH input, (1) permits the same summed rational-arc estimate as [the progression paper, (2)](c2.md) for the modified sum, because $O(\sqrt X\log(2X))$ pointwise costs $O(d X\Delta\log^2(2X))$ after squaring, integrating and summing. The rest of that arithmetic proof requires only the same prime-power support, coefficient bounds up to constants and the original singular series main terms. Alternatively (3) costs $O(H\log^4(2Y)/Y)$ in squared norm on a progression inside $[Y,2Y]$, except at $M=N$ where the modification costs $O(\kappa^2)$ by the sieve. Thus the progression estimate itself holds for the modified central forms, uniformly in this family.

## 3. What detects the modification

For fixed symmetric smooth $\phi$ supported in $[1/3,2/3]$ write
$$
G_\phi=\frac1N\sum_{\substack{m<N\\(m,N)=1}}\Lambda(m)\Lambda(N-m)\phi(m/N)^2,\qquad
D_\phi=\frac1N\sum_{\substack{m<N\\(m,N)=1}}\Lambda(m)^2\phi(m/N)^2 .
$$
The change on the target satisfies
$$
G_\phi^*=O_\phi(N^{-1/2}L^2),\qquad
D_\phi^*-D_\phi=G_\phi+O_\phi(\kappa/L). \tag{4}
$$
Indeed, at a distinct pair let $a,b$ be the logarithms of the doubled and deleted primes. The diagonal change is $3a^2-b^2$, whereas its original ordered-pair contribution was $2ab$, before multiplication by the common weight. The difference $(a-b)(3a+b)$ is $O(L)$ on $I_N$. Distinct prime pairs are units and the normalized higher-power contribution is negligible. Summation gives (4) for every orientation.

The original odd-character squared moment equals $D_\phi-G_\phi$ by orthogonality. Its modified counterpart increases by $2G_\phi+O_\phi(\kappa/L)$. Hence when $G_\phi$ has its usual positive size, as occurs for many $N$ by the preceding C2 mean bound under GRH, (4) displays a change at exactly the scale that matters for the central form. The leading diagonal scale of order $\log N$ is unaffected in relative terms. A diagonal approximation with additive $o(1)$ error, the precise prime weights or the true functional equation would detect a difference. The modified factors also change the treatment of boundary zeros and poles, so the original explicit formula with its stated small remainder cannot simply be substituted for theirs.

Thus near-uniform control of other central compressions at the tolerance in (3), nontrivial zero locations, prime-power support with a constant coefficient cap and the summed arc estimate cannot by themselves force a single central defect to spread. This is a uniform finite-modification test for each prescribed center. It constructs neither one fixed alternative Euler family with infinitely many misses nor a counterexample for the true von Mangoldt weights.
