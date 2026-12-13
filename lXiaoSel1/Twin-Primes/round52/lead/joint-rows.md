# R52 · Multiple ordinary multiplier rows at the same prime

**Scope.** A consequence of the *analytic transfer* in [R51 §§2–4](../../round51/lead/wide.md), not of its one-row conclusion. This relies on our modifications of [Hughes v1](https://arxiv.org/html/2612.15815v1), with the same research status as R51. Unlike the two directions in R51, all conditions in a pattern here use **one and the same prime q**. The multipliers are separate variables. This argument does not cover their diagonal.

## 1. Statement

Fix an integer \(s\ge1\), and reals \(C>0,\ A,b,\beta,\tau\ge0\). Set \(L=\log Y,\ \ell=\log L\). For \(1\le i\le s\) let
\[
 \frac{\log D_i}{\ell}\longrightarrow\infty,\qquad
 \log D_i\le C\sqrt{L\ell},\qquad
 I_i\subset(D_i,2D_i],\qquad |I_i|\ge D_i L^{-b}.
\]
Take \(\mathcal D_i\) to be the odd integers in \(I_i\) in any one class modulo \(m_i\le L^\tau\) compatible with oddness. Products of these sets have the ordinary counting measure.

Outside \(o(\prod_i|\mathcal D_i|)\) tuples \(\mathbf d\in\prod_i\mathcal D_i\), the following assertion holds simultaneously for all parameters listed below. For each i let
\[
 F_i(t)=d_i(a_i t+b_i)+h_i,\quad 1\le a_i\le L^\tau,\quad
 |b_i|\le L^\tau,\quad h_i=\pm2
\]
with integer coefficients. Require the forms \(t,F_1(t),\ldots,F_s(t)\) to be pairwise nonproportional. Fix \(1\le Q\le L^\tau\) and a class r with \((r\prod_i F_i(r),Q)=1\). Write \(\nu_p\) for the number of **distinct** unit residues t modulo p on which some \(F_i\) vanishes. For \(p\nmid Q\) require \(\nu_p<p-1\). Put
\[
 \mathcal S_Q=\frac1{\varphi(Q)}
 \prod_p \left(1-\frac1p\right)^{-s}
 \left(1-1_{p\nmid Q}\frac{\nu_p}{p-1}\right).                       \tag{1}
\]
Then for every interval \(J\subset(Y,2Y]\) of length at least \(Y L^{-\beta}\),
\[
 \#\{q\in J:q\equiv r\bmod Q,\ q,F_1(q),\ldots,F_s(q)
                      \text{ all prime}\}
 = (1+O(L^{-A}))\,\mathcal S_Q
       \int_J\frac{dt}{\log t\prod_i\log F_i(t)} .                     \tag{2}
\]
The little-oh is uniform with any prescribed common divergent lower bound on \(\log D_i/\ell\). The form parameters may be selected **after** the tuple. Only the exceptional fraction, not its rate, tends to zero.

## 2. A replacement in one coordinate

Use the given \(D_i\) and height \(Z_i=YD_i/2\) in R51. The conditions hold with C enlarged by one, since \(L_i=\log Z_i=(1+o(1))L\). Enlarge b and \(\tau\) by one if necessary. We also allow transfer scales \(x=2^j Z_i\), \(0\le j\le\lceil\log_2(20L^\tau)\rceil\). This harmless extension of the upper 8 in R51 concerns only its analytic input. Indeed \(\log x=L_i+O_\tau(\ell)\), so the initial threshold \(L_i^{2M_0 H}\) still exceeds \((\log x)^{M_0 H}\); the profile, total length and entropy bounds are unchanged with this same C enlargement. The localization, path and endpoint estimates there use x at its own height. We do not change the list of acceptable d with j.

Choose a fixed \(H\ge10^{14}(2+C)^2+100(s+1)(1+A+b+\beta+\tau)=:H_{\min}\). Let \(\mathcal E_{i,H}\) be the acceptable multipliers of R51 at \(T=2M_0H\) in \(\mathcal D_i\), so the small part u satisfies \(u\le L_i^H\). For the model on this coordinate use
\[
 B_{i,H}(q)=\Lambda_{(\log x)^{B_0H}}(F_i(q))
                     \quad\text{where }x<F_i(q)\le 2x.
\]
The indicated partition always covers the q range. For **any** function g of q of modulus at most one, fixed independently of the varying \(d_i\), we have
\[
 \sum_{d_i\in\mathcal E_{i,H}}\left|
    \sum_{Y<q\le 2Y} g(q)\{\Lambda(F_i(q))-B_{i,H}(q)\}\right|
 \ll_H YD_i L^{-890H}.                                                \tag{3}
\]
Here q can run over all integers. Indeed, for fixed u write \(d_i=uP\) and use the transfer on \(P n+h_i\) with \(n=u(a_i q+b_i)\), which recovers q uniquely. A mask on the full product P chooses the absolute-value phase, separately for each scale, u and Good coloring. The cost of summing over u, profiles and the random-color cover is \(O_H(L_i^{H+2.21})\) as in R51 §5. Summing the individual \(O_H(x(\log x)^{-900H})\) costs a geometric sum \(O_\tau(L^\tau YD_i)\) in the x factor. This proves (3). The bound remains valid on any further subset of \(\mathcal E_{i,H}\).

## 3. Simultaneous products

For each coordinate use [the progression version of the finite cover](../../round51/correlation/progression-cover.md) with allowance \(1/(2M_0)\), at cutoffs \(T\ge2M_0H_{\min}\). With a fixed \(\epsilon>0\) choose finitely many trials so that the union of acceptable sets misses a fraction at most \(\epsilon+o(1)\) in each coordinate. Assign each covered integer its first acceptable H, independently of all the other coordinates. Work first on one product of assigned sets, writing \(B_i=B_{i,H_i}\).

For a fixed subinterval J and test parameters, put \(g_0(q)=1_{\{q\in J,\ q\ {\rm prime},\ q\equiv r\bmod Q\}}\). Telescope
\[
 \prod_i\Lambda(F_i(q))-\prod_i B_i(q)
   =\sum_i(\Lambda(F_i(q))-B_i(q))
        \prod_{j<i} B_j(q)\prod_{j>i}\Lambda(F_j(q)).
\]
For the ith term fix all \(d_j,\ j\ne i\). Multiply the last two products by \(g_0\) and divide by \((3L)^{s-1}\); this is a permissible g in (3), since every fixed model factor is \(O_{\mathbf H}(\ell)\) by Mertens. **It need not be the same function for different choices of the other coordinates.** Taking the absolute value after the q sum and summing over the assigned tuples gives an error
\[
 \ll_{\mathbf H} Y\prod_i D_i \ L^{s-1-890 H_{\min}} .                 \tag{4}
\]
We used no independence of the prime events. Restrictions such as admissibility can be imposed on the outside nonnegative sum. By contrast, identifying two of the varying \(d_i\)'s would make the test on the other coordinate depend on the varying row, invalidating this argument.

## 4. Model and endpoints

Uniformly for each admissible tuple in the product and each J, we have
\[
 \sum_q g_0(q)\prod_i B_i(q)
   = \mathcal S_Q\int_J \frac{dt}{\log t}
      +O_{\mathbf H}(Y L^{-500H_{\min}}).                            \tag{5}
\]
To see this, cut the t interval at all model scale changes; there are at most \(O_s(1+\ell)\) pieces. Write \(w_i\) for their fixed cutoffs on one piece. At primes dividing Q no exclusion is needed. At each other prime \(p\le\max w_i\), exclude the union of the unit roots of the forms with \(p\le w_i\); denote its size by \(v_p\le s\). Truncate inclusion-exclusion at two adjacent even and odd orders around \(100\ell\). For the main-term tail,
\(\sum v_p/(p-1)=O_{\mathbf H,s}(1+\log\ell)\), so the factorial bound saves every fixed power of L.

For the errors, a squarefree modulus f formed in this truncation, coprime to Q, gives at most \(s^{\omega(f)}\) reduced classes modulo Qf. The moduli are \(\le\exp(O_{\mathbf H}(\ell^2))\). If E(m) is the maximal prime counting progression error up to \(2Y\), over reduced classes and endpoints, then
\[
 \left(\sum_f s^{\omega(f)} E(Qf)\right)^2
 \le\sum_f E(Qf)\ \sum_f s^{2\omega(f)} E(Qf)
 \ll_{N,\mathbf H,s} Y^2 L^{-N}
\]
for every fixed N. Indeed use the classical prime Bombieri–Vinogradov estimate as in R50 for the first factor; in the second use \(E(Qf)\ll Y/\varphi(f)\) and the Euler product over the allowed primes, \(\ll_{\mathbf H,s}(1+\ell)^{O_s(1)}\). Thus the cutoff normalizations cost only powers of \(1+\ell\).

Up to \(w_*=\min w_i\) the local factors are exactly those in (1). For larger primes, outside the divisors of
\[
 Q\prod_i d_i a_i(d_i b_i+h_i)
 \prod_{i<j}\big[d_i a_i(d_j b_j+h_j)-d_j a_j(d_i b_i+h_i)\big],
\]
all active roots are distinct units. The logarithm of the absolute value of this nonzero integer is \(O_{s,\tau}(L)\). Thus both the truncated product beyond \(w_*\) and the full tail there are \(1+O_s((1+L)/w_*)\), with constants allowed to depend on the fixed range. The denominator factors in the prime product at p occur only once for each active form. The primes without coincidences cost \(O_s(p^{-2})\). By the same argument \(\mathcal S_Q\gg_s1/\varphi(Q)\), and \(\mathcal S_Q\ll_s (1+\ell)^s/\varphi(Q)\) by bounding directly up to L. Since \(w_*\ge L^{B_0H_{\min}}\), (5) follows.

Use initial intervals in q with a grid of \(\lceil L^{100H_{\min}}\rceil\) steps. Test (4) at threshold \(Y L^{-100H_{\min}}\). There are at most \(O_s(L^{(2s+2)\tau})\) coefficient and progression choices, apart from the grid. Hence outside \(O_{\mathbf H}(\prod D_i\,L^{-680H_{\min}})\) assigned tuples all admissible tests pass. This is \(o(\prod|\mathcal D_i|)\), since \(|\mathcal D_i|\gg D_i L^{-b-\tau}\). Each true weighted initial sum is nondecreasing and the model integral varies by \(O_s(YL^{-100H_{\min}})\) in a step. The contribution of proper prime powers of any \(F_i(q)\) is \(O_s(Y^{1/2+o(1)})\) **per tuple**, by injectivity in q and \(F_i(q)\le Y^{1+o(1)}\). Subtract endpoints and partially sum against the decreasing positive \(\prod_i1/\log F_i(t)\). The count error is \(O_{\mathbf H}(Y L^{-s-100H_{\min}})\), compared with main term \(\gg_s Y L^{-1-s-\beta-\tau}\). Thus the common numerical tolerance \(L^{-A-1}\) in relative error works eventually, independently of the particular finite list. Summing the exceptional counts over its finitely many products, then letting \(\epsilon\downarrow0\), proves (2).

## 5. Close, distinct multipliers with every sign pattern

For example take all \(I_i=(D,D+D/L^b]\) and all odd d in them divisible by \(\prod_{2<p\le s+1}p\), with \(a_i=1,\ b_i=0,\ Q=1\). These fixed progressions are permitted on enlarging \(\tau\) if necessary. Repeated d have zero limiting proportion. Every one of the \(2^s\) sign vectors is admissible: there are no forbidden units at primes up to \(s+1\), and at most s beyond. Thus almost every ordered tuple of these distinct, relatively close odd multipliers has the predicted count in every J for each pattern. The common prime q may change with the pattern. In particular for s=2 one gets, on the same tuple, many q with \(q,d_1q+2,d_2q-2\) all prime and many with the two signs reversed. This is **not** the corresponding diagonal statement: there is no inference for \(d_1=d_2\), and a fortiori none for a specified multiplier 1.
