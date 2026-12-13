## Nonauthor verdict

The conditional count transfer is valid, but the author return is **not a clean verbatim pass**.

The uncorrected extraction says:

> “Otherwise \(N-p=rq\) with primes \(q\le r\).”

The error is repeated in ledger B4:

> “uniquely after ordering \(q\le r\)”

The correct convention throughout is \(r\le q\). Thus this is not merely a single local typo: it also infects the partition-uniqueness audit. Literally, combining \(q\le r\) with the bad condition \(q^b<r\le q\) forces \(q=r\), so the author’s inference “not bad implies \(r\le q^b\)” is unjustified under those labels. Relabelling the two factors fixes the argument because \(rq\) is symmetric. It does not affect the numerical or limit transfer.

## Decision card

**Verdict: conditional pass after the factor-order correction; no unconditional source authentication.**

Assuming Li’s v4 lower bound and Chan’s pinned-manuscript upper bound exactly as summarized, with common no-factor-two \(H_N\), fixed \(b=747/1000\), and all-even-\(N\) quantifiers, the normalized subtraction is valid. The possible \(N-p=1\) convention difference costs at most one count and is \(o(H_N)\).

The series estimate gives
\[
1.9728-K\log(1000/747)>
\frac{5017193}{12500000000}>\frac1{2500}.
\]
A strict limsup epsilon and then a sufficiently large \(H_N\) give eventual positivity. Correctly ordering semiprime factors as \(r\le q\), the strict bad interval is \(q^b<r\le q\); hence equality \(r=q^b\) is good, squares are bad, and residual primes give \(r=1\). This yields conditional \(G(1747/1000)\).

The author card does not expressly claim unconditional \(G\), but its “Goldbach-form consequence” row is safer if explicitly marked conditional on both source statements. The Lean theorem still assumes separate lower and upper estimates. Astra’s reported introduction assertion that the \(K\)-construction does not use the lower double-sieve tables or Chen count reduces, but does not eliminate, the cyclic-dependence audit. External novelty and authentication remain unknown.

## Minimal corrected conditional theorem

Assume the supplied versions of the following:

1. [A] For every sufficiently large even \(N\),
   \[
   D_{12}^{A}(N)\ge \frac{1233}{625}H_N.
   \]
2. [B] For the fixed value \(b=747/1000\),
   \[
   \limsup_{\substack{N\to\infty\\N\ \mathrm{even}}}
   \frac{B_b(N)}{H_N}
   \le
   \frac{8452171}{1250000}\log\frac{1000}{747},
   \]
   and \(D_b=D_{12}^{B}-B_b\), with the supplied prime, square, endpoint, and distinct-\(p\) conventions.
3. Both sources use the same natural logarithm and no-factor-two
   \[
   H_N=C(N)N/\log^2N.
   \]

Then
\[
\liminf_{\substack{N\to\infty\\N\ \mathrm{even}}}
\frac{D_{747/1000}(N)}{H_N}
\ge
\frac{1233}{625}
-\frac{8452171}{1250000}\log\frac{1000}{747}
>\frac1{2500},
\]
and consequently every sufficiently large even \(N\) has
\[
N=p+rq,
\]
where \(p,q\) are prime, \(r=1\) or prime, and
\[
r^{1000}\le q^{747}.
\]

Indeed, the infinite product in \(C(N)\) is positive because
\(\sum_{p>2}(p-1)^{-2}\) converges, and every finite divisor factor is positive. Hence \(H_N\to\infty\). The only supported endpoint discrepancy is the possible count of \(p=N-1\), so
\[
D_{12}^{B}(N)\ge D_{12}^{A}(N)-1.
\]

For the logarithm, put \(z=253/1747\). Then
\[
\log\frac{1000}{747}
=2\sum_{j=0}^{\infty}\frac{z^{2j+1}}{2j+1},
\]
with tail after \(z^7/7\) at most
\[
\frac{2z^9}{9(1-z^2)}.
\]
The displayed rational bounds give
\[
2\sum_{j=0}^{3}\frac{z^{2j+1}}{2j+1}
+\frac{2z^9}{9(1-z^2)}
<\frac{2917}{10000}.
\]
The supplied exact-Fraction result agrees with this arithmetic; it says nothing about either analytic source. Therefore
\[
\frac{1233}{625}
-\frac{8452171}{1250000}\log\frac{1000}{747}
>
\frac{5017193}{12500000000}
>\frac1{2500}.
\]

Fix \(\varepsilon=10^{-6}\) before choosing the \(N\)-threshold. The limsup bound gives, eventually,
\[
B_b(N)/H_N<K\log(1/b)+10^{-6}.
\]
After also requiring \(1/H_N<10^{-7}\) and taking the maximum with [A]’s threshold,
\[
D_b(N)/H_N>
\frac{5017193}{12500000000}-10^{-6}-10^{-7}
>\frac1{2500}.
\]
No explicit numerical threshold follows from the supplied qualitative statements.

Finally, if the counted residual is prime, take \(r=1\). Otherwise write its unique ordered prime factorization as \(rq\) with \(r\le q\). If it is not bad, strictness of \(q^b<r\) gives \(r\le q^b\), including equality. Prime squares have \(r=q\) and are bad because \(q^b<q\). Raising the good inequality to the thousandth power gives the claimed representation.

## Exact residual authentication obligations

1. **Li citation and version:** verify Math. Reports 28(78) (2026), DOI `10.59277/mrar.2026.28.78.1.2.39`, arXiv `2405.05727v4`, Theorem 1.1, equations (1), (3), and the exact constant \(1.9728\), not v1’s \(1.733\).

2. **Li analytic proof:** independently verify the all-even eventual quantifier and trace Lemmas 2.1–2.2 through the shifted residue \(N\), actual exponent functions, and admissibility of every well-factorable vector used. Their average formulation alone does not establish that last point.

3. **Chan upper bound:** verify pinned tree `a988cba584d803ae2856a0de50efb582f4f3dd6a`, `argument.tex` `current-bad-bound`, fixed \(b\), all-even limsup, exact \(K\), natural logarithm, and common \(H_N\). Trace its moving-residue input and constants.

4. **Cyclic dependence:** Astra reports that `introduction.tex` lines 215–224 says the upper \(K\)-construction does not use the lower double-sieve tables or Chen count. That is a source assertion; an independent audit must confirm the full dependency chain does not invoke the lower count being substituted.

5. **Definitions and partition:** verify `current-d12`, `current-db`, `current-bb`, and `current-exact-subtraction`, including \(N-p\le1\) exclusion, distinct \(p\), residual primes, squares, strict boundary, and ordering \(r\le q\).

6. **Formalization:** commit `c7a97befdd62d24e2db8ffe2d15bca4a609f5c3d`, theorem `current_theorem_1_1_of_manuscript_bounds`, still requires separate lower and upper eventual-\(\varepsilon\) hypotheses. It packages the transfer but proves neither analytic estimate.

## Mandatory self-check

- The factor-order error occurs twice; the corrected extraction is logically sound.
- The one-count correction is harmless; factor two, log-base, ordered-representation, prime/square, or exceptional-set changes are not automatically \(o(H_N)\).
- The limsup epsilon is chosen first; all thresholds are then intersected. Strict inequality is preserved.
- Equality at \(r=q^b\) is good; squares are bad; primes give \(r=1\).
- The headline \(c\) and Chan’s own corollary are not used.
- No stronger unconditional theorem, novelty claim, public record, or research completion is established here.
