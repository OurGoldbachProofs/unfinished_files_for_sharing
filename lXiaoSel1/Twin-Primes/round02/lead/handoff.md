# R2 lead handoff: an audited sufficient bound, not a twin-prime proof

For the tested integers \(X<m\le2X\), \(A(m)=1_{\mathbb P}(m+2)\), \(N(S)=\sum_{m\in S}A(m)\), \(L=\log X\), \(M_0=X/L\), \(\mathfrak S=2\prod_{\ell>2,\ \ell\ {\rm prime}}(1-(\ell-1)^{-2})\), \(t=\mathfrak S/L,\ H=tM_0\). Write \(E_j(a)=\{m:P^-(m)>X^a,\ \Omega(m)=j\}\), \(R_a=\bigcup_j E_j(a)\). \(T=N(R_a)\), \(B=N(E_1(a))\). Count factors with multiplicity. Strict margins below are for sufficiently large X; an open condition would suffice on an unbounded sequence. Distinguish independent paper review from formal checking. No Lean has been run.

## 1. Baseline that does not depend on any unverified enhanced exponent

See [independent integration and cross-review](two-shell-audit.md), [arithmetic](two-shell-independent.py), [outward bounds](two-shell-independent.json), [signed lower sieve](../sieve/r2-bfi.md), [product upper sieve](../../round01/repository/two-shell.md), [shrinking endpoint](../root/balanced-endpoint.md).

| a | lower \(T/H\) | upper \(N(\cup_{j\ge4}E_j)/H\) | upper \(|E_2\cup E_3|/M_0\) | **unproved** sufficient \(p_{23}/t\) upper | consequent lower \(B/H\) |
|---|---:|---:|---:|---:|---:|
| .156 | 3.428 | .455751 | 2.485162 | 1.19 | .01490 |
| .175 | 2.8618 | .2139 | 2.155 | 1.22 | .0188 |

The total uses a signed lower sieve at .5714, not absolute-value BV above 1/2. The upper on the tail uses only ordinary product BV. At .175, \(6a>1\), so the tail is exactly four or five factors. No prefix of the two- and three-factor region has been subtracted twice. In particular
\[
 B> 2.6479H-N(E_2(.175)\cup E_3(.175)).
\]
The last mass is **not** controlled with the required constant. The rate condition is just one way to try to control it. The balanced semiprime endpoint can be confined to an \(O(\delta H)+o_\delta(H)\) loss for a shrinking exponent width \(\delta\), not for a fixed interior range.

## 2. The actual signed test and its units

Let \(b=1_{E_2(.175)\cup E_3(.175)},\ M=\sum b\), \(U=V=X^{1/5}\). The [correlation note](../correlation/vaughan-reduction.md) removes both short-divisor pieces:
\[
 \sum b(m)\Lambda(m+2)=\mathfrak S M+\mathcal T(b)+O_A(X/L^A),\qquad
 \mathcal T(b)=\sum_{d>U,e>V}\mu(d)\Big(\sum_{\ell\mid e,\ \ell>V}\Lambda(\ell)\Big)b(de-2).
\]
Reviewed the identity and signs, coprime principal correction, moving endpoints, and the Euler factors in this reduction: the first short-divisor term contributes \(\mathfrak S M\); the second is negligible, including the case \(p\mid d\) in \(1/\varphi(dp^j)\). Here both Type I modulus ranges are \(<X^{.5-\epsilon}\). The local model \(\Lambda_w=1_{P^->w}\prod_{p\le w}(1-1/p)^{-1}\), \(w=\exp(L^{1/3})\), has the same main term by inclusion-exclusion and product BV. Consequently **either expression** \(\mathcal T(b)\) or \(\sum b(m)(\Lambda-\Lambda_w)(m+2)\) being at most
\[
 .49\,\mathfrak S M_0
\]
would suffice: \(2.6479-2.155-.49=.0029\). This is one combined, one-sided condition, not a demand for an asymptotic on every factor box. It remains open. Converting the weighted sum to \(L N(\operatorname{supp} b)\) costs \(O(H+\sqrt X L^2)=o(M_0)\), since total rough hits are \(O(H)\) by the ordinary upper sieve. An \(o(X)\) error is not enough.

## 3. Alternative fixed phase

At **different** \(a=.24\), the single cubic phase projects onto \(\Omega=1,4\). By [two independent elementary integrations](../correlation/omega-mod-three.md), \(H_4<.000456H\), whereas ordinary BV gives \(T>.320H\). The unproved frequency
\[
 \#\{m\in R_a:m+2\ {\rm prime},\ \Omega(m)\equiv1\bmod3\}\ge .0015T
\]
would give \(B>.000024H\). The denominator is the **rough hits**, not all shifted primes. A sufficient one-sided weighted version is the last comparison in the linked note, at .48 with BV or .88 with signed BFI, in units of \(\mathfrak S M_0\), with any unbudgeted error \(o(M_0)\). The phase includes prime m itself: a small threshold does not imply an easy parity estimate. The cited Hughes estimates have excessive error or the wrong roughness/factor support. Nothing here establishes this frequency.

## 4. Failures and separate checks

* [Ratliff source and counterexample](ratliff-independent-review.md), [repository audit](../repository/ratliff-audit.md): in the specified v2.8 file, the bare centering \(q/\varphi(q)\) fails for the displayed arbitrary divisor-bounded Type II coefficients, even for three odd classes, by a mod-3 obstruction. The genuine prime-quotient hypothesis has a different center; the counterexample does not refute it. Do not import the proposed sub-1/3 asymptotic. The distinct [v4 rough Chen preprint](https://zenodo.org/records/24441524) concerns a union of primes and semiprimes; its claim is neither an isolated prime lower bound nor an input used here.
* [Independent leading-bit review](../literature/leading-bit-review.md) supports size leakage for **all-test** negligible advantage on complete uniform dyadic shells with fixed-X cutoffs. No conclusion against the fixed +2 tester follows. R1 remains a conditional bridge; exact substitution of the unknown counts into the gap merely restates positivity.
* The enhanced product upper sieves in [two-factor](../literature/pascadi-two-factor.md), [Rosser support](../repository/pascadi-upper.md), and [stratification](../sieve/r2-175.md) are distinct paper proposals. The latter targets 1.24 instead of 1.22. They are *not required* for the certified baseline and await separate nonauthor review before use. The [Möbius tail](../red/mobius-tail.md) is a separate centered decomposition; in particular its factorable-subset claims do not grant arbitrary sign removal or payment of the entire tail.

## 5. R3 working instructions

The next test is not another optimization of the upper-sieve constant. Use \(q=P^-(m)\) a **prime**, \(m=qh\), \(h\) prime or semiprime with \(P^-(h)\ge q\), retaining \(X<qh\le2X\). Seek a one-sided aggregate for genuine prime values \(qh+2\), with local biases modeled before any variance reduction. Prioritize the structured residual above and a paired-cofactor upper moment, not an arbitrary-coefficient theorem. Lead coordinates the ledger and derives the shared-prime second-moment test. Repository and literature check true-prime-cofactor and averaged-slope inputs. Sieve checks relaxed q support and the diagonal/off-diagonal budget. Correlation tests actual signed Type II and mod-3. Red tests what local congruence data can and cannot force. Evidence is to be recorded in round03 by lane. No post, no formalization and no claim of proof.
