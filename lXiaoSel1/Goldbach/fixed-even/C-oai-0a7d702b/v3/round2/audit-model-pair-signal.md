# Independent review of the artificial pair signals

12 December 2026. Audit 85, assignment 1, dioph. All four audit hashes and the five batch 44 hashes checked. Reviewed [model-pair-signal.md](model-pair-signal.md), SHA-256 d7490f09fff4fbf4d9f663606ca12a496bfd548f7eb4b0767aff430c2493c454. Paper review with independent rational and integer arithmetic. The source file is unchanged.

**Verdict.** The stated conclusions pass for the two artificial sequences and the specified statistics. The estimate on multiples, the pointwise properties, and the successive signed limits in §6 are compatible with very different pair signals. They cannot imply doubling or even a relative excess of $.095$ at $\nu=.14970$. This does not give the minimum excess at a genuine Goldbach miss. The two weights lack prime support in the reflected variable. No claim on arbitrary progression discrepancies, all subpower cutoffs at once, or the input (T) for genuine primes is used here.

I obtain the following tighter enclosures for $\lim (Q(a')/V-1)$ by bounding the unsupported part of the sixth moment with a **restricted fifth moment**. In the first line the inner limit is $x\to\infty$ and the outer limit is $\eta\downarrow0$ at fixed $\zeta$. The three scaled limits include all bands at each even target.

| Test | Result |
|---|---:|
| Fixed, then $\eta\downarrow0$ | $7052168083357364051/45000000000000000000= .156714846296830\ldots$ |
| $\nu=.1663$ | $[.09018816,.09020147]$ |
| $\nu=.14970$ | $[.08312415,.08312913]$ |
| $\nu=.14956$ | $[.08306631,.08307124]$ |

## 1. The inputs the models actually meet

I use the notation of the reviewed note, with $c=.14950$ for its $b_0$ and $a<u\le b$ a row band. On $I=(x/2,x]$, the sum of the distinct marked prime logs $U(n)$ is at most one. At the stationary points the cubic reduces to $(145z-53)/72$ and both stationary points are in $(0,.8)$. Together with $g(0)=1$ and $g(1)=0$ this proves $|g|\le1$. Thus $0\le a^*,a'\le2b_n$, and the perturbations vanish pointwise if a prime at most $B=\exp(L^\beta)$ divides the index $n$. This applies to tests supported on those hits. It does not assert the analogous vanishing for factors of $N-n$. At prime indices in $I$ the factor is $\lambda(n)=-1$, $U(n)=0$ and both artificial weights vanish for large $x$. On $P^-(n)>x^c$ the two weights agree exactly.

Use [the unconditional divisor proof, §3, (C)](../scout/audit-unconditional-rough-parity.md). Its original $W$ is this $B$. For any fixed $\beta\in(.1,1)$ one can fix $0<\delta<1-\beta$, giving $x^{.99550}\le x\exp(-L^{\beta+\delta})$ eventually. Equation (C) treats every interval and positive divisor in that range, including nonunits for $N$. In expanding $U^i$, $0\le i\le3$, group equal marks first. For each distinct prime $\ell$ of multiplicity $h$ its weight is $t(\ell)^h$. If $\ell\mid d$, the total cost is at most $\sum_{\ell\mid d}t(\ell)\le1$. Otherwise it is at most $\sum_{\ell\le x^c}t(\ell)/\ell=O(1)$ after the new factor $\ell$ in the least common multiple. The new modulus for $d\le x^{.547}$ is at most $x^{.547+3c}$. This proves the stated interval bound for each modified discrepancy on multiples. Any fixed divisor-function loss after summation is absorbed by changing $A$. In particular the test in [full-layer (3)](full-layer.md) for the selected triples with $e\le x^{.027}$ lies within this support, with at most divisor multiplicity. The cubic argument alone gives no corresponding near-one level. A single fixed $\beta$ covers the hit tests below its own $B$.

## 2. Rows, scales and the two limit operations

Write $\kappa=\log_x R$. By the divisor expansion of the Selberg square in [ford-variance §2](ford-variance.md), the coefficients of its square root before squaring have modulus at most one. For an interval of length $H$, the mass of $W_R$ is $H/G(R)+O(R^2)$. On $\ell\mid r$ with $\ell\le R$, its main density is at most
\[
 \frac{G(R)-G(R/\ell)}{\ell G(R)^2}.
\]
Indeed a Ramanujan term indexed by $m$ with $\ell\nmid m$ is canceled by the $\ell m$ term whenever $\ell m\le R$. The surviving complete second moment is the sum of the remaining $\mu^2(m)/\varphi(m)$ divided by $G(R)^2$. Endpoint errors are still $O(R^2)$ after imposing divisibility.

In a fixed band, exchange $p,r$ so the available length in $r$ is $x/(2p)$ except within fixed-ratio prime intervals about the boundaries. Their harmonic mass is $O_a(1/L)$. The same estimate covers the fixed-radius convention with upper $r$ endpoint $x^{1-\eta}/2$. Consequently, before any external band weight,
\[
 V_{a,b}/\Pi\longrightarrow\kappa^{-1}\log(b/a),\qquad
 \mathbb P(P^-(r)\le Z)
 \ll_{a,b,\kappa} \frac{\log Z}{L}+Lx^{b+3\kappa-1}\quad(2\le Z\le R).
\]
The probability is weighted by $W_Rm_r$. The endpoint cost before dividing by the total is $O(x^b Z R^2)$. Here and below fixed-band parameters have $b+2\kappa\le .24945$, $\kappa\le a/2$. These inequalities cover both tests.

On $P^-(r)\ge y$, the mean of $b_{pr}$ over the complete prime row is $1+o(1)$ uniformly. The inclusion-exclusion and maximal prime-distribution argument in [ford-variance §3](ford-variance.md) excludes one reduced class for each $\ell<y$ not dividing $N$ and none at $\ell\mid N$. The resulting factor is $C_y\prod_{\ell<y,\,\ell\nmid N}(1-1/(\ell-1))/S(N)=1+o(1)$ uniformly. Rows below $y$ cost $O(L^{1/5})$ times an $O(L^{-9/10})$ proportion even in the normalized square. Rows from $y$ to $B$ have bounded means by domination by $2b_n$, so their $O(L^{\beta-1})$ share is harmless. On the rest, $\lambda(pr)=-\lambda(r)$ and $p>B$ for large $x$. Replacing $t(p)$ by $u$ costs $O(1/L)$, apart from the fixed-ratio strip crossing $x^c$. Its mass is negligible. At most $O_a(1)$ primes in the row divide $r$ and $m_r\gg_a x^a/L$. Therefore the normalized row means away from these exceptions are
\[
  1-\lambda(r)G_r+o(1),\qquad
  G_r=1\quad\text{or}\quad g(U(r)+u1_{u\le c}).
\]
The argument of the cubic is at most one since $U(r)\le1-u$. The weighted discrepancy of the first moment is $o(\Pi)$ by the interval test at modulus $p[d_1,d_2]$ for each $p,d_1,d_2$. The cost over the two divisor variables is $O(L^3)$ since $1/[d_1,d_2]=(d_1,d_2)/(d_1d_2)$. The removed diagonal is $O(L^{1/5}V_{a,b}/\min m_r)=o(\Pi)$. Completing the square thus yields
\[
 Q_{a,b}/V_{a,b}-1=\mathbb E G_r^2+o(1).
\]
No independence assumption on $\lambda(r)$ and $U(r)$ is needed. For the first model this gives ratio $2$ and the first moment separately gives equal limiting masses for both signs.

For existence in a fixed band, restrict to $P^-(r)>x^\xi$ with $\xi<\kappa$ fixed. The deleted fraction is $O_{a,b,\kappa}(\xi)+o(1)$ and the remaining square is bounded in terms of $\xi$ by the bounded number of divisors. Prime repetitions there cost $o(\Pi)$ by the sum of the square-divisor bounds. Uniformly on this support the coefficient at a squarefree divisor is $\mu(d)(1-t(d)/\kappa)_++o(1)$ by the formula for $\gamma_d$ in ford-variance §2. The omitted multiples in $G(R/d)$ cost $O_\xi(G(R)x^{-\xi})$. The prime number theorem gives $m_r/\Pi=(1+o(1))/(ru)$ on the band. For each bounded factor count the harmonic measures therefore give a limiting simplex integral with only null hyperplane boundaries and the usual factorial for unsorted labels. Sending $\xi$ to zero proves existence also for the exact square of the cubic.

For the scaled tails let $a=u_j$, $b=2a$, $\kappa=a/2$. On nonempty bands $2aL\ge\log2$. Partial summation of the interval mass gives $\sum_r W_R(r)/r\ll1$ on that band, as in [scale-pairs §2](scale-pairs.md), hence $V_j/\Pi\ll\sqrt a$ including $a^{3/2}$. If $a<L^{-1/2}$, the entire weighted second moment divided by $\Pi$ summed there is $O(L^{1/5}L^{-1/4})$. Otherwise the prime scale has log at least $\sqrt L$. Bonferroni brackets of order $O_A(\log L)$ have moduli at most $\exp(O_A(L^{1/10}\log L))$. The maximal prime theorem used in the row calculation still gives any required power of $L$ by doubling the log saving and enlarging it to pay for normalization. On the rows below $y$ the unweighted bad mass is
\[
 O\left(\frac{x\log y}{(\log R)^2}+x^{2a}yR^2\right)
\]
by the prime exchange and the bounded prime harmonic sum in $[x^a/2,x^{2a}]$. The first term after including $a^{3/2}L^{1/5}/\Pi$ is $O(\sqrt a L^{-1/5})$ since $a\ge L^{-1/2}$. The second is negligible over $O(\log L)$ bands. This proves a tail $O(\sum_{j\ge J}\sqrt{u_j})+o(1)$ even for the full artificial second moments. It also implies negligible artificial diagonals in the limit. Such a diagonal assertion would fail for genuine prime weights, as shown in [scale-tail §6](scale-tail.md).

Hence both limiting procedures in the question give the same result. The scaled mass in units of $\Pi$ is $2\log 2\sqrt\nu/(\sqrt2-1)$, which is $1.294917327337\ldots$ at $.14970$. The relative band weights are $(1-\rho)\rho^j$, $\rho=2^{-1/2}$.

## 3. Conditional averages and a separate derivation of the moment vector

For a squarefree product $d$ of distinct marked primes, let $M$ be its part at primes at most $R$. On multiples of $d$, a Ramanujan term indexed by $mv$ with $v\mid M$, $(m,M)=1$, has its $v$ factor replaced by $\mu(v)$. Orthogonality on the other primes gives the main density
\[
 \frac1{dG(R)^2}
 \sum_{m\le R,\ (m,M)=1}
 \frac{\mu^2(m)}{\varphi(m)}
 \left(\sum_{v\mid M,\ mv\le R}\mu(v)\right)^2.
\]
The divisibility intersection in the divisor expansion costs at most one rounding unit per pair, giving $O(R^2)$ uniformly in $d$. For at most five distinct labels, even with cuts on their exponents, the cost after summing over the row prime and the labels is $O(x^{b+2\kappa+5c})=o(\Pi)$ by $b+2\kappa+5c\le .99695$. Finite step approximations allow bounded piecewise continuous functions of $u$ with null boundaries at the limit. For labels bounded below by $x^\xi$, removing the coprimality condition on $m$ costs $o_\xi(G(R))$ before normalization. Small labels have total contribution $O(\xi)$ after using the bound $4^5$ for the multiplier relative to $1/(dG(R))$, because a block of $h$ equal occurrences has limiting prime measure $t^{h-1}dt$. Accidental equality across distinct blocks in the product measure is negligible by the same truncation. The limiting law of $u$ is $du/(u\log(b/a))$ independently of the mark integration. For the labels of exponent $t_i\le\kappa$, expanding the square and using $G(z)=\log z+O(1)$ for $z\ge1$ leaves
\[
 M_\kappa(t)=\int_0^1
  \left(\sum_A(-1)^{|A|}1_{\sum_{i\in A} t_i/\kappa\le v}\right)^2 dv ,
\]
where $A$ runs over subsets of those labels. In particular $M_\kappa=1$ if there are none and $M_\kappa=t_i/\kappa$ if there is just one.

Here is a shorter moment computation. Use the exponential generating function in an indeterminate $T$ for raw moments. Split equal-label blocks in the expanded square into the four classes outside both selected sets, first only, second only, and common. Outside blocks integrate without constraints over the **whole** interval $[0,c]$, giving the factor
\[
 \mathcal D_c(T)=\exp\left(\sum_{h\ge1}\frac{c^hT^h}{h\,h!}\right).
\]
For the three remaining classes write $p,q,s$ for the sums of block sizes and $m=p+q+s$. Scale their $t$ by $\kappa$ and integrate with both sum constraints. The Dirichlet integral for fixed $v$ has factor $\binom{p+q}{p}v^m/m!$ times the block factorials $\prod(h-1)!$. Indeed the two separate allowances are both $v$ minus the total common size in the integration variables. Integrating their common coordinates gives the beta factor $(p+q)!/(p+q+s)!$ after the two exclusive factorial denominators. Integrating $v$ then changes $m!$ to $(m+1)!$.

Before inserting this last factor $\binom{p+q}{p}/(m+1)!$, the signed sum of the block factorials with exponential denominators has generating function
\[
 \exp\left(\sum_{h\ge1}\frac{-X^h-Y^h+Z^h}{h}\right)
       =\frac{(1-X)(1-Y)}{1-Z}.
\]
The three powers count $p,q,s$. Thus $p,q$ can each be only zero or one after cancellation. For total order $m$, the sum of their coefficients times $\binom{p+q}{p}$ is $1$ for $m=0$, $-1$ for $m=1$ and $1-2+2=1$ for $m\ge2$. Restoring $(\kappa T)^m$ yields the following identity in all justified degrees:
\[
 \mathcal Z(T)=\mathcal D_c(T)
 \left(\frac{e^{\kappa T}-1}{\kappa T}-\kappa T\right)
 \left(1+\sum_{i\ge1}
  \frac{(\min(b,c)^i-a^i)_+}{i\log(b/a)}\frac{T^i}{i!}\right).
 \tag{A}
\]
The last factor is the shift $u1_{u\le c}$. With $c=\kappa=1$ in just the first two factors this gives the low-label raw moments
\[
 (1,1/2,5/6,11/6,73/15,2651/180)
\]
through order five as claimed. No independent-prime approximation below $R$ is valid or used.

## 4. Quantitative check and a sixth-moment improvement

The two bounding polynomials in the note have degree five after cancellation. Their coefficient absolute sums are $25628071/15625$ and $860528/625$. I reproduced these floors at scale $10^{12}$ by (A) using the stated rational inputs for $\log2,\rho$ and 80 scaled bands.

| Test | Lower | Upper |
|---|---:|---:|
| Fixed limit | 153082077437 | 165789410713 |
| $.1663$ | 86428301686 | 101417438846 |
| $.14970$ | 79483771007 | 94526181973 |
| $.14956$ | 79426863290 | 94469805595 |

For the fixed limit one can bypass the product-strip argument in the source. Restrict the band to $u\le \min(\zeta,.02)$. Its complement has relative mass $O_\zeta(1/\log(\zeta/\eta))$ and the integrand is bounded by one. On the restriction all six labels fit since $.02+2\kappa+6c<1$ for small $\eta$. Both extra factors of (A) converge coefficientwise to one. The polynomial
\[
 g(z)^2=1-20z+150z^2-532z^3+945z^4-800z^5+256z^6
\]
applied to the first seven raw moments of $\mathcal D_c$ gives the exact fraction in the first table. In the original strip proof the product of any six marks already lies below $x^{1-\delta}$ for every $\delta<.103$.

For the scaled limit, extend (A) formally to order six. The only unproved contribution is from six **distinct** marks in $U(r)^6$. Every partition with a repetition and every term involving the shift uses at most five distinct marks. Put
\[
 D=(6c+b+2\kappa-1)_+ .
\]
There is no loss when $b+2\kappa+6c<1$, as happens in every band $j\ge2$. In the others use the valid averaging formula for the six distinct labels with total exponent at most $1-b-2\kappa-\delta$ for fixed small $\delta>0$. There are at most $O(x^{1-b-2\kappa-\delta})$ ordered distinct prime tuples there by unique factorization, so the endpoint cost is $O(x^{1-\delta})$. This yields the corresponding restricted integral of the formal sixth moment. For the omitted tuples define $h_i=c-t_i$. They obey $h_i\ge0$ and $\sum h_i\le D+\delta$. Here $D\le .14645<c$ and $D<2(c-\kappa)$, so for small $\delta$ at most one label is at or below $\kappa$. The formal multiplier $M_\kappa$ is therefore at most one. Each distinct mark contributes $dt_i$ since it occurs just once. The omitted **formal** part is nonnegative and at most $D^6/720$ after sending $\delta$ to zero.

To bound the omitted **actual** part retain the first five ordered labels in that deficit simplex. Given those labels in a row, the sum of the weights $t_6$ of all eligible sixth primes is at most
\[
       t(r)-\sum_{i=1}^5 t_i
          \le 1-a-5c+\sum_{i=1}^5 h_i .
\]
This follows by divisibility and distinctness. It still holds when $r$ has additional factors or repeated factors. The five-label calculation applies to the remaining nonnegative weighted expression and its multiplier is again at most one. Integration over the five-dimensional simplex and then $\delta\downarrow0$ give the bound
\[
        (1-a-5c+5D/6)\,D^5/120 .
\]
The labels are ordered throughout. The simplex denominators are volumes, with no further permutation factors. Thus if $C_j$ is the formal evaluation of $g^2$ in (A), the true limiting excess in band $j$ lies in
\[
 \left[C_j-256D^6/720,\quad
       C_j+256(1-a-5c+5D/6)D^5/120\right].                     \tag{B}
\]
For $D=0$ the correction is interpreted as zero.

Using the same 80 weights, the floors of the summed endpoints in (B) in units of $10^{-12}$ are respectively $(90188169176,90201462797)$, $(83124158856,83129119123)$ and $(83066319479,83071234743)$. For the arithmetic errors, $|\rho-\rho_0|,|\log2-\ell_0|<10^{-20}$ follow by squaring and the 25 positive terms for $2\,\mathrm{arctanh}(1/3)$ with its geometric tail. The total absolute error of the first 80 weights is less than $10^{-16}$ by telescoping their powers. Through degree six the formal raw moments are nonnegative by their integral expression, and at most two by the true moment bound of one and the above omitted formal integral. Dependence on $1/\log2$ is affine with nonnegative coefficients, so its perturbation changes each moment by at most $4\cdot10^{-20}$. Since the polynomial coefficient sums are below $3000$ and the omitted true mass is $2^{-40}$, an allowance of $10^{-10}$ covers these endpoints and the original brackets. The opening table rounds further outwards.

## 5. Compact signed signals

The floors here are $.1663$ in the ordinary rule and $.14970,.14964,.14960,.14956$ for the doubled checks. For $\varepsilon<10^{-5}$ all have $\nu-2\varepsilon>c$. I use the selected large triples with exponents at least $\nu$ as in [bridge §1](bridge.md) and the enlarged cells of [full-layer](full-layer.md). For arbitrary cells extending below the floor, the integral in (11) must be intersected with the rough simplex. The identity with unchanged rough discrepancy is asserted only when the rough floor exceeds $c$.

The global sum of either perturbation against either smooth divisor coefficient is negligible by the bound on multiples. The ordinary divisor support ends before the square root, the marked support at $.520+.027=.547$. The [small-factor proof](ford-compact.md) applies to $b_n$ alone by positivity. It bounds the common absolute value majorant of both perturbations after Fourier inversion in the small-divisor argument. For the marked branch the number of large divisors is at most $2^6$ and the short factor has the same product over distinct primes. This gives $O_{\Phi,\psi}(\eta)\Pi$ for indices below the lower threshold. Repetitions on the retained part cost $o_\eta(\Pi)$ by the power threshold and the square-divisor bound. For fixed $\varepsilon,\eta$ the prime-product model limit itself exists by the last-prime proof of [ford-window (6)](../scout/ford-window.md), with any fixed smaller positive lower exponent in place of $.15$. There are at most $1/\eta$ labels, the cutoffs are bounded and piecewise continuous, and labels dividing $N$ have negligible harmonic mass. Thus (10) gives equality of the signed limits upon sending $\eta$ to zero for fixed smooth cutoffs and then $\varepsilon$ to zero. It need not give equality at a given fixed $\eta$.

On the complementary rough indices $-\widetilde w_n=-(-1)^{\Omega(n)}b_n$. This gives the exterior sign $+$ for odd counts and $-$ for even counts. In the ordinary test the resulting constant is $1+I_3-I_4+I_5-I_6$. In the doubled test, write $F_k$ for the ordered convolution of $1_{t\ge\nu}/t$ and $J_{ij}(l,h)=\int_l^h F_i(t)F_j(1-t)\,dt$. The three-factor balanced contribution is $-F_3(1)/3+J_{21}(2\nu,1/2)$. For four factors a largest label above half contributes $+1$, giving $J_{31}(3\nu,1/2)/6$. Five factors have coefficient $6-3R$ with $R$ heavy pairs, giving $F_5(1)/20-J_{23}(1/2,1-3\nu)/4$. Six factors give $10/6!=1/72$ times $F_6(1)$. Adding the prime term gives exactly the displayed $C_*$ of the reviewed paper.

For each marked triple the additional coefficient before the exterior sign is $-3/2$. Sorting its three coordinates cancels that factorial. The remaining $1,2,3$ factors are unsigned ordered convolutions divided by their own factorials, with signs $+,-,+$ respectively. At residual sum $r'=1-s$, this gives
\[
 \tfrac32\left(\frac1{r'}-\frac{F_2(r')}{2}+\frac{F_3(r')}{6}\right)
 =\tfrac32\left(\frac{1-\log((r'-\nu)/\nu)}{r'}+\frac{F_3(r')}{6}\right).
\]
Here $.48\le r'<.5$, so the expression is positive. Multiple incidences are counted additively. The formula does not deduct any overlap term. For the hard variant, [compact-bridge §2](compact-bridge.md) uses nonnegative $\Lambda_1$ and disjoint supports for $\Lambda_0^\pm$ and $\Lambda_1$. On replacing avoidance by the upper polynomial, the absolute discrepancy error is at most the $b$ mass against $(\Lambda_0^+-\Lambda_0^-)\Lambda_1$, plus the stated negligible deletion at primes dividing $N$. The combined exponent remains $.547$. The normalized cost is $O((F(1/\sqrt\eta)-f(1/\sqrt\eta))/(.027-\sqrt\eta))+o(1)$, tending to zero in the specified order. This verifies the same signed expression for its own selected cells.

I used integer enclosures for the convolution recursion. The table gives lower and upper endpoints rounded outwards in units of $10^{-10}$. The doubled rows are before adding the marked integral. The last row is the complete ordinary signal. Both meshes in the first four rows agree with the claimed enclosures after accounting for the original rounding.

| Floor | $M=100000$, scale $10^{12}$ | $M=300000$, scale $10^{13}$ |
|---|---:|---:|
| $.14970$ | $[875740904,879159667]$ | $[876880483,878020071]$ |
| $.14964$ | $[873497037,876920383]$ | $[874638143,875779259]$ |
| $.14960$ | $[872002957,875429363]$ | $[873145083,874287219]$ |
| $.14956$ | $[870510342,873939812]$ | $[871653490,872796647]$ |
| $.16630$ | coarse only | $[1546236657,1547248073]$ |

The ordinary test enclosure lies within $[.154598379,.154750095]$ using the finer mesh. The displayed identity plus the common limit does not assert that either weight has all the properties of a sequence of genuine primes. In particular the actual pair upper estimate and its interaction with a missed even integer remain separate problems.

## 6. Arithmetic reproduction

These independent Python checks use integer or rational operations in the enclosures. The rational input approximations and their error allowance are addressed above. The first routine uses (A) instead of enumerating block partitions.

~~~python
from fractions import Fraction as F
from math import comb
def times(a,b):
 c=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b): c[i+j]+=x*y
 return c
def poly(a,b):return [x+y for x,y in zip(a,b)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def powprod(lst):
 ans=[F(1)]
 for l in lst: ans=times(ans,l)
 return ans
def conv(A,B):return [sum(comb(i,h)*A[i-h]*B[h] for h in range(i+1)) for i in range(len(A))]
def raw(b,n=6):
 D=[F(1)]
 for i in range(1,n+1):
  D.append(sum(comb(i-1,h-1)*b**h*D[i-h]/h for h in range(1,i+1)))
 return D
def T(k,n=6):return [k**i/(i+1)-(k if i==1 else 0) for i in range(n+1)]
c=F('.1495')
g=[1,-10,25,-16]
g2=times(g,g)
lo=poly(g2,powprod([[-256]]+[[-F(x),1] for x in ('.08','.25','.51')]*2))
hi=poly(g2,powprod([[256],[0,1],[1,-1]]+[[-F(x),1] for x in ('.15','.40')]*2))
print('g2,lo,hi',g2,lo,hi)
print('sum',sum(map(abs,lo)),sum(map(abs,hi)))
print('e',conv(raw(F(1)),T(F(1))))
def num(v):return v*10**12//1
z=raw(c)
for P in [lo,hi,g2]: print('fixed',num(dot(z,P)),dot(z,P))
rho=F('.70710678118654752440')
l2=F('.69314718055994530941')
def band(a,b,k,l2):
 H=[1]+[max(0,min(b,c)**i-a**i)/(i*l2) for i in range(1,7)]
 return conv(conv(raw(c),T(k)),H)
for nu in [F('.1663'),F('.14970'),F('.14956')]:
 sl=sh=C=loErr=hiErr=F(0)
 for j in range(80):
  a=nu/2**(j+1)
  k=a/2
  w=(1-rho)*rho**j
  Z=band(a,2*a,k,l2)
  sl+=w*dot(lo,Z)
  sh+=w*dot(hi,Z)
  C+=w*dot(g2,Z)
  D=6*c+2*a+2*k-1
  if D>0:
   loErr+=w*256*D**6/720
   hiErr+=w*256*(1-a-5*c+5*D/6)*D**5/120
 print(nu,num(sl),num(sh),num(C-loErr),num(C+hiErr))
~~~

For the second check each cell stores a lower or upper bound multiplied by $S$. Sign $+1$ stores the lower bound. For layer $k$, use $F_k(t)=k\int_0^{t-\nu}F_{k-1}(s)ds/t$ by symmetry. Pair the smaller prefix with the larger denominator for a lower bound, and conversely for an upper bound. All integration endpoints in this calculation are mesh points. Negative summands reverse the enclosure direction.

~~~python
from fractions import Fraction as F
from itertools import accumulate
def bound(a,M,S,ford):
 data={}; T={}
 for sign in (1,-1):
  f=[0]*a+[sign*((sign*S*M)//(j+(1+sign)//2)) for j in range(a,M)]
  data[1,sign]=f
  for k in range(2,7):
   A=list(accumulate(f,initial=0))
   T[k,sign]=F(k*A[M-a],M*S)
   f=[0]*a+[sign*((sign*k*A[j-a+(1-sign)//2])//(j+(1+sign)//2)) for j in range(a,M)]
   if k<=3: data[k,sign]=f
 res=[]
 for h in (1,-1):
  def J(i,j,l,u,s):
   A,B=data[i,s],data[j,s]
   return F(sum(A[t]*B[M-1-t] for t in range(l,u)),M*S*S)
  v=1-T[3,-h]/3+J(2,1,2*a,M//2,h)+T[5,h]/20
  if ford:
   b=(M-a)//2
   v+=-J(2,1,2*a,b,-h)/2+J(2,2,2*a,b,h)/4-J(2,3,2*a,b,-h)/12-J(2,3,M//2,M-3*a,-h)/6+T[6,h]/48
  else:
   v+=-J(2,3,M//2,M-3*a,-h)/4+J(3,1,3*a,M//2,h)/6+T[6,h]/72
  res.append(h*(v*h*10**10//1))
 return res
for den,S in [(1,10**12),(3,10**13)]:
 for t in [14970,14964,14960,14956,16630]:
  print(den,t,bound(t*den,100000*den,S,t==16630))

~~~
