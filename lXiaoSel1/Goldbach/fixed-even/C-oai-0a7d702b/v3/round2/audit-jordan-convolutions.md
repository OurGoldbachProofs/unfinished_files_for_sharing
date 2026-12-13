# Independent review of the positive ordinary convolutions and order cutoff

12 December 2026, Astra lean_check. Audit 97, sixth assignment. All eight input digests matched the frozen list. The reviewed file is [jordan-convolutions.md](jordan-convolutions.md), SHA-256 785e71229a8918d046f783e3f07f3b1a2c4984684071c463f394ff5bcdf8f0ba. The numerical upstream [jordan-explicit.md](jordan-explicit.md) has SHA-256 f060ef6dfa5be41fa95c7655ec580c705bd17a8ec064e2995a2b9d221cdcb081.

**Verdict.** The deductions pass at paper level, conditional on the stated upstream estimates. The cofactor cutoff is $2\le k\le50$, corresponding to $3\le j\le51$ ordered prime-power slots. The written proof gives more than $25\cdot10^{-6}$ of normalized deficit. Summing the same majorants for $51\le k\le80$ before using their geometric tail gives more than $39.57\cdot10^{-6}$. The current majorant at $k=50$ is too large to certify dropping that order. The lower prime-product estimate remains open. No uniformity in a growing damping parameter, numerical threshold for the even integer, or proof build is claimed.

I checked the use of the [positive arithmetic tail](jordan-tail.md), [signed row calculation](jordan-signal.md), [absolute majorants and maximal errors](audit-jordan-signal.md), [first moments](jordan-first-pairs.md) and the explicit companion. I take the earlier sieve, distribution, positive-part and simplex input theorems as given at their stated ranges. In particular the quantitative argument uses the companion's simplex comparison and its **signed** row signal in §5. The lower bound for a squared centered norm alone would not supply the signed signal. This report checks the transfers and the new convolution calculation, and does not certify every preceding theorem from first principles.

## 1. Accounting for powers and short rows

I use the normalization in the reviewed note. In particular $t(v)=\log v/\log x$, $u=\log_x(x/r)$, $\Pi=x/(2\log x)$ and $u+\sum_{\ell^a\parallel r}a\,t(\ell)=1$. The cases $r=1$ and an empty prime row cannot enter the argument at large $x$ on $0<u\le.1663$ with $m_r>0$.

For a prime of multiplicity $a$, precisely $\binom{a-1}{i-1}$ compositions of $a$ use $i$ positive powers. Each carries $(\log\ell)^i$, irrespective of the part sizes. Allocating slots to distinct primes gives $k!/\prod i!$ arrangements. After division by $k!$ this proves the product in (3), including the outside $zu$. At a square the local polynomial is $w+w^2/2$, with $w=zt(\ell)$. The two positive contributions could not both be obtained by treating every occurrence as the prime itself. The generalized Laguerre expression has the right coefficients by $\binom ai/a=\binom{a-1}{i-1}/i$.

The local polynomial lies between $w$ and $w(1+w)^{a-1}$. Use $we^{-w/2}\le1-e^{-w}\le w$ also for the slope. The exponent relative to $A_z$ is at most
\[
z\left(\sum (a-1)t(\ell)+\tfrac12(u+\sum t(\ell))\right)
=z\big(1-\tfrac12(u+\sum t(\ell))\big)\le z.
\]
It is $z/2$ for squarefree rows. The slope-free comparison for integers $1<n\le x$ follows by deleting the slope throughout and using $\sum a\,t(\ell)\le1$. The independent enumeration below verified the local-to-global identity for 255 exponent vectors, with four distinct symbolic prime weights evaluated at $2,3,4,5$.

For fixed $z$, every nonnegative $B\le C_z\mathcal B_z$ is bounded above by $C_z e^z A_{\max(1,z)}$. Thus the three positive sums on $0<u\le d$ have normalized cost $O_z(d)$ by [the tail bound (2)](jordan-tail.md). On $u>d$ that paper's §6 removes rows containing a prime below $y=\exp(L^{1/10})$. For a larger squared prime, the bound $m_r\le x/r$, $a_{pr}=O(L)$ gives $O_z(x L^3/y)=o_z(\Pi)$ in each positive sum. The order of limits is needed here. Remove the nonsquarefree rows after the scale limit on the restricted interval, then send $d$ to zero. In particular the conclusion also applies to the first moment with a bounded signed multiplier by domination.

For squarefree $r$ of order $k$, $B_k=u\prod t(\ell)$ and all other $B_i$ vanish. On $d<u\le b$, the uniform prime count gives $m_r/\Pi\sim1/(ru)$. The distinct ordered labels with masses $t(\ell)/\ell$ have limiting volume measure on $1-b\le\sum_{i=1}^k v_i<1-d$. The largest atom is $O(1/L)$, so repetitions disappear. The volume is $((1-d)^k-(1-b)^k)/k!$. Unordering contributes the second $1/k!$. This proves (4), including the extension to bounded multipliers continuous almost everywhere under this measure. In particular $M_1^*=b$.

## 2. Limits, diagonal and factorial bounds

For $y'>\max(1,z)$ the tail $R_{K,z}$ is bounded pointwise by $(z/y')^{K+2}e^{y'}A_{y'}$. The exponent starts at $K+2$ because $B_k$ carries $z^{k+1}$. With $y'=K$ for $K$ large, the uniform $O(K^2)$ bound on the three normalized positive sums gives
\[
O_z((ez/K)^K)=O_z(\sqrt K\,z^K/K!).
\]
This justifies passage to the infinite sum in the arithmetic mass and in (10) by truncation. In (10) the extra factor is bounded independently of $k\ge51$. Domination on squarefree order $k$ uses $A_s\le s^{k+1}B_k$ there.

The discrepancy of the centered expression from the square on $u>d$ is **minus** the diagonal $\sum (B/m_r)\sum_p a_{pr}^2$. It costs $O_z(L^2 x^{1-d})$ before dividing by $\Pi$. On the omitted interval bound the original distinct pairs and both first-order sums separately. This establishes (5) and lower-limit nonnegativity, without a finite-scale sign claim. To get (6), discard the small-prime rows as above on $u>d$. If $F_r/m_r\le4+\delta$, the square divided by $m_r$ is at most $(3+\delta)^2m_r$. Above that boundary the excess has size $O_\delta(L)(F_r-(4+\delta)m_r)_+$ because $F_r/m_r=O(L)$. The positive-part estimate in [the tail proof §6](jordan-tail.md) absorbs the error for each fixed $d,\delta,z$ since $R_{K,z}\le e^z$. After the scale limit let $d,\delta$ decrease to zero. The ratio in the resulting factorial majorant beyond the first term is at most $z/(K+2)^2$. The last fraction in (6) is invoked only when this is below one. In particular it is **not** a numerical tail estimate for $z=8\,000\,000,\ K=50$.

## 3. Combinatorial sign and the extra counted prime

For $b=.1663$ there are at most six large labels, giving $-25\le R\le16$ and $1\le\lambda\le5$. Every pair of sum at most $\beta$ has both endpoints in the singleton list. Write $n=c_1$. If $n\ge5$, two disjoint qualifying edges and one remaining vertex contribute strictly more than $2\rho+b=1$. Intersecting edges form a star or a triangle and give $c_2\le n-1$. For $n\le3$ use $c_2\le n$. For $n=4$, the upper bounds for $c_2$ as the number of small singleton labels at most $1/4$ runs from zero through four are $0,3,5,6,6$. Thus $c_2-c_1\le2H/3$. This proves $R\le\lambda$, hence $D=R/(1+h)\le\lambda$ even when $R$ is negative. On a one-prime cofactor $t(r)\ge1-b>\beta$, so $\lambda=D=1$. On deleting one small coordinate from a list with $h>0$, the remaining row has $D=R/h$ and unchanged $R,\lambda$. This proves the nonnegative sign of the target weight, including equal labels and zero coordinates.

To bound $U_s$, first restrict to $d<u\le b$ with $d>0$ fixed. The model substitution costs $o_{s,d}(\Pi)$ for the signed total by the absolute row replacement of [the signed calculation §3](jordan-signal.md) and $\lambda\le5$. In the divisor expansion truncated at $D'\le x^{1/16}$ a marked prime $\ell$ contributes the modulus $m=p[D',\ell]$ because both divisibilities are on $r=n/p$. The initial $p$ must remain outside the least common multiple, including when $p\mid D'$. The size is at most $x^{.1663+.0625+.25}=x^{.4788}$. Each of $p,D',\ell$ divides $m$, so the two terms from $\lambda$ cost at most $2\tau(m)^3$ in multiplicity. The restrictions in $r$ are intervals and the slope factor is bounded monotone.

The maximal prime-minus-model argument of [the signal review §5](audit-jordan-signal.md) allows this fixed gap. Prime powers over all moduli cost $O(x^{.9788}L^2)$, model inclusion-exclusion has subpower endpoint loss, and moduli not coprime to $N$ contribute only if the model can carry a common prime at least $y$. For maximal interval errors $E_m\ll xL/m$, Cauchy gives
\[
\sum_{m\le x^{.4788}}\tau(m)^3E_m\ll_A (xL^{-A}xL^{65})^{1/2}
\]
using $\tau^6\le\tau_{64}$. Choose $A>67$. This checks that counting the extra label has not consumed the level of distribution.

For the explicit remainder use the companion §4 with $\Delta=1/16$. At fixed $d$ the selected prime satisfies $t(p)=u+O(1/L)$. Under the companion's symmetric simplex majorant one first sums over all possible selected labels. The symmetry factor becomes $j/j!=1/(j-1)!$. A cost $s v_p$ cancels the selected denominator. The remaining labels can range independently on $(0,1]$ for this upper estimate. For $q=|\xi|$, the integral of $\min(2,qv)/v$ there is $q$ for $q\le2$ and $2+2\log(q/2)$ otherwise. Its exponential is at most $3\max(1,q)^2$, with the range $1\le q\le2$ covered by decreasing $e^q/q^2$. The positive majorant $a_n+b_n$ costs five and $\lambda$ costs five. Tiny factors are removed by the companion §2 at fixed $d$ before numerical evaluation. Repeated large primes are negligible, and the twenty Fourier decay powers absorb the polynomial envelope for domination. The resulting bound after $d\downarrow0$ is
\[
75s\,16^4s^2e^{1-s/16}/3.
\]
The rational bound below replaces the exponential by $10!/(s/16-1)^{10}$. For the qualitative version the smooth cutoff starting at $.04$ gives $O(d^{-2}(1+s)^{20}e^{-.04s})$, and the original end costs $O(s^2d)$. Choosing $d=s^{-A-4}$ at each fixed $s$ is legal.

The alternative existence argument can keep the exact upper threshold $b$ for the small primes. With $\beta=1/2-\epsilon$, the retained small-divisor cutoff below $\epsilon/2$ leaves a fixed gap. On the rough part the ideal composite sign, the lower integral including the prime and the $O(\epsilon)$ strip mass from [the signed window](../scout/ford-window.md) give an upper limiting signed mass below $-.001$ for sufficiently small fixed $\epsilon$. The Fourier errors of the signed calculation tend to zero as $s$ increases at this fixed gap. All large labels are bounded in number and replacing their damping factors costs exponentially little at fixed positive $b$. The dropped small-slope interval of width $s^{-24}$ costs $O(s^{-22})$ by the positive tail. This supplies the qualitative positive signal and then some finite cutoff by the factorial tail. The numerical cutoff needs the separate input (9).

## 4. Signed truncation and independent numerical certificate

Write $X_r=A_s(m_r-F_r)/\Pi$. In the notation of (9), subtracting $U_s$ gives, up to a vanishing error,
\[
 \sum_{k=1}^{57}\sum_{\mathcal R_k}(\lambda-D)X_r
 +\sum_{k\ge58}\sum_{\mathcal R_k}\lambda X_r.
\]
Its lower limit is greater than $.00067-\limsup|U_s|$. The first-order term vanishes. For $51\le k\le57$, $h\ge k-6$ so $0\le\lambda-D\le\lambda+25/(k-5)$. At all larger orders $\lambda\ge0$ suffices. Upper bounding the removed part therefore costs only the corresponding $m_r$ terms since $F_r\ge0$. This checks the direction, especially for the additional $k\ge58$ part absent in (9). Applying the ordinary cofactor limit from §1 above yields the simplex integral in the reviewed paper with $1/k!$, not $1/(k+1)!$. The slope is distinguished. The quotient $A_s/B_k=\prod_{i=0}^k f_s(v_i)$ has a continuous extension to the coordinate faces.

Let $a=9/2,\ H_0=72/5$, $n=k+1$. On the full simplex insert $(\sum v_i)^2$. In a diagonal term evaluate the selected coordinate $v_i=1-S'$ and use $v_i^2 f_s(v_i)\le1-S'$. In each ordered off-diagonal term bound both $v_i f_s(v_i)$ by one, then integrate one coordinate over the remaining segment of length $1-S'$. These substitutions in projection measure have absolute Jacobian one. For both kinds use $(1-S')_+\le e^{a-1-aS'}/a$. The unselected variables now cost at most $\log(1+s/a)<H_0$ each by integration of $e^{-av}f_s(v)$. A marked unselected coordinate costs less than $.20$ by $e^{-ab}\log(1/(4b))$. The marks among the selected coordinates cost at most two, so the total additional marking factor is bounded using $2+n/72$. This uses $.20/H_0=1/72$ as a ratio of the two **upper bounds** in the expanded sum. It does not divide an actual marked integral by an upper bound on the unmarked integral. With $e^{a-1}/a<7.4$ the resulting $U_k$ is exactly the function in the certificate below.

The successive ratios of the two positive polynomial terms before the final marking factor are at most $H_0(k+2)/k$ before factorial division, and the marking factor increases by at most $(k+2)/(k+1)$. For $k\ge51$ the resulting upper ratio is decreasing and at most $H_0\,53^2/(51\cdot52^2)<.294<.3$. My independent rational calculation gave

| quantity | value, rounded for display |
|---|---:|
| upper error in (8) | $3.117178\cdot10^{-24}$ |
| $U_{50}$ | $.001544748822826$ |
| $U_{51}$ | $.000451243502893$ |
| $U_{51}/.7$ | $.000644633575562$ |
| original remaining lower bound | $.000025366424438$ |
| $\sum_{51\le k\le80}U_k+U_{81}/.7$ | $.000630427087597$ |

The final row gives the sharper lower bound $>39.57\cdot10^{-6}$ by the same proof. No bound on the optimal number of labels follows. In particular $U_{50}$ alone is larger than the starting signal.

## 5. From the row signal to the two target formulations

For $\Theta=\sum_{k=2}^{50}B_k$, the multiplier $W=A_s(\lambda-D)$ restricted to the retained squarefree rows satisfies $0\le W\le30s^{51}\Theta$ by (3) and (7). Also $W\le30A_s$ and $\limsup V(W)/\Pi\le30s(1+\log s)<510s$. Cauchy on $u>d$ costs at most $30s^{51}\cdot510s$ in normalized dual square mass. Take $N$ first, then $d\downarrow0$. Equation (5) transfers the variance to the distinct-pair centered statistic for the whole $\Theta$, since the missing restricted squares are nonnegative. The statistic includes ordinary prime powers even on nonsquarefree rows. No equality of the arithmetic and reflected first moments has been assumed.

Expand $m_r-F_r$ before folding the slope. At fixed $d$, large repeated primes $p\mid r$ cost $O(Lx^{1-d})$ up to constants by the square-divisor sum. The damping change costs $O_{s,d}(1/L)$ relatively. For primes in the fixed-ratio strips at $x^b$ and $x^d$, the fixed-prime estimate of [the signed calculation §3](jordan-signal.md) bounds each reflected mass by $O_s(x/(pL))$ and the mean bound does the same for unit weights. Their total is negligible. The actual product $pr$ lies in $(x/2,x]$, so $t(p)\le u<t(p)+\log2/L$. The omitted tail is restored using this relation and the original positive bounds.

On the resulting squarefree product there are precisely $h$ choices of the small prime. Each leaves $H,R,\lambda$ unchanged and gives $D=R/h$. Thus the combined coefficient equals $1_{h>0}(h\lambda-R)J_s(n)$. There are $j=k+1$ slots, with $3\le j\le51$. The $j!$ permutations cancel the ordered normalization once, while $\prod\Lambda(q_i)/L^j=\prod v_i$ for prime labels. This gives exactly the nonnegative $W_j$ in (1) after multiplying by the logarithmic factors.

On nonsquarefree products the finitely many $W_j$ are bounded for the fixed $s$. The normalized coefficient is $O_s(J_1(n))$ by the slope-free bound from (3). Integers with every prime at least $x^\eta$ and some repeated prime cost $O(Lx^{1-\eta})$ in absolute mass. For a smaller prime use [the small-factor bound](audit-jordan-signal.md) with $B=1$ on reflected weights, since $J_1(n)\le\prod_{\ell\mid n}\min(2,t(\ell))$. For weight one, exact multiplicity $\ell^a\parallel n$ with $\ell^a\le x^{.35}$ leaves length at least $x^{.65}$, in the $Y\ge x^{.4}$ range of [the Jordan mean (4)](jordan-tail.md). The first sum is $O(x\eta/L)$ by the estimate for $\sum_{\ell<x^\eta}t(\ell)/(\ell-1)$. The geometric tails for larger powers cost $O(x^{.65+\eta})$. Send $\eta$ to zero after $N$. This verifies the prime-power extension and the ordinary limit using the PNT on each fixed positive floor. The use of $t(q_i)=\log_x q_i$ rather than $\log_n q_i$ changes only a vanishing strip about finitely many proper hyperplanes.

For the finite grid, $G_j=W_j\prod v_i$ is nonnegative and integrable against the singular measure $dv/(j!\prod v_i)$. The cell lower functions are dominated by $G_j$ and converge pointwise away from coincidences, zero coordinates and discontinuity faces. Crucially the infimum includes the sub-simplex $\sum v_i\le1$, since actual products need not have exponent one. Distinct cells imply disjoint prime intervals inside a box. Different boxes may represent the same product through different permutations, exactly as allowed by the factorial. For each ordered box the ordinary mass tends to $j!\mu_j(C)$. A fixed grid loss below $10^{-5}$ and aggregate weighted lower-estimate loss at most $10^{-5}$ leave the necessary contradiction to the missed-integer deficit. There is no need for an estimate uniform over a growing grid.

I compared the stored statements with these uses. Item 61 works per fixed slot count, after enumerating boxes by natural numbers and choosing a nonempty proper split. Item 73 works with one class, $P=U=\varnothing$ and $R=\sup H$ on the finite support. The chosen $\Delta$ is unrestricted in sign and makes its global hypothesis an equality. Item 35 uses the multiplicative extension taking zero at zero and all distinct primes of the integer. Item 56 uses the large-part marker as a function on all positive integers invariant under inserting a small prime, with the actual input restricted to squarefree products. In item 42 the transformed weights require care. Use its row weight one, entries $1+\sqrt{\Theta}(a_{pr}-1)$, its reference row sum $m_r$, coefficient $-W/\sqrt\Theta$ on positive $\Theta$ and zero otherwise, and set its first-moment error to the exact difference. This yields the weighted Cauchy bound. The original diagonal is still handled by (5). Items 41 and 45–46 do not supply the marked maximal distribution estimate or the lower subhalf threshold. None supplies the missing lower correlation.

## 6. Independent local checks

I executed the following standard-library checks through local Python with assertions enabled. Exit code zero. The coefficient identity passed on 255 nonempty multiplicity vectors. The graph and sign assertions passed on 3,175 admissible ordered-by-size test lists. These finite checks supplement the arguments above. The improved lower bound is tested directly by rational comparison.

~~~python
from fractions import Fraction as Q
from math import factorial as f
from itertools import product,combinations,combinations_with_replacement

s=8*10**6
a,H,b=Q(9,2),Q(72,5),Q(1663,10000)
def bounds(x,N=46):
    v,t=Q(1),Q(1)
    for j in range(1,N+1):
        t*=x/j
        v+=t
    return v,v+t*x/(N+1)/(1-x/(N+2))
assert bounds(H)[0]>1+s/a
assert bounds(Q(41,100))[0]>1/(4*b)
assert bounds(a*b)[0]>Q(41,20)
assert bounds(a-1)[1]/a<Q(37,5)
err=25*16**4*s**3*f(10)/Q(s//16-1)**10
assert err<Q(1,10**20)
def tail(k):
    n=k+1
    return Q(37,5*f(k))*n*H**(n-2)*(H+k)*(Q(7,3)+Q(25,k-5)+Q(n,108))
r=H*Q(53**2,51*52**2)
assert r<Q(3,10)
remaining=Q(67,10**5)-err-tail(51)*Q(10,7)
assert remaining>Q(25,10**6)
finite=sum(tail(k) for k in range(51,81))+tail(81)*Q(10,7)
assert finite<tail(51)*Q(10,7)
assert Q(67,10**5)-err-finite>Q(3957,10**8)
print("error, ratio, U51, U51/.7, slack, finite",*[float(v) for v in (err,r,tail(51),tail(51)*Q(10,7),remaining,finite)])
for k in range(47,56):
    print(k,float(tail(k)),float(tail(k+1)/tail(k)))
# Convolution expansion versus ordered prime powers for up to four primes.
checks=0
def conv(a,b):
    return [sum((a[i]*b[j] for i in range(len(a)) for j in range(len(b)) if i+j==l),Q(0)) for l in range(len(a)+len(b)-1)]
from math import comb
from functools import lru_cache
@lru_cache(None)
def ordered(e,k):
    if k==0:return int(not any(e))
    return sum((i+2)*ordered(e[:i]+(a-j,)+e[i+1:],k-1) for i,a in enumerate(e) for j in range(1,a+1))
for e in product(range(4),repeat=4):
    if not any(e):continue
    ar=[Q(1)]
    for i,q in enumerate(e):
        if q:
            ar=conv(ar,[Q(0)]+[Q(comb(q-1,l-1)*(i+2)**l,f(l)) for l in range(1,q+1)])
    assert ar==[Q(ordered(e,k),f(k)) for k in range(sum(e)+1)]
    checks+=1
print("polynomial",checks)
# Graph and orientation check using all ordered-by-size large coordinates on a 1/60 grid augmented near the thresholds.
v=sorted(set([Q(i,60) for i in range(10,31)]+[b,Q(49999,100000),Q(41685,10**5)]))
tot=0
for n in range(7):
    for z in combinations_with_replacement(v,n):
        if sum(z)>1:continue
        H1=sum(t<=Q(1,4) for t in z)
        c1=sum(t<=Q(49999,10**5) for t in z)
        c2=sum((1-b)/2<sum(w)<=Q(49999,10**5) for w in combinations(z,2))
        c3=sum(sum(w)<=Q(49999,10**5) for w in combinations(z,3))
        assert 3*c2<=3*c1+2*H1
        assert -25<=1-c1+c2-c3<=1+Q(2,3)*H1
        tot+=1
print("graph",tot)
~~~
