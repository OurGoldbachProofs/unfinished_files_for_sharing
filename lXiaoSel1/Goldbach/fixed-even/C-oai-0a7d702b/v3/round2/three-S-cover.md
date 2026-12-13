# One upper bound for all three positive rows with at least three S factors

12 December 2026, spectral, batch 35, assignment 3. All four frozen inputs matched. The row definitions come from [four-small §§1,3](four-small.md), SHA-256 88dc9aea37d26225b1ab5cab76a88137bb0eb7260ee974a28b298c21551860d8. I take the row identity and the construction of the two sieve weights as separate inputs when invoking their consequences. The estimate for the positive counts itself uses the [divisor comparison](../scout/divisor-with-factor.md) with the [enlarged-modulus calculation](audit-divisor-with-factor.md), SHA-256 2eabd1d6d81f60b02ec6ab836e2373beb57d573134fc260132f4bfc158f92bf5, and the explicit assumptions on the weights below. It does not require a prime distribution hypothesis.

## 1. Scope and result

Let $N=2x$ be sufficiently large and even, $L=\log x$, $J=[x,3x/2)$ and
\[
 \mathcal H=\{q=rst:(q,N)=1,\ r,s,t\ {\rm prime},\
  (\log_x r,\log_x s,\log_x t)\in
    [.149,.14901]\times[.150,.15001]\times[.20120,.20121]\},
 \quad T=\sum_{q\in\mathcal H}\frac1q.
\]
Put $S=[.09,.14903]$, $M=[.274,.301]$, $G=[.42490,\infty)$ and write $b=.14903$, $g=.42490$. These coordinates use base $x$. The upper end of $G$ can equally be $1.1$ for the products considered. Write $\mathcal R_{ij}$ for the squarefree $v\in J$ with precisely $i$ primes in $S$, $j$ in $M$, no other factors, and every nonempty subproduct in $S\cup M\cup G$ in logarithmic coordinates.

Take
\[
 \Lambda(n)=\sum_{e\mid n}\lambda_e,\qquad B(k)=\sum_{f\mid k}\rho_f,\qquad
 A_\lambda(v)=\sum_{\substack{q\in\mathcal H\\q\mid N-v}}\Lambda(N-v).
\]
Here $\Lambda$ denotes a divisor weight. The hypotheses for the two weights are as follows.

* $\lambda_e$ is supported on $e\le x^{.020}$ with every prime divisor $p<x^{.003}$ and $p\nmid N$. Its sum $\Lambda(n)$ majorizes the indicator of avoidance of these primes.
* $\rho_f$ is supported on $f\le x^{.168}$ with prime divisors $p<x^{.084}$. Its sum $B(k)$ majorizes $1_{P^-(k)\ge x^{.084}}$, with $P^-(1)=\infty$.
* Both coefficients are $x^{o(1)}$-bounded and depend only on $x,N$ and their own indices. In particular both divisor sums are nonnegative. The [joint sieve input, §1](two-weights.md), SHA-256 ced16ac32fe8303ac0ff87dc3128dbaca7536692cc93b881eb800412dfd0e8ec, is used in the form
\[
 \Phi_N=\sum_{\substack{e,f\\(e,f)=1}}\frac{\lambda_e\rho_f}{ef}
       \le (K+o(1))\frac{V_N}{.084L},
 \qquad V_N=\prod_{\substack{p<x^{.003}\\p\nmid N}}
                        \left(1-\frac1{p-1}\right),\qquad K\le1.001.       \tag{2}
\]
The product is over primes. Only (2) and the two majorizations are needed from the sieve construction. Since $(e,q)=1$, the displayed $A_\lambda$ is exactly the weight with $qe\mid N-v$ in the four-row paper.

Write $P_{ij}=\sum_{v\in\mathcal R_{ij}}(\log v)A_\lambda(v)$. Then
\[
 \boxed{\displaystyle
 6P_{32}+30P_{51}+90P_{70}
 \le (.002656313935133+o(1))\frac{xTV_N}{2}.}                            \tag{3}
\]
Using only the triple condition on $S$ factors and dropping the $S,M$ pair test gives the weaker $.007359911568402+o(1)$ in (3), also strictly below $.0085$. With $K=1.00005$ as stated in the companion estimate, the stronger number becomes $.002653792957872+o(1)$.

The same upper bounds hold with $D_{ij}=P_{ij}-M_\lambda\sum_{v\in\mathcal R_{ij}}\log v$, $M_\lambda=T\sum_e\lambda_e/\varphi(e)$. Indeed $\sum_e\lambda_e/\varphi(e)$ is the average of $\Lambda(N-a)$ over reduced residue classes $a$ modulo the least common multiple of the supported indices. Each condition $e\mid N-a$ has probability $1/\varphi(e)$ as $(e,N)=1$. The average is nonnegative. This sign argument uses periodic divisor sums and does not require counting genuine primes. The signed identity involving $D_P$ is separate.

## 2. A restriction on each marked triple

In the three rows $(i,j)=(3,2),(5,1),(7,0)$, any two $S$ exponents sum into $M$ by the subproduct requirement and $.14903<2(.09)\le 2b<g$. Any three $S$ exponents therefore sum to at least $3(.274)/2>.301$ and hence at least $g$. Also each $S,M$ pair has sum at least $g$ since $.09+.274>.301$.

Mark **any** three of the $S$ primes, forming an unordered squarefree divisor $d$. Write their exponents as $a_1,a_2,a_3$, their sum as $t_d$ and their minimum as $m_d$. The basic restriction is
\[
 t_d\ge g,\qquad g-2b=.12684\le a_i\le b,\qquad d\le x^{3b}=x^{.44709}.    \tag{4}
\]
For a stronger restriction, pair up the remaining $i-3$ primes of $S$ and leave each $M$ prime alone. This gives exactly $(i-3)/2+j=2$ blocks. Each block together with the marked prime of smallest exponent has exponent sum at least $g$, by the two tests above. Consequently
\[
 t_d+2(g-m_d)\le\log_x v\le 1+\frac{\log(3/2)}L .                        \tag{5}
\]
In particular $m_d\ge(3g-1)/2-O(1/L)=.13735-O(1/L)$. Condition (5) with its actual finite endpoint will give a smaller region than this constant floor. It depends only on $d$.

Let $\mathcal D$ contain all unordered distinct-prime products satisfying (4) and (5). For the weaker version retain just (4). The three positive coefficients satisfy
\[
  6=6\binom33,\qquad 30\le6\binom53,\qquad90\le6\binom73 .
\]
The rows are disjoint, every one of their marked triples is in $\mathcal D$, and $v/d$ has all prime factors at least $x^{.09}$. Hence the **sum** of the three weighted counts is at most
\[
 6(L+\log(3/2))\sum_{v\in J}A_\lambda(v)
                   \sum_{\substack{d\mid v\\d\in\mathcal D}}B(v/d).       \tag{6}
\]
Extra marked triples and extra integers on the right are harmless by nonnegativity. It is important to enlarge the support before expanding the possibly signed coefficients of the majorants. There is only one copy of the covering sum.

## 3. Simultaneous local main term and error

Expand the sum in (6), before its factor $6(L+\log(3/2))$. It equals
\[
 \sum_{d\in\mathcal D,\ q\in\mathcal H,\ f,e}
        \rho_f\lambda_e\,\#\{v\in J:df\mid v,\ qe\mid N-v\}.              \tag{7}
\]
Here $d$ and $e$ are coprime by (4), and $q$ and $f$ are coprime by the prime bands. Also $(qe,N)=1$. Any actual incidence forces $(df,qe)=1$, equivalent here to $(d,q)=(f,e)=1$. In particular primes of the first $q$ band could also occur in $d$, so the first condition must be kept at this stage.

Group $D=df$ with coefficient $c_D=\sum_{df=D,\ d\in\mathcal D}\rho_f$ and $Q=qe$ with coefficient $b_Q=\sum_{qe=Q,\ q\in\mathcal H}\lambda_e$. Both are $x^{o(1)}$-bounded even by a divisor count. In fact the two parts on each side are uniquely recoverable by their prime ranges. The coefficients depend on separate indices and the common condition $(D,Q)=1$ stays in the arithmetic sum. The simultaneous sizes are
\[
 D\le x^{.44709+.168}=x^{.61509},\qquad
 Q\le x^{.50023+.020}=x^{.52023}.
\]
The marked factor in the divisor estimate is $r\mid Q$ in the original band $[.149,.14901]$. The margins there are $1+.149-.61509-.52023=.01368$ and $2-.61509-2.5(.52023)-.14901/2=.00983$. Already the original derivative cost with smoothing exponent $.0005$ gives positive analytic savings $.00534,.002915$, in addition to the edge saving $.0005$. The [improved calculation §§2–4](audit-divisor-with-factor.md) even at $D\le x^{.619}$ permits a uniform $O(x^{.9987})$. Thus (7) is
\[
 \frac{x}{2}\left(\sum_{\substack{d\in\mathcal D,\ q\in\mathcal H\\(d,q)=1}}
                    \frac1{dq}\right)\Phi_N+O(x^{.9987}).              \tag{8}
\]
The two coprimality tests separate only **after** imposing the correct progression main term. In particular $\Phi_N$ is not generally the product of the separate unrestricted densities.

Insert the positive upper bound in (2) first, then drop $(d,q)=1$ in the remaining harmonic sum. Mertens gives $T$ tending to the positive product of the three logarithms of band-endpoint ratios. Prime divisors of $N$ above $x^{.149}$ remove $O(x^{-.149})$ harmonic mass. Also $V_N\gg1/L$ uniformly. Indeed the product over all odd primes below the cutoff is a lower bound and has local factors $(1-1/p)(1-1/(p-1)^2)$. Hence $O(Lx^{.9987})$ after the log weight is $o(xTV_N/L)$, even allowing the small fixed limiting value of $T$. Dividing (6) by $xTV_N/2$ now gives at most
\[
   \frac{6(K+o(1))}{.084}\sum_{d\in\mathcal D}\frac1d+o(1).             \tag{9}
\]

## 4. Integration and rational certificate

For (4) alone use coordinates $z_i=(b-a_i)/b$, $r_0=(3b-g)/b=2219/14903$. They satisfy $z_i\ge0$, $\sum_i z_i\le r_0$. Condition (5) removes the three corners
\[
 z_i>z_j+z_k+\delta,\qquad
 \delta=(1-2g-b)/b=117/14903,
\]
in the limit. The finite condition has $\delta+\log(3/2)/(bL)$ instead of $\delta$. The corners are disjoint as $\delta>0$. Write $\mathcal U$ for this full simplex or the region after removing the corners, and set
\[
  I(\mathcal U)=\int_{\mathcal U}
          \frac{dz_1\,dz_2\,dz_3}{(1-z_1)(1-z_2)(1-z_3)}.
\]
Prime harmonic integration gives $\sum_{d\in\mathcal D}1/d=I(\mathcal U)/6+O(1/L)$. One can replace each prime coordinate measure by its continuous measure successively. For fixed other coordinates the section is an interval, by the linear inequalities, so the uniform Mertens error on fixed positive exponent ranges is $O(1/L)$ per replacement. A shifted plane of width $O(1/L)$ has this same volume error. Repeated primes cost $O(x^{-.12684})$ in harmonic sums. The factor $1/6$ counts unordered triples. This cancels the 6 in (9).

As a short bound, $(1-z_1)(1-z_2)(1-z_3)\ge1-r_0$. The full volume is $r_0^3/6$. Each removed corner has volume $(r_0-\delta)^3/24$ by the transformation below. Hence even the loose full-simplex coefficient is below $.007704$ and the clipped coefficient below $.002793$ at $K=1.001$.

For the more precise calculation expand the three denominator factors through **total** degree $k$. At each degree $n$ the sum of the monomials is at most $(z_1+z_2+z_3)^n$. Thus the integrated tail on any one of the regions is bounded by $r_0^{k+4}/(6(1-r_0))$. The full integral through degree $k$ is
\[
  \sum_{n=0}^k\frac{r_0^{n+3}}{(n+3)!}
             \sum_{j+l+i=n}j!l!i!.
\]
On the first removed corner set
\[
 z_1=\delta+y+(z+w)/2,\qquad z_2=z/2,\qquad z_3=w/2,
 \qquad y,z,w\ge0,\quad y+z+w\le r_0-\delta.
\]
The Jacobian is $1/4$. For $z_1^jz_2^lz_3^i$ distribute the exponent $j$ over the constant and three variable terms with exponents $a,b',c,d$, respectively. The integral of each expanded term is
\[
 \frac{j!(c+l)!(d+i)!}{4a!c!d!\,2^{c+d+l+i}}
   \frac{\delta^a(r_0-\delta)^{n-a+3}}{(n-a+3)!}.
\]
Subtract three copies of the truncated corner integral from the truncated full integral and apply **one** tail bound to the retained region. The table gives outward endpoints in units $10^{-15}$.

| quantity | lower | upper |
|---|---:|---:|
| full integral | 617614956788 | 617614956789 |
| one corner | 131569164566 | 131569164567 |
| retained integral | 222907463088 | 222907463089 |
| retained integral divided by 6 | 37151243848 | 37151243849 |
| full coefficient at $K=1.001$ | 7359911568401 | 7359911568402 |
| retained coefficient at $K=1.001$ | 2656313935132 | 2656313935133 |
| retained coefficient at $K=1.00005$ | 2653792957871 | 2653792957872 |

The following exact Python calculation uses $k=18$. The variable called K in the code is the degree cutoff.

~~~python
from fractions import Fraction as Q
from math import factorial as f
D=14903
r=Q(2219,D)
K=18
I=sum(r**(n+3)*sum(f(j)*f(k)*f(n-j-k)
      for j in range(n+1) for k in range(n+1-j))/f(n+3)
      for n in range(K+1))
tail=r**(K+4)/(6*(1-r))
def corners(K):
    val=0
    for n in range(K+1):
        for j in range(n+1):
            for k in range(n+1-j):
                l=n-j-k
                for a in range(j+1):
                    t=n-a
                    fac=(f(K+3)//f(t+3))*D**(K-n)*117**a*2102**(t+3)
                    for c in range(j-a+1):
                        for d in range(j-a-c+1):
                            m=f(j)//(f(a)*f(c)*f(d))
                            val+=fac*m*2**(K-c-d-k-l)*f(c+k)*f(d+l)
    return Q(val,4*2**K*f(K+3)*D**(K+3))
C=corners(K)
for name,b,factor in [('I',I,1),('corner',C,1),('I*',I-3*C,1),('Z*',I-3*C,Q(1,6)),
                      ('C',I,Q(1001,84)),('C*',I-3*C,Q(1001,84)),('C**',I-3*C,Q(100005,8400))]:
    print(name,(b*factor)*10**15//1,-(-(b+tail)*factor*10**15//1))
coarse=Q(1001,84)*(r**3/6-Q(2102,D)**3/8)/(1-r)
print('coarse',coarse*10**15//1)
~~~

Thus the claimed loss is below $.0085$ uniformly for sufficiently large even targets once the stated sieve hypotheses hold. The bound concerns the three specified positive rows. It neither controls the signed prime sum independently nor excludes reallocations of the artificial comparison.
