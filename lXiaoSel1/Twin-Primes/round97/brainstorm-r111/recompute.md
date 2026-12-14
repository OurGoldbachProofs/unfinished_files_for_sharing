# R111 | Independent resummation for R97z.7

**Disposition.** Pass the two numerical inequalities, conditional on the same
fixed-box transfer as the original. The stronger local figures below are a
new calculation for independent paper review, not an accepted replacement
for an audited constant. No bound on the actual signed composite flux has
been proved. No Lean, global priority, or twin-prime lower-bound claim.

**Lock and scope.** See [pre-computation lock](recompute-lock.md), SHA-256
5646D56D686DFE950C4383547B5CFA4AF4D2AA1BB82293950373813A2C99E151.
The target and author's reported values were known, not blind. Both meshes
and both finite test sizes were selected before any numerical runs; there
was no search for a passing mesh. Source [R97z.7](../lead/diagonal.md)
D4BFBB25, analytic profile [R97r §2](../lead/smooth.md) 6338170A,
[LD52 §3](../long-divisors/reclaim.md) 7E586E78, transfer chain
[AL §2](../repository/parity-partners.md) 6EDB7024 via R97y.2 and LD12.
**Import** the ordered nonnegative fixed-box transfer with K=324331/100000
for each sign; do not claim to reprove that theorem, PNT or BV here.
A least axis at most .25+o(1) and all axes above .206 on the four-prime
support are exactly the relevant range. This is the same R, not a new
candidate sieve weight.

## 1. Freeze the measures, signs and gate

Throughout, take h=+2 or -2 separately. Write L=log X, H=2 X/L² times
the product of 1-1/(p-1)² over odd primes, [A]=sum of P(n+h)A(n)/H over
X<n<=2X. P means the actual prime indicator (not prime powers).
Let V_j be V_* restricted to squarefree n with j prime factors and least
prime >X^.206, V_*=sum of R(p_min u)² for u dividing n/p_min, where
R(m)=sum_{d|m} mu(d) f(log_X d) and G=1-f. On either of the j=3,4
layers the two original records have combined sign (-1)^j V_* by cancelling
all terms not containing the least prime. This statement would **not**
automatically hold on nonsquarefree n.

Set d=.206, a=.48. The two ordinary integrals to be compared are

$$
 I=\int_{d<x<y,\, x+y\le .4998}
 \frac{2\{G(x)^2+(G(x)+G(y)-G(x+y))^2\}}{xy(1-x-y)}\,dx\,dy,
$$
$$
 J=\int_{d<x_1<x_2<x_3<x_4,\;\sum x_i=1}
 \frac{\sum_{C\ni1} R_C^2}{x_1 x_2 x_3 x_4}\,dx_1dx_2dx_3,\qquad
 R_C=1-|C|+\sum_{i\in C}G(x_i)+\sum_{i<j\in C}(1-G(x_i+x_j)).
$$

The second formula omits all three- and four-element subproducts because
3d>a. There are eight masks C. Ordering is included, so there is no further
1/24. On the stated import limsup [V_4] <= K J. For admissible labels
p<q with u=n/(pq) prime, u>X^.5002>q, the label is unique and the
four summands of V_* are two copies each of R(p)² and R(pq)². Also
T_t(u)=1 for the R97z.7 auxiliary filter, t=1-log_X(pq). For composite
u **all** labels and all repeated factors remain in C_X from z.7 (1).
The total is [V_3^T]+C_X=I+o(1) on the z.7 BV/PNT input: d' in that
short expansion has size <X^.0001, so pqd'<X^.4999 has unique p,q and
d', and even d' gives no shifted prime for either sign. Odd factors are
coprime to either h. This identifies precisely the comparison

$$
 \liminf ([V_3]-[V_4]+\mathcal C_X)\ge I-KJ,
$$

not a comparison for [V_3]-[V_4] alone, and not one for M_X. A repeated
prime > X^.206 on a high rough layer costs at most a bounded multiple of
X sum_{m>X^.206} m^{-2} = o(H) for these fixed orders. This does **not**
remove powers of small primes from the signed flux.

## 2. Independent profile from the defining masses

Run **py -3 -B recompute111.py** in this directory, SHA-256
9D92C619020CF7FC31CBD2313559A6C06B16C15A771937F41DA964A3885EF072.
It imports no project code or table. Integers and exact fractions suffice;
the elapsed time, not a mathematical quantity, is the only floating display.
Comparisons allow zero numerical slack.

* Recompute the defining LD52 cumulative floors, not the LD65 y grid. The
  LD52 degree-24 quadrinomial J4 **majorant**, not the exact J4, is part of
  that definition. Use 100 terms of the atanh series with geometric tail
  (argument <=1/3 in absolute value); the J3 series is evaluated termwise
  through j=200 from exact rational coefficients b_j/(j+1) bounded by 1.
  Termwise integer floors have scale 10^39; the remaining J3 tail is
  <=3(2/3)^202. These errors are <10^-30 after all multipliers.
  LD52's shorter 104-term upper tail costs at most
  K*3*(2/3)^106 < 2.102*10^-18. Its scale-10^27 Horner, coefficients and
  logarithm roundings cost <10^-22 in total (at most 104 operations of
  each kind, positive contractions in the recurrence, 40 log terms and
  the geometric tail). Taking a symmetric 3*10^-18 interval around the
  independently computed value gives the *same* positive-part floor at
  10^11 on all 1,051 inputs. The first exploratory run used 10^-30
  only for the independent calculation; this overlap check was then
  widened to include LD52's tail, changing no integer, mesh or result.
* The suffix maximum differences give 992 positive masses from 2057 through
  3048, sum 100700039774 in units 10^-11; SHA-256 of the sorted Python
  (index, mass-integer) list is
  fd972576f861061db35b0a9824b6236da1b9d014ec9bc8f9151b1851aaccf633.
  Starting at 0 with slope 1, integrate 1/10000 then jump by -2w_iY_i/K.
  Carry both directed ordinates and slopes at scale 10^37, using the
  opposite ordinate endpoint when subtracting. Normalize at .48 with
  the opposite denominator endpoint, interpolate linearly at every rational
  argument asked for, extend by 1, and round out to 10^-14. This gives
  G_0, with c_0=1/Y(.48)<=2.245424902689048608 and
  .053859272184238312 <= r <= .053859272184238313.
* For R97r's smoothing T with mean s=5*10^-13,
  G-G_0=(E[G_0(x+T)-G_0(x)]-c_0 s(1-G_0(x)))/(1-c_0 s).
  The two subtracted terms are each in [0,c_0 s]. A 4*10^-12 outward
  enlargement (400 integer units) suffices at every point even from c_0<5.
  Endpoints are clipped to [0,1], and >=.48 is exactly 1.

## 3. Independent four-prime sum: ordered spacings, chords and variance

Put s1=4(x1-d), s2=s1+3(x2-x1), s3=s2+2(x3-x2). The domain becomes
0<s1<s2<s3<A=.176, with

$$
 (x_1,x_2,x_3,x_4)=d(1,1,1,1)+
 (s_1/4,-s_1/12+s_2/3,-s_1/12-s_2/6+s_3/2,
 A-s_1/12-s_2/6-s_3/2).
$$

Indeed x4-x3=A-s3; the triangular Jacobian for dx1 dx2 dx3 is 1/24,
**not** a second ordering divisor. Divide each s axis into N bins of width
h=A/N. For i<=j<=k the ordered volume in x coordinates is
h³/(24 tau), tau=1,2,6 according to repeated bin indices. This follows
by ordering independent s offsets in equal bins. In units 1/D with
D=12000N, h=2112/D, the half-ranges around the box center for singles
then lexicographic pairs are (264,440,792,792,528,880,880,880,880,528)/D.
At ties we enclose the ordered part by the whole box for **values** only.

For distinct bins let E denote the uniform full-cube expectation. For
any one of the ten linear arguments w in [m-b,m+b], E w=m. Since G_0 is
concave, the chord and Jensen give

$$
 (G_0(m-b)+G_0(m+b))/2\ \le E G_0(w)\le G_0(m).
$$

Apply the smoothing margin above on each side. Bound the range of G(w)
by g_hi(m+b)-g_lo(m-b), using monotonicity. Add the first-moment
intervals with the signs of R_C, obtaining [l_C,u_C]; **add** all the
range widths without signs for a diameter D_C. For these same rows,

$$
 E R_C^2=(E R_C)^2+\mathrm{Var}(R_C)
 \le \max(l_C^2,u_C^2)+D_C^2/4.
$$

The last inequality follows by centering at the midpoint of a containing
interval of length D_C. It needs no independence between summands. For
tied bins drop this averaging argument entirely and use the largest square
of the full pointwise interval, with no variance term. Finally bound the
reciprocal density by the inverse product of the four positive lower
coordinate endpoints. Multiplication by the ordered volume above and
rounding **each** cell up to 10^-24 bounds J, before multiplication by K.
The exact volume checksum is sum 6/tau=N³. This calculation does not use
the author's 2000-bin hyperplane intersections.

## 4. Independent I lower sum

Set u=2(x-d), v=x+y-2d; 0<u<v<B=.0878, x=d+u/2, y=d+v-u/2, and
dx dy=du dv/2. Divide each axis into M bins, b=B/M. Keep every i<=j
cell with area b²/(2(1+1_{i=j})) in x,y. Full square extrema give
xl=d+ib/2, xh=xl+b/2, yl=d+jb-(i+1)b/2, yh=yl+3b/2,
sl=2d+jb, sh=sl+b. A lower cell price is its area times

$$
 \frac{2(g_{lo}(xl)^2+
   (g_{lo}(xl)+g_{lo}(yl)-g_{hi}(sh))_+^2)}{xh\,yh\,(1-sl)}.
$$

Round each cell down to 10^-24. The checksum is sum 2/(1+1_{i=j})=M².
The original triangle's slanted boundary is exact in this parametrization.

## 5. Results; no best-cell or cross-mesh selection

|stage|N,M|four cells (tied)|J upper units of 10^-24|triangle cells (tied)|I lower units of 10^-24|
|:--|:--|--:|--:|--:|--:|
|primary|96,1024|152096 (9216)|10018634686398604604069|524800 (1024)|33405426980167856850558|
|held out|107,769|209934 (11449)|10009246916975372049760|296065 (769)|33396909832276365537367|

|stage|KJ up|I down|I-KJ down|
|:--|--:|--:|--:|
|primary|.032493538064743459|.033405426980167856|.000911888915424398|
|held out|.032463090618295394|.033396909832276365|.000933819213980971|

Differences are formed from the exact integers before outward decimal
rounding. The primary certificate alone and the held-out one alone both
pass the original cap, the shorter .0327315451 and the strict .00061847149
gap. These are **bounds**, not approximations to a true prime frequency.

On z.7's line identity only, the original Cauchy test is consistent:
log(.2499/.206)<.194 (exp(.194) through order 4 already exceeds 250/206),
.194*.00000196 < .000618² and .0333500166172245²/.194>.005733.
For scale, .194*.00000428 < .000911888915424398². Thus if the new
primary local calculation is approved, even limsup E_X<=.00000428 would
suffice for strict negativity of **this pair only**. There is no proof
of either energy bound. The original no-energy-limit obstruction is intact.

## 6. Separate author replay

Ran **py -3 -B diagonal97.py** (3753B3BE) from lead. Returned
192721 / 33350016617224573 and 932008 / 10092018685345152 in the
author's 10^-18 units. Multiplication by K gives exactly
.03273154512236678493312 and subtraction gives
.00061847149485778806688, strictly above .00061847149 by
.00000000000485778806688. The often used .0327315451 is **not an upper
rounding** of this old certificate. It holds from the independent calculation,
not the shortened original display. The replay's X=2^18, wider toy filter
returned (labels, prime quotients, multi-label rows, frequencies)
(224,42,7,5) for -2 and (241,41,8,5) for +2. This is not extrapolated.

## 7. Independent finite holds, prime-power and sign boundaries

**py -3 -B recompute111-finite.py**, SHA-256
0B71D758006B8AE8F1E0C37F655BCC630030418D518E8D80C6B425BB90A2CF57.
The two held-out X and all true shifted-prime rows (not hand-picked tuples)
are tested with integer-power cutoff roots, exact sieving and trial
factorization. Squares are compared as symbolic polynomials in the individual
supported f(d) values with f(1)=1, not floating samples of f. Both combined
record signs, the prime-quotient value W and projection identities have
zero coefficient discrepancy. At these X, X^.0001<2, so the true T_t
is identically 1. Also tested, **separately**, a wider signed toy with
F(d)=(25-d)_+/24 on divisors; no BV implication. The labels lie in a
single common dyad, including possible empty columns. For each allowed
ell, clearing the factor ell*(ell-1)*(ell-2), the direct Ramanujan sum
equals the D,A,C formula on every label in both tests. Concretely for
r=ell, c_r(v)=r 1_{r|v}-1 and e=1_{p=r},

$$
 c_r(-p)((r-1)c_r(n)+c_r(n+h))
 =r\{(r-2)(r-1)e+(1-e)-(r-1)(1_{r|n}-e)\}.
$$

Here c_r(n+h)=-1 for **both** signs because n+h is prime >r. The formula
retains the diagonal where r=p; it is not a bound on the projected energy.

|X,h|shifted-prime n|V3,V4 rows|rough nonsquarefree 3/4 rows excluded|tags|prime u|composite u|multi-tag n|u repeated|u proper prime power|p or q divides u|p not least|negative toy|
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
|100003,-2|8393|342,8|81|323|56|267|21|78|2|46|238|100|
|100003,+2|8392|335,12|84|321|58|263|26|78|6|53|229|106|
|237011,-2|18558|638,12|113|564|111|453|40|142|9|66|411|182|
|237011,+2|18557|658,15|123|567|105|462|34|144|7|58|409|175|

The last five columns count tags and can overlap. For example, at
X=237011,h=-2 the row n=254449 has p=13 and admits q=23 with
u=23*37 **and** q=37 with u=23². At X=100003,h=+2, n=102557 has
p=13,q=23,u=7³. Neither row is a V3 row. Conversely ignoring all
repeats in C_X would omit small-prime powers dividing a non-power u,
a different event from u itself being a prime power.

For the scalar normalized sum, if needed, a proper power n+h costs only
O(sqrt(X) log X) integers, and u itself a proper prime power costs at
most O(sqrt(X) log X sum_{m<=X^.4998} m^(-1/2))=O(X^.7499 log X)
labels because m=pq determines its labels. Either error is o(H) even
with a fixed divisor power. A repeat of one of the large tags similarly
costs O(X^.794) integers before a divisor-power loss. These estimates
do not bound arbitrary u with a squared *small* factor. The finite audit
keeps all of them as required rather than relying on any asymptotic removal.

**Failure boundaries.** No extrapolation from a single dyad to many, from
integer tests to uniform distribution, from a toy signed filter to the true
asymptotic filter, from a clipped nonsquarefree parity identity to all n,
or from an ordinary integral to shifted primes without the imported box
theorem. A failure of the fixed-box input invalidates the K transfer but
not the ordinary cubature. Nothing here estimates the missing positive
line or signs on original composite quotients.
