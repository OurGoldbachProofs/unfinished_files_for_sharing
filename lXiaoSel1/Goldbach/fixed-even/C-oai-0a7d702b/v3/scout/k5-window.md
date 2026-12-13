# A 3.443 bound on five-factor regions and a window at 0.1498

12 December 2026. **Paper implication using an external preprint estimate.** This note uses [mu-window](mu-window.md) and [the triple-divisor calculation](../round2/triple-deformation.md). No GRH is required for this particular implication. The signed sum in the conclusion remains open.

## 1. Results and evidence level

The external input is Proposition 5.3 of [Karalis–Cleveland, *A prime plus a product of two or three large primes*, Zenodo 24956994 v1, 7 December 2026, p. 12](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=12), denoted by K5. The local extraction identifies the PDF by SHA-256 c4c9d7d25e9a7af9dda4399cdb4d043853a1e1954848bb485d623aa358f66d55. The paper states this proposition without a conjectural hypothesis. Its dispersion proof in §§7–8 has not received independent end-to-end verification here. All applications below are conditional on that published-as-preprint estimate. I use also the classical well-factorable lower linear sieve as in [K5 Lemma 5.4 pp. 12–13](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=13) and the ordinary linear sieve and character large sieve of [mu-window §2](mu-window.md). The counting argument follows [K5 Lemma 6.2 pp. 14–16](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=14). K5's named switched sets impose a different least-prime interval. Section 2 below redoes the transfer for the needed five-factor polytopes directly from Proposition 5.3.

Take $N$ sufficiently large and even, $x=N/2$, $L=\log x$, $\Pi=x/(2L)$ and $x/2<n\le x$. Use the reflected weights $a_n=P(N-n)/S(N)$, $b_n=P^\sharp(N-n)/S(N)$ and $w_n=a_n-b_n$ of [mu-window §1](mu-window.md). For a fixed symmetric finite union $U$ of polytopes in $\sum_{i=1}^5 t_i=1,\ t_i\ge0.148$ set
\[
 V_5(U)=\frac1{120}\int_U\frac{dt_1\cdots dt_4}{t_1t_2t_3t_4t_5}.
\]
Here $t_i=\log p_i/\log n$ for the five factors of $n$ in arbitrary order. Then
\[
 \boxed{\sum_{\substack{n\ \mathrm{squarefree},\ \Omega(n)=5\\ t\in U}}
         a_n\le (3.443 V_5(U)+o_U(1))\Pi.}                              \tag{1}
\]
This extends by addition to nonnegative step functions. The model mass is $(V_5(U)+o_U(1))\Pi$.

For any row below put $z=x^{\nu-2\varepsilon}$, $D=x^{1/2-\varepsilon}$, $Y=x^{1/2-2\varepsilon}$ for sufficiently small fixed $\varepsilon>0$, and define $d_+$ to be the part of $d$ supported on primes $\ge z$, including multiplicity. For $j=1,2,5$ set
\[
 \lambda_j(d)=\mu(d)1_{d_+\le Y}\big(1+(j-1)1_{\Omega(d_+)=3}\big),
 \qquad H_j(n)=\sum_{d\mid n,\ d\le D}\lambda_j(d),
 \quad \mathcal M_j=\sum_{P^-(n)<z}w_n H_j(n).
\]
The sums retain the original $n$ interval. Each $\mathcal M_j$ is equivalently [mu-window (1)](mu-window.md) with the coefficient $\lambda_j$ in place of the restricted Möbius coefficient. The three-factor multiplier applies to divisors, not to the argument $n$. We get
\[
       \frac{\sum_{x/2<p\le x}a_p+\mathcal M_j}{\Pi}
                     \ge C_j-O(\varepsilon)-o_\varepsilon(1).          \tag{2}
\]
The positive lower bounds below have been rounded down. A dash indicates only that this calculation did not certify positivity.

| $\nu$ | $C_1$ pure | $C_2$ doubled | $C_5$ fivefold |
|---|---:|---:|---:|
| 0.1498 | — | — | 0.000033177193 |
| 0.1499 | 0.000344341729 | 0.000944039075 | 0.001056634953 |
| 0.1500 | 0.001354320496 | 0.001947106913 | 0.002077424824 |

Thus a miss at $\nu=.1498$ forces $\mathcal M_5\ge0.00003\Pi$ for sufficiently small fixed $\varepsilon$ and sufficiently large even $N$. The sufficient Type II statement of [mu-window (3)](mu-window.md) has short range $x^\varepsilon\le m<x^{\nu-\varepsilon}$, now with this $\nu$. It is unproved. In applying the divisor separation one pays at most a factor five because the multiplier depends only on the large-prime side. This is a different signed test in each column.

## 2. The switched upper bound on arbitrary fixed five-factor regions

### 2.1. Exact external estimate and product boxes

Write $X=PM$. K5 Proposition 5.3 states that for fixed $\eta>0$ and $A_0>0$, $0<|a|\le X(\log X)^{A_0}$, $X^\eta\le R\le X^{25/128}$, $D_R=X^{1/2-\eta}R^{-1/2}$, $X^\eta\le P\le X^{1/3}$, the following is bounded in absolute value by $X/(\log X)^{A_0}$ for sufficiently large $X$:
\[
 \sum_{R\le r\le2R}c_r
  \sum_{\substack{d\le D_R\\(d,a)=1}}\lambda(d)
   \left(\sum_{pv\equiv a\bmod rd}\alpha_p\beta_v-
          \frac1{\varphi(rd)}\sum_{(pv,rd)=1}\alpha_p\beta_v\right).     \tag{3}
\]
Here $|c_r|\le1$ with $c_r=0$ for $(r,a)>1$, $\alpha$ indicates the primes of an interval in $[P,2P]$, $|\beta|\le1$ on $[M,2M]$ with zero outside, and $\lambda$ is well-factorable of level $D_R$ in the sense of K5 Definition 5.1. For every split $D_R=D_1D_2$ with $D_i\ge1$ it has a Dirichlet convolution representation by two 1-bounded functions supported up to $D_1,D_2$ respectively. In particular $|\lambda|\le1$ by using $D_1=1$. The assertion holds also with $d$ restricted to divisors of any one squarefree integer. This last clause is used below. Neither an arbitrary test on $d$ nor arbitrary signs on the prime argument $p$ are allowed.

Sort the five primes increasingly. Use disjoint prime intervals of ratio $1+1/L$, and keep the $O(L^{10})$ product boxes meeting the interval and region. For each box let $p$ be the first prime, $v$ the product of the four remaining primes taken in sorted order in their intervals. Drop the comparison between $p$ and the next prime after forming the boxes. The retained pairs are a rectangle with $p$ prime in a subinterval of $[P,2P]$ and $v$ in a subset of $[M,2M]$, where $P$ is the first lower endpoint and $M$ the product of the other four lower endpoints. The function of $v$ is an indicator by unique factorization, and no extra condition couples $p$ and $v$ in this rectangle. Write $\mathcal C$ for a rectangle. The full multiplicity of a product $pv$ in all rectangles is at most five, since the first prime determines the sorted remaining tuple and the intervals are disjoint. All contributing factors exceed $x^{0.14}$, and uniformly
\[
             X=PM\asymp x,\qquad x^{0.14}\le P\le x^{0.2+o(1)} .
\]
The last inequality uses the smallest prime in a genuine sorted tuple meeting the box. One can retain just boxes meeting the sorted domain. Hence the range for $P$ in (3) holds for small $\eta$, even when the smallest prime is above the specific cutoff of K5 Theorem 1.1. Comparing $U$ with arbitrarily small fixed enlargements as in [mu-window §2.1](mu-window.md), the PNT and harmonic prime integration give
\[
                  \sum_{\mathcal C}|\mathcal C|\le(V_5(U)+o_U(1))\Pi.    \tag{4}
\]
The changed ordering at an interval overlap costs only a strip of width $O(1/L)$ about an equality plane. Repetitions are negligible by the square-divisor estimate. Discard rectangles with $|\mathcal C|\le x^{0.21}$ at negligible cost even with the log-prime weight.

### 2.2. First sieve, Buchstab subtraction and local remainders

For each rectangle use the multiset $\mathcal B$ of $N-pv$. Sieve by primes $\mathcal P=\{\ell:\ell\nmid N\}$, with fractions $1/(\ell-1)$. Write $S(\mathcal B,\mathcal P,u)$ for the number of elements avoiding these primes below $u$, and $\mathcal B_r$ for the submultiset of multiples of $r$. Mertens gives
\[
   W_N(u)=\prod_{\ell<u,\ell\nmid N}\left(1-\frac1{\ell-1}\right)
          =(1+o(1))S(N)e^{-\gamma}/\log u
\]
uniformly for $u\ge x^\sigma$ at any fixed $\sigma>0$. The dimension-one product bound has an absolute constant as deleting primes from the inverse product only decreases it. The prime 2 is omitted. Fix a small $\sigma>0$ and set
\[
            z_s=x^\sigma,\qquad z_t=x^{25/128}L^{-4},\qquad u_0=128/25.
\]
All $N-pv$ in the original range that are prime survive the sieve at $z_t$.

At $z_s$ use the ordinary upper linear sieve with level $x^{0.49}$. The sum of absolute remainders for each rectangle is $O_{A_0}(xL^{-A_0})$ for every fixed $A_0$ by the two-array argument in [mu-window §2.1](mu-window.md), applied to $\alpha,\beta$ above. In particular the first array is an interval of primes for the small-conductor step, the second is bounded, and every factor exceeds $x^{0.14}$ for the principal correction. Thus
\[
 S(\mathcal B,\mathcal P,z_s)
 \le\frac{|\mathcal C|S(N)e^{-\gamma}}{\sigma L}
       \big(F(0.49/\sigma)+o_\sigma(1)\big)+O_{A_0}(xL^{-A_0}),        \tag{5}
\]
with the standard upper function $F$. Use Buchstab's identity to subtract $S(\mathcal B_\ell,\mathcal P,\ell)$ for $\ell\in\mathcal P$ in the range from $z_s$ to $z_t$. Partition this range into intervals $[Q,(1+L^{-4})Q)$, dropping the last incomplete interval. This weakens the subtraction. Replace $\ell$ in the sifting threshold by $Q$ and pay the pairs of distinct primes $\ell'<\ell$ from one interval with $\ell'\ell\mid N-pv$. The total cost over **all** rectangles is
\[
      \ll \sum_Q \left(x\left(\sum_{Q\le\ell<(1+L^{-4})Q}1/\ell\right)^2
                        +\#\{\ell\text{ in this interval}\}^2\right)
          \ll_\sigma x L^{-5}+O(z_t^2).
\]
Indeed each product $pv$ has bounded total multiplicity. There are $O(L^5)$ intervals and their harmonic weights are $O_\sigma(L^{-5})$ by Brun–Titchmarsh. This is $o(x/L^2)$, even before the normalization of prime counts.

For these $\ell$ apply the lower linear sieve of K5 Lemma 5.4 to $\mathcal B_\ell$ at $Q$ with $D_Q=X^{1/2-\eta}Q^{-1/2}$, main mass $|\mathcal C|/(\ell-1)>1$, and fixed accuracy parameter $\epsilon_1$. We take $\eta<\sigma/2$ and $\eta<0.005$. The conditions $X^\eta\le Q\le X^{25/128}$ and $Q\le D_Q^{1/2}$ hold for large $x$ because $X\asymp x$ and $25/128< (1-2\eta)/5$. Also $N\le X(\log X)^{A_0}$. Every $\ell$ uses the same bounded list of well-factorable coefficients at this $Q$, independent of the sequence. The lower main term is
\[
       \frac{|\mathcal C|}{\ell-1} W_N(Q)
             \left(f\left(\frac{\log D_Q}{\log Q}\right)
                    -O(\epsilon_1)-o_{\epsilon_1,\sigma}(1)\right),
\]
where $f$ is the lower sieve function. Its signed remainders have $d$ dividing the product of the sieve primes below $Q$, so $(d,\ell)=1$. Use (3) with $a=N$, $R=Q$, $c_r$ the indicator of the eligible primes in the present interval, and the rectangle arrays. The needed main term has unrestricted numerator $|\mathcal C|$ in place of the coprime numerator. The correction summed absolutely is negligible. For each $pv$, a prime dividing $(pv,\ell d)$ is at least $x^{0.14}$ and there are at most five. For a given prime $p_0\mid pv$,
\[
       \sum_{\ell,d\le x,\ p_0\mid \ell d}\frac1{\varphi(\ell d)}
        \le\sum_{\ell,d\le x,\ p_0\mid \ell d}
                      \frac1{\varphi(\ell)\varphi(d)}\ll L^2/p_0 .
\]
Even after summing over all intervals and rectangles the loss with these prime factors is $o(x/L^2)$. The (3) errors cost $O_{\epsilon_1}(x L^{15-A_0})$, also negligible by taking $A_0>20$.

### 2.3. Main coefficient

Summing the lower main terms by the prime harmonic measure with $\ell=x^{1/u}$ gives
\[
 \frac{|\mathcal C|S(N)e^{-\gamma}}{L}\left(
     \int_{u_0}^{1/\sigma} f\left(\frac{u-1}{2}-\eta u\right)\,du
          -O(\epsilon_1/\sigma)-o(1)\right).
\]
Indeed $W_N(Q)$ contributes $u/L$ times $S(N)e^{-\gamma}$, while $1/(\ell-1)$ contributes $du/u$ in reversed order. Primes dividing $N$ have negligible harmonic mass in this range. The variations from $X\asymp x$, the intervals and the final incomplete interval vanish with $x$ for fixed parameters. Subtract from (5), sum over the rectangles, take limsup in $x$, then let $\eta,\epsilon_1\downarrow0$ at fixed $\sigma$, finally $\sigma\downarrow0$. Since $F(s)=1+O(e^{-s})$ for large $s$, the coefficient after multiplying by the prime log weight $(L+O(1))/S(N)$ is
\[
 K_0=e^{-\gamma}\left(u_0+2\int_{(u_0-1)/2}^{\infty}(1-f(s))\,ds\right)
       =4-e^{-\gamma}+4\int_2^{103/50}\frac{\log(s-1)}s\,ds .
\]
The identity uses $(sF(s))'=f(s-1)$ for $s>3$, $3F(3)=2e^\gamma$ and $s f(s)=2e^\gamma\log(s-1)$ on $[2,4]$. In particular $4\int_2^{103/50}\log(s-1)\,ds/s\le(3/50)^2$. The arithmetic check in §4 proves $\gamma<0.578$ and $e^{0.578}<1.783$, giving $K_0<4-1000/1783+(3/50)^2<3.443$. With (4) this proves (1). Only an upper bound is needed.

## 3. Three signed divisor coefficients

For the rest put $k=3.443$. The estimates from [mu-window §§2–3](mu-window.md) still give the fourfold actual bound and the exact model mass for every fixed region supported on $t_i\ge0.148$, since the auxiliary lower threshold for boxes is still $0.14$. In particular this covers all deleted strips. Take $0<\varepsilon<10^{-5}$ sufficiently small. There are at most six rough factors because $7(\nu-2\varepsilon)>1$, and only subsets of size at most three can occur below the threshold $1/2$. After discarding repetitions and $O(\varepsilon)$ strips about $t_i=\nu$ and proper subset sums $1/2$ as in that proof, the full rough coefficients are as follows.

* With two or three factors the coefficient is unchanged. It vanishes for two, and for three is $-2$ if all are below half and zero otherwise.
* With four factors it is $-(j-1)$ when the largest component exceeds half, zero otherwise. With six it is $-10(j-1)$ by complementary triple pairs.
* With five it is $6-(1+j)R$, where $R$ counts pairs of sum greater than $1/2$. Such pairs intersect, and a triangle would force three components to sum to more than $3/4$, leaving too little for two components at least $0.148$. Thus at least three edges force a unique common center, and $R\le4$.

As in [mu-window](mu-window.md) use $-wH_j\ge bH_j-a(H_j)_+$, applying (1) only for the five-factor positive part. Write $B_3,I_5,J$ for the integrals in [mu-window §3](mu-window.md) and $W_4,W_6$ for [triple-deformation §2](../round2/triple-deformation.md), always computed at the new $\nu$. In particular $J=2\int R\,dV_5$. Let $V_r^*=V_5(R=r)$, $T_3=V_3^*+4V_4^*$, $T_4=V_4^*$. The constants in (2) are
\[
 \begin{aligned}
 C_1&=B_3+(k-1)(-6I_5+J)-2k T_4,\\
 C_2&=B_3+(k-1)(-6I_5+\tfrac32 J)-3k T_3+6k T_4-W_4-W_6,\\
 C_5&=C_2+3\left(kV_1^*-\tfrac12J-W_4-W_6\right).                      \tag{6}
 \end{aligned}
\]
Indeed $(6-2R)_+=6-2R+2\,1_{R=4}$ and $(6-3R)_+=6-3R+3\,1_{R=3}+6\,1_{R=4}$. In the last change the five-factor weight decreases by $3R$ and the positive part decreases by $3\,1_{R=1}$. The coefficient on $J$ in the final line after collecting terms is $3(k-2)/2>0$, so a lower bound on $J$ may be used in both occurrences **when combined**.

### 3.1. Star bounds

As in the earlier triple note, integrate over center $c$ from $1/4$ to $1-4\nu$, put $b=\max(\nu,1/2-c)$ and $d_i=(1-c-ib-(4-i)\nu)_+$. Counting choices of $i$ leaves on an unordered star gives
\[
   T_3\le\int\frac{d_3^3\,dc}{36 c\,b^2\nu(b+d_3)},\quad
   \int\frac{d_4^3\,dc}{144c((1-c)/4)^4}\le T_4
           \le\int\frac{d_4^3\,dc}{144c b^3(b+d_4)}.                   \tag{7}
\]
For the upper bounds expand the product of the four leaf coordinates about their lower endpoints. The normalized linear term is at least $d_i/b$ and all higher terms are nonnegative. For the lower bound use AM–GM on the four leaves. The shifted simplex volume is $d_i^3/6$. Three edges at such a center require $c>1/4$ since otherwise their total with the center exceeds one.

### 3.2. A one-dimensional lower bound when exactly one pair is large

Choose the unique large pair in ten ways. Denote the three remaining coordinates by $a,b,c$ in arbitrary order, put $t=a+b+c<1/2$ and $m=\max(a,b,c)$. The pair coordinates have sum $1-t$ and each must be below $1/2-m$ to avoid a second large pair. Hence one lies between $1/2-t+m$ and $1/2-m$. The lower endpoint exceeds $m$ and thus $\nu$, and the interval is nonempty since $m\le t-2\nu<t/2$. No pair among the other three can exceed half. Integrating one of the chosen pair coordinates gives
\[
 V_1^*=\frac16\int_{\substack{a,b,c\ge\nu\\a+b+c<1/2}}
      \frac{\log((1/2-m)/(1/2-t+m))}{(1-t)abc}\,da\,db\,dc.
\]
At fixed $t$ the log is positive and convex in $m$ because its second derivative is $(1/2-t+m)^{-2}-(1/2-m)^{-2}$. Also $(abc)^{-1}\ge27/t^3$. Under uniform projection measure on this triangle the mean maximum is $\bar m=\nu+(11/18)(t-3\nu)$. Indeed for a uniform three-component point of sum one the probability that the maximum exceeds $u$ is $3(1-u)_+^2-3(1-2u)_+^2+(1-3u)_+^2$ by inclusion-exclusion. Integrating over $u\in[0,1]$ gives $11/18$. The triangle has area $(t-3\nu)^2/2$ in projection measure. Jensen therefore yields
\[
      V_1^*\ge\int_{3\nu}^{1/2}\frac{27(t-3\nu)^2}{12t^3(1-t)}
               \log\!\left(\frac{1+u}{1-u}\right)dt,\qquad
       u=\frac{t-2\bar m}{1-t}=\frac{15\nu-2t}{9(1-t)}.              \tag{8}
\]
This lower bound gives the improvement from the last line of (6).

## 4. Reproducible integer enclosures

The companion [k5-certificate.py](k5-certificate.py), SHA-256 3AE4449440E8E42F5CC06F2F7AADD586882618365837396519DB9394CCF87509, was run with Python 3 and uses integers and rational numbers only. For the Euler bound use $\gamma<H_{1000}-\log1000$ and the lower bound for $\log1000=6\sum_{j\ge1,\ j\ {\rm odd}}(9/11)^j/j$ through $j=203$. Bound the tail of the exponential after order 13 by $2/14!$ at $0.578$.

For the integrals the mesh has $M=400000$ cells, $a=M\nu$ and scale $K=10^{15}$. The code reuses the ordered-density recursion of [mu-window §4](mu-window.md) and the two star sums of [triple-deformation §3](../round2/triple-deformation.md). For clarity, if $F_i(t)$ integrates $1/\prod_{j=1}^i t_j$ on $\sum t_j=t,\ t_j\ge\nu$ in projection measure, then $F_1(t)=1/t$ above $\nu$ and $F_i(t)=(i/t)\int_0^{t-\nu} F_{i-1}(v)\,dv$ above $i\nu$, all zero below their respective cutoffs. The computed expressions are
\[
 \begin{aligned}
 B_3&=1-F_3(1)/3+\int_{2\nu}^{1/2}F_2(t)F_1(1-t)\,dt,&
 I_5&=F_5(1)/120,\\
 J&=\tfrac16\int_{1/2}^{1-3\nu}F_2(t)F_3(1-t)\,dt,&
 W_4&=\tfrac16\int_{3\nu}^{1/2}F_3(t)F_1(1-t)\,dt,\quad W_6=F_6(1)/72 .
 \end{aligned}
\]
For the extra upper bound in (7) take the lower endpoints for $c,b$ and an upper bound for $d_4$, using monotonicity of $d^3/(b+d)$. For (8) on cell $i$ take the lower bound $(15a-2(i+1))/(9(M-i))$ for $u$, the lower endpoint for $t-3\nu$, and upper bounds for each denominator factor separately. Use $\log((1+u)/(1-u))\ge2\sum_{j=1,3,\ldots,11}u^j/j$ with every multiplication rounded down to the given scale. The outputs for the additional integrals and final lower bounds are below. All entries are floors in units $10^{-12}$, so add one unit to use a displayed upper bound. The actual code combines unrounded rationals in (6).

| $\nu$ | upper $T_3$ | lower $T_4$ | upper $T_4$ | lower $V_1^*$ | lower $C_1$ | lower $C_2$ | lower $C_5$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| .1498 | 291963927 | 63715005 | 65200593 | 928468686 | -667558041 | -60977107 | 33177193 |
| .1499 | 284892718 | 62186521 | 63619645 | 912906647 | 344341729 | 944039075 | 1056634953 |
| .1500 | 277953789 | 60686095 | 62068327 | 897508976 | 1354320496 | 1947106913 | 2077424824 |

These numbers measure only the one-sided lower-bound calculation. No information about the missing signed sum on the remaining prime supports is inferred from them.
