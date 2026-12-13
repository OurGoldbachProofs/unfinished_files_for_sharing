# Two complementary open upper estimates without auxiliary sieve weights

**Local research pool, not known-true submissions.** The variables below use only ordinary positive integers. An argument proving a weaker joint bound is also useful at the exact combined threshold. This is not a proof of the estimates or of the twin prime conjecture.

## Normalization

Take a fixed nonnegative smooth V compactly supported in \((1,2)\) with integral one; \(X\to\infty\) through integers. Write
\[
 S=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right),\quad H=SX/\log^2X,\quad
 [f,g]=H^{-1}\sum_m V(m/X) f(m)g(m+2).
\]
For integer arguments in range set \(P=1_{\mathbb P}\); let \(T_0=1_{P^->X^{.260}}\), \(C_0=T_0-P\). Define \(F=1_{P^->X^{.154},\ k=1}\) where k counts **different** primes in \((X^{.154},X^{.260}]\) dividing the argument. The marked prime can occur more than once. Such powers are retained in the definition; repetitions have negligible density in ordinary means. Both \(C_0\) and F are supported on composites.

## Y0 · Unmarked pairs with a genuine composite endpoint

Is it true, for every such fixed V, that
\[
         \limsup_{X\to\infty}Y_0\le4,\qquad
 Y_0=[C_0,C_0]+[P,C_0]+[C_0,P]?
\]
Every term has two rough endpoints and contains at least one composite. A one-orientation prime output estimate alone cannot price this sum.

**Attack.** Split \(C_0\) into products of two or three primes. Both are possible, and four are excluded eventually. Separate cases with a single least-factor exponent \(u\in(1/3,.4)\) from the balanced semiprimes where both exponents exceed .4. For opposite-end exclusion, use a parity-sensitive price or an auxiliary count of higher-factor survivors **before** taking absolute values. The [balanced two-factor transfer](../../round19/lead/balanced-axis.md) handles certain one-sided comparison polynomials; for both semiprime endpoints one can instead sum on \(p q-r s=-2\), preserving both divisibility conditions. A useful partial result would price one positive-width part of the real determinant sum with the remaining cost and exact weight stated. Label all tiers where the complementary price still uses a model. Replacing \([C_0,C_0]\) by a product of one-variable means is not a payment.

## Y1 · The one-mark cells and their interaction

Is it true, for every such fixed V, that
\[
 \liminf_{X\to\infty}Y_1\le3,\qquad
 Y_1=\tfrac12([T_0,F]+[F,T_0])+\tfrac14[F,F]?
\]
Notice the quantifier: the first problem asks for an eventual upper bound, this one only for an unbounded subsequence. Two unrelated subsequences would not suffice.

**Attack.** Strip the marked prime p. Outside the repeated-power exception the cofactor must have no prime up to \(X^{.260}\), not just up to p. On the mixed term sum the modulus p against this rough cofactor and the genuine rough condition on its neighbor. On the double mark remove equal p on the two sides since an odd p cannot divide a difference of 2. For unequal p,q, begin on the exact progression intersection and use the saved marked slots from [R16](../../round16/lead/folded-upper.md) only where the residual modulus inequalities pass. A useful partial result is an actual averaged upper estimate uniformly on one fixed two-label rectangle, or a power/log saving on the sum of its nonzero-frequency discrepancies with a full budget for the other cells. Never assign the single-mark \(1/2\) weight to the double-mark cell, and do not assume symmetry under shifting V.

## Joint implication and calibration

Let \(J=T_0+F/2,\ C=J-P,\ c_X=m_X(C)\) using \(m_X(f)=(\log X/X)\sum_jV(j/X)f(j)\). The two sums are disjoint and
\[
                 Y_0+Y_1=[C,C]+[C,P]+[P,C]=[J,J]-[P,P].
\]
Indeed \(J=T(1-k/2)_+\) in [CI-observable §1](../../round20/sieve/CI-observable.md). Its paper reduction gives, without assuming either target,
\[
           [P,P]\ge6.1964\,c_X-3.656347-Y_0-Y_1+o(1).                 \tag{1}
\]
The fourth-step version of [R20](../../round20/correlation/fourth.md) can replace the first two coefficients by 6.18552 and 3.633165, but the split does not need it.

Here is a self-contained lower mass calculation. For \(a=.154,\ b=.260\), let
\[
 B(z)=\begin{cases}\int_1^z\log(t)/(1+t)\,dt & z>1,\\0&z\le1.\end{cases}
\]
By prime harmonic summation and PNT on the final large prime,
\[
 \begin{split}
 c_0&=\lim m_X(C_0)=\log((1-b)/b)+B(1/b-2),\\
 c_1&=\lim m_X(F)/2=
 \frac12\int_a^b\frac{1+\log((1-u-b)/b)+B((1-u)/b-2)}{u(1-u)}\,du .
 \end{split}
\]
For clarity, with remaining total exponent t, a rough quotient may have one, two, or three prime factors. Its density is \(1/t\) times, respectively, \(1\), \(\log((t-b)/b)\) when \(t>2b\), or \(B(t/b-2)\) when \(t>3b\). For two factors integrate \(dv/(v(t-v))\) from b to \(t/2\). For three, fix the least v from b to \(t/3\) and use the same two-factor integral with lower cutoff v; the substitution \(z=t/v-2\) gives the displayed B. Take \(t=1\) for the unmarked part, omitting the prime, or \(t=1-u\) with the extra harmonic increment \(du/u\) for the unique mark. All factors stay above the fixed power \(X^a\). Repeated-factor exceptions cost \(O_a(X^{1-a})\); endpoint strips are negligible by partition into fixed exponent boxes followed by mesh refinement. The smooth prime count has normalization \(\int V=1\).

For a short lower verification use \(\log z\ge2(z-1)/(z+1)\) in \(B(1/b-2)\); this gives \(2\log((1/b-1)/2)+4/(1/b-1)-2\). In the second integral discard B and use 256 right endpoints since both the numerator and \(1/(u(1-u))\) decrease. The directed replay gives
\[
       c_0>1.157,\qquad c_1>.5658,\qquad c_X>1.7228
\]
eventually. Hence a simultaneous \(Y_0+Y_1\le7+o(1)\) would leave \([P,P]>.018\) eventually on that subsequence. This implies infinitely many twin primes as the weights are nonnegative and supported at unbounded m. The exact trade allows larger values in either test when the other is smaller.

For orientation only, separate ordinary means give \(c_0\simeq1.159,\ c_1\simeq.568\). Under product masses the two displayed sums would be approximately \(c_0^2+2c_0\simeq3.66\) and \(2c_1(1+c_0)+c_1^2\simeq2.77\). These values are not upper bounds for shifted correlations. The finite input [M5](finite-interfaces.md) shows why matching selected single-coordinate measurements does not in itself identify the missing mass.
