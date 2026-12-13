# R15 | A two-mark improvement of the actual .265 rough-hit floor

**Status: paper argument, using the analytic inputs of R2, R5 and R6.** The integers and normalizations here are unchanged from [R6](../../round06/lead/rough-parity-gate.md). There is no assumed lower bound for a prime pair, no use of a stochastic parity law, and no claim to have proved the final signed estimate. For \(L=\log X,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=SX/L^2\), write
\[
 T_a=\#\{X<m\le2X:P^-(m)>X^a,\ m+2\text{ prime}\},\quad
 D_a=\sum_{\text{same}}\lambda(m),\quad\lambda=(-1)^\Omega .
\]
Take \(a=.265\). Let \(B,C_2,C_3\) be the counts at \(\Omega(m)=1,2,3\) respectively, so \(B\) counts actual twins on this interval. The following are the claims:
\[
 \liminf T_a/H>.80205,\qquad
 \liminf(D_a+2B)/H>.16200,\qquad
 \limsup D_a/H\le\limsup T_a/H<3.247.                    \tag{1}
\]
The last bound estimates the total first, not cancellation in D. The second follows from \(D_a+2B=T_a-2C_3\) and the [R6 axis estimate](../../round06/sieve/r6-parity-axis.md) \(\limsup C_3/H<.320021\). No fourth factor fits. Thus **if** \(D_a\le.20T_a\) along an unbounded sequence, equivalently \(C_2\le .60T_a\), then along that sequence
\[
 B/H\ge .4\,(.80205)-.320021+o(1)=.000799+o(1).
\]
That antecedent is open. Even \(C_2/T_a\) uniformly below 1 is not established here. The true total lower bound is new relative to our R6 calculation, not a positive twin bound. The two estimates use separate sieve weights, not estimates to be added to each other.

## 1. The basic least-prime decomposition with its actual polynomials

Write \(b=1/7\), \(r(v)=\min((1-v)/2,1-5v/2)\), and
\(g(z,v)=(2/z)\log(z/v-1)\) for \(z\ge2v\).
The starting lower estimate from R6 is
\[
 \mathcal L(a)=\tfrac72\log 3-4\log 2
     -2\log\big((3a/2)/(1-5a/2)\big).
\]
Use its proof with the following explicit version of the weights. All prime exponents in this note are to base X. Put a small-prime cutoff \(X^\eta\) below every marked exponent. Small-prime upper/lower weights \(U_0,L_0\) have level \(X^{\delta/10}\) with \(\eta\ll\delta\); use the pointwise products and limiting order of [R5, §§2–3](../../round05/repository/prime-support-transfer.md). Large weights are the ordinary Rosser sums \(A^\pm_s\), where here a subscript s denotes the **exponent of their level**, with the upper cutoff specified separately. Their support on distinct descending primes requires the previous product times the cube of the new prime to be below the level at odd indices for upper weights and even indices for lower weights. If there are no eligible primes, the sum equals one. All strict boundaries can be separated by half-integer cuts.

* Lower bound \(T_b\) by \(U_0 A^-_{4/7-O(\delta)}+L_0-U_0\) with large primes through \(X^b\). The first two distinct selected primes \(q>p\), of exponents \(u>v\), contribute with positive sign a lower sum on primes smaller than p at remaining exponent \(4/7-O(\delta)-u-v\), provided \(u+3v<4/7-O(\delta)\); otherwise that pair is omitted. This is exact by moving the even prefix tests two places. The unaltered polynomial is paid by BFI: each selected prefix obeys the square test, the first by \(2b<4/7\) and all later ones by the preceding or current even cubic test. Greedy two-slot assignment for each dyadic list at level \(4/7-\delta\), with the small weight appended, and Fourier separation as in [R13 §3](../../round13/sieve/rosser-sign.md) check factorability with slack. This argument also permits selecting just the terms with first two primes in specified cells. No BFI assertion about unrestricted modulus coefficients is used.
* Subtract the hits with true least prime q in \(b<u\le a\), using the upper-sieve majorants of [R6 §2](../../round06/lead/rough-parity-gate.md) on \(h=m/q\): \(U_0 A^+_{r(u)-O(\delta)}\) up to exponent \(\min(u,r(u)/2)\) with cell endpoints and slight slack as in that proof. These count supersets; q need not remain least inside each majorant. Expand the large upper polynomial by its first selected prime p. After subtraction, the pair \(q,p\) contributes with positive sign a lower sum on primes smaller than p at remaining exponent \(r(u)-O(\delta)-v\) if \(3v<r(u)-O(\delta)\). This time the first selected prime of h uses an odd test, so the remainder starts with lower-sieve parity. The unaltered discrepancy and its restrictions by the first-prime cells are paid by the R6 routing with q in the second slot.

These unaltered estimates yield the stated \(\mathcal L(a)\), taking fixed cell endpoints before removing losses. Equivalently, their large-sieve main term at s, the ratio of level exponent to cutoff exponent, is \(e^{-\gamma}f(s)\) or \(e^{-\gamma}F(s)\) divided by the cutoff exponent in H units. See [R5 §3](../../round05/repository/prime-support-transfer.md) and [R13 §5](../../round13/sieve/rosser-sign.md) for the functions. Only the lower inequality for the baseline is needed.

## 2. Legal replacement and distribution of the new terms

In both parts put \(t=u+v\). In the cells selected below \(u<.2\), so the limiting **old** remaining level is
\[
 y(t,v)=\max(4/7-t,(1-t-v)/2);
 \qquad x(t)=r(t)
\]
is the **new** one. Use compact cells satisfying
\[
 .18<t<2/7,\quad .07<v<t/2,\quad u=t-v<.2,\quad
 2v<y<4v,\quad x>y.                                         \tag{2}
\]
These imply that the original pair passes its cubic test and lies within the applicable sieve range. Split cells also at \(u=b\). Replace only selected lower sums by a lower Rosser sum at level exponent x with the same small cutoff and upper prime boundary p. Use the infimum x in each refined cell less \(50\delta\), not the exact limiting level. Refinement leaves the strict margins. 

Here is why no inequality depends on a monotonicity assertion for the Rosser polynomial as its level changes. On a number with k eligible prime factors, counted distinctly, one has
\[
 1_{k=0}=1-k+\sum_{q>p,\ q,p\text{ eligible divisors}}1_{\text{no eligible divisor below }p}.
\]
The sum counts \(k-1\) if \(k>0\). Any of the indicators can be replaced by a lower sum, even a different one for each pair. The omitted pairs in the old lower polynomial contribute zero, also a valid lower bound. In the subtracted upper bound use instead \(1_{k=0}=1-\sum_p1_{\text{none below }p}\) over eligible divisors p of h. The altered upper remains nonnegative and the altered lower remains a minorant. Multiplication by \(U_0\ge0\) and the lower correction \(L_0-U_0\) are therefore still valid. This proof allows repeated factors of m. Products in our expansions involve only distinct selected primes since \(p<q\) and all subsequent primes are strictly smaller.

For the new discrepancy use [R5 marked routing](../../round05/repository/marked-upper-swap.md), with the **whole product** qp the distinguished modulus, not one of the SW inputs. This routing needs neither primality of the modulus nor any distribution at level \(5/8\) for arbitrary signs. The selected product of two descending distinct primes has one ordered representation, with both primes larger than all remaining factors. Their joint interval restrictions are admissible within their common slot. The remaining lower tuple has the square-prefix property at exponent \(x-50\delta\) by \(2v<y<x\) at the first factor and the even cubic tests thereafter. For clarity, if \(N=X^\rho\) is the medium SW input of the Heath–Brown decomposition, \(2\delta\le\rho\le1/3+\delta\), freeze t at the upper cell edge.
* If \(\rho\le x-10\delta\), give qp to slot 2; distribute the remaining tuple greedily between slots 1 and 3 with exponents \(\min(\rho-\delta,x-50\delta)\) and the complement to \(x-50\delta\). The last two tests of Pascadi Prop. 4.4 follow from \(2x+t\le1,\ 2x+5t\le2\) with slack.
* If \(\rho>x-10\delta\), then \(t>1/4\). Put qp in slot 1 and put the rest in slots 1 and 2 with remaining capacities \(\rho-\delta-t,\ t+x-\rho-49\delta\); slot 3 is empty. The first capacity is positive as \(x>t\) for \(t<2/7\) and the cells have slack. The two tests use \(\rho+t+x-49\delta<1\) and \(5(t+x)-3\rho-245\delta<2\).

Attach the small component to slot 1. The errors, SW and one-/two-long-variable checks, bounded multiplicity and Fourier separation of order and integer thresholds are exactly the hypotheses checked in [R5 prime transfer](../../round05/repository/prime-support-transfer.md), with total exponent at most \(5/8-49\delta\). In particular the order cutoff between p and the first remaining prime can be separated by the same finite Fourier comparison; if separated terms forget coprimality between slots, the full sum restores it. For each fixed \(\eta\) the number of prime slots is bounded and all losses are fixed log powers. Prime powers at the output are negligible before normalization by H. Analytic inputs are those cited there, notably [Pascadi Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4) and [Maynard II v1 Prop. 5.2](https://arxiv.org/pdf/2006.07088v1#page=7).

## 3. Main term: comparing actual expectations, not subtracting lower bounds

With \(G(z,v)=e^{-\gamma}f(z/v)/v\), the limiting replacement gain per \(dt\,dv\) is
\[
                 \frac{G(x,v)-G(y,v)}{v(t-v)} .
\]
Indeed the two selected primes give \(1/(\varphi(q)\varphi(p))\) and then harmonic measure \(du\,dv/(uv)\) by Mertens, with Jacobian 1. For the old as well as the new lower sum we require **equality in the limiting main term**, not simply a lower estimate. To see it directly, normalize the main term with its small-prime density, and expand the failed-prefix count as in R13 §§2 and 5. At fixed \(\eta>0\) the failure integrals have last exponent \(>\eta\). Removing this constraint monotonically yields the sum \(\sum_{j\ge1}R_{2j}(s)=1-f(s)\) of R13 (4)–(5), valid for \(s\ge2\). The full survival density is \(e^{-\gamma}/v\); for each failed even prefix the ratio to that density has last-prime multiplier \(v/v_{2j}\). This proves the stated equality, including for the old sums. The small majorant contributes a factor tending to 1 as \(\eta\downarrow0\) at fixed \(\delta\); the lower correction cancels exactly in the change. The failure integrals are bounded by their infinite sum on the compact s-range, so the removal of the cutoff commutes with integration. Take X large first, then the presieve exponent to zero, then distribution slack to zero and the cell refinements. All restrictions can be made by finite boxes; the finitely many equality surfaces have measure zero.

For \(2<y/v<4\), \(G(y,v)=g(y,v)\). For \(x/v>2\), \(G(x,v)\ge g(x,v)\) since \(sF(s)\) is nondecreasing from \(2e^\gamma\). Thus we may restrict to the cells where \(g(x,v)-g(y,v)>0\). The [directed script](parity_budget.py) gives an increase \(>.05675599\) over \(\mathcal L(.265)>.74529544\), proving the first lower bound. To check the script: the lower cell endpoint of v is used in the difference since at fixed \(x>y\) its derivative is \(2(1/(y-v)-1/(x-v))/v>0\). For y use its largest cell value, where \(g(y,v)\) is increasing in y up to \(y/v=4\). For x use the worse endpoint; as a function of x, g has a single maximum and no interior minimum. Divide by the upper bound \(V(T-v)\) for \(v'(t'-v')\) in a cell \([t,T]\times[v,V]\). The logarithm enclosure on [1,2] uses 21 terms of the positive atanh series; powers round down with contraction at most 1/9, costing < 128 units at scale \(10^{14}\) including the geometric tail. Dyadic reduction up to 64 costs <1024 units.

The final upper bound of (1) uses a separate [multiple-mark upper calculation](three-mark-cap.md).
