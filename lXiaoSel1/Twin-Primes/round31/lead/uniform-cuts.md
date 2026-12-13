# R31 · Uniform cuts and quantitative parity rigidity

**Conditional result, not a twin-prime lower bound.** This note uses the R30 projection hypothesis, or on integers [its unproved fixed-residue distribution hypothesis](../../round30/repository/eh-transfer.md). It does not use a hypothesis that the twin mass vanishes. We show that a *single free parameter*, the twin mass, controls the distribution of every fixed number of positive-sized prime factors as the level approaches one. The qualitative parity principle is classical: see [Ford, pp. 1–2](https://arxiv.org/pdf/math/0401215) for the Bombieri context, and [Debouzy](https://arxiv.org/abs/1907.06393) on localizing almost-prime variables under a distribution hypothesis. We make no priority claim for the qualitative conclusion. The quantitative argument below uses exchangeability of ordinary uniform spacings.

## 1. Contract and output

Use the measures of [R30, §§1–2](../../round30/repository/parity-split.md) at minimum part \(\sigma>0\), unit total mass of the **parts**, not of the measure. Write \(\mu_\sigma=\mu_{\sigma,1}\). Assume the nonnegative measure \(\nu_\sigma\) has the same selected-list integrals as \(\mu_\sigma\) through total selected size \(1-\epsilon\), or satisfies the two-sided *measure* comparison (3) of [the arithmetic transfer](../../round30/repository/eh-transfer.md) with relative errors \(O_{\epsilon,A}(\sigma^A)\) for every fixed A. Write \(p_\sigma=\nu_\sigma(\{(1)\})\). Throughout \(\epsilon>0\) is fixed sufficiently small, then \(\sigma\downarrow0\). Only after that may \(\epsilon\) tend to zero.

On lists of \(j+1\) parts write \(h_j=d\nu_\sigma/d\mu_\sigma\) for their relative density. This notation applies when \((j+1)\epsilon<1\); its validity follows below. Put
\[
       g_j=(-1)^j(h_j-1),\qquad g_0=p_\sigma-1.
\]
Parametrize by the spacings cut out by j independent uniform points on \([0,1]\), giving a **probability** measure on their ordered spacings (density \(j!\) in the first j coordinates). The functions are symmetric in the spacings. Set \(g_j=0\) when any spacing is below \(\sigma\). Norms and expectations in this note use the uniform cuts, not \(\mu_\sigma\).

For each fixed \(j\ge1\),
\[
 \limsup_{\sigma\downarrow0}\|g_j-g_0\|_2\ll_j \epsilon^{1/4}.               \tag{1}
\]
For a fixed \(C^3\) function \(\psi\) of the first j cut locations in increasing order (bounded derivatives through order three on their closed simplex),
\[
 \limsup_{\sigma\downarrow0} |\mathbb E[(g_j-g_0)\psi]|
                 \ll_{j,\psi} \epsilon^{3/4}.                            \tag{2}
\]
No smoothness of the actual density is assumed. A related finite bound is given in (6).

## 2. An approximate martingale with no singular small-gap division

Take an integer \(n\ge j\) with \((n+1)\epsilon\le1/3\). Each list of at most n+1 parts has a part of size at least \(1/(n+1)\). Omit the largest. Selection of the other parts is within the budget, so the factorial-coordinate disintegration in R30 §1 gives absolute continuity of the full list: away from ties the singleton remainder fixes its last coordinate. The same argument on the finitely many labelled charts gives zero mass for ties. For **any** omitted part \(\rho>\epsilon\), if A denotes the other parts, the relative density is \(1+b(A)\) with the notation of R30: changing omitted part has unit absolute Jacobian and the reference density is proportional to the reciprocal of the product of *all* coordinates. By R30 (3) on the largest-part chart,
\[
       |g_i|\le 1+2\epsilon/(1/(n+1)-\epsilon)+o(1)\le 2+o(1)
                    \qquad (0\le i\le n).                               \tag{3}
\]
Here and in this section all small errors go to zero at fixed \(\epsilon,n\), uniformly up to null sets. Allowing the relative projection error above is legitimate by R30 arithmetic §4: the absolute expansion costs are \(O(\sigma^{-4})\) for a Gram test and \(O(\sigma^{-2})\) for reflection. Increments over a radius interval of length u gain the corresponding factors of u before using the error bound.

Let \(\mathcal F_i\) be the first i *labelled* independent cuts. The one-step defect
\[
 R_i=g_i-\mathbb E(g_{i+1}\mid\mathcal F_i)
\]
is a function only of the unordered spacings: adding an independent cut chooses a spacing with probability its length, then splits it uniformly. We claim
\[
                 \|R_i\|_\infty\le43(i+1)\epsilon+o(1).                 \tag{4}
\]
Indeed on a spacing \(\rho\ge10\epsilon\), the proof of [R30 (5)](../../round30/repository/parity-split.md) gives
\[
 \left|\rho b(A)+\int_{2\epsilon}^{\rho-2\epsilon} b(A,t)\,dt\right|
                       \le 34\epsilon+o(1).
\]
The earlier restriction to a specified three-mark box is unnecessary here: after choosing two small parts the remainder is at least \(6\epsilon\), enough for the difference estimate (4) there. The small-end cost stays \((20/3)2^{3/2}\epsilon\). At the large end the singleton density bound for the signed difference becomes \(1+2/7+o(1)\), so the second cost is at most \((1+2/7)(3/2+\sqrt{80})\epsilon+o(1)\). Together these are less than \(34\epsilon\). This argument uses only the extensions by selected indices allowed at that residual size. The two omitted t intervals cost at most \(8\epsilon+o(1)\) by (3), **using the largest chart on the new list**, not necessarily one of the split parts. The parity changes sign on inserting the cut. On a smaller spacing the trivial cost is at most \(4\rho+o(1)\le40\epsilon+o(1)\). A list already containing a spacing below \(\sigma\) stays outside after another cut, so its defect is zero. Summing over all spacings gives (4). There is no division by a small spacing.

## 3. An elementary symmetric projection estimate

For any symmetric statistic \(W_i\) of i iid cuts and \(1\le j\le i\), partition the first \(j\lfloor i/j\rfloor\) labelled variables into disjoint j-blocks. The centered conditional expectations of \(W_i\) on these blocks are independent and centered, and have the same norm. Each has inner product with \(W_i-\mathbb EW_i\) equal to its own squared norm. Orthogonality gives
\[
 \|\mathbb E(W_i\mid\mathcal F_j)-\mathbb EW_i\|_2
                   \le \|W_i-\mathbb EW_i\|_2/\sqrt{\lfloor i/j\rfloor}.   \tag{5}
\]
This applies to every defect as well as to the terminal statistic, because each is symmetric in the i cut labels. Telescope from j to n, subtract the total mean, and estimate the mean drift from 0 to j separately. This yields
\[
 \limsup_{\sigma\downarrow0}\|g_j-g_0\|_2\le
 \frac{2}{\sqrt{\lfloor n/j\rfloor}}+
 43\epsilon\sum_{i=j}^{n-1}\frac{i+1}{\sqrt{\lfloor i/j\rfloor}}
 +\frac{43}{2}j(j+1)\epsilon .                                          \tag{6}
\]
Bounding each defect before projecting it would lose a power. Taking \(n=\lfloor\epsilon^{-1/2}\rfloor\) proves (1).

## 4. Smooth observables see less variation

For i cuts let \(N=i+1\), with spacing vector S. Given the **unordered** spacings, every ordering is uniform. Independently the ranks \(\ell_1<\cdots<\ell_j\) of the j original cuts are a uniform j-subset of \(\{1,\ldots,i\}\). At fixed ranks their positions \(X_r\) are the corresponding partial sums of a random permutation of S, with means \(a_r=\ell_r/N\). Put \(Z=\sum S_i^2\). Sampling without replacement gives
\[
 \mathbb E[(X_r-a_r)(X_s-a_s)\mid S_{\rm unordered},\ell]
                =(\min(a_r,a_s)-a_ra_s)\frac{NZ-1}{N-1}.
\]
Indeed a single permuted entry has variance \(Z/N-1/N^2\) and two distinct entries have covariance minus this divided by \(N-1\). Integrating monomials over the flat simplex gives
\(\operatorname{Var}(Z)=4(N-1)/[(N+1)^2(N+2)(N+3)]\).
At fixed ranks after averaging spacings, \(X_r\) has the beta law with parameters \(a=\ell_r,\ b=N-a\) from the order-statistic density. Its fourth centered moment is
\[
 \frac{3ab\{ab(N+2)+2(a-b)^2\}}{N^4(N+1)(N+2)(N+3)}=O(N^{-2}),
\]
by integrating the first four powers. Thus the absolute third moment is \(O(N^{-3/2})\), uniformly in ranks.

Expand \(\psi\) to degree two at the vector of means. The constant term depends only on ranks, the conditional first degree vanishes, and the quadratic term fluctuates by \(O_{j,\psi}(N^{-3/2})\) in mean absolute value by the variance just computed. The Taylor remainder satisfies the same bound after averaging, by the third-moment estimate. Averaging the ranks and subtracting the overall mean therefore gives
\[
 \big\|\mathbb E(\psi\mid S_{\rm unordered})-\mathbb E\psi\big\|_1
                                      \ll_{j,\psi}(i+1)^{-3/2}.
\]
Consequently the covariance with any bounded function of the unordered spacings is at most this bound times its supremum norm. In the centered telescoping calculation of §3 use this in place of (5), both for \(g_n\) and each \(R_i\). The total bound is \(O_{j,\psi}(n^{-3/2}+\epsilon\sqrt n+\epsilon)+o(1)\), proving (2) with the same n.

## 5. Transfer to the original shifted prime integers

Fix a sign \(h=\pm2\) and a nonnegative fixed smooth dyadic weight V of unit integral. Assume (D) of [R30 arithmetic](../../round30/repository/eh-transfer.md) for this sign and V at a fixed \(\theta>1-\epsilon\). Let \(J_h(\phi)=H^{-1}\sum_m V(m/X)1_{\mathbb P}(m+h)\phi(m)\), \(p_X=J_h(1_{\mathbb P})\). A test \(\phi\) observes the normalized log factors of *exactly* \(k=j+1\) primes, with multiplicities, each exponent at least a fixed \(a>0\); outside that support it vanishes. Assume it is bounded, symmetric, and continuous except on a set of measure zero on the mass-one simplex (as a function of the exponents in a neighborhood of that simplex). Let \(m_\phi\) be its ordinary mass in that simplex with density \(du_1\cdots du_j/(k!\prod_{s=1}^k u_s)\). Then
\[
 \limsup_{X\to\infty}
 \left|J_h(\phi)-m_\phi\{1+(-1)^{k-1}(p_X-1)\}\right|
              \ll_{k,a,\phi}\epsilon^{1/4}.                            \tag{7}
\]
For fixed smooth symmetric tests supported away from the faces the exponent is \(3/4\). Indeed freeze \(\sigma<a\), pass to a subsequential weak limit as in R30 §3, and repeat along a subsequence realizing the upper limit. No relevant mass is lost: ties from repeated large primes are negligible, and the limiting densities are absolutely continuous by the largest-chart argument. The test against the flat spacing probability is \(\psi=\phi/(j!\,k!\prod u_s)\) in spacing coordinates. It is bounded under the fixed cutoff and smooth for smooth interior tests. Apply (1) or (2), then send \(\sigma\) down at fixed \(\epsilon,n\). The claim also covers \(k=1\) by the definition of \(p_X\).

If (D) holds at **every** fixed level below one, (7) gives
\[
 J_h(\phi)=m_\phi
 \begin{cases}
 p_X,& k\ \mathrm{odd},\\
 2-p_X,& k\ \mathrm{even}
 \end{cases}
 +o(1).
\]
In particular with the original cutoff .265, the three classes have respective masses \(p_X,\ c_2(2-p_X),\ c_3p_X\) up to vanishing error. There is no assumption \(p_X\) converges. If \(p_X\to0\), the entire three-factor row can vanish while the two-factor row approaches \(2c_2\). The result is a rigidity assertion under a stronger, unavailable input, **not** a way of deriving the missing positive twin mass from it alone.
