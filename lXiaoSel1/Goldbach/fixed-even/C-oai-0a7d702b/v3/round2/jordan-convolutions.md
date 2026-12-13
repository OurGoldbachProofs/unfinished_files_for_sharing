# Finite positive convolutions and a one-sided prime-product criterion

Astra, route_design, batch 51, 12 December 2026. All 13 frozen digests matched. This is a local paper derivation. The one-sided lower estimate in §1 is **open**. The numerical versions use the row signal of [the companion note §5](jordan-explicit.md), SHA-256 f060ef6dfa5be41fa95c7655ec580c705bd17a8ec064e2995a2b9d221cdcb081, and its simplex majorization in §2. They are deductions from those inputs, without an independent verdict on the companion. Sections 2–3 and the existence argument in §4 also give a route without those numerical inputs.

## 1. A single sufficient first moment

Let $N=2x$ tend to infinity through even integers, $I=(x/2,x]$, $L=\log x$, $\Pi=x/(2L)$, $t(v)=\log v/L$. Let $S=S(N)$ be the [binary singular series](../scout/ford-window.md) and put
\[
 a_n=\frac{\log(N-n)1_{\mathbb P}(N-n)}{S},\qquad
 b=\nu=.1663,\quad \beta=\tfrac12-10^{-5},\quad
 \rho=(1-b)/2,\quad s=8\,000\,000.
\]
Here $b$ is a scalar. The small-prime model, when used, is denoted by $b_n$. Use $f_s(v)=(1-e^{-sv})/v$ with $f_s(0)=s$.

On a list $v=(v_1,\ldots,v_j)$ of nonnegative coordinates with sum at most one, let $h$ count coordinates below $b$, and $H$ count coordinates in $[b,1/4]$. Among the coordinates at least $b$, let $c_1$ count singletons of sum at most $\beta$, $c_2$ count unordered pairs of sum in $(\rho,\beta]$, and $c_3$ count unordered triples of sum at most $\beta$. Put
\[
 R=1-c_1+c_2-c_3,\quad \lambda=1+\tfrac23H,\quad
 W_j(v)=1_{h>0}(h\lambda-R)\prod_{i=1}^j f_s(v_i).
\]
These functions are nonnegative by §4. Write $\Delta_j=\{v_i>0:\sum v_i=1\}$ and use projection measure $dv=dv_1\cdots dv_{j-1}$ on it. Write $\Lambda$ for the von Mangoldt function, including prime powers. Define
\[
 \begin{split}
 \mathfrak C&=\sum_{j=3}^{51}\frac1{j!}\int_{\Delta_j}W_j(v)\,dv,\\
 \mathfrak P(N)&=\frac1\Pi\sum_{j=3}^{51}\frac1{j!L^j}
       \sum_{\substack{q_1,\ldots,q_j\ge2\\ n=q_1\cdots q_j\in I}}
          a_n W_j(t(q_1),\ldots,t(q_j))\prod_i\Lambda(q_i).
 \end{split}                                                        \tag{1}
\]
The tuples are ordered. The unweighted version with $a_n=1$ tends to $\mathfrak C$. On any unbounded sequence on which $a_n=0$ for every prime $n\in I$, the numerical inputs imply
\[
                \liminf_N(\mathfrak C-\mathfrak P(N))>25\cdot10^{-6}. \tag{2}
\]
Consequently a **lower** bound $\liminf_N\mathfrak P(N)\ge\mathfrak C-2\cdot10^{-5}$ on all even integers suffices for all sufficiently large even integers to have a Goldbach representation. The main term uses only products of at least three labels. Section 7 converts it to finitely many separated prime intervals. No estimate for simultaneous primality of two reflected values occurs in (1). Section 6 also gives a centered distinct-pair criterion involving ordinary convolution powers $2$ through $50$ on the cofactor.

## 2. Exact ordinary powers on every cofactor

Use [the Jordan rows](jordan-tail.md) with $0<u=t(x/r)\le b$, $X_r=x/r$, $\mathcal P_r=(X_r/2,X_r]\cap\mathbb P$, $m_r=\#\mathcal P_r>0$, $F_r=\sum_{p\in\mathcal P_r}a_{pr}$. Set
\[
 J_z(r)=\prod_{\ell\mid r}(1-e^{-zt(\ell)}),\qquad
 A_z(r)=(1-e^{-zu})J_z(r),\qquad
 B_k(r)=\frac{u}{k!L^k}\Lambda^{*k}(r),\quad k\ge1.
\]
The product is over distinct primes and $*$ denotes ordinary Dirichlet convolution. All these rows have $r>1$ for large $x$. For every real $z>0$,
\[
 \mathcal B_z(r)=\sum_{k\ge1}z^{k+1}B_k(r)
   =zu\prod_{\ell^a\parallel r}
     \left(\sum_{i=1}^a \binom{a-1}{i-1}\frac{(zt(\ell))^i}{i!}\right),
 \qquad A_z\le\mathcal B_z\le e^z A_z .                              \tag{3}
\]
Indeed $i$ ordered powers of $\ell$ with product $\ell^a$ give $\binom{a-1}{i-1}$ positive compositions. The multinomial placement of the different primes cancels the global factorial. The local polynomial is $w L_{a-1}^{(1)}(-w)/a$ for $w=zt(\ell)$ in the generalized Laguerre convention $L_{a-1}^{(1)}(x)=\sum_{j=0}^{a-1}\binom{a}{j+1}(-x)^j/j!$. It lies between $w$ and $w(1+w)^{a-1}$. Since $we^{-w/2}\le1-e^{-w}\le w$, the upper loss in (3) is at most
\[
 \exp\!\left(z\sum_{\ell^a\parallel r}(a-1)t(\ell)
          +\tfrac z2(u+\sum_{\ell\mid r}t(\ell))\right)\le e^z.
\]
This also gives $\sum_{k\ge1}\Lambda^{*k}(n)/(k!L^k)\le eJ_1(n)$ for $1<n\le x$ by omitting the slope factor. A prime square, for instance, has both the linear and the quadratic term. On squarefree $r$ of order $k$ only $B_k=u\prod_{\ell\mid r}t(\ell)$ remains and the upper loss in (3) drops to $e^{z/2}$.

For any nonnegative row weight $B$ write
\[
 (V(B),T(B),Q(B))=\sum_r B(r)\left(m_r,F_r,
       m_r^{-1}\sum_{p\ne q\in\mathcal P_r}a_{pr}a_{qr}\right),\qquad
 Z(B)=\frac{Q(B)-2T(B)+V(B)}{\Pi}.
\]
The pairs are ordered. For fixed $z>0$ all weights bounded by $C_z\mathcal B_z$ inherit the positive short-end estimate $O_z(d\Pi)$ on $0<u\le d$ from [the arithmetic tail (2)](jordan-tail.md), with $A_{\max(1,z)}$ as majorant. The contribution of nonsquarefree $r$ to all three positive sums is $o_z(\Pi)$. To see this first keep $u>d>0$. By [the tail proof §6](jordan-tail.md) the rows containing a prime below $y=\exp(L^{1/10})$ are negligible for $V,T,Q$ on this interval. For squares of primes at least $y$ the trivial estimate $m_r\le x/r$, $a_{pr}\ll L$ gives total
\[
 \ll_z L^2x\sum_{\ell\ge y}\ell^{-2}\sum_{v\le x}1/v=o(\Pi).
\]
Then let $d\downarrow0$. This argument justifies the squarefree restriction only after the scale limit.

For each fixed $k$,
\[
                  \frac{V(B_k)}{\Pi}\longrightarrow
                       M_k^*=\frac{1-(1-b)^k}{(k!)^2}.                \tag{4}
\]
In fact on $u>d$ we have $m_r/\Pi=(1+o_d(1))/(ru)$ uniformly. Each of the $k$ distinct prime factors contributes $t(\ell)/\ell$, whose measure on $[0,1]$ tends to Lebesgue measure by Mertens, including the lower endpoint by partial summation. Repeated labels have vanishing product measure since the maximum atom tends to zero. The $k!$ orderings and the simplex volume give $((1-d)^k-(1-b)^k)/(k!)^2$ before sending $d$ to zero. The same argument permits any fixed bounded Riemann integrable multiplier in these coordinates, with the usual zero-volume boundary condition.

## 3. Controlling tails and centering

For $R_{K,z}=\sum_{k>K}z^{k+1}B_k$ and $y'>\max(1,z)$, (3) gives
\[
                  R_{K,z}\le (z/y')^{K+2}e^{y'}A_{y'}.
\]
The three normalized positive sums of $A_{y'}$ are $O((y')^2)$ uniformly by the arithmetic tail bound through $b$. Taking $y'=K$ for large $K$ gives uniform decay $O_z(\sqrt K\,z^K/K!)$ by Stirling. In particular one can sum (4) and obtain the exact arithmetic tail $\lim_N V(R_{K,z})/\Pi=\sum_{k>K} z^{k+1} M_k^*$. The analogous passage for a bounded multiplier on squarefree order $k$ follows by domination. This controls limit interchanges before any use of a numerical simplex bound.

For each weight $0\le B\le C_z\mathcal B_z$ and $0<d<b$,
\[
 \limsup_N\left|Z(B)-\frac1\Pi\sum_{d<u\le b}
                  B(r)\frac{(F_r-m_r)^2}{m_r}\right|\ll_z d .         \tag{5}
\]
On the restricted interval the subtracted diagonal is exactly
$\Pi^{-1}\sum_{u>d}(B(r)/m_r)\sum_p a_{pr}^2\ll_z L^2x^{1-d}/\Pi=o_d(1)$.
Bound the original $Q,2T,V$ separately on the omitted tail. In particular every such $Z$ has nonnegative lower limit. The finite-$N$ centered expression need not have this sign.

There is even a squared-factorial limiting bound
\[
 0\le\liminf_N Z(R_{K,z})\le\limsup_N Z(R_{K,z})
       \le9\sum_{k>K}z^{k+1}M_k^*
       \le \frac{9z^{K+2}}{((K+1)!)^2(1-z/(K+2)^2)}                  \tag{6}
\]
when $z<(K+2)^2$ for the final expression. Indeed at fixed $d$ the [classical positive-part bound](jordan-tail.md) in §6 there applies on $P^-(r)\ge y$ with $E_r=(F_r-(4+\delta)m_r)_+$, $\sum E_r\ll_{d,\delta,A}xL^{-A}$. For $F_r/m_r\le4+\delta$ the square of $F_r/m_r-1$ is bounded by $(3+\delta)^2$. In general the additional cost in $(F_r-m_r)^2/m_r$ is $O_\delta(L E_r)$ by $F_r/m_r\ll L$. The rows with smaller prime factors are negligible as above, with their restricted diagonal negligible too. Apply (5), then let $d,\delta\downarrow0$. This gives the factor 9. No claim of uniform deletion of the shortest diagonals is involved.

## 4. Removing the order-one cofactor and obtaining a single sign

For squarefree $r$, evaluate $h,H,R,\lambda$ on its list of exponents. Write $D(r)=R(r)/(1+h(r))$. Then
\[
  |R|\le25,\qquad 1\le\lambda\le5,\qquad D\le\lambda,\qquad
  D=\lambda=1\ \ \text{if }r\text{ is prime}.                         \tag{7}
\]
The same combinatorial bounds apply to lists of labelled coordinates. There are at most six large coordinates, at most 20 triples and at most 15 pairs. The qualifying pairs form a graph on the $c_1$ singletons since either endpoint is below the pair sum. When $c_1\le3$, $c_2\le c_1$. When $c_1\ge5$, two disjoint edges together with a fifth singleton would have sum greater than $2\rho+b=1$. An intersecting graph with at least two edges is contained in a star or a triangle, by fixing two adjacent edges and checking an edge missing their common vertex. Hence $c_2\le c_1$. For $c_1=4$, pairs with both endpoints above $1/4$ do not qualify. Six edges require $H\ge3$, and five require $H\ge2$. Therefore $c_2-c_1\le2H/3$ in every case, so $R\le\lambda$ and (7) follows. For a prime cofactor $t(r)\ge1-b>\beta$, giving the equality. Applied to the list obtained by removing a small coordinate, this proves $W_j\ge0$ in (1). The threshold $\rho$ is below half, so the existing half-threshold graph identities do not directly imply (7).

On nonsquarefree $r$ use the same $\lambda$ counting distinct primes. We need its unmarked first moment
\[
              U_s(N)=\Pi^{-1}\sum_r A_s(r)\lambda(r)(F_r-m_r).
\]
For all fixed sufficiently large $s$, $\limsup_N |U_s(N)|=O_A(s^{-A})$ for every $A$. For the numerical $s$ one has
\[
                         \limsup_N |U_s(N)|<10^{-20}.                 \tag{8}
\]
Here and below a limiting estimate in $N$ is taken at each fixed $s$.

To verify the qualitative version use [the first-moment calculation](jordan-first-pairs.md) at a fixed lower endpoint $d>0$, then [the small positive tail](jordan-tail.md). The model replacement is unchanged since $|\lambda|\le5$. Use a smooth exponential cutoff equal to one through $.04$ and zero from $1/16$ in the divisor expansion of $J_s(r)$. The extra term in $\lambda$ counts $\ell\mid r$ with $b\le t(\ell)\le1/4$. If $D'$ denotes a retained divisor of $r$, the modulus in $n=pr$ is $p[D',\ell]$, at most $x^{b+1/16+1/4}=x^{.4788}$. The unmarked term uses $pD'$. All the labels divide that modulus, so the combined multiplicity is at most $2\tau(m)^3$ per modulus $m$. The maximal distribution calculation in [the Jordan audit §5](audit-jordan-signal.md) works with this fixed power gap and $\tau^6\le\tau_{64}$ in the Cauchy loss. The slope factor is monotone in $r$ for fixed $p$. Thus the cutoff contribution is $o_{s,d}(\Pi)$. The absolute Fourier remainder on $d<u\le b$ gains at most a factor five. As in [the rigidity audit §3](audit-jordan-rigidity.md) its normalized upper limit is $O(d^{-2}(1+s)^{20}e^{-.04s})$. Taking $d=s^{-A-4}$ separately at each $s$ and paying $O(s^2d)$ for the endpoint proves the qualitative assertion.

For (8) replace the cutoff by the one in [the companion §§4 and 6](jordan-explicit.md) at $\Delta=1/16$. The same moduli apply. At fixed $d$ the frequency majorant is multiplied by at most five. In detail, for products $n=pr$ away from repeated and tiny primes, the selected prime supplies $1-e^{-s t(p)}\le s t(p)$, which cancels its denominator in the companion's simplex density. Summing the other $j-1$ labels gives the series with terms $(\int_0^1 \min(2,|\xi|v)\,dv/v)^{j-1}/(j-1)!$. Its sum is at most $3\max(1,|\xi|)^2$ by integration at $2/|\xi|$. The bound by $a_n+b_n$ costs five, and $\lambda$ costs another five. The tiny-prime and dominated convergence estimates in the companion §2 apply before integrating, with $d$ fixed. After taking $N$ first and $d\downarrow0$ second this gives
\[
        \limsup |U_s|\le75s\,16^4s^2 e^{1-s/16}/3<10^{-20}.
\]
The distribution estimate uses the extra prime label explicitly. The remainder uses only its pointwise multiplicity bound.

**Existence without a numerical cutoff.** Keep $b=\nu$, $\rho=(1-b)/2$, replace $\beta$ by $1/2-\epsilon$ with sufficiently small fixed $\epsilon>0$, and choose $s$ sufficiently large afterwards. Here is a deduction from the earlier window estimates. The ideal Ford marker with large factors at least $x^b$ has nonpositive rough composite sign off the subset boundaries and positive integral at least $.001060188$ including the prime by [the signed window §§3–5](../scout/ford-window.md). Its rough signed mass on misses is therefore at most $(-.001060188+o(1))\Pi$. The finitely many deleted strips about subset sum $1/2$ have $(a_n+b_n)$-mass $O(\epsilon\Pi)+o_\epsilon(\Pi)$ by the same thin-region estimate. All rough coordinates exceed $.16$ in normalized exponents for large $x$. Thus for $\epsilon$ small the upper limit for $R$ on the rough part is below $-.001$ in units of $\Pi$. The smoothing argument of [Jordan signal §§2–3](jordan-signal.md) applies with large threshold exactly $b$ and a small-divisor cutoff below $\epsilon/2$, since the retained moduli stay below $x^{1/2-\epsilon/2}$ and there are at most six large factors. It gives $\liminf_N\Pi^{-1}\sum A_sD(F-m)>.0009$ on misses for sufficiently large fixed $s$. Here the comparison of $D$ is on squarefree rows, which suffice by §2, and removing or restoring $u\le s^{-24}$ costs $O(s^{-22})$ after the scale limit. The qualitative bound for $U_s$ and (7) now give a positive missed-integer lower bound for $\sum A_s(\lambda-D)(m-F)/\Pi$ on squarefree $r$ of order at least two. The omitted positive part above any order $K$ is at most $30 V(R_{K,s})/\Pi$, since $F\ge0$. Some fixed finite $K$ therefore suffices by §3. The next section assigns a concrete $K$ with the numerical inputs.

## 5. A numerical reduction from 57 to 50 cofactor labels

Use the exact constants of §1 again. Denote squarefree order-$k$ rows by $\mathcal R_k$. On a sequence of misses the input from [the companion §5](jordan-explicit.md), after restoring $0<u\le d$ by the positive tail, is
\[
 \liminf_N\frac1\Pi\sum_{k=1}^{57}\sum_{\mathcal R_k}
          A_s D(F_r-m_r)>.00067.                                    \tag{9}
\]
Subtract $U_s$. The nonsquarefree part of $U_s$ is negligible by §2. The extra term from $k\ge58$ is $\sum A_s\lambda(m-F)/\Pi$ and is bounded above by the corresponding mass with $\lambda m$. On $51\le k\le57$ the cost of dropping $A_s(\lambda-D)(m-F)$ is at most $A_s(\lambda+25/(k-5))m$ since $h(r)\ge k-6$. The order-one term vanishes by (7). In total it suffices to bound
\[
 \frac1\Pi\sum_{k\ge51}\sum_{\mathcal R_k}
      A_s\left(1+\frac{25}{k-5}+\tfrac23 H(r)\right)m_r.             \tag{10}
\]
This tail counts a distinguished prime without any reciprocal factor-count allocation. Using the tail in (9) directly here would lose a factor of order $k$.

Set $n=k+1$ just in the following integral calculation, with $v_0=u$ and $v_1,\dots,v_k$ the cofactor labels. By (4), since $A_s/B_k=\prod_{i=0}^k f_s(v_i)$ on $\mathcal R_k$, the limit of its summand in (10) is
\[
 \frac1{k!}\int_{\substack{\sum_{i=0}^k v_i=1,\ v_i>0\\ v_0\le b}}
 \left(1+\frac{25}{k-5}+\tfrac23\sum_{i=1}^k 1_{[b,1/4]}(v_i)\right)
       \prod_{i=0}^k f_s(v_i)\,dv_1\cdots dv_k .
\]
Section 3 justifies summing these limits. Enlarge to the full simplex and count marks also at $v_0$. For $a=9/2$ use
\[
  \int_0^\infty e^{-av} f_s(v)\,dv=\log(1+s/a)<H_0=14.4,\qquad
  \int_b^{1/4} e^{-av}f_s(v)\,dv
       \le e^{-ab}\log(1/(4b))<.20 .
\]
The first equality follows by writing $f_s(v)=\int_0^s e^{-tv}dt$.

Insert $1=(\sum v_i)^2$. In a diagonal term $v_i^2 f_s(v_i)\le v_i$ and the selected coordinate is $1-S'$ for $S'$ the sum of all unselected ones. With two different selected coordinates each $v_i f_s(v_i)\le1$, and integration along their remaining segment gives length $1-S'$. Both calculations use projection measure and unit Jacobian. Bound $(1-S')_+\le e^{a-1-aS'}/a$ by maximizing $y e^{-ay}$ for $y\ge0$. All unselected coordinates may now range independently in $(0,\infty)$. At most two of the counted marks are selected. For any among the remaining coordinates use $.20$ instead of $H_0$ in its integral, hence the upper bound for the enlarged mark contribution is obtained with multiplier $2+n/72$. It follows that the order-$k$ contribution is bounded by
\[
 U_k=\frac{7.4}{k!}\big(nH_0^{n-1}+n(n-1)H_0^{n-2}\big)
       \left(1+\frac{25}{k-5}+\tfrac23(2+n/72)\right).
\]
The ratio $U_{k+1}/U_k$ is at most
$H_0(k+2)^2/(k(k+1)^2)<.3$ for $k\ge51$, by bounding the two summands and the affine part of the last factor separately. Thus the limit of (10) is at most $U_{51}/.7<.000645$. From (8)–(10) we obtain
\[
 \boxed{\displaystyle
 \liminf_N \frac1\Pi\sum_{k=2}^{50}\sum_{\mathcal R_k}
       A_s(\lambda-D)(m_r-F_r)>25\cdot10^{-6}.}                     \tag{11}
\]

Here is the arithmetic check for the additional constants. It uses only Taylor lower bounds for the exponential and one geometric upper bound for its positive-series remainder.

~~~python
from fractions import Fraction as Q
from math import factorial as fact

def P(x,m):
    return sum(x**i/fact(i) for i in range(m+1))

def U(x,m):
    return P(x,m)+x**(m+1)/fact(m+1)/(1-x/(m+2))

b=Q(1663,10000)
s=8*10**6
a=Q(9,2)
H=Q(72,5)
assert P(H,40)>1+s/a
assert P(Q(41,100),6)>1/(4*b)
assert P(a*b,6)>Q(41,20)
assert U(a-1,18)/a<Q(37,5)
err=Q(75*16**4*s**3*fact(10),3)/(Q(s,16)-1)**10
assert err<Q(1,10**20)
k=51
n=k+1
r=H/Q(k+1)*Q(k+2,k)*Q(k+2,k+1)
v=Q(37,5)/fact(k)*(n*H**(n-1)+n*(n-1)*H**(n-2))*(1+Q(25,k-5)+Q(2,3)*(2+Q(n,72)))
assert r<Q(3,10) and v/Q(7,10)<Q(645,10**6)
assert Q(67,10**5)-err-v/Q(7,10)>Q(25,10**6)
~~~

## 6. The centered unmarked version and the first-moment version

For the unmarked pair version set $\Theta=\sum_{k=2}^{50} B_k$. Let $W(r)=A_s(r)(\lambda(r)-D(r))$ on the squarefree rows of (11) and zero elsewhere. Since $s\ge1$, (3) gives $0\le W\le30s^{51}\Theta$. Also $V(W)/\Pi$ has upper limit at most $30M_s\le510s$ by the Jordan mean and $1+\log s<17$. Apply weighted Cauchy to (11) restricted to $u>d$, paying $O_s(d)$ in the normalized signal. The dual cost obeys
\[
 \limsup_N\frac1\Pi\sum_{\Theta>0}\frac{m_r W(r)^2}{\Theta(r)}
      \le30s^{51}\cdot510s .
\]
Let $d\downarrow0$ after the $N$ limit and use (5). Thus on misses
\[
 \liminf_N Z(\Theta)\ge
       \frac{(25\cdot10^{-6})^2}{30s^{51}\cdot510s}>0 .
\]
The weight $\Theta$ includes all ordinary powers on nonsquarefree rows. In particular a single $Q(\Theta)-2T(\Theta)+V(\Theta)\le o(\Pi)$ estimate suffices. Its known arithmetic constant is $\sum_{k=2}^{50}M_k^*$. No assertion that $T(\Theta)$ has this constant was used.

For the stronger reduction to a first moment, expand $m_r-F_r=\sum_{p\in\mathcal P_r}(1-a_{pr})$ in (11). On $u>d$ the repeated terms $p\mid r$ have negligible total by the square-divisor bound with $p>x^d/2$. At fixed $d$ the change from $u$ to $t(p)$ has size at most $\log 2/L$. The factor $1-e^{-su}$ can therefore be replaced by $1-e^{-st(p)}$ with relative error $O_{s,d}(1/L)$ in the positive majorants. Endpoint errors from factors crossing $d$ or $b$ are negligible by [the fixed-prime bound in Jordan signal §3](jordan-signal.md) on fixed-ratio prime intervals, using $J_s(r)$ as majorant. The same estimate for the unweighted count follows from the Jordan mean. Taking the scale limit and then $d\downarrow0$ restores the short end by the tail for $V,T$. For the new prime cutoff this follows also from $t(p)\le u\le t(p)+\log2/L$ and monotonicity of the slope factor.

Now $n=pr$ is squarefree, and the choices of $p$ are exactly the $h$ components of $n$ below $x^b$, up to the negligible endpoint just described. Each leaves $\lambda$ and $R$ unchanged and gives $D(r)=R/h$. The resulting weight of $1-a_n$ is
\[
                  (h\lambda-R)J_s(n)\,1_{h>0}.
\]
For $j$ distinct primes the $j!$ permutations and the identity $\Lambda(q_i)/L=t(q_i)$ give exactly (1), with $j=k+1$ and $W_j$ as specified. This fold removes the distinguished slope.

To allow all prime powers in (1), the total normalized coefficient before $1-a_n$ on any nonsquarefree $n$ is bounded by $O_s(J_1(n))$ by (3) and boundedness of the finitely many $W_j$. For $P^-(n)\ge x^\eta$ use $O(x^{1-\eta})$ nonsquarefree integers and $1+a_n\ll L$. For the others the $a_nJ_1(n)$ cost is $O(\eta\Pi)$ by [the absolute small-hit bound](audit-jordan-signal.md) in §2 with $B=1$. For weight one write $n=\ell^a m$, $\ell\nmid m$, $\ell<x^\eta$. For $\ell^a\le x^{.35}$ the Jordan mean bound on $m$ gives total
\[
 \ll \frac{x}{L}\sum_{\ell<x^\eta}\frac{t(\ell)}{\ell-1}
 \ll \eta\Pi
\]
for fixed small $\eta$ and sufficiently large $x$. Larger powers cost $O(x^{.65+\eta})$ by geometric summation. Send $\eta\downarrow0$ after the $N$ limit. The same estimates justify removing tiny prime labels from the unweighted calculation. On exponents bounded below by fixed $\eta$, the [ordinary product count](../scout/ford-window.md) in §3 applies for each fixed $j$ by PNT and prime harmonic summation, with $\eta/2$ replacing its auxiliary floor. Its density $dv/(j!\prod v_i)$ is multiplied by $\prod v_i$ from the prime logarithms, giving precisely $\mathfrak C$. The boundaries in $W_j$ are proper hyperplanes on the simplex. This proves (2).

## 7. A finite choice of prime intervals and exact community interfaces

On $\Delta_j$ let $G_j(v)=W_j(v)\prod_i v_i$. It is the nonnegative weight on ordinary prime tuples in §6. Under the measure $d\mu_j=dv/(j!\prod_i v_i)$ its integral is finite, since the product cancels the denominators and $W_j$ is bounded. Use a fixed fine grid on $[0,1]$ in each of the $j$ coordinates. Keep boxes $C$ which meet the simplex, omit the cell at zero in each coordinate and require distinct cells for all labels. One may omit boxes touching a discontinuity face as well. Use disjoint half-open intervals with any consistent assignment at the outer endpoints. Let $g_C$ be the nonnegative infimum of $G_j$ on the closure of the box intersected with $\sum v_i\le1$, using the same formula for $G_j$ off the simplex. Thus it is a valid lower weight on actual $n\in I$, including products with $\log_x n<1$. Keep only $g_C>0$.

Choose one finite grid for which
\[
 \mathfrak C-\sum_{j=3}^{51}\sum_C g_C\mu_j(C)<10^{-5}.
\]
Such grids exist by dominated convergence on the simplex, using $G_j$ itself for domination, with zero-measure coincidence and boundary faces. This selection depends on the displayed continuous integrals alone. No distribution theorem uniform over a growing grid is requested.

For a retained $C$ let $c_C(n)$ count ordered tuples of primes of product $n$ whose logarithmic exponents belong to $C$. The sets of primes for the different labels are disjoint within $C$, and different boxes are disjoint in at least one coordinate. The lower bound
\[
 \liminf_N \Pi^{-1}\sum_{n\in I}a_n c_C(n)
                  \ge j!\,\mu_j(C)
\]
on each retained box suffices. Indeed the ordinary count on this box divided by $\Pi$ tends to $j!\mu_j(C)$ since it is an ordered box. Positivity gives the desired lower bound for $\mathfrak P$ upon summing with $g_C/j!$. Even per-box losses whose sum with these multipliers is at most $10^{-5}$ can be allowed. Equivalently it suffices to prove the corresponding single aggregate lower estimate on this fixed finite family. This relaxation from arbitrary row subsets uses nonnegativity of $a$ essentially. It does not follow from an upper sieve.

I checked the following specializations against the frozen machine list and [interface review](../resume2232/community-map.zh.md). They are statement-level uses, with no replay or new import.

* **61** applies for each $j\ge3$ with the box index set above, $P(C,i)$ the corresponding prime intervals and any chosen nonempty proper block of labels, for example the first $\lfloor j/2\rfloor$. Its exact product count is $c_C$ and its divisor convolution splits $c_C$ into the two block arrays. The multiplicity bound over all boxes is $j!$. The normalized multipliers $g_C$ can be divided by a common maximum to meet the unit bound. This is an actual separated convolution interface for the first moment. The weighted $\Lambda$ expansion with unrestricted repeated prime powers in §2 requires its own counting argument.
* **73** can combine lower estimates on superlevel unions of the finite box family instead. Set $P=U=\varnothing$, $C$ in that theorem equal to the integers of $I$, one class, $a=1$, $b=a_n$ in the theorem's order, $H(n)=\sum_{j,C} g_C c_C(n)/j!$, $G=L=0$, $k=K=k_0=1$, $B=0$ and $\Delta=-\sum(1-a_n)H(n)$. The global assumptions are equalities. If the lower estimates for $a_n$ on the superlevel sets have additive error $\epsilon$, the first conclusion costs $\epsilon\sup H$. At fixed $j$ each product belongs to just one unordered grid pattern by unique factorization, and the boxes may be chosen permutation invariant. This supplies a direct finite grouping of lower estimates. The superlevel hypothesis itself is still needed.
* **35** gives the distinct-prime divisor product in §4 with $F(d)=d^{-s/L}$ on positive integers, $F(0)=0$, $w=\mu$. **56** with all small primes and the empty preliminary prime set gives the equal sharing which is reversed in §6, exactly on squarefree inputs. **42**, by the transformed row data in the interface review, implements weighted Cauchy in §6 with $\theta=\Theta$ and signed multiplier $-W/\Theta$ wherever $\Theta>0$, zero elsewhere. The original diagonal is still treated by (5).
* **45–46** use half-threshold edges. Here two edges are incompatible by the different threshold $2\rho+b=1$ with a fifth vertex. **41** has a squared short-divisor structure, whereas (8) uses one retained divisor and an extra counted prime. Neither match supplies the missing distribution estimate. No status in the 79 proved declarations gives the positive lower prime correlation on the above boxes.

The cutoff 50 is a sufficient value for this argument. No optimality, effective threshold for $N$, or resolution of the lower estimate in (1) is claimed.
