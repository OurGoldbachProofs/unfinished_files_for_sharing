# UR · What if the order of the two averages is reversed?

Use the population, scales and conventions of [anchor](anchor.md). For its first column put
\[
                  M_*=2u\prod_{\ell>2}\left(1+\frac1{(\ell-1)^3}\right).
\]
This is the mean predicted by its table (3). The open question UR uses \(H=X,\ u=1\). Does
\[
                  \sup_{n,p_0}\left|\mathbb E_r Z_0^*-M_*\right|
                           \longrightarrow 0                         \tag{U}
\]
over **all** (1)–(2)? The difference from the proved almost-all assertion is the supremum over n. Holding the anchor label fixed is essential here. No primality of n or \(n+2\) is requested.

## 1. A uniform upper bound

Fix \(0<\sigma\le1\). When \(X^\sigma\le H\le X\), the following unconditional bound is uniform in (1)–(2):
\[
       \mathbb E_r Z_0^*
          \le \left(\frac{4 L}{\log H}+o(1)\right) M_* .            \tag{1}
\]
At \(H=X\) the upper price is four, not one. This pays a genuine prime r; discarding it and imposing a two-dimensional upper sieve would not give this price.

Here are the details. Fix \(p\ne p_0\) and let \(f=n+(p-p_0)q\), where \(q=(n-2r)/p_0\). For r in the specified unit progression the local probabilities of \(\ell\mid f\) in the prime model are
\[
   v_2=0,\quad v_{p_0}=1/p_0,\qquad
   v_\ell=\begin{cases}
          0&\ell\mid np(p-p_0),\\
          1/(\ell-1)&\text{otherwise}
       \end{cases}
                    \quad(\ell\ne2,p_0).
\]
Indeed the forbidden class of r, when available, is \(np/(2(p-p_0))\) modulo \(\ell\). A zero slope gives a nonzero constant by (1) of anchor. At \(p_0\) one lift out of \(p_0\) is excluded. Write
\[
                     S(p)=\prod_\ell\frac{1-v_\ell}{1-1/\ell}.
\]
It is bounded below by a fixed positive constant. Uniformly in \(p_0,n\),
\[
                      L^{-1}\sum_{p\ne p_0} S(p)=M_*+o(1).            \tag{2}
\]
This is the \(t=1,\ i=0\) calculation of anchor §3: the local factors are exactly \(\beta_\ell\), with the fixed factor 2 included. Extending from \(L^D\) to the full product costs a relative \(o(1)\) uniformly by the reciprocal bound for divisors larger than \(2P\).

Use squarefree d supported on \(v_\ell>0\), extending v multiplicatively. Fix a small \(\eta>0\), take \(R=H^{1/4-\eta}\), write \(h_\ell=v_\ell/(1-v_\ell)\) and \(J=\sum_{d\le R}\prod_{\ell\mid d}h_\ell\) on this support. Then
\[
                 J=\frac{\log R}{S(p)}+O((\log L)^C)
                   =(1+o(1))\frac{\log R}{S(p)}.                     \tag{3}
\]
For the proof extend \(h_\ell=0\) where appropriate, and convolve \(j(d)=\mu^2(d)\prod_{\ell\mid d}h_\ell\) as \(j=a*(1/n)\) with the latter notation denoting the sequence of reciprocals. The multiplicative sequence a has
\(a(\ell)=h_\ell-1/\ell,\ a(\ell^2)=-h_\ell/\ell\), with higher powers zero. At primes outside the exceptional divisors of \(2np p_0(p-p_0)\) both coefficients are \(O(1/\ell^2)\); at the others the first is \(O(1/\ell)\). Thus
\(\sum|a(d)|(1+\log d)\ll(\log L)^C\)
by the product bound in anchor (8) and the corresponding log sum: use \(\sum_{\ell\le L}\log\ell/\ell=O(\log L)\) and \(\sum_{\ell>L,\ \rm exceptional}\log\ell/\ell=O(1)\). This implies (3) by the harmonic sum and \(\sum a(d)=1/S(p)\), using \(S(p)\ll(\log L)^C\) as in (8).

Use the Selberg weights of anchor §4 with v in place of g. Their modulus is at most
\(\prod_{\ell\mid d}(1-v_\ell)^{-1}\ll \log^2 R\).
For squarefree \(d\le R^2\) the count of prime r in the progression with \(d\mid f\) has main term \(|\mathcal R|v(d)/(p_0-1)\); finitely many forbidden primes dividing d cannot equal the prime r since \(d<H\). The combined congruence is one unit class modulo \(p_0d\), including the lift if \(p_0\mid d\). Use the maximal-residue Bombieri–Vinogradov theorem exactly as in [critical-rows §3](../batch20/critical-rows.md), since \(p_0R^2\le H^{1/2-\eta}\) eventually. For clarity the maximum discrepancy \(e_d\) at these moduli satisfies \(\sum e_d\ll_A H L^{-A}\) for every A. The lcm multiplicity is at most \(3^{\omega(d)}\); \(\sum 9^{\omega(d)} e_d\ll H L^{O(1)}\) by \(e_d\ll H L^2/d\) and the Euler product. Cauchy absorbs the multiplicity and weight costs to any fixed precision. The initial denominator is given by Siegel–Walfisz to the same precision. Consequently
\[
        \Pr_r(f\ {\rm prime})\le J^{-1}+O(L^{-10})
                  \le (1+o(1))S(p)/\log R+O(L^{-10}).
\]
Sum by (2), take X large for each fixed \(\eta\), then let \(\eta\downarrow0\). This yields (1).

## 2. A shorter range for almost every n

Even for \(X^{1/3+\xi}\le H\le X\), \(0<\xi<1/3\), and any prescribed \(A>0\), one has
\[
                 \mathbb E_r Z_0^* = M_*+o(1)                         \tag{4}
\]
simultaneously for all \((n,p_0)\) in (1)–(2) of anchor outside \(O(X L^{-A})\) integers n. The same holds for the second column with the corresponding mean.

Indeed use [short-pairs §2 (3)](../batch21/short-pairs.md) with \(p'=p_0\) and the second factor replaced by the **arbitrary** 1-bounded function \(c(p_0q+2r)\) needed in anchor (5). Its proof used only the bounded norm in Parseval, hence allows this substitution. For the second column translate the target by 2; the fixed margins in the two interval cutoffs and the exceptional-measure bound are unchanged. We can keep the von Mangoldt weights in (5), divide by L, and use the \(1+O(\log L/L)\) relative comparison to unweighted prime hits **after** obtaining bounded weighted means, so no extra cutoff at the target is needed. Prime powers are negligible in the box estimate by counting their possible values at each r.

The cutoff of the short-pairs comparison differs on the two q pieces. For any given n and \(p_0\) a split at \(q=1.5X\) is just a division of the interval of r into at most two intervals. Apply the maximal-residue and maximal-endpoint Bombieri–Vinogradov theorem for these pieces, or the following elementary reduction to fixed endpoints: take a grid of \(L^B\) intervals on the r window, estimate all grid endpoints by the ordinary maximal-residue theorem with arbitrarily high log precision and sum. An endpoint between grid points costs at most \(O((1+H/(L^B p_0))L)\) in the **unexpanded** weighted model by the progression count and the normalization \(O(L^{1/10})\); the main term for the extra length pays the same order. Take B sufficiently large relative to the desired precision. For an arbitrary interval the predicted mass is its ordinary length divided by H, by partial summation of the prime number theorem up to a relative \(O(1/L)\) correction; at high precision simply retain the exact unconditioned prime population of each piece instead of its length.

The proof of anchor (6) now uses \(w\) of size \(\exp((\log Y)^{1/10})\) for \(Y=.99pX\) or \(1.49pX\). The Bonferroni orders must be increased to \(s=\lceil C_A\log L\rceil\), with an appropriately large constant: the sum of reciprocal primes through w is \(O(\log L)\), the gap after normalization is smaller than any prescribed inverse log power, and \(p_0w^{s+1}\le H^{1/3}\) eventually. The product for either piece can be replaced by the same infinite product with relative error \(o(1)\), because all exceptional prime divisors above w have reciprocal sum \(O(L/w)\). For the second column use \(v_\ell=0\) off \(2,p_0\) at exceptional slopes or a vanishing intercept \(np+2p_0\), and the corresponding local factor in (6); the same tail bound holds. Thus the main terms add, with no loss near a q endpoint. The proof of (5) of anchor and its union bound give (4).

## 3. Boundary labels and unbounded moments

In the original \(5/8+\xi\) range the statement in anchor §5 for a uniform representation extends to **all fixed mixed moments**. Here one must check, not just discard, the \(O(1)\) boundary labels. For each of them extend r to its full window, keeping its progression: all resulting q are still odd and in \((X/2,3X]\) for X large. For any fixed t distinct pairs \((p_j,i_j)\) with \(p_j\ne p_0\) (a p may occur with two distinct types), the \(t+1\) forms in j from anchor §4, namely r and the t outputs, have nonzero slopes and pairwise determinants. Determinants against r have size \(np_j+2i_jp_0\); between two outputs use the expression in anchor (7) up to sign and a factor 2. For equal labels and unequal types it is \(\pm4(p-p_0)\), nonzero. Thus the integer upper-sieve proof there applies with \(t+1\) roots, removing all primes at most \(2(t+1)\), the slope and determinant divisors; use \(y=R^{1/(4(t+1))}\) in that argument. The joint count is
\(O_t((H/P)(\log L)^{C_t}/L^{t+1})\).
Summing the \(O_t(L^t)\) label assignments and dividing by the full representation population \(\gg_{\epsilon,u} L H/(P\log H)\) gives a vanishing contribution. This is not a pointwise moment assertion on a possibly tiny boundary progression.

## 4. Why UR is not the same as a row variance

At \(H=X\), (4) leaves very few n, but they are completely uncontrolled at the level of the claimed asymptotic. Formula (1) still allows a zero at such n. For fixed \(p,p_0,n\), the two true primes required in the first column obey
\[
                       p_0 f+2(p-p_0)r=pn .
\]
They cannot be replaced by nearly prime values. The question allows averaging p over only about \(\log X\) choices, not p over an arbitrary power of X. A strict improvement to the uniform upper constant, or a positive uniform lower bound, would be meaningful progress even without (U). Since every fixed \(p_0\) in the interior has a nonempty prime progression, (U) would force another true prime on some representation for each such anchor. It would not force n and \(n+2\) themselves to be prime.
