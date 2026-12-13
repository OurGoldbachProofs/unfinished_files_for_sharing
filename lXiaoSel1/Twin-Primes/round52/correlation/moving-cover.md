# R52b · Ordinary rows with moving cutoffs and simultaneous fixed-power accuracy

**Status.** A paper deduction from [exceptional-rows (1)](exceptional-rows.md), in particular its off-major hypothesis (2) for the profiles and precision in §1 below. It extends [R51 wide §1](../../round51/lead/wide.md). This uses the project's proof modifications, not a claim that the published-form estimate in [Hughes v1](https://arxiv.org/html/2612.15815v1) has this uniformity.

Write \(L_0=\log Z,\ \ell_0=\log L_0\). The strengthened range is
\[
      \log D/\ell_0\to\infty,\qquad
      \log D=o(\sqrt{L_0}\,\ell_0).                                  \tag{1}
\]
**The second bound has the factor \(\ell_0\) outside the square root.**
Fix \(b,\beta,\tau,A\ge0\). For each interval \(I\subset(D,2D]\) of length \(|I|\ge D L_0^{-b}\), and each class modulo \(m\le L_0^\tau\) compatible with oddness, all but \(o(|I|/m)\) of the odd d in that class in I have the following property. Simultaneously for both \(h=\pm2\), every \(Q\le L_0^\tau\), every \(r\bmod Q\) with \((r,Q)=(dr+h,Q)=1\) and every \(Z\le U<V\le2Z,\ V-U\ge Z L_0^{-\beta}\),
\[
 \#\{q\text{ prime}: q\equiv r\bmod Q,\ U<dq\le V,\ dq+h\text{ prime}\}
 =
 (1+O(L_0^{-A}))\frac{\mathfrak S(dQ)}{\varphi(Q)}
                       \int_{U/d}^{V/d}\frac{dt}{\log t\,\log(dt+h)} . \tag{2}
\]
Here \(\mathfrak S(n)=2\prod_{p>2}(1-1/(p-1)^2)
 \prod_{p>2,\,p\mid n}(p-1)/(p-2)\). Uniformity in (1) is for any prescribed pair of bounding functions tending to their stated limits. There is no power rate in the proportion of exceptional d. In particular this gives no individual row, including \(d=1\). The q's used for opposite signs need not coincide.

## 1. The large range and admissible moving profiles

For \(\log D<\sqrt{L_0}\), use R51 directly. Else write
\[
 H_*=\sqrt{\ell_0}+\frac{\log(2D)}{\sqrt{L_0}},\qquad
 H_i=B^{i-1}H_*,\quad T_i=2M_0H_i,\quad
 z_i=L_0^{T_i},\quad c=\frac1{2M_0}.
\]
Here \(M_0\) is the fixed threshold of exceptional-rows; \(B>1\) and the number N of trials are fixed before taking the height limit. For each \(1\le i\le N\),
\[
 H_i\to\infty,\quad H_i=o(\ell_0),\quad
 \frac{\log^2(2D)}{L_0\ell_0}=o(H_i),\qquad
 \log z_i=O(\ell_0^2)=o(\log D).
\]
Throughout a trial i, take \(Z\le x\le8Z,\ L=\log x,\ \ell=\log L,\ H=H_i\). In particular the small part bound \(L_0^{H_i}\) on integers is at most \(L^H\), and the prime slots start above \(L^{M_0H}\). The same \(H_i\) is used on all the analytic dyads; their model cutoffs w may differ.

Let \(u_i(d)=\prod_{p\le z_i}p^{v_p(d)}\), \(a=d/u_i(d)\). The d is acceptable at i when
\[
 u_i\le L_0^{H_i},\qquad a\text{ squarefree},\qquad
 .35\ell_0\le k=\sum_jm_j\le .70\ell_0,\qquad \sum_jm_j^2\le4\ell_0, \tag{3}
\]
where \(m_j\) counts prime factors of a in bands
\((e^{w_j},e^{2w_j}],\ w_j=2^j T_i\ell_0,\ j=0,1,\ldots\),
stopping at the first upper endpoint reaching \(2D\). In particular
\(\sum m_jw_j\le\log(2D)\) for realizable profiles, \(k\asymp\ell\) and \(\max m_j=o(k)\). The band count is at most \(.74\ell_0\), and the conditions of R51 wide (3) hold since
\(\log(\log D/\ell_0)=\tfrac12\ell_0+O(\log\ell_0)\). Of the bands with nonzero occupancy at most \(.002\ell\) have \(w_j>L^{.499}\), accounting for at most \(\sqrt{.002\ell\cdot4\ell_0}<k/2\) slots. These are precisely the sorts of profiles for which we need the off-major estimate. The disjoint-slot construction is as in §3.

## 2. A finite number of trials, now at moving heights

For any prescribed \(\epsilon>0\), one can choose N and B, independent of the class and test, so that uniformly within each class the fraction missing (3) at every trial is at most \(\epsilon+o(1)\).

Indeed combine the class with oddness to obtain \(d\equiv a_0\bmod M\), \(M=[m,2]\), and write \(g=(a_0,M)\). By [R51 progression-cover §1](../../round51/correlation/progression-cover.md) the joint law of the valuations through \(y=z_N\) differs in total variation by \(o(1)\) from
\[
       v_p(g)+1_{p\nmid M/g}V_p,\qquad
       \Pr(V_p=j)=(1-1/p)p^{-j}\quad(j=0,1,\ldots)
\]
with independent \(V_p\). That proof applies unchanged with moving cutoffs: its block orders use \(s=\log D/\log y\to\infty\), combined moduli of log at most \((4\lceil\sqrt s\rceil+6)\log y=o(\log D)\), and an independent expected small-part log \(O(\log M+\log y)=o(\log D)\). All boundary errors are negligible even after dividing by the number \(|I|/M+O(1)\) in the class.

Write \(c'=c/2,\ \lambda=c'/16\) and fill in any suppressed odd-prime variables in that independent model. Take \(N\) so that \((1-\lambda/2)^N<\epsilon/2\), then \(B>\max(2/\lambda,16N/(c'\epsilon))\). As in [R50 finite-cover §2](../../round50/correlation/finite-cover.md), at trial i ask for no prime divisors between \(z_i^\lambda\) and \(z_i\), and log cost at most \((c'/2)\log z_i\) from the lower portion of the new block \(z_{i-1}<p\le z_i^\lambda\) (start with \(z_0=1\)). Their independent chances are \(\lambda+o(1)\) and at least \(7/8-o(1)\), by Mertens and Markov; the blocks are independent. The probability that any older part costs more than \((c'/2)\log z_i\) is at most \(2N/(c'B)+o(1)\), without conditioning on earlier failure. The deterministic \(\log g\le\log M\) is paid from \(c-c'\). This proves the small-part assertion.

For each trial, large-prime squares have probability \(O(1/z_i+M\sqrt{2D}/|I|)=o(1)\). For the distinct prime counts truncated at \(D^{.05}\), the expectation of the total is
\[
       \sum_{z_i<p\le D^{.05}}1/p+o(1)
       =\tfrac12\ell_0+O(\log\ell_0).
\]
All products of up to four distinct such factors have relative errors \(O(D^{.2}M/|I|)\) in their independent divisibility probabilities by CRT, so even the uncentered moments have absolute errors \(o(1)\). By the factorial-moment calculation in R50 finite-cover §3 the total count has variance \(O(\ell_0)\), and the sum of squared band counts has expectation at most \(\ell_0+O(\log\ell_0)\) and variance \(O(\ell_0)\). Hence with probability \(1-o(1)\) the latter is at most \(1.5\ell_0\). The remaining at most twenty factors change the total by a bounded amount and give a full sum of squares at most \(3\ell_0+800\). Chebyshev and a finite union bound establish the rest of (3).

## 3. Accounting for the aggregate error, not a separate bound on each u

Fix i, sign h and \(Q,r\), let \(Q_0=3Z/D\), and take only admissible d. On all acceptable rows together, for each \(Z\le x\le8Z\), we have for every **fixed** \(P>0\)
\[
 \sum_{d\ {\rm acceptable}}
  \left|\sum_{\substack{q\le Q_0\ {\rm prime},\ q\equiv r\bmod Q\\
                        x<dq+h\le2x}}
        (\Lambda-\Lambda_w)(dq+h)\right|
                  \ll_P Z L_0^{-P},\qquad w=L^{B_0 H_i}.            \tag{4}
\]
To see the order of summation, set \(\nu=-h\), take \(\gamma_u(n)\) to indicate \(n=uq\) in the q support above, and allow a phase depending on the complete a at each fixed u. In each profile, assign primes in band j independently to \(m_j\) colors, one per slot; ignore empty bands. Use Good colorings of [R50 ordinary-labels §3](../../round50/correlation/ordinary-labels.md). Their masses \(V_{j,s}\) are between \(1/(4m_j)\) and \(2/m_j\), and also at most 1 by the full-band mass. Thus
\(\log P_0\le\sum m_j\log(4m_j)\le2\sum m_j^2\le8\ell_0\).
Each a with that profile occurs exactly once on success and succeeds together with Good with probability at least \(1/(2L_0)\), since its success probability is at least \(e^{-k}\) and bad colorings cost \(O(\ell_0^2/z_i)\). There are at most \(2^{1.74\ell_0}\le L_0^{1.21}\) profiles. For **each** profile and coloring, apply exceptional-rows (1) with precision \(P+4\) and a mask zero on incompatible d. It already sums in u. The left side for that coloring equals the sum of the absolute q-errors on successful d after the phases are chosen. Averaging on Good and summing profiles therefore cost only \(O(L_0^{2.21})\) in all. There is no multiplication by \(L_0^{H_i}\). The model value for a given d in (4) is independent of its representation and the coloring.

For every single admissible d, the \(\Lambda_w\) sum at the inner test of (4) equals
\[
       \frac{\mathfrak S(dQ)}{\varphi(Q)}
       \int_{\substack{t\le Q_0\\ x<dt+h\le2x}}\frac{dt}{\log t}
                    +O_P((Z/D)L_0^{-P}).                           \tag{5}
\]
Indeed q is \(\gg Z/D\) when present and all Q primes lie below w. For primes \(p\le w\) not dividing \(2dQ\) omit one reduced q residue, and for the others none. The adjacent Bonferroni truncations at \(100\ell_0+O(1)\) have moduli \(Q f\le Q w^{100\ell_0+3}=\exp(O(\ell_0^3))\) with squarefree f coprime to Q, each occurring at most once per truncation. The sum of the excluded fractions is \(O(\log\ell_0)\), so the factorial tails beat every fixed log power, and the model normalizer is \(O(\ell_0^2)\). The maximal prime Bombieri–Vinogradov theorem at scale \(Z/D=Z^{1-o(1)}\) applies with arbitrarily large **fixed** power saving to the class errors at both endpoints, yielding (5) as in R51 wide §5. Completion of the local product costs relative \(O((1+L_0)/w)\), admissible since \(H_i\to\infty\).

## 4. Simultaneous numerical tolerance

For each \(s\in[Z,2Z]\) telescope (4) and (5) at \(x=s,2s,4s\); the possible outputs are \(\le6Z+2\). Replacing \(dq+h>s\) by \(dq>s\) costs \(O(L_0)\) per row. Proper prime powers cost \(O(\sqrt Z L_0^2)\) in total since \(q\gg Z/D>\sqrt{7Z}\) uniquely determines the factor above that threshold in each product dq. It follows that (4)'s bound holds for the sum over rows of the absolute tail discrepancies
\[
 \sum_{\substack{s/d<q\le Q_0,\ q\equiv r\bmod Q\\ q,\ dq+h\ {\rm prime}}}
                    \log(dq+h)
       -\frac{\mathfrak S(dQ)}{\varphi(Q)}
                   \int_{s/d}^{Q_0}\frac{dt}{\log t} .
\]
Use the **fixed** exponents
\(J=A+\beta+\tau+5,\quad P=2J+b+3\tau+5\).
On a mesh of \(\lceil L_0^J\rceil\) steps, the threshold \((Z/D)L_0^{-J}\) and a union over the two signs and \(O(L_0^{2\tau})\) choices of \(Q,r\) exclude at most
\[
                 O(D L_0^{2J+2\tau-P})=o(|I|/M)
\]
acceptable rows in the entire dyad. The grid extends to all s by monotonicity of both tails and the smooth variation \(O((Z/D)L_0^{-J})\) per step, since \(\mathfrak S(dQ)\ll1+\ell_0\). Subtract endpoints and remove the log by partial summation. Absolute error is \(O((Z/D)L_0^{-J-1})\) versus main term \(\gg(Z/D)L_0^{-2-\beta-\tau}\); thus a common relative tolerance \(L_0^{-A-1}\) applies eventually.

For fixed \(\epsilon\), the union of the analytic exclusions at all N trials is still \(o(|I|/M)\). The uncovered fraction from §2 is at most \(\epsilon+o(1)\) in **each** class, without taking its sum over classes. Taking the upper limit in Z and then letting \(\epsilon\downarrow0\) proves (2). Nowhere was a moving log-power saving claimed in classical prime BV, or after summing the possible exceptional character. This proof does not reach \(\log D\sim c_1\sqrt{L_0}\ell_0\) at any prescribed positive \(c_1\): on that boundary the chosen H's are no longer \(o(\ell_0)\).


**Off-major cross-reference.** The recent [mixed-offmajor §1](../lead/mixed-offmajor.md) applies to these profiles: (3) gives its two counting conditions, and \((\log(2D))^2/(L\ell)=o(H_i)\) gives \(W_*\le10^{-7}\sqrt{H_iL\ell}\) eventually. The optional factor \(10^{16}\) at the end of that note is harmless but unnecessary because the preceding relation is little-o, not big-O. Both the ordinary-row assertion and its separate ingredients are project proof transfers, not independent reproductions of the entire upstream paper.
