# R18 · The undilated prime row and two actual prime extensions of opposite signs

**Status.** Paper application of [Hughes v1, Theorem 36 with Theorem 12's second estimate](https://arxiv.org/html/2612.15815v1#S10), on the assumptions and review status of [R17](../../round17/lead/polylog-dilations.md). We do not claim to have reverified that preprint. Other inputs are the classical uncentred Liouville Bombieri–Vinogradov estimate recorded below and the fundamental lemma. No independence of true primes is assumed. The result tests the **joint support** of \(h+2\) and \(ah+2\) on the original .265 rough rows. It does **not** bound \(D(1)/T(1)\) away from 1.

## 1. A rowwise law on a thin, genuinely prime support

Use \(L=\log X,\ Q=\lfloor L^C\rfloor,\ S=\mathfrak S,\ H=SX/L^2\), and
\[
 {\cal R}=\{X<h\le2X:P^-(h)>X^{.265},\ h+2\ {\rm prime}\},
 \quad {\cal A}_e=\{Q<a\le2Q:\ a\ {\rm odd},\ \lambda(a)=e\},\quad e=\pm1.
\]
Set \(S_a=S\prod_{p\mid a}(p-1)/(p-2)\) for odd a, and define the **true** normalized row counts
\[
 Z_e(h)=\frac{L}{|{\cal A}_e|}
              \sum_{a\in{\cal A}_e}\frac{1_{\mathbb P}(ah+2)}{S_a}.
\]
Then for every \(\varepsilon>0\), for every sufficiently large **fixed** \(C\) depending on \(\varepsilon\),
\[
 \limsup_{X\to\infty}\frac1H
   \sum_{h\in{\cal R}} |Z_e(h)-1|\le\varepsilon\qquad(e=\pm1).       \tag{1}
\]
This is an absolute estimate on the scale H, not a relative estimate on arbitrarily sparse subfamilies. In particular it holds after summing against any further weights of modulus at most one on these rows, possibly chosen after observing both prime outputs. We may replace \(h+2\) throughout the row restriction by \(h-2\), separately; the output remains \(ah+2\). That is not a claim about requiring *both* neighboring primes on the same rough h.

There are two concrete consequences on the original orientation. All numerical inequalities below use the same paper inputs as (1) and the [R16 floor](../../round16/repository/fourth-mark.md).
* For sufficiently large fixed C and then all sufficiently large X, **more than \(.870H\) original rows** \(h\in{\cal R}\) have at least \(.99 S Q/(4L)\) distinct multipliers in **each** sign family with \(ah+2\) prime. Thus \(h+2,a_+h+2,a_-h+2\) are three distinct primes; \(\lambda(a_+h)\) and \(\lambda(a_-h)\) are opposite. The number of such ordered triples of parameters \(h,a_+,a_-\) exceeds \(.053\, S^2 H Q^2/L^2\). This is not the number of distinct integers h.
* On the same real support, write \(T_1=\#{\cal R}\) and \(D_1=\sum_{\cal R}\lambda(h)\). The unsigned and signed **weighted joint counts**, summed over h and a with weight \(L/(|{\cal A}_e|S_a)\), are respectively \(T_1+O(\varepsilon H)\) and \(e D_1+O(\varepsilon H)\), where the sign at the latter output is \(\lambda(ah)\). Consequently including both sign families with equal normalized weight cancels the signed joint mean to arbitrary absolute accuracy as C grows. This is a *transport* of the actual parity on the undilated rows, not a bound on that parity.

Indeed take the eventual errors in (1) less than \(10^{-6}H\) per family. At most \(2\cdot10^{-6}H/.009\) rows fail \(Z_+,Z_-\ge .991\). The floor \(T_1>.87048H\), the PNT estimate \(|{\cal A}_e|\sim Q/4\), and \(S_a\ge S\) give the first claim. The second follows by applying (1) to 1 and to \(\lambda(h)\), using complete multiplicativity. The distinction is essential: even if \(D_1=T_1\), the signs can cancel in the two families.

## 2. The full model average, uniform in h

Fix \(w=(2L)^B\) with the B from R17, and \(\Lambda_w\) as there. We need the full rather than the heavy multiplier set. Uniformly for all \(h\) with \(P^-(h)>X^{.265}\), the following holds, with the same order of quantifiers as in (1):
\[
 \frac1{|{\cal A}_e|}\sum_{a\in{\cal A}_e}\frac{\Lambda_w(ah+2)}{S_a}
      =1+O(\eta)+o(1)                                            \tag{2}
\]
for arbitrarily small fixed \(\eta\), by taking C large in terms of \(\eta\) and B.

Here are the details. Use \(g(a)=S/S_a=\sum_{d\mid a}\mu(d)/\varphi(d)\) on odd a. Let \(r\le Q^{1/16}\) be odd squarefree with primes at most w, and put
\[
 C_0=\prod_{p>2}\left(1-\frac1{p(p-1)}\right),\qquad
 \rho(p)=\frac{p-1}{p^2-p-1}\quad(p>2).
\]
Use squarefree multiplicative extension and \(\rho(2)=0\). Then
\[
 \sum_{\substack{a\in{\cal A}_e\\r\mid ah+2}}g(a)
      =\frac{Q C_0}{4}\rho(r)+R_r,\qquad
 \sum_r |R_r|\ll_A Q(\log Q)^{-A}.                              \tag{3}
\]
Even sieve moduli have identically zero counts. For odd r, truncate the d expansion at \(Q^{1/4}\). The discarded terms in each count cost
\(O(Q\sum_{d>Q^{1/4}}1/(d\varphi(d)))=O(Q^{7/8})\)
by convergence of \(\sum 1/(\sqrt d\,\varphi(d))\) (or by an Euler product restricted to squarefrees). This also covers extending the corresponding principal sum. With \(a=dj\) we must have \((d,r)=1\); j is in one reduced class modulo \(2r\), since \(h\) is coprime to r. Expand the indicator of the sign as \((1+e\lambda(d)\lambda(j))/2\). The constant term gives
\(Q/(4dr)\) before the d-coefficient, plus \(O(1)\); summing the main term is exactly (3). The rounding and the two tails are absorbed even after summing over r.

For the oscillating term apply the [uncentred Liouville BV bound derived in R12](../../round12/literature/gap-two-sign-projection.md) from [Granville–Shao, Theorem 1.1(b)](https://arxiv.org/pdf/1706.05710#page=2) for each fixed d, on \(Q/d< j\le 2Q/d\). Here \(2r\le2Q^{1/16}\) lies well inside the permissible range since \(Q/d\ge Q^{3/4}\), and the maximum over reduced residues permits arbitrary h. The sum over d costs at most the convergent series with terms \(1/(d\varphi(d))\). For clarity the BV input loses no principal sum: the normalized principal sums are bounded after summing over the moduli by the identity
\(\sum_{(j,r')=1,\ j\le Y}\lambda(j)=\sum_{d'\mid{\rm rad}(r')}\sum_{j\le Y/d'}\lambda(j)\),
with \(r'=2r\), and the PNT for \(\lambda\). All interval endpoints are common across r for each d.

Apply [Tao–Teräväinen, Lemma 5.1](https://arxiv.org/pdf/2107.02158#page=16) to the nonnegative weights g on the signs in (3), at level \(Q^{1/16}\) sieving through w (choose an equivalent strict cutoff just above the last sieved prime). The dimension is 1 as \(\rho(p)=1/p+O(p^{-2})\); the level ratio tends to \(C/(16B)\), so choose C sufficiently large for a relative error at most \(\eta\). Upon multiplying by the model normalization, the multiplicative factor apart from \(Q/4\) and \(1/S\) is
\[
 2 C_0\prod_{2<p\le w}\frac{1-\rho(p)}{1-1/p}
 =2\prod_{2<p\le w}\left(1-\frac1{(p-1)^2}\right)
       \prod_{p>w}\left(1-\frac1{p(p-1)}\right)\ \longrightarrow S .
\]
The remainder from (3) costs \(o(Q)\) even after this normalization. This proves (2). This argument is uniform in the row; it uses no distribution theorem for the actual primes \(h+2\).

## 3. Light multipliers on the prime rows, not on all h

Fix a positive integer \(M\) of bands and the heavy subset from [R17 §§3–4](../../round17/lead/polylog-dilations.md). For any fixed \(\delta>0\), M and then C can be taken large enough that the light proportion in either sign family is at most \(\delta\) for all large X. The proof there used the entire dyad and \(|{\cal A}_e|\sim Q/4\), so is unchanged for the minus sign. To control the cost on \({\cal R}\), the trivial bound on \(\Lambda_w\) alone would lose \(\log w\), and a one-output upper for true primes would lose a full \(\log X\). Instead, uniformly in odd a in the dyad,
\[
 \sum_{h\in{\cal R}}\big(\Lambda(ah+2)+\Lambda_w(ah+2)\big)
   \ll H F(a)+o(H),\qquad
 F(a)=\prod_{\substack{p\mid a(a-1)\\p\ge5}}
          \left(1+\frac1{p-3}\right).                            \tag{4}
\]
For the reverse row use \(a(a+1)\). The implied constant in (4) is independent of C, with the lower threshold on X allowed to depend on C.

To prove (4), put \(Y=X^{1/200}\), \(W=Y\) for the true test, \(W=w\) for the model. Exclude the roots of \(h(h+2)\) for \(5\le p\le Y\), and of \(ah+2\) as well through W. The number of excluded classes is two for \(p>W\), three below W except at \(p\mid a(a-1)\) where it is two. The resulting upper sieve is of dimension at most 3. Explicitly apply the same fundamental lemma to the unit mass on each h at the integer which is the product of the primes whose forbidden class is met (summing weights for equal integers), at level \(X^{1/4}\) with strict cutoff just above Y. Squarefree d have discrepancy at most \(O(3^{\omega(d)})\) by the CRT, whose sum is \(O(X^{1/4}L^2)\) by comparison with the ternary divisor function. The level ratio tends to 50. The Mertens product gives an upper count
\[
 \ll \frac{X F(a)}{(\log Y)^2\log W}.
\]
The actual primes have weight \(O(L)\); the higher powers have total weight \(O(\sqrt{QX}\,L^2)=o(H)\) for fixed C. The model weight is \(O(\log w)\). Thus (4) follows. Ignoring 2 and 3 was deliberate, so even an empty admissible set at 3 causes no problem. The same two-form upper sieve without the last form gives \(\#{\cal R}\ll H\).

We also have \(Q^{-1}\sum_{Q<a\le2Q}F(a)^2\ll1\). Indeed \(F(a)\le f(a)f(a-1)\) for \(f(v)=\prod_{p\mid v,\,p\ge5}(1+1/(p-3))\); apply Cauchy and use the bounded fourth moment of f on \(1\le v\le3Q\). The fourth moment follows by expanding into nonnegative squarefree divisor weights with prime values \(O(1/p)\) and counting multiples. Consequently the full light-set contribution for either test in (4) is \(O(\sqrt{\delta}\,QH)+o(QH)\).

## 4. Putting the actual and model rows together

With the independent factors \(1/S_a\), we have the heavy estimate
\[
 \sum_{h\in{\cal R}}\left|
   \sum_{a\in{\cal A}_e\ {\rm heavy}}
       \frac{(\Lambda-\Lambda_w)(ah+2)}{S_a}\right|
   \ll_{M,C} QX L^{-19}+O_{M,C}(QX L^{1-C_*})=o(QH),          \tag{5}
\]
where \(C_*>20\) is the start constant denoted \(C_0\) in R17 (not the Euler product in §2). Indeed choose an arbitrary bounded phase on h, including its row restriction, and run the [R17 §4 decomposition](../../round17/lead/polylog-dilations.md) with that phase and with either sign e. The cofactor \(t=bh\) recovers both b and h uniquely because \(b\le2Q<X^{.265}<P^-(h)\). The absolute value is therefore on the free side of the source estimate, and the phase need not be independent of \(h+2\). All multiplier weights, the handling of repeated band primes, and the two dyadic endpoints remain as there. Without the absolute sum over the free cofactor in Hughes, this stronger assertion would not follow from (1) of R17 alone.

Combine (5) with (4) and (2) in that order. Replacing \(\Lambda(ah+2)\) by \(L1_{\mathbb P}(ah+2)\) costs \(o(QH)\) by (4), since on primes the relative error is \(O_C(\log L/L)\) and the higher powers are negligible. First choose \(\eta,\delta\) small enough for (1), then M and C, then X. This proves the claim. No part of the argument turns the tilted event \(ah+2\) into a sample at \(a=1\).
