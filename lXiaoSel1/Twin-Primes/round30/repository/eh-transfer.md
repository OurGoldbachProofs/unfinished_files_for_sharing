# R30 · Transfer of the parity alternative to a fixed residue-class hypothesis

**Conditional theorem on genuine integers.** The distribution bound below is an unproved assumption, not an available level of distribution. This argument is not a proof of twin primes, either unconditionally or under this hypothesis alone.

## 1. Input and output

Let \(V\ge0\) be a fixed smooth function supported in \((1,2)\), with integral one, \(L=\log X\), \(H=\mathfrak S X/L^2\), \(\mathfrak S=2\prod_{p>2}(1-1/(p-1)^2)\). Write \(P\) for the prime indicator and \(F\) for exactly four prime factors of which three lie in \((X^{.144},X^{.272}]\), the last above \(X^{.272}\). Define
\[
 [A,B]=H^{-1}\sum_n V(n/X)A(n)B(n+2),\quad PF=[P,F]+[F,P].
\]
The ordinary single-variable mass of F is \(f\in(.10639,.10642)\) by [batch 05 §3](../../community/batch05/arithmetic-targets.md).

Fix **one** shift \(h\in\{-2,2\}\). Suppose, for some fixed \(0<\epsilon\le.001,\ 1-\epsilon<\theta<1\), that
\[
 \sum_{\substack{d\le X^\theta\\ d\ \mathrm{odd\ squarefree}}}
 \left|\sum_{d\mid m}V(m/X)P(m+h)
                 -{I_h(X)\over\varphi(d)}\right|=o(H),\qquad
 I_h(X)=\int_X^{2X}{V(u/X)\over\log(u+h)}\,du .                 \tag{D}
\]
Here the sum \(\sum_{d\mid m}\) inside the absolute value means the sum **over m divisible by fixed d**. Only one residue \(h\bmod d\), one weight V and this error scale are used, not a maximisation over progressions or cutoffs. The same proof works along any sequence on which (D) holds. This is an Elliott–Halberstam-type input near level one for ordinary primes.

Put \(J_h=H^{-1}\sum_m V(m/X)P(m+h)F(m)\). Then
\[
       \liminf_{X\to\infty}\big(2J_h+120[P,P]\big)\ge4f-4400\epsilon .       \tag{1}
\]
For h positive \(J_h=[F,P]\); for h negative \(J_h=[P,F]+o(1)\), translating V by two at cost \(O(1/H)\). The same applies to the twin term. For both signs with **the same V**, (1) gives
\[
       \liminf(PF+120[P,P])\ge4f-4400\epsilon .
\]
For example \(\theta=.99996,\ \epsilon=.00005\) force the right hand side above .20556, hence if \([P,P]\to0\) the batch 05 PF threshold .18 holds with room. If additionally \(\limsup[Z,Z]\ge3.53\) for that same V, the [batch 05 reduction](../../community/batch05/arithmetic-targets.md) would then contradict vanishing twins. No bound of that size on ZZ follows here. The hypothesis does not require a zero twin count, and no independence of the two factors of a shifted pair is assumed.

## 2. A uniform projection approximation with a fixed presieve

Take \(\sigma>0\) sufficiently small depending on the fixed gap \(\theta-(1-\epsilon)\). **First hold it fixed and let \(X\) tend to infinity**. Put \(w=X^\sigma\); keep only squarefree m with every prime factor \(>w\), and view their prime exponents \(u_p=\log p/\log X\) as unordered parts. Give these partitions weight \(V(m/X)P(m+h)/H\). Repeated factors may be discarded even in selection tests: \(\#\{m\le2X:p^2\mid m\text{ for some }p>w\}\ll X/w\) and after presieving there are boundedly many parts at fixed \(\sigma\). The condition at 2 is automatic for large X.

Set \(\theta_0=1-\epsilon\), and choose a fixed \(\theta_0<\theta_1<\theta\). For any nonnegative continuous symmetric kernel \(\Phi\) of the selected parts, supported on \(\sum T<\theta_1\), consider the integral of \(\sum_{T\subseteq U}\Phi(T)\). The selected parts give a squarefree number d whose factors exceed w and \(d\le X^{\theta_1}\). For each fixed \(\sigma\) the kernel and number of selected parts are bounded. We show that the integral differs in the limit from
\[
    {I_h(X)\over H}
    \prod_{2<p\le w}\left(1-{1\over p-1}\right)
    \sum_{d}{\Phi(\{\log_X p:p\mid d\})\over\varphi(d)}           \tag{2}
\]
by a **relative** \(O_A(\sigma^A)\), for every fixed A. The sum runs over the d just specified, including 1. By a relative estimate we mean both upper and lower inequalities, allowing an additional \(o_{X\to\infty}(1)\) at fixed \(\sigma,\Phi\) before passing to limits.

To see this directly, split the odd primes \(\le w\) into blocks
\[
   w^{2^{-j-1}}<p\le w^{2^{-j}},\qquad j=0,1,\dots
\]
ending when the upper endpoint is below 3. In block j upper-bound absence of prime divisors by even Bonferroni through \(r_j=2\lceil\sigma^{-1/2}\rceil+2j\) terms in degree, lower-bound by one extra term. Call the bounds \(U_j,L_j\). With \(U_j\ge0\) the product indicator lies between
\[
 \prod_j U_j-\sum_j (U_j-L_j)\prod_{i\ne j}U_i
 \quad\text{and}\quad\prod_j U_j .
\]
The first follows by telescoping, replacing every other indicator by its nonnegative upper bound in the error terms. In each expanded expression the auxiliary divisor e has coefficients of modulus at most one: a correction has exactly \(r_j+1\) selected primes in a unique offending block, while every other block has degree \(\le r_i\). Moreover
\[
    e\le X^{\sigma\sum_{j\ge0} 2^{-j}(r_j+1)}=X^{O(\sqrt{\sigma})}.
\]
Choose \(\sigma\) so that \(de\le X^\theta\). Distinct decompositions do not collide since the factors of d and e are separated by w. Thus (D) bounds the entire normalised remainder by \(o(1)\|\Phi\|_\infty\) for either bound. This uses neither a growing divisor coefficient in (D) nor a uniform assertion for an individual large d.

In the main terms \(1/\varphi(de)=1/(\varphi(d)\varphi(e))\). Each block has \(\sum_p 1/(p-1)\le C\) uniformly by Mertens, and its local product is bounded below by \(e^{-2C}\). The difference of its even and odd sums is at most \(C^{r_j+1}/(r_j+1)!\). The sum of these relative errors over all j is \(O_A(\sigma^A)\) for every A. Multiplying the bounds proves (2).

## 3. Passage to continuous measures

For fixed \(\sigma\), \(I_h(X)\sim X/L\); the product in (2) is asymptotic to \(\mathfrak S e^{-\gamma}/(\sigma L)\), since dividing each odd local factor by \(1-1/p\) gives \(1-1/(p-1)^2\). Prime harmonic summation replaces the d sum by the integral of \(\Phi\) over free lists with measure \(\mathcal N_\sigma\), meaning the unit empty-list atom and \(1/k!\prod du_i/u_i\) on k arbitrary parts \(\ge\sigma\). The error from ties in this replacement vanishes at fixed cutoff. Thus the limiting reference is
\[
             {e^{-\gamma}\over\sigma}\int\Phi(T)\,d\mathcal N_\sigma(T).
\]
Its relative difference from the corresponding projection of the ordinary partition measure \(\mu_{\sigma,1}\) is \(O_A(\sigma^A)\) on this support. Indeed the latter has multiplier \(n_\sigma(1-\sum T)\), where \(n_\sigma(t)=\omega(t/\sigma)/\sigma\) is the Buchstab density from [parity-split §2](parity-split.md). Its argument before division by \(\sigma\) is bounded below by \(1-\theta_1>0\). The limit d of \(\omega\) there is \(e^{-\gamma}\): taking a Laplace transform of the unrestricted convolution exponential at cutoff one gives
\[
  1+\int_1^\infty e^{-st}\omega(t)\,dt
  =\exp\left(\int_1^\infty e^{-st}\,{dt\over t}\right)\sim e^{-\gamma}/s
       \quad(s\downarrow0)
\]
by the Euler constant integral, whereas the left is asymptotic to \(d/s\).

The empty-selection test gives bounded mass at fixed \(\sigma\). Since \(\sum U=1+O(1/L)\), the partition measures have subsequential weak limits \(\nu_\sigma\) on a finite disjoint union of compact ordered simplices (sort the parts to represent the unordered measure). Every limit is supported at total one. Selection sums for continuous kernels are continuous on this union. The resulting two inequalities extend from these kernels to **all Borel sets** of the projection on \(\sum T\le\theta_0\), by regularity and the open slack to \(\theta_1\). Consequently, as measures on selected lists through \(\theta_0\),
\[
 (1-\eta_\sigma)\operatorname{Proj}\mu_{\sigma,1}\ \le\
     \operatorname{Proj}\nu_\sigma\ \le\
 (1+\eta_\sigma)\operatorname{Proj}\mu_{\sigma,1},\qquad
       \eta_\sigma=O_A(\sigma^A)\quad\text{for every fixed A}.         \tag{3}
\]
The singleton event is a separate component. The boundary of F carries no limiting mass: each boundary would require a part at a or b, excluded by absolute continuity of the one-part selections in (3). No prime or four-factor event under study is lost by this presieve for fixed \(\sigma<a\), apart from negligible repeated factors.

## 4. Stability of the parity calculation

For completeness, [parity-split](parity-split.md) allowed exact projections. Here is why its estimates are unchanged under (3). Disintegrate on each ordered prefix A against the **ordinary** \(\prod dx_i/x_i\), not the actual projection mass. Appending arbitrary additional selections and summing over the choices of ordered marks among the union is a positive operation. Hence every conditional selection measure in that proof is between \(1\pm\eta_\sigma\) times the corresponding ordinary measure, almost everywhere, with the same error. This is true for all lengths at each fixed \(\sigma\) and does not introduce a factorial. In particular it applies to selecting the entire small list in the large-end estimate.

For the Gram estimate (2) of that proof the total absolute projected cost of expanding \(S_r S_s\) is \(O(\sigma^{-4})\): the two exclusive groups and the common group each have free-list mass \(O(1/\sigma)\) on the unit interval, and the remainder density is \(\le1/\sigma\). Thus the induced error is \(O(\eta_\sigma\sigma^{-4})\), smaller than every power. For \(r<\sigma\) the mass bound incurs at most the factor \(1+\eta_\sigma\). All small-deletion bounds and the singleton envelope continue to hold. Reflection uses the projection of \(S_{\rho-r}\), whose absolute cost is \(O(\sigma^{-2})\); the identity for its signed integral therefore incurs \(O(\eta_\sigma\sigma^{-2})\), uniformly also after an interior part is marked. In the large-end estimate the full singleton density is bounded using the same square, not assumed known. Every other step is positivity, genuine consistency of disintegration of a single measure, or the ordinary reference calculation. The \(o(1)\) in that proof still tends to zero uniformly as \(\sigma\downarrow0\).

Finally take a subsequence approaching the liminf in (1) (there is nothing to prove if it is infinite), extract a further subsequence for each fixed small \(\sigma\), and apply the stable bound to its limit. The left side has not changed; the error tends to zero with \(\sigma\). This proves (1) without any interchange involving a variable-length prime decomposition at the arithmetic limit.
