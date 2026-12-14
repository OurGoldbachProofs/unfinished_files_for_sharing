# R111 | Independent checks of tools.md J, clipping and algebra

**PASS for the numeric claims and conditional scalar implications.**
Source [tools.md](tools.md), SHA-256
7C769D305A28F37B9E275A5763CCFE987FBFBE831A6F171C2BA1422EF37F9BE5.
**No vote on Fouvry–Tenenbaum's hypotheses.** All statements that use
the factor-4 capacity require a separate prime-distribution justification.
See [a direct replacement proof candidate](recompute-FT-bridge.md)
40C01A77 for paper review, not relied on as an accepted input below.
No lower bound on V and no numerical upper bound at the required tiny
energy scale are proved. Fixed +2 and -2 are always separate.

Here J means integral i(x)² dx/x as in tools.md, **not** the four-prime
integral denoted by J in the independent z.7 report. The latter grid
was not rerun for this check.

## 1. Two calculations, same 439 p bins

**Author replay:** py -3 -B tools111.py, 1B4A7648. Exact integers in
units 10^-18: peak upper 285635653939032836, J lower/upper
7029083594985471 and 7114325999055896. Lower/upper q-cell counts
192282/193160. The 10100 scalar tests also completed; the algebra
below does not depend on any scalar sampling.

**Independent:** py -3 -B recompute-tools.py, SHA-256
A75E68DE214514DFD617AF18B008D371C299B954F4EB1961722EE3538979A7BF.
Use the same N=10000, a=.206, b=.2499, exponents x in p bin i and y
in q bin j. The same inner and outer q domains keep full bins
j>=i+1, i+j+2<=4998 below and possible bins j>=i, i+j<4998 above.
The independent directed G enclosure is from the reconstruction as in
[§2 of the z.7 audit](recompute.md), not the LD65 table. For concave G
with G(0)=0, U=G(x)+G(y)-G(x+y) is nonnegative and nondecreasing
in each coordinate. Thus W reaches its rectangular extrema at the lower
and upper corners, with the directed nonnegative-part operation on U.
The denominator y(1-x-y) decreases in x and increases in y since
1-x-2y>0 here, checked on the enclosing cells too. For a q cell multiply
the lower W by N/((j+1)(N-i-j-1)) and the upper W by N/(j(N-i-j-1)).
Round each down/up to units 10^-24. After summing the **inner** q
envelopes, square the row bounds and multiply by the directed log
of (i+1)/i from the integer atanh enclosure. Round each row outward
once more. No floating tolerance. The same 192282/193160 cells give

$$
 .007035295187198693598003\le J\le .007108036871245647551028,
 \qquad \sup i(x)\le .285533832454921336093033 .
$$

These tighter enclosures imply the old strict claims
.00702908<J<.00711433 and sup i <.286. No pointwise supremum was
replaced by a single sampled ordinate.

## 2. Clipping boundary versus the chosen dual witness

Write k=.00321. In x>=.249, G(x+y)=1. Concavity gives
G(x)+G(y)<=2G((x+y)/2)<=2G(.25); it would be wrong to use
y<=.25 individually. From G(.249)>.558, G(.25)<.561, direct
denominators and the y-width 2(b-x),

$$
 10.3(b-x)\le i(x)\le10.6(b-x).
$$

For the lower slope use 4(.558²+.116²)/(.2508*.502)>10.3;
for the upper use 4(.561²+.122²)/(.249*.5002)<10.6.
On the full interval i(x)>=4(b-x), by G(x)>=x/.48 and
4(a/.48)²/(.2938*.588)>4. Hence there is no clipping i(x)<k
for x<=.249. The authors' sufficient clipped band begins at
b-k/10.6=.2495971698113207547..., safely above .249.

For an additional location check, write F=W/(y(1-x-y)). The endpoint
sum F(x,x)+F(x,2b-x) is >=10.3. On [.249,b] the derivative in x is
bounded above by

$$
 \frac{4(.561+.122)5}{.249\cdot.5002}
 +\frac{2(.561^2+.122^2)}{.249\cdot.5002^2}<121.
$$

Here G'<=c0/(1-c0 s)<5 by the directed c0<2.246. Leibniz gives
i'(x)<=-10.3+.0018*121<0, so the cap contact is unique. Directed
bisection with 512 y cells at each fixed x, using the same monotone
corner and density proof, stops with

$$
 .249593135 < x_{\rm contact} < .249593137,
$$

since i at the left point is >=.003210002970699120 and i at the
right is <=.003209995923624325. Thus the band charged in tools.md is
a strict sub-band, not a mislocated boundary.

The water **parameter** need not be the exact optimizer. In fact the
clipped mean m(k)=integral min(k,i(x)) dx/x lies between

$$
 k\log(b/a)-\frac{k^2}{2\cdot10.3(b-k/10.3)}
 \quad\hbox{and}\quad
 k\log(b/a)-\frac{k^2}{2\cdot10.6 b},
$$

by integrating the two triangular bounds on (k-i)_+. This gives
.000618118691589778 <= m(k) <= .000618177839864319. Neither target
.000618 nor .00061847149 equals this clipped mean. The supporting-line
inequality is nonetheless valid at this k. The exact optimizer for a
specified mean m in the open feasible range is min(k_m,i), where k_m
makes the mean equal m: the inner product with any permissible increment
is nonnegative by splitting at i=k_m as in tools.md. This is a separate
statement from the fixed-k dual witness.

## 3. Energy and strict signs

Assuming the scalar coupling and row bounds in tools.md (3), with
0<=v<=4i after clipping, z=i-v lies in [-3i,i]. Then
z_+²+z_-²/9<=i², and iv/4<=i²-z_+²<=2iv:
split at v=i, obtaining 2iv-v² below and i² above. If z>=0 the
dual inequality follows from (k-z)² >= (k-i)_+². If z<0, use
.007 z_- <= .007*3*.286=.006006 <2k=.00642 and (k-i)_+²<=k².
Without a negative cap the same inequality still holds **after
removing** the negative-energy rebate; it does not need v<=4i.
The original signed flux, not its positive part, enters the linear
term 2k C_X. Integrating the proven sub-band gives the additive
k³/(3b*10.6) lower gain.

Directed log enclosure:
.193184669051325617 <= log(b/a) <= .193184669051325618.
With R(c)=2kc-k² log(b/a)+k³/(3b*10.6), independent rational results are:

|c|plain c²/log up|R(c) down|proposed energy threshold|implied limsup C_X up|
|:--|--:|--:|--:|--:|
|.000618|.000001976989177637745|.000001981128039899770|.00000198112|.000617998747679164|
|.00061847149|.000001980006932336826|.000001984155005699770|.00000198415|.000618470710295986|

The last column uses c-(R(c)-threshold)/(2k). Both strict conclusions
hold if the stated energy inputs hold. No assertion is made that they
hold for the prime data. With V=sum v/p, the lower energy-gap rate
uses mass <=s²/a+o(1) on i<=s. Layer-cake gives (2/3)sqrt(a)V^(3/2)
for sum iv/p before dividing by four. The cutoff sqrt(aV)<.286
follows from V<=4*.286 log(b/a)+o(1). Thus sqrt(a)/6>.075 and
2*.286=.572, with the signs in (B) correct.

## 4. A separable fallback if the factor-4 proof is not accepted

This paragraph uses the **ordinary two-root sieve upper bound** already
invoked in z.7, not the unreviewed FT claim. For a fixed pair p,q,
Y=X/(pq)=X^t with t>=.5002. The two forms r,pqr+h have two forbidden
roots except at 2,p,q; their local correction is uniformly bounded.
A uniform upper bound O(Y/log² Y) gives v_pq << W/(pq t²) << i_pq.
Thus some fixed A>=1, not an explicit factor 4, gives 0<=v<=A i
up to the same p-marginal o(1). Using z.7's BV mass identity and
marginal transport, the same argument now uses

$$
 i^2-(i-v)_+^2\ge iv/A,\qquad
 \sum_{i_p\le s}v_p/p\le A s^2/(4a)+o(1).
$$

It yields J-E^+ >= 4 sqrt(a) V^(3/2)/(3 A^(3/2))+o(1).
In particular the saturation equivalence can survive without the
factor 4; the numerical .075, the E^-/9 term and .007 negative-energy
rebate are **not** certified by an unspecified A. The conditional
positive-only projection bound and its two numeric thresholds are
independent of that negative cap.
