# A chosen two-factor split for the switched upper sieve

12 December 2026. Paper deduction for [the five-factor criterion](k5-window.md). The additional external input is [Karalis–Cleveland, Proposition 7.1, pp. 17–18](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) (K5, v1, 7 December 2026, PDF SHA-256 c4c9d7d25e9a7af9dda4399cdb4d043853a1e1954848bb485d623aa358f66d55). I use its stated estimate as a preprint input pending independent verification. I also use [H. Iwaniec, *A new form of the error term in the linear sieve*, Acta Arithmetica 37 (1980), Theorem 1, pp. 307–309](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37127.pdf#page=3), checked in the local scan GL-W0008, SHA-256 a6a962b15345953fe522160e0323df2bee9b29a93102c9fba2ad2c9b047d70e9. The signed estimate on nonrough numbers remains open.

## 1. A local cap

Retain $N,x=N/2,L,\Pi,a_n,S(N)$ and $V_5$ from [the criterion §1](k5-window.md). On the simplex $t_i\ge.148,\ \sum t_i=1$ put
\[
   h(p)=\min\{1-p,\ 57/160+3p/5,\ 1/2+p/4\},
   \qquad p_{ij}=t_i+t_j.
\]
The bound of [the criterion (1)](k5-window.md) strengthens to
\[
  \sum_{\substack{x/2<n\le x,\ \mu^2(n)=1,\ \Omega(n)=5\\ t(n)\in U}}a_n
  \ \le\
   \Pi\left\{\int_U K(t)\,dV_5(t)+o_U(1)\right\},
   \quad
   K(t)=\min\left(\{3.443\}\cup
       \left\{\frac{2}{h(p_{ij})}: .37\le p_{ij}\le.43,\ i<j\right\}\right).       \tag{1}
\]
Here $dV_5=dt_1\cdots dt_4/(120\prod_i t_i)$ and $U$ is any fixed symmetric finite union of polytopes. For the constant 3.443 in (1) use the previous bound only on the remaining region. On the specified interval the third entry of $h$ is redundant. The optimum is
\[
 p_*=103/256,\quad h(p_*)=153/256,\quad 2/h(p_*)=512/153.
\]
In particular, one pair in $[a,b]\subset[.37,.43]$ permits the uniform cap $2/\min(1-b,57/160+3a/5)$. Some rational examples, safe for tests on closed cells, are

| $[a,b]$ | guaranteed $h$ | upper coefficient |
|---|---:|---:|
| $[.376,.418]$ | .58185 | 3.438 |
| $[.390,.410]$ | .59000 | 3.390 |
| $[.397,.405]$ | .59445 | 3.365 |
| $[.400,.403]$ | .59625 | 3.355 |

For example, on the open part of the all-pairs-below-half region with $|t_i-1/5|<.005$ for each $i$, every pair qualifies for the second line. This shows that pointwise saturation of a 3.44 upper envelope on that open set would violate (1). It does not by itself rule out redistributing the mass elsewhere in that region.

## 2. The coefficient arrays and the dispersion input

Sort the five primes increasingly, taking only distinct primes. Use half-open intervals $(H,(1+1/L)H]$ and the product boxes meeting the region and $x/2<n\le x$. Select a single qualifying pair of coordinates on each part of a finite partition of the sorted simplex. The parts can be made disjoint by assigning ties, with all boundaries of zero $V_5$-measure. Group the selected two prime factors as $u$ and the remaining three as $v$. Keep the strict ordering within each group. Drop the order conditions between groups and any other restrictions beyond the five intervals. The pair sequence $\alpha_u$ and triple sequence $\beta_v$ are each 0 or 1 by unique factorization. For a given product $uv$, at most ten pairs occur, even if a prime is shared. The upper enlargement from dropping the order conditions is confined to shrinking strips at equality planes. The total number of products in the retained boxes, counted with multiplicity, is at most $(V_5(U)+o(1))\Pi$ by the prime harmonic integration of [the criterion §2.1](k5-window.md). One may also replace $\beta$ by the indicator of any subset of the triples in the rectangle.

Write $P$ for the product of the two lower interval endpoints, $M$ for the other three, $X=PM\asymp x$, $p=\log P/\log X$. Then $P<u\le2P,\ M<v\le2M$, all five prime factors exceed $x^{.14}$, and $p=p_{ij}+O(1/L)$ on each retained box. These open left endpoints avoid any correction for the excluded endpoints of K5. The required roughness, with cutoff $X^{1/(\log\log X)^3}$, follows for large $x$.

Check the exact Siegel–Walfisz requirement of K5, p. 18 lines 1633–1654. For all $d,q\ge1$, $(b,q)=1$, $A>1$ one needs
\[
 \left|\sum_{\substack{u\equiv b\bmod q\\(u,d)=1}}\alpha_u-
 \frac{1}{\varphi(q)}\sum_{(u,dq)=1}\alpha_u\right|
 \le c(A)P\tau(d)^C/(\log 2P)^A.                                          \tag{2}
\]
Fix the larger of the two primes $s$, necessarily coprime to $dq$ in both sums. The smaller prime $r$ lies in an interval in $(H,2H]$ intersected with $r<s$. Its residue is $b\bar s\bmod q$. Apply the uniform assertion for single prime intervals just before K5 Proposition 7.1. Summation over $s\le2P/H$ gives (2) since $\log(2H)\gg\log(2P)$ with an absolute implied constant on these boxes. This argument permits the two selected intervals to coincide. No distribution assumption on $\beta$ enters.

For $k\ge1$ coprime to $N$, write
\[
 \Delta(k)=\sum_{u,v}\alpha_u\beta_v
        \left(1_{uv\equiv N\bmod k}
             -\frac{1_{(uv,k)=1}}{\varphi(k)}\right).
\]
K5 Proposition 7.1 controls
$\sum \gamma_{q_1}\lambda_{q_2}\nu_{q_3}\Delta(q_1q_2q_3)$
by $X(\log X)^{-A}$ in absolute value, for any fixed $A>0$. Each coefficient is 1-bounded, supported on $Q_i<q_i\le2Q_i$ with $Q_i\ge1/2$ and $(q_i,N)=1$. Its other conditions are $0<\eta\le1/100$, $0<N\le X(\log X)^B$ for a fixed $B>0$, and
\[
 Q_1\le P X^{-\eta},\qquad P^2Q_2Q_3^2\le X^{1-8\eta},\qquad
 N^{7/32}P Q_1Q_2^5 Q_3^2\le X^{2-15\eta},\qquad
 P^2 Q_1Q_2^4Q_3^3\le X^{2-15\eta}.                                        \tag{3}
\]
The height condition holds since $N\asymp X$. Set
\[
  0<\eta<10^{-4},\qquad d=h(p)-20\eta,\qquad
  D=X^d,\qquad D_1=P X^{-2\eta},\qquad D_2=D/D_1 .
\]
Both $D_i$ grow by a fixed positive power, uniformly for all the indicated $p$ including the $O(1/L)$ endpoint changes. Take $q_3=1$ only, $Q_3=1/2$, and $Q_i\le D_i$ for $i=1,2$. After the first constraint of (3), the three exponents are at most
\[
 \begin{array}{rl}
 p+d+2\eta &\le 1-18\eta,\\
 7/32-3p+5d+8\eta+O(1/L)&\le 2-92\eta+O(1/L),\\
 -p+4d+6\eta&\le 2-74\eta .
 \end{array}
\]
This proves (3). Each array with support $\le D_i$ splits into $O(L)$ dyadic pieces starting at $1/2$, absorbed by an increase in $A$.

## 3. Iwaniec's two prescribed ranges

For each nonempty box let $\mathcal B$ be the multiset of $N-uv$ and $C=\sum_{u,v}\alpha_u\beta_v$. The integer $N-uv$ lies between $0.9x$ and $1.6x$ for all large $x$. Put $\mathcal P=\{\ell\text{ prime}:\ell\nmid N\}$ and $P_{\mathcal P}(z)=\prod_{\ell\in\mathcal P,\ \ell<z}\ell$. Set $\omega(\ell^j)=\ell/(\ell-1)$ for $\ell\in\mathcal P,\ j\ge1$, and zero otherwise, extending multiplicatively. The main term of the count of multiples of $k\mid P_{\mathcal P}(z)$ in $\mathcal B$ is $C/\varphi(k)$. Write $r(k)$ for the difference.

Iwaniec's hypotheses (1), (2) on p. 308 hold with absolute constants, dimension one. Indeed, omitting primes from the inverse local product only decreases it. For $\ell>2$ the ratio of $(1-1/(\ell-1))^{-1}$ to $(1-1/\ell)^{-1}$ is $1+1/(\ell(\ell-2))$, and 2 is omitted. Mertens' theorem gives (1). The higher-power sum in (2) is bounded by a constant times $\sum_{m>w}m^{-2}$ for $w$ the lower prime cutoff. Also
\[
 V(z)=\prod_{\ell<z,\ \ell\in\mathcal P}(1-1/(\ell-1))
      =(1+o(1))S(N)e^{-\gamma}/\log z
\]
uniformly for $z$ a fixed power of $x$ bounded away from exponent zero. The tail of the correction from $\ell\mid N,\ell\ge z$ is $O(L/z)$.

Apply Theorem 1, p. 309, equations (7) and (9), with the theorem's $M,N$ equal to our $D_1,D_2$, respectively, and $z=D^{1/2}$. Its last sentence explicitly permits $mn\mid P_{\mathcal P}(z)$ in the remainder. The upper bound is
\[
 S(\mathcal B,\mathcal P,z)
 \le C V(z)\{F(2)+O(\rho)+o_\rho(1)\}
      +\sum_{j\le J(\rho)}
       \sum_{\substack{m\le D_1,\ n\le D_2\\mn\mid P_{\mathcal P}(z)}}
            a_{j,m} b_{j,n} r(mn),                                      \tag{4}
\]
for each fixed $0<\rho<1/3$, with 1-bounded coefficients and $J(\rho)$ independent of $x$. The fixed ranges arise directly in the theorem. The argument does not infer that every conventional upper sieve weight factors at the chosen split.

To bound a remainder sum in (4), first replace $r(k)$ by $\Delta(k)$. For each $uv$ in the box all primes $r_0\mid uv$ exceed $x^{.14}$. The total coprimality correction for this pair is at most
\[
 \sum_{r_0\mid uv,\ r_0\ {\rm prime}}
   \sum_{\substack{m\le D_1,\ n\le D_2\\r_0\mid mn}}
                       \frac{1}{\varphi(mn)}
          \ll L^2 x^{-.14}.
\]
This follows from $\varphi(ab)\ge\varphi(a)\varphi(b)$ and $\sum_{k\le x}1/\varphi(k)\ll L$. It costs $O(XL^2x^{-.14})$ on the box. Next impose $m,n\mid P_{\mathcal P}(z)$ separately and insert $\sum_{e\mid(m,n)}\mu(e)$. At fixed $e$ all restrictions separate, and the previous dyadic argument using (3) applies for $e\le L^{A+6}$. Summing this many terms still gives $O_A(XL^{-A})$ by increasing the saving exponent in Proposition 7.1.

For larger $e$, use $|\Delta(k)|\ll X/\varphi(k)$ for $k\le D<X^{.6}$. Indeed the product $uv\le4X$ has multiplicity at most ten, so the progression term is at most $10(4X/k+1)$. The principal term has the same claimed bound. Thus the large-$e$ cost is
\[
 \ll XL^2\sum_{e>L^{A+6}}\frac1{e\varphi(e)} \ll_A XL^{-A}.
\]
Here $\varphi(e^2)=e\varphi(e)$ and the tail follows, for example, by dyadic summation of the elementary $1/\varphi$ bound. This proves the required saving for (4) without any appeal to distribution of arbitrary moduli above the half level.

Finally $F(2)=e^\gamma$ by the delay equations on p. 309. Every prime in $\mathcal B$ survives this sieve. Multiplying (4) by $(L+O(1))/S(N)$ therefore gives the upper coefficient
\[
             \frac{2}{h(p)-20\eta}+O(\rho)+o_{\rho,\eta}(1)
\]
on $C$, plus $O_{A,\rho,\eta}(xL^{1-A})$ in total error per box. There are $O(L^{10})$ boxes. For any fixed finite partition take $A>20$, then the limsup as $x\to\infty$, then send $\rho,\eta$ to zero. Choose the pair and coefficient giving the smallest bound on each part, using the old result on its own fixed region. Approximation by successively finer fixed partitions gives (1) since $h$ is continuous and bounded below here. The endpoint sets of the interval $[.37,.43]$ and ties have no effect. This also proves the integrated version against fixed nonnegative step functions.

## 4. Scope of the estimate

There is a useful subset formulation. In a box define $B_v=\sum_u\alpha_u a_{uv}$ with the prime log weight extended to the box, and $A_0=\sum_u\alpha_u$. For fixed $\eta,\rho$, apply (4) to the subset of triples with $B_v$ above the proven bound on $A_0$, enlarging the $O(\rho)$ coefficient to a fixed positive constant times $\rho$. The uniform $o_{\rho,\eta}(1)$ can be absorbed into that constant for large $x$. Thus
\[
 \sum_{v:\beta_v=1}
 \left(B_v-\{2/(h(p)-20\eta)+C_0\rho\}A_0\right)_+
                \ll_{A,\rho,\eta} xL^{-A}
\]
for every fixed $A$, increasing the dispersion saving as needed. This bounds the excess above a multiple of the expected weight. It provides neither a comparable lower bound nor cancellation for a sign-changing array on the paired-prime side.
