# R13c | Which actual primitive-conductor groups can be removed?

**Scope.** A paper calculation at the single residue \(-2\). There are three deletions, with different norms. They do not require GRH or Hughes as estimates on the groups themselves. Applying them inside [the sharply truncated Euler reduction](turan-euler.md) inherits its Hughes v1 input. Applying them to the full coefficients of [Turán window](turan-window.md) on these low groups uses only §5 equation (6) of the Euler note, which here just uses the classical Möbius PNT. Neither application establishes the sign of the remaining sum.

## 1. Families, sizes, and accounting

Use \(N,L=\log N,Y=N+2,S,K,b,V_d,U_f\) of [the Euler note](turan-euler.md). Throughout f is odd squarefree,
\[
 W_f=\frac{S\mu(f)}{\prod_{p\mid f}(p-2)}
      =\frac{C_f\mu(f)}{\varphi(f)},\qquad
 C_f=S\prod_{p\mid f}(p-1)/(p-2).
\]
Choose \(1\le T=o(\sqrt L)\), \(0<\delta<10^{-5}\) fixed and \(\epsilon_0>0\) fixed.

* **A0, absolute after grouping.** For \(f\le F_0=\sqrt N\exp T\), the sum of \(|W_fU_f|\) is \(o(N)\). This is *not* arbitrary log saving and not absolute over individual zeros.
* **A1, absolute after grouping.** Keep f admitting a factorization \(f=uv\) with
  \[
    uv^2\le N^{1-\epsilon_0},\quad
    u^{12}v^7\le N^{4-\epsilon_0},\quad
    u^{20}v^{19}\le N^{10-\epsilon_0}.                             \tag{1}
  \]
  Here \(\sum |W_f U_f|\ll_A NL^{-A}\) for every fixed A. For example exponents \((.05,.47)\) give \(.99,3.89,9.93\) and total .52. The supremum of possible totals as margins vanish is \(11/21\) by the first and third constraints (meet at \(1/21,10/21\)); the second allows that pair.
* **S1, signed only.** For \(f\le N^{3/5-100\delta}\) belonging to the positive Rosser support
  \[
   f=p_1\cdots p_j,\quad p_1>\cdots>p_j,\qquad
   p_1\cdots p_{i-1}p_i^3\le N^{3/5-80\delta}\quad(i\le j\ {\rm odd}),\tag{2}
  \]
  one has \(\left|\sum W_fU_f\right|\ll_A NL^{-A}\). The small-prime part is **not** required to have small total mass. Additional fixed interval tests on the individual large primes are allowed as specified in §4. The estimate is not asserted for arbitrary subcollections of (2).

The union of all three may be removed: first take all of S1, then any remaining A0 and A1 using absolute values. The order, real-part, and height cuts on individual zeros in [Turán window §4](turan-window.md) are applied **after** deletions, since their discarded tails over the remaining conductor set above \(F_0\) are bounded absolutely. On these three families \(A_f-W_f\) for the full old coefficients costs \(o(N)\) by [Euler §5](turan-euler.md), since \(Y/f\ge N^{.39}\) eventually. No truncation near Y is needed for that low-f comparison.

## 2. Inversion and the first absolute estimate

As before,
\[
 U_f=\sum_{d\mid f}\mu(f/d)V_d,\quad V_d=-\varphi(d)E_d+\mathcal R_d,\qquad
 E_d=\sum_{n\equiv-2\bmod d}\Lambda(n)b(n)-K(1)/\varphi(d).
\]
The \(\mathcal R_d\) errors cost \(O_A(NL^{-A})\) even after inversion into all groups with \(f\le Y\), by [Turán window §3](turan-window.md). For a subset \(f\le F\le Y\), the absolute cost of any inherited d discrepancy is at most \(J_F(d)|E_d|\), where
\[
 J_F(d)= C_d\sum_{s\le F/d,\ (s,2d)=1}\frac{\mu^2(s)}{\prod_{p\mid s}(p-2)}
       \ll \log L+\log(2F/d)\qquad(d\le F).
\]
Indeed put \(t=F/d\), take the Euler majorant and combine with \(C_d\). This leaves the factors \((p-1)/(p-2)\) exactly once for odd \(p\le t\), and in addition only at \(p\mid d,\ p>t\). Include all primes through \(\max(t,L)\); larger prime divisors have bounded reciprocal sum. Mertens gives the bound. This avoids an unnecessary \(\log L\) multiplier on the whole expression.

To use prime estimates work at **common** endpoints \(N/L^D\le x\le N\) for D a sufficiently large fixed constant. The excluded initial segment costs \(O(N L^{3-D})\) in any of the absolute or signed d estimates, by \(\sum_{n\le y}\tau(n+2)\ll y\log(2y)\), \(\Lambda(n)\le L\), \(\sum_{d\le Y}1/\varphi(d)\ll L\) and \(|J_F(d)|\ll L\). Here the scalar integral uses \(K(1)=\int b\). Prime powers of exponent at least two cost \(N^{1/2+o(1)}\) by the uniform divisor bound. Transition from the discrepancy in \(\pi(x;d,-2)\) against \(\operatorname{li}(x)/\varphi(d)\) to that in E costs \(O(L)\) by partial summation against \(b(n)\log n\): b is bounded by 1 and has variation at most 2. The same argument works for a signed discrepancy sum with coefficients fixed before integrating. The standard PNT replaces \(\pi(x)\) in a scalar term with arbitrary log savings after summing the reciprocal totients.

Use the [BFI I p.250 and Maynard I Theorem A source ledger](../../round09/literature/integer-short-cap.md), in particular [Maynard p.4](https://arxiv.org/pdf/2006.06572#page=4) at fixed residue \(-2\), with implied constant independent of the varying dyadic excess. For A0 and \(d\le 2\sqrt N\) an ample fixed log exponent in BFI I covers that range even at \(x=N/L^D\), giving after multiplication by \(O(L)\) for the log and \(O(L)\) for \(J_{F_0}\),
\[
                     \ll N L^{-1}(\log L)^{O(1)}.
\]
For \(d\sim Q_j=2^{j+1}\sqrt N,\ j\ge0,\ Q_j\le F_0\), put \(\delta_j=\log(Q_j/\sqrt x)/\log x\). Then \(0<\delta_j\ll_D (1+j+\log L)/L\). Theorem A on this dyad gives an absolute \(\pi\)-discrepancy sum
\(\ll_D NL^{-3}[(1+j)^2+(\log L)^{O(1)}]\). Sum through \(j=O(1+T)\), with the log cost \(O(L)\) and \(J_{F_0}\ll T+\log L\). This costs
\[
 \ll_D N L^{-2}\left((1+T)^4+(1+T)^2(\log L)^{O(1)}\right)=o(N).
\]
Terms such as \(T^3\log L\) are absorbed by \(T^4+T^2(\log L)^2\). This proves A0.

## 3. The larger absolute region

For any \(d\mid f=uv\) in A1, write \(d=(d,u)(d,v)\). Both factors decrease, so their powers satisfy exactly the same margins as (1). Cover such pairs by ordinary dyadic cells with upper ends \(Q_1,Q_2\). At every above common x, the three bounds on \(Q_1Q_2^2,Q_1^{12}Q_2^7,Q_1^{20}Q_2^{19}\) are strictly below \(x^{1-100\epsilon},x^{4-100\epsilon},x^{10-100\epsilon}\) for a sufficiently small fixed \(\epsilon>0\), e.g. \(\epsilon=\min(\epsilon_0,1)/500\). Fixed dyadic factors and \(L^D\) are absorbed. Apply [Maynard I, Theorem 1.1 (1.3)–(1.5), p.3](https://arxiv.org/pdf/2006.06572#page=3), an **absolute** discrepancy summed over the two factors with arbitrary log savings, to each cell at the fixed class \(-2\). Overcounting d is harmless. The \(O(L^2)\) cells, \(J_F\) and log losses are absorbed. This proves A1, without requiring that the split of f be unique.

## 4. Signed positive-support deletion beyond .55, including all small factors

Write \(\mathcal F\) for (2) with its total bound. After inversion the signed E part, up to an overall minus sign, is
\[
 \sum_{h\ {\rm odd\ squarefree}} \frac{1}{\prod_{p\mid h}(p-2)}
      \sum_{\substack{d\ {\rm odd\ squarefree},\ (d,h)=1\\ dh\in\mathcal F}}
                  \mu(d)C_d E_d.                                 \tag{3}
\]
The outer h mass up to Y is \(O(L)\). We prove arbitrary log saving in the inner sum uniformly for fixed h. One must **not** assert that the Rosser inequalities automatically persist after erasing h: an even index may become odd. Use the allocation on **the original dh** instead.

Use the [R5 prime support transfer §§2.1–2.4](../../round05/repository/prime-support-transfer.md) at residue \(-2\), giving the needed signed discrepancy on prime dyads \((x,2x]\), with \(N/L^D\ll x\le N\). The prime variable and support variable are distinct. We detail the extra separation for this application below. The common-endpoint and integral operations in §2 only cost log powers, so one can sum over these dyads with clipped endpoints. Constants may depend on all fixed small parameters, not on h.

**Large primes and checks.** Set \(\tau_0=\delta/10000,\ v=N^{\tau_0}\). Call primes \(>v\) large. If \(i\) in (2) has \(p_i\le v\), its left side is at most \(f p_i^2\le N^{.6-100\delta+2\tau_0}\), so this test is automatic. Thus apart from the total bound on f one need check only \(O_{\tau_0}(1)\) initial positions of the sorted product, regardless of how many small primes f contains. One may add a fixed number of interval tests on individual large prime positions and fix the number of large primes, or require there to be no small part.

**Where decomposition is needed.** As in R5 use the exact threefold Heath–Brown identity at scale x, imposing \(P^-\ge x^{1/(\log\log x)^3}\) on every factor, discarding only proper powers in the original prime weight. Whenever there is a medium axis of scale \(x^{2\delta}\le M\le x^{1/3+\delta}\), it is 1, log or the truncated Möbius function with rough support and hence satisfies the needed SW estimate by [R5 §2.3](../../round05/repository/prime-support-transfer.md). For its complementary divisor-bounded axis use the clipping and endpoint argument of R5 §2.2, valid since the original recombined d coefficient is \(\ll\log L\). If there is no medium axis, R5 §2.4 uses the direct one-long-factor sieve or [Maynard II v1 Prop.5.2](https://arxiv.org/pdf/2006.07088v1#page=7) for two long factors. Both estimates are absolute in the moduli and allow the present coefficients at cost \(O(\log L)\); our moduli are below \(x^{.6}\), and the two-long product of short variables is \(O(x^{8\delta})\). Changes of the sign of the fixed nonzero residue are allowed in those inputs; the divisor majorants use \(\tau(n+2)\) here. Only the medium-axis allocation remains.

**Witness allocation.** For each fixed h and medium M, split by the number of large factors of d; use dyadic intervals for each of them and for the total small-prime part \(d_s\) of d. Specify the order of the large d factors in the merged large list with h. There are \(L^{O_{\delta}(1)}\) possibilities. For each nonempty box choose a single admissible \(f^*=hd^*\). Its complete list, **including the small primes**, belongs to
\(\mathcal D^+(x^{.6-50\delta})\) by (2) and the log-scale margin. Apply [Pascadi v2 Prop. 5.2 and (5.3)](https://arxiv.org/html/2505.00653v2#S5.SS1) to allocate \(f^*=a_1a_2a_3\) with
\[
 a_1\le Mx^{-\delta},\qquad M^2a_2a_3^2\le x^{1-\delta},\qquad
 M^2a_2^5a_3^2\le x^{2-\delta}.
\]
Erase the large factors of h and assign each large position of d to the corresponding group. The resulting large products are bounded by the witness large products times constants depending only on \(\tau_0\), since their dyads are fixed. Let \(S_i\) be the product of all **small** primes of the witness assigned to group i, including any belonging to h. We have \(d_s\le2S_1S_2S_3\).

**No long list of small-prime comparisons is required.** Sort the small primes of \(d_s\) increasingly. Take the two longest prefixes of product at most \(S_1\) and at most \(S_1S_2\). Denote their products by \(c_1,c_1c_2\), and put \(c_3=d_s/(c_1c_2)\). Then
\[
                      c_1\le S_1,\quad c_2\le v S_2,\quad c_3\le2v S_3.
\]
Indeed a prefix not exhausting \(d_s\) is within a factor v of its bound because the next prime breaks the bound. These cuts are nested even if a group is empty. The resulting total group variables \(q_i\), each large product times \(c_i\), have dyadic upper bounds \(\ll_{\tau_0} va_i\) after further dyadic subdivision. For \(\varepsilon=\delta/100\), the spare powers dominate the fixed dyadic constants and \(v^7\), so [Pascadi v2 Prop.4.4, (4.15)](https://arxiv.org/html/2505.00653v2#S4) applies to their sizes.

**Separation, not just existence.** Split by which \(c_i=1\). Each group variable determines its own small part and its own ordered list of large primes. Require within-group squarefreeness, oddness, coprimality to h, ordering and dyadic conditions locally. The conditions comparing different groups are:

1. the prescribed strict merged order of the large factors, their initial Rosser products and the total size test;
2. the original dyad on \(d_s=c_1c_2c_3\), and \(P^+(c_i)<P^-(c_j)\) for each nonempty pair \(i<j\);
3. \(c_1\le S_1,\ c_1c_2\le S_1S_2\); if a later group is nonempty, each such prefix times the least prime of the next nonempty group must exceed its bound.

These are boundedly many product comparisons of integer functions of separate group variables. Together they specify exactly the unique original d allocation, including every small factor. The finite log-grid Fourier argument of [R5 §2.1](../../round05/repository/prime-support-transfer.md) separates them with total \(L^{O_\delta(1)}\) cost: replace each endpoint by a half-integer, take a sufficiently fine inverse-power grid preserving the gaps between the bounded-power integer products, and expand interval indicators in the resulting cyclic group. Each local coefficient is bounded by \(O(\log L)\), since \(\mu(d)C_d\) itself factors as S times three local products under these checks. Before recombination, overlap of different group variables is allowed by Prop.4.4; there is no divisibility condition between them in that proposition. This is why a fresh split for each M is legitimate and why no factor \(\tau(d_s)\) is paid.

Thus every fixed-h inner discrepancy has arbitrary log saving, and (3) proves S1. There is no implied absolute estimate over individual d or f in this part.

## 5. A check against the continuous .55 test

As an explicit open set inside S1, choose six distinct prime factors in sufficiently small fixed exponent neighborhoods of
\[
                   (.195,.194,.068,.067,.024,.023).
\]
Their total is .571 and their three checked powers are .585, .593, .596. Thus (2) holds with room for all the indicated \(\delta\). The same medium-axis argument, even without the small-factor partition, estimates the ordinary one-prime discrepancy on the product of these six selected primes. That is a mixed arithmetic test, **not** an identification of the conductor sum with a continuous integral.

This selection also distinguishes the specific [cycle-cap .55 witness](../red/cycle-cap.md) in the continuous model. In the signed cycle projection, two or more unselected elementary atoms cancel by transposition. For six selected cycles of mass near .571 the \(N_{\rm atoms}=3,6\) constructions have no contribution: there must still be at least one unselected atom. For the twelve-atom component the lone remaining atom can have mass near .429, strictly below .45. The eleven selected atoms can be assigned to six cycles with all elementary masses strictly between \(\sigma\) and .45 on a set of positive simplex volume (e.g. divide the largest selected group into six atoms, the other five stay single). All lone-complement contributions have the same nonzero sign, as there are seven cycles. So the selected projection of that particular signed mixture is nonzero. Coupling to the prime atom on the other axis exposes it. This **does not** rule out a different continuous witness at .60, constrain the true signed complement, or yield a lower bound for twins.
