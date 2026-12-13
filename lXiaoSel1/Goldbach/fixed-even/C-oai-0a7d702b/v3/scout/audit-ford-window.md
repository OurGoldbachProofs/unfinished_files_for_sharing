# Independent paper audit of the least-prime window

**Pass for the reduction, including the integer enclosure and the Type II implication.** The unproved assertion is the upper bound on the signed boundary sum, or a sufficient bilinear estimate. There is no unconditional exclusion of misses here.

I checked both SHA-256 digests against audit 34. The [draft](ford-window.md) is 4c56ecb7f2afecc230a8be5eec1e472e5c010107c1de3d7e1dfacbffb1d077e0. The [program](ford-interval.py) is 91beed37ddccdbd7673f2208aa4f0e1b3aa64f3b7f5fe6d901452078353fca07. My separate rational quadrature in §5 below narrows the same constant to
\[
                  .001135962998\le C\le .001136127750 .
\]
All analytic arguments are at paper level.

## 1. Source and quantifiers

[Ford–Maynard, Theorem 2.7(b), p. 8](https://arxiv.org/pdf/2407.14368v1#page=8) states the threshold $.1663$. Their [proof, (8.5), pp. 65–66](https://arxiv.org/pdf/2407.14368v1#page=65) actually sets $\nu=.16623$. The draft reuses the coefficient pattern and computes its own value at $\nu=.1663$. The strict and weak endpoints in their coefficients have no effect after deletion of the corresponding bands.

In fact [their pointwise restriction (4.1), p. 13](https://arxiv.org/pdf/2407.14368v1#page=13) fails for this sequence for every sufficiently large even $N$, including potential misses. By the independently justified $k=1$ case of (6) below, there exists a prime $p\in(x/2,x]$ with $b_p>0$. Then
\[
 |w_p|\ge \min(C_y,L-C_y)/S\gg L^{1/10}/\log L
\]
by Mertens and $S\ll\log L$, whereas $\tau(p)=2$. The last bound on $S$ follows by comparing the factors of $S$ to $(1-1/\ell)^{-1}$, then splitting prime divisors of $N$ at $L$. This check explains the importance of proving the thin-strip estimate independently.

Fix $0<\varepsilon<10^{-3}$ first. Uniformity in $N$ means through sufficiently large even integers at that fixed $\varepsilon$. The constant multiplying $\varepsilon$ in (2) is absolute. The thresholds in $N$ can depend on $\varepsilon$. The left side detects $p\in(N/4,N/2]$ and $N-p\in[N/2,3N/4)$ including the possible midpoint. An absence of prime pairs there suffices for it to vanish. The test at one sufficiently small fixed $\varepsilon$ on all such misses would suffice to rule them out. Restricting the test to all complete misses would suffice for ordinary Goldbach.

## 2. Type I, the least prime and the exact sign

I use $x=N/2$, $L=\log x$, $\Pi=x/(2L)$ and all cutoffs in the draft. [Sedunova, Theorem 1.1, p. 636](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3) places both maxima inside the modulus sum. At scale $2x$ the level $D=x^{1/2-\varepsilon}$ is below any fixed logarithmic shortening of the square root. For reduced $N\bmod d$ the difference of two endpoints gives main term $x/(2\varphi(d))$ for $P$ before division by $S$. The cost of prime powers over all moduli is $O(D\sqrt x L^2)$, sufficient for arbitrary logarithmic savings.

For the model in the same progression, all small primes of $d$ are already avoided. Use the two Bonferroni brackets with even upper degree $j\asymp_A\log L$. The number of distinct retained products is at most $y^j=x^{o(1)}$, each with at most a unit rounding cost. The density error is bounded by $(e\sum_{\ell<y}1/\ell\,/j)^j$, with arbitrary log saving after choosing the implicit constant. Multiplication by $C_y\ll L^{1/10}$ and the harmonic modulus sum is affordable. The remaining multiplier on $x/(2d)$ is
\[
 \prod_{\ell\mid d,\ \ell<y}(1-1/\ell)^{-1}
  =\frac d{\varphi(d)}(1+O(L/y)).
\]
In nonreduced classes a common prime divisor would divide a prime $\ge x>d$, which is impossible. The model vanishes if any common prime is below $y$. The others contribute at most $O(C_y xL\sum_{\ell\mid N,\ell\ge y}1/\ell)\ll C_y x L^2/y$. These arguments give (4), and $|\lambda|\le1$ makes its use on $H$ immediate.

For $p=P^-(n)<z$, every divisor with $p$-adic order at least two has small-part Möbius coefficient zero. For $d\mid n$ with $p\nmid d$, $pd$ also divides $n$ and $\lambda(pd)=-\lambda(d)$. If $pd=D$ the pair still cancels. The survivor therefore has $D/p<d\le D$ including the upper equality. It has $d>x^{1/2-\nu+\varepsilon}$ and $D<pd\le Dz=x^{.6663-3\varepsilon}$. The prime $p$ is unique and the summand contains no prime $n$. On prime $n\in(x/2,x]$ only the divisor 1 contributes. Thus
\[
 \sum_p(a_p-b_p)+\mathcal T_\varepsilon(N)
 +\sum_{\text{rough composite }n}(a_n-b_n)H(n)=o_\varepsilon(\Pi)
\]
with the signs of (5).

## 3. True-prime thin strips and the comparison measure

For $\min_i t_i\ge.16$ all factors exceed $x^{.15}$ for large $x$. Repeated primes cost $O(x^{.85}L^{O(1)})$ by summing $x/\ell^2$ over $\ell>x^{.15}$. Work with ordered tuples before dividing by $k!$. Fix all factors except $r$, let $h$ be their product and $X=x/h$. For nonempty last-prime ranges $X\ge x^{.15}$, with $X/2<r\le X$. Each linear condition on the normalized logs becomes affine in $\log r$ after multiplication by $\log(hr)$. The allowed range is thus a bounded union of intervals, including possible singletons.

No prime $\ell<y$ divides $h$ or $r$. For $\ell\mid N$ the model condition is automatic. Otherwise it excludes a single reduced class of $r$. Each term of the brackets now corresponds to one reduced class modulo a distinct squarefree product $\le y^j<X^{1/3}$. Apply the same maximal theorem at scale $X$ and partial summation for prime counts. Prime powers cost $O(X^{1/2}L^2 y^j)$ and the bracket error uses $\sum_{\ell<y,\ell\nmid N}1/(\ell-1)=O(\log L)$. After increasing the log power the errors are $O_A(X L^{-A})$ even with the model prefactor. The remaining local product before division by $S$ is 2 at the prime 2, $(1-1/\ell)^{-1}$ at odd $\ell\mid N$ and $1-1/(\ell-1)^2$ at other primes. Its relative tail is $O(L/y)$. The aggregate cost is controlled by $\sum_h 1/h\ll1$ with the ordered multiplicities, by the prime harmonic sum on $[x^{.15},x]$ to at most the fifth power.

For full last-prime intervals the ordinary count is asymptotic to $\Pi/(h(1-\sum_{i<k}u_i))$, where $u_i=\log p_i/L$. The lower cutoff on $X$ gives uniformity. Changing all normalized coordinates to $(u_1,\ldots,u_{k-1},1-\sum u_i)$ costs $O(1/L)$ per coordinate. Fixed inner and outer neighborhoods of a polytope give the same limit on shrinking them, since Mertens gives the product harmonic measure and relative boundary hyperplanes have measure zero. This also gives zero mass for lower-dimensional pieces when $k>1$. For $k=1$ the full prime interval has mass $\Pi(1+o(1))$. Ordered multiplicity $k!$ for squarefree products yields exactly (6) with projection measure.

For (7) free $r$ **outside** the nonempty proper subset $A$. A common prime of $h,N$ would have to divide $N-hr\ge x>h$. Otherwise the two-root sieve for $r,N-hr$ applies with scale $N/h=2X$ as in [rough graphs (6)](rough-prime-graphs.md). Its root counts are one at primes dividing $hN$ and two elsewhere. The additional factors from $h$ are bounded because $h$ has at most five large prime factors. Thus there are $\ll S X/L^2$ prime pairs. The weight $O(L/S)$ converts the bound to $O(\Pi/h)$. Inside $h$, fixing all factors except one in $A$ restricts that prime's exponent relative to $L$ to a band of width $2c\varepsilon+O(1/L)$ above $.15$. The harmonic weight is $O_c(\varepsilon+1/L)$ uniformly, and the other factors cost $O(1)$. For $b_n$ use the symmetrized band in (6). Its volume is $O_c(\varepsilon)$ and its density bounded. These proofs control the sum of the two nonnegative weights on **every** proper subset band. There are only boundedly many bands for $k\le6$.

## 4. Rough-composite signs and the integral

The rough cutoff implies $\Omega(n)\le6$ since $7(\nu-2\varepsilon)>1$. All rough terms have $|H|\le64$ and actual divisor tests only involve $d\le Y<D$. Removing repeated primes and the bands in §4 of the draft costs $O(\varepsilon\Pi)+o_\varepsilon(\Pi)$. Outside the bands the changes of the three thresholds in the log coordinates are at most $2\varepsilon+O(1/L)$. Both the actual and limiting rough regions therefore agree there. Write $b=(1-\nu)/2$.

* For two factors precisely one singleton lies below $1/2$ and $B_2=0$.
* For three factors the value is $-2$ unless one exceeds $1/2$. In that case it is minus the indicator of the complementary pair lying below $b$.
* For four factors singleton and triple counts below half total four. Three pairs lie below half by complementation, giving $-N_b$.
* For five factors all singletons are below half. Triples below half correspond to pairs above half, giving $6-N_b-2N_+$. In ascending order the sums of pairs $(2,5)$ and $(3,4)$ add up to at most $2b$. In the first low-pair case all seven pairs incident to 1 or 2 are low. In the second, all six pairs in the first four are low.
* For six factors every pair has sum at most $1-4\nu<b$. Ten triples lie below half. The value is $-15$.

Consequently $-w_n H(n)\ge b_n B_k(t)$ on the retained rough composites. Applying (6) and filling the deleted strips costs the indicated $O(\varepsilon\Pi)+o_\varepsilon(\Pi)$ with an absolute leading constant. This proves (2) with (9).

For the integral, the projection coordinates have unit Jacobian when the omitted coordinate is exchanged with any other one. Multiplication by the sum of the coordinates therefore gives $tF_k(t)=k\int_{(k-1)\nu}^{t-\nu}F_{k-1}(u)\,du$. Grouping by a given subset sum also has unit Jacobian, giving $J_{ij}$ with no extra factor. For $I_3$ the three coefficients are $-2/6,2\cdot3/6,-3/6$ from the background, a large component and a low pair. For $I_4$ the coefficient is $-6/24$. For $I_5$ they are $6/120,-10/120,-20/120$, the upper end for the high pair being $1-3\nu$. Finally $I_6$ has coefficient $-15/720$. These yield all four formulas in §5 of the draft.

## 5. Two integer checks

In the supplied program the lower cumulative sum is read before adding cell $i-a$, the upper after adding that cell. These are respectively the full cells below the left integration limit and the cells up to the right limit. Dividing by opposite endpoints and rounding outward is valid by positivity. At 1 both cumulative sums end at $M-1-a$. Reflection maps the open cell $i$ to $M-1-i$ and every cross-integral endpoint is a node. Ignored endpoints have measure zero. The negative scalar multipliers reverse interval ends, including the $F_3$ term. I reran the program and reproduced all rows in units of $10^{-9}$.

| Term | Lower | Upper |
|---|---:|---:|
| $I_3$ | -921375306 | -921243185 |
| $I_4$ | -76776583 | -76761609 |
| $I_5$ | -787924 | -783304 |
| $I_6$ | -1 | 0 |
| $C$ | 1060188 | 1211902 |

For an independent check I used node values and the composite trapezoid rule on a different mesh. On the closed support interval $[k\nu,1]$ take the value at the left endpoint from the right. Write $L_k,U_k,R_k$ for absolute bounds on $F_k,F_k',F_k''$. Simplex volume gives
\[
 L_k=\frac{(1-k\nu)^{k-1}}{(k-1)!\nu^k}.
\]
For $k=1$ take $U_1=\nu^{-2}$ and $R_1=2\nu^{-3}$. Differentiating $tF_k(t)$ once and twice gives
\[
 U_k=\frac{k L_{k-1}+L_k}{k\nu},\qquad R_k=\frac{k U_{k-1}+2U_k}{k\nu}.
\]
The quadrature never crosses a jump of $F_1$. With step $1/M$ and downward node rounding to units $1/K$, the node errors are bounded by $E_1=1/K$ and
\[
 E_k=k(1-k\nu)\left(E_{k-1}+\frac{R_{k-1}}{12M^2}\right)+1/K.
\]
Indeed the integration length multiplied by $k/t$ is $k(t-k\nu)/t\le k(1-k\nu)$. For each cross integral use the product-rule bound $R_i L_j+2 U_i U_j+L_i R_j$ and the propagated node error $L_iE_j+L_jE_i+E_iE_j$. The exact code used for the independent enclosure follows.

~~~python
from fractions import Fraction as Q
from math import factorial
M, K = 100000, 10**14
a = 1663*M//10000
v = Q(a,M)
assert v==Q(1663,10000) and M%2==0 and (M-a)%2==0
F,L,U,R,E={},{},{},{},{}
for k in range(1,7):
    L[k]=(1-k*v)**(k-1)/(factorial(k-1)*v**k)
    if k==1:
        F[1]=[K*M//i if i>=a else 0 for i in range(M+1)]
        U[1]=v**-2
        R[1]=2*v**-3
        E[1]=Q(1,K)
        continue
    U[k]=(k*L[k-1]+L[k])/(k*v)
    R[k]=(k*U[k-1]+2*U[k])/(k*v)
    E[k]=k*(1-k*v)*(E[k-1]+R[k-1]/(12*M*M))+Q(1,K)
    F[k]=[0]*(M+1)
    t=0
    for i in range(k*a+1,M+1):
        t+=F[k-1][i-a-1]+F[k-1][i-a]
        F[k][i]=(k*t)//(2*i)
def A(k):
    h=Q(F[k][M],K)
    return max(Q(0),h-E[k]),min(L[k],h+E[k])
def J(i,j,s,t):
    assert s>=i*a and t<=M-j*a
    h=Q(sum((1 if m in (s,t) else 2)*F[i][m]*F[j][M-m]
            for m in range(s,t+1)),2*M*K*K)
    e=Q(t-s,M)*(L[i]*E[j]+L[j]*E[i]+E[i]*E[j]+
              (R[i]*L[j]+R[j]*L[i]+2*U[i]*U[j])/(12*M*M))
    return h-e,h+e
b=(M-a)//2
r=M//2
B=[[],[]]
for i in range(2):
    B[i]=[-Q(A(3)[1-i],3)+J(2,1,2*a,r)[i]-J(2,1,2*a,b)[1-i]/2,
          -J(2,2,2*a,b)[1-i]/4,
          A(5)[i]/20-J(2,3,2*a,b)[1-i]/12-J(2,3,r,M-3*a)[1-i]/6,
          -A(6)[1-i]/48]
    B[i].append(1+sum(B[i]))
for lo,hi in zip(*B):
    assert type(lo)==type(hi)==Q
    print(lo*10**12//1, -(-hi*10**12//1))
~~~

The output is in units of $10^{-12}$. The final row is independently rounded after summation.

~~~text
-921309298792 -921309192083
-76769111914 -76769079020
-785626297 -785601147
-1 0
1135962998 1136127750
~~~

## 6. Bilinear sufficiency and the remaining quantifier

Let $n_-$ contain the full multiplicities below $z$. If $1<n_-<x^\varepsilon$, then $n_-Y\le D$ and each allowed large divisor sees the full Möbius sum on $n_-$, which vanishes. Hence only $n_-\ge x^\varepsilon$ need be counted in (1). The first ordered prime prefix reaching $x^\varepsilon$ is unique as a product, even at a repeated prime. It satisfies $x^\varepsilon\le m<x^\varepsilon z=x^{\nu-\varepsilon}$, $s=P^+(m)<z$, $m/s<x^\varepsilon$ and $s\le P^-(r)$. These conditions conversely select that prefix.

Every nonzero divisor coefficient uses $s$ at most once. Put all of that possible occurrence into $d_1\mid m$. Smaller primes occur only in $m$ and larger ones only in $r$. The remaining part $d_2\mid r$ must satisfy $P^-(d_2)>s$. Thus every nonzero term appears once with weight $\mu(d_1)\lambda(d_2)$ even if $s\mid r$. This proves (10). Its cutoff is $d_1\le\lfloor D/d_2\rfloor$, including equality.

Using $x+1$ for infinity and increasing the strict left comparison by one makes all three comparisons integer inequalities. The group of order $4x+8$ has no wrap ambiguity on differences of size at most $x+2$. The interval indicator has Fourier coefficient magnitudes bounded by 1 at zero and $O(1/\min(j,4x+8-j))$ elsewhere. The three expansions have joint absolute cost $O(L^3)$. For each frequency triple the two sides separate after summing divisors, with absolute bounds $\tau(m)$ and $\tau(r)$ and the original condition $x/2<mr\le x$ retained. A real-only coefficient supremum would cost at most another factor four by splitting complex coefficients. The required bound on the separated family must be uniform in those frequencies and labels. Pointwise convergence at a fixed frequency need not suffice.

It follows that (3) gives $o_\varepsilon(x/L)=o_\varepsilon(\Pi)$ as claimed. From the original lower enclosure in (2) one can take $K\varepsilon<.00003$ and then take $N$ sufficiently large to make the residual error below $.00003$. A miss forces $\mathcal T_\varepsilon(N)\ge.001\Pi$. The proposed $.0009\Pi$ upper bound would contradict that. Neither (4) nor either numerical enclosure provides this upper bound.
