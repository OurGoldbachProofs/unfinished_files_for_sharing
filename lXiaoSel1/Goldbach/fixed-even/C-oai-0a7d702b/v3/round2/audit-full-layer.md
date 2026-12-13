# Audit 81. From the bilinear estimate to the compact signed test

Astra, lean_check, 12 December 2026. All seven fixed hashes in audit 81 and all five in batch 43 matched. The reviewed inputs are [vanishing-four.md](vanishing-four.md), [full-layer.md](full-layer.md) and price-free.py. I take (T) in the extended range as an input, together with the previously specified analytic estimates in [asym-four](asym-four.md) and [bridge](bridge.md). This review does not certify the upstream mixed-cusp proof. No Lean execution.

**Verdict.** The conditional transfer, compact replacement, six integer rows and the four rounded implications pass. The $.14956$ subtotal is $.000082023342682302$ before the limiting losses. The actual remaining upper bound on the signed window is open. Section 5 gives an extra simplification. In these ranges every geometrically retained box has positive net. A separate version can use the entire geometric region as its marking set, provided the remaining test uses that same enlarged set.

## 1. The four terms go to zero separately under (T)

Use $a=t$ for the smallest of the three original modulus exponents. Subdivide into the fine upward cells $\alpha=10^{-5}\lceil 10^5 t\rceil$, even if the price script uses a coarser box. In [§5 of the asymmetric calculation](asym-four.md#5-remaining-shapes-and-coefficients) the exclusion of low $S$ primes is needed. Indeed a prime of exponent $\le A-\sigma$ forces every other small exponent to be low, leaves at most two of them and forces each middle exponent below $B$ by the largest low exponent. The critical upper sum is $A-\sigma+B\le .42172<g$ since $g\ge .42199$. Thus all small pairs are in $M$, and $A-\sigma+m\ge .33639>B$ and $3m/2>B$ force mixed pairs and small triples through $g$.

For $(i,j)=(1,3),(3,2),(5,1),(7,0)$ the three groups after choosing the distinguished small label consist of respectively $0,1,2,3$ pairs of small labels and $3,2,1,0$ single middle labels. Adding the distinguished label $h$ to each gives exponent sum $\log_x v+2h$. Every candidate is at least $.5-t/2-.000015$. The minimum is at most $(1+2A+O(1/\log x))/3$, with $A\le .15101$ in the original range and $A\le .15601$ in the extended range. The resulting limits are $.434006\overline6$ and $.43734$, strictly inside $.435$ and $.438$. The lower endpoint has a fixed $.000005$ margin. Choosing just one minimum at the interval midpoints works throughout any sufficiently fine retained product rectangle. No multiplicity correction of three arises.

For (T) the $s$ slot is the single prime of exponent $a$, and its $q$ slot is $p_b p_c e$. Dyadic subdivision of $e$ and the large prime bins means its coefficient is independently recoverable on each box. The product of both slots has exponent between $.500001$ and $.520+.027=.547$ up to fixed scale factors. On the $v$ side, the selected $n$ is a two- or three-prime convolution whose factors have exponent at least $.06760$. Fixing all but one prime reduces its SW condition to uniform prime intervals on a positive-power scale, including a product dyad cut. Repetitions can be restored after boxing at cost $O(x^{1-.06760})$ before weighting. The product convolutions have bounded multiplicity. A single auxiliary prime chosen from the $n$ dyad can be kept fixed independently of $e$, as in [the dispersion reduction](moving-dispersion.md). Any collision with a short factor is handled on the full $q$ slot. No memberwise adaptation to an individual $n$ is required.

A ratio $1+\omega$, $\omega=(\log x)^{-B'}$, partition of the fixed number of labels gives polynomially many log boxes. A crossed proper subproduct face of exponent $\theta$ on the $v$ side costs $O(x\omega+x^{1-\theta})$ multiples, and the total endpoint strips cost $O(x\omega+1)$. The reflected weights have divisor bounds, so Cauchy replaces a discarded count $H$ by $O(\sqrt{xH}\log^{O(1)}x)$. Crossed modulus cuts have reciprocal mass $O((\omega+x^{-.14868})\log^{O(1)}x)$ by fixing the other labels. This also handles ties, and the large $B'$ and then the requested saving in (T) absorb the two losses. Uniform interval estimates allow partial summation for $\log v$.

The local center uses $(e,v)=1$ on all these rows and retains the three large-prime unit conditions initially. The latter may then be dropped in total for $O(x^{1-.14868}\log^{O(1)}x)$ by counting multiples. The same loss pays for replacing $1/\varphi(p_ap_bp_c)$ by $1/(p_ap_bp_c)$. Thus the center agrees with $M_\lambda$ to arbitrary log powers. Each of the four terms vanishes to that accuracy, so multiplying by $-6,6,30,90$ in the original identity preserves the accuracy. The ordinary PNT and reversing the large-prime approximation now give (2).

## 2. Global signed tests and support

Return to $q=p_a p_b p_c$ and $w=a-b$ in the notation of the signed test. Let $I=(x/2,x]$, $L=\log x$, $\Pi=x/(2L)$. For $(e,N)=1$ equation (2) and the elementary baseline progression estimate give (3) with the same singular normalization on both sides. For $\ell\mid(e,N)$ prime the genuine term is zero since the reflected prime would have to be $\ell\le x^{.027}$. The model vanishes for $\ell<y=\exp(L^{1/10})$. For larger common primes use
\[
 \sum_{\substack{e\le x^{.027}\\ \exists\ell\mid(e,N),\ \ell\ge y\ {\rm prime}}}\frac1e
       \ll L\sum_{\ell\mid N,\ \ell\ge y}\frac1\ell\ll L^2/y.
\]
There is only bounded reciprocal mass over $q$. Counting errors cost at most $O(x^{.547})$ before log weights by uniqueness of $qe$. This proves the unrestricted short-array claim. Here $(q,e)=1$ follows directly from the size and prime ranges of $q,e$.

In (4) of [full-layer](full-layer.md) the two summands have disjoint $d_+$ supports. The first divisor coefficient is bounded by two and vanishes above $x^{.5-5\varepsilon/4}$, hence the old Type I estimate applies. The second branch has $d_+=q$ with $\mu(q)=-1$, and every contributing $e=d_-$ has all primes below $z$. The branch is exactly $-3/2$ times the sum in (3) for $\lambda_e=\mu(e)\psi(t(e))$. It has no extra positivity condition, Rosser factor or density price. In particular $\sum_I w_n J(n)=o_\varepsilon(\Pi)$.

On a prime in $I$, $J=1$. On the rough composite part $C$, every $d_-=1$, $\Phi=1$ on $d_+\le Y$ and $\psi(0)=1$. Thus $J=H-g$ there with $g$ equal to $3/2$ times the number of marks. Write $U=\{n\in I:P^-(n)<z\}$. The exact identity is
\[
 \sum_{p\in I}a_p+\sum_U wJ
     =\sum_{p\in I} b_p+\sum_I wJ-\sum_C wJ ,
\]
where $p$ runs over primes. Use $\sum_p b_p\sim\Pi$ and $-wJ\ge bJ-aJ_+$ on $C$. This fixes the sign of the proposed **upper** bound on the small-factor term.

The [compact proof §2](ford-compact.md) works on each branch after Fourier inversion. In the first branch the large divisor sum contains the phase from $t(d_+)$ and in the second it does not. Both have modulus at most $2\cdot2^6$ since $\nu-2\varepsilon>1/7$, and both leave exactly the product over distinct small prime divisors. Its weighted bound at frequency $\xi$ is $O(\eta(1+|\xi|)^{17}\Pi)$ for the indices $P^-(n)<x^\eta$. Hence the loss is $O_{\Phi,\psi}(\eta)\Pi$. For fixed $\eta$ the remaining nonsquarefree indices cost $O_\eta(x^{1-\eta}L)$ by the square count. Fix $\varepsilon$ first, then $\eta$, then take $N$ sufficiently large.

On squarefree $n=pr$ with $p=P^-(n)<z$, the terms for $d,pd$ with $d\mid r$ have opposite signs and identical large parts. Both smooth differences in §4 follow. If $p\ge x^{.027}$ the second difference equals $1_{d_-=1}$. For smaller $p$ one keeps its actual difference, which may also vanish depending on the cutoff. Freezing $t(p)$ on least-prime bands of mesh $\Delta$ costs $O_{\eta,\Phi,\psi}(\Delta)\Pi$ by bounded derivatives and the fixed-floor mass estimate. Removing two smallest primes in the same band has cost $O_\eta(\Delta)\Pi+o_{\eta,\Delta}(\Pi)$ by the two-root argument in [the compact proof §3](ford-compact.md). All remaining coefficients depend on $r$ and fixed external data alone. This restricts the signed statistic in the conclusion. The unrestricted cancellation of (3) cannot simply be applied again after the least-prime cut.

## 3. Combining upper prices and counting overlaps

All six floors exceed $.148$ even with a sufficiently small decrease by $2\varepsilon$. The [previous signed argument](audit-bridge.md) applies uniformly to these fixed polytopes after discarding the $O(\varepsilon+1/L)$ strips and prime repetitions. On the limiting simplex the doubled coefficient on five factors is $H=6-3R$, with $R$ counting pairs above half. Let $K$ be the improved paired envelope on $R=0$, the fallback $k=3.443$ elsewhere. The exact upper-cost difference is
\[
 kH_+-K(H-g)_+=(k-K)H_++K\min(g,H_+).
\]
The first summand permits the old paired gain. The second permits at least $3.34$ per removed positive unit because $K\ge512/153>3.34$. The model pays the full decrement $g$, regardless of sign. This explains why the two gains add even on overlapping regions.

For a marked triple $(a,b,c)$ with $s=a+b+c$, the remaining mass is $r=1-s\in[.48,.5]$. The incidence density on the marked variables is $da\,db\,ds/(abc)$ since $\binom{k}{3}3!/k!=1/(k-3)!$ leaves just the unordered normalization on the remainder. Its single, pair and triple model costs are bounded by $J_{\rm all}$ of the old bridge, using product floor $\nu^2(r-2\nu)$ on the triple simplex.

On a five-factor incidence with ordered remainder $y,r-y$, the condition $y\ge\max(\nu,r-.5+b)$ permits at most one heavy pair. The largest label is $\ge .24>.21550$ so can never be marked. At $R=0$ at most four marks consume $4(3/2)=6$. At $R=1$ the pair $45$ is heavy, so $123$ cannot be marked. If $124,134,234$ all occur, only two can be charged against $H_+=3$. In $124$ the complementary smaller label is the third one. Mark $234$ forces $b\le .156$ and $y\le .520-s+a$. Pair $45$ gives $y\le .5-a-b$, and ordering gives $y\ge b$. Therefore the upper deduction integral for $124$ uses the **new** threshold $.156$, with the original upper limits. Over-subtraction when the overlap is absent is safe. The code uses the lower $b$ edge in the test against last, so all straddling cells are charged. The equality face at the endpoint is null.

## 4. Six replays and independent check

I ran price-free.py for all six arguments, and separately ran the scalar [paired calculation](audit-paired-boxes-numeric.py) and reverse-order mark enumeration of [audit 74 §4](audit-bridge-price.md). In the latter replace all three occurrences of 15400 by 15600 throughout the cell rules, set the price Z to zero and run all six floors. The reverse check uses base-two log reduction and scale $10^{24}$. It gives slightly larger lower sums and exactly the same counts. The actual script uses [bridge-price.py](bridge-price.py) with its global price function set to zero in memory, and passes 15600 as last. This changes both the cap on $a$ and the $b$ threshold in the overlap deduction. The paired baseline uses index 1 only, and the paired boxes use step 75 and their last entry. The optional local multiplier is excluded.

The baseline, pair, mark and total columns are integer lower numerators at $10^{18}$. The final column gives the independent mark numerator at $10^{21}$.

| $10^5\nu$ | baseline | pair | mark | total | retained boxes | alternate mark |
|---:|---:|---:|---:|---:|---:|---:|
| 14970 | -1067948554951282 | 1239396579851907 | 1287078401841676 | 1458526426742301 | 3143837 | 1287078504348654828 |
| 14964 | -1673072853213734 | 1226738582803921 | 1300421528765680 | 854087258355867 | 3194985 | 1300421632654056596 |
| 14960 | -2076882247743143 | 1245894604241940 | 1310049977949797 | 479062334448594 | 3202950 | 1310050083066889234 |
| 14956 | -2481006732685253 | 1244500060028796 | 1318530015338759 | 82023342682302 | 3251010 | 1318530121643998739 |
| 14955 | -2582087136223075 | 1244164664766961 | 1320251984011105 | -17670487445009 | 3250254 | 1320252090683811707 |
| 14950 | -3087785232966584 | 1242505406448660 | 1333045902469712 | -512233924048212 | 3262270 | 1333046010178399388 |

In particular at $.14956$ the total exceeds $.000081$ by $.000001023342682302$. It leaves room for strictly smaller aggregate limiting losses by the parameter order in §2. The four stated rounded constants all follow and exceed their proposed upper tests where specified. Neither negative certificate rules out a different positive estimate.

The additional script SHA-256 values used here are

* [paired-baseline.py](paired-baseline.py)  d6b875c35b98b9a69021d228ac090693fe89be1dfc2c0e3fc90efc34e858722f
* [paired-boxes.py](paired-boxes.py)  f04a4cfbdc81ac62b030867898f2dc5c944e85e61731b72c8b7675490ef0d439
* [audit-paired-boxes-numeric.py](audit-paired-boxes-numeric.py)  b0e808d1ed63bf50fb317ebe0024cf79edd877148f4e7c5f61ad37130022f488

## 5. Uniform positivity on the geometry alone

Here is a direct check that selection by sign drops no geometrically admissible grid box in the six replays. It also gives a continuous variant. Use real logarithmic units for a grid cell with lower edges $a,b,s$ and upper edges $A,B,S$. Write $t=1-S,\ T=1-s$ just in this calculation, so $.48\le t\le T\le .5$ and $T-t\le .0001$. The constraints give $A\le b$, $2B\le s-A$. Put $l=.14950,\ u=.14970$. At any $\nu\in[l,u]$, before integer rounding the upper bound for the model charge is
\[
 \frac{1+\log((.5-l)/l)}{.48}
 +\frac{(.5-3l)^2}{12l^2(.48-2u)} <3.913224.
\]
The good integral is bounded from below by $\log((t-y_0)/y_0)/T$, $y_0=\max(\nu,T-.5+B)$. If $y_0=\nu$, the ratio is at least $.33030/.14970$. Otherwise the following estimates hold.

* When $b<.156$, $B\le .1561$ gives the ratio at least $.3438/.1561$. For $U=\min(.5-a-b,.520-s+A)$ one has $U-b\le .020$ since $A\le b$. In a nonempty deduction the integrand at $t$ is decreasing from $b$ to $U\le .176$. Thus the deduction costs at most $.020/(l(.48-l))<.404779$.
* When $b\ge .156$ there is no deduction away from equality. Here $y_0\le(T-A)/2$. The ratio is at least $(T+A-.0002)/(T-A)\ge .6493/.3505$.

The ratio for $y_0=\nu$ meets both lower bounds. The following exact arithmetic uses the same analytic log bounds as the code but no intermediate rounding.

~~~python
from fractions import Fraction as F
def logbounds(x):
 z=(x-1)/(x+1)
 assert 0<=z<=F(1,2)
 v=2*sum(z**i/i for i in range(1,16,2))
 return v,v+8*z**17/51
l,u=F('.14950'),F('.14970')
m=F('.48')
A=(1+logbounds((F('.5')-l)/l)[1])/m+(F('.5')-3*l)**2/(12*l**2*(m-2*u))
for q,U in [(F(3438,1561),F('.02')), (F(6493,3505),0)]:
 G=2*logbounds(q)[0]
 T=U/(l*(m-l))
 net=F('3.34')*(G-T)-A
 print(float(A),float(G),float(T),float(net))
 assert net>F('.00909')
~~~

The two net values before the factor $3/2$ are greater than $.00909917$ and $.20522464$. For the grid implementation the atanh argument lies in $[0,1/2]$, including the deduction since $U-b\le .020$ and $t-U\ge .304$. With $K=10^9$ the power recurrence has absolute error below $4/K$ by induction using $(1/2+1/K)^2$ as contraction and $(1+1/K)/K+1/K$ for the two fresh errors. Each truncated log sum thus loses at most $72/K$, plus $2/K$ for its upper tail computation. For the deduction, allowing another $8(1/2)^{17}/51$ above the exact logarithm suffices. After the divisions by at least $.48$, the factor $3.34$ and the additional integer roundings the total possible decrease is below $.00002$. All retained cells have positive net. The final factor $1/(ABC)$ uses upper label edges, so multiplying by the cell widths including the final partial widths and rounding down is legitimate.

The same argument at zero cell width proves positive gain density on the entire geometric region with $a\ge\nu$, including the thin parts lost by the grid. At $b=.156$ use the first bound when the overlap deduction is active. The argument of §3 holds for any permitted mark family and the full region has finitely many linear cuts, so it too can be used for the transfer, with at least the reported certified gains. This version changes the remaining signed statistic. It does not transfer a bound from one least-prime window to another.
