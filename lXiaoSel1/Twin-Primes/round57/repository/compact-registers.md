# R57 · Compact bands and the six-factor reverse row

**Status and scope.** Paper alteration of the proof in [Hughes v1](https://arxiv.org/html/2612.15815v1#S8), not a direct invocation of its theorem with small K. We use the absolute-row register estimate [R50, §§1–2](../../round50/repository/few-tags.md) and the finite starting-height audit [R52, §2](../../round52/repository/fixed-order.md). The improvement is twofold: the reverse direction needs only six prime slots when the row index need not be prime; the slots need **no internal separation** except for one anchoring slot dominating the product of the rest. This has no consequence for the single coefficient \(d=1\).

## 1. Parameters and statement

Let \(Y\to\infty,\ L=\log Y,\ \ell=\log L,\ h=\pm2\). Take \(K=6\) for integer rows and \(K=8\) for prime rows. Put \(c_0=10^6\), and fix \(F\ge 2M_0\), where \(M_0\) from R52 §2 may be increased by an absolute constant so \(M_0\ge c_0\) and \(F\) exceeds the model cutoff exponent \(B_0\) there by at least 1. Choose
\[
 P_i=L^{F_i},\quad F_i\ge F,\quad F_K\ge c_0+\sum_{i<K}F_i,
 \qquad D=\prod_i P_i .
\]
The exponents are fixed. Use disjoint prime intervals \(\mathcal P_i\subset (P_i,1.1^{1/K}P_i]\) with fixed positive relative widths; in particular the first \(K-1\) intervals can all lie in a common band. Put \(\mathcal D=\{\prod_i p_i:p_i\in\mathcal P_i\}\), \(V_i=\sum_{\mathcal P_i}1/p,\ V=\prod_i V_i\). Then \(V_i\asymp 1/\ell,\ \#\mathcal D\asymp DV\). Write
\[
 \mathfrak S(q)=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
       \prod_{\substack{p\mid q\\p>2}}\frac{p-1}{p-2}.
\]
For all but relative \(O_A(\ell^{-A})\) of the odd integers in \((Y,1.1Y]\) at \(K=6\), or the primes in that interval at \(K=8\), simultaneously for both shifts, for every fixed \(A>0\),
\[
 {1\over\#\mathcal D}\sum_{d\in\mathcal D}1_{dq+h\ {\rm prime}}
     ={ \mathfrak S(q)\over L}(1+O_A(\ell^{-A})).                    \tag{1}
\]
In particular the multiplier height can be \(D=L^{10F+c_0}\) and \(L^{14F+c_0}\), respectively. This is a comparison **at fixed base cost F**, not a numerical optimization or a priority claim about the least absolute exponent. The family is sparse even inside this height band.

## 2. Good states and removable edges

Work at \(x=.95YD\) so all \(dq+h\) are in \((x,2x]\). We freely replace powers of L in asymptotic bounds by comparable powers of \(\log x\). Use [Hughes §§4–8](https://arxiv.org/html/2612.15815v1#S4) notation locally: \(G'\) is a list of \(J+1\) distinct primes per slot at an endpoint \(z'\), \(P'=\prod G'\), and U is an omission product (called D there), deleting one prime per slot. Here \(\mathfrak f=(\log x)^{M_0}\), \(b=.001,\ j=.98,\ r_*=.986,\ J=\lfloor(\log x)^j\rfloor,\ R=\lceil(\log x)^{r_*}\rceil,\ B=KR\). Every \(V_i\ge (\log x)^{-b}\) eventually. Retain the first slope test of the source, but **replace (4.3)** as follows. Write \(r\in\mathbb T\) for the state's slope (not the outer root coordinate). Each independent slot draw has law \(1/(pV_i)\).

* For nonempty proper \(I\subset[K]\), let T be the product of draws on the complement, and take an independent copy \(T'\). For every omission U require
\[
 \Pr(\|U(T-T')r\|\le32/\mathfrak f)\le \mathfrak f^{-1/2}.            \tag{2}
\]
The maximum atom of T is at most \(O(L^b/\mathfrak f)\) by conditioning on one free slot's complement. Averaging in r on the circle, the failure measure is at most \(O_K((J+1)^K(64+L^b)\mathfrak f^{-1/2})\) by Markov.
* Put \(\mathcal Z_*=\{\prod_{i<K}b_i:b_i\in\mathcal P_i\}\). For U and \(Z\in\mathcal Z_*\), call the arrival **crowded** if some omission \(U'\) of the same list and \(Z'\in\mathcal Z_*\) satisfy
\[
 U'Z'\ne UZ,\qquad \|(UZ-U'Z')r\|\le32/P_K .                        \tag{3}
\]
For each U require that the probability over the actual random Z of crowding is \(\le L^{-c_0/3}\). For fixed U,Z every competing integer costs at most \(64/P_K\) in r-measure. Thus the additional failure measure is at most
\[
 64(J+1)^{2K}L^{c_0/3}\#\mathcal Z_*/P_K\ll_K (J+1)^{2K} L^{-2c_0/3}.
\]
Crucially this pays for only **one** full choice of Z, not two.

Use both tests at all states; for raw transitions only, delete the oriented edges whose arriving small-slot product Z is crowded. Delete an edge if **either** direction fails. The test is imposed whether or not a register has been excited, so the underlying operator does not depend on the register history. Comparison transitions do not receive edge deletions. All new tests use only lists, arithmetic labels and slopes, not the random projective marks.

## 3. Verification of the register and trace changes

Fix a forward state as in [Hughes (7.2), Lemma 27](https://arxiv.org/html/2612.15815v1#S7). For a nonempty proper excitation set I, fix its arrivals \(b_i\) and U. Write \(Q_I=\prod_{i\in I}b_i\). The determinant of a raw transition is \(P'-UQ_I T\). Since each of these excited primes is outside \(G'\), the prescribed projective lines determine the coefficient of \(z'\) in the parametrization of z modulo each \(b_i\), or make the transition impossible. By CRT a single residue \(h_*\bmod Q_I\) works independently of T. The ratio of position coordinates in \([1/16,16]\) implies
\[
 \left\|UT r-(P'r+h_*)/Q_I\right\|\le16/Q_I .
\]
Thus two compatible independent draws meet the event in (2), and their one-draw mass is at most \(\mathfrak f^{-1/4}\). This simultaneous CRT is why there is no separation hypothesis among small slots. The forward raw bound in this case is \(O_K(V^{-1}B^K\mathfrak f^{-1/4})\), since each determinant gives at most 16 positions, and each free weight is dominated by the draw law.

For \(I=[K]\), fix only \(b_K\), chosen from at most B possibilities. Its line similarly fixes \(h_*\bmod b_K\), independently of U,Z, so
\[
 \left\|UZ r-(P'r+h_*)/b_K\right\|\le16/b_K.
\]
Any two unequal integers UZ in this window would make the retained edge crowded. The one admissible integer recovers U by its primes in \(G'\) (the other primes are in the exposed set disjoint from \(G'\)), and then all remaining arrivals by the disjoint slot supports. The omitted primes are now fixed as well. This costs \(O_K(V^{-1}B(J+1)^{-K})\). The backward bound is the mirror. The unchanged side has \(O_K(1)\) raw cost, and comparisons use the first test alone, hence have the original Lemma 27 bound with at most \(V^{-1}\) losses.

For the clean block the new state mask is a diagonal compression; apply the original ordered-list proof **before** deleting edges. The perturbation due to forward crowding on this block has absolute forward bound \(O_K(L^{-c_0/3})\): all its arrivals use the dominated draw law. Its reverse bound is \(O_K(1)\). Schur therefore costs \(O_K(L^{-c_0/6})\); the opposite endpoint costs the same. In dirty blocks the preceding direct bounds already apply to the retained edges. These arguments also allow arbitrary tensor contractions as in [R49 §2](../../round49/repository/tensor-rows.md).

For the arithmetic trace verification in Hughes (8.8)–(8.9), expand each step into the raw part with both tests and the comparison part without the new edge test. This only doubles the step choices. The edge test uses the slope of the corresponding endpoint, which is exactly the real-root coordinate \(\rho_j\) there modulo 1. All added predicates have boundary values among the individual circle-distance predicates, including when integrated against finite draw laws. The multipliers and number of boundaries at each step are \(\exp(O_{K,F_i}((1+J)\ell))\); the product of prime moduli appearing in the path itself is bounded by \(\exp(O_{K,F_i}((1+J+R)\ell))\). Competitors used in the probes require no congruences. The [R48 slope-net](../../round48/lead/slope-net.md) count of nonempty paths does not increase except for the \(2^{2R}\) choice; its logarithmic cost remains \(o(L)\). Thus the cube-boundary comparison still has power saving. For (8.7), the removed **state** contribution is bounded by the above failure measures and the old first-test failure, times \(O_K(L^{3A_0})\), \(A_0=4000\). For the extra removed **edge** contribution root the one-step calculation at the endpoint declaring crowding and already passing the state tests. In the positive comparison integral for the raw absolute mass, for fixed root list, omission and slope, summing positions costs \(O(1)\), and the arriving primes have weights \(\prod_i1/(V_i(b_i+1))\). Thus the extra cost is \(O_K(L^{-c_0/3})\) per orientation by the state test, using the same normalized root mass \(\le1\) as in (8.7). This is a one-step \(x\)-scale error, not a penalty multiplied by the trace dimension.

## 4. Reverse absolute estimate and the local model

Take \(\delta=0\) (integer rows) or 1 (prime rows). The same audit works also with \(\delta=2,\ K=10\) on a row set of cardinality \(O(YL^{-2})\) for the discrepancy estimate only. Use the respective targets
\[
    (K,E_*)=(6,2.40),\ (8,3.40),\ (10,4.38).
\]
Then \((j-b)K-r_*=4.888,6.846,8.804\), respectively, all \(>2E_*\). The remaining Type I and major estimates of R50 with the R52 finite-start patch require one usable prime slot, not spacing: \(w_i=F_i\ell,\ 2w_K\ll_{F_i}\ell\le (\log x)^{.002}\) eventually, and \(w_1\le(\log x)^{.001}\). In the major estimate freeze all but the first slot as in R49; its weights cost \(O(L^b)\). Keep \(\kappa=.001,\ Z_*=\exp((\log x)^{1-\kappa})\). All absolute bookkeeping losses \(O_K(L^{3A_0+1000})\) are below the additional savings in §3.

Consequently R50 (1), with \(\xi=1\) and arbitrary phases on the row set, gives
\[
 \sum_{q}\left|\sum_{d\in\mathcal D}(\Lambda-\Lambda_w)(dq+h)\right|
 \ll Y\#\mathcal D\,L^{1+\kappa-\delta/2-E_*/2}
 \ll Y\#\mathcal D\,L^{-\delta-.18},                                  \tag{4}
\]
where \(w=(\log x)^{B_0}\), and the rows are in \((Y,1.1Y]\). This uses a common interval and the full rectangle, so the \(O(L)\) dyadic cost and both rough supports of R50 §2 apply without any cut depending on the other variable.

To complete (1) use the full integers or the primes as the law on q. Define \(R(q)=\mathbb E_{d\in\mathcal D}\Lambda_w(dq+h)\) under counting measure, and \(M(q)\) by replacing the residue of d at each prime \(p\le w\) by an independent uniform unit. Then \(M(q)=0\) on even q, and for odd q
\[
 M(q)=2\prod_{2<p\le w}\left(1-(p-1)^{-2}\right)
             \prod_{\substack{2<p\le w\\p\mid q}}\frac{p-1}{p-2}
       =\mathfrak S(q)(1+O(L/w)).
\]
We claim \(\mathbb E_q|R-M|^2\ll_N\ell^{-N}\) for each fixed N.

For two fixed tuples of unit residues (including true d and random model residues), each prime forbids at most two q classes. In the average of the product of the two sieve weights, replace q by independent uniform residues for integer rows and independent uniform **units** for prime rows. The error is \(O_N(\ell^{-N})\), uniformly in the tuples: use adjacent Bonferroni truncations at orders \(\lfloor100\ell\rfloor,\lfloor100\ell\rfloor+1\). The product-law truncation error is bounded by the corresponding exponential-series term with argument \(O(1+\log\log w)=O(1+\log\ell)\) and the prefactor is \(O((\log w)^2)\). The congruence moduli are \(\le\exp(O_{B_0}(\ell^2))\); each uses at most \(2^{100\ell+1}\le L^{71}\) classes. For integers use the floor error; for primes discard nonunit classes (all q exceed w), then use Bombieri–Vinogradov with any fixed precision and divide by the row count. In the product law the mixed average equals the M-square average, since multiplying independent q residues by any fixed unit tuple preserves their law while M depends only on the zero pattern.

For the R-square, if \(r_p=p\) or \(p-1\) respectively, the odd-prime factor is
\[
    (1-1/p)^{-2}\left(1-\frac2{r_p}+\frac{1_{d=d'\bmod p}}{r_p}\right).
\]
The 2-factor is constant (2 or 4). Keep the 3-factor separately, as its constant term may vanish. For \(p\ge5\) factor out the constant terms whose product is bounded; the remainder expands over squarefree \(f\) supported on these primes \(\le w\), with coefficient \(\prod_{p\mid f}(r_p-2)^{-1}\) times \(1_{f\mid d-d'}\). Including 3 only changes the bound on these coefficients to \(O(5^{\omega(f)}/f)\). For \(f\le P_K^{.3}\), fix \(d'\) and the first \(K-1\) slots of d. Divisibility selects a single unit class for \(p_K\), and the coefficients are bounded. Thus Bombieri–Vinogradov over \(p_K\) replaces the frequency by \(1/\varphi(f)\) after summing, to \(O_N(\ell^{-N})\) for each fixed N; here \(\log P_K=F_K\ell\), not L. This is exactly the independent-model frequency. The independent tail is \(O(P_K^{-.1})\) by absolute convergence with a factor \(f^{1/3}\). Off the integer diagonal the actual tail is
\[
 \ll P_K^{-.3}\,6^{\omega(|d-d'|)}\le P_K^{-.3+o(1)}
\]
since \(D\le P_K^2\). The whole diagonal costs \(O((\log w)^2/\#\mathcal D)\). This proves the claim.

Apply Markov with higher fixed powers N and (4). Prime powers of exponent at least two cost \(O(\#\mathcal D\,x^{1/2}L^2)\) in total by the crude count for each d, negligible as \(D=L^{O(1)}\). On primes \(\log(dq+h)=L+O_{F_i}(\ell)\), and \(\mathfrak S(q)\gg1\) on odd q. This proves (1).

**Boundary.** Even taking \(j,r_*\) arbitrarily close to 1, the single-side full-excitation budget here satisfies \(2E_*<(j-b)K-r_*<K-1\). With the dyadic \(O(L)\) loss and the Cauchy root in (4), decay relative to the row mass requires \(E_*>2+2\kappa+\delta\); hence \(K=5,7,9\) cannot be certified at the three respective row prices *by this estimate*. No lower bound on the true necessary number of slots, nor a result at \(d=1\), follows.
