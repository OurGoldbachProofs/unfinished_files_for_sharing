# Both hidden primes may retain short intervals and residues

**Status.** Local paper deduction. Arithmetic inputs are [R62 §§1–4](../../round62/repository/two-erased.md), [R63 §§1–4](../../round63/repository/localized-erasure.md), hence the *printed* [Hughes v1 (2.2), Theorem 36](https://arxiv.org/html/2612.15815v1#S10). No strengthened shift estimate or short-interval prime number theorem is used. This concerns partially hidden factors of a shifted prime, not primes at a fixed gap.

## 1. The observations

Use the parameters of R63 §1. To specify them, fix a nonzero integer h, nonnegative \(\beta,\tau\), and \(D\ge1\). Write
\[
 L=\log X,\quad\ell=\log L,\quad \delta=H/X\in[L^{-\beta},1],\quad
 m\le L^\tau,\quad(a,m)=1,\qquad g=(a-h,m),\quad m'=m/g,\quad G(v)=v/\varphi(v).
\]
Take a uniform prime \(p\in(X,X+H]\) congruent to a modulo m. Compare to an integer p on the same interval and class, with probabilities proportional to
\(W(p)=G(\prod_{l\le w}l)\,1_{P^-(p)>w}\). Letters l in products are primes.

For \(A=100(10+D+\tau+\beta)\) and \(2,1/4,1/10\) as in R62 take \(K,B,C_\flat\) from Hughes. Take \(B_0>B+\tau+2,\ w=L^{B_0},\ F>2(C_\flat+B_0+A)\). For fixed \(0<\alpha<1,\rho_0>1\), take \(0<\sigma<\min(\alpha/2,1/8,1/(2K))\) and
\[
 P_i=L^{F16^{i-1}},\quad M=\max\{i:2\log P_i\le L^\sigma\}\asymp\ell,\qquad
 {\cal T}_i=(P_i,P_i 2^{\lfloor\log_2P_i\rfloor}]\quad (1\le i\le M).
\]
Band i is active if \(n=p-h\) has exactly one prime factor there counted with multiplicity. Let S be the active set.

Partition each consecutive dyad \((P,2P]\) in the bands into J equal intervals in log size and then by residue modulo r, with
\[
                  1\le J,r\le L^{1/(4K)}.                            \tag{1}
\]
The same integers J,r are used for all slots; they can vary with X. Both may be one. No coprimality between m and r is required. A cell states **the dyad, short interval and residue**. In fact any prescribed partition into \(O(J)\) intervals of log widths \(O(1/J)\), followed by these residues, works with constants depending on the two O bounds. Empty cells are omitted.

* On \(|S|\ge M/10\), draw distinct ordered i,j uniformly from S; otherwise disclose n with a failure flag. On success disclose i,j, the **two individual cells**, and all the other prime factors with multiplicities, withholding just the two prime identities. Let \(d_*\) compare these two observation laws in total variation.
* For each prescribed i,j distinct, condition first on both active and make the same successful disclosure. Let \(d_{ij}\) be the conditional observation TV.

Then
\[
                   d_*+\max_i\frac{1}{M-1}\sum_{j\ne i}d_{ij}
                               \ll M^{-1/2}.                         \tag{2}
\]
This is **not** a bound for every prescribed pair. A zoomed-in version is useful. Fix \(1<\rho\le\rho_0,\ U=\exp(L^\alpha)\); take C the complete part of n on \((U,U^\rho]\). Let \({\cal D}\) be any subset of integers supported on this interval with at most \(C_0\ell\) prime factors counted with multiplicity, \(C_0\) fixed. In (2) use the absolute norm of the difference of subprobability laws restricted to \(C\in{\cal D}\); for the second experiment restrict **after** conditioning on activation, and do not renormalize. Then the bound is
\[
             \ll {\cal B}/\sqrt M+L^{-D},\qquad {\cal B}=\sum_{d\in{\cal D}}1/d.           \tag{3}
\]
For (2) simply omit this condition throughout and use the single divisibility test \(1\mid n\), \({\cal B}=1\). The distinction from R63 is that the pivot is also narrowed, and both hidden factors retain their residues even in the presence of the original progression.

## 2. A common support, not the size of the whole reference measure

Put
\[
  b=(m',r),\quad G_{(m)}(r)=\prod_{l\mid r,\,l\nmid m}(1-1/l)^{-1},\quad
  \Delta=gG(m')\varphi(b)G_{(m)}(r),\qquad u=\delta+1/J.
\]
On \(\mathcal J=(X-h,X+H-h]\) use the two weights from R62, with \(\Phi(p)=(\log p)1_{\mathbb P}(p)\). Use full harmonic blocks
\[
 n=t\prod_{i\in S}p_i,\qquad d\mu=\frac1t\prod_{i\in S}\frac1{p_i}
 \quad\text{in counting notation},\qquad
 f(n)=\frac{\varphi(m)n}{H}1_{n\in{\cal J},\,n+h\equiv a\ (m)}(\Phi-W)(n+h).
\]
The block fixes S, all its cells, and \(t\le3X\) with \((t,m)=g\), no factor in active bands, no singleton in inactive bands and, in (3), \(C(t)\in{\cal D}\). Take all combinations of the active primes within their cells, with no restriction on n apart from these block rules. Each integer in the space occurs once and has mass \(1/n\); each required input lies in the space. Write \(E_I\) for the harmonic conditional average over positions I on blocks where \(I\subseteq S\), zero on the other blocks. The signed, unnormalized mass seen after erasing i,j on their activation is measured in absolute norm by \(\|E_{\{i,j\}} f\|_1\). Indeed the other slots, t and the block are recoverable from the record.

Crucially, the union of all the supports of \(E_{\{i,j\}}f\) has measure
\[
                                \ll u{\cal B}/\Delta.                \tag{4}
\]
If n is there, some \(n_0\) in the sample differs in only those two primes, in the same cells. Thus \(n\asymp X\), \(n\) lies in a common interval of length \(O(uX)\) around X, and
\[
  (n/g,m')=1,\qquad n/g\equiv(a-h)/g\pmod b,\qquad(n+h,r)=1.
\]
Indeed \(g\mid t\) so \(n/g\equiv n_0/g\pmod r\), and \(n_0+h\) has no prime divisor of r by (1) and \(w>r\). The first class is a unit modulo b. For any \(d\in{\cal D}\) majorize the C-condition by \(d\mid n\) and sum. The density of these necessary conditions is
\[
            \frac{1}{gdG(m')\varphi(b)G_{(m)}(r)}.
\]
For the factors of r dividing m, n+h is already a unit there since \(n\equiv n_0\bmod l\) for each such l. When counting the upper bound one can simply **drop** those unit conditions. For \(l\mid r,\ l\nmid m\) one root of \(n/g\) is excluded. The count follows by CRT; \(d\) is coprime to \(mr\). All moduli and the number of d are \(X^{o(1)}\), with endpoints negligible even per d since the expected count is \(X^{1-o(1)}\). Multiplying by \(O(1/X)\) proves (4). We have not summed a support error over the number of active sets, narrow cells or pairs.

## 3. The single-slot cost

We claim with the same parameters
\[
                         \|E_i f\|_2^2\ll_h(\Delta/u){\cal B}.         \tag{5}
\]
Use \(|x-y|^2\le2|x|^2+2|y|^2\) and \(V=\Phi,W\) in turn. Fix the dyad \(D_0=(P,2P]\) and a nonempty cell T there with \(v_T=\sum_{p\in T}1/p\); here p denotes an auxiliary prime. Given \(q=n/p_i\), all other cells, t and active slots are uniquely known. Merge those blocks before dropping restrictions. Using \(d\mid q\) for the high condition, the contribution of one d and T is at most a constant times
\[
 \frac{\varphi(m)^2}{\delta^2 v_T}
   \sum_{p,p'\in T}\frac1{pp'}\!
   \sum_{\substack{pq,p'q\in\mathcal J\\pq,p'q\equiv a-h\ (m)\\d\mid q}}
                   \frac{V(pq+h)V(p'q+h)}q .                        \tag{6}
\]
Diagonals over all cells in the band cost \(O(L^{2+2\tau+2\beta}J\varphi(r)/(dP_i))\): in each T use \(\sum p^{-2}\le v_T/P\) and the elementary count of multiples. For distinct p and \(p'\) put \(m_1=[m',r]\), \(z=\min(\delta,1/J)\). Necessarily
\[
       p'\equiv p\pmod {m_1},\qquad |p-p'|\ll zP.
\]
These use \((q,m)=g\), the same residue, both interval tests on n, and the log width of the cell. Exactly the [R62 (6)](../../round62/repository/two-erased.md) two-form upper sieve on q, with additional step d as in R63 §4, bounds the innermost sum by
\[
                     \ll_h \frac{\delta}{md}G(m)^2G_{(m)}(p-p').
\]
The interval in the progression variable can be enlarged to length \(\asymp\delta X/(Pmd)=X^{1-o(1)}\); skipping primes of d costs at most \(G(d)^2=1+o(1)\). No new prime in r is skipped here unless it was already skipped in R62.

For fixed p we can sum over all the necessary \(p'\) in the dyad rather than T. They satisfy
\[
 \sum_{\substack{p'\in D_0,\ p'\equiv p\ (m_1)\\0<|p'-p|\ll zP}}
        \frac{G_{(m)}(p-p')}{p'}
          \ll\frac{zG_{(m)}(r)}{\varphi(m_1)\log P}.
\]
Every prime in r outside m is already in the difference. Extract \(G_{(m)}(r)\) and expand the rest in squarefree divisors e of the difference coprime to mr, weighted by \(1/\varphi(e)\). Up to \(e\le P^{1/5}\) use Brun–Titchmarsh for \(m_1 e\le P^{.21}\) over an interval of length \(\asymp zP\gg P^{.99}\); sum \(1/\varphi(e)^2\). Larger divisors contribute \(O(P^{-1/5+o(1)})\) per candidate by the divisor bound. This is sufficient even summing trivially since \(\varphi(m_1)\le P^{.01}\).

The p sum now cancels \(v_T\) **exactly**, so even very sparsely occupied cells are allowed. There are \(O(J\varphi(r))\) cells per dyad and \(\sum_{D_0\subset{\cal T}_i}1/\log P\ll1\). Thus after summing d the off-diagonal bound is
\[
 \ll_h {\cal B}\frac{Jz}{\delta}
  \frac{\varphi(m)^2 G(m)^2}{m}
        \frac{\varphi(r)G_{(m)}(r)}{\varphi([m',r])}
       \le 2{\cal B}\Delta/u .
\]
Here \(Jz/\delta=1/\max(\delta,1/J)\) and
\(\varphi(m')\varphi(r)=\varphi(b)\varphi([m',r])\).
This proves (5). Both the unit factor away from m and the intersection factor at m are real costs, repaid by (4).

## 4. Completion and extra observations

For \(|I|=K\) one has \(\|E_I f\|_2^2\ll L^{-4D-10}\) by [R63 §4](../../round63/repository/localized-erasure.md). To check the enlarged price: in its dual absolute sum freeze only the K chosen cells. Their number of choices is \(O_K((L^\sigma J\varphi(r))^K)\ll_K L\) by the strict bound on \(\sigma K\) and (1). The residual q still determines all other labels, the restrictions on t and the entire activation test; the chosen cells are single-prime coefficients. Hughes with the same character average, interval cutoff and \(O(L)\) integral price as in R62 §3 applies, giving the stated estimate since \(\|f\|_\infty\ll L^{1+\tau+\beta}\). The factor \(1/v_T\) is never paid in a dual absolute sum.

By [ST (3)](../batch16/finite-interfaces.md), applied on each block,
\[
 \sum_{j\ne i}\|E_{\{i,j\}}f\|_2^2
   \le(K-2)\|E_i f\|_2^2+
        \sum_{i\in I,\,|I|=K}\|E_I f\|_2^2 .
\]
Together with (4), (5) and \(M^K=L^{o(1)}\), Cauchy gives
\[
 \frac1{M-1}\sum_{j\ne i}\|E_{\{i,j\}}f\|_1
    \ll\sqrt{\frac{u{\cal B}}{\Delta}
           \frac{{\cal B}\Delta/u+L^{-4D-9}}{M-1}}
       \ll {\cal B}/\sqrt M+L^{-D}.
\]
For random ordered pairs sum the same estimate over i and divide on each successful block by \(|S|(|S|-1)\gg M^2\). The auxiliary list, failure and conditioning estimates of R63 §2 do not depend on our disclosure: activation does not refer to the cell occupied. Failure contributes \(O(e^{-cM}{\cal B}+L^{-D})\), each activation pair has probability bounded below and the total restricted mass is \(O({\cal B}+L^{-D})\). Conversion from log weights and the changes to normalizations cost \(O({\cal B}/L+L^{-D})\); use R63 with divisor 1 for the two activation denominators. This proves (2) and (3).

One can **also** disclose a much narrower location for the original p. Given any fixed \(s_0>0\), start with the constants for \(\beta+s_0+1\) above, and reveal which of \(\lceil L^{s_0}\rceil\) equal intervals partitioning \((X,X+H]\) contains p. Apply the weighted proof on each subinterval, using the **original X, bands and w**, with the two Perron cutoffs still of total log cost \(O(L)\). The harmonic support and the one-coordinate sieve use the new \(\delta\) there, with center comparable to X. Average these bounds with the relative lengths and use the global normalization. For fixed activation conditioning apply this first to the unnormalized joint tables, then divide by the global activation masses. This costs no extra power in the result. It does not give either complete prime identity or any specified one lost position without a second erasure.
