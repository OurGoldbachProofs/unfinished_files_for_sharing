# A joint bad-pair and higher-rank test for new negative singletons

**Result at \(b=5999/10000\).** Adding four independent negative marked-prime rows for labels 20–23, with arbitrary nonnegative amplitudes, leaves valid the previous global score upper bounds. They are \(-1.0262055924\) for the zero-marker family with its 708-amplitude budget and \(-0.4649085256\) for the relaxed all-marker family with its 1000-amplitude budget. This is an exact price-certificate obstruction for the enlarged family. A separate continuous calculation excludes the elementary single-mark price on every subband of \([.408,.46]\) when compared with upper prices bounded pointwise by the common complete-product price. Neither result bounds the true Goldbach count.

## Four columns absent from the 190-row optimizer

Write \(H_N=C_NN/\log^2 N\). Keep the roughness \(\alpha_0=100/1149\) and the normalization in which the good cap is 18. Put \(T=b/(1+b)\). For a band \(I=[l,h)\) and a cell \(i\), let \(k_{iI}\) be the number of its prime positions in \(I\). Change \(W_i\) to \(W_i-x_I k_{iI}\); a negative mark is charged only once as an ordinary root. The good cap remains valid. On the excluded two-factor simplex the smaller factor has coordinate \(T<t\le1/2\) and the larger coordinate \(1-t\). All four bands are below \(1/2\), so only the smaller factor is marked there. The original weight is 18. Hence the saving on this sector is at most \(x_I B_I\), with

\[
B_I=K_{\rm bad}\log\frac{h(1-\max(l,T))}{\max(l,T)(1-h)},\qquad
K_{\rm bad}=6.633776680679.
\]

All four intervals have \(h>T\). This formula uses the actual intersection, in particular only a sliver of label 20. It compares the old and new weighted estimates at the **same** scalar bad price. For \(x_I>18\) it overcredits the refund, which is safe for a score upper bound. On actual products \(r q\ge N/(1+\log N)^{12}\), replacing \(\log r/\log N\) by \(\log r/\log(rq)\) moves a fixed wall by \(O(\log\log N/\log N)\); the limiting angular integral is unaffected. Products below this cutoff are in the source truncation. The conclusion here uses the asymptotic price model.

Let \(c_i\) be the actual full-macro positive-part unit price, with all recorded local policy discounts, and \(y_i=c_i t_i\), \(0\le t_i\le1\), be the existing rational global dual vector. The inequality

\[
c_i(W_i-x_I k_{iI})_+ \ \ge\ y_i(W_i-x_I k_{iI})
\]

permits at most \(x_I\sum_i y_i k_{iI}\) in the existing score majorant, simultaneously for all four new amplitudes. In the all-marker relaxation use its own nonnegative relaxed \(c_i\) and own \(t_i\). The 141 cells with negative preliminary prices already had their positive rewards bounded by \(18+H_i^+a\); the new coefficients have negative feature values there, so the same affine bound applies. This proof uses all 32,044 cells and does not discard cells when their original weight is zero.

The columns below charge the certified upper rates for negative singletons in the archive's work/below170/lower/high-singles.json. Rates and refunds are per unit of amplitude **before** division by 18. The two refund columns are strict rational upper endpoints rounded upward to six decimal places. The ordinary cost column is rounded down. The certified debit is exact.

| Label and interval | Ordinary level-\(1/2\) cost | Certified debit | Bad plus high-rank refund, zero-marker dual | Bad plus high-rank refund, all-marker dual |
|---|---:|---:|---:|---:|
| 20, [.36,.375) | 1.233205 | 1.192881571086810 | 0.821873 | 0.760625 |
| 21, [.375,.39) | 1.336432 | 1.292739711915640 | 1.228861 | 1.172385 |
| 22, [.39,.4) | 0.965023 | 0.933478370268740 | 0.805878 | 0.774050 |
| 23, [.4,.41175) | 1.231586 | 1.191333964004800 | 0.934941 | 0.906061 |

Each debit exceeds both upper refunds. Thus each added column has negative reduced profit, even before finite fees; the same two dual inequalities hold globally with the four extra amplitudes. For example, on [.375,.39) the excluded sector contributes at most \(0.421333750\), and the two high-rank sums are respectively less than \(0.807526857\) and \(0.751050934\). These are upper coefficients in certificates for the objective, not lower estimates on physical occurrences.

To replay the arithmetic, use physical-lp.py's load() to obtain the 32,044 fractions \(c_i\), and extended/mass.txt in the pinned sieve-170.zip for the ordered label lists. For the zero-marker case take the integer values \(10^8t_i\) from physical-lp-full-dual.npz. For the all-marker case construct newrates as in all_marker_envelope.py and take \(10^8t_i\) from physical-lp-all-marker-envelope-dual.npz. In each column sum \(c_i (10^8t_i)\operatorname{count}_i(j)/10^8\) exactly, then add \(B_I\). Every logarithm was enclosed by the 24-term odd series and geometric tail in physical-lp.py's log_bounds(). The finite-price comparison is strict in every row.

## A subinterval inside the old undivided label 24

For [.41175,.46) the 32,044-cell macro vector does not specify the conditional angular rates within label 24. Instead consider the limiting model with genuine pointwise tariffs bounded by \(K=6.633834718896\), including the common tariff itself. Keep a given tariff fixed when comparing two weights. The largest possible credit per marked prime is \(K\), even if the original weight is positive on every higher-rank type and every eligible semiprime is charged. There is a useful upper bound requiring no enumeration of finer label-24 cells.

Fix the marked exponent \(u\) on the full-product simplex and let \(s=1-u\). The unweighted residual density, including the one-prime remainder, is
\[
D(s)=\frac{\omega(s/\alpha_0)}{\alpha_0},\qquad s>\alpha_0.
\]
Indeed sum the angular convolutions of \(1_{t\ge\alpha_0}dt/t\) with factors \(1/j!\), for \(j\ge1\). Multiplication by \(s=\sum t_i\) cancels one denominator; the \(j=1\) term gives 1 and the others give \(\int_{\alpha_0}^{s-\alpha_0}D(v)\,dv\) when \(s>2\alpha_0\). This is the Buchstab recursion with the correct initial value. Distinguishing the marked position cancels its multiplicity factorial. The residual one-prime part is exactly \(1/(1-u)\), and here it is entirely excluded since \(T<u<1/2\). The higher-rank part is \(D(1-u)-1/(1-u)\). The categories are disjoint.

For \(v\ge2\), \(\omega(v)\le .57\). On \([2,3]\) this follows from \(\omega(v)=(1+\log(v-1))/v\), whose required bound reduces to \(.57+\log(.57)>0\) at the minimum of \(.57v-1-\log(v-1)\). For larger arguments propagate the bound by integrating \((v\omega(v))'=\omega(v-1)\) one unit at a time. Thus on the indicated interval, in units of \(du/u\), the combined refund cannot exceed \(K(.57)/\alpha_0<43.446974\). The direct coefficient of §2.1 there is \(4/(.5-u)\), because the upper linear-sieve envelope is 1 in the entire range and the cutoff can be lowered when the ratio is below 2. It exceeds the joint credit whenever \(u>.5-4\alpha_0/(.57K)<.407934\). This proves domination on each subinterval of [.408,.46].

On [.41175,.46) itself the ordinary debit is
\[
8\log\frac{.46(.5-.41175)}{.41175(.5-.46)}>7.21683489,
\]
and allowing all high-rank and bad occurrences at price \(K\) gives at most \(K(.57)/\alpha_0\cdot\log(.46/.41175)<4.81436440\). At the actual bad-sector coefficient the bad credit is below 1.30282737, and the higher-rank credit is below 3.51152564. This continuum test does not transfer a macro-averaged discount to a subdivided region. For a switched debit that simply prices every marked product with the very same \(K\) and angular measure, its charge \(K D(1-u)\,du/u\) already covers the entire possible joint refund. A new estimate must distinguish the marked sequence or use a lower price on it.

**Concrete source target.** For [.375,.39) an ordinary single-mark price below 1.228861 is necessary to evade the zero-marker certificate by this column alone, and a price below 1.172385 to evade the all-marker certificate. For example, a justified enhanced total level \(v=.517\) across this whole band, with exactly the same rough original sequence \(N-p\) and no new losses, would price the unit at \((4/v)\log[.39(v-.375)/(.375(v-.39))]<1.172385\). The published high-\(t\) ordinary input is \(v=.5\); no such enhancement is obtained here. On [.41175,.46) an analogous level would have to exceed approximately .529605 even to price below the deliberately optimistic 4.814365. Escaping a dual certificate leaves the primal positivity problem open.

The physical price formula appears in Guo et al., §2.1, pp. 4–5. All numerical inputs above use the same pinned archive as physical-lp-result.md. [Guo et al., v1](https://arxiv.org/html/2612.04463v1#S2.SS1)
