# R32 · A single signed rough-progression test for ZZ

**Paper reduction on the original \(m,m+2\) sample. The remaining lower bound is open.** The weight in a progression below observes one actual Z and a much coarser second roughness condition; it does not inspect a second Z. The true cofactor restriction must not be dropped. No common external multiplier is introduced. This note does not estimate the required parity-sensitive signed sum from below.

## 1. One test and its price

Take the [batch 05 definitions](../../community/batch05/arithmetic-targets.md), in particular \(a=.144,b=.272,\ Z=C+L_{\rm wit}/2\), where \(L_{\rm wit}\) counts the 2- and 4-lower-prime witnesses there, not a log. Write \(z=m(Z)\) for its limiting single-variable mass, \(1.95080<z<2\), and use the same V, H, singular series, and \(L=\log X\). Fix \(\sigma=.003,\ w=X^\sigma\). Use one sign \(h=2\) or \(-2\) throughout, and form the genuine rough progression discrepancy
\[
 R_h(d)=\sum_{\substack{d\mid m\\P^-(m)>w}}
 V(m/X)\left(\frac{Z(m+h)}{H}-\frac{zL}{X}\right).
\]
The sum here is over m divisible by d. This ordinary-integer reference includes **the same exact presieve**. It is computable without an assumption on shifted correlations. For a squarefree d let D denote the list of its prime exponents \(\log_X p\); write \(|D|\) for length and \(s_D\) for their sum. Take \(\Psi\) from §2 and put
\[
 {\cal Z}_h=
 \sum_{\substack{X^{.42}<d\le X^{.997}\\P^-(d)>w,\ \mu^2(d)=1\\\Omega(d)\le25}}
      \mu(d)(1-s_D)\Psi(D)R_h(d).                                    \tag{1}
\]
Then
\[
   \limsup_{X\to\infty}|[Z,Z]-z^2-{\cal Z}_h|<.0021 .                \tag{2}
\]
Thus for **one** fixed orientation, or for their average,
\(\limsup {\cal Z}_h\ge-.27\) implies \(\limsup[Z,Z]>3.533\), enough for the ZZ question. This does not prove PF. In particular the two criteria are not to be interchanged with estimates along disjoint subsequences. The sign in (1) is not an absolute value; \(\Psi\) itself may change sign.

## 2. Leave the witness intact

For a list A write \(v=1-s_A\); a mark lies in \((a,b]\). Define the following nonnegative weights on the free lists (a zero condition means contribution zero).
* \(B_C(A)\) requires \(A\ne\varnothing\), every entry \(>a\), \(v>b\), and at most one mark. It is 1 with no mark and \(1/(2(1-u))\) with one mark u.
* \(B_L(A)\) sums over each choice of the marked u and descending lower list \(r_1,\ldots,r_j\) in A, \(j=2,4\), satisfying the displayed tests of ZZ and \(a\ge r_1>\cdots>r_j\). All other entries of A and v must exceed \(r_j\). If \(s=u+\sum r_i\), add \(1/(2(1-s))\) for this choice.

Write \(B=B_C+B_L\). The weight is zero if \(v\le0\), and
\[
                \Psi(D)=\sum_{A\subseteq D}(-1)^{|A|} B(A).          \tag{3}
\]
Here choices are by distinct indices. With \(t(u)\) from batch 05, \(s< u+t(u)\le.625\) when \(j=4\): \(r_1+3.1r_2<t(u)\). When \(j=2\), \(s\le b+2a=.56\). The terminal exponent is \(>.0125\) in either case: for four, \(r_2\ge(.32-a)/5\), \(3r_4>1.1r_2\); for two the claim is stronger. Thus B is bounded and of finite length on lists of total at most one. The apparently long alternating sum has some exact sparsity: at a fixed L witness in D with \(1-s_D>r_j\), any additional entry of D larger than \(r_j\) kills its whole contribution by pairing subsets. For C when \(1-s_D>b\), its term is \(-1\) if D has a prime above b, and otherwise \(-\sum_{u\in D\ {\rm marked}}1/(2(1-u))\).

On a unit partition U, outside null ties,
\[
        \sum_{i\in U} u_i B(U\setminus\{i\})=Z(U).                  \tag{4}
\]
Indeed on C the omissions above b have total mass 1 or \(1-u\); a lone prime gives zero. For a counted L witness omit **only outside** its \(j+1\) specified indices. This leaves mass \(1-s\), and the least-prime restriction in B retains precisely the original witnesses. No witness factor is used as the omitted coordinate for its own term. Consequently for the free-list measure \(d{\cal N}=\prod du_i/u_i\) divided by the length factorial, including the empty atom,
\[
 \int B_C\,d{\cal N}=m(C)<1.724,\quad
 \int B_L\,d{\cal N}=m(L_{\rm wit}/2)<.24975,\quad \int B\,d{\cal N}=z .
\]
This follows by eliminating the omitted coordinate in (4), whose reciprocal cancels. All active entries exceed \(\sigma\). These masses use only batch 05 §§3–4.

The elementary finite-difference identity
\[
  \sum_{D\subseteq U}(-1)^{|D|}(1-s_D)\Psi(D)=Z(U)                  \tag{5}
\]
follows by fixing A first. The sum over \(D\setminus A\) is the alternating difference of the sum of the unchosen parts in \(U\setminus A\), which vanishes except for a singleton remainder, where it equals that part. The signs from A cancel. The resulting sum is (4).

## 3. Transfer and removal of the low moduli

At this fixed \(\sigma\), observe the partitions of w-rough m under the positive measures with weights \(V(m/X)Z(m+h)/H\) and \(V(m/X)L/X\). The second has ordinary weak limit \(\mu_{\sigma,1}\) as in R30, by harmonic summation and the PNT. We use the following two bounds on every weak limit \(\nu\) of the first:
\[
 0\le \nu\le 6\mu_{\sigma,1}\quad\text{using the batch 05 transfer};
 \qquad
 0\le \nu\le 2\cdot10^7\mu_{\sigma,1}\quad\text{without it}.           \tag{6}
\]
A prime-output estimate does not apply as such to a composite output.

Here and below a fixed input box means a fixed nonnegative indicator of a bounded-factor exponent box on m, divided by the ordering factorial when using all ordered labels. By [R31, signed-second §2](../../round31/repository/signed-second.md), such inputs have summed discrepancies in residue \(-h\bmod d\) for odd squarefree \(d\le X^{1/2-\delta}\) of \(O_A(X/L^A)\) for each fixed A. This follows there by BV for a single prime and by the primitive large sieve and Siegel–Walfisz for two or more. The same conclusion for a finite linear combination of such boxes holds with the fixed weights handled by Mellin separation.

Consequently, if the output \(m+h\) is required to be \(X^r\)-rough at a fixed \(2r<1/2\), its upper price per ordinary input mass is \(1/r\). Indeed repeat that reference's separate output presieve at \(X^\tau\) with \(\tau\downarrow0\) **after** the arithmetic limit, testing \(S_r^2/r^2\), which is 1 on that rough event. The Gram mean at unit total is \(r+o(1)\). If additionally counting every prime mark \(u\in(a,b]\), the same upper price becomes \(\log(b/a)/r\) provided \(r<a,\ b+2r<1/2\). Select the marked index as well as the two subsets in the square; they are disjoint from that index. Its measure \(du/u\) leaves total \(1-u\), where the same Gram limit is uniform by [R30 (2)](../../round30/repository/parity-split.md). The absolute expansion on the marked interval costs \(O(\tau^{-4})\), harmless against the superpolynomial relative error in the presieve comparison. Sums with repeated large factors are negligible before each fixed-\(\tau\) limit.

Now \(Z\le W_0+E-P\) with **the unmodified** W of [batch 05 §2](../../community/batch05/arithmetic-targets.md). Against any fixed input box the W transfer there and [R26 §2](../../round26/lead/two-slots.md) give upper price 3.049255 after its auxiliary limits, with no later fold gains used. Indeed for three or more input factors the smallest gives a true axis at most \(1/3+o(1)\), while the one- and two-factor cases use the HB treatment of [CI §3](../../round20/sieve/CI-folded.md); choose the auxiliary slack much smaller than the fixed input cutoff. Since \(k\le6\) on T for large X, \(E\le k T/3\); use the marked square at \(r=.1\), costing at most \(10\log(b/a)/3<2.13\). Their sum is below 6. Independently \(Z\le 3(80+\binom{80}{3})1_{P^->X^{.0125}}\): there are at most six marks, the final prime is the fixed least, and fewer than or equal to 80 factors overall. On T there is no L contribution. The unmarked square at .0125 thus suffices for the second bound in (6). These box inequalities imply bounded total mass at fixed cutoff and the asserted domination by regularity, applying first to open box enlargements. In particular ties or threshold planes on positive-dimensional simplices are null.

All counts are bounded functions at fixed cutoff. Repeats have negligible normalized cost by summing over divisibility by \(p^2\), \(p>w\); the same applies to active Z on the other side. Apply (5) against the signed difference of the two measures (the second multiplied by z). This is legitimate on every subsequential limit since \(s_U=1+O(1/L)\), the displayed tests are bounded and piecewise continuous with null boundaries, and every proper nonempty selection with a specified sum has null boundary. The full selection has a vanishing linear factor, and the empty one has zero B. The difference is \([Z,Z]-z^2+o(1)\), also for \(h=-2\) by translation of V. Proper selections have \(s_D\le1-\sigma\) in the limit. Thus the same arithmetic formula as (1) without its lower-end and length restrictions recovers this difference up to \(o(1)\).

To discard \(d\le X^{.42}\), apply the same box distribution in the **reverse** direction, now with Z as input and the w-rough condition on m as output. Approximate Z above and below by finitely many bounded fixed exponent boxes, respecting its support away from zero. This approximation is only for the input, not a pointwise assertion on arbitrary shifted correlations. At fixed \(\sigma\) the total arithmetic test on any m with \(P^-(m)>w\) is bounded by a fixed constant, and the cost of input strips of arbitrarily small ordinary mass is correspondingly small by the unmarked square at \(r=\sigma\) against those strips. Equivalently one can use the upper and lower bounds below on the strips with positive coefficients. The output restriction at 2 is automatic on the Z side; include 2 in the presieve for the ordinary side. Shifting V back to the input costs an asymptotically negligible term; one can also use its translated smooth version in the box argument.

Use the Bonferroni blocks of [R30 transfer §2](../../round30/repository/eh-transfer.md) with upper degrees \(10+2i,\ i\ge0\) and one extra degree in the lower correction in any one block. All auxiliary divisors are at most \(X^{26\sigma}\), since \(\sum_{i\ge0}2^{-i}(11+2i)=26\). Thus the moduli including d are below \(X^{.499}\), and the separated primes below and above w identify both factors. Positive and negative parts of the bounded coefficient can be treated separately. For the ordinary sequence this uses just progression counting. For each fixed block the harmonic sum tends to \(\log2<.7\), and the local product to \(1/2\), both for \(1/(p-1)\) on odd primes and for \(1/p\) on the ordinary side. The local relative difference of upper and lower sums is bounded in the limit by \(2(.7)^{11+2i}/(11+2i)!\). The exchange with the sum over i follows by Mertens and a uniform positive lower bound on each block product, giving a summable factorial majorant, including the last blocks. Hence either global comparison has limiting relative error at most
\[
  \Delta=2.1(.7)^{11}/11!.
\]
Indeed if the local bounds sum to d', telescoping with all other upper bounds costs at most \(d'\exp(d')\le d'/(1-d')\).

Both exact local products would give, after the normalizations, the same main coefficient \((z e^{-\gamma}/\sigma+o(1))/d\), uniformly: \(d/\varphi(d)=1+o(1)\) since its bounded number of factors all exceed w, and the ratio of the odd shifted product to the ordinary product is the singular series in the limit. The total absolute harmonic weight of the low d tests is bounded in the limit by
\[
  \int_{s_D\le.42}|\Psi(D)|\,d{\cal N}_\sigma(D)
   \le \int B(A)\,d{\cal N}_\sigma(A)\,
         \exp\left(\int_\sigma^1\frac{dx}{x}\right)
   = z/\sigma .
\]
Here \({\cal N}_\sigma\) is restricted to entries in \((\sigma,1]\); splitting a free list into two indexed sublists pays exactly their two factorials. It follows that the entire low cost is at most \(8\Delta/\sigma^2<.000925\).

## 4. Uniform high-length tail

By (6) the signed limiting measure is dominated in absolute value by \(M\mu_{\sigma,1}\), \(M=6\) (or \(2\cdot10^7\) in the elementary variant). Integrate all selections with \(|D|>m_0\). The complementary list has density \(\omega((1-s_D)/\sigma)/\sigma\le1/\sigma\); the empty atom has zero coefficient. On \(s_D\le1\), use \(1-s_D\le \exp(T(1-s_D))/(eT)\), \(T=22\). Define \(J_\lambda=\int_\lambda^1 e^{-Tx}\,dx/x\) and \(R_l(y)=y^l/(l!(1-y/(l+1)))\) for \(0<y<l+1\). A bound for this entire cost is
\[
 \frac{M}{eT\sigma}\left[
 1.724 e^{T(1-.144)} R_{m_0-2}(J_\sigma)
 +\frac43\cdot .131\max\left\{
 e^{T(1-.372)}R_{m_0-2}(J_\sigma+J_{.0125}),
 e^{T(1-.448)}R_{m_0-4}(J_\sigma+J_{.0125})\right\}\right].          \tag{7}
\]

Indeed for C at most three A indices can occur: v exceeds b and there is at most one mark. At least one active index is present; integrate A directly with mass \(<1.724\). The other indices of D contribute a free list of length at least \(m_0-2\). For L separate its \(j+1\) marked witness indices. Their unweighted harmonic volume summed over the two lengths is \(<.131\): in [batch 05 §4](../../community/batch05/arithmetic-targets.md) the remaining Buchstab density is at least \(.55/a\), and the witness mass is below .24975 after the factor \(1/2\). The witness weight per choice is at most \(4/3\). Since \(\sum r_i\ge jt(u)/(j+2)\), the witness sum s is at least .372 or .448 respectively, by the three linear pieces of \(t(u)\). Among all other D indices, one chosen into A must exceed .0125, and one outside A need only exceed \(\sigma\). Forgetting all other requirements gives the combined exponential tail in (7). We use a maximum because the upper volume .131 was for the **sum**, and no extra ordering factor is introduced.

The rational replay [zz_gate.py](zz_gate.py) uses \(J_\sigma<2.23,\ J_{.0125}<.98\); it bounds the integrals by left step sums on the mesh \(10^{-4}\), with \(e^{-22k/10000}\le (10000/10022)^k\). With \(M=6,m_0=25\), (7) costs below .001136. With \(M=2\cdot10^7,m_0=33\) it costs less still. Together with the low-end cost this proves (2). The **33-factor variant** changes (1) from 25 to 33 and avoids the W transfer entirely.

**Scope.** Exact presieving near the upper end is expensive: at \(d\) just below \(X^{.997}\) the remaining factor can itself be a single prime. No passage from a generic fixed level below one to the target sign in (1) is made. The reduction buys a bounded signed statistic, a fixed cutoff and the removal of all low moduli at the explicit price above, not an unconditional numerical lower bound for the omitted large-modulus correlation.
