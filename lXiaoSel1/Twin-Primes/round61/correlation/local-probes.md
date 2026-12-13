# R61 · Probing the large record locally, with adaptive choices

**Scope.** An extension of the classical-input [R60 half-information](../../round60/correlation/half-information.md) and [R60b two-three](../../round60/correlation/two-three.md) results. It uses Bombieri–Vinogradov for primes, not the project's changes to Hughes. This does not establish a matching upper bound on the unrestricted T table.

## 1. What may be read

Keep all parameters of R60, in particular \(0<\alpha<\theta<1,\ \epsilon=L^{\alpha-\theta},\ s=\log(1/\epsilon),\ L=\log X,\ \ell=\log L\). Fix an integer \(j_0\ge1\), a partition exponent \(A\ge3\), an exception exponent \(A_0>0\), and \(0<\delta<1/2\). There is a sufficiently small **fixed** \(c_*>0\) depending only on the fixed parameters such that one can take
\[
                           Y=X^{c_*\log\ell/\ell}.
\]
In addition to B, \(T\bmod q\) and the size cell of \(x_T=\log(X/T)/\log Z\), the observer may see all answers to the following deterministic procedure.

* For each prime \(p\le Y\), up to \(j_0\) times, choose any p-adic integer z and read \(v_p(T-z)\), with infinity permitted.
* The next prime, the point z and the stopping decision may depend on X, q, B and **all earlier answers**. Choices are made without separate access to C, T, the hidden count, the size cell, or the value of the observed residue. No comparison between hidden primes is used.
* The final partition of \(x_T\) can now also depend on the transcript. The restrictions on the number of intervals and their widths are unchanged. Use identical observation procedures on the true and the comparison records.

In particular a single query per prime recovers every factor of T through Y with its name and multiplicity. With five queries per prime this holds simultaneously for \(T,T-1,T+1,T-2,T+2\) (zero arguments use the convention above). The range Y exceeds \(\exp(L^\xi)\) eventually for every fixed \(\xi<1\). It is still \(X^{o(1)}\).

For each dyad \(Q\le q<2Q,\ Q\le X^{1/2-\delta}\), **outside the same set of \(O(Q L^{-A_0})\) moduli for all the procedures above**, the following R60 conclusions remain true with the enhanced observations, retaining the full B:

1. The fourth-residue TV against independent \((B_*,T(N),\mathrm{Unif}_4)\) observed as above is \(2s\epsilon/(\pi|\Gamma(i)|)+O(\epsilon)\) for mesh \(O(\epsilon)\).
2. The second- and third-residue TVs are \(O(\epsilon)\); for mesh \(o(\epsilon)\) they are \((c_d+o(1))\epsilon\), \(d=2,3\), with the constants of R60b (1). Optimal parity prediction then has success \(1/2+\epsilon+o(\epsilon)\).

This includes all \(q\le L^{C_0}\) by taking \(A_0>C_0+1\) for any prescribed fixed \(C_0\) and adjusting \(c_*\). No one observer is given a list of independent oracle runs over all q.

## 2. The transfer that suffices, and why the empty part is separate

Use \(\mu_{\rm p},\mu_w\) of R60 §2, \(w=L^R\) with R large fixed. In this note p in a sieve product denotes a prime, not necessarily the sampled prime. For every fixed N, with R large and \(c_*\) small after N, we prove
\[
 \frac1Q\sum_{Q\le q<2Q}\sup
 \left|\sum_{\substack{n\in\mathcal J\\C(n)>1}}
       (\mu_{\rm p}(n)-\mu_w(n))\,F(B,C,T\bmod q,\mathrm{transcript},x_T)\right|
                  \ll_N L^{-N}.                                     \tag{1}
\]
The supremum permits all the stated procedures and all tests bounded by one and constant on at most \(L^A\) intervals in the last argument given the others. F itself can see C for the purpose of estimating (1), but the **procedure cannot**.

Then choose \(N>A_0+3\) and apply Markov. Passing from \(\mu_{\rm p}\) to uniform primes costs \(O(1/L)=o(\epsilon)\). The model comparison in R60 (5) and R60b (5) was on the full discrete t for \(C>1\). The oscillation arguments after these formulas remain valid: for each fixed b, each t belongs to exactly one transcript-class-cell, so a given point of the variation measure can charge only the total weight of t within the mesh of that point, irrespective of how many distinct transcripts occur. The \(C=1\) part has true mass \(\epsilon+o(\epsilon)\) by R59b §1. For the fourth residue one can discard it at cost \(O(\epsilon)\). For the finer second and third residue comparisons and parity prediction, the cells containing it still lie in
\[
                |x_T-\log B/\log Z|\le O(1/\log Z)+o(\epsilon).
\]
Their **total** model nonempty mass and comparison mass are \(o(\epsilon)\), by R60b (4)–(5) and R60 (6)–(7). They therefore supply exactly the separate payment in R60b (7). This proves §1 from (1). In general one cannot model the empty case by an arbitrary-precision transfer: for instance \(v_p(T+h)\) is sensitive to the primality condition when \(B=C=1\).

## 3. Truncating adaptive answers

Write \(B=b,\ C=c>1,\ u=bc,\ T=t\). Truncate \(u\le Z^{C_3\ell}=X^{o(1)}\) as in R60 §2 at cost \(O_N(L^{-N})\). Thus \(c>U\). Fix \(\gamma=\delta/10\). For the chosen procedure define the answer modulus
\[
                 D_0=\prod_{p\le Y}p^{a_p},\qquad
       a_p=\max\{v_p(t-z): z\text{ queried at }p\},
\]
with zero maximum for no query and infinite modulus if appropriate. We can discard \(D_0>X^\gamma\) uniformly at the same error scale.

Indeed stop at the first answer causing the product to exceed \(X^\gamma\) and cap that single answer at the **least** exponent giving the crossing. The resulting product E belongs to \((X^\gamma,X^\gamma Y]\). For fixed b and q, list the replies at each prime in the order requested there and pad each list with zeros to length \(j_0\). There are at most \(\tau(E)^{j_0}\) such arrays. Each array determines at most one truncated path: simulate the deterministic choices from the start, reading answers in order until the crossing. In particular one need not sum over possible orders of primes. All replies on such a path impose necessary divisibilities \(t\equiv z\bmod p^a\). Jointly they put t in at most one class modulo E. There are \(O(X/(uE))\) possible t since \(uE\le X^{\gamma+o(1)}\).

Put \(v=(\log\ell)/(2\log Y)\). The harmonic price is bounded by
\[
 \sum_{\substack{E>X^\gamma\\ P^+(E)\le Y}}
       \frac{\tau(E)^{j_0}}E
 \ \ll\ L^{-\gamma/(2c_*)}
          \exp\!\left(O_{j_0}\left(\sum_{p\le Y} p^{-1+v}\right)\right)
 \ \le\ L^{-\gamma/(2c_*)+O_{j_0}(1)}.                               \tag{2}
\]
The Euler estimate uses \(v<1/4\) eventually and the difference from the reciprocal prime sum is at most \(v e^{v\log Y}\sum_{p\le Y}(\log p)/p=O(\sqrt\ell\log\ell)=o(\ell)\). The normalization for either measure costs at most \(O(L^{1+\tau+\beta})\) relative to \(1/X\), and \(\sum_{u:\,P^+(u)\le Z}1/u\ll V\). Thus \(c_*\) small enough suffices.

## 4. Exact replies at retained histories

Now enumerate complete transcripts with \(D_0\le X^\gamma\), requiring consistency under replay. Each query at p with reply a imposes
\[
                       t\equiv z\ (p^a),\qquad
                       t\not\equiv z\ (p^{a+1}).
\]
The positive congruences fix at most one class modulo \(D_0\). The remaining exclusions at each p include also \(p\nmid t\) for \(p\le Z\), which enforces the original split \(n=bct\). Here \(Y>Z\) eventually. Let \(I_p\) indicate failure of **any** exclusion at p. It is a union of at most \(j_0+1\) single congruences, to be expanded by ordinary exact inclusion-exclusion at this one prime.

Split the primes up to Y into the blocks with
\(2^{-i-1}\log Y<\log p\le2^{-i}\log Y\), \(i\ge0\). In each block approximate the indicator of no failures by the upper and lower Bonferroni polynomials \(U_i,L_i\) in the \(I_p\)'s through orders \(2(r+i)\) and \(2(r+i)+1\), respectively, where
\[
                          r=\lceil C_4\ell/\log\ell\rceil.
\]
The number of relevant blocks is \(O(\ell)\). Use \(\prod_i U_i\), with nonnegative error at most \(\sum_i (U_i-L_i)\prod_{j\ne i}U_j\), by the telescoping inequality in [R51a §1](../../round51/correlation/factor-range.md). For each expanded term, combine positive congruences and the chosen failures. The resulting modulus E for t (before m and q) has p-exponent equal to the maximum among \(a_p\) and the powers required by the chosen exclusions at p. Thus
\[
                E\le D_0 Y^{4r+6}\le X^{2\gamma}                     \tag{3}
\]
for sufficiently small \(c_*\) after \(C_4\). Any inconsistent term is zero. For fixed b,q and E the multiplicity in one expanded product is at most \(\tau(E)^{2j_0+1}\). Indeed the reply lists give at most \(\tau(E)^{j_0}\) choices, and the selected subsets of exclusions give at most \(2^{j_0+1}\) choices at each prime dividing E, one elsewhere. All moduli and residues in this expansion are determined without c. This independence also holds when terms with incompatible progressions are later discarded by simply upper-bounding with the entire list before that discard.

For the total error product, take absolute values of the expanded terms and sum over t **ignoring v and the intervals**, where \(v=T\bmod q\); the absolute test is at most one and the exclusions were combined before summing by v. For each fixed class modulo E there are \(O(X/(uE))\) t. Write \(J_0=2j_0+1\). The unrestricted Euler product
\[
          \sum_{P^+(E)\le Y}\frac{\tau(E)^{J_0}}E
                         \le L^{O_{j_0}(1)}
\]
uses local factors \(1+O_{j_0}(1/p)\). In the term with \(U_i-L_i\), E is divisible by at least \(l_i=2(r+i)+1\) distinct primes from block i. Its harmonic sum is therefore at most the last display times
\[
        \frac{(C_{j_0}\sum_{p\ {\rm in\ block}\ i}1/p)^{l_i}}{l_i!}
           \le\frac{(C'_{j_0})^{l_i}}{l_i!}
\]
by marking such a subset of divisors. This is at most \(L^{-2C_4+o(1)}\) uniformly in i, by Stirling. After the costs already noted after (2) and summing over i, the error is \(O_N(L^{-N})\) on choosing \(C_4\) large. The block truncation, not an order proportional to \(\ell\) at every prime scale, permits the stated Y.

## 5. Progression comparison and large-prime exclusions

Fix an expanded term of the upper product, giving \(t\equiv t_0\bmod E\). Add \(t\equiv v\bmod q\) and \(ut\equiv a-h\bmod m\). The resulting n-progression has modulus
\[
                   D=[m,u[q,E]]\le X^{1/2-\delta/2}.
\]
The number of tuples \((q,u,E)\) producing D is at most \(\tau(D)^3\) and the extra multiplicity at E is at most \(\tau(D)^{J_0}\). The number of v and endpoints is at most \(2QL^A\) per term. Thus the maximal Bombieri–Vinogradov and Cauchy argument of R60 §2 gives \(O_N(L^{-N})\) in the average of (1), now with divisor exponent \(3+J_0\). This remains true for each q maximizing over its separate procedures: after bounding by these multiplicities the residue and endpoint choices do not occur in the error sum.

For the model, (4) in R60 applies unchanged. Indeed for each q the number of floor errors after Bonferroni at the primes through w is \(\ll QX^{2\gamma+o(1)}\) by (3), the transcript count and \(u=X^{o(1)}\). Before normalization this is \(o(X^{.8})\). For each fixed \(q,u,E,t_0\), summing the unnormalized local densities \(1/D\) over compatible v costs at most \(1/(uE)\). Thus the total main weight before the w-sieve has only fixed log-power losses, and the two adjacent orders \(C_5\ell+O(1)\) at w suffice as in R60.

Finally compare the two local main terms (3)–(4) of R60. The differences of Euler multipliers cost \(O(L/w)\) relatively. For a forbidden nonunit at a prime \(p>w\), \(p\mid D\), we necessarily have \(p\nmid u\), since \(p>|h|+m\). If \(p\nmid E\), the prime divides q and bans just a \(1/p\) fraction of the compatible v, as in R60. These arguments cost \(L^{O(1)}/w\) in total, including the local prefactors and normalization.

If \(p\mid E\), however, the answer path itself could have forced the forbidden value. At fixed \(b,q,E,t_0\), an additional bad class requires
\[
                   bc\,t_0+h\equiv0\pmod p .
\]
There is no such c if \(p\mid bt_0\). Otherwise it selects one class of c. **The center choices and \(t_0\) were made independently of c.** Since \(c>U\), even dropping the prime support of c entirely gives
\[
     \sum_{\substack{U<c\le3X\\bc\,t_0+h\equiv0\ (p)}}\frac1c
                         \ll L/p+1/U
\]
by summing a harmonic progression. Use the bound \(1/(bcE)\) after summing v, then this estimate and finally the multiplicity at E. The extra price, aside from fixed powers of L, is bounded by
\[
 \begin{split}
  \sum_{P^+(E)\le Y}\frac{\tau(E)^{J_0}}E
                    \sum_{\substack{p\mid E\\p>w}}(L/p+1/U)
   &\ll L^{O_{j_0}(1)}
                   \sum_{w<p\le Y}\frac1p(L/p+1/U)\\
   &\ll L^{O_{j_0}(1)}(L/w+\ell/U).
 \end{split}
\]
Here \(\sum_{P^+(b)\le U}1/b\ll W\), already allowed in the log-power losses. Choose R sufficiently large, and (1) follows.

The proof controls these **local** choices, not an oracle which can choose new points after seeing C or the unobserved T. In particular the argument does not average an arbitrary hidden-label-dependent bad prime class over c.
