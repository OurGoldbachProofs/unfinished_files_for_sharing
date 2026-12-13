# Full-layer transfer and one Möbius test beyond the square root

12 December 2026. Batch 43. This implication takes the **bilinear estimate (T)** of [the four-row transfer](vanishing-four.md), on the extended range below, as an input. It retains the paper inputs of [the earlier comparison](bridge.md). The proof of (T) has a separate review path. The final least-prime estimate is open even with (T).

## 1. Complete removal on the entire asymmetric layer, given (T)

In the earlier transfer replace $.151$ by $.156$ and $.435$ by $.438$. The unchanged argument applies because
\[
            \frac{1+2(.15601)}{3}=.43734<.438 .
\]
Thus the three-fold choice of subproduct works throughout the original asymmetric layer. In particular, any three ordered primes satisfying
\[
 .14868\le a\le .156,\quad .500001<a+b+c\le .520,\quad
 a+b\le .33330,\quad c\le .21550
\]
may be used, with fixed extra linear restrictions, where the letters are their logarithms to base $x$. The auxiliary prime used **in proving (T)** can be selected on the dyad of the two- or three-factor product of size $P$. Its size is $P x^{-.401}$, as in [the dispersion step §8](moving-dispersion.md). It is independent of the short coefficient variable $e$ in (2) of the four-row transfer. At this stage we use the entire transfer over $e\le x^{.027}$ without a power or logarithm in the main term.

For every allowed fixed union $\mathcal Q$ of cells of the three-prime products $q$ coprime to $N$, and any coefficients $|\lambda_e|\le 1$ supported on $e\le x^{.027}$, we obtain
\[
          \sum_{n\in I} w_n\sum_{q\in\mathcal Q,\ q\mid n}
                      \sum_{e\mid n/q}\lambda_e\ll_C xL^{-C}.          \tag{3}
\]
Indeed if $(e,N)=1$, then $(q,e)=1$. Use (2) of the four-row transfer, [the elementary baseline](variable-rosser.md) and $\varphi(q)^{-1}=q^{-1}(1+O(x^{-.14868}))$. If a prime $\ell\mid(e,N)$, the true term vanishes. For the model it vanishes for $\ell<y$. Otherwise count multiples of $qe$ and sum $1/e$ over $e$ divisible by some such $\ell$, at cost $O(L^2/y)$, in addition to a negligible $O(x^{.547})$ count of endpoints before logarithmic factors. This permits the full Möbius function in §2, with no deleted primes.

## 2. A single coefficient on each divisor

Choose the old $\nu,\varepsilon,z,Y$ and smooth cutoff $\Phi$ of [the compact calculation](compact-bridge.md), with any of the floors in §3 below. Let $\psi$ be a fixed smooth compactly supported function on the real line equal to one at zero, with $0\le\psi\le1$ and $\psi(u)=0$ for $u\ge.027$. Put $d=d_-d_+$ where $d_+$ uses primes at least $z$, and $t(d)=\log d/L$. Define
\[
 J(n)=\sum_{d\mid n}\mu(d)\left[
    1_{d_+\le Y}(1+1_{\Omega(d_+)=3})\Phi(t(d))
     +\tfrac32\,1_{d_+\in\mathcal Q}\psi(t(d_-))\right].             \tag{4}
\]
The branches have disjoint support. In the second branch $\mu(d)=-\mu(d_-)$ since each selected $q$ is squarefree with exactly three distinct prime factors. Every nonzero short product in this branch has all its prime factors below $z$. Therefore the whole second sum is handled by (3) with $\lambda_e=\mu(e)\psi(t(e))$. Its divisor support is above the square root and reaches $x^{.547}$. The first sum is controlled by the old Type I input. In total $\sum_{n\in I}w_nJ(n)=o_\varepsilon(\Pi)$.

On $P^-(n)\ge z$ the second branch subtracts $3/2$ per marked triple because $d_-=1$. It therefore realizes exactly the previous rough charges, including the overlap correction, without a separate global discrepancy charge per cell. On $P^-(n)<x^\eta$ both branches have the same cancellation from Fourier inversion over $d_-$:
\[
                       \prod_{\ell\mid n,\ \ell<z}(1-e^{i\xi t(\ell)}).
\]
The large divisor sum is bounded by a constant because $\nu-2\varepsilon>1/7$. By [the compact proof §2](ford-compact.md), the full absolute loss here is $O_{\Phi,\psi}(\eta)\Pi$. In particular **no positivity of the new short polynomial on the small-factor region** is required. The argument needs no further presieve. On the retained rough support the repeated-factor loss is $o_\eta(\Pi)$.

## 3. Certified conditional prices

Use [the earlier cost program](bridge-price.py) with the global price replaced by zero and the upper limit $.154$ replaced by $.156$ throughout, including in the three-way mark deduction. Specifically any triple is supported on $a\le.156$ and on an overlap of 124, 134 and 234 the smallest label of 234 is at most $.156$. The subtracted upper bound still uses $y\le\min(.5-a-b,.520-s+a)$. The largest factor is still at least $.24$ and never marked. All carry-over envelope bounds apply above $.148$. The script changes only the price and this endpoint and retains the integer interval arithmetic. The following values are lower numerators in units of $10^{-18}$, rounded down independently in the first two columns before addition.

| $\nu$ | doubled baseline | paired gain | marked gain | sum |
|---:|---:|---:|---:|---:|
|.14970|−1067948554951282|1239396579851907|1287078401841676|1458526426742301|
|.14964|−1673072853213734|1226738582803921|1300421528765680|854087258355867|
|.14960|−2076882247743143|1245894604241940|1310049977949797|479062334448594|
|.14956|−2481006732685253|1244500060028796|1318530015338759|82023342682302|
|.14955|−2582087136223075|1244164664766961|1320251984011105|−17670487445009|
|.14950|−3087785232966584|1242505406448660|1333045902469712|−512233924048212|

A nonpositive entry means that this certificate gives no positive margin at that setting. It is no obstruction to a different method. With $\varepsilon$ fixed sufficiently small and then $\eta$ fixed sufficiently small depending on the cutoffs, the argument proves the implication
\[
  \frac1\Pi\left(\sum_{p\in I,\ p\ {\rm prime}}a_p+
       \sum_{\substack{n\in I\ {\rm squarefree}\\x^\eta\le P^-(n)<z}}
                        w_n J(n)\right)
   \ \ge\ \begin{cases}
 .00145&\nu=.14970,\\
 .00085&\nu=.14964,\\
 .00047&\nu=.14960,\\
 .000081&\nu=.14956
 \end{cases}                                                       \tag{5}
\]
for all sufficiently large even targets, given the inputs above. Each line has its own fixed test. In particular the first line only needs an upper bound $.00144\Pi$ on the new second sum at every potential miss, and the last only needs $.000080\Pi$ on its own sum.

## 4. Remaining obligation

For $p=P^-(n)<z$ and squarefree $n=pr$, pair divisors not containing $p$ with their multiples by $p$. In (4) the first multiplier of $d_+$ and the membership test are unchanged. Replace $\Phi(t(d))$ by $\Phi(t(d))-\Phi(t(d)+t(p))$ and $\psi(t(d_-))$ by $\psi(t(d_-))-\psi(t(d_-)+t(p))$ in the sum over $d\mid r$. Only these two smooth differences retain any dependence on the least prime besides the product range. As in [the compact proof §3](ford-compact.md), this leads to finitely many least-prime bands with bounded fixed right coefficients at arbitrarily small fixed additional loss.

For the marked term a special case is useful. If the least prime lies above $x^{.027}$, the second difference equals $1$ for $d_-=1$ and zero otherwise. If the least prime lies below that bound, both differences remain genuine. An estimate for all moduli in (3) does not by itself evaluate the restricted signed sum in (5), and none of the displayed numbers is a verified lower bound on Goldbach representations.
