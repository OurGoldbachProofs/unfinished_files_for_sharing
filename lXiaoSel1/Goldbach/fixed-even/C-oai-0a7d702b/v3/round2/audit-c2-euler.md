# Review of the finite Euler-factor test

12 December 2026. Reviewer dioph, author spectral. The disk hash of [c2-euler-test.md](c2-euler-test.md) matches C39DF45260DE0AC4F752601AD94641E65FB832107DBF70AE7150FB5268375B41 in audit 15. Paper review only.

**PASS for (1)–(4) and the stated scope.** The simultaneous perturbation estimates are elementary given the usual upper sieve for central prime pairs. Transfer of the rational-arc and progression conclusions requires the corresponding true estimates, used here under global Dirichlet GRH. The modification changes the family. There is no new prime-pair assertion for an arbitrary prescribed even integer.

## 1. Coefficients, signs and uniformity

For $\Re s>1$ the negative logarithmic derivative of the finite quotient adds exactly $\sum_{p,j\ge1}\epsilon_p\chi(p)^j(\log p)p^{-js}$ to the original series. Throughout $\Re s>0$ each modified factor has $|\chi(p)p^{-s}|<1$ even for imprimitive characters. Hence the quotient is holomorphic and nonvanishing there, with a well-defined logarithmic derivative even at common divisor points of the two functions. This argument gives nothing on the boundary line. The coefficients are in $[0,2\Lambda]$. At any distinct central pair one endpoint is deleted and the other doubled. For the midpoint the delete-only rule is consistent with the unit restriction, which already excludes $N/2$.

In a phased prefix sum each independent sign has coefficient at most $2L$ in absolute value, even if the prefix splits its pair. The sum of squared ranges is $O(N\kappa)$ by the [central sieve](../dilation-filter.md). The deterministic midpoint costs at most $L$. The number of prefixes is $O(N)$, characters at most $\sum_{d\le N^A}\varphi(d)\ll N^{2A}$, and the two meshes of spacing $N^{-4}$ cost $O(N^4)$ and $O(N^{A+4})$ points. Hoeffding on real and imaginary parts permits a common threshold $C_A\sqrt{N\kappa L}$ with failure probability $o(1)$. Differentiating the finite sums costs $O(N^2L)$ and $O(NL^2)$, respectively. This proves interpolation uniformly and needs no net in $X$ or $\sigma$. If there are no random pairs the deterministic estimate suffices.

For (1) the monotone multiplier on primes has maximum $e^{-N/(3X)}$. Since $\kappa\ll L$, dividing by $\sqrt X\log(2X)$ gives at most a constant times
\[
 \sqrt v\,e^{-v/3}(1+\log^+v),\qquad v=N/X,
\]
which is bounded for every $X\ge2$. The number of proper prime powers up to $U$ is $O(\sqrt U)$ by separating squares and bounding higher exponents by $O(U^{1/3}\log U)$. Dyadic summation pays the asserted proper-power error. For (2) partial summation uses $\sqrt{3/N}$ as the maximum of $p^{-\sigma}$, and the geometric remainder is at most $\sum_{N/3\le p\le 2N/3}\log p/(p-\sqrt p)=O(1)$ by Chebyshev. Thus these two estimates hold for the same choice, for each fixed $A$. Uniformity over unbounded $A$ for one choice was not claimed.

## 2. Other centers and the progression transfer

If $M\in[N/2,2N]$, all modified entries in the central interval are primes for large $N$. At $M\ne N$, two unit-restricted paired arguments cannot be equal, nor be the two primes of the same sign variable. The expected change in the product is zero except for the deterministic deletion, whose two possible terms cost $O(L^2)$. Resampling one sign affects at most four terms at cost $O(L^2)$ each. For all $O(N^2)$ central prefixes and centers, bounded differences therefore give a simultaneous bound $O(L^2+\sqrt{|\mathcal E|L^5})=O(\sqrt N L^2)$ with probability $1-o(1)$. This can be intersected with the events above. Below $N/2$ the two central intervals are disjoint. Above $2N$ only proper powers can change, costing $O(\sqrt M\log^2(2M))$ before normalization.

Let $H$ be the prefix of the signed difference restricted to $[1/3,2/3]$ after division by $M$. Integration by parts in [C2 (4)](../spectral/fu-modes-and-central-compression.md) generates the two products $f'\overline{g(1-u)}$ and $f\overline{g'(1-u)}$ against $H$, with opposite signs. Boundary values vanish by the central $H^1_0$ embedding. The differentiation maps are bounded and the maps $f\mapsto H f$ and $f\mapsto H f(1-\cdot)$ are Hilbert–Schmidt at cost $O(\|H\|_2)$ by uniform point evaluation. This proves (3) on the original central energy space without claiming the existence of a modified Li–Liu spectral identity.

In [the progression note (2)](c2.md), squaring (1) and integrating on each of the $\varphi(d)$ rational arcs adds at most $O(dX\Delta\log^2(2X))$. The remaining Parseval bounds, proper-power corrections, periodic frequencies and symmetry in that proof persist with the coefficient cap $2\Lambda$ and the unchanged model. This route gives the full prefix estimate as well. For the central forms separately, the squared perturbation sum is $\ll H\log^4(2Y)/Y$ off $N$ and the possible target adds $O(\kappa^2)$ by the sieve, both absorbed by the right side of the progression estimate. The prefix estimate on the full interval does not follow merely from central control.

## 3. What changes at the chosen center

A distinct prime pair is a unit pair. For the common test weight, the difference between the diagonal change and the original ordered-pair contribution is
\[
 3a^2-b^2-2ab=(a-b)(3a+b).
\]
Its size is $O(L)$ because both primes lie between $N/3$ and $2N/3$. Dividing by $N$ and using the sieve gives $O_\phi(\kappa/L)$. The surviving properly powered entries contribute $O_\phi(N^{-1/2}L^2)$. Thus (4) holds for any orientation, with symmetry of $\phi$ essential. For clarity the odd moment uses the normalization
\[
 \frac{2}{N\varphi(N)}\sum_{\chi\bmod N,\ \chi(-1)=-1}
 \left|\sum_{m<N}\Lambda(m)\chi(m)\phi(m/N)\right|^2=D_\phi-G_\phi
\]
for real symmetric $\phi$. Character orthogonality over all odd characters gives the same identity for the modification. The increase is $2G_\phi+O_\phi(\kappa/L)$. It can vanish asymptotically at an already deficient target. Nontrivial zero locations alone omit the boundary terms and arithmetic coefficients needed to detect it.

## 4. A simultaneous neighborhood consequence

One may make the failure of propagation quantitative inside this class of modified functions. Fix $0<\epsilon<1/2$ and nonzero smooth real symmetric $\phi$ as above. Under the original progression input, choose $D=1$, $H=Y$ on $[Y,2Y]$. Except at $O_\phi(\sqrt Y\log^3 Y)$ even centers, the original normalized central prime sum against $\phi^2$ exceeds a fixed positive constant depending only on $\phi$. This follows by the bounded norm of $x_{M,\phi}$, the positive lower bound for $S_M$, and the proper-power estimate, or directly from [the progression statement §1](c2.md).

Enlarge each exceptional point by radius $Y^{1/2-\epsilon}$. The excluded union contains $O_\phi(Y^{1-\epsilon}\log^3Y)=o(Y)$ integers. Choose an even $N$ in the interior of the dyadic interval outside this union, at distance more than the radius from both endpoints. Apply the modification at $N$. By (3) the change at every other even $M$ in this neighborhood is $O_\phi(Y^{-1/2}\log^2 Y)$ in the arithmetic pairing, with the same upper cost for converting back to the prime-only sum. Hence all those other even centers retain a positive central prime contribution while $N$ has none in the modified support. The choice of this illustrative center uses the true mean estimate. It is independent of the construction of (1)–(4), which works at each prescribed center.

The test excludes an implication based only on the retained uniform estimates and support restrictions. The precise von Mangoldt weights, functional equation and full explicit formula are outside the retained data. No assertion about one fixed modified family at infinitely many centers follows.
