# R16 · Nonadjacent marked factors improve the true .265 rough floor past .856

**Paper deduction for independent review.** Use [R15 two-mark gate](../../round15/lead/two-mark-gate.md) at \(a=.265\), including the stated R2/R5/R6 inputs and the **old** R15 signed main term. This note alters its minorant, without claiming that any parity estimate on the primes is known. No new distribution theorem is assumed; the change is to group the **first and third**, or **second and third**, selected primes into a modulus slot. The numerical comparison uses positive lower sums, not extrapolation.

Let \(X<m\le2X,\ m+2\) prime, \(P^-(m)>X^{.265},\ L=\log X,\ H=\mathfrak S X/L^2\). Denote the total by \(T\), the sum of \((-1)^{\Omega(m)}\) by D, and the two-prime pair count by B as in R15. The claims, with limits taken through integer X, are
\[
 \liminf T/H>.85616,\qquad \liminf (D+2B)/H>.21611.              \tag{1}
\]
Hence **if** \(D\le .25T\) on unbounded X, then \(B/H\ge .001039+o(1)\) there. Indeed \(B=(T-D)/2-C_3\) and [the R6 upper bound](../../round06/sieve/r6-parity-axis.md) gives \(\limsup C_3/H<.320021\); also \(D+2B=T-2C_3\). Equivalently the sufficient gate allows up to \(5/8\) of the genuine rough hits at \(\Omega=2\). Its premise remains unproved. This is a relaxed target, not an upper bound on D.

## 1. Which terms can change?

Write
\[
 r(t)=\min((1-t)/2,1-5t/2),\quad
 \theta(t)=t+r(t)=\min((1+t)/2,1-3t/2),\quad
 B_0(u)=\max(4/7,\theta(u)).
\]
Here \(u>v>w\) are the logarithms to base X of three distinct **selected** descending primes \(q,p,h\) of m in the R15 expansion. They need not be the actual largest or smallest prime factors. The small-prime factor \(U_0\) and correction \(L_0-U_0\), and the strict cell/slack conventions, are exactly those of R15.

In the initial lower polynomial on \(q\le X^{1/7}\), the pair \(q,p\) passes if \(u+3v<4/7\) with slack. In the subtracted upper polynomial for \(1/7<u\le .265\), the pair enters if \(3v<r(u)\) with slack: \(v<u\) and that inequality put p inside the chosen cutoff. Both cases give the same criterion \(u+3v<B_0(u)\), since \(\theta(u)\ge4/7\) for \(1/7\le u\le .265\). In either case its sign in the lower expression is positive. Denote by \(d_0\) the limiting **total** level of the residual lower polynomial plus \(u+v\), after the R15 improvement. Then
\[
 B_0(u)\le d_0\le b_0(u,v):=\max(B_0(u),\theta(u+v)).             \tag{2}
\]
In fact \(d_0=B_0(u)\) on the untouched cells and \(d_0=\theta(u+v)\) on upgraded ones, in the vanishing-mesh and zero-slack limit. The R15 finite certificate can be interpreted as integrating over its selected union of cells **after refinement**; no constant is earned from an unselected cell in that certificate. It is therefore valid to refine simultaneously with the present selection. No pair omitted for failure of the original test is added here.

Expand this lower tail by its first prime h, above the presieve cutoff and strictly below p. Exactly as a polynomial, it is
\[
              1-\sum_{h} A^+_{d_0-u-v-w}(\text{primes below }h)
\]
at the limiting exponents: shifting the even prefix tests one step leaves the ordinary upper tests at odd indices. For finite choices use the actual remaining level, not its limit. Since \(u+3v<B_0(u)\) and \(w<v\), the old exponent \(d_0-u-v-w>w\). The exact no-hit indicator is \(1-\sum_h 1_{\text{no prime below }h}\) over eligible divisors h, so each upper tail may be replaced separately by any valid upper bound. The resulting lower tail is still a minorant. This logic is pointwise, not a claim that the polynomial decreases monotonically in its level. Multiplication by \(U_0\ge0\) preserves the direction and the correction is unchanged.

## 2. New analytic routing

Set \(S_3=u+v+w\). We may take the new total exponent \(d_1\) to be either
\[
 \theta(u+w),\qquad
 \text{or }\theta(v+w)\ \text{ if }\ 2u+v+w<\theta(v+w).            \tag{3}
\]
Use (3) only where \(d_1>b_0(u,v)\), with uniform slack on fixed cells. This implies that the marked product exponent t is in \((1/7,2/7)\). The upper tail now has level exponent \(d_1-S_3\), primes strictly below h. For finite cells freeze an interior admissible lower value of this level (the minimum on the box less \(50\delta\)), keeping fixed positive margins first; use mesh refinement and the limits of R15.

Take the two marked primes of (3) in the same slot. Let b denote the unmarked member of \(u,v\) (respectively v or u). The unmarked list consists of that member followed by the descending upper Rosser tuple. It satisfies the square-prefix inequalities with total budget \(r(t)=d_1-t\):
* For the first item \(2b<r(t)\). In the first case \(u+w+2v<u+3v<B_0(u)<d_1\); in the second it is the displayed extra test.
* For the rest the ordinary upper cubic tests at odd positions among the **tail** primes imply all square tests there. Adding b to each prefix gives a bound \(b+(d_1-S_3)=r(t)\). The same inequalities hold with slack at the actual reduced level. For cells use the upper endpoint of t for the capacity \(r\), and the upper endpoint of b as well when reducing the tail level.

Thus the unmarked list can be greedily packed into two slots of any prescribed capacities summing to \(r(t)\) in exponent units (with the same reduction for slack). Apply [R5 slot switch](../../round05/repository/marked-upper-swap.md) as in [R15 §2](../../round15/lead/two-mark-gate.md). To be explicit: for medium input \(N=X^\rho,\ 2\delta\le\rho\le1/3+\delta\), put \(x=r(t)\) at the upper t edge. If \(\rho\le x-10\delta\), put the marked product in slot 2 and split the rest between exponent capacities \(\min(\rho-\delta,x-50\delta)\) in slot 1 and the complement to \(x-50\delta\) in slot 3. The tests use \(2x+t\le1,\ 2x+5t\le2\). Otherwise \(t>1/4\): put the marked product in slot 1 and split the rest between capacities \(\rho-\delta-t,\ t+x-\rho-49\delta\) in slots 1 and 2. These are positive by \(t<x,\ t+x>4/7\) on compact cells. The remaining two tests use \(\rho+t+x-49\delta<1,\ 5(t+x)-3\rho-245\delta<2\). Append the presieve component in slot 1. This verifies the actual [Pascadi v2 Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4) tests, including for \(1/7<t<.175\), where the earlier example band did not start. At every t the total level is at most \(5/8\) before reductions.

The order \(q>p>h\), the first-tail cutoff, old tests, and dyadic cells are finite separated comparisons by the method of [R5 §§2.1–2.4](../../round05/repository/prime-support-transfer.md). Nonadjacent marking does not make the slot coefficients functions of the other slots: use individual Fourier-separated prime factors, then group. Each marked product has one descending factorization and any full list after separation has at worst a bounded factorial multiplicity for fixed presieve exponent. One- and two-long-axis cases are unchanged, as are the SW and endpoint arguments in that proof. The original terms with third-prime cells selected are also admissible by the old BFI or marked routing, since selecting a cell only imposes an additional interval restriction at a specified position. There is no assumption of prime distribution to arbitrary coefficients at the enlarged level.

## 3. Incremental area

Write
\[
 U(z,w)=\frac{e^{-\gamma}}{w}F(z/w).
\]
The actual limiting main term of an upper tail at level z through prime exponent w is **equal** to this coefficient in H units. Indeed the odd first-failure version of [R13 §5](../../round13/sieve/rosser-sign.md) at \(s=z/w\ge1\) has relative excess over true survival
\[
 (3/s-1)_++\int_0^{\min(1,s/3)}
         h(s/t-1)\frac{dt}{t^2}
   =(3/s-1)_++\frac1s\int_{\max(2,s-1)}^\infty h(r)\,dr
   =F(s)-1,
\]
where \(h=1-f\) in R13 notation. The single failed prime gives the first term; after a successful first prime the remaining failure index is even. The last equality follows from R13 (5), using \(3(F(3)-1)=2e^\gamma-3\). These are limits after removal of the presieve exponent, by monotone convergence of the first-failure sums. The normalization by odd primes, the factor \(U_0\) tending to its small-prime density and the order of limits are as in R15. All selected primes are distinct and absent from the residual tail, so the harmonic measure is \(du\,dv\,dw/(uvw)\), with no symmetry divisor.

The main term gain per unit of this measure is therefore
\[
 U(d_0-S_3,w)-U(d_1-S_3,w)
 \ \ge\ U(b_0-S_3,w)-U(d_1-S_3,w) .                           \tag{4}
\]
Indeed F is nonincreasing: it is \(2e^\gamma/s\) through 3 and \(sF'=f(s-1)-F(s)\le0\) thereafter. For \(z/w=s\in[1,3]\), \(-\partial_z U=2/z^2\); for \(3\le s\le4\),
\[
 -\partial_z U(z,w)
 =\frac{2}{z^2}\left(1+\int_0^{s-3}\frac{\log(1+t)}{2+t}\,dt
                       -\frac{s}{s-1}\log(s-2)\right).
\]
The final subtracted function increases on \([3,4]\) by differentiation. Consequently \(-\partial_z U\ge(2/z^2)c_i\) up to \(s_i=3+i/5,\ i=0,\ldots,5\), with \(c=(1,.730,.522,.349,.200,.075)\), using the rational log check below. Put \(c_6=0\). A lower bound for (4) on the selected cells is
\[
 \sum_{i=0}^5 2(c_i-c_{i+1})
  \left(\frac1{b_0-S_3}-\frac1{\min(d_1-S_3,s_i w)}\right)_+.      \tag{5}
\]
This uses the full deeper level in (3), not an upper bound for a sieve at a different cutoff.

## 4. Directed verification

Run **py -3 -B third_check.py**, [script](third_check.py) SHA-256 578909769E7F2D510E08BE26D778EED0838921EE3B1DBF76D4393536FD364E05. The computation is integral except for a diagnostic print. The five log lower-slope comparisons use 15 terms of the rational atanh series and a geometric upper bound for the remainder. For mesh \(1/R\) and a cell \([u,U]\times[v,V]\times[w,W]\), the script uses
\[
 \theta_{\min}(t,T)=\min((1+t)/2,1-3T/2),\qquad
 \theta_{\max}(t,T)=\min(5/8,(1+T)/2,1-3t/2)
\]
for a range \([t,T]\). Keep only strict descending and original-pass cells. Take the upper \(b_0\) and the better certified lower \(d_1\), admitting the second choice only with the extra square test at the unfavorable endpoints. In (5) take \(S_3\) at the lower sum of exponents and w at the lower edge: with the two levels fixed, the expression is the positive part of the minimum of \(1/(b_0-S_3)-1/(d_1-S_3)\) and \(1/(b_0-S_3)-1/(s_i w)\), both increasing in \(S_3\). Divide by \(UVW\) and multiply by the volume, canceling the mesh scale. Reciprocal arithmetic is rounded downward for the positive term, upward for the negative. The integer ranges and per-slice sums are checked against 64-bit limits; slice totals accumulate as Python integers. The strict guard margins make the proof valid after any further refinement and vanishing distribution slacks. Omitting boundary cells and potential gains outside the tested box only reduces the certified gain.

With \(R=2800\) this sums 3,057,056 cells with nonzero candidate coverage and certifies
\[
           \text{increment}\ge 541189649630132/10^{16}>.05411896 .
\]
Adding the separate R15 baseline \(>.80205\) proves (1). No comparison models are used to evaluate the gain. An unknown upper bound on the actual signed prime hit sum is still necessary.
