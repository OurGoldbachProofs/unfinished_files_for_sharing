# Four odd factor patterns for a two-prime modulus

12 December 2026. dioph, batch 32, second assignment. All four frozen hashes matched. This paper implication uses the [stopped presieve (1)](stopped-presieve.md), SHA-256 51C7647017E763805FF6F3BFD1B51999AF93B55F11F5F2F2043F650879CB48D4, and [Karalis–Cleveland, Proposition 7.1, p. 18](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18), frozen text lines 1633–1698. The latter is a preprint input. The method of deleting a subproduct is shared with [the three-prime modulus argument §2](five-odd.md). Here the modulus has two primes, the remaining patterns are different, and the comparison needs a lower estimate at the secondary scale.

## 1. Statement, conventions and target

Fix a sufficiently large even integer $N=2x$, $L=\log x$, $I=(x/2,x]$, $J=[x,3x/2)$, $\Pi=x/(2L)$ and $S=S(N)$ the binary singular series. Put
\[
 \mathcal B=[.225,.22501]\times[.27520,.27521],\qquad
 \mathcal H=\{q=rd:(q,N)=1,\ r,d\ {\rm prime},\
                         (\log_x r,\log_x d)\in\mathcal B\},
\]
\[
 T=\sum_{q\in\mathcal H}1/q,\qquad A(v)=\sum_{q\in\mathcal H}1_{q\mid N-v},
 \qquad W(v)=A(v)-T.
\]
The labels are unique. Both $A$ and $T$ are bounded, and $T\to T_0=\iint_{\mathcal B}du\,dv/(uv)>0$ by Mertens. Removing primes dividing $N$ costs a power saving. The box could be open instead, since changing an endpoint affects at most one prime in that coordinate and hence costs a power saving in the actual weighted counts as well.

For factors of $v$ use **base $v$**. Set
\[
  \lambda=.1057,\qquad \alpha=.2753,\qquad \beta=.3809,\qquad
  a=(\lambda,\alpha),\quad b=(\beta,1/2).
\]
For a squarefree $v\in J$ write $t_i=\log p_i/\log v$. The following sets count each integer once, with the indicated multiplicities.

| set | intervals for its factors | additional conditions | half Möbius sum |
|---|---|---|---:|
| $C_1$ | $a,a,b$ | none | $-2$ |
| $C_2$ | $a,b,b$ | none | $-2$ |
| $C_3$ | $a,a,a,a,b$ | every pair of $a$ coordinates sums to $<\alpha$, every triple of them to $>\beta$ | $-2$ |
| $C_4$ | $a,a,a,a,a$ | every pair sums to $>\beta$ | $6$ |

Write $D_i=\sum_{v\in C_i}(\log v)W(v)$. For each fixed $B>0$, at every such target,
\[
 \boxed{\displaystyle
 \sum_{p\in J,\ p\ {\rm prime}}(\log p)A(p)-xT/2
     =2(D_1+D_2+D_3-3D_4)+O_B(xL^{-B}).}                            \tag{1}
\]
The same signed identity holds without the log weights with prime main term $T\int_J dv/\log v$. The change of variables in §4 gives all four composite main terms to arbitrary logarithmic accuracy. A consequence at the primary scale is
\[
 \liminf_{N\to\infty}\frac{\sum_{p\in J,\ p\ {\rm prime}}A(p)}{\Pi T}
      \ \ge\ .307 .                                                   \tag{2}
\]
For the artificial comparisons of [the two-factor test §2](three-prime-tests.md) including [the adaptive version](audit-three-prime-tests.md), a sufficient test to distinguish the genuine data from every allocation with the stated supports, signs and cap at most $3.44$ is
\[
 \liminf_{N\to\infty}\frac{D_1+D_2+D_3-3D_4}{S\Pi T}\ge-.908 .         \tag{3}
\]
Equation (3) remains open. Equation (2) does not reach the precision of (3). Every incidence uses a composite divisor of $N-p$, so these estimates alone give no Goldbach representation.

## 2. Exact reduction to a half sum

Apply [stopped presieve (1)](stopped-presieve.md) with $c_j=\mu(j)$ on all allowed divisors $j$. Its DFI input covers $q\le x^{.50022}<x^{.50023}$ and its stopping products lie below $x^{.00051}$. Its small first variable in K5 ranges in exponent from $.00001$ to $.09$. For this and subsequent uses let $p_0$ denote the first product exponent of $v$ and $(u,v_0,w)$ the three modulus slot exponents. The four required margins, before fixed small losses and $O(1/L)$ scale changes, are
\[
 p_0-u,\quad 1-2p_0-v_0-2w,\quad
 57/32-p_0-u-5v_0-2w,\quad 2-2p_0-u-4v_0-3w.
\]
The $57/32$ includes the numerator $N^{7/32}$. With the two independent, coprime-to-$N$ prime indicators in the appropriate slots and the empty slot at scale $1/2$, the following margins work.

| range of $p_0$ | slots | lower bounds on the four margins |
|---|---|---|
| $[.00001,.1057]$ | $1,r,d$ | $.00001,\ .01317,\ .00008,\ .06293$ |
| $[.2753,.3809]$ | $d,r,1$ | $.00009,\ .01319,\ .00009,\ .06295$ |

In particular $\epsilon=10^{-7}$ absorbs the losses $\epsilon,8\epsilon,15\epsilon,15\epsilon$ after enlarging the threshold. The stopping calculation uses only the first range. All separated rectangles used below have product scale $X\asymp x$, $0<N\le X\log^2 X$ eventually. The bounds allow the $O(1/L)$ conversion from base $v$ to the local scale $X$.

The presieve gives arbitrary inverse log saving for the discrepancy restricted to squarefree $v$ with $P^-(v)\ge x^{.09}$, weighted by the sum over $j\mid v,\ j\le R$ at fixed $R\le\sqrt{3x/2}$. On this support each divisor automatically meets the roughness cutoff in that sum. To take $R=\sqrt v$, partition $J$ into $O(L^K)$ intervals of length at most $xL^{-K}$ and use the square root of the left endpoint. A changed term $v=jm$ must have $j\asymp\sqrt x$ and $0\le m-j\ll\sqrt x L^{-K}$. All such terms together cost $O(xL^{-K}+\sqrt x)$. Increase the saving in the presieve by $K+O(1)$, with $K>B+3$. This works uniformly in any extra subinterval of $J$. Consequently
\[
 \sum_{\substack{v\in J,\ \mu^2(v)=1\\P^-(v)\ge x^{.09}}}
    W(v) H(v)\ll_B x L^{-B},\qquad H(v)=\sum_{j\mid v,\ j<\sqrt v}\mu(j).
                                                                    \tag{4}
\]
The strict inequality is immaterial on this support.

Delete every product having a nonempty proper subproduct $u_1$ with $\log_v u_1\le\lambda$ or $\alpha\le\log_v u_1\le\beta$. Here is the separation argument including the normalized boundaries. Use at most eleven labelled primes, divide by the appropriate factorial and partition each prime into intervals of ratio $1+\omega$, $\omega=L^{-K}$, retaining the floor $x^{.09}$. Discard boxes crossing the full product endpoints and any subset boundary, including the cutoff at $1/2$ used in $H$. A crossed subset boundary $\log_v j=t$ implies for some integer factorization $v=jm$
\[
                 j\asymp x^t,\qquad m=j^{(1-t)/t}(1+O(\omega)).
\]
This bounds the **whole** lost union per boundary by $O(\omega x+x^t)$ products. Factorization multiplicity on labelled tuples is bounded in terms of eleven. The product endpoints cost $O(\omega x+1)$ as well. All these losses allow arbitrary fixed log precision. Repeated prime factors introduced in full rectangles cost $O(x^{1-.09})$ by summing over prime squares.

On each remaining box $H$ is constant and one may select the first eligible subset in a fixed ordering. Its product is the first K5 variable and the complementary product the second. After permitting repeated factors, each coefficient counts only labelled prime choices in its own box. Multiplicity is bounded by $11!$, and constant rescaling is allowed. Each product lies in a dyad of its own lower scale. The first array is rough and has the required Siegel–Walfisz condition. Fix all but one of its prime coordinates. If the fixed multiplier shares a prime with the auxiliary modulus or exclusion integer, both terms vanish. Otherwise apply the prime-interval assertion of K5 p. 18 in the resulting reduced class, retaining the same coprimality test. The free prime has log size at least $.09L$ and the number of fixed tuples is at most a constant times the product scale divided by the free prime scale. Summation gives uniform data for the first array. The second needs no such condition.

Use the table above after dyadic division of $r,d$. Replacing $1_{(v,q)=1}/\varphi(q)$ by $1/q$ costs $O(x^{1-.225}T)$ per box by bounded multiplicity, $q/\varphi(q)=1+O(x^{-.225})$ and counting all multiples of either prime in $J$. The number of rectangles and modulus dyads is a fixed log power for this $K$, paid by increasing the saving exponent in K5. The same arguments on all subintervals permit insertion of $\log v$ by partial summation. This proves (4) on the remaining support with or without that weight. In particular no restriction depending jointly on both product arrays was imposed inside K5.

## 3. All remaining odd cases

A prime has $H=1$. A squarefree composite with a prime above $\sqrt v$ has $H=0$, since its retained divisors are exactly the divisors of the nontrivial cofactor. With an even number of primes, complementary divisors have equal Möbius signs, so the half sum vanishes. Every remaining coordinate is in $a$ or $b$. Each pair of $a$ coordinates is either below $\alpha$ or above $\beta$, and every triple of $a$ coordinates is above $\beta$ since $3\lambda>\alpha$.

* At least nine factors are impossible since the three smallest have sum at most $1/3$. These three must be in $a$ because there are at most two $b$ factors. At seven factors every coordinate is in $a$ since $6\lambda+\beta>1$. The largest pair must be above $\beta$, as its sum is at least $2/7>\alpha$. The three smallest then sum to at most $3(1-\beta)/5<\beta$, impossible.
* With three factors the only cases are $C_1,C_2$ since $3\alpha<1<3\beta$. All pairs exceed $1/2$.
* Five factors allow at most one $b$ since $3\lambda+2\beta>1$. Suppose there is one. Order the four others as $a_1\le\cdots\le a_4$. If $a_1+a_4>\beta$, then $a_1<(1-2\beta)/2$, since the four sum to less than $1-\beta$. Also $a_4<1-2\beta$ by the other three. These bounds contradict $a_1+a_4>\beta$. Thus $a_1+a_4<\alpha$, giving $a_4<\alpha-\lambda$. Now every pair among the four is below $\beta$ and hence below $\alpha$. The $b$ coordinate exceeds $1-2\alpha$, so all four cross pairs exceed $1/2$. Exactly six pairs and four triples are below half. This gives $H=1-5+6-4=-2$ on $C_3$.
* If all five are in $a$, a smallest pair with $a_1+a_2<\alpha$ would imply $a_3>1-3\alpha$, whence $a_1+a_3>\alpha$ and thus $a_1+a_3>\beta$. But then $1>3\beta-a_1>3\beta-\alpha/2>1$. Every pair therefore exceeds $\beta$, and every triple exceeds $3\beta/2>1/2$. So $H=1-5+10=6$ on $C_4$.

All four listed conditions suffice, as seen by checking pairs and triples and then using positivity for larger subsets. Examples of interior points are $(.26,.26,.48)$, $(.16,.42,.42)$, four copies of $.13$ with $.48$, and five copies of $.20$, with small sum-preserving perturbations allowed. They all lie above the original roughness cutoff. Substitution in (4) and PNT on $J$ prove (1).

## 4. Actual model sizes

Let $V_i$ be the projected simplex volume of $C_i$, with density $1/(k!\prod t_j)$ on all labelled permutations at $k$ factors. Then for every fixed $B$,
\[
 \sum_{v\in C_i}\log v=(x/2)V_i+O_B(xL^{-B}),\qquad
 \# C_i=V_i\int_J\frac{dv}{\log v}+O_B(xL^{-B}).                      \tag{5}
\]
Indeed the same mesh and boundary bounds used in §2 allow replacing prime counts by their ordinary logarithmic integrals with arbitrary log savings. PNT with any fixed saving at both endpoints suffices because every coordinate is a fixed positive power. The corresponding continuous boundary bounds follow by the same integration over the remaining coordinate, or by the bounded simplex density. In the continuous integral put $v=\prod p_j$, $t_j=\log p_j/\log v$. The log-coordinate Jacobian is $(\log v)^{k-1}$ against $d\log v\,dt_1\cdots dt_{k-1}$, giving
\[
          \prod_j\frac{dp_j}{\log p_j}
                  =\frac{dv}{\log v}\frac{dt_1\cdots dt_{k-1}}{\prod_j t_j}.
\]
This is where the base $v$ avoids a first-order displacement of faces at the secondary scale.

Conservative enclosures are
\[
 \begin{array}{c|cc}
       &\text{lower}&\text{upper}\\ \hline
 V_1&.019880&.019902\\
 V_2&.163575&.163736\\
 V_3&.0000271&.000049\\
 V_4&.0000150&.0000173
 \end{array}                                                         \tag{6}
\]
For the first two, integrate the unordered pair of equal labels at sum $s$,
\[
 V_1=\int_{1/2}^{2\alpha}\frac{\log(\alpha/(s-\alpha))}{s(1-s)}\,ds,
 \quad
 V_2=\int_{2\beta}^{1-\lambda}
     \frac{\log((s-c)/c)}{s(1-s)}\,ds,\quad c=\max(\beta,s-1/2).
\]
The denominator reciprocal increases on these intervals. The numerator for $V_1$ decreases, and that for $V_2$ increases then decreases with break at $\beta+1/2$. The following exact rational endpoint calculation uses the first two positive terms of the atanh series and a geometric bound for its tail. It returned lower and upper integers in units $10^{-8}$ of $(1988089,1990124)$ and $(16357549,16373555)$.

~~~python
from fractions import Fraction as F
M=2048
S=10**12
def part(a,b,k,up):
    def ends(s):
        p=F(k,10000)
        z=(s-2*p)/s if up else (2*p-s)/s
        l=2*(z+z**3/3)
        return l,l+2*z**5/(5*(1-z**2))
    l=h=0
    r=F(a,10000)
    d=F(b-a,10000*M)
    for _ in range(M):
        s=r
        r+=d
        z=ends(s if up else r)[0]/(s*(1-s))
        t=ends(r if up else s)[1]/(r*(1-r))
        l+=z*S//1
        h-=(-t*S)//1
    return l*d/S,h*d/S
I=part(5000,5506,2753,False)
J=part(7618,8809,3809,True)
K=part(8809,8943,5000,False)
for a,b in (I,(J[0]+K[0],J[1]+K[1])):
    print(a*10**8//1,-((-b)*10**8//1))
~~~

For $C_3$ sort the four $a$ coordinates, writing the smallest as $p$ and the successive gaps as $g_1,g_2,g_3\ge0$. The Jacobian on these four coordinates is one and the labelling factors cancel. The largest pair and the smallest triple require
\[
  (\beta-2g_1-g_2)/3<p<(\alpha-2g_1-2g_2-g_3)/2.
\]
The interval length before imposing $p>\lambda$ is $(3\alpha-2\beta-2g_1-4g_2-3g_3)_+/6$. Its integral is $(3\alpha-2\beta)^4/3456$. Replacing $3\alpha-2\beta=.0641$ by $\beta-3\lambda=.0638$ gives a lower bound for the retained volume, since that smaller simplex ensures $2g_1+g_2\le\beta-3\lambda$. The sum of the four coordinates lies in $(4\beta/3,2\alpha)$, so the product of all five lies between
\[
 \lambda^3(4\beta/3-3\lambda)(1-2\alpha)
 \quad\text{and}\quad
 (\alpha/2)^4(1-4\beta/3).
\]
The lower estimate follows by expanding about the four floors. Dividing the volume bounds by adverse product bounds gives the third row of (6).

For $C_4$ sort all five and use the four successive gaps $g_j$. The smallest pair condition becomes
\[
            3g_1+6g_2+4g_3+2g_4<2-5\beta .
\]
It implies the required individual cuts, since $a_1>(4\beta-1)/3>.1745$ and $a_5<1-2\beta<\alpha$. Indeed the other four exceed $\beta-a_1$, and the four smallest can be put into two pairs. The projected Jacobian is $1/5$ from solving for the first coordinate using the sum. The unweighted volume is $(2-5\beta)^4/(5\cdot24\cdot3\cdot6\cdot4\cdot2)$. The product lies between $.174^4(1-4\cdot.174)$ and $.2^5$. This gives the last row.

## 5. A direct upper bound for the class with the adverse sign

For every subinterval $J'\subseteq J$,
\[
       \sum_{v\in C_4\cap J'} A(v)
            \le .054251\,T |J'|/L+o(\Pi T)                              \tag{7}
\]
uniformly in its endpoints. In a sorted quintuple the third coordinate satisfies $a_3<(1-\beta)/3$, since the first pair exceeds $\beta$. Hence the three smallest primes all have exponents to base $x$ between $.1745$ and $.2064$ eventually, using $\log_x v=1+O(1/L)$. There are three unordered pairs of them. Each pair product $j$ has exponent $>.3809$, $\le.4128$ in base $x$.

Count all such $j$ with their two distinct prime factors in that exponent interval. For each $q\in\mathcal H$, one has $(j,q)=1$ by the disjoint prime bands. In the sequence $v=jm\in J'$, $jm\equiv N\bmod q$, sieve $m$ at $z=x^{.0434}$ by all primes below $z$ with level $D=z^2$. Every required residual triple survives. For each squarefree sieving divisor $e\le D$ the count with $e\mid m$ is $|J'|/(jqe)+O(1)$ by CRT since $(q,e)=1$. The classical dimension-one upper linear sieve at $s=2$ gives upper main term
\[
              (1+o(1))\, |J'|/(jq\log z)
\]
by $F(2)=e^\gamma$ and Mertens. The same upper-bound sieve weights apply even if $J'$ is short, since this is the main term for the divisor polynomial and all counting errors are added absolutely. The total remainder is $O(x^{.4128+.50022+.0868+o(1)})=O(x^{.99982+o(1)})$, including even fixed divisor powers in the remainder.

The harmonic measure of the eligible unordered pairs has upper limit
\[
 \frac{(.4128-.3809)^2}{4(.1745)(.3809-.1745)}.
\]
The labelled triangle in the two exponents has area $(.4128-.3809)^2/2$, order gives another factor $1/2$, and their product is at least $.1745(.3809-.1745)$ on this triangle. Mertens gives the bound. Divide by the three guaranteed representations and by $.0434$ to get a coefficient below $.054251$. This proves (7) without a conjecture about the distribution of the residual three primes.

For $i=1,2,3$ use $D_i\ge-T\sum_{v\in C_i}\log v$. For $D_4$ discard its negative main term and apply (7). From (1), (5) and (6) the prime log count divided by $xT/2$ has liminf at least
\[
           1-2(.183687)-6(.054251)=.30712.
\]
Since $\log p=L+O(1)$ this proves (2). This coefficient uses the stated presieve and K5 input through the identity.

## 6. Required arithmetic precision

For the dense comparisons write $a_n^*$ for the weight, $b_n$ for the model and
\[
                 I_2=\iint_{\mathcal B}\frac{du\,dv}{uv(1-u-v)}.
\]
The [negative-change check §§2–3](audit-three-prime-tests.md) applied to the **prime** pair version gives, even for an allocation selected using the data,
\[
 S\sum_{n\in I}A(N-n)a_n^* - xT/2
     \le -(.909+o(1))S\Pi I_2 .
\]
Here the integer model on multiples of $q$ contributes $xT/(2S)$ to arbitrary inverse log accuracy. The loss comes from erasing the prime completion of $rd$ and only partially refilling it by a triple. The quotient $I_2/T_0>2$ makes the upper coefficient strictly below $-1.818$ in units $S\Pi T$. Condition (3) would give a genuine lower coefficient at least $-1.816$ by (1), sufficient to distinguish even a comparison that protects the three-prime modulus box.

For example put $M_i=T\sum_{v\in C_i}\log v$ and $P_i=\sum_{v\in C_i}A(v)\log v$. It suffices to have, eventually,
\[
 P_1\ge (1-10S/L) M_1,\quad P_2\ge (1-4S/L)M_2,\quad
 P_3\ge (1-400S/L)M_3,\quad P_4\le (1+500S/L)M_4 .
\]
Indeed $10V_1+4V_2+400V_3+1500V_4<.900$. The largest model contribution is $C_2$, but a fixed positive-volume error even on the two smallest classes eventually exceeds the permitted secondary scale. These separate inequalities are only one sufficient choice. The signed combination in (3) permits cancellation across the classes.

There is also a sufficient **unweighted** version on the entire interval. Define
\[
 U=\sum_{v\in C_1\cup C_2\cup C_3} W(v)-3\sum_{v\in C_4}W(v).
\]
Then a liminf of $LU/(S\Pi T)$ at least $-.83$ suffices. In fact the log-weighted combination differs from $LU$ by a term bounded below by
\[
 -T\sum_{v\in C_1\cup C_2\cup C_3}\log(v/x)
 -3\sum_{v\in C_4}A(v)\log(v/x).
\]
By (5) or its subinterval proof, the first sum before multiplication by $-T$ is $(V_1+V_2+V_3)\Pi c_0+o(\Pi)$ where $c_0=3\log(3/2)-1<.217$. Integrating (7) on upper subintervals against $du/u$ for $1\le u\le3/2$ bounds the second sum before multiplication by $-3$ by $(.054251 c_0+o(1))\Pi T$. Thus the total loss is below $.076\Pi T$ eventually, and $S\ge1$. This proves (3) from the unweighted hypothesis without replacing the log weight by a constant at uncontrolled cost.

No bound of the required secondary precision has been proved here. This implication concerns one fixed modulus family and the specified comparison classes. It neither forces every possible prime-free model to fail nor controls the original prime-partner count.
