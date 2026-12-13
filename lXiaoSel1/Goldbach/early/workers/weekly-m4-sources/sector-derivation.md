# A transfer of the signed sieve to \(b=228899/327000\)

**Author derivation, 3 December 2026.** Assume the fixed-\(N\) distribution, physical sieve, finite-error and certified row estimates used by Guo et al. in arXiv:2612.04463v1, Sections 2.4 and 3.1–3.4, including the all-conductor zero input used there. Then for every even \(N\ge E_7(14000)\),

\[
D_{228899/327000}(N)>\frac{89621}{10^{12}}H_N.
\]

Here \(E_1(t)=10^t\), \(E_{j+1}(t)=10^{E_j(t)}\), \(H_N=C_NN/(\log N)^2\), and \(D_b(N)\) counts distinct prime summands \(p<N\) with \(N-p\) prime or \(N-p=rq\), where \(r,q\) are primes, \(r\le q\), and \(r\le q^b\). In Definition 1.1 the corresponding Li–Liu exponent is \(1+b=555899/327000\). This extension is an inference from the proof and its analytic inputs. The published Theorem 3.12 states \(b=349999/500000\). Independent proof review and Lean verification of this extension are pending.

1. **Signed weight.** Keep the 190 rows with the same eight replacements and the twenty subinterval deductions. The maximum of the 350 one- and two-label weights is 18. The weight of \((24,24)\) is exactly 18, including after the band-15 deductions. The positive-part cost on products with at least three factors, its unit price \(6.633834718896\) and all eight row estimates depend only on the frozen weight. The only new set to price consists of the excluded ordered pairs \(q^b<r\le q\).

2. **Physical support.** Put \(t=\log r/\log(rq)\). The required sector has \(t>b/(1+b)=228899/555899\), exceeding \(0.41175\) by \(30347/2223596000\). If \(\log_N r\le0.41175\), then \(rq<N^{0.41175(1+1/b)}=N^{1-30347/915596000}\). On the stated half-line \(12\log(1+\log N)/\log N<10^{-5}<30347/915596000\), so these products lie in the original low-product truncation. The remaining primes both exceed \(N^{0.41175}\) and \(q<N^{1/(1+b)}<N^{0.59}\), hence the pair lies in the original band 24 and short-prime support. The square and small-complement exceptions have their original budgets.

3. **Price and fixed-residue distribution.** The last independently replayed stage in the authors' table in §3.4 and in the common-price supplement gives \(K=6.633776680679\). The upper tree admits its next modulus group using the already observed modulus prime factors. Its gates and full-prefix and complementary square conditions are independent of the ratio of the two original primes. Its universal medium-slot and one-/two-long-slot estimates cover these data families. In Lemma 3.4 the progression \(n\equiv N\bmod d\) and its exact coprime main term use the same chart. Impose the replacement half-space \(\log r-b\log q>0\) on both terms before separation. Its largest absolute slope is one, also after expanding either original logarithm as a sum of Heath–Brown slot logarithms. Thus the mixed variation bound \(VL^{3m}\) uses the same cutoff count, ranks and minimum support. The one-sided \(L^{-3}\) boundary strip on p. 29 is priced by varying a largest-slope coordinate and applying the same distribution and physical sieve on the enlarged region. Its bound is independent of the intercept. No new region or subdivision enters, so the deep-column fixed-chart threshold \(E_7(14000)\) still suffices. This checks the signed progression step separately from the unsigned angular count.

4. **Angular transfer and finite budget.** On the simplex the replacement wall is \(t=b/(1+b)\). In integer coordinates its coefficients are \(327000,-228899\), both within \(10^6\). Unique factorization excludes equality on this wall. The finite angular estimate allows the same number of affine walls with coefficients bounded by \(10^6\), and its Fubini strip estimate is uniform in the intercept. The new single region therefore uses the same absolute error. Its integral is \(\int_{b/(1+b)}^{1/2}dt/[t(1-t)]=\log(1/b)\). Since the gates, data counts and error allowances above apply at this specific \(b\), the original breakdown in §3.4, pp. 33–34, gives the conservative budget

   \[
   B=\frac{21}{10^6}+\frac{3}{10^7}\frac{739.3281823}{18}
    =\frac{19993281823}{600000000000000}.
   \]

   The coefficient bound here is the printed upper bound after expanding the two roots and charging the twenty segments. The fixed-budget script's actual segment sum can be smaller. The chart and depth bounds depend on the frozen sieve and the number and slopes of cutoffs. The interval hypothesis \(0.7\le b\le0.701\) in the statement of the archived uniform lemma is bypassed by checking those inputs of its proof for this particular rational, following the separate below-\(0.7\) proof in §3.4.

5. **Rational comparison.** Let \(A=37266458018213287132414810713903145151123/15750000000000000000000000000000000000000\), the certificate's prelog after paying \(1/25000\). Pay the printed budget once to obtain \(C=A+1/25000-B-K\log(327000/228899)\). Put \(z=98101/555899\), \(S=2\sum_{j=0}^{23}z^{2j+1}/(2j+1)\), and \(T=2z^{49}/(49(1-z^2))\). The log belongs to \([S,S+T]\). Exact fraction arithmetic at both endpoints yields

   \[
   \frac{89621158551}{10^{18}} < C < \frac{89621158552}{10^{18}} .
   \]

   The signed pointwise inequality of §2.4 now gives the displayed result. The excluded sector is transferred once. Subtracting a separately rounded estimate for a thin extra shell would have required an additional finite-error calculation.

**Source record.** The paper's local PDF has SHA-256 C9F54F7133B10E249AF51BB3C3DC210430CFA78311B907C09453A8C219EE39C8. The authors' sieve-170.zip has SHA-256 E5A6D3B6F9D3E56E62578B1941C9F7883835D75EB446662956205FEA27000F25. Relevant entries are work/below170/weights/advance-eight-left.md and .json, work/below170/weights/fourth-budget.py, work/below170/upper-recut/advance-bad-combined.md, work/below170/threshold-uniform.md and work/zhu-campaign/angular-transfer.md. [Guo et al., §3.4](https://arxiv.org/html/2612.04463v1#S3.SS4)
