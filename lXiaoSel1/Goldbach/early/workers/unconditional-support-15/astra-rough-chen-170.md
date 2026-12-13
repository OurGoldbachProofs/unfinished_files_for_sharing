# A positive rough Chen count at the mean-balanced cutoff

**Author result.** Let \(Y_N(w)\) count primes \(p\le N-2\) with \(P^-(N-p)\ge N^w\), and let \(R_N(w)\) count those with \(1\le\Omega(N-p)\le2\). Here and below \(R_N(w)\) includes the same least-factor restriction as \(Y_N(w)\). Put \(\eta_*=(1+e)^{-1}\) and \(H_N=C_NN/\log^2N\) with the source's half singular series. On the fixed-even-\(N\) prime-source estimates and single-mark feedback of Guo–Li–Luo–Shen–Yan §2.1, one obtains, for all sufficiently large even \(N\),
\[
 R_N(\eta_*)>.014 H_N,\qquad R_N(.265)>.177H_N,\qquad R_N(.20)>1.03 H_N .
\]
The complete-product tariff used for these three lower bounds is the classical \(8+o(1)\). Without marked-sieve feedback the latter two bounds still exceed \(.037H_N\) and \(.973H_N\), respectively. Replacing \(P^-(n)\ge N^w\) with the weaker \(P^-(n)\ge n^w\) preserves all three lower bounds. These are gross count results. A fixed-\(N\) parity inequality is still required for Goldbach. [Guo et al., §2.1](https://arxiv.org/html/2612.04463v1#S2.SS1) · Directed computation · Exact outputs

## Transfer by the least prime, starting at an established smaller cutoff

The original empty-root exponent \(\nu=249/448-10^{-15}\) in §2.1 is proved there for specified small cutoffs. The underlying archive 02-physical-sieve/marked-radial-support.md uses \(t_1\le .152<25/128\), the first-mark tent and a backup three-slot cap. On that interval their maximum is at least \(249/448\); fewer than three coarse slots have total exponent below \(1/2\). The cited initialization alone does not cover \(t_1=.265\), where the enhanced first-mark inequality is outside its original allowed region. Directly inserting \(\eta_*\) in \(4A_-(\nu/\eta_*)/\nu\) would require another modulus argument. The proof here starts with the different, completely priced root
\[
 Y_N(a)/H_N>7.16626001,\qquad a=.152.
\]
This is the second complete rough root of §2.1, before its \(1/5\) coefficient in the paper's weight. The archive 04-eight-bands/advance-ordinary-root-source-audit.md traces its third-stage and principal fourth-stage contributions, radial transfer and physical fee. It is a lower bound on the actual single prime-source count with this cutoff. No part of the \(a=.09\) root or any change in root level is needed. Original two-root proof and archive

The exact integer Buchstab identity gives
\[
 Y_N(w)=Y_N(a)-\sum_{N^a\le r<N^w} Q_r(r),
\]
where \(r\) is prime and \(Q_r(r)\) counts primes \(p\) with \(r\mid N-p\) and \(P^-((N-p)/r)\ge r\), with the unit quotient allowed. The unit costs \(O(N^w)\) if the convention omits it. In each summand \(r\) is the actual least prime divisor of \(N-p\), so each discarded integer is charged once. Repeated primes are allowed by the identity; when matching squarefree row estimates, the exceptional rough squares contribute \(O(N^{1-a})=o(H_N)\). If \(r\mid N\) and \(r\mid N-p\), then \(p=r\), giving \(O(\log N)\) exceptional prime summands. Sieve the actual prime source in residue \(N\bmod rd\), with its exact coprime main term as in §2.1. The local factor summed over large \(r\nmid N\) yields \(dt/t\), \(t=\log_N r\). This uses no conjecture on a prescribed individual large prime modulus.

Use precisely the single-mark total level \(v(t)\) of §2.1. Let \(L(t)=v(t)-t\), where
\[
 L(t)=
 \begin{cases}
 (1-t)/2,& t\le25/128,\\
 57/64-5t/2,&25/128<t<57/224,\\
 1/2-t,&t\ge57/224.
 \end{cases}
\]
The last interval uses classical prime Bombieri–Vinogradov after reserving the mark \(r\), including a slight retreat from \(1/2\). The product modulus is \(rd\), so that the remaining sieve level there is \(1/2-t\). Summation over \(r,d\) has only divisor-bounded multiplicity, covered with logarithmic savings in the mean theorem. On the enhanced interval choose the one actual mark \(r\); its prefix square requires \(2t<v(t)\), up to the common endpoint \(57/224\). The selected mark has no omitted earlier mark. Subsequent residual sieve slots satisfy the ordinary inherited square and complementary-square tests; with the one selected leading slot the complementary square is its corresponding full prefix square. The enhanced cap is the original one-mark tent with the same prefix as in §2.1. Where the cutoff equals the actual last mark, use the physical ordering/true-cutoff result of 02-physical-sieve/marked-radial-support.md. For the eventual bound one may freeze interior boxes, retreat the level and remove endpoint strips, then let the retreats and strips tend to zero. The strip around the spectral switch may always use the ordinary half-level. The strict inequality \(2t<v(t)\) is unnecessary on the classical branch.

Set \(s(t)=\max(2,L(t)/t)\). On the whole range from .152 to .268942 one has \(2\le s(t)<2.8\), so \(A_+(s)=1\). When \(L(t)/t<2\), the count \(Q_r(r)\) is majorized by using the **smaller** residual cutoff \(N^{L(t)/2}\); this explains the plateau at 2. On \(a\le t\le.25\) take the original upper-sieve improvement \(H_{26}(s(t))\). On this closed range \(2t<v(t)\) with positive margin and the moving-residue size parameter satisfies
\[
 \frac{1-t}{L(t)}\ge2\qquad\text{because}\qquad v(t)\le(1+t)/2.
\]
It is the parameter of the complement of the actual marked factor. All new ordered slots in the 17-action feedback are below the retained mark because the physical cutoff is \(\min(t,L(t)/2)\) when \(s=2\) and is \(t\) otherwise. After selecting the one leading slot \(r\), the ordinary children inherit the single marked root's level and capacity. The marked-radial-support proof gives these facts recursively and allows the original \(s=2\) upper defect at a weakened sieve cutoff when \(s_{\rm raw}<2\). The source's 04-eight-bands/ordinary-front-feedback.md gives the odd-prefix formula \(4H_{26}(\max(2,L/t))/L\) per unit outer logarithmic measure, with precisely the size-ratio, cutoff and inheritance requirements above. Its restriction against double counting a previously priced continuation is automatic here: the Buchstab identity starts with \(Y_N(.152)\), and all added marks have \(t\ge.152\). These marks are the leading factors of the newly *subtracted* actual counts \(Q_r(r)\); they never occur in the positive credits used for the root bound. Selection is by the marked prime and its admissible chart. Beyond .25 we use the ordinary upper sieve alone.

It follows that the liminf of \(Y_N(w)/H_N\) is at least
\[
 7.16626001-\int_a^w\frac{4\,dt}{tL(t)}
 +\int_a^{\min(w,.25)}\frac{4H_{26}(s(t))\,dt}{tL(t)} .
\]
All retreats are taken with an eventual threshold depending on them. The archive uses radial contractions and finite cutoff fees for its published tower; allowing an extra \(10^{-4}H_N\) in our displayed conclusions also absorbs its reported small physical transfer allowances on these ordinary unscaled families. We claim no new explicit \(N_0\).

## Cost of the unwanted actual factors

On the retained interval \(n>N/\log^4N\), the angular weight of products of \(k\) distinct primes \(\ge N^w\) is at most the ordered integral \(B_k(w)\) on \(\sum t_i=1\) with each \(t_i\ge w\), with measure \(dt_1\cdots dt_{k-1}/\prod t_i\). Use the weaker cut \(p_i\ge n^w\) for an upper bound. A repeated prime above the rough cutoff and all removed low integers cost \(o(H_N)\). For \(w>1/4\) only triples must be charged; at \(w=1/5\) triples and quadruples suffice. At exactly \(1/5\) five factors each at least \(N^{1/5}\) would force \(n\ge N\), whereas \(p+n=N\).
\[
 B_3(w)=\int_w^{1/3}
       \frac{\log((1-2x)/x)}{x(1-x)}\,dx,\qquad
 B_4(.2)\le\frac{(1-4/5)^3}{3!\,4!\,(1/5)^4}=\frac5{144}.
\]
For the triple formula fix the smallest exponent, then integrate the second between \(x\) and \((1-x)/2\); the ordering accounts for symmetry. The four-factor bound uses the ordered affine simplex volume, then bounds each reciprocal by 5.

For each fixed rank and angular rectangle with all factors polynomially long, the complete product has the classical Bombieri–Vinogradov theorem at level \(N^{1/2-\epsilon}\), uniformly over reduced residues. This follows by iterating Motohashi's convolution principle on the interval-restricted prime indicators. The interval cuts preserve uniform partial sums, divisor bounds, Siegel–Walfisz estimates and the ordinary mean distribution hypotheses. Equivalently one can expand each dyadic angular coordinate range into polylogarithmically many boxes of multiplicative ratio \(1+1/\log N\), retaining the maximum over endpoints and an arbitrary logarithmic saving. Sieve \(N-\prod p_i\) on the full products, so the sieving modulus \(d\) does not contain an externally fixed prime factor. The worst reduced residue estimate covers \(N\bmod d\). Sieve only with primes coprime to \(N\); local density \(1/(\ell-1)\) for \(\ell\nmid N\) gives Mertens product \(2e^{-\gamma}C_N/\log z\), including the parity factor. Coprimality effects from a data prime dividing a sieve modulus have negligible total for fixed polynomially large data primes by the divisor sum \(\sum_{d\le D,\,r\mid d}\mu^2(d)/\varphi(d)\ll\log D/(r-1)\), with one such estimate per data slot. A prime complement dividing \(N\) contributes only \(O(\log N)\) representations. With \(s=2\) and \(z=N^{(1/2-\epsilon)/2}\), \(F(2)=e^\gamma\) gives the upper price \(4/(1/2-\epsilon)\) per unit angular mass, hence the limiting 8. Small actual prime complements \(\le z\) cost \(O(z)\) per fixed rank since each determines \(n\); ordering removes multiplicity. The ordinary PNT on the original slots gives the angular mass before this upper sieve. Thus the physical charge for true bad factors is at most \(8(B_3+B_4)\) in the limsup, with \(B_4\) zero when \(w>1/4\). The sign permits taking a whole-sector majorant before applying distribution. [Motohashi's convolution theorem](https://doi.org/10.3792/pja/1195518296) · [Matching finite-product normalization](astra-unconditional-collar-151.md)

## Directed computations and the parity comparison

The attached script rebuilds \(H_{26}\) by calling tables(26) from calc/eight-band-roots.py and the two actual records in the frozen threshold supplement. It selects the smaller table value on touching cells, including both neighbors at equality. On each rational panel of width at most \(1/20000\) the bare density uses the lower endpoint \(t\) and the smallest \(L\), whereas the refund uses the upper endpoint \(t\), largest \(L\), and smallest applicable table entry. Panel endpoints split the change of all three affine levels. The triple integrand is decreasing; its left-end logarithm is rounded upward with a correctly rounded decimal logarithm after moving its input upward. For \(\eta_*\) use \(.268941<\eta_*<.268942\), which follows immediately by summing the exponential series through degree 12 and its geometric tail. Charge the mark integral at the upper endpoint and the triple integral at the lower endpoint.

| Cutoff | Upper single-mark cost | Lower feedback refund | Upper triple mass | Upper four-factor mass | Lower gross after price 8, before a small safety margin |
|---|---:|---:|---:|---:|---:|
| .20 | 2.664941 | .06191469 | .40626329 | 5/144 | 1.03534977 |
| .265 | 6.347979 | .14131235 | .09758306 | 0 | .17892970 |
| \((1+e)^{-1}\) | 6.601491 | .14131235 | .08635725 | 0 | .01522398 |

If using the source's own \(6.761713\) complete-product upper on these angular sectors, the corresponding pre-margin gross numbers become \(1.58141640,\ .29976553,\ .12215903\). The paper uses this tariff for positive rank-3 through rank-11 outer patterns in §2.1. These sharper figures additionally require applying that fixed-\(N\) complete-product theorem on the new cut; the headline uses classical 8 throughout. The bare calculation with \(w=.265\) already works by \(>.0376\); at \(\eta_*\) its directed lower expression is negative. It is the single-mark feedback on the actual annulus that pays for reaching \(\eta_*\).

For \(P^-(n)\ge n^{\eta_*}\), take the signed difference \(\Delta_N\) between rough semiprime and prime complements. The balanced semiprime count before reflection has leading density parameter \(\log((1-\eta_*)/\eta_*)=1\). This equals the prime density parameter. The ordinary PNT and the balanced-product lemma in B169 show that summing either count against odd prime summands over even \(N\le X\) gives \((1/2+o(1))X^2/\log^2X\); its dyadic signed mean in \(H_N\) units therefore tends to zero. For the moving threshold, on \(n\ge X/\log^4X\) and \(N\le X\) the two logarithmic cutoff exponents differ by \(O(\log\log X/\log X)\), so the same mean holds. Small \(n<X/\log^4X\) costs \(o(X^2/\log^2X)\) even trivially. A true all-even upper bound \(\Delta_N\le.013H_N\) would imply at least \(.0005H_N\) distinct prime complements for all sufficiently large even \(N\), since twice their count is the gross minus the signed difference. This is a conditional Goldbach implication. The mean check supplies no such pointwise upper bound. The centered log-square weight at .20 may instead use the stronger gross above and its own positive lower weight on semiprimes. [Mean calculation](astra-parity-mean-169.md)
