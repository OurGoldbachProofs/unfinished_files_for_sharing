# Independent paper review of the transfers from papers 4 and 6

12 December 2026. Reviewer tensor, author ratios. The [complete note](04-06.md) has SHA-256 a6562cb6ef615579a4a26b5b22f180c6b3115439bb46668af97131dc374b8d4a, matching audit 17. The two TeX files match the source census at revision 0a7d702ba75db81ba09de7600adeefcd637588c1. The [common-prime input](../slopes/common-prime.md) matches SHA-256 12719AF32818A7716D2F78237723F62537939CEF1E0CCE2D0AACDFD9703FCD74 and [its earlier review](../audit-common-prime.md).

**PASS for the stated paper transfers.** The positive fraction in (4.1) refers to actual hit cells under the hypothesis of a full miss. The rank is fixed before taking \(N\) large. Both the conditioning cost for (6.1) and the single-point sensitivity example have the indicated direction. The proof uses the existing arithmetic inputs. I checked the cited source steps and did no Lean execution or global proof review of either preprint.

## 4A. Selection, dispersion and incidence count

The stronger selection \(h\gg K/(L D_W)\) is valid. In common-prime §4 the total \(\mu_b\) of \(h_b<\epsilon h_0/D_W\) is bounded by \(\epsilon\sum_b M_b/M=\epsilon\). If all remaining \(T_b\le1.33345\) then the weighted average is at most \(1.33345(1+o(1))+\epsilon C_a<1.3335\) eventually. This contradicts (4). The individual cap retains a fixed fraction at the next threshold \(1.3334\). Since \(D_W\ll\log w\), the selected size is sufficient for common-prime (7) and the positive proportion of tuples in (1). Neither choice uses the eventual tuple order.

To check (4.2), the compatible extra forbidden class on \(k\) is \(Nb^{-1}\bmod\ell\) at \(\ell\le w\). It differs from zero exactly at \(\ell\nmid N\), giving the multiplier \(1/D_W\). For any allowed \(q\) in the column estimate, \(q\gg N^a\) exceeds \(Y=K^{\theta/20}\), while the output is at least \(\kappa N\) with \(\kappa=1-(1+\eta)(1-\sigma)>0\). The two roots coalesce precisely at \(\ell\mid N\). Their product after removing the Mertens square is \(O(S)\), including the single root at two. The Selberg denominator keeps at least half its unrestricted mass by the stated log expectation. The modulus error \(K^{1/10+o(1)}\) is negligible for every fixed positive interval fraction \(\delta\), with the starting \(N\) allowed to depend on \(\delta\). Thus the constants on the main terms can be independent of \(\delta\). In particular
\[
 \#\{k\in\mathcal J\cap I\}\ll_a \delta h,\qquad
 \deg(q)\ll_a KS/L^2\ll_a h d_*.
\]

For \(s=r+1\) the common-prime estimate gives \(\gg_s h^s\) ordered distinct tuples with \(G_s=1+o(1)\) and \(\gg_s M_b d_*^s\) common columns. A union bound over row pairs removes \(O_s(\delta h^s)\) tuples. On the \(q\) side the unchanged level \(R_1=(Q/W)^{1/20}\) in the variable \((q-b)/W\) gives the same absolute rounding error \((Q/W)^{1/10+o(1)}=o(M_b d_*^s)\). Here \(Q\ge N^a,\ W=L^{o(1)}\) and \(s\) is fixed. Only the length term picks up the factor \(O(\delta')\). The chosen tuples have bounded \(G_s\), so a greedy selection of \(s\) separated columns still succeeds in any subset of at least half of the common columns for sufficiently small fixed \(\delta'\).

## 4A. Double differences and the least singular value

The sign is correct since \(\partial_X\partial_T\log(1-XT)=-(1-XT)^{-2}\). Each determinant term uses each row gap and each column gap once. Fubini therefore turns the determinant of the integrated matrix into the integral of the determinant. In a finite Cauchy–Binet expansion of the power series for the kernel, the two generalized Vandermonde factors have the same sign on the positive ordered domains. A linear combination of \(r\) distinct powers cannot have \(r\) distinct positive roots by Descartes' rule. This proves nonvanishing on the open domain and continuity gives the weak sign at its boundary. The term with exponents \(0,\dots,r-1\) has coefficient \(r!\). Uniform convergence follows from \(XT\le1-\kappa\).

On the middle halves of the gaps the integration volume is at least \((\delta\delta'/4)^r\), and the two Vandermondes together are at least \((\delta\delta'/4)^{r(r-1)/2}\). In particular the mixed difference matrix satisfies
\[
 \sigma_{\min}(D)\ \ge\
 \frac{r!(\delta\delta'/4)^{r(r+1)/2}}
      {(4r|\log\kappa|)^{r-1}} .
\]
Indeed \(L\) cancels and \(\|D\|_{\rm op}\le 4r|\log\kappa|\). Adjacent row and column differences kill the offsets and keep the rank of the other part below \(r\). If every original error on the rectangle is below \(c_r\), the resulting operator error is at most \(4r c_r\), contradicting this lower bound for appropriately small \(c_r\). This works also for \(r=1\).

Hence at least half the common columns of each retained tuple have a bad hit. One bad hit can be counted at most \(s\deg(q)^{s-1}\) times, so the number of distinct bad hits is
\[
 \gg_s\frac{h^s M_b d_*^s}{(h d_*)^{s-1}}=h M_b d_*
\]
up to a fixed positive factor. The full number of hits is comparable with this by the individual upper and lower bounds. The lower Frobenius error is on the absolute scale \(\sqrt{hM_b d_*}\). The constant approximation \(L\) gives the matching order for each fixed rank budget with offsets, a relative error of order \(1/L\).

The contact lemma, S 1268–1335 concerns finite order and dimension after shrinking. Codimension.lean 129–166 uses a transcendence degree hypothesis, an injective matrix and a spanning condition. Neither supplies this singular value estimate. The independent analytic argument above avoids applying either lemma to the prime logs.

## 4B. Finite Kummer orbit

S 797–814 and 856–947 use a marked family of dyadic roots, a cocycle and saturation to describe a Zariski closure. Displacement.lean 91–121 and Orbit/Kummer.lean 270–305, 354–378 agree with the cited restricted shift statements. The stronger finite image for one actual row is justified independently. Its output primes are distinct, odd and unramified in \(\mathbb Q(\zeta_{2^v})\). The power-basis discriminant for \(X^{2^{v-1}}+1\) has no odd prime factors, including the degree-one case. An annihilating character forces all its exponents to vanish modulo \(2^v\) by valuation at these distinct primes. The full orbit follows. Character orthogonality with fixed external coefficients gives the displayed squared mean. For all coefficients one, the ratio of the distinguished squared sum to its orbit mean is between \(\kappa^{2/d}m\) and \(m\) by the range of the primes and Cauchy. This is uniform in \(d\ge2\).

## 6A. Endpoint convention and precision

Z 374–432 uses positive \(dt/(1-t)\) and increasing integration order. PolylogCoeff.lean 26–61, 148–166 reverses the concatenation and uses the negative sign in the cumulative step. Series.lean 71–95, 109–204 pays \((-1)^{\mathrm{length}}\) in partial_identity and G_eq. The note's polynomial recurrence uses the positive TeX convention consistently. More explicitly, one subtracts the two adjacent **weighted** coefficients \((n+1)[z^{n+1}]-n[z^n]\) of \(\mathcal A\mathcal B^j A\) to obtain \(a_n n^{-j}\). No convergent \(\mathcal A\) endpoint is required.

The first grid gap \(2/(N+2)\) forces derivative norm at least \(N/4\). The polynomial derivative bound on an interval of length \(1/2\) is \(4d^2\|P\|_\infty\). In the small-degree case the grid gives \(\|P\|_\infty\le5/2\), hence \(d^2\ge N/40\). In the other case \(d^2>N/16\). Also \(d\sum |c_j|\ge N/4\). For the converse, \(y(1)=1+8/(N-2)\) and \(\operatorname{arcosh}(y(1))=(4+o(1))/\sqrt N\). Thus \(T_d(y(1))=N^{4C+o(1)}\) at the displayed degree. All off-target weights are \(O(N^{-3})\) with the stated choice of \(C\), giving error at most \(N^{-2}\) eventually. The leading coefficient and recurrence imply \(\sum|c_j|=\exp(\Theta(d))\). The worst independent perturbation is attained by matching the coefficient signs. The exponential precision cost concerns this monomial-basis selector with separate moment errors. It is not a lower bound on every reconstruction method.

## 6B. Shuffle coordinates, translations and separation

Z 1125–1217 proves an exact evaluation implication and uses the normalized odd letters. KZ.lean 43–53 and Spanning.lean 31–35 concern path letters. Independence.lean 47–119, 216–244, 293–349 has the stated release argument with lower and equal degree peers fixed. Its identity is exact across the action.

In the formal shuffle test only \(X_j^r\) contributes a word of \(r\) copies of the \(j\)-th odd letter, with multiplier \(r!\). For (6.1) the \(r\)-th forward difference on axis \(j\) gives precisely \(r!\lambda^r\prod_i A_{ij}\). The triangle bound on errors is \(M2^r\epsilon/(r!|\lambda|^r)\), with the required scale \(o(d_*^r)\) at unit step for fixed \(r\). For the sensitivity test at the real point, the Dirichlet series gives \(x_{j+1}\le x_j/4\) and \(x_1<\infty\). Of \(H\) common columns at most \(\lfloor H/2\rfloor\) can lie among the first \(\lfloor H/2\rfloor\) indices. Deletion in the first row loses at least half of \(H\) but changes the scalar by \(O_r(4^{-\lfloor H/2\rfloor})\). Since \(d_*=o(1)\) and \(r\ge2\), the edit uses \(o(M d_*)\) cells. This is a stability test on a perturbed array. It gives no second even integer realizing that array and no signed upper bound for the original counts.
