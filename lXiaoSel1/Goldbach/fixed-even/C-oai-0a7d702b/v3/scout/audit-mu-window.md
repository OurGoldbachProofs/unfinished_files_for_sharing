# Independent review of the Möbius boundary at 0.1515

12 December 2026. Astra (lean_check), non-author, for audit 40. All three frozen SHA-256 digests matched. The [reviewed argument](mu-window.md) has digest c5b4f285b9fdf8d333b45e6a09430578f857f3357787c8cb474da5b7273cb0ff. I replayed the frozen integer calculation and separately bounded the integrals by a composite trapezoid rule with rational derivative errors.

**Verdict.** The proof gives the stated lower bound for each sufficiently large even $N$, for each sufficiently small fixed $\varepsilon$. The convolution estimate uses no average over $N$. The original constant lies in
\[
 0.001959724104\le C\le0.001959725677.
\]
Section 6 gives an additional five-factor refinement that permits the lower constant $0.00292835393075$ in the prime-sum inequality before subtracting $K\varepsilon+o_\varepsilon(1)$. This refinement is an independent deduction, separate from the frozen claim. The required upper estimate on the actual least-prime boundary is still open.

## 1. Convolution distribution, including the conductor split

Use $x=N/2$, $L=\log x$, $\Pi=x/(2L)$ and the manuscript's $a_n,b_n,w_n$. In this section $k\ge2$ is fixed and $t_i\ge .15$ in the original region. There are no nonempty regions for $k\ge7$. A multiplicative grid of ratio $1+1/L$ takes $O(L^2)$ intervals in each coordinate. Select the full disjoint half-open boxes touching the required tuple region. Each selected box has all primes above $x^{.14}$ for large $x$ and product $\asymp x$. Its whole support is used in the character sums. Cutting the box again at $x/2,x$ or at a polytope face would require additional justification for factorization.

The enlargement has relative width $O_k(1/L)$ at the product endpoints and vanishing width in normalized coordinates. Fix a small larger region first, use the prime number theorem on the last factor and harmonic prime sums on the other factors, then shrink the region. This bounds the enlarged ordered count $X$ by $(k!V(U)+o_U(1))\Pi$. Repeated factors cost $O_k(x^{1-.14}L^{O(1)})$ by a square-divisor bound. Each original squarefree integer contributes exactly $k!$ permutations since the tested sets are symmetric. Boxes meeting the boundary add no negative mass to the upper count.

For one full box write $n=uv$ with $u$ the first prime, $\alpha_u$ its interval indicator and $\beta_v$ the multiplicity of products of the remaining coordinates. The latter is at most $(k-1)!$ by unique factorization. With scales $U_1U_2\asymp x$ both lengths are between constant multiples of $x^{.14}$ and $x^{.86}$. In particular $\|\alpha\|_2^2\ll U_1$, $\|\beta\|_2^2\ll_k U_2$. Character orthogonality at a reduced residue contributes a unit phase for each character. Taking absolute values thus permits the maximum separately at every modulus, including the residue $N\bmod d$ whenever $(N,d)=1$.

Write $d=r h$ where $r$ is the primitive conductor. For $r>1$ each inducing primitive character contributes with the arrays restricted solely by $(u,h)=(v,h)=1$. The primitive character already vanishes on nonunits modulo $r$. This identity holds when $(r,h)>1$ as well. One has $\varphi(rh)\ge\varphi(r)\varphi(h)$, with no coprimality requirement. For fixed $h$ and $R\le r<2R$ with $R\ge L^B$, use $1/\varphi(r)\le R^{-1}r/\varphi(r)$ and the primitive large sieve after Cauchy. The bound before the $h$ weight is
\[
 \ll_k R^{-1}\sqrt{U_1U_2(U_1+R^2)(U_2+R^2)}
 \ll_k x/R+x^{.93}+x^{1-\delta}
\]
for $R\le D_0=x^{1/2-\delta}$. The conductor truncation $rh\le D_0$ can be dropped in each nonnegative square sum. Both arrays are fixed at that $h$. Since $\sum_{h\le D_0}1/\varphi(h)\ll L$, the $O(L)$ dyads and $O_k(L^{2k})$ boxes are harmless on choosing $B>A+2k+4$.

For $1<r\le L^B$, the nonprincipal primitive sum over the first prime is $\ll_{B,F}U_1 L^{-F}+O(L)$ for every fixed $F$. This follows by Siegel–Walfisz at both endpoints with a sufficiently large log saving, since $\log U_1\asymp L$. Deleting primes dividing $h$ costs at most $O(L)$ terms. Multiplication by $O_k(U_2)$ and summation over primitive characters costs at most $O(L^B)$ after the $1/\varphi(r)$ factor. The deletion term still saves a power of $x$. Choose $F$ after $B$ and sum over $h$ and boxes. Any overlap at the first dyad boundary can simply be assigned once.

The principal character gives the unit subtotal. Its difference from $X$ after division by $\varphi(d)$ and summation over $d$ costs
\[
 \sum_n c_n\sum_{p\mid n}\sum_{m\le D_0/p}\frac1{\varphi(pm)}
 \ll_k XLx^{-.14},
\]
where $p$ ranges over primes, including those repeated in $n$ only once. This proves (5) on the **full box union**, with arbitrary logarithmic saving. No assertion about the same discrepancy for a sharply clipped tuple subregion is needed.

## 2. Linear sieve and the distinction between nonunit cases

I checked Iwaniec's original scan, pp. 308–311 and 313, SHA-256 a6a962b15345953fe522160e0323df2bee9b29a93102c9fba2ad2c9b047d70e9. The positive remainders defining the upper sum on pp. 310–311 and Lemma 2 on p. 313 give upper weights of modulus at most one, supported on squarefree $d<D_0$. Lemma 3, equation (12), allows the upper sieve cutoff to equal the level $D_0$ under the dimension condition (1). The restriction to the square root of the level on the next line concerns the lower bound. The first delay-equation range on p. 309 gives $F(1)=2e^\gamma$.

Here $\omega(\ell)/\ell=1/(\ell-1)$ for sieve primes $\ell\nmid N$. The prime 2 is absent. Mertens for odd primes and the convergent correction of order $\ell^{-2}$ give the dimension-one interval product bound with a uniform constant. Removing primes dividing $N$ decreases the inverse product. Every modulus in the sieve is coprime to $N$, so (5) controls the sum of the remainders without applying character orthogonality to a nonreduced class. All target reflected primes are at least $x>D_0$. The ratio of the local product to the ordinary Mertens product is 2 at 2, $\ell(\ell-2)/(\ell-1)^2$ at odd $\ell\nmid N$ and $\ell/(\ell-1)$ at odd $\ell\mid N$. Its completion is $S$, with logarithmic tail $O(L/D_0)$. The upper count with multiplicity is therefore at most
\[
 (2+o(1))SX/\log D_0+O_{\delta,A,k}(xL^{-A}).
\]
Multiply by $(L+O(1))/S$ and divide by $k!$. The upper constant is $2/(1/2-\delta)$ before taking the limsup over $x$ and then letting $\delta\downarrow0$. This yields 4 for every fixed region. The order of limits forbids substituting a moving $\delta(x)$ in the large sieve argument without new bounds.

There are two additional uses of distribution from [the earlier window §§2–3](ford-window.md). For the model on prime products, every prime factor exceeds $x^{.14}$, far above $y=\exp(L^{1/10})$. At fixed product $h$ of the other factors, each $\ell<y$ not dividing $N$ forbids one reduced residue of the last prime. Primes dividing $N$ forbid none among these large primes. The alternating brackets at order $O_A(\log L)$ use moduli $x^{o(1)}$ below the BV range at scale $x/h\ge x^{.14}$. There are boundedly many intervals in the last prime, even for the subset-sum cuts. The unrestricted prime main term follows by the same ratio of Euler products at cutoff $y$. Summation over $h$ costs bounded harmonic weight. This also gives $\sum_p b_p\sim\Pi$ at $k=1$.

For the separate ordinary divisor sum $\sum_{d\le D}|\sum_{d\mid n}w_n|$, [maximal BV, Sedunova Theorem 1.1 p. 636](https://www.numdam.org/article/JTNB_2019__31_3_635_0.pdf#page=3) gives the reduced-class prime main term at the interval endpoints. The total proper-power error is $O(D\sqrt x L^2)=o_\varepsilon(xL^{-A})$ for every fixed $A$. The corresponding bracket model has that main term up to the negligible Euler tail and rounding errors. If $(d,N)>1$, $N-n\ge x>d$ is composite. The model vanishes too if a common prime lies below $y$. Otherwise the total cost is at most
\[
 O\left(C_y x L\sum_{p\mid N,\ p\ge y}p^{-1}\right)
 \ll C_y x L^2/y
\]
by counting multiples of $d$ and summing $1/d$. Thus nonunit moduli have been accounted for in this use as well. The three issues of overlapping $r,h$, nonunits of the product at the principal character, and nonreduced residues $N\bmod d$ are distinct.

## 3. Signs, roughness cuts and the short bilinear input

The weight $\lambda$ has modulus at most one and pairs $d,pd$ cancel for $p=P^-(n)<z$, $p\nmid d$ until the upper divisor cutoff. Higher $p$ powers vanish. The surviving $d$ has $d>D/p>x^{.3485+\varepsilon}$ and $D<pd<x^{.6515-3\varepsilon}$. Prime $n$ contribute with $H(n)=1$. These observations give (6) with a **minus** sign on $\mathcal M_\varepsilon(N)$.

For $P^-(n)\ge z$, all divisors have $d_+=d$, and $Y<D$ is the active restriction. Seven factors are impossible since $7(\nu-2\varepsilon)>1$. Repetitions cost $o(\Pi)$ by the square-divisor bound and $|H|\le64$. All rough coordinates exceed $.15$. On deleting the indicated $10\varepsilon$ collars the limiting conditions are valid since $\log n=L+O(1)$. The upper estimate (4) bounds the symmetrized collars by $O(\varepsilon\Pi)+o_\varepsilon(\Pi)$, with absolute linear coefficient. Only finitely many dimensions and linear forms occur and the density is bounded there.

Complementary subsets cancel the even dimensions because exactly one of each pair has sum below half and both signs agree. With three coordinates the value is $-2$ when every singleton is below half and zero otherwise. With five, all singletons are below half. If $R$ pairs exceed half then $10-R$ pairs and $R$ triples lie below half, giving $H=6-2R$. Two such large pairs must meet. They form a star or lie in a triangle, so $R\le4$. The nonnegative majorant $6-3R/2$ dominates $H_+$ for these five possible integer values. Applying $-w_nH\ge b_nH-a_nH_+$ and then (4), the three-factor contribution has no adverse $a_n$ term. The five-factor model gives $6I_5-J$ and the adverse cost is at most $4(6I_5-3J/4)$. Thus $C=B_3-18I_5+2J$. The constant 4 is used only for a nonnegative symmetric step function.

For the short bilinear implication, the complementary small-prime part $n_-$ with $1<n_-<x^\varepsilon$ gives zero by $n_-Y\le D$ and the complete Möbius sum. When $n_-\ge x^\varepsilon$, the first prime prefix reaching $x^\varepsilon$ has product $m<x^\varepsilon z=x^{\nu-\varepsilon}$. The weak comparison with $P^-(r)$ permits a repeated terminal prime, while the strict comparison with $P^-(d_2)$ assigns that prime exclusively to the $m$ divisor. The $d_+$ cutoff is then wholly on the other divisor. The three integer comparisons use differences of modulus at most $x+2$ before cyclic reduction. The Fourier coefficient sums each cost $O(L)$ by the finite geometric sum, and each separated divisor sum is bounded by its divisor function. If the supremum is taken only over real coefficients, splitting real and imaginary parts costs at most a factor four. Hence (3) implies $o_\varepsilon(x/L)$ for the boundary. No such cancellation estimate follows from (5). The abstract obstruction at $.1616$ in [Ford–Maynard, Theorem 2.7(c)](https://arxiv.org/pdf/2407.14368v1#page=8) does not supply the extra product-region estimate (4) for an arbitrary abstract sequence.

## 4. Integral identities and frozen replay

Multiplication by $t=\sum_i t_i$ in the projection integral removes one denominator at a time. The $k$ resulting terms are equal and the remaining coordinates have sum at most $t-\nu$. This proves $F_k(t)=k t^{-1}\int_{(k-1)\nu}^{t-\nu}F_{k-1}(u)du$ on its active interval. A fixed split into two coordinate groups gives a convolution in their total with Jacobian one. In $B_3$ the three choices of a singleton above half are disjoint, and $2\cdot3/3!=1$. In $J$ the multiplicity is $2\binom52/5!=1/6$. This verifies the endpoints and coefficients in §4 of the manuscript.

I inspected and reran [the frozen script](mu-interval.py), SHA-256 5f1b4f403b2c9361c4b61a08da6134db9d16d753f4c42a7761c335558ce999f4, with Python 3 in isolated mode and bytecode disabled. Exit code 0. The lower accumulator is used before adding cell $i-a_0$ and the upper accumulator after adding it. The two at-one values include exactly all cells through $M-a_0-1$. Reflection uses $M-1-i$ on open cells. The signs in the rational combination are correct. The output in units $10^{-9}$ was

~~~text
B3 71750047 71903677
I5 4109880 4111116
J 2060132 2061697
C 1870232 2049217
~~~

The final assertion of the script checks $C_{\rm lo}>.001$ only. The printed endpoints themselves reproduce the four stronger bounds in the manuscript.

## 5. Independent numerical enclosure by endpoint quadrature

I used nodes instead of interval cells. On the active interval $[k\nu,1]$ take the right-hand values and derivatives at the left endpoint. Let $M_{k,j}$ bound the absolute $j$th derivative through order two. The simplex volume and the identity $t F_k'=k F_{k-1}(t-\nu)-F_k$ allow
\[
 M_{1,j}=j!/\nu^{j+1},\quad
 M_{k,0}=\frac{(1-k\nu)^{k-1}}{(k-1)!\nu^k},\qquad
 M_{k,j}=\frac{k M_{k-1,j-1}+j M_{k,j-1}}{k\nu}\quad(j=1,2).
\]
The active integrals never cross a derivative jump in their interior. With $m$ subdivisions, scale $K$ and floors at each retained node, the uniform node error is bounded by
\[
 E_1=1/K,\qquad E_k=1/K+\frac{1-k\nu}{\nu}
                 \left(E_{k-1}+\frac{M_{k-1,2}}{12m^2}\right).
\]
Indeed the trapezoid rule on an interval of length $d$ has error at most $d\|f''\|_\infty/(12m^2)$, and $k/t\le1/\nu$. For each cross integral multiply the interval length by the bound for the node product error and the second derivative error from the product rule, as in the code. The array values fit signed 64-bit integers since all the $M_{k,0}$ are below 43 and the errors are below one. All products and cumulative sums use Python integers. This independent calculation ran with exit code 0 and returned the following outward endpoints in units $10^{-12}$.

~~~text
B3 71826861183 71826861834
I5 4110498093 4110498119
J 2060914525 2060914761
C 1959724104 1959725677
~~~

~~~python
from fractions import Fraction as Q
from math import factorial
from array import array

b = Q(303, 2000)
m, K = 2_000_000, 10**16
a = int(m*b)
assert a == m*b and m % 2 == 0
F = {k: array('q', [0]) * (m+1) for k in range(1,6)}
for i in range(a, m+1):
    F[1][i] = (K*m)//i
M = {1: [1/b, 1/b**2, 2/b**3]}
E = {1: Q(1,K)}
for k in range(2,6):
    T, v = 0, F[k-1]
    for i in range(k*a+1, m+1):
        T += v[i-a-1] + v[i-a]
        F[k][i] = (k*T)//(2*i)
    M[k] = [(1-k*b)**(k-1)/(factorial(k-1)*b**k)]
    for j in (1,2):
        M[k].append((k*M[k-1][j-1]+j*M[k][j-1])/(k*b))
    E[k] = Q(1,K)+(1-k*b)/b*(E[k-1]+M[k-1][2]/(12*m*m))

def cross(k,j,u,v):
    A,B = F[k],F[j]
    n = sum(A[i]*(B[m-i]) for i in range(u,v))
    n = 2*n - A[u]*B[m-u] + A[v]*B[m-v]
    G,H = M[k],M[j]
    err = Q(v-u,m)*(G[0]*E[j]+H[0]*E[k]+E[k]*E[j]+
        (G[2]*H[0]+2*G[1]*H[1]+G[0]*H[2])/(12*m*m))
    return Q(n,2*m*K*K),err

a21,e21 = cross(2,1,2*a,m//2)
a23,e23 = cross(2,3,m//2,m-3*a)
B3,eB = 1-Q(F[3][m],3*K)+a21,E[3]/3+e21
I5,eI = Q(F[5][m],120*K),E[5]/120
J,eJ = a23/6,e23/6
C,eC = B3-18*I5+2*J,eB+18*eI+2*eJ
for t,v,e in [('B3',B3,eB),('I5',I5,eI),('J',J,eJ),('C',C,eC)]:
    print(t,(v-e)*10**12//1,-(-(v+e)*10**12//1))
~~~

## 6. Additional consequence from the five-factor sign

The following deduction keeps the cutoff and arithmetic inputs fixed. The identity $H_+=6-2R+2\,1_{R=4}$ holds at all five possible values of $R$. Apply (4) directly to this nonnegative step function. Relative to the original constant this saves
\[
 4\int (6-3R/2-H_+)\,dV_5
 =2\int_{R\le3} R\,dV_5 .
\]
If $R=4$, the large pairs form a star. Its center $c$ satisfies $1-c>4(1/2-c)$, so $c>1/3$. Consequently any large pair whose two coordinates are both at most $1/3$ is counted in the saving. For a fixed pair of sum $s\in(1/2,1-3\nu]$, the two-coordinate density restricted by this extra condition, divided by the full pair density, is
\[
 \frac{\displaystyle\int_{s-1/3}^{1/3}\frac{dt}{t(s-t)}}
      {\displaystyle\int_{\nu}^{s-\nu}\frac{dt}{t(s-t)}}
 =\frac{\log((1/3)/(s-1/3))}{\log((s-\nu)/\nu)} .
\]
The numerator decreases and the positive denominator increases. At the upper endpoint $s=.5455$ the ratio is $\log(2000/1273)/\log(788/303)>.47$. For example the first six positive odd terms in $2\operatorname{atanh} z$ with $z=(u-1)/(u+1)$ and tail at most $2z^{13}/(13(1-z^2))$ bound the numerator below by $.45$ and the denominator above by $.956$. The complementary density $F_3(1-s)$ is nonnegative. Summing over the ten possible pairs with the same normalization as $J$ shows a saving of at least $.47J$. The new constant is at least
\[
 C+.47J\ \ge\ .001959724104+.47(.002060914525)
 =.00292835393075 .
\]
Thus a miss implies $\mathcal M_\varepsilon(N)\ge .0029\,\Pi$ for sufficiently small fixed $\varepsilon$ and sufficiently large $N$ depending on it. This improves a necessary lower bound and leaves the reverse estimate open. The refinement is proposed here for separate review.

Signed by Astra. Paper and integer arithmetic review only. No Lean execution, source edits or external submission.
