# R95r-C · Prime rows in an arbitrary common order, at a growing number of intervals

A paper result, not an identification of arbitrary prime weights with Möbius, and not a Lean build. The arithmetic input for the *upper* result below is the ordinary PNT, Mertens and the classical sharp multiplicative large sieve in the exact form audited in §1; the fixed-shift *survival* statement also uses [R95r-B](late.md). The obstruction in §5 uses classical prime BV. Not a theorem of prime-prime positivity.

**Claim.** Fix \(0<\beta<1/2,\ c>0,\ h=\pm2\) (each sign separately). Use \(L=\log X,\ H=\mathfrak S X/L^2,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\). Take any integer
\[
 L\le J=J(X)\le\exp(\sqrt L),\qquad j=\log J,\quad b=\log j .
\]
Choose **one arbitrary ordering of the primes** \(q\le2X\), allowed to depend even on all the primality data. For each prime \(X^\beta<m\le\sqrt{2X}\) look at its row of primes
\[
 \mathcal Q_m=\{q>m:X<mq\le2X\}.
\]
Select at most J intervals in the induced order, any endpoints depending on m. Require only that the selected set \(E_m\) has cardinality \(\le (c/b)X/(m\log(X/m))\). Then uniformly
\[
 \limsup H^{-1}\sum_m\sum_{q\in E_m}1_{\mathbb P}(mq+h)
       \le 4c\,\frac{e^\gamma}{\mathfrak S}\log\frac{1-\beta}{\beta} .
 \tag{1}
\]
In fact one may use a separate order in every dyadic band of m. The proof deliberately pays a local concentration factor of order \(\log\log J\); §5 explains why the scale is meaningful. Unlike [R94r-B](../../round94/repository/rows.md) these are not intervals of numbers, not subject to a length cap in the integers, and not limited to fixed log powers. That result retains its stronger width allowance on ordinary intervals and uses a different source.

For **both signs separately** at \(\beta=.305,\ c=1/5000\) take \(N_\beta\) of [A](slice.md) and erase the semiprime rows just selected. The remaining lower coefficient in H units is **strictly above .00004666**. In particular a lack of retained genuine semiprimes on even a subsequence would force a positive twin limsup; no such lack is asserted.

## 1. What actually transfers from the community proof

Source: [CGandGameEngineLearner/goldbach-proofs @ b7915e0f7172b5a939700f953cc5a8b577d6841e](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures). Static Git objects and exact call sites; [permutation95.py](permutation95.py) checks six blob SHA-1s and line fragments under **--source**. No rebuild, full kernel or repository-wide axiom audit. Our old Desk snapshot `desk-proof.tsv` marks the Z9 entry proved; the statement's shape, not its status, determines use here.

* [SieveParity/Z9UnconditionalType1Clearance.lean:108](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/SieveParity/Z9UnconditionalType1Clearance.lean#L108) is a variance over m of a doubly centered divisor weight on \(N-mn\), against \(\mu(n)\), with \(N\) even and large, \(M,N_1\ge N^\delta,\ MN_1\le N/4\), cutoff \(\lfloor\sqrt{MN_1}/(\log N)^B\rfloor\), coefficients bounded by \(\tau^k\log^{C_{\rm coef}}N\). **Putting \(N=2\) is impossible.** Inside its companion folder, Stratification.lean:1184–1206 uses the gcd split, including the hypothesis \(2mN_1\le N\) when recovering the centered divisor sum. The small-conductor step :1502–1514 calls omitted_euler_moebius_sw_Ioc. Neither is used below.
* [LargeSieveCore.lean:1013–1030](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/SieveParity/Z9UnconditionalType1Clearance/LargeSieveCore.lean#L1013-L1030), Z9LargeSieveCore.dyadic_q_block_bound, drops the N constraints, but :99–109 still fixes the second weight to a restricted Möbius sequence. Its *proof* pulls the dyad conductor denominator at :1094, uses weighted Cauchy at :1121, and invokes **sharp_large_sieve_Ioc** twice at :1217 and :1248. The final H_large_L2_bound at :1735 restores extra hypotheses, invoking dyadic_q_block_bound at :1973. Our §2 uses those two **inner** calls directly; it changes the input, does not invoke the outer result, and preserves the actual local mask rather than asserting cancellation at small conductors.
* The [inner lemma :78–94](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/SieveParity/Z9UnconditionalType1Clearance/LargeSieveCore.lean#L78-L94) is, for **any** complex coefficients and natural \(A\le B,Q\),
\[
 \sum_{1\le f\le Q}\frac f{\phi(f)}\sum_{\chi\bmod f}^{*}
     \left|\sum_{A<n\le B}a_n\chi(n)\right|^2
 \le (B-A+Q^2)\sum_{A<n\le B}|a_n|^2.                                 \tag{2}
\]
The star means primitive. [Goldbach/SharpMultiplicativeLargeSieve.lean:36–87](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/SharpMultiplicativeLargeSieve.lean#L36-L87) proves the Ico form via SharpMultiplicativeInterval.sharp. It treats \(Q=0\), separates the unit frequencies by \(1/Q^2\) at :45–57, zero-pads before the left endpoint, and uses shifted additive energy at :70 together with primitive_character_energy_le at :77. The latter [RoughFifthMass.lean:41168 ff.](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/RoughFifthMass.lean#L41168) uses primitive Gauss expansion, primitive_gauss_norm_sq (:41071), enlargement to all characters and orthogonality. [SelbergSharpLargeSieve.lean:1199–1213](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/SelbergSharpLargeSieve.lean#L1199-L1213) proves separated_additive_sieve by the dual energy lemma and finite matrix duality. This chain avoids any transfer of the signed parity hypothesis or a GRH input. Independently (2) is the ordinary multiplicative large sieve; even an absolute constant loss here would suffice.

## 2. A growing, genuine local kernel for arbitrary rectangles

Take primes \(m,q\) in two fixed-relative-length intervals of scales \(M,Q\), with \(MQ\asymp X,\ X^\beta/2\le M\ll\sqrt X\ll Q\). Use independent uniform probabilities; \(\alpha(m),\nu(q)\in[0,1]\) are arbitrary. Set
\[
 w=J^{140},\quad
 C(v)=\prod_{3\le p\le v}\frac{p-1}{p-2},\qquad
 K_v(m,q)=C(v)1_{p\nmid mq+h\ \forall\,3\le p\le v},
\]
where p denotes a prime. We will prove for fixed \(0<\zeta<1/20\)
\[
 \mathbb E\,\alpha\nu\,1_{\mathbb P}(mq+h)
 \le (1+o(1))\frac{\mathfrak S}{(1/4-\zeta)L}\mathbb E\,\alpha\nu K_w
                    +O(J^{-20}).                                      \tag{3}
\]
The relative error is uniform, and multiplies a nonnegative term. Compare the fixed-small-wheel result in [R43 §§2–3](../../round43/correlation/half-rectangles.md); simply summing its individual errors over a growing number of rectangles would not justify (3).

Use the nonnegative Selberg square for primes \(p>w\), \(g_p=1/(p-1)\), \(Z=X^{1/4-\zeta}\):
\[
 B=\left(\frac{1}{H_Z}\sum_{e\le Z} \prod_{p\mid e}\frac{g_p-I_p}{1-g_p}\right)^2,\quad
 H_Z=\sum_{e\le Z}\prod_{p\mid e}\frac{g_p}{1-g_p},\qquad I_p=1_{p\mid mq+h}.
\]
All e in this paragraph are squarefree on these primes. As in R43 (4)–(5), B is one at no hits, and its idempotent expansion \(\sum_{e\le Z^2}\lambda_e I_e\) has \(|\lambda_e|\le8^{\omega(e)}\) and \(\sum_e\lambda_e/\phi(e)=H_Z^{-1}\). The latter follows by taking independent Bernoulli variables of means \(g_p\); the centered products are orthogonal. For the bound, a coefficient on r in the bracket has modulus at most \(\prod_{p|r}(1-g_p)^{-1}\le2^{\omega(r)}\) by summing the remaining positive factors. The three possibilities at a prime in squaring cost at most \(2+2+4\).

We use twice the following uniform evaluation: with the above \(g_p\), \(H_Z\sim \log Z/(\mathfrak S C(w))\). With \(g_p=1/p\) the answer is \(\log Z\prod_{p\le w}(1-1/p)\). This holds for any fixed positive power Z of X. Convolve the coefficients with \(\mu(n)/n\) to get \(a_n\), so the old coefficients are \(a*(1/n)\). For \(p\le w\), \(a_p=-1/p\); for \(p>w\) the two possible terms are \(g_p/(1-g_p)-1/p=O(p^{-2})\) and \(-g_p/(p(1-g_p))=O(p^{-2})\) at \(p,p^2\). Thus \(\sum|a_n|n^{1/\log w}\ll (\log w)^{O(1)}\), and \(\sum a_n\) is the displayed main factor without \(\log Z\) by Euler products. Also \(|\sum a_n\log n|\ll (\log w)\sum a_n\) by the logarithmic derivative and Mertens. For \(n\le\sqrt Z\) use \(\log(Z/n)+\gamma+O(n/Z)\) for the inner harmonic sum. The absolute moment bounds the tails beyond \(\sqrt Z\) by \(O(L^{O(1)}\exp(-c_\zeta L/\log w))\), absorbing logarithms by halving the moment exponent. This suffices even at \(j=\sqrt L\).

On \(3\le p\le w\) use the even Bonferroni upper \(U=\sum_{d\mid \prod_{3\le p\le w}p,\,\omega(d)\le k}\mu(d)I_d\), \(k=200\lceil j/b\rceil\). Here \(d\le w^k=X^{o(1)}\) uniformly. The excess over the exact avoidance indicator is nonnegative and at most the order k elementary sum. For fixed m a congruence costs \(O(L/d)\) by counting integers q, hence the mean excess is
\[
 \ll L\,\frac{(\sum_{3\le p\le w}p^{-1})^k}{k!}\ll J^{-100}
\]
by \(\sum p^{-1}=O(b)\) and Stirling. The prime test is majorized by \(UB\) since the output is positive and of order X.

We show that B in this last product can be replaced by \(H_Z^{-1}\) at absolute cost \(O(J^{-20})\). Expand over the unique products \(r=de\le X^{1/2-\zeta}\). For terms with \(8^{\omega(e)}>J^{100}\), bound both the exact and average counts by \(O(L/\phi(r))\), using \(r\ll Q\) and fixing m, as well as the same integer count mod d. The total absolute cost is
\[
 \ll LJ^{-100}\sum_{r\le X}\mu^2(r)64^{\omega(r)}/\phi(r)
 \ll L^{65}J^{-100}.
\]
On other terms expand \(mq\equiv-h\bmod r\) by multiplicative characters. Those principal on the e-component sum to \(I_d1_{(mq,e)=1}/\phi(e)\). Dropping the coprimality costs \(X^{-\beta+o(1)}\) on average: for fixed m,q, those e divisible by m or q in the weighted \(1/\phi(e)\) sum cost \(O(L^8(1/m+1/q))\), and there are \(X^{o(1)}\) d. This also avoids treating a divisor shared with a true input prime as a generic unit.

For all remaining terms the primitive conductor \(f>w\), since e has no primes up to w and is squarefree. Write \(r=fu\). Keep coprimality to u separately on each axis. For fixed u and a dyad \(T<f\le2T\), pull out \(1/T\) next to \(f/\phi(f)\), apply Cauchy then (2) to the two true coefficients (including the coprimality). The absolute contribution at this u,T after normalizing by the two prime counts is at most
\[
 \ll \frac{J^{100}}{T\phi(u)}
        \sqrt{\frac{(M+T^2)(Q+T^2)}{\#\{m\}\#\{q\}}}.
\]
Indeed \(\overline\chi(-h)\) has modulus one, and there is just one split d,e per r. In particular we take absolute values after the two prime sums, not before. Summing \(u\) by \(\sum_{u\le X}1/\phi(u)\ll L\), and using \(O(L)\) dyads, gives
\[
 \ll J^{100}L^3(w^{-1}+M^{-1/2}+Q^{-1/2}+X^{-\zeta})
     = O(J^{-20}).
\]
Putting back the small mask using its Bonferroni error proves (3). This is the point at which the source's **inner** estimate rather than the Z9 conclusion is useful.

## 3. A high moment without independence of the selected primes

For any subset \(\mathcal B\) of the q axis of relative cardinality \(\rho\ge J^{-3}\), define \(F_\mathcal{B}(m)=\mathbb E_q 1_{\mathcal B}(q)K_w(m,q)\). With \(s=\lfloor j^{1/4}\rfloor,\ z=jb^2\), the needed uniform estimate is
\[
             \|F_{\mathcal B}\|_{L^s(m)}
                       \le (1+o(1))\,\rho C(z).                       \tag{4}
\]
Here \(C(z)\sim e^\gamma b/\mathfrak S\) by Mertens and \(\log z=b+2\log b\). All primes m,q in these intervals exceed w eventually.

For any fixed tuple \(q_1,\ldots,q_s\) with repetitions allowed, write \(r_p=\#\{q_i\bmod p\}\). The probability over m that no \(mq_i+h\) vanishes at any \(z<p\le w\) is
\[
                \ll\prod_{z<p\le w}(1-r_p/(p-1)) .                   \tag{5}
\]
The implied constant can depend on the chosen interval lengths and \(\beta\), not on s or the tuple. To see this, upper-bound the prime count among **integers** by the same squared-divisor test at \(Z'=X^{\beta/10}\), now \(g_p=1/p,\ I_p=1_{p\mid m}\) for \(p>w\). Also avoid the zero residue of m at every \(p\le w\), and the \(r_p\) extra distinct forbidden residues on \(z<p\le w\), by the even upper U at order k of §2. Its CRT density differs from the independent product by at most \(O(((s+1)O(b))^k/k!)\), by the Bonferroni error at the independent probabilities. The product itself is
\[
 \prod_{p\le w}(1-1/p)\prod_{z<p\le w}(1-r_p/(p-1))
      \ \ge\ \exp(-O((s+1)b)).
\]
Thus the error is relatively negligible. Counting in the original m interval incurs a total integer rounding error at most \(X^{\beta/5+o(1)}\): the small moduli cost \(\le w^k(s+1)^k=X^{o(1)}\) and the other square costs \(\sum_{e\le (Z')^2}8^{\omega(e)}\ll X^{\beta/5+o(1)}\). Divide by the prime count. The second evaluation of §2 cancels the first product, proving (5).

Dropping all avoidance at primes \(\le z\) and using (5), the s-th moment in (4) is at most a constant times \(\rho^s C(z)^s\) times
\[
 \mathbb E_{q_1,\ldots,q_s\in\mathcal B}
 \prod_{i=1}^s D_i(q_i),\qquad
 D_i(q)=\prod_{\substack{z<p\le w\\q=q_a\bmod p\text{ for some }a<i}}
                       \frac{p-1}{p-2}.
\]
In fact \(1-r_p/(p-1)\le (1-1/(p-1))^{r_p}\), which cancels all but \(s-r_p\) factors, exactly the repetitions mod p. This counts one charge per repeated residue at a step, not one per equal pair.

For each fixed history \(q_1,\ldots,q_{i-1}\), use \(t=\lceil jb\rceil\). Expand \(D_i(q)^t\) into nonnegative terms. Its coefficient at each p is \(O(t/p)\) because \(p>z,\ t/z=o(1)\). For any squarefree product d of these primes, the condition amounts to at most \(s^{\omega(d)}\) residues. Merely counting integers q in those residues and normalizing by the prime count gives, on the **whole** axis,
\[
 \mathbb E_q D_i(q)^t
 \ll L\left\{\prod_{z<p\le w}(1+Cst/p^2)
       + Q^{-1}\prod_{z<p\le w}(1+Cst/p)\right\}
 \ll L\left\{\exp(O(st/z))+Q^{-1}\exp(O(st b))\right\}.
\]
The second term handles even the moduli beyond the interval length; \(st b\ll j^{5/4}b^2=o(L)\). No bound on the divisor count of zero differences is needed. By Hölder,
\[
 \mathbb E_{q\in\mathcal B}D_i(q)
       \le \rho^{-1/t}\|\ D_i\ \|_{L^t(q)}
       \le \exp(O(j/t+s/z))=1+o(1)
\]
uniformly in the history. Integrate the last coordinate first and repeat. After the s-th root the fixed constant in (5) disappears, and (4) follows.

## 4. Assembly, with no factors for the number of possible orderings

Fix \(0<\eta<.01\). Subdivide the m range into intervals \((M,(1+\eta)M]\), allowing padding by zero at endpoints. Omit for the moment the final \(O_\eta(1)\) boxes with \((1+\eta)M>Q:=X/M\). In each remaining box choose the common q core
\[
 Q<q\le 2Q/(1+\eta),\qquad \lambda=2/(1+\eta)-1,
\]
of length \(\lambda Q\), so all its q are in every row. Use this core in (3),(4). Partition its induced q order into \(D=\lceil J^2\rceil\) consecutive bins of cardinalities differing by at most one, with relative masses \(\rho_i\in[J^{-3},2J^{-2}]\). Select every bin intersecting the row’s choice in the core. Intersecting a union of J intervals with the core retains at most J intervals there. The **discarded boundary regions** are paid directly with no selection at all: both q end pieces for each full box, and the last \(O_\eta(1)\) rows of boxes near \(\sqrt X\) in their entirety. For an unselected rectangle the upper probability is \(O(1/L)\) with absolute limiting constant independent of \(\eta\): use (3) with both selectors one, and \(\mathbb E K_w\ll1\) from (5)'s proof with \(s=1\) and z replaced by 2, which uses \(\prod_{p\le w}(1-1/p)\prod_{3\le p\le w}(1-1/(p-1))\gg(\log w)^{-2}\) and the same error bounds. For each fixed \(\eta\) the relative interval length cancels in (5) by PNT and the integer main term; the remaining bound depends at most on \(\beta,\zeta\). Hence the missing pieces cost \(O_\beta(\eta)H+o_\eta(H)\). No such argument would work by paying their size as unsifted integers.

In the core write \(A_i(m)\) for the zero-one selection of bin i. Each m has
\[
            \sum_i\rho_i A_i(m)\le
               (1+o(1))c/(\lambda b)+4/J.
\]
This follows by the row cardinality condition and PNT, since \(m/M\ge1\) and \(\log(X/m)=\log Q+O(1)\). Using (3) for each rectangle, and (4) then Hölder and concavity, we pay at most
\[
 \frac{(1+o(1))\mathfrak S C(z)}{(1/4-\zeta)L}
      \sum_i\rho_i(\mathbb E_m A_i)^{1-1/s}
      +O(J^{-18})
 \le\frac{(1+o(1)) e^\gamma c}{(1/4-\zeta)L\lambda}.
\]
Here \(b^{1/s}=1+o(1)\) and the last additive error is relatively negligible. No union bound over subsets is needed; all estimates held for *arbitrary* selectors.

Multiply by the prime counts \((1+o(1))\eta M/\log M,\ (1+o(1))\lambda Q/\log Q\), sum and divide by H. With \(u=\log M/L\) the mesh in u is \(\log(1+\eta)/L\). The result is at most
\[
 \frac{\eta}{\log(1+\eta)}
 \frac{e^\gamma c}{(1/4-\zeta)\mathfrak S}
       \int_\beta^{1/2}\frac{du}{u(1-u)} + O_\beta(\eta)+o_\eta(1).
\]
For separate dyadic orders subdivide each dyadic band into equally many equal-ratio cells, letting that number tend to infinity. Let X tend to infinity, then \(\eta,\zeta\) to zero to obtain (1).

## 5. Numeric certificate, and why occupancy must matter

For \(\beta=.305\), \(4(e^\gamma/\mathfrak S)\log(139/61)/5000<.00088992\). Indeed \(\mathfrak S>1.32\) by keeping primes through 10000 and the telescoping product over **all** integers \(n>10000\) for the tail, \(e^\gamma<1.782\) from \(H_{4096}-\log 4096\) (here \(H_{4096}\) is a harmonic number), and \(\log(139/61)<.824\). The script uses exact fractions with the odd logarithmic series, and [B's ledger](late95.py) gives \(N_{.305}/H\) in liminf above .00093659. Thus (1) leaves more than .00004666 with the row restrictions. In particular this does **not** identify a retained pair of primes.

Conversely choose \(W=\prod_{3\le p\le j/2}p\), so \(W\le J\) eventually by PNT. Order q by its residue mod W. For each m select every residue for which \(mq+h\) is coprime to W, using at most J intervals. This captures **all true prime outputs** on the semiprime rows. The uniform cardinality needed in a row is at most
\[
        (\mathfrak S e^{-\gamma}+o(1))\frac{X}{m\log(X/m)b}.
\]
For this upper bound use the whole interval \(X/m<q\le2X/m\), expand the forbidden congruences by inclusion-exclusion on \(d\mid W\) and use ordinary prime BV, with one reduced class per d and \(W\le\exp(\sqrt L)\ll(X/m)^{1/3}\). Its log power error is uniform even though the class depends on m. The main fraction is \(1/C(j/2)\sim\mathfrak S e^{-\gamma}/b\). Thus the \(1/\log\log J\) occupancy scale already permits a wheel covering of every row at a sufficiently large constant. This demonstrates a limitation of the method, **not** sharpness of the factor 4 or a lower bound on the number of true semiprime outputs.

**Replay.** Run **py -3 -B permutation95.py --source** from this folder (set TP_MAIN_RO to a local bare clone if the default path is absent). Without the option only arithmetic and the B ledger run. At \(X=2^{20}\), \(71\le m<128\) prime, the script forms all 13,845 prime pairs in their actual rows. Sorting q by residue mod 15, exactly three admissible unit classes per row cover all 1,349 hits for \(-2\) and 1,255 for \(+2\). The toy Selberg square on \(7,11,13,17,19\) with cutoff 19 has the asserted independent mean; its finite signed residual after the 15-mask is nonzero and differs in sign between the two shifts. Repeated-q collision examples use the complete unit table mod \(7\cdot11\cdot13\). These are checks of the construction, not effective values of the asymptotic estimate at this small X.
