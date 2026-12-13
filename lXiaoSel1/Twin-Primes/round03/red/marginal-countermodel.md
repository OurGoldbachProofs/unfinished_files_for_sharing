# R3 red: a positive-width congestion model after local correction

**Precise scope.** This is an information-separation lemma on real integer inputs, with real prime \(q,h\) or \(q,s,t\) and an explicitly **counterfeit output predicate** on \(n=qh+2\). It disproves an inference from the stated congruence marginals alone. It neither changes nor estimates the genuine von Mangoldt function and cannot disprove any theorem using its extra structure. The representative band chosen below has fixed positive logarithmic width and is inside the true .175 target.

## 1. Statement

Take \(L=\log X\), \(\mathcal Q=\{q\ {\rm prime}:X^{.18}<q\le X^{.19}\}\) and \(n=m+2\) with \(X<m\le2X\). For \(q\in\mathcal Q\) use the true two rows from [the moment note](positive-second-moment.md):
\[
 \mathcal H_{q,1}=\{h\ {\rm prime}: h\ge q,\ X<qh\le2X\},
\quad
 \mathcal H_{q,2}=\{st:q\le s\le t,\ s,t\ {\rm prime},\ X<qst\le2X\},
\quad H_{q,j}=|\mathcal H_{q,j}|.
\]
Let \(W_0\) be any fixed even integer (it can contain every modulus up to any prescribed constant), \(K>0\) any fixed real, \(F\ge0\) a fixed integer, \(B=\lceil L^F\rceil\). Partition \((X,2X]\) into \(B\) equal real-length half-open blocks; write \(M=X/B\). There is a fixed \(\gamma>0\), depending on these choices, and for all sufficiently large \(X\) there is a Boolean function \(A^\#(m)\) with these properties, where \(A(m)=1_{\mathbb P}(m+2)\):

* All changes have \(P^-(m)>X^\gamma\), so **every** sum with \(d\mid m,\ 2\le d\le X^\gamma\), even on arbitrary subintervals and with arbitrary additional weights, is unchanged. No \(m\) which is prime changes. Every positive output has \(P^-(m+2)>\exp(\sqrt L)\).
* In each block, the counts in each residue class of \(n\bmod W_0\) are identical to those for \(A\). This is also true with the additional condition \(n\equiv2\bmod q\), for **every** \(q\in\mathcal Q\). This is **one** designated residue modulo a large prime \(q\), not a statement about the other residues of that prime. In fact all changed points have exactly one distinct \(\mathcal Q\)-prime factor in \(m\), so the joint conditions for several distinct such factors are unchanged as well.
* Except for \(q\) of reciprocal mass \(\sum 1/q=o(1)\), simultaneously for both \(j=1,2\), the extra output mass on the true row is
\[
  \sum_{h\in\mathcal H_{q,j}}\big(A^\#(qh)-A(qh)\big)
       = (K+o(1))H_{q,j}/L. \tag{3}
\]
The changes on these target rows are all additions. The entire number of changes is \(O_{K,W_0,F}(X/L^2)\). The estimates are uniform in the nonexceptional rows.

Define \(\Lambda^\#(n)=\Lambda(n)+\log n\,(A^\#(n-2)-A(n-2))\), retaining ordinary prime-power contributions. Added points can be made not to be prime powers. For either a fixed even primorial \(W\) or the growing presieve \(\Lambda_w\) with \(w=\exp(L^{1/3})\) in the [R2 handoff](../../round02/lead/handoff.md), the discrepancy on each selected row then increases by \((K+o(1))H_{q,j}\). The model term has not changed at all. In particular \(K\) can be chosen larger than any proposed fixed upper multiplier on that positive-width band. The construction is allowed to depend on \(X\) and the finite precision choices; there is no efficiency claim.

## 2. Uniform supplies for the two genuine row types

By the prime number theorem, \(H_{q,j}\asymp X/(qL)\) uniformly. For \(j=2\) the upper bound follows by summing \(O(X/(qsL))\) over \(q\le s\le\sqrt{2X/q}\); the reciprocal prime sum is bounded since \(q>X^{.18}\). For a lower bound use just \(X^{.27}<s\le X^{.28}\), so that \(t>X^{.53}>s\); the reciprocal prime sum tends to \(\log(.28/.27)>0\). This restricted subfamily suffices for additions. In both row types all factors other than \(q\) in the selected subfamily exceed \(X^{.19}\), so no other prime of \(\mathcal Q\) divides such \(m\).

Fix a block and an \(r\bmod W_0\) for which \(\gcd(r(qr+2),W_0)=1\). The number \(J\) of such classes is positive and independent of \(q\): \(q\) is a unit, and \(x=-1\) is allowed for \(x=qr\). We seek entries \(h\equiv r\) with \(P^-(qh+2)>Z=\exp(\sqrt L)\), but \(qh+2\) composite and not a prime power.

Write the row expression as \(m=a t\), \(a=q\) for a prime cofactor, or \(a=qs\) for a chosen prime \(s\) in the restricted subfamily above. The variable \(t\) is prime in an interval of length \(M/a\) at height \(Y=X/a\ge X^{.53}\), in one fixed reduced class modulo \(W_0\) (the class may vary with \(q,s\)). For each squarefree \(d\) supported on primes \(\ell\le Z,\ \ell\nmid W_0\), the extra condition \(d\mid at+2\) gives one reduced residue modulo \(d\), since \(a\) has no such prime divisor and \(2\mid W_0\). Thus on this sequence of \(t\)'s we have dimension-one density \(1/\phi(d)\) and model mass \(\asymp_{W_0} M/(a L)\). Take level \(Z^3\) in the lower linear sieve. At both endpoints the ordinary maximal-residue Bombieri–Vinogradov theorem for the prime variable \(t\) applies since \(W_0 Z^3\ll Y^{.49}\), with any desired fixed log saving. This power margin handles all endpoint constants including integer cutoffs (one may take \(z=\lfloor Z\rfloor+1,\ D=z^3\)). Mertens' product and \(f(3)>0\) yield \(\gg_{W_0} M/(a L^{3/2})\) survivors. To upper-bound the subset with \(at+2\) actually prime, use the **upper** linear sieve with \(z=X^{.025}\), \(D=z^3\), still inside the ordinary BV range and below the prime divisors of \(a\), giving \(O_{W_0}(M/(aL^2))\). All estimates are uniform for this fixed \(F\), taking the BV saving larger than \(F+5\).

After summing \(1/s\) for the second type, the lower supply in each row, block and admissible class is \(\gg_{W_0}M/(q L^{3/2})\). Removing all higher prime powers costs at most \(O(\sqrt X L)\) per row even by the global bound, negligible here. To realize (3), add exactly
\[
 C_{q,j}=\left\lceil K H_{q,j}/(J L B)\right\rceil
\]
of these composite outputs for each admissible class, each block, and each good \(q\) defined below. This is \(O_{K,W_0}(M/(qL^2))\), much smaller than the available supply. The total rounding error per row is \(O_{W_0}(B)=o(H_{q,j}/L)\).

## 3. Compensation preserving the single-prime and fixed-modulus data

Each added \(m\) is assigned its class \(n\equiv b_0=qr+2\bmod W_0\). Distinct \(r\) give distinct \(b_0\). Both \(b_0\) and \(b_0-2\) are units modulo \(W_0\). To compensate, seek true primes \(n\) in the same block and class with
\[
 q\mid m,\quad r_*\mid m\text{ for some prime }X^{.02}< r_*\le X^{.03},\quad
 P^-(m)>X^\gamma,\quad q'\nmid m\ \ (q'\in\mathcal Q\setminus\{q\}).
\]
These deletions are outside both true target rows for **all** \(q\in\mathcal Q\): their least prime factor is \(<X^{.18}\), and the no-other-\(q'\) condition also prevents collateral changes to a different large-prime marginal. The small exponent \(\gamma>0\) below can be chosen strictly less than .01.

First count pairs \((r_*,n)\), allowing extra \(q'\)'s, then subtract an upper bound for pairs having any such \(q'\). For the basic count the progression is \(n\equiv b_0\bmod W_0,\ n\equiv2\bmod qr_*\); for the upper count use \(qq'r_*\) in place of \(qr_*\). Sieve \(m=n-2\) by primes \(\ell\le X^\gamma,\ \ell\nmid W_0\) at level \(D_*=(\lfloor X^\gamma\rfloor+1)^3\). The density is \(1/\phi(d)\) at every squarefree sieve modulus \(d\). Write
\[
 V_\gamma=\prod_{\ell\le X^\gamma,\ \ell\nmid W_0}\left(1-\frac1{\ell-1}\right)
 \sim \frac{c(W_0)}{\gamma L},\qquad c(W_0)>0,
\quad
 B_{q,b_0}=\frac{\pi(\text{right}+2)-\pi(\text{left}+2)}
 {\phi(W_0)(q-1)}
 \sum_{X^{.02}<r_*\le X^{.03}}\frac1{r_*-1}.
\]
The last sum is over primes. Here \(B_{q,b_0}\asymp_{W_0}M/(qL)\). Applying the lower and upper linear sieves and the union bound for the additional \(q'\)'s gives a lower bound for the desired pair count of
\[
 B_{q,b_0}V_\gamma
 \left(f(3)-F_{\rm sieve}(3)\sum_{q'\in\mathcal Q\setminus\{q\}}\frac1{q'-1}
           +o(1)\right)-\mathrm{Err}_{q,b_0}.
\]
The bracket tends to a positive limit, because \(f(3)=2e^{\gamma_E}\log(2)/3,\ F_{\rm sieve}(3)=2e^{\gamma_E}/3\), and the reciprocal sum tends to \(\log(19/18)<\log 2\). The constants implicit in the resulting **leading** positive multiple of \(M/(\gamma q L^2)\) can be taken independent of small fixed \(\gamma\); thresholds and remainder constants need not be uniform in \(\gamma\). The multiplicity from \(r_*\) is at most 51 for all large \(X\) by \(r_*>X^{.02}\).

For clarity, the total remainder over \(q\), for each given block and each \(b_0\), is \(O_{W_0,A}(X/L^A)\) for any fixed \(A\) by ordinary BV at the two prime endpoints. The moduli are \(W_0qr_*d\) or \(W_0qq'r_*d\), bounded by \(O_{W_0}(X^{.41+3\gamma})<X^{.49}\) eventually. Apart from interchanging \(q,q'\), each determines its constituent factors, since the prime windows for \(q,r_*,d\) are disjoint and \(W_0\) is fixed. Thus there is bounded multiplicity in the sum of absolute remainder terms; no BV estimate for a single large modulus is being assumed. Sources for the sieve and BV normalizations: [Li–Liu, §2.2–2.3, Lemmas 2.2–2.3](https://arxiv.org/pdf/2606.05224#page=7), [Maynard I, (1.1)–(1.2)](https://arxiv.org/pdf/2006.06572#page=2).

If multiplicity-one ownership is desired, also exclude \(q^2\mid m\) from the deletion pool: this costs at most \(M/q^2+1=o(M/(qL^2))\) per row and block. Choose \(\gamma\) sufficiently small so that after division by 51 and a factor of two for error there are more than \(C_{q,1}+C_{q,2}\) deletions available per class and block. A row \(q\) is bad if a remainder exceeds half its lower main term in **any** class or block. Summing the errors over all \(B\) blocks and the fixed classes shows
\[
 \sum_{q\ {\rm bad}}1/q\ll_{W_0,\gamma,A} B^2 L^{2-A}=o(1)
\]
for \(A>2F+4\). Leave bad rows untouched. For every good \(q\), delete exactly as many true positives in the designated residue and block as were added there. Unique ownership by the prime \(q\) and the small \(r_*\) exclusion from the target prevent collisions. All deleted \(m\)'s are composite. This proves the claimed marginal preservation and (3). The total number changed follows from summing \(O(X/(qL^2))\) using Mertens. For \(d=1\) and for the special large-prime progression \(n\equiv2\bmod q\), arbitrary subintervals lose at most two boundary blocks of agreement, respectively \(O(X/(BL^2))\) or \(O(X/(BqL^2))\) counts. Weighting by \(\log n\) costs at most a further factor \(O(L)\) including the effect of varying \(\log n\) in complete blocks, by partial summation.

## 4. Local main term and exact logical limitation

On every row here the local average of \(Y^0_{qh}=\Lambda_w(qh+2)\), where \(w=\exp(L^{1/3})\) and \(\Lambda_w(n)=\prod_{\ell\le w}(1-1/\ell)^{-1}1_{P^-(n)>w}\), is \((S+o(1))H_{q,j}\) in **sum** units. Indeed, after fixing \(a=q\) or \(a=qs\) as above, apply the fundamental lemma of the dimension-one sieve on the prime \(t\) variable with \(D=X^{.1}\), so \(\log D/\log w\to\infty\). The variable \(t\) has height \(X/a\gg X^{.405}\) even for the full sorted two-prime row. BV applies to both endpoints, with an \(O_A((X/a)/L^A)\) total absolute remainder, and this is summed over a bounded reciprocal sum in \(s\). A truncated lower endpoint \(t\ge s\) is allowed; the error is in absolute interval units. At 2 there is no root on odd primes; at each odd \(\ell\le w\) the factor is \(1-1/(\ell-1)\), since \(q,s>w\). Multiplication by the presieve normalization gives \(S_w\to S\). Equivalently for a fixed even primorial use the fixed-modulus calculation in [the moment note](positive-second-moment.md).

Thus the ordinary model average is correct for actual full prime input rows. The synthetic test can nevertheless increase the true-row signed excess by any fixed multiple of the row length without altering the marginals just listed. One must use a fact about **actual** \(\Lambda\) beyond those marginals. This does not address all moduli through \(X^{1/2}\), joint conditions \(q\mid m\) with every medium-sized divisor, or analytic identities for \(\Lambda\). An unrestricted appeal to a genuine-prime upper sieve may also reject the synthetic data; no such compatibility is claimed.
