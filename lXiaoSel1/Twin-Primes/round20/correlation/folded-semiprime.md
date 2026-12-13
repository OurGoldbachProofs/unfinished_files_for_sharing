# R20 · Removing two- and three-label costs from a true semiprime input

**Paper deduction.** We work on \(n=h+2\) with h the actual product of two primes, and count **prime n**. No average over dilations or alternative shifts appears. Only the absolute upper bounds on specific real pieces are improved. Our sufficient condition on the remaining signed term is open.

## 1. Statement

Use \(X<h\le2X,\ L=\log X,\ S=2\prod_{\ell>2}(1-(\ell-1)^{-2})\) over primes, \(H=SX/L^2\). For h the product of two primes let \(u=\log_X P^-(h)\). Denote by \(N(I)\) the number of such h with \(u\in I\) and \(h+2\) prime. Write \(P=N((.44,\infty))\) as in [R19](../../round19/lead/overview.zh.md), and \(M(I)=\int_{I\cap(0,.5)}du/(u(1-u))\).

For any fixed interval \(I\subset(.265,1/3]\) **or** \(I\subset(.4,\infty)\),
\[
 \limsup N(I)/H\le(10/3-\Gamma) M(I),\qquad
 \Gamma=.055563963194215 .                                         \tag{1}
\]
This includes \(P/H<.790474\) eventually. For the core \(I=(.265,.44]\) we obtain
\[
 \limsup N(I)/H
 \le\int_I \frac{2}{d_0(u)}\,\frac{du}{u(1-u)}-.027298
 <2.54994,\qquad
 d_0(u)=\max(.6,\min(1-u,(2+3u)/5)).                                \tag{2}
\]
The old integral is \(2.577235748\ldots\). The central range \(1/3<u\le.4\) is **unchanged** in (2): there we use the single SW exponent u and the two-bin argument of [R6 §2](../../round06/sieve/r6-parity-axis.md), with both the smaller prime and its genuine complementary prime in their boxes. Only the two outer ranges are modified. The PNT gives the quoted mass by integrating one prime and using the other prime's harmonic density; squares and the spill in \(u>.5\) cost \(o(H)\) in the actual prime-output bound (for the spill apply the uniform upper on a fixed neighborhood first, then shrink the neighborhood).

In [R19's notation](../../round19/lead/overview.zh.md), with \(r=.26346,\ q=\log(14/11),\ K>.63528496\), the new cap on P alone gives
\[
      K-(1-r)(10/3-\Gamma-1)q>.23069.
\]
Thus the **same** \(Y_{\rm core}\le .23069+o(1)\) along an unbounded sequence would suffice. This is a directional requirement, not an estimate we prove. In particular, (2) is not an extra amount to add to this threshold. The sum of our two caps is not better than the [old global cap](../../round17/repository/product-refund.md). That global upper cannot be subtracted from a different upper or combined with our savings as if the sieve polynomials were identical.

## 2. Indicator choices on n

Use the small nonnegative upper weight and the large positive Rosser weight on n from [R5 §§2–4](../../round05/repository/prime-support-transfer.md), with limiting level .6 and cutoff .2. The large sieve acts on the odd primes between \(X^\eta\) and \(X^{.2}\); the smaller-prime factor is unchanged. The base upper coefficient tends to \(10/3\). We use [R16's upper expansion](../../round16/lead/folded-upper.md) with weight **1** everywhere, no additional M or E term. The letters \(p>q'>s\) below denote exponents of selected distinct primes **of n**, not of h. All single-prime sums in the argument mean sums over prime divisors.

At \(p<.2\) the first cubic passes, in the interior limit. After selecting p the sign is negative and the remaining tail is a lower sieve on primes with exponent below p. After selecting \(q'<p\) the sign is positive, with an upper tail at residual level \(.6-p-q'\) on primes below \(q'\). Put
\[
        \theta(t)=\min((1+t)/2,1-3t/2).
\]
First replace the latter upper by the upper at residual level \(d_1-p-q'\), where \(d_1=\max(.6,\theta(p+q'))\). Then inside this new tail consider the selected third prime s. Its term is negative with a lower tail at level \(d_1-p-q'-s\) if \(p+q'+3s<d_1\), and otherwise is omitted. Use the best \(d_2\) among
\[
 \begin{array}{rl}
 \theta(p+s)&\text{if }p+s+2q'<\theta(p+s),\\
 \theta(q'+s)&\text{if }q'+s+2p<\theta(q'+s),\\
 \theta(p+q'+s)&\text{always}
 \end{array}
\]
only when \(d_2>B=\max(d_1,p+q'+3s)\); use the new lower tail at \(d_2-p-q'-s\). All comparisons need only be made on compact fixed cells of strict gain. Throughout, these are **alternative bounds for the exact survival indicators**, via the identity that failure is the sum over a dividing prime of survival below it. They do not assume inequalities between different Rosser polynomials. An omitted negative term may be replaced by minus a valid lower bound. The small factor multiplying all of them is nonnegative.

## 3. Distribution for both actual semiprime ranges

Only strict improvements are necessary. For each new term take t to be the exponent sum of the chosen group in \(\theta\). Then
\[
      .2<t<4/15,\qquad x=\theta(t)-t>1/3,\qquad
             2x+t\le1,\quad 2x+5t\le2.
\]
For a rough SW axis of dyadic exponent \(\rho\in[2\epsilon,1/3+\epsilon]\) use the following placement, choosing \(\epsilon>0\) sufficiently small after fixing strict margins. Put the **marked product** in slot 2 of [Pascadi v2, Prop. 4.4 (4.15)](https://arxiv.org/html/2505.00653v2#S4). Put the unmarked primes into slots 1 and 3 of combined exponent at most \(x-50\epsilon\), with slot 1 capacity \(\rho-\epsilon\). The small-prime label of exponent at most \(\epsilon/10\) is appended to slot 1. For the two-label replacement the residual upper tuple has all square-prefix tests by its odd cubic tests. For the third label, first place the unmarked singleton if present: the displayed eligibility conditions are exactly its square tests. The first lower-tail prime has square fitting the residual budget since \(d_2>p+q'+3s\); the others use an even cubic or the preceding even cubic. The standard descending greedy split therefore works. With t at its upper cell end and x reduced accordingly, the two exponent comparisons have slack at least \(98\epsilon\); reduce tail levels as in R16. Valid placements survive bounded dyadic losses. Old terms use [R5 §2.1](../../round05/repository/prime-support-transfer.md), with the same list-label restrictions. In both cases freeze the assignment on each occupied dyadic tuple before separating comparisons exactly by [R2 §4](../../round02/repository/pascadi-upper.md). Marked positions need not be adjacent. Boundedly many prime factors, uniquely ordered within a fixed slot up to a fixed multiplicity, incur only fixed logarithmic-power cost. After recombination the modulus coefficient is bounded (the small part is determined; large factors are distinct and ordered). The residue on h is \(-2\).

The two input regimes must be distinguished.

* On \(.265<u\le1/3\) use the smaller prime **itself** for the SW axis. Its interval satisfies the auxiliary-coprimality SW estimate as in R2 §2. The complementary prime indicator is bounded. This direct argument is not used for \(u>1/3\).
* On \(u>.4\) apply [R19 §§2–4](../../round19/lead/balanced-axis.md) to the two prime factors of h. Interval restrictions follow by subtraction of nested balanced inputs, or its product endpoint cuts. The two HB3 expansions, the power and boundary discards using the recombined modulus weights, and clipping of divisor multiplicities go through unchanged: the modulus sum of the principal absolute kernel is still \(O(L)\), and the progression kernel is still bounded by a constant times \(\tau(h+2)\). If a medium variable occurs, its rough SW verification is R5 §2.3; use the placement above. With no medium variable each original prime gives precisely one long unrestricted axis, the remaining product is \(O(X^{20\epsilon})\), and the only numerical change in R19's rectangular Weil estimate with the two Bonferroni brackets is
\[
 X^{20\epsilon+o(1)}\sum_{d\le X^{5/8}}d^{1/2+o(1)}
             \ll X^{15/16+20\epsilon+o(1)}=o(XL^{-A})
\]
for arbitrary fixed A and sufficiently small fixed \(\epsilon\). The upper approximation errors on the principal side are unchanged since the reciprocal totient sum is still \(O(L)\). The final principal mass is the full semiprime mass on both ranges, because every sieve prime has exponent at most .2.

No distribution estimate for arbitrary moduli of size \(X^{5/8}\) acting directly on two primes is being invoked. All uses of the stronger threshold are for the specified placements, or for the two **unrestricted** long axes.

## 4. Comparison and a genuinely rough composite part

For the same leading input mass \(M(I)H\), write \(U(z,v)=e^{-\gamma}F(z/v)/v,\ G(z,v)=e^{-\gamma}f(z/v)/v\) for the upper and lower limiting tail coefficients, with the standard linear-sieve F,f. As in [R16 §§3–4](../../round16/lead/folded-upper.md), the old tails have their **exact** limiting coefficients by the ordered first-failure integrals, not merely one-sided estimates. At fixed slack use the small and large sieve cutoffs, let X tend to infinity first, then send the large-prime start \(\eta\) to zero and remove the distribution slack on compact cells. One can let the first cutoff approach .2 from below where needed. Remaining nonnegative differences can be dropped. In order, the savings are at least the integrals of
\[
 \begin{split}
 &U(.6-p-q',q')-U(d_1-p-q',q'),\\
 &G(d_2-p-q'-s,s)-G(B-p-q'-s,s)
 \end{split}
\]
over the improving regions against \(\frac{dp\,dq'}{p q'}\) or \(\frac{dp\,dq'\,ds}{p q's}\). The second starts from the **intermediate** \(d_1\), and \(G(2s,s)=0\) covers omitted terms. A subset of the improvements suffices. If some first increases are not taken, using the larger \(d_1\) in the cost of the next change is conservative. The initial positive tail satisfies \(.6-p-q'>q'\), so the indicated upper formula is always in its ordinary range.

There is a concrete nonprime contribution in the second line. On cells with \(p+q'+3s>d_1\) an old negative term was omitted. There, use the minorant for absence below s on n including the small primes: in addition to the small upper times the large lower, add the small lower minus the small upper as in R5 §3. The latter has zero limiting cost in the cutoff limits there and the same modulus placement with no large tail. It follows that the harmonic contribution certified on those cells also lower bounds the number of genuine triples of labels in composite n for which s is the **actual least** prime exponent. This is not a second subtraction. To bound multiplicity, \(p,q'<.2,\ p+q'+3s>.6\) imply \(s>1/15\); the total number of prime factors of n is at most \(2+(1+o(1)-p-q')/s<11\) on each compact strict cell. There is just one least prime and at most \({9\choose 2}=36\) choices for the other two. Thus in the balanced sample \(u>.44\), more than \(.00002749H\) **distinct h** have a genuine composite \(n=h+2\) in these cells. They are not counted in P.

## 5. Directed replay

[fold_check.py](fold_check.py) is adapted from R16's prefix certificate; use Python 3 and NumPy with assertions enabled. The mesh \(R=3000\) uses exponents in \(1/R\) and levels in \(1/(2R)\). Only \(p<.2\) is used, with weight 1. The upper derivative slope and lower derivative slope prices are the R16 §4 thousandths profiles. For example with old total upper bound b, new total lower bound d, selected sum t and last exponent v, the per-box lower uses
\[
  2\sum_i(c_i-c_{i+1})
   \left(\frac1{b-t}-\frac1{\min(d-t,s_i v)}\right)_+ .
\]
All entries use the adverse endpoints: t and v lower, harmonic denominators upper, all eligibility tests with strict upper left sides against lower right sides. For the third term the bound on b already includes both the upper \(\theta(p+q')\) and upper first-omission threshold. The extra subtotal requires the lower omission threshold to exceed even the upper intermediate choice. Slope prices are rational via the positive atanh series with geometric upper remainder. Reciprocal terms and harmonic charges round down; integer slice bounds are checked, with outer totals accumulated as Python integers.

The first and second lower totals, in units \(10^{-15}\), are respectively \(10182458782883\) and \(45381504411332\), of which \(4104147936710\) in the second are from the newly inserted triples. This proves (1) and the distinct-row lower estimate after dividing that subtotal by 36 and multiplying by \(\log(14/11)\). For (2) the beneficiary mass is \(\log(147/106)+\log(33/28)\). The remaining two antiderivatives of \(2/(u(1-u)d_0(u))\), in order on \(1/3<u\le3/8\) and \(3/8<u\le.4\), are
\[
 5\log u-2\log(1-u)-3\log(2+3u),\qquad
 2\log(u/(1-u))+2/(1-u).
\]
The directed numbers are \(.0272983830859\ldots\) saved, core \(<2.54994\), balanced \(<.790474\) and signed comparison budget \(>.23069\). These are bounds, not observed densities and not a solution of the remaining comparison.
