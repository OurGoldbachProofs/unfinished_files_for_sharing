# Working source-dependent author self-check

## Decision card

| Item | Decision |
|---|---|
| Logical transfer from the two quoted statements | **YES, at theorem-statement level.** |
| Fixed parameter | \(b=747/1000\), fixed once, with \(1/2<b<1\). |
| Normalized conclusion | \(\displaystyle \liminf_{\substack{N\to\infty\\N\ {\rm even}}}\frac{D_b(N)}{H_N}\ge 1.9728-\frac{8452171}{1250000}\log\frac{1000}{747}\). |
| Rigorous arithmetic margin | The right side is \(>\frac{5017193}{12500000000}=0.00040137544>\frac1{2500}=0.0004\). |
| Eventual consequence | For all sufficiently large even \(N\), \(D_b(N)/H_N>1/2500\), after allowing for the possible one-count convention discrepancy. |
| Goldbach-form consequence | \(G(1747/1000)\): \(N=p+rq\), with \(p,q\) prime, \(r=1\) or prime, and \(r^{1000}\le q^{747}\). |
| Explicit numerical threshold in \(N\) | **Not available** from the supplied “sufficiently large” and limsup statements. |
| Independent authentication of the imported estimates | **Not established here.** |
| Lean-only status | The cited formal theorem has separate lower and upper eventual-\(\varepsilon\) hypotheses; it does **not** prove the analytic upper bound. |
| Prior description by the source authors of this external-lower substitution | **UNKNOWN from the supplied material; no novelty claim.** |
| Public-record status | Working self-check only; no public record or research-completion claim. |

The source labels used are exactly those supplied:

- **[A]** Runbo Li, *Math. Reports* 28(78) (2026), 39–61, DOI `10.59277/mrar.2026.28.78.1.2.39`, arXiv:2405.05727v4, Theorem 1.1, equations (1) and (3), Lemmas 2.1–2.2.
- **[B]** Chan’s frozen 6 November manuscript, tree `a988cba584d803ae2856a0de50efb582f4f3dd6a`, `introduction.tex` identifiers `current-d12`, `current-db`, `current-bb`, and `argument.tex` identifiers `current-bad-bound`, `current-exact-subtraction`.
- **[B-formal]** commit `c7a97befdd62d24e2db8ffe2d15bca4a609f5c3d`, `ImbalancedChen/CurrentMainTheorem.lean`, theorem `current_theorem_1_1_of_manuscript_bounds`.

No source page, URL, repository, or software output was independently inspected.

---

## Short proof at the quoted-theorem level

### 1. Normalization and positivity

From [A, eq. (3)],
\[
C(N)=
\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2},
\]
with no factor \(2\). Put
\[
C_0=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)>0.
\]
The positivity follows from convergence of
\(\sum_{p>2}(p-1)^{-2}\). Every finite factor \((p-1)/(p-2)\) is \(>1\), so \(C(N)\ge C_0\). Hence, using the common normalization in [B],
\[
H_N=C(N)\frac{N}{\log^2N}>0,\qquad H_N\to\infty.
\]
Thus an \(O(1)\) discrepancy in a count is \(o(H_N)\).

### 2. The possible one-count discrepancy

Write \(D_{12}^{A}\) for [A, eq. (1)] and \(D_{12}^{B}\) for [B, `current-d12`]. The supplied definitions say that [B] excludes \(N-p\le1\) and counts distinct first primes.

Even if [A] admits the convention \(\Omega(1)=0\), the only eventual discrepancy is the possible prime \(p=N-1\), for which \(N-p=1\). The endpoint \(p=N\) is irrelevant for sufficiently large even \(N\), since such an \(N\) is not prime. Therefore
\[
D_{12}^{B}(N)\ge D_{12}^{A}(N)-1.
\]
If [A] also excludes \(1\), the discrepancy is zero.

By [A, Theorem 1.1], for all sufficiently large even \(N\),
\[
\frac{D_{12}^{A}(N)}{H_N}\ge1.9728.
\]
By [B, `current-bad-bound`], for fixed \(1/2<b<1\),
\[
\limsup_{\substack{N\to\infty\\N\ {\rm even}}}
\frac{B_b(N)}{H_N}
\le
K\log\frac1b,
\qquad
K=\frac{8452171}{1250000}.
\]
Consequently, for every \(\varepsilon>0\), eventually
\[
\frac{B_b(N)}{H_N}
<
K\log\frac1b+\varepsilon.
\]
The strict inequality is the correct use of a limsup bound.

Using [B, `current-exact-subtraction`],
\[
D_b(N)=D_{12}^{B}(N)-B_b(N),
\]
we obtain eventually
\[
\frac{D_b(N)}{H_N}
>
1.9728-K\log\frac1b-\varepsilon-\frac1{H_N}.
\]
Therefore
\[
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\frac{D_b(N)}{H_N}
\ge
1.9728-K\log\frac1b.
\]

### 3. Rational bound for the logarithm

Take \(b=747/1000\), so \(1/b=1000/747\). Set
\[
z=\frac{1000-747}{1000+747}=\frac{253}{1747}.
\]
Then
\[
\log\frac{1000}{747}
=
\log\frac{1+z}{1-z}
=
2\sum_{j=0}^{\infty}\frac{z^{2j+1}}{2j+1}.
\]
This is convergent because \(0<z<1\).

All decimals below are exact rational bounds. First,
\[
\frac{253}{1747}<\frac{14482}{100000}=0.14482,
\]
because \(253\cdot100000<14482\cdot1747\). Hence
\[
z^2<0.020973.
\]
Successive rational multiplications give
\[
\frac{z^3}{3}<0.001012437,\qquad
\frac{z^5}{5}<0.000012741,\qquad
\frac{z^7}{7}<0.000000191,
\]
and
\[
z^9<2.805\cdot10^{-8},\qquad 1-z^2>0.979.
\]
After the \(z^7/7\) term, the remainder satisfies
\[
\begin{aligned}
R
&=2\sum_{j=4}^{\infty}\frac{z^{2j+1}}{2j+1}\\
&\le \frac{2z^9}{9(1-z^2)}
<\frac{2(2.805\cdot10^{-8})}{9(0.979)}
<7\cdot10^{-9}.
\end{aligned}
\]
Thus
\[
\begin{aligned}
\log\frac{1000}{747}
&<
2\bigl(
0.14482+0.001012437+0.000012741\\
&\hspace{37mm}+0.000000191+0.000000007
\bigr)\\
&=0.291690752
<\frac{2917}{10000}.
\end{aligned}
\]

Now \(1.9728=1233/625\), so
\[
\begin{aligned}
1.9728-K\log\frac{1000}{747}
&>
\frac{1233}{625}
-\frac{8452171}{1250000}\frac{2917}{10000}\\
&=
\frac{24660000000-24654982807}{12500000000}\\
&=\frac{5017193}{12500000000}\\
&=0.00040137544
>\frac1{2500}.
\end{aligned}
\]
Therefore
\[
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\frac{D_{747/1000}(N)}{H_N}
>\frac1{2500}.
\]

For an explicit eventual use of the strict gap, take \(\varepsilon=10^{-6}\) and then wait until \(1/H_N<10^{-7}\). The preceding estimate gives
\[
\frac{D_b(N)}{H_N}
>
0.00040137544-10^{-6}-10^{-7}
=0.00040027544>0.0004.
\]
No numerical value of the eventual \(N\)-threshold follows from the supplied statements.

### 4. Extraction of the Goldbach-form representation

Eventually \(D_b(N)>0\). Choose a distinct counted prime \(p\).

- If \(N-p\) is prime, set \(q=N-p\) and \(r=1\). This is the “prime on the good side” included by [B, `current-db`].
- Otherwise \(N-p=rq\) with primes \(q\le r\). The bad count [B, `current-bb`] consists of
  \[
  q^b<r\le q.
  \]
  Since the counted semiprime is not bad, it has
  \[
  r\le q^b.
  \]
  The bad inequality is strict, so equality \(r=q^b\) remains on the good side, exactly matching the desired inclusive inequality. Prime squares are on the bad side because \(b<1\), so \(q^b<q=r\), as required by the supplied convention.

For \(b=747/1000\),
\[
r\le q^{747/1000}
\quad\Longleftrightarrow\quad
r^{1000}\le q^{747}.
\]
Thus the theorem-level conclusion is precisely
\[
G\!\left(\frac{1747}{1000}\right).
\]
The count is in distinct first primes \(p\), not ordered representations; positivity supplies at least one \(p\), which is all that is needed.

---

## Cheapest-failure index ledger

| ID | \(N\)-dependent input | Uniform statement that must be checked | Convention/failure impact |
|---|---|---|---|
| A0 | Domain: sufficiently large even \(N\) | [A, Thm. 1.1] must quantify over **every** sufficiently large even \(N\), not merely almost all \(N\). | An exceptional-set theorem would not give uniform eventual Goldbach. |
| A1 | \(D_{12}^{A}(N)\): primes \(p\le N\), with \(N-p\) having at most two prime factors counted with multiplicity | Check [A, eq. (1)] is a count of first primes, not a weighted or ordered-representation count. | The supplied endpoint/“\(1\)” mismatch is at most one and is \(o(H_N)\). A representation-multiplicity change is not safely \(o(H_N)\). |
| A2 | \(C(N)\), especially the factors indexed by \(p\mid N\) | Check [A, eq. (3)] is exactly the \(C(N)\) used in [B]’s \(H_N\), with no factor \(2\). | A factor-\(2\) or different singular-series normalization changes main terms and is fatal without recalibration. |
| A3 | \(H_N=C(N)N/\log^2N\) | Check common \(C(N)\), common natural logarithm, and positivity. | Different log bases or normalizations are not \(o(H_N)\). |
| A4 | \(D_{12}^{A}(N)\ge1.9728H_N\) eventually | Citation level: check [A, Thm. 1.1, arXiv v4]. Audit level: check the full \(N\)-uniform proof, including Lemmas 2.1–2.2 as actually applied. | Using v1’s \(1.733\) instead of v4’s \(1.9728\) destroys the positive margin. |
| A5 | Moving residue and sieve weights underlying A4 | For an audit, verify the shifted residue \(N\), the shape-specific exponent functions, and admissibility of every well-factorable vector actually used. Lemmas 2.1–2.2 being average statements does not itself say every weight is admissible. | Failure of the required uniform-in-\(N\) hypotheses would invalidate the lower theorem, regardless of the arithmetic subtraction. |
| B0 | Fixed \(1/2<b<1\) and even-\(N\) limsup | Check \(b\) is fixed before the \(N\)-limit and that [B, `current-bad-bound`] is over all even \(N\). | An \(N\)-dependent \(b\), an “almost all” bound, or a restricted subsequence would not yield uniform eventual positivity. |
| B1 | \(D_{12}^{B}(N)\) | Check `current-d12`: exclusion of \(N-p\le1\), distinct first-prime counting, and inclusion of primes and prime squares. | The \(1\)-exclusion is an \(O(1)\) correction. Omitting primes or squares is not known here to be \(o(H_N)\). |
| B2 | \(B_b(N)\): primes \(q,r\), \(q^b<r\le q\), and prime \(p=N-rq\) | Check `current-bb` counts the same distinct \(p\)'s as `current-d12`, includes \(r=q\), and uses the strict lower inequality. | Ordered-factor counting or omission of squares can change a main term and requires a new estimate. |
| B3 | \(\limsup B_b/H_N\le K\log(1/b)\) | The exact target is [B, `argument.tex`, `current-bad-bound`]. For proof audit, trace its derivation to the precise moving-residue distribution theorem it invokes, with constants uniform in \(N\) and fixed \(b\). | The supplied introduction’s discussion of Maynard’s fixed residues and Lichtman’s moving-residue level identifies an issue to check, not a proof that the required bridge holds. |
| B4 | `current-exact-subtraction` | Check that bad and good semiprimes partition the semiprime part of `current-d12`, uniquely after ordering \(q\le r\), while residual primes remain good. | If subtraction is only inequality rather than exact, the present transfer must be modified. Representation multiplicity is not an \(O(1)\) issue. |
| B5 | \(D_b(N)\) and its good-side definition | Check `current-db` includes residual primes and treats equality \(r=q^b\) as good. | This is needed for \(r=1\) and for the inclusive exponent inequality. |
| B6 | Formal theorem at [B-formal] | Check what is theorem versus hypothesis. The supplied description says `current_theorem_1_1_of_manuscript_bounds` takes separate explicit lower and upper eventual-\(\varepsilon\) hypotheses. | The formal theorem packages the transfer; it does not establish either imported analytic estimate. A finite certificate is irrelevant. |

### Convention classification

The only convention correction supported by the supplied material as \(o(H_N)\) is the possible one-count difference caused by \(N-p=1\) or an endpoint. It is harmless because \(H_N\to\infty\).

The following are **not** safely disposable as \(o(H_N)\):

- a factor \(2\) in \(C(N)\) or \(H_N\);
- a different logarithm normalization;
- counting ordered \((r,q)\) representations instead of distinct first primes;
- omitting residual primes from the good count;
- omitting prime squares from the bad count;
- changing an all-even limsup to an exceptional-set or average statement;
- using Li’s v1 constant \(1.733\);
- allowing \(b\) to vary with \(N\).

The headline
\[
c=\frac{49044063}{25000000}
\]
was not used as a restriction on \(b\), and the weaker already-combined \(D_b\) theorem or the manuscript’s own corollary \(G(1.74816865)\) was not substituted for `current-bad-bound`.

---

## Surviving analytic dependencies

The positive result still depends on all of the following imported claims:

1. **Li’s v4 lower bound.**  
   [A, Theorem 1.1] must genuinely provide
   \[
   D_{12}(N)\ge1.9728H_N
   \]
   for every sufficiently large even \(N\). A citation to the published theorem is different from auditing its moving-residue proof.

2. **Li’s uniform supporting estimates.**  
   An independent audit would have to verify Lemmas 2.1–2.2 and every distribution input used in their application: uniform treatment of the shifted residue \(N\), the actual exponent functions, and admissibility of the actual well-factorable vectors. The supplied summary does not provide those estimates.

3. **Chan’s bad-side upper bound.**  
   [B, `current-bad-bound`] must hold for fixed \(b=747/1000\), over all even \(N\), with exactly
   \[
   K=\frac{8452171}{1250000}
   \]
   and the stated \(H_N\).

4. **The moving-residue input behind Chan’s upper bound.**  
   The introduction’s remarks about Maynard’s dependence on fixed residues and Lichtman’s moving-residue level identify the precise kind of uniformity that must be traced through `argument.tex`. No underlying estimate or theorem statement is supplied here.

5. **The source count identities.**  
   The definitions `current-d12`, `current-db`, `current-bb` and `current-exact-subtraction` must have the partition and endpoint properties summarized above.

6. **The shared normalization.**  
   [A, eq. (3)] and [B]’s \(H_N\) must use the same no-factor-\(2\) singular series.

The Lean theorem at [B-formal] does not remove dependencies 3–4: its upper eventual-\(\varepsilon\) estimate is itself an explicit hypothesis. Nor does the positive logarithm margin authenticate any of these analytic claims.

---

## Adversarial self-check

- **Wrong Li version?** No. Only v4’s \(1.9728\) is used; v1’s \(1.733\) is not.
- **Factor-two mistake?** No. The supplied [A, eq. (3)] has no factor \(2\), and the transfer assumes [B] uses that same \(C(N)\).
- **Is the log bound rounded optimistically?** No. It comes from a convergent positive series with the explicit remainder
  \[
  R\le\frac{2z^9}{9(1-z^2)}<7\cdot10^{-9},
  \]
  followed by exact rational arithmetic.
- **Was a limsup treated as an exact eventual bound?** No. The proof uses
  \(B_b/H_N<K\log(1/b)+\varepsilon\) eventually and therefore obtains a strict epsilon loss.
- **Was the one-count discrepancy silently ignored?** No. It appears as \(-1/H_N\), which tends to zero and is included in the eventual \(0.0004\) choice.
- **Is \(H_N\) possibly zero or negative?** No. The product formula gives \(C(N)>0\), and \(N/\log^2N>0\) eventually.
- **Do squares or residual primes fall through the partition?** No. Squares satisfy \(q^b<q=r\) and are bad; residual primes are good and are represented with \(r=1\).
- **Does equality at the exponent boundary go the wrong way?** No. The bad condition is strict, so \(r=q^b\) is good, matching \(r^{1000}\le q^{747}\).
- **Does distinct-\(p\) counting invalidate the representation conclusion?** No. It prevents representation-multiplicity claims, but one positive distinct \(p\) is sufficient.
- **Is \(G(1)\) being claimed?** No. The exact exponent is \(a=1747/1000\), since \(a-1=747/1000\).
- **Does the Lean theorem prove the preprint’s analytic upper bound?** No, according to the supplied description it assumes separate lower and upper eventual-\(\varepsilon\) hypotheses.
- **Does the source already describe substituting Li’s external lower bound?** Unknown. The supplied material mentions separate lower/upper formal hypotheses and the manuscript’s own corollary, but gives no passage describing this particular Li-v4 substitution. No novelty is claimed.
- **Does the arithmetic margin independently verify either moving-residue argument?** No. It verifies only the final constant subtraction.

**Proof-fidelity boundary:** this self-check verifies the logical transfer, normalization arithmetic, series remainder, endpoint handling, and representation extraction from the supplied summaries. It does not verify the truth or proof of [A, Theorem 1.1], [B, `current-bad-bound`], their underlying distribution theorems, the repository formalization, or any source pages not supplied.
