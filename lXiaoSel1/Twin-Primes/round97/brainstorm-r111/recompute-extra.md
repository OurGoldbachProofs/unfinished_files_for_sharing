# R111 | L48 and LD71, separate supplementary checks

**Not part of the z.7 integral gate.** This checks two downstream
arithmetic certificates on the earlier hypotheses; it is not a new
proof of those hypotheses. Read [lock](recompute-extra-lock.md) B059D9F6.
The original author scripts were examined and rerun **before** this
supplementary algorithm was locked; this is independent reimplementation,
not blind evaluation. The one shared numerical input is the selected L48
integer b table. The two independent routines use none of the authors'
prices, G grid or six-factor support cards to *compute* a price.

* **L48 vote:** PASS for the old lower credit .00108083345946 on the
  stated Gram and LD70 inputs. Separate directed recalculation gives at
  least .001081038818679579 for that same choice of coefficients.
* **LD71 vote:** PASS for the old lower credit .01639257874384 on the
  same updated square. Keep a wording correction about the complement
  below. A separate directed recalculation gives at least
  .016483095490340128; the code differs and hence is not an equality
  check of the old grid total.
* These stronger local constants require another non-author paper review
  before promotion. Neither justifies dropping -0.175[V4] from the
  second global line, adding refunds from other squares, a claim about
  the sign of C_X, an original M_X target below 2.17586184757, or a
  twin-prime lower bound. No Lean run or external publication.

## 1. Frozen sample and replay

Use the same h=+2 and h=-2 separately, X<n<=2X, P(n+h) and H as
[the z.7 audit](recompute.md). Use [L48](../literature/pair-square.md)
CA0530E0 and [LD71](../long-divisors/six-credit.md) 8D61B0FF.
For the global constants import [LD70](../long-divisors/partners.md) (3),
(4) and its fixed-box K and tail inputs, LD68's original square,
[R97m (5)](../lead/moment.md) and the same signed deconvolution. All
prices operate inside this single proof chain, not as a subtraction of two
limsup estimates. The two resulting lines are always for

$$
 M_X+1.36067B_X+.175[V_3],\qquad
 M_X+1.36067B_X+.175([V_3]-[V_4]),
$$

respectively, including m=1 in M_X. LD70 upper inputs 4.753045909558 and
4.748594742231, minus the old L48 downward price, give 4.75196507609854
and 4.74751390877154 *before* the LD71 credit. Do not start with the
less precise displayed L48 caps if reproducing the last decimals.

**Author replay (not algorithmic independence):**

* Ran **py -3 -B pair-square97.py** FEA3CEDE. Obtained 5043 precomputed
  slots and 76637 positive entries, directed components in 10^-14 units
  (216494227827,41529683709,50909398434,15971799739), net downward
  108083345946 computed before rounding components. Finite (-2,+2)
  test rows 44113/44170, active 28077/28129, multi positive pairs
  0/0, positive loss 1084/1057. The finite test does not exercise
  multiple simultaneous positive pairs.
* Ran **py -3 -B six71.py --replay** F267B208 and C# 01382263, not its
  cached default. Exact tuple
  (3560070,2334287,2573425,5054274412205,2009842,2934251758347,
  859156,2833632530627,1452527,4462514349312), as given. Thus
  KJ6 >= 5054274412205 * 324331 / 10^20
  = .01639257874384859855. The two caps rounded up to 10^-14 are
  4.73557249735470 and 4.73112133002770. Subfamily diagnostic totals
  overlap and are not added. Checked arithmetic and author hashes passed.

## 2. L48 paper checks and independently directed price

For the given table, k>=1, k<i<=j, j+k+2<=125, i+j+k>=125 and
i+j+k+3<=250-(k+1) on the 1/1000 mesh; all open cells meet (2).
Any x,y in an active pair are below .125. In every new two-arm Gram
term the distinct label sum plus both derivative support radii is at
most .5 minus the pair arm's strict margin; shared labels only reduce
that sum. Fine partitions retain positive slack. This is an application
of (5), not a half-level BV equality. Label squares have power-small
support, not all prime repetitions. The forced three-prime compensation,
V3,V4, L4 and semiprime rows cannot carry both new labels.

On a pair arm, the untagged old derivative differences at A=.125 and
D=.25 are -1 and 0 respectively. An old marked r>=A cannot be x,y
and cannot shift the new arm nontrivially. The remaining unshifted and
two singly shifted contributions give L as in (3). In the product of two
pair arms, nonempty shifts on *both* sides would each have to make the
shifted time larger than the other one, by the condition time <
every own label. A sole double shift on one side would exceed A by
the other arm's strict support. The surviving shifted contributions
are nonpositive because b>=0. Counting unshifted terms gives
b²/2 by unordered equality, full squared row norm for exactly one
common prime, and the squared half-total for two disjoint pairs.

For a four-factor shape carrying x,y, the larger unmarked exponent is
>D and the pair increment is nonnegative, integral of b up to the smaller
unmarked exponent r. If r>=D the old Q is nonnegative, so no loss.
For r<D one has s=1-x-y-r>.5 and the R,Q expansions in L48 §3.
For any total increment z>=0,

$$
 \min(R^2,Q^2)-\min(R^2,(Q+z)^2)
 \ \le\ 2z\min(|R|,(-Q)_+).
$$

This follows by integrating the downward derivative along the segment
from Q to Q+z. It holds for multiple simultaneous increments, charging
each linearly at the **same** original Q. Selecting the unordered pair
and ordering the two remaining labels gives factor 6*2/24=1/2. Thus
the price tested is exactly the lower bound in L48 (6), not a new
combination rule.

**py -3 -B recompute-L48.py** B24A9BD6. The author's optimizer supplies
only the 76,637 integer quadruples (k,i,j,w), w/10^6=b. Verify the support
above. SHA-256 of the sorted Python ((k,i,j),w) list:
a41903ebca132469d0bcef09877af1dd9e5c60605d48bea36a3ed15eb3107924.
Recompute G on the finer directed scale 10^-14 by recompute111.py,
and log((i+1)/i) from its independent integer atanh evaluator. Every
original active coefficient is included even if a new lower linear
price were negative; there is no new weight selection.

For each active pair bin, wlog i<=j, a=i+1,b'=j+1, evaluate the P1 loss
from r=k through 249 in unit bins. Concavity makes P0 and J(r) monotone
in both x,y. For the change of J along one r bin use
|delta J| <= delta G(r)-delta G(r+a+b') at unit step: the two internal
increments lie between the two extreme increments, and their range
grows with the step. Direct lower and upper profile endpoints enclose
each difference. Take the same elementary tent upper majorant for -Q.
The density times unit-bin width is at most

$$
 \frac{1000}{r(1000-a-b'-r)}
$$

because z(1000-a-b'-z) is increasing on [r,r+1]; checked in every bin.
This exact left-end bound is tighter than varying the two denominators
independently. Multiply by K and ceil each contribution to 10^-14.
Compute L using upper A0 at k and lower A0 at k+i+2,k+j+2. Sum the
linear part and three squared parts over **both orders** of each
off-diagonal cell and one order on the diagonal; do not use the original
optimizer's degree or price state.

There are 3451 distinct active (i,j), 76637 active penalties. Directed
linear lower and three upper components are .002165147628487734,
.000415296834570595, .000509093979853927, .000159717995383635.
Subtracting exact integer fractions before display gives the lower
.001081038818679579. No floating tolerance or cancellation assumption.

## 3. LD71 paper checks, including a boundary wording fix

On the **same** L48 square Q+Z, subtract 1_{squarefree,Omega=6} times
b6=min(R²,(Q+Z)²) in LD70's nonnegative even residual after updating
the four-factor component. On this layer no force, V3,V4 or L4 applies;
the original right side has (Q+Z)² to spare. The residual is still
nonnegative, dominated by the even R² before fixed-box and tail transfer.
Only the integral lower credit K J6 is subtracted. This is not a lower
bound on the shifted-prime count of six-factor rows.

In each box x_i=(i_i+t_i)/200 for i=1,...,5, r=200-sum i_i and
r-5>=i_5+1; x6=(r-sum t_i)/200 is largest and >=1/6. The true integrand
is symmetric in tied bins, so integrate over the full independent cube
and divide by the tied factorial product. It is not necessary that a
particular lower plane be symmetric. Pair a nonempty subset of the first
five with its complement containing coordinate six. The signs match since
six is even. In Q only one tag can contribute when the subset sum is
below .25; it is the largest coordinate, and tags in a tied bin agree.
For the complement the tag ranges over all r-5 through r-1 bins. The
endpoint r itself is a null face. An upper curve uses the smallest rate
and a lower curve uses the largest, with the order reversed on odd masks.

**Wording correction:** reading the first side at k<=N/2 and second
otherwise is safe for **Q's tag decision**, not for R. At k=100,j=5
the variable s may exceed .52. For instance five bins all 20 and offsets
.91,.92,.93,.94,.95 give s=.52325, so f(s)=0 but f(1-s)>0. Use
f(s)+f(1-s) always. The author's Python line builder already does so.
The independent checker touches 38,223 such straddling masks. Therefore
this clarification does not invalidate the replayed numeric bound.

The two marks cannot involve x6. For each coarse marked bin enumerate
all 5x5 fine-bin combinations, sorting x,y and retaining zero weights.
The primitive B(c/200) in units 10^-9 is exactly sum of w for k>=5c.
All k<=61, so c>=13 has zero tail. For a mask of size m among the
three other free coordinates and left sum c, take B_min((c+m)/200)
and B_max(c/200) since B is nonincreasing. Reverse the endpoints on
negative masks. These terms include every simultaneous marked pair.

## 4. Independent full six-factor integer kernel

**py -3 -B recompute-LD71.py** 3E598B19 builds the independent tables,
and compiles **recompute-LD71.cs** 9FDA5FFD in a temporary directory
with the installed x64 .NET compiler and /checked+. SHA-256 of the
generated integer envelope stream:
02a7361505e5d05240b8a4aeee6532e826c3f8a6bfc5f6037be9c0f4900d3616.
Only the fixed b choice above is read from author calculations. The new
code does not read or call the author's LD71 cards, kernel or archive.

At scale 10^9 the symmetric f evaluations use the R111 enclosure. The
two Q bounding functions are convex sums of positive ramps. If a,b
are upper endpoint integers and m is the lower midpoint integer,
the upper chord of a,b minus the convex lower function is nonnegative
and concave. Its maximum is at most twice its midpoint value, hence
<=a+b-2m. Use that constant to obtain parallel bounding lines, multiply
by 60 to divide slopes by the subset sizes 1 through 5 exactly, reverse
sign on odd subsets and include the full Z interval. The upper/lower
Q curves explicitly allow different sixth-coordinate tags, unlike a
single tag chosen at a center. Select either lower line or negated upper
line once per absolute value; either is valid everywhere even if negative.
The minimum of these two affine lower planes is concave. Every cube
point is a convex combination of corners with multilinear weights; the
integral of each weight is 1/32. Sum all 32 minima directly. The positive
part of this mean remains a lower bound on the average of the true
nonnegative minimum.

Write P for the product of the six coordinates in this paragraph only.
E P <= (2r-5) product(2i_j+1)/400^6 since each occurrence of -t_j in
x6 has nonpositive covariance with the increasing free-coordinate
product. Cauchy gives E[min(|R|,|Q+Z|)²/P] >=
(E min(|R|,|Q+Z|))²/(E P). Floor the nonnegative mean to micro-units M,
cap at 500000, multiply by the volume, then floor to 10^-15.
Per cell this is 64000*200*M² divided by
tau*(2r-5)*product(2i_j+1), rounded down. The numerator is at most
3.2*10^18 within Int64. No unchecked overflow, no floating decision.

**Result:** 3560070 boxes, 2579305 positive M, 5082183167918 total
units; 1091144 tied boxes contributing 1054849896269 units. 102162
masks involve a possible last-bin tag change. 2638597 boxes have a
potential Z term *before* any sign screening, unlike the author count
after its early R-screening. This is a diagnostic, not a second charge.
K times the sum is .01648309549034012858. Applying only this new credit
to the checked old L48 input gives candidate caps 4.73548198060820
and 4.73103081328120. If independently approving **both** new numerical
credits on exactly the same b, using the rounded-down L48 figure in §2
gives 4.73548177524899 and 4.73103060792199. None is needed for the
two PASS votes on the earlier constants.

**Limitations and rejection criteria.** A change of b, K, the original
Gram slack, normalization or the LD70 envelope invalidates the displayed
global inference. Neither the positive-part step nor the ordered-volume
division can be moved inside an arbitrary signed expansion. Formal verification,
end-to-end validation of imported large-sieve results, new high-order arms,
and all estimates on the actual z.7 composite line are outside this check.
