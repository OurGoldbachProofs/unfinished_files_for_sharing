RIGOROUS_PARTIAL_RESULT

# A compact Selberg square for the one-sided tuple pressure

12 December 2026. Astra, lean_check, batch 52. This is a local paper argument. It gives a necessary pressure on a sequence of misses. Its complementary upper bound remains open.

## 1. The square and its integer exponential moments

For $v=(v_1,\ldots,v_k)$, $v_i>0$, put
\[
 \Delta_v F=\sum_{A\subseteq[k]}(-1)^{|A|}F\!\left(\sum_{i\in A}v_i\right),
 \qquad
 d\mu_{k,y}=\frac{dv_1\cdots dv_{k-1}}{k!\prod_i v_i}
       \quad\left(\sum_i v_i=y\right).
\]
Use evaluation divided by $y$ for $k=1$. For every positive integer $z$, $y>0$ and smooth compactly supported real $F,G$,
\[
 \boxed{\displaystyle
 \sum_{k\ge1} z^k\int \Delta_vF\,\Delta_vG\,d\mu_{k,y}
 =\sum_{j=1}^z\frac{\binom zj}{(j-1)!^2}
   \int_0^y t^{j-1}(y-t)^{j-1}F^{(j)}(t)G^{(j)}(t)\,dt .}          \tag{1}
\]
In particular the right side is nonnegative when $F=G$. The formula also applies to $F(t)=(1-t/U)_+^m$ on $t\ge0$ for integers $m\ge z$, using the weak derivatives on the right.

**Proof.** Invert $F,G$ by Fourier integration with phases $e^{i\xi t},e^{i\tau t}$ and put $s=-i\xi$, $r=-i\tau$. Each label contributes $(1-e^{-sv})(1-e^{-rv})$. The Laplace transform in $y$ at $\lambda>0$ of the exponential generating sum, including the empty atom, has frequency multiplier
\[
 \exp\left(z\int_0^\infty e^{-\lambda v}
                 (1-e^{-sv})(1-e^{-rv})\,\frac{dv}v\right)
 =\left(\frac{(\lambda+s)(\lambda+r)}
               {\lambda(\lambda+s+r)}\right)^z
 =\left(1+\frac{sr}{\lambda(\lambda+s+r)}\right)^z .                 \tag{2}
\]
The identity follows by integrating the exponential differences, initially with nonnegative real parts. At the imaginary arguments the integral of the absolute product costs $O_\lambda(\log(2+|\xi|+|\tau|))$ by splitting at $(1+|\xi|+|\tau|)^{-1}$. Thus exponentiating leaves only polynomial growth, and the two rapidly decreasing transforms justify absolute interchange. For fixed $y$ in compact subsets of $(0,\infty)$ the same argument bounds the frequency sums locally uniformly. Insert $1=\sum v_i/y$, integrate out the label whose denominator cancels and bound the other factors by the corresponding integral through the upper endpoint. This costs at most $4z/y$ times the exponential majorant on that interval. Each fixed label integral is continuous in $y$ by scaling to a unit simplex. Hence the density is continuous at every positive $y$.

The $j=0$ term in the binomial expansion is the empty atom. For $1\le j\le z$ invert $\lambda^{-j}(\lambda+s+r)^{-j}$ by convolving the two gamma kernels. This gives
\[
  \frac{1}{(j-1)!^2}\int_0^y (y-t)^{j-1}t^{j-1}e^{-(s+r)t}\,dt .
\]
The remaining $s^jr^j$ give the two Fourier derivative multipliers with their signs canceling. Uniqueness of the Laplace transform and continuity yield (1). For the truncated polynomial, extend smoothly to negative arguments near zero and then cut off there. Approximate by smooth functions in $H^z$ and uniformly. The direct sum of the $L^2(z^k d\mu_{k,y})$ differences is Cauchy by (1), and uniform convergence of the input identifies each component pointwise with the claimed finite difference. This proves the extension.

For $F=G=(1-t/U)_+^m$, $U\le y$, the moment is the explicit finite expression
\[
 \sum_{j=1}^z \binom zj\left(\frac{m!}{(m-j)!(j-1)!}\right)^2
 U^{-j}\sum_{h=0}^{j-1}\binom{j-1}h y^{j-1-h}(-U)^h
      \frac{(j+h-1)!(2m-2j)!}{(2m-j+h)!}.                            \tag{3}
\]
The scale in (1) is the **single** cutoff $U$ in the square root. On expanding the square for a divisor test the modulus can have exponent $2U$.


## 2. Explicit one-sided consequence

Use even $N=2x$, $I=(x/2,x]$, $L=\log x$, $\Pi=x/(2L)$, $t(d)=\log d/L$. Take $a_n=1_{\mathbb P}(N-n)\log(N-n)/S(N)$, $b_n$ the small-prime model with cutoff $\exp(L^{1/10})$ and $w_n=a_n-b_n$ exactly as in [the signed window](../scout/ford-window.md). Set
\[
 \begin{gathered}
 U=.029,\qquad b=.4419,\qquad b+2U=.4999,\qquad
 F(t)=\tfrac35(1-t/U)_+^2+\tfrac25(1-t/U)_+^4,\\
 m_b(n)=\#\{p\mid n:p<x^b\},\qquad
 H(n)=\sum_{d\mid n}\mu(d)F(t(d)),\qquad W(n)=(m_b(n)-1)H(n)^2 .
 \end{gathered}
\]
The marker counts distinct prime factors. On squarefree $n$ with $k=\Omega(n)\ge3$ at most two factors exceed or meet $x^b$, hence $W(n)\ge0$. All these $n$ have least exponent at most $1/3$. For every unbounded sequence of misses, meaning $a_n=0$ at every prime $n\in I$,
\[
 \boxed{\displaystyle
 \liminf_N\Pi^{-1}\!
     \sum_{\substack{n\in I\ {\rm squarefree}\\3\le\Omega(n)\le11}}
           (1-a_n)W(n)\ \ge\ .09896.}                                 \tag{4}
\]
At depth 12 the same weight gives $.24025$, and at depth 13 it gives $.27866$. The square is taken **before** multiplying by $m_b-1$. No upper bound on $H$ by 1 is assumed. All constants are additive in units of $\Pi$.

### 2.1. Arithmetic transfer

We use the [classical fixed-simplex comparison §2](jordan-explicit.md), with [the convolution argument](../scout/mu-window.md) as input. At fixed lower exponent and fixed number $k\ge2$, both the unit and $b$ masses divided by $\Pi$ tend to $\mu_{k,1}$ and the upper prime mass is bounded by $4\mu_{k,1}$, on fixed symmetric polytopes and bounded nonnegative piecewise continuous tests with null boundaries. In particular the lower bound on $b-a$ for the **balanced semiprime region** is $-3$ times its limiting volume. The upper bound on $b-a$ for omitted **nonnegative** weights only needs $b$, hence the factor 1 there. All claims concern the same even $N$ before passage to the limit. For prime indices the model mass tends to one.

First use a smooth approximation $F_e$, equal to one at zero, supported on the positive axis up to $U+e$ with $0<e<.00004$, converging to $F$ uniformly, with uniformly bounded first derivative, and in $H^2$ after extension on the left. Here and below the value on the negative axis is immaterial and a smooth compactly supported extension there is used. Such functions follow by extending the polynomial to negative arguments near zero, cutting it off on the left, mollifying and normalizing at zero. The double sum in $H_e^2$ uses moduli $[d_1,d_2]\le x^{2(U+e)}$. Multiplication by $m_b$ adds at most one prime, so the final modulus is at most $x^{b+2(U+e)}$ with a fixed power gap below $1/2$. The number of representations per modulus is at most a fixed power of its divisor count, including primes occurring in the two divisors. The [divisor bound (4)](../scout/ford-window.md) therefore gives
\[
                  \sum_I w_n(m_b(n)-1)H_e(n)^2=o_e(\Pi).             \tag{5}
\]
For clarity, multiply the maximal discrepancy $E_d$ by $\tau(d)^3$ and use Cauchy on the measure $E_d$. The unweighted total saves every fixed log power, while $E_d\ll xL/d$ and $\tau^6\le\tau_{64}$ bound the other factor by a fixed log power times $x$.

The prime part of (5) is $(1+o(1))\Pi$ on misses. Among semiprimes with distinct factors, $m_b=2$ is impossible for large $x$, and $m_b=1$ contributes zero. For $m_b=0$ the square equals one. The contribution divided by $\Pi$ is bounded below by
\[
                  -3\int_b^{1/2}\frac{dv}{v(1-v)}
                    =-3\log((1-b)/b) .
\]
Prime squares cost $o(\Pi)$. For all $\Omega(n)\ge3$ the marker is nonnegative, including repetitions. Thus in the complementary pressure $\sum(b_n-a_n)W_e(n)$, omitted terms cost at most the corresponding **model** mass.

Here is a justification for summing over arbitrary $k$ before restricting to finitely many. For smooth $F_e$ and $0<\eta<.01$, the normalized $b$ mass weighted by $(1+\omega(n))H_e^2$ on $P^-(n)<x^\eta$ is $O_e(\eta)$. Indeed after double Fourier inversion each prime in the radical has two difference factors. With $B=1+|\xi|+|\tau|$, absorb $1+\omega(n)\le 2^{\omega(n)}$ and majorize each factor by $\min(8,4Bt(p))$. The [positive fractional sieve](audit-ford-compact.md) gives polynomial cost in $B$, uniformly in $N$. To see the dependence, use $V=x^{.01}$, $V_0=x^{.01/(4B)}$. For $V_0\ge2$ keep $4Bt(p)$ through $V_0$. Sort the middle primes into at most four batches of product $\le x^{.30}$ by greed, since each closed batch followed by another has product $>x^{.29}$. The subsets of the largest batch, with weights $(8^4-1)^{\omega(d)}$, pay for every factor 8 in this middle range. Larger primes cost an absolute constant. On multiples of $d$ the sieve (A) there costs $O(x(d/\varphi(d))^2/(d\log V_0))$. The Euler product over middle primes is $O(B^{4095})$. If $x^\eta\le V_0$, extract one small prime $p$ in addition, with $pd\le x^{.31}$, paying an extra $O(\sum_{p<x^\eta}4Bt(p)/p)=O(B\eta)$. Otherwise $B\eta>.0025$ suffices. If $V_0<2$, then $B\gg L$ and $8^{\omega(n)}\le\tau_8(n)$ gives a trivial polynomial bound, with $\eta L>\log2$ on nonempty support. These bounds are integrable against the rapidly decreasing transforms of each fixed $F_e$. Repeated factors above $x^\eta$ cost $o_\eta(\Pi)$ by counting multiples of $p^2$ and boundedness at fixed $\eta$.

On first removing the tiny factors the simplex comparisons are finite. Let $\eta$ decrease to zero after the $N$ limit. For $K\ge3$ the upper debit from all $k>K$ is therefore at most
\[
           D_K(F_e)=\sum_{k>K}(k-1)\int (\Delta_vF_e)^2\,d\mu_{k,1}.
\]
This extends the upper debit by using $m_b-1\le k-1$. By (1) at $z=2$ the sequence of differences converges in the indicated direct sum with weights $2^k$, so $D_K(F_e)\to D_K(F)$. For the retained terms at fixed $k$, the scalar $b_n$ can be replaced by 1 and $F_e$ by $F$ in the limiting comparison. Here is a direct check at the lower boundary. For both kernels $|\Delta_v F_e|,|\Delta_v F|\ll_k\min_i v_i$ by pairing subsets with and without the smallest factor. Their squares are bounded by a constant times $\prod_i v_i^{2/k}$. Use the fractional sieve at $V=x^{.01}$ with omission factors $t(p)^{2/k}$ and extract a prime $p<x^\eta$. Since $\sum_{p\le V}t(p)^{2/k}/p\ll_k1$ by partial summation, the extra cost is $O_k(\eta^{2/k})$ uniformly in $e$. The same sieve for the unit measure drops the reflected-prime constraint, retaining just the zero-root exclusions and the factor $1/\log V$. This proves the deletion bound for $a+b+1$. Away from tiny factors use the fixed-simplex comparison and uniform convergence. This establishes for the pressure in (4) with upper depth $K$ the lower bound
\[
                       1-3\log((1-b)/b)-D_K(F).                       \tag{6}
\]

## 3. Computing the small-factor square before imposing the simplex

The moment bound (1) directly controls a very high tail. For lower depths the following separation is more economical. Write $P_m(t)=(1-t)_+^m$ for $t\ge0$ and use $m,n\in\{2,4\}$. Put
\[
 B_j(m,n)=\frac1{j!}\int_{(0,1]^j}\Delta_vP_m\,\Delta_vP_n
                                    \prod_i \frac{dv_i}{v_i},
 \qquad B_0(m,n)=1 .
\]
For $z$ near zero,
\[
 \boxed{\displaystyle
 \sum_{j\ge0}B_j(m,n)z^j=
 \frac{e^{\gamma z}\Gamma(m+1)\Gamma(n+1)\Gamma(m+n+1-2z)}
      {\Gamma(m+1-z)\Gamma(n+1-z)\Gamma(m+n+1-z)} .}                 \tag{7}
\]
These are unconditioned integrals of the small labels only. No assumption of independence of all prime factors on the simplex is used.

To verify (7), invert the two truncated powers at 1 using Laplace variables $s,r$ of real part 1. For example
\[
 (1-v)_+^m=\frac{m!}{2\pi i}
         \int_{\Re s=1} e^{s(1-v)}\frac{ds}{s^{m+1}}.
\]
The difference products are as in (2), now over $0<v\le1$ without the $\lambda$ factor. The absolute integral of their product is at most $4+4\log(1+|s|+|r|)$ by splitting at the reciprocal. Hence for $|z|<1/8$ the two inverse integrals and the exponential generating sum interchange absolutely. With $E(s)=\int_1^\infty e^{-sv}dv/v$ the exponent before multiplication by $z$ is
\[
       \gamma+\log s+\log r-\log(s+r)+E(s)+E(r)-E(s+r).
\]
This follows by differentiating $\int_0^1(1-e^{-sv})dv/v=\gamma+\log s+E(s)$ and fixing the constant on the positive axis by the harmonic-number comparison, as in [the count-polynomial check](audit-jordan-parity-pressure.md). All logs here are on the right half-plane.

For real $0<z<1/8$ expand the exponential of the three $E$ terms. Any nonconstant term translates at least one inverse argument by at least 1, and so vanishes. Indeed use $(s+r)^{-z}=\int_0^\infty e^{-(s+r)t}t^{z-1}dt/\Gamma(z)$ and invert $s^{z-m-1},r^{z-n-1}$ separately. They give positive-part powers with exponents $m-z,n-z>0$, including zero at the endpoints. The series of shifts is absolutely integrable on the two vertical lines since each $E$ has a bounded absolute integral representation there and both power kernels are integrable. The constant term gives
\[
 \frac{e^{\gamma z}m!n!}{\Gamma(m+1-z)\Gamma(n+1-z)\Gamma(z)}
             \int_0^1 t^{z-1}(1-t)^{m+n-2z}\,dt .
\]
The beta evaluation and analyticity near zero prove (7).

For the certificate let $H_d(h)=\sum_{i=1}^d i^{-h}$. If $c_h$ denotes $h$ times the coefficient of $z^h$ in the log of (7), then
\[
 c_h=H_m(h)+H_n(h)-(2^h-1)H_{m+n}(h)
             +1_{h\ge2}(2^h-3)\zeta(h),
\]
where the zeta term is omitted entirely at $h=1$. This follows by expanding the Euler product for the gamma function at one and multiplying out the finite shifts. In particular the Euler constants cancel. The recurrence $jB_j=\sum_{h=1}^j c_h B_{j-h}$ needs only real rational operations and zeta brackets. Put $B_j=\sum_{m,n}\alpha_m\alpha_n B_j(m,n)$ for $\alpha_2=3/5,\alpha_4=2/5$. These combined $B_j$ are nonnegative even though the mixed coefficients can be negative.

## 4. Depth, arithmetic certificate and a precise remaining test

For the $l$ labels above $U$, denote the density in their total length $R$ by $L_l(R)$, including $1/l!$. Thus $L_1(R)=1_{R>U}/R$ and for $l\ge2$,
\[
        L_l(R)=\frac1R\int_0^{R-U}L_{l-1}(t)\,dt
\]
with an empty integral interpreted as zero. This follows by inserting $\sum v_i/R$ and canceling one denominator. When $k<30$ at least one label exceeds $U$, since $29U<1$. All labels above $U$ disappear from the finite difference. Group the $k$ labels by $j$ small and $l=k-j$ large. Their two factorials follow from choosing the $j$ positions. Scaling the small labels by $U$ preserves $dv/v$ and leaves their unconstrained coefficient $B_j$ in (7). Their lengths place $R$ in $[1-jU,1]$. Hence
\[
 D_K(F)\le
 \sum_{j=0}^{28} B_j\sup_{1-jU\le R\le1}
       \sum_{l=\max(1,K+1-j)}^{29-j}(j+l-1)L_l(R)
   +\frac{29}{2^{30}}\sum_{k\ge1}2^k\int(\Delta_vF)^2\,d\mu_{k,1}.     \tag{8}
\]
Only the final tail $k\ge30$ uses $(k-1)/2^k\le29/2^{30}$. By (1) with $F$ mixed as specified, its full moment is $2510176/841$. No sign-changing mixed coefficient has been multiplied individually by a supremum.

The following standalone Python certificate uses integer outward arithmetic at scale $10^{50}$, and exact rational arithmetic elsewhere. For zeta tails after $T$ it integrates $v^{-h}$ from $T+1$ and $T$ respectively. The prime-factor density array bounds cell $[i/N,(i+1)/N]$ from above. With $J=UN$, the numerator is bounded by the preceding cell sum through $i-J$, divided by $N$, while the denominator is at least $i/N$. The swept cell range in the supremum includes the lower endpoint and the last cell at 1. The last computation encloses the logarithm by the positive odd-power series for $\operatorname{artanh}(1-2b)$.

~~~python
from fractions import Fraction as Q
from math import factorial as fac,comb
M=10**50
def ceil(a,b=1):
    return -((-a)//b)
def mul(a,b):
    T=[p*q for p in a for q in b]
    return min(T)//M,ceil(max(T),M)
def H(n,k):
    return sum(Q(1,t**k) for t in range(1,n+1))
def zeta(k,T=5000):
    v=sum(M//(i**k) for i in range(1,T+1))
    return (Q(v,M)+Q(1,(k-1)*(T+1)**(k-1)),
            Q(v+T,M)+Q(1,(k-1)*T**(k-1)))
Z={h:zeta(h) for h in range(2,30)}
def cross(m,n):
    co=[None]
    out=[(M,M)]
    for k in range(1,30):
        v=H(m,k)+H(n,k)-(2**k-1)*H(m+n,k)
        a,b=(v,v) if k==1 else [v+(2**k-3)*z for z in Z[k]]
        co.append((a*M//1,ceil(b*M)))
        vals=[mul(co[h],out[k-h]) for h in range(1,k+1)]
        out.append((sum(t[0] for t in vals)//k,ceil(sum(t[1] for t in vals),k)))
    return out
U=Q(29,1000)
b=Q(4419,10000)
assert 2*U+b<Q(1,2) and 29*U<1
F={2:Q(3,5),4:Q(2,5)}
B=[0]*30
V=Q(0)
for m,x in F.items():
    for n,y in F.items():
        D=cross(m,n)
        for j in range(30):
            B[j]+=x*y*D[j][1]
        for h in (1,2):
            pref=comb(2,h)*comb(m,h)*comb(n,h)*h**2*U**(-h)
            V+=x*y*pref*sum(comb(h-1,t)*(-U)**t*
                Q(fac(h+t-1)*fac(m+n-2*h),fac(m+n-h+t)) for t in range(h))
assert all(v>=0 for v in B)
def large(N):
    J=int(U*N)
    assert J==U*N
    data=[[0]*N,[0 if i<J else ceil(M*N,i) for i in range(N)]]
    for l in range(2,30):
        v=[0]*N
        s=0
        for i in range(J,N):
            s+=data[-1][i-J]
            v[i]=ceil(s,i)
        data.append(v)
    return data
N=10000
A=large(N)
def tail(K):
    Y=Q(0)
    for j in range(29):
        lo=max(1,K+1-j)
        worst=max(sum((l+j-1)*A[l][i] for l in range(lo,30-j))
                  for i in range(N-1-j*int(U*N),N))
        Y+=B[j]*worst/M**2
    return Y
w=1-2*b
semi=6*(sum(w**(2*i+1)/(2*i+1) for i in range(20))+
        w**41/(41*(1-w*w)))
print("M2",V,"semi, k>=30",ceil(semi*10**8),ceil(29*V*10**8/2**30))
for K in [11,12,13]:
    t=tail(K)
    gain=1-semi-29*V/2**30-t
    print(K,ceil(t*10**8),gain*10**8//1)
~~~

The semiprime and $k\ge30$ debits, rounded up in units of $10^{-8}$, are $70036364$ and $8062$. The other entries from the certificate, in the same units, are

| $K$ | Upper debit from $K<k<30$ | Lower for (6) |
|---:|---:|---:|
| 11 | 20059096 | 9896479 |
| 12 | 5930255 | 24025320 |
| 13 | 2089237 | 27866338 |

All final lower roundings are performed before rounding the individual debits. The proof uses a fixed cutoff for every $N$. It does not claim that depth 11 is minimal.

**Remaining test.** It is sufficient to show, for all sufficiently large even $N$, that the particular depth-11 sum in (4) is at most $.0989\Pi$. Equivalently, seek a lower bound on the weighted true mass $\sum a_n W(n)$ by the unit mass $\sum W(n)$ minus $.0989\Pi$, with precisely the squarefree $3$ through $11$ support of (4). One can restrict the upper test to putative misses. Any equality at the proved pressure level alone is insufficient for contradiction. The hard part is a lower bound for the reflected prime on this signed-divisor square after restricting the total number of factors. A uniform estimate on individual multiples does not allow the factor-count indicator to be inserted into (5). A proposed reduction must account for the omitted counts and the moduli after this insertion.

For testing weaker premises, a countermodel to an inference from nonnegativity, the same multiples estimates, prime-index zeros and the fixed-simplex upper bounds must respect **all** those premises for an unbounded sequence, with the same normalization and order of limits. A particularly direct check is the [original rough Liouville perturbation](jordan-parity-pressure.md) $a^*_n=b_n(1+(-1)^{\Omega(n)}1_{P^-(n)>B})$ there. It has prime-index zeros, satisfies the required multiples estimates and has $0\le a^*\le 2b$. This ceiling gives the fixed-simplex upper bound with 2 in place of 4. Its prime and semiprime signs and the positivity of the omitted weights allow the proof of (4) verbatim, with a smaller semiprime debit. It therefore violates the proposed $.0989\Pi$ upper test. This is a counterexample only to deriving that upper test from these shared linear inputs. It has no actual reflected-prime support, so it cannot refute the genuine test. A counterexample to the latter requires the actual $a_n$; a single finite exceptional value would not disprove an eventual assertion.
