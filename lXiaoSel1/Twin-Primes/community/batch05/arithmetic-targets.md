# Two measured lower estimates on genuine integers

**Local research questions, not proved estimates.** The reduction and model checks are separate from the open lower bounds. No extrapolation from a finite prime table is made.

## 1. Common definitions

Take positive integers \(X\to\infty\), a fixed smooth nonnegative function V compactly supported in \((1,2)\) of integral one, and write
\[
 H=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)\frac X{\log^2X},
 \quad [f,g]=\frac1H\sum_{m\ge1}V(m/X)f(m)g(m+2),
 \quad m_X(f)=\frac{\log X}X\sum_{m\ge1}V(m/X) f(m).
\]
Use prime factors of a positive integer n; an exponent in this note is \(\log_X p\), not the multiplicity of p. Write \(a=.144,\ b=.272\). A mark is a **distinct** prime factor with exponent in \((a,b]\). Put \(P=1_{\mathbb P}\), \(T=1_{P^->X^a}\) (least prime), \(k=\#\{\text{marks}\}\) and
\[
       C=T1_{\rm composite}(1-k/2)_+,\qquad
       t(u)=\begin{cases}.6-u &u\le.2,\\
                    \min((1-u)/2,1-5u/2)&u>.2 .\end{cases}
\]
All unsupported counts below, including on \(n=1\), are zero.

## ZZ

For each mark of exponent u count tuples of **distinct** lower prime factors of n with descending exponents \(a\ge r_1>\cdots>r_j\), \(j=2\) or 4. Require that the final prime is the least prime of n and that
\[
       \sum_{i\le j} r_i+2r_j\ \ge\ t(u).
\]
At length four require also \(r_1+3.1r_2<t(u)\). This is a sum over all eligible choices, not existence, and does not require that these are all small factors. Let L be this total over marks and put \(Z=C+L/2\). Thus Z is nonnegative and supported entirely on composites. The two summands have disjoint support.

**Question.** For every V as above, does \(\limsup[Z,Z]\ge3.53\)?

**Attack.** Retain the last prime and its exclusion of smaller primes. Separate a pair of measured least primes \(p,q\). They are distinct because a common odd prime cannot divide the shift 2. Keep the real determinant equation \(p s-q r=-2\) before summing over the cofactor cells. Compare the contribution from opposite factor parities with the component from two even factorizations. The latter is essential to distinguish some continuous models (§5). A meaningful partial payment specifies an actual normalized lower bound for a disjoint family of these configurations and a remaining required mass. For example, the two-prime/two-prime term in C retains both primality checks on the long factors. A bound on a different shift, or a product of separate one-variable counts, is not payment. Either endpoint may contain several witnesses; a proof replacing their count by a smaller disjoint count must still recover the required constant.

## PF

Let F indicate a squarefree product of exactly four primes with three marks and one prime above \(X^b\). In particular the three marks are unordered. Use the same normalization, with **both** orientations.

**Question.** For every V as above, does \(\liminf([P,F]+[F,P])\ge .18\)?

**Attack.** On the F side sum first over \(a<x<y<z\le b\), \(x+y+z<1-b\), keeping the complementary prime and the prime at shift \(+2\) or \(-2\). At fixed three primes the complementary primality and the shifted primality are still dependent. A route via lower sieve weights can switch the first incomplete small-factor condition to the opposite side; record exactly which failed prefixes are subtracted. A route using dispersion may retain one true prime axis and average over the other two in short logarithmic boxes. A nonzero lower term on a fixed box, after all its negative corrections, is useful even below .18. Neither an upper bound alone nor a von Mangoldt weight without undoing its logarithms proves this question.

## 2. Implication for actual primes

Set \(K=T(1-k/2),\ E=T(k/2-1)_+\). On the full dyadic range \(K+E=P+C\), and \(E\ge F/2\). Use **only** the starting coefficient of [R26 §§1–3](../../round26/lead/two-slots.md), with none of its second, third, fourth or adaptive gains. The omitted improvements may change the pointwise residual. We need the unmodified W here. Keep its true small presieve \(I_\eta=1_{P^->X^\eta}\), followed by the positive Rosser list through a at level .6 less slack, minus half the sum over marks u of the negative Rosser lists through a at level t(u) less slack. Each list only uses primes above \(X^\eta\). A positive list is an upper for survival, a negative list a lower, not necessarily a nonnegative number. The [CI definition](../../round20/sieve/CI-folded.md) uses \(x-50\delta\) after freezing the endpoints of the detached first label; the [two placements](../../round26/lead/two-slots.md#2-placement-when-the-remaining-level-drops-below-one-third) apply on the enlarged band. In particular choose a common sufficiently fine partition and the fixed small slack and presieve cutoff so that the actual residual level \(\tilde t(u)\) obeys
\[
         t(u)-.003<\tilde t(u)\le t(u)
\]
on every marked cell. The alternate detached formula just *below* .2 costs at most half the width of its strip; the lower cell envelopes and reductions can all satisfy this requirement.

Then \(R=W+E-P\ge Z\ge0\). Indeed for an indicated mark, the difference of the genuine lower-prime survival and the negative list counts failed even prefixes ending at the least eligible prime, by [R13 §2](../../round13/sieve/rosser-sign.md). Explicitly, every omitted divisor subset has a unique first failure at even j and positive prefix sign. Summation over subsets of the remaining strictly smaller prime divisors gives zero if there are any and one otherwise. This holds also with repeated prime factors in n. Every witness in ZZ contributes to the difference:

* At length two \(r_2\ge(t(u)-r_1)/3\ge .176/3\).
* At length four \(r_2\ge(t(u)-r_1)/5\ge .0352\); the earlier test \(r_1+3r_2<t(u)-.00352\) still passes at the reduced level, and \(3r_4>1.1r_2\) follows from the final failure and \(r_3<r_2\).

Thus the least factor exceeds \(X^{.01}\) and passes the common small presieve. In either case the last test still fails after decreasing its level. A witness contributes exactly \(1/2\) before any other nonnegative error. The positive list contributes a further nonnegative surplus. On T there are no such failures and R equals C; below the small presieve every term is zero. This proves the comparison without estimating a moving first-failure boundary.

Write \(g=m_X(W),\ e=m_X(E),\ p=m_X(P)\). The same separate transfers as in [R26 §2](../../round26/lead/two-slots.md) apply to this unmodified W and each of \(P,E,W\); prime input is included by [CI §3](../../round20/sieve/CI-folded.md). In particular \(g\ge p-e\). Use the order of limits in those results: first X at fixed auxiliary choices, then presieve accuracy, level slack, and finally the interior cell and strip limits. We have
\[
 \begin{split}
 [P,P]&=2g(p-e)-g^2-[E,E]+[R,R]+[P,E]+[E,P]+\mathrm{err}\\
      &\ge [Z,Z]+\tfrac12([P,F]+[F,P])-3.6099879500324+\mathrm{err}' .       \tag{1}
 \end{split}
\]
The last line means the liminf of the left side minus the two measurements plus the constant is nonnegative. Indeed \(p\to1\), and replacing g by its upper is conservative since \(2g(p-e)-g^2\) is decreasing for \(g\ge p-e\). For the single mass use \(e\le.06404624+o(1)\); for g take \(G=3.049255\) **before** changes as in [detached.py](../../round26/lead/detached.py), \(3.95625339067467-1.81399809991978/2<G\). The [wide prefix cap](prefix-wide.md) yields \([E,E]\le .019955259905+o(1)\). Thus the debit is \(G(G+2\cdot.06404624-2)+.019955259905\). The measurements have no auxiliary parameters, so the same inequality applies to their subsequences.

The limsup in ZZ and the liminf in PF work together for any *one common V*. They would give \(\limsup [P,P]\ge .0100120499676\). This is a conditional implication, not evidence that either lower estimate holds. Any pair of one-sided prices with sum (counting half of PF) strictly above the debit also suffices. In contrast, replacing just ZZ by its C component at the same price leaves the independent comparison below target (§5).

## 3. Single-factorization calibration

For ordinary single-integer masses the prime number theorem and harmonic prime summation give the unordered density on exponents of sum one, with measure \(\prod_i du_i/u_i\) after eliminating one coordinate (keep its reciprocal), divided by the factorial within each identical band. This use of one-variable asymptotics is not a formula for a shifted pair.

For clarity, the bounded-factor regions used here have every part above .01. Cut all but the final prime into fixed exponent boxes; on each compact interior the PNT for the last prime, followed by prime harmonic summation in the other variables, gives that density. The smooth weight has mass one, so it disappears. Exterior cells at the piecewise smooth boundaries have vanishing volume as the boxes shrink. Repeated factors on this support cost \(O(X^{.99})\) integers even by summing the square-divisibility bounds, and all witness counts are bounded independently of X. In particular these arguments give the same single masses in the continuous log-partition model of [R17](../../round17/correlation/finite-cycles.md).

With \(f_{j,l}\) the density for j marks and l primes above the band, the recurrence in [the three-band calculation](prefix-debit.md#3-three-colour-recurrence-and-directed-replay) with just two bands gives, at endpoint 1,
\[
 c_{\rm even}=f_{0,2}+(f_{1,1}+f_{1,3})/2,\quad
 c_{\rm odd}=f_{0,3}+f_{1,2}/2,\quad f=m(F)=f_{3,1}.
\]
The parity refers to the full number of factors. With \(c=c_{\rm even}+c_{\rm odd}\) we get
\[
  .33945<c_{\rm odd}<.33948,\quad 1.38372<c_{\rm even}<1.38375,\quad
  1.72318<c<1.72323,\quad .10639<f<.10642.                                 \tag{2}
\]
The directed check below establishes all comparisons.

## 4. The mass of counted witnesses

Write \(s=t(u)/a\in[20/9,19/6]\). For a given marked prime and ordered lower primes, let \(z=1-u-\sum r_i\). The remaining unlabelled factorization must have all factors above \(r_j\) in exponent up to null boundaries. Its density is \(\omega(z/r_j)/r_j\), where \(\omega\) is Buchstab's function: cancellation of one reciprocal as in the density recurrence gives \(w\omega(w)=1+\int_1^{w-1}\omega(v)\,dv\) for \(w\ge1\), with empty integral zero. No factorial multiplies the distinguished choices; the measure remaining at any list contains precisely all unselected factors, and different choices in one integer are meant to be counted.

At length two \(z/r_2\ge(1-b-2a)/a>3\). At length four \(r_2<t(u)/4\le .114\) and \(\sum r_i<t(u)\), so \(z/r_4>(1-u-t(u))/.114\ge.375/.114>3\). We can therefore use \(.55\le\omega(w)\le .60\). Indeed \((1+\log(w-1))/w\) on \([2,3]\) lies above .5, above .55 on \([2.5,3]\) by concavity of the numerator and the endpoint checks, and below .6 by the log tangent at \(5/3\). For \(3\le w\le3.5\), \(w\omega(w)\ge1+\log2+(w-3)/2>.55w\). The two bounds then propagate by integration of \((w\omega(w))'=\omega(w-1)\).

Replace the Buchstab factor by 1 temporarily, keeping \(1/r_j\). The two-lower-prime integral at fixed u is \(j_2(s)/a\), where
\[
 j_2(s)= 1+\frac{3\log(3/(s-1))-4}{s}\quad (2\le s\le4),\qquad j_2(s)=0 \ (s>4).
\]
Indeed integrate \(dr_2/r_2^2\) from \((t-r_1)/3\) to \(r_1\), then \(dr_1/r_1\) from \(t/4\) to a. For four lower primes use \(v=(t-r_1)/r_2-1\). The last pair has the same integral with cutoff \(r_2\) and level \(t-r_1-r_2\), namely \(j_2(v)/r_2\). The earlier test is \(v>2.1\). Integrating \(dr_1/(r_1(t-r_1))\) from \(t/(v+2)\) to a gives the exact four-prime integral \(j_4(s)/a\), with
\[
   j_4(s)=\frac1s\int_{2.1}^4 j_2(v)\log\frac{1+v}{s-1}\,dv .
\]
All such lower endpoints are below a since \(s<4.1\). Both kernels are nonnegative and nonincreasing on our range (differentiate \(j_2\), then inspect the integral). The single mass \(d=m(L/2)\) is thus between .55 and .60 times
\[
               \frac1{2a}\int_a^b \frac{j_2(t(u)/a)+j_4(t(u)/a)}{u}\,du.
\]
The directed endpoints give \(.22762<d<.24975\). This choice of two and four is not a numerical estimate of all longer failures.

## 5. Model comparison, not observed frequencies

Under the independent log-partition comparison \([Z,Z]_{\rm ind}=(c+d)^2>3.8056\) and \(([P,F]+[F,P])_{\rm ind}=2f>.21279\). Compare \(c^2<2.970\): retaining **only** C at the same 3.53 threshold would fail this basic calibration.

Use also the continuous coupling \(\nu_0=(1-g(U)g(V))\,d\mu(U)d\mu(V)\) from [R17 §§1–3](../../round17/correlation/finite-cycles.md), at cutoff \(1/500000\), where \(\mu\) is the single log-partition density, \(g(\mathrm{prime})=-1\), \(|g|\le1\). It gives zero mass to a pair of primes and matches the stated selected-part projections through .92, not every conceivable arithmetic test. On C and F the defect of g from ordinary factor parity \((-1)^\Omega\) is below \(10^{-12}\): the same proof as its (4) bounds it by
\[
 (4\cdot.856^{500}+5\cdot10^{-16}+2\cdot10^{-15}(2.12)^4)/.60.
\]
Indeed all parts exceed .144 and there are at most four. Use **only** \(|g|\le1\) on the witness portion. Then
\[
 [Z,Z]_0\le (c+d)^2-(c_{\rm even}-c_{\rm odd}-10^{-12}c-d)^2<3.262,
 \qquad ([P,F]+[F,P])_0\ge 2(2-10^{-12})f>.42558 .
\]
The squared lower inside is positive. Thus this model passes PF and fails ZZ. This locates the serious parity demand; it does not prove the easier-looking PF, or rule out either question on integers.

## 6. Reproduction and distinctions

Run calibrate.py with Python 3 and NumPy, assertions enabled. The two-band recurrence uses cells of length \(1/200000\) and density units \(10^{-10}\); the upper uses the union of predecessor cells and the lower the common intersection (discard the two outer cells in the union). At exact total one the last integral is aligned to cells. Only \(j,l\le3\) and lengths through four are needed, including predecessors. The last reciprocal is bounded outwards on each cell. Predecessors each have cumulative sum at most \(90N\cdot10^{10}\) so adding two and the rounding offset fits signed 64-bit arithmetic.

For the witness integrals use mesh \(1/4000\) and bound \(\int j_2(v)\,dv\) and \(\int j_2(v)\log(1+v)\,dv\) separately. Pair opposite endpoints for the decreasing kernel and increasing logarithm. Subtract the upper first integral times \(\log(s-1)\) for the lower bound in \(j_4\), and conversely. At the outer integral use monotonicity of \(1/u\) and the opposite monotonicity of \(j_i(t(u)/a)\). Log bounds are the positive odd atanh expansion through degree 41 after repeated halving to a ratio in \([1,2]\), with the ratio of consecutive powers at most \(1/9\). Scale \(10^{14}\) and use the geometric upper tail. Printed decimals are diagnostic; the assertions compare exact rationals. The constants for the **arithmetic reduction** also require the independently separate R26 and prefix inputs cited above.

Unlike [Y0 and Y1](../batch03/arithmetic-targets.md), ZZ asks for a **lower** bound without any prime endpoint, and includes the even-failure events below the old least-prime cutoff. PF isolates exact four-factor inputs excluded from both earlier questions at these specific cutoffs whenever all three marks lie below .260, a positive-volume subregion; it is not a new threshold for the union in Y0 or Y1. The split is by different arithmetic supports, not by changing parameters of the same statistic.
