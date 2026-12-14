# R112 | Independent corner audit, price enclosure, and lost-tag witness

**Result:** scoped arithmetic pass for the single R111 centerable rectangle;
global signed-bound HOLD. The factor-two upper price and any II×II net
price are not implied. Nothing here verifies Maynard's theorem or gives
a twin-prime lower bound. See [lock](recompute-lock.md), original
pre-run SHA 5FF0D838, additive finite extension CC1442B0.

## 1. Consumer and first excluded step

Source [attack-external01.md](../brainstorm-r111/attack-external01.md)
41C76456. On the original h=+2 true sample retain
pqu+2=rs with all five factors prime, p<q, r<s, X<pqu<=2X, weight
2(log r/log(pqu+2)) W/H. Do not replace the finite weight by 2 x_r.
The region of this check is

$$
 .218<x_p<.220,\quad .238<x_q<.240,\quad .20<x_r<.25.
$$

The successful product-side slot also requires .098<x_{m_1}<.100 and
independent coefficients. It does not make m1 a newly sampled prime
factor of u. The shifted congruence, after a right-hand HB split,
is -2 mod rd. For h=-2 change it to +2 and re-run separately, without
a combined sample. In all HB centers the unit principal
1_{(pqm_1m_2,rd)=1}/phi(rd) must remain. No exclusion of small shared
primes by an analogy with the original true pqu rows is allowed.

## 2. Exact worst corners, independent of any frequency

Use eps=.001, k=x_q+x_{m1}, ell=x_p, rho=x_r, sigma=rho+delta,
delta=x_d. For each non-strict closure, take the cap on sigma from each
of the source's four inequalities, plus the global modulus ceiling.
The following are exact and were obtained by endpoint enumeration in
[recompute112-corners.py](recompute112-corners.py) 37FE103E. The strict
cap is the minimum of all rows; a value equal to this supremum is
**not** a uniform positive-margin choice.

|cap formula|lowest cap over original p,q,m1 closure|sigma margin at .550|worst face (p,q,m1)|
|:--|--:|--:|:--|
|k+ell-eps|.553|.003|(.218,.238,.098)|
|1-2eps-k|.658|.108|(any,.240,.100)|
|7(153/224-10eps-k-ell)|.79125|.24125|(.220,.240,.100)|
|57/32-10eps-4ell-k|.55125|.00125|(.220,.240,.100)|
|.7-eps|.699|.149|any|

The third row is an equivalent cap on **sigma**; in the original
third left-hand expression the gap at .550 is .24125/7=.034464285714....
K,L',M all meet their positive power floors, with x_{m2} in
(.440,.446)+O(1/log X). Every **fixed** sigma limit below .55125 can
be made robust to dyadic scale constants by taking X large; .550
is the original safe choice. At fixed .550 the limiting common eps
is .001125, again a supremum not a strict boundary allowance.

Consequences for the original r-box:

* Generic half-level is the pointwise strict delta<.5-rho, and the
  common limit .25 is not a fixed-margin guarantee.
* The successfully conditioned slot with sigma<=.550 buys pointwise
  delta<=.550-rho, hence common delta<=.300. Optimizing just the
  displayed constraints for that slot gives common delta<.30125,
  not a global sieve level on n+2 or an assertion on remaining slots.
* At the supplied center p=.219, q=.239, m1=.099, rho=.225,
  delta=.324, sigma=.549. The five margins in their original units
  are .007, .111, 1053/28000, .00825, .150. At **this point** the
  first constraint is active first at sigma=.556; the fourth ceiling
  there is .55725. Do not use the center margin as the whole-box margin.
* If delta is fixed at .324 and rho is allowed across the **old full
  r-box**, sigma approaches .574. This overshoots the robust cap by
  .02275; on the old full p,q,m1 box the full-margin r ceiling with
  that fixed delta is rho<.22725 (rho<=.226 under the .550 safe cap).
  A rectangular d-range not cut by rho cannot use a bound on the center.

For the preselected .0005 radius on each of the 13 HB exponent coordinates,
the six left inner legs remain below the HB mu cutoff where needed, and
so do the two relevant right mu legs. Aggregation gives
p in [.2185,.2195], q in [.2385,.2395], m1 in [.098,.100],
rho in [.2245,.2255], delta in [.3225,.3255], hence worst sigma=.551.
The binding fourth cap on this smaller box is .55375, giving exact
uniform margin .00275 (first cap .554, second .6585, third .79825,
global .699). An initial test assertion guessed the old .00125 by
analogy; it failed, and the fixed inputs/endpoint values were unchanged.
This check does **not** mean the full exponent rectangle satisfies
the dyad: the total left varies in [.996,1.004], the right in
[.9975,1.0025]. Limits require sum=1 on both sides; finite product
constraints are separate. The center lies in the relative interior of
those constrained slices. No measure on a missing II×II branch has been
inferred from the 13-dimensional ambient rectangle.

## 3. Same-box price (not a second credit)

Independently evaluated the original rectangle with the unchanged G
envelope. Split each p,q coordinate into 32 equal cells and into an
independent preassigned 25-cell mesh. For each cell use the lower and
upper simultaneous corners for W; this is valid because G is increasing
and concave with G(0)=0, hence G(x)+G(y)-G(x+y) is nonnegative and
coordinatewise increasing. The denominator xy(1-x-y) separately
increases in both coordinates on this box. Directed reconstruction
from LD52 is imported from R111's independent script, not the original
external-precheck's coarse W<=4 bound. Sum every cell at integer
scale 10^27. The log constants are directed atanh bounds:

$$
 2\log(16/15)\in[.129077042275142343345847,\,
                 .129077042275142343345848],
$$
$$
 4\log(6/5)\in[.729286227175818504846872,\,
                .729286227175818504846873].
$$

If importing the exact earlier full-T main term and the earlier
right-semiprime two-root cap:

|mesh|I0 lower|I0 upper|A_B lower|A_B upper|limsup L_B upper|
|--:|--:|--:|--:|--:|--:|
|32|.000069498347788671414501|.000069560820787910159737|.000008970641175570885563|.000008978705005534680018|.000050729748551668247117|
|25|.000069489605814656359494|.000069569571254707012920|.000008969512787421376112|.000008979834489907344665|.000050736130146584551444|

The ratio of the two constant multipliers is in
[5.650007269466728752621409,5.650007269466728752621410].
The old coarse .000074/.000417 cutoffs themselves also pass directed
rounding. The smaller numerical results above simply reduce the coarseness
of comparing the two **same-box prices**. They do not assert a bound
on L_B/A_B below 2, a lower bound for the signed rest, or a new
subtraction from the parent cap. The L_B column imports the existing
half-level argument; the Maynard slot was not used to replace its level.

## 4. Finite retention falsifier, no asymptotic interpretation

**py -3 -B recompute112-finite.py**, SHA C0C98EA6. Fixed signs and
integer powers decide all cutoffs. The first locked X=2^23 and 2^24
have no prime in the p-band, so both are explicitly inconclusive
for retention; they were not silently omitted. With only axis
existence as a criterion, extend to the first subsequent exponent
having both p,q primes and its next exponent (27 and 28), before
examining the shifted rows. Segment-sieve u on its full given interval
and factor n+2 by all trial primes through sqrt(2X+2). This is one
chosen finite countercheck, not a sampling model.

|X|p,q|left u prime|right prime|right proper power|strict original r tag|lost if r<=X^.225|right two primes, r outside box|right higher composite|
|:--|:--|--:|--:|--:|--:|--:|--:|--:|
|2^27|61,89|2344|168|0|40|24|491|1645|
|2^28|71,103|3358|233|0|53|26|646|2426|

Exact witnesses where the simplified r restriction deletes a true tag:
* X=2^27: 61*89*25603+2=83*1674683=138998689, x_r≈.23611257,
  retained b_r≈.23567181.
* X=2^28: 71*103*37057+2=113*2398211=270997843, x_r≈.24357782,
  retained b_r≈.24345865.

All factors in both witnesses are prime. Shared odd factors across the
two original integers are impossible by the shift 2, and none occurred.
Right proper powers and r=s were not exhibited. In addition to conserving
the *label* test, an actual analytic exclusion of powers needs its own
bound. The witnesses say nothing about how HB legs are assigned to a
prime s. Its true divisors are 1,s; middle d legs in an HB atom are
not extra prime-factor tags of s. The r-cut counterexamples do not prove
that their rows lie in an II×II residual.

## 5. Pending definition gate: II×II and final disposition

At this stage II×II is intentionally **not priced**. To run the second
exact recomputation the frozen input must specify the signed HB or
Buchstab terms to retain or drop, the label-preserving cuts and domain
on each side, the precise denominator/measure, and the nonnegative
operation (if any) that justifies a one-sided residual debit on the
same H. A positive-length parameter rectangle, a formal product volume,
a displayed upper cap on A_B, or the weight of lost finite rows
does not supply those items. A later exact integral for a defined
majorant should be identified as such, not equated with an undefined
original remainder. No source proof or external input was overwritten.


### Companion retention notes

At the locked true sample, a missing prime power u can be counted in
O(X^.730 log X) labels on the narrow p,q box: drop p,q primality,
sum the power count <=sqrt(X/(pq))*O(log X) through p<=X^.220,
q<=X^.240 and use the two sums of m^{-1/2}. Similarly missing
prime-power s on the right, with r<=X^.25, gives O(X^.625 log X)
by summing over r, since r and s determine n and each n has at most
a fixed divisor-power number of left labels. Powers of n+2 itself
cost O(sqrt X log X) integers. These are o(H) even with fixed
divisor-power weights. None addresses odd squarefree composite
cancellation in a paired HB atom.

It is especially important not to assign the genuine prime u and s
witnesses to positive-length internal HB legs. For a prime v,
a term of the underlying convolution can be nonzero only by putting
v wholly in the log leg and every other divisor at 1, since log(1)=0.
Thus an atom with all the prescribed HB legs away from 1 is a signed
piece of composite cancellation, not a selected portion of the
nonnegative true-prime statistic. Deleting it requires sign or a
legitimate absolute residual bound.

As an ancillary arithmetic design screen, enumerated all 22 surjective
assignments of the four *existing* indivisible groups p,q,m1,m2 to
(K,L',M) with K containing at least one true prime p or q. Under the
same four inequalities, using m2=1-p-q-m1, their top robust caps
are .55125 for (L',K,K,M), .538 for (K,K,L',M), and .49125 for
(K,L',K,M). This finite screen was not part of the pre-run test
and does not optimize different HB groupings or analytical theorems.


For exact slice corners on the narrow HB perturbation box, m2 ranges
[.441,.445] and p+q+m1 ranges [.555,.559], so the **left**
sum=1 still permits every projected p,q,m1 corner. On the right
s0 ranges [.4505,.4515], so imposing sum=1 forces the sharper
sigma range [.5485,.5495], fully feasible inside the unconstrained
[.547,.551]. The constrained worst fourth-row margin is therefore
.55375-.5495=.00425, versus the safe unconstrained .00275.
The corner can be approached with the left p,q,m1 near their upper
values, m2 near .441, and the right r=.225, d=.3245, s0 near .4505.
These are exponent-limit corners; finite n+2 brings the stated
O(1/log X) widths and no extra positive weight.


## 6. Second independent calculation after attack.md §3 was defined

Frozen source [R112 attack](attack.md) 6DA319F9, distinct from the R111
preview. See [second lock](recompute-hb-lock.md), first D5EEE6A8, after
recorded zero-slot activation extension 9EF2A3CD. **The statistic is
defined, but it is signed.** This section checks its exact arithmetic,
not a nonnegative volume. Reproduce with **py -3 -B recompute112-hb.py**,
C719A000, then its separate --held and --fallback options.

### 6.1 Unique long free leg and symbolic verification

Retain \(Z=(3X)^{1/3}\), \(D_L=X^{.4999}/(pq)\),
\(D_R=\min(Z,X^{.55}/r)\), original \(\rho(u)\) and \(U(v)=\Lambda(v)/\log v\).
For a generic \(v,D\), if two free named legs satisfied \(v/t\le D\),
their product would be \(\ge v^2/D^2>v\), impossible. Hence counting
by the selected free position counts each I term exactly once.
Every \(\mu\)-leg then divides the residual \(a=v/t\le D\le Z\); no
part of the truncation remains there.

The three compositions have \(c=(3,-3,1)\), ordered named legs.
With the log leg free, the residual coefficient, by
\(\mu*1=\delta_1\), sums to \((\sum c_j)\mu(a)\log(v/a)\).
With a 1 leg free, write \(\log=1*\Lambda\); the convolution on the
other legs is \(\mu*\Lambda\) for every \(j\ge2\), and that free choice
has \(j-1\) positions. Thus \(\sum c_j(j-1)=-1\) yields
\(-(\mu*\Lambda)(a)=\mu(a)\log a\), the third equality following by
differentiating the Dirichlet identity \(M\zeta=1\) (or by convolution
on prime powers). Adding and dividing by \(\log v\) gives exactly
\(I_D(v)=\sum_{a\mid v,\ a\le D}\mu(a)\).

Independently enumerated all 615 \((v,D)\) with \(2\le v\le100\),
\(D^2<v,D\le Z=10\), and every nonzero-coefficient named tuple:
76,188 terms, including 8,479 with a free log, 12,127 with a free 1,
55,582 II. All log-prime valuation coefficients agreed for I and
II; 354 input pairs had \(I_D(v)\ne1\). No float comparisons.
The algebra excludes \(D^2\ge v\); this test does not justify an
ambiguously nominated long leg at equality.

### 6.2 The source's narrower 10^-4 atom

Unlike the earlier 0.0005 stress, freeze actual m1 in [.0988,.0992]
and m2 in [.4426,.4434], and impose
x_p+x_q+x_{m1}=1-x_{m2}\in[.5566,.5574].
Enumerating the vertices of that clipped box gives 12 vertices.
The right s0 in [.4509,.4511] gives sigma in [.5489,.5491]
and d_R exponents in [.3237,.3243]; rho is in [.2246,.2254].
The resulting five robust sigma caps are
.5556, .6588, .80945, .55385, .699. Hence the smallest gap is .00385
even for imposed .550, and at the actual constrained worst sigma
.5491 is .00475. The fourth extremal face has p=.220 and
p+q+m1=.5574 (feasible q=.2384,m1=.099), and can be approached in
the open relative interior. The original third-condition margin is
the cap gap divided by seven, as above.

Every left free named leg has exponent <=.1121, so removing it
leaves exponent >=.54-.1121=.4279, greater than the largest
left cutoff exponent .4999-.456=.0439. On the right the residual
d_R exponent is <=.3243<1/3, and sigma<=.5491<.55. Thus this
exact labeled signed atom is II×I, not II×II. Dispersive hypotheses,
the SW application and the Möbius mean input in the source are not
mathematical consequences of this corner check.

### 6.3 Actual-row signed check and a literal cancellation qualification

Off proper powers, II is zero on true prime u or s because its I
sum is exactly 1 there. On two composites
\(F_X\) therefore has row multiplier \(\rho(u)I_{D_L}(u)I_{D_R}(s)\),
and it can have either sign. Both are seen on the original narrow
p,q,r box for \(h=+2\), retaining its positive \(2b_r W/H\).
A priori full enumeration of tagged odd u rows on the two held axes
gave:

|X|tagged rows|exact F positive|exact F negative|exact F zero|row corrections from proper powers|u,s both prime|
|:--|--:|--:|--:|--:|--:|--:|
|2^27|2311|173|361|1777|0|40|
|2^28|3165|263|457|2445|0|53|

Each row also satisfies the full exact formula
\(\rho U(u)U(s)=U_IU(s)+U_{II}S_I+U_{II}S_{II}\)
over rational U values. No asymptotic inference follows.

The first CRT test at X=2^56 with the unique smallest s1 above D_R
offered no compatible slot. On the locked fallback, fixed
\(p=4733,q=10289,r=2357\), \(\lfloor D_L\rfloor=5\),
\(\lfloor D_R\rfloor=600159\), kept the same inequalities and
enumerated s1 in increasing order. We found these genuine double
composites that also activate the left-cut sign:

* **Negative:** \(u=1719662385=3\cdot5\cdot7\cdot41\cdot173\cdot2309\),
  \(s=35529842392771=600403\cdot59176657\),
  \(pqu=83743838519761245\) and \(rs=pqu+2\).
  The only nontrivial left divisors \(\le5\) carrying Möbius weight
  are 3 and 5, so \(I_L=-1\), and \(I_R=1\).
* **Positive:** \(u=2625495197=13\cdot4909\cdot41141\),
  \(s=54245200317263=600701\cdot90303163\),
  \(pqu=127855937147788889\) and \(rs=pqu+2\).
  Both \(I_L,I_R=1\).

All displayed factors are checked by trial division; exact powers
verify the exponents and the integral cutoffs. The elementary \(\log\)
bounds give \(Y<3\), so \(\rho=1\) on these odd u. They disprove
that the finite residual *integrand* is everywhere nonnegative or
everywhere nonpositive. They do not disprove a sign or upper bound
for its whole normalized sum in a limit.

Finally the precise row-identical cancellation on composite non-power
s is between the **full** \(U_{II}S_I\) and \(F_X\), not between
the atom-deleted \(E_X\) and \(F_X\) term by term. Subtracting \(S_\star\)
before summing leaves its opposite on the relevant rows. Only after
importing the source's analytical \(S_\star=o(1)\) does the stated
total identity \(L_{\cal B}=E_X+F_X+o(1)\) follow from these inputs.
This wording correction does not contradict the aggregate identity.

**Disposition:** exact split and parameter margins pass; independent
one-sided estimate for \(F_X\) and a lower price for the complementary
signed sum remain HOLD. Do not turn two finite witnesses or an already
paid \(A_{\cal B}\) into a parent credit.

