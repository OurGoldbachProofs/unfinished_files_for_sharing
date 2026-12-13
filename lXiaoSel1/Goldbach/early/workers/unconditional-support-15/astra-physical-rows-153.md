# Changing the 190 amplitudes in the fixed physical sieve

**Author result, B153.** Use the fixed-\(N\) physical sieve estimates, distribution estimates and tables of Guo–Li–Luo–Shen–Yan, §§2.4 and 3.1–3.4, with their stated analytic inputs. Keep \(b_0=349999/500000\), their roughness exponent \(\alpha=100/1149\), their 25 labels, all twenty marker deductions \(p_i\), and their original excluded-pair sector. Then the rational vector in marker-row-152-4.json proves, for every sufficiently large even \(N\),
\[
 D_{.699980}(N)>7.63\cdot10^{-6}H_N .
\]
Keeping the actual finite-cost breakdown gives \(D_{.6999736}(N)>1.10\cdot10^{-6}H_N\) for the same vector. The later vector marker-row-153-5.json gives \(D_{.6999734}(N)>7.36\cdot10^{-7}H_N\) with that breakdown. Here \(D_b\) counts distinct prime summands and \(H_N=C_N N/\log^2 N\) uses the paper's half singular series. These are deductions from the row-level estimates underlying the paper. Its final Theorem 3.12 alone does not supply them. No independent review of the new consequence or explicit threshold for the transferred exponent is asserted. [Guo et al., §2.4](https://arxiv.org/html/2612.04463v1#S2.SS4) · [§3.4](https://arxiv.org/html/2612.04463v1#S3.SS4)

## Admissible coefficients and the signed rows

Use the manifest order in work/below170/weights/advance-official-manifest.json inside the authors' archive. Each row has a prescribed sign and a rational nonnegative amplitude \(a_i\), fixed independently of \(N\). Let \(a_*\) denote the amplitude of row 2001. It suffices that \(0\le a_*\le18\), \(\sum a_i+p_0\le708\), and the recalculated expanded norm below is at most 1000. All physical selections must use the original admissible charts and give prices of the indicated signs. If certifying the whole finite half-line, verify the original cap on all 350 one- and two-label patterns. For an eventual statement the physical cap proved below suffices.

Start each rough remainder \(n=N-p>1\) with weight 18. Add the signed amplitude once per indicated unordered subset of distinct marked prime positions. Write \(W\) for this raw weight. Subtract \(p_i\) per factor whose exponent falls in the specified subinterval \(i\) of band 15, giving \(W'\). For equal-band pairs of distinct primes the multiplicity is \(\binom{k}{2}=k(k-1)/2\), also for a coarse-band pair. The table already uses the ordered integration simplex for two equal-band slots. Repeating the \(1/2\) on the row price or doubling its occurrence count would change the sieve. The rank-three angular cells have triangle area factor \(1/2\) and, when the mesh indices coincide, the additional permutation factor. These are included in the archive's angular masses. Higher-rank unordered labelled masses include the product of equal-label factorials. There is no factor \(1/2\) for interchanging \(p\) and its remainder. [Guo et al., Definition 1.1 and equations (1), (7)](https://arxiv.org/html/2612.04463v1)

The 190 signed rows consist of 16 negative singles, 86 positive pairs, 86 negative triples, one positive quadruple, and the positive-coefficient root difference. A row with negative sign contributes the negative of an upper estimate on the unsigned statistic. The ordinary positive rows use lower estimates. Numerically negative signed prices must keep their sign. The archive's advance-official-manifest.py first reconciles every saved price with its directed physical source. On precisely \((0,5),(0,6),(5,6),(5,7),(4,5),(5,5),(6,6),(6,7)\) it replaces the old price by the complete Table 2 lower bound. A nonnegative \(a_i\) multiplies that complete bound. The extra fourth prime is a positive child of a negatively charged third prime in the double-mark lower estimate; the cutoff chosen on the third-mark box pays for all fourth-mark children. The previous bound and the replacement are alternatives on the same row. The archived active_unit_price has already effected the replacement. Hash checks covered all 18 distinct receipt files attached to these rows and all 51 inputs of the aggregate manifest.

Write \(\rho\) for the manifest's ordinary rough-root lower price and \(\pi_i\) for its signed price. Row 2001 is \(-1_{\{0\ \mathrm{occurs}\}}\) on a rough integer. If \(S,S'\) are the original rough count and the rough count above band 0 respectively, then \(18S+a_*(S'-S)=(18-a_*)S+a_* S'\). The archive subtracts the increase of the ordinary rough lower price from the stored difference price when this root is upgraded. Thus \(\rho+\pi_*=748416846058846259/70000000000000000\) is the stricter root's lower price. Both actual root coefficients are nonnegative. Consequently the signed income **before** the twenty deductions and the finite allowance is
\[
 R=18\rho+\sum_i a_i\pi_i .
\]
This step gives no independent lower estimate for the difference of two lower estimates. The twenty negative single-mark terms carry the same upper charge as before,
\[
 J=p_0\,45558926865371/10^{14}
       +\sum_{i=1}^{19}p_i\,\mathrm{fee}_i
   =1145352555484476613653/10^{21}.
\]
The right-hand fees are the nineteen disjoint physical segment charges in advance-extra-mass-all-17-35.json. They are charged even when the signed row or high-rank score is small.

## A uniform upper estimate for the true positive part

For each of the 32,044 macro patterns of rank at least three take \(w=[W]_+\), and let \(U\) be its directed upper angular mass. Put \(K=6.633834718896\). Without a band-15 mark, charge \(w(KU-\max(d,e))\), where \(d,e\) are the respective certified whole-macro integrated discounts for the ordinary and external policies. Each policy is a physical upper sieve relative to \(K\); its selected finer-cell costs are fixed before the discrepancy sum. No discount is assigned from an absent receipt. To form \(d\), on rank three add the ordinary and fifth-layer credits only where the source has proved them disjoint. On higher ranks take their maximum. Compare the resulting complete policy with the singleton and triangle policies. Transferring an old price \(K_0=6.65783423\) to \(K\) reduces a certified discount by at most \((K_0-K)U\), after taking the pointwise minimum with \(K\). Compare with zero and the independently repriced histogram. \(e\) is the separately certified external-policy discount. This is exactly the sequence of maxima used in the producer's advance-replay.py. These unit certificates do not include any coefficient \(a_i\).

Here is the reason the marked-cell computation transports to arbitrary \(w\). Let \(r\) be the number of band-15 factors in the cell. A factor outside all penalized intervals has penalty zero. For actual factor penalties \(v_1,\ldots,v_r\), convexity gives
\[
 [W-\textstyle\sum_jv_j]_+\le r^{-1}\sum_j[w-rv_j]_+ .
\]
Set \(A_i=\min(w,rp_i)\), \(A=A_0\), let \(L_i\) be the certified lower angular mass for **one named** band-15 factor to fall in segment \(i\), after the permutation average, and put \(Y=\sum_i A_iL_i\). \(L_0\) is the maximum of the original named whole-left mass and the sum of its disjoint left subsegments. The right entries are individual lower bounds. There is no extra multiplication by \(r\). These angular lower bounds are integrated against a known analytic sieve **majorant**. They are not lower bounds on the number of actual prime complements.

For the ordinary physical policy write \(P\le K\) for its upper price density and \(\Delta=\int(K-P)\ge d\). Symmetrize it over equal-band positions if needed. The certified pointwise floors on the upper price are \(s=1536/233\) and \(s_0=\max(s,\min(K,4/t_{\rm cap}))\) on the left segment whenever the additional cap is available, using \(K\) when that cap parameter is zero. Without the additional cap take \(s_0=s\). The priced positive-part upper bound \(wKU\) may be reduced by at least either of
\[
 w d+s_0 A_0 L_0+s\sum_{i>0}A_iL_i,\qquad
 (w-A)d+KY .
\]
For the second inequality, the deduction is pointwise between zero and \(A\); hence its product with \(K-P\) integrates to at most \(A\Delta\). The undeducted raw contribution has already earned \(w\Delta\), leaving at least \((w-A)\Delta\). This proves the inequality even when the distribution of the discount across named segments is unknown. For the external policy the second choice likewise gives \((w-A)e+KY\). If a pointwise *upper* bound \(G\) on its discount is available, \(P\ge K-G\) gives the further choice \(we+(K-G)Y\). In the frozen table \(\max G=8177093/200000000<K\). Take the best complete eligible choice and subtract it from \(wKU\). The producer uses the external options when \(e>d\), which is sufficient. Grouping equal \(p_i\) merely collects identical multipliers. A negative algebraic coefficient in the rearranged array of options has no effect on this argument: only the exact evaluation of the complete option is used, and the directed terms above have the required signs.

Summing these costs gives \(P(a)\). The source for this derivation is weights/joint-micro-proof.md with the exact policies in weights/advance-replay.py and the external bounds in the JSON file named by advance-actual-seed.json. The convexity step, the two possible uses of the same integrated discount, and the maximum over separate complete policies all apply before specifying \(w\). Positive parts and cell policies are selected again on every macro, including macros where the original seed vanished. The finite angular transfer uses the inner trace on the full-product plane, and the source's separate physical error for off-plane and merely tangent labels; omitted empty planar interiors receive no ideal credit.

## Counting on the physical support and paying the finite errors

On the central product range \(n>N^{1-10^{-5}}\), a prime lies in band 24 and the larger factor of any semiprime has exponent at least \((1-10^{-5})/2>.41175\). Thus only \((24)\) and \((j,24)\) occur in ranks one and two. On these patterns there are no pairs, triples or quadruples in the 190-row family with both labels present, and only nonpositive singleton/difference terms can modify 18. The nonnegative deductions only decrease the weight. For \(q^{b_0}<r\le q\), both factors lie in band 24 because
\[
 (1-10^{-5})\,349999/849999-.41175=35049/3541662500>0.
\]
Their weight is exactly 18. The \(O(N^{1-10^{-5}})\) other remainders may be discarded from the **pointwise inequality** with a fixed bounded absolute multiplier. The full physical row estimates can still be used; altering the summed weight there changes the answer by \(o(H_N)\). Indeed \(\Omega(n)\le11\) on the rough set, so every row multiplicity is at most 330. Squares among rough remainders contribute at most a fixed multiple of \(\sum_{N^\alpha\le\ell\le\sqrt N}\lfloor N/\ell^2\rfloor=O(N^{1-\alpha})\). With the original 350-label cap one may instead use the original low-product and square provisions verbatim. Direct enumeration gives a raw maximum **exactly 18** over all 350 label patterns for each of the two vectors in this note.

Pointwise, the rank-three-and-higher positive part pays for every undesirable contribution at those ranks. Excluded semiprimes are then charged at most 18 each; the other rough primes and semiprimes contribute at most \(18D_{b_0}\). The bad-pair cost per 18 at the unchanged sector is \(K_{\rm bad}\log(1/b_0)\), \(K_{\rm bad}=6.633776680679\). This price differs from \(K\) for the positive part. There is one forbidden angular sector and one fixed-\(N\) progression \(n\equiv N\bmod d\) with the same coprime main term as in the paper. The outer coefficients change no prime slot, cutoff, medium-slot choice, complementary square test, dispersion modulus, radial end, denominator, or affine wall. Every policy is fixed on the original physical/angular data (and when permitted, previously revealed modulus factors) before the distribution estimate. The method never chooses a policy according to whether the complementary integer is prime. [Guo et al., Lemma 3.4, Lemma 3.9 and §3.4](https://arxiv.org/html/2612.04463v1#S3.SS4)

For precise cost scaling, work/below170/threshold-uniform.md explicitly permits variable rational coefficients and gives separate bounds for row cutoffs, ordinary-root and angular errors, positive-part and bad-pair errors, and truncations/squares. Its displayed joint statement takes \(.7\le b\le.701\). Use its **row and positive-part proof**, which contains no \(b\), and take the separately verified \(.699998\) bad-pair support and error from §3.4. The extra eight fourth-mark branches are bounded per unit row in weights/pair-fourth-audit.md, weights/fourth-budget.py and the published §3.4. Each added mark's quotient cutoff and all its children were fixed for the complete row before multiplying by \(a_i\). The number of possible charts is unchanged by switching the selected policies on the existing cells: the source counts all initial regions including off-plane patterns and all permitted continuation choices. Its bound on the weight height applies to the whole amplitude class: dividing \(18+330\sum a_i+11p_0\) by 256 gives less than 1800. Those bounds, rather than equality of the old combined fee, permit the new positive-part error allowance.

The conservative expanded norm from advance-official-manifest.py is
\[
 A_{\rm exp}=\sum_i a_i+a_*+20p_0 .
\]
Row 2001 is thereby charged twice, and all twenty segments are charged at their greatest amplitude. This dominates the fourth-budget.py version \(\sum a_i+a_*+p_0+\sum_i p_i\) because the fixed twentieth penalty is zero. The paper pays \(3\cdot10^{-7}\) per unit expanded row amplitude before division by 18; it separately pays \(10^{-5},10^{-5},10^{-6}\) after division. Thus one may use
\[
 E(a)=21\cdot10^{-6}+\frac{3\cdot10^{-7}}{18} A_{\rm exp},\qquad
 \liminf_{2\mid N}\frac{D_{b_0}(N)}{H_N}
 \ge \frac{R-P(a)-J}{18}-K_{\rm bad}\log(1/b_0)-E(a).
\]
A budget \(10^{-4}\) also suffices. The claim for a new vector requires recalculating \(P(a)\), preserving the two nonnegative rough-root coefficients, checking the height and norm, and checking the good support. The original seed's weighted positive cost or combined finite error cannot be transferred by proportional rescaling.

## Exact numerical witnesses

| Quantity | 152-4 | 153-5 |
|---|---:|---:|
| Ordinary amplitude sum | 706.41509338 | 706.41509346 |
| Row 2001 amplitude | 5.03218138 | 5.00792990 |
| Leftmost penalty \(p_0\) | 1.5849056 | 1.5849056 |
| Expanded norm | 743.14538676 | 743.12113536 |
| Positive macro count | 16,197 | 16,325 |
| Newly positive versus original seed | 788 | 1,070 |
| Original-sector margin after paying \(10^{-4}\), rounded down | .00021335725166 | .00021527169787 |

For 152-4 the exact pre-division entries are \(R=165183023064643567788698893/1750000000000000000000000\) and \(P(a)=63311412599529704261357540202255824823731/1250000000000000000000000000000000000000\). Both witnesses use the \(J\) stated above. The former vector changes 189 of the 190 amplitudes. The original seed's \(R\) and \(P\) are each reproduced as the identical archived rational before evaluating a new vector. The fixed-parameter verification uses integer row multiplicities and rational positive parts; the floating LP selects trial vectors only. Exact scoring program · 152-4 vector · 153-5 vector

For the final transfer use the proved limsup charge \(8\log(b_0/b)\) from the full semiprime Bombieri–Vinogradov theorem and the classical linear sieve. For each rational logarithm \(x>1\) use \(z=(x-1)/(x+1)\), the 24 positive terms through \(z^{47}\), and \(2z^{49}/(49(1-z^2))\) as upper remainder. For 152-4 with the \(10^{-4}\) budget the resulting coefficient at \(b=.699980\) exceeds \(7.6397\cdot10^{-6}\). For either vector use \(A_{\rm exp}<743.15\), so \(E(a)<0.000033385834\). With that common allowance the coefficient exceeds \(1.1086\cdot10^{-6}\) for 152-4 at \(b=.6999736\) and \(7.3726\cdot10^{-7}\) for 153-5 at \(b=.6999734\). Taking the slightly smaller constants in the statement absorbs asymptotic errors. No new sector was submitted to the paper's deep bad-pair price. [Full proof of the classical collar](astra-unconditional-collar-151.md)

Archive SHA-256: E5A6D3B6F9D3E56E62578B1941C9F7883835D75EB446662956205FEA27000F25. All claims use the paper's physical tables and external analytic inputs as cited, including its all-conductor zero theorem. The arithmetic and the transfer argument do not independently verify those upstream analytic inputs.
