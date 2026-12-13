# Distinct slopes sharing a prime at a fixed even integer

12 December 2026. C4 working paper. Internal deductions from the local complete-complement sieve inputs and ordinary maximal Bombieri–Vinogradov (BV), Siegel–Walfisz and the multiplicative large sieve. No Lean or external acceptance. No pointwise prime-pair asymptotic is an input.

## 1. Result and conventions

Fix sufficiently small $a>0$ and set $\rho=1/4-a$. Limits in $N$ are through even integers. The symbol $o_a(1)$ is for $N\to\infty$ at fixed $a$. Write $o_*(1)$ if the absolute limsup in $N$ tends to zero as $a\downarrow0$. Put
\[
 L=\log N,\quad I=[N/4,3N/4],\quad H=N/2,\quad T=H/L,\quad
 P(x)=1_{\mathbb P}(x)\log x,\quad
 D(k)=\prod_{\ell\mid k,\ell>2}\frac{\ell-1}{\ell-2},\quad
 S=2D(N)\prod_{\ell>2}\left(1-(\ell-1)^{-2}\right).
\]
Products here use primes. Define $G$ as the number of ordered prime pairs of sum $N$ in $I$, divided by $SH/L^2$. Throughout, $x=N-qk$ and $x'=N-qj$. The outside variable $q$ is a **prime**, $N^a<q\le N^{1/2-a}$ and $q\nmid N$. The slope $k$ runs over
\[
 {\cal K}_q=\{k\ge1:(k,N)=1,\ N-qk\in I\},\qquad K_q=H/q.
\]
Thus $K_q/2\le k\le3K_q/2$, and $qk,qj$ are composite. Both slopes are polynomially separated from 1 and $N$.

Use the nonnegative Selberg square $U$ of [the complete-sum argument, §2](../../../C-complete-whole.zh.md), with $R=N^\rho/L^{B_0}$ for fixed sufficiently large $B_0$. Explicitly
\[
 U(z)=\left(\sum_{d\mid z}\lambda_d\right)^2=\sum_{e\mid z}\beta_e,\quad
 \lambda_d=\mu(d)D(d)\frac{H_{Nd}(R/d)}{H_N(R)},\qquad
 H_b(t)=\sum_{\substack{l\le t,\ (l,b)=1\\l\ {\rm squarefree}}}\prod_{\ell\mid l}(\ell-2)^{-1}.
\]
Set $\lambda_d=0$ unless $d\le R$ is squarefree and $(d,N)=1$. In particular $U(x)=1$ at every prime $x\in I$. We use $\beta_e=0$ unless $e\le R^2$ is squarefree and $(e,N)=1$, $|\beta_e|\le\tau(e)^4$, $0\le U(z)\le\tau(z)^4$, and
\[
 Q=\sum_e\beta_e/\varphi(e)=1/H_N(R)
   =(1+o_a(1))S/(\rho L),\qquad C_N=LQ/S .
\]
These identities follow from [the finite diagonalization and Euler product, §§2,4](../../../C-complete.zh.md).

The first profile $w_{qk}$ vanishes unless $n=qk$ is squarefree with **least prime factor $q$**. In that case write $q_1=q<\cdots<q_m$ for its prime factors and $t_i=\log q_i/L$. Take
\[
 w_{qk}=\left(\sum_{E\subseteq\{1,\ldots,m\}}(-1)^{|E|}
      \left(1-\sum_{i\in E} t_i/\rho\right)_+\right)^2 .
\]
This uses $m\le1/a$ and is bounded and piecewise Lipschitz for fixed $a$. Set
\[
 V_q=\sum_{k\in{\cal K}_q}D(k),\qquad
 A_q=\sum_k w_{qk}D(k),\qquad B_q=A_q+K_q/L^2,\qquad B=\sum_q B_q,\qquad
 c_{qk}=w_{qk}-A_q/V_q .
\]
A bare sum on $k,j$ uses the set $\mathcal K_q$. The regularizer keeps rows of arbitrarily small mass harmless. Crucially $\sum_k c_{qk}D(k)=0$ for **each** $q$. The second term uses the full unit slope interval. This cancels any distortion proportional to $D(k)$ depending only on the common prime $q$.

For real functions $Z$ on $I$ put
\[
 J(Z)=\frac1B\sum_q\frac1{B_q}
    \sum_{k\ne j} c_{qk}c_{qj} Z(N-qk)Z(N-qj).
\]
The mixed expression $J(Z,Z')$ replaces the second factor by $Z'$. Consider
\[
 X(x)=P(x)/S,\qquad
 Y(x)=\frac{\log x}{S}U(x)1_{x\ {\rm composite}} .
\]
In $J(Y)$ both $x,x'$ must be composite. It contains no count of an original prime representation and both complete complements $N-x,N-x'$ are composite. Every nonzero term involves **distinct slopes sharing the very same prime**. The subtraction in $c$ makes this a signed sum.

The estimates below are
\[
 \boxed{\displaystyle
 J(Y)=J(X)+o_a(1)=-J(X,Y)+o_a(1),\quad
 J(Y)\ge (1-G)^2/9-o_*(1),\quad
 J(Y)\le 3+\tfrac23(1-G)+o_*(1).}                    \tag{1}
\]
In particular, for every $\epsilon>0$ one can fix $a$ sufficiently small so every sufficiently large even **miss** satisfies
\[
                  1/9-\epsilon\le J(Y)\le 11/3+\epsilon.          \tag{2}
\]
For such a choice any further estimate $J(Y)\le1/9-2\epsilon$ on all sufficiently large misses rules them out. The limiting ratio of these upper and lower estimates is 33. This measures the loss of this method. The lower bound uses a first moment, while the actual second moment also contains a nonnegative variance not determined by the first moment. Section 6 tests the reflection-excluding surrogate.

The sharper single-row consequence with threshold $1.33356$ is already in [the split-weight paper](../../../C-complete-split.zh.md) and [its review](../../../C-split-review.zh.md). In (1) the assignment of the smallest factor to $q$, the signed contrast and the costed diagonal matter. This paper does not increase that single-row threshold.


## 2. Arithmetic normalization and the first moment

The elementary expansion
\[
 D(k)1_{(k,N)=1}=\sum_{d\mid k} b_N(d),\qquad
 b_N(\ell)=\begin{cases}-1&\ell\mid N,\\1/(\ell-2)&\ell\nmid N\end{cases}
\]
uses multiplicative squarefree support. The Euler product gives $\sum b_N(d)/d=1/S$ and $\sum |b_N(d)|/\sqrt d\le N^{o(1)}$. Hence, uniformly in $q$,
\[
 V_q=K_q/S+O(\sqrt{K_q} N^{o(1)}),\qquad
 A_q\ll_a K_q/L,\qquad |c_{qk}|\ll_a 1 .                        \tag{3}
\]
For the second bound $D(k)=1+O_a(N^{-a})$ on $w$ support. Fix the prime factors of $k$ other than the largest, with product $d$. The last prime is $\asymp K_q/d$ and exceeds $N^a$, so its count is $O_a(K_q/(dL))$. The reciprocal sum of those products is bounded in terms of $a$ by the prime harmonic sum on $[N^a,N]$. We used $1\ll S\ll\log L$ and $\sum_q K_q\ll_a H$.

The two total masses are
\[
 B/T=3+o_*(1),\qquad
 \frac1T\sum_{q,k} w_{qk}X(N-qk)=4-G+o_*(1).                     \tag{4}
\]
Apply [the complete-sum identities (3), (5), (6)](../../../C-complete-whole.zh.md) to $n=N-x\in I$, using $2a$ in place of its $\alpha$ for the permitted small-factor budget. With $U(n)$ as weight, both the $P(N-n)/S$ total and the $D(n)1_{(n,N)=1}$ total are $(1/\rho+o_a(1))T$. On prime $n$ the two contributions are $(G+o_a(1))T$ and $(1+o_a(1))T$, respectively. The use of $\log x=L+O(1)$ costs $O(G/L)$ after normalization, and $G=O(1)$ already follows from nonnegativity. The possible nonunit midpoint and endpoints cost $N^{o(1)}$.

In both remaining totals the cost of any prime factor $\le N^a$ is $O(a)T+o_a(T)$ by the folded square estimate. Square divisors of larger primes cost at most $N^{1-a+o(1)}$. If the smallest factor exceeds $N^{1/2-a}$ only a semiprime with both factors near $\sqrt N$ remains. Fix its smaller prime $q$. The two-form upper sieve on $r,N-qr$ with $r\asymp N/q$ gives $O(SD(q)H/(qL^2))$ pairs for $q\nmid N$, with a uniform constant for $a<1/20$. See [the two-root estimate (8)](../../../C-complete.zh.md). The model uses just the prime upper bound on $r$. The harmonic cost of these $q$ is $O(a)+o(1)$, and $U(qr)=1$ there. Thus this deletion costs $O(a)T+o_a(T)$. In the surviving support $D(qk)=D(k)(1+O_a(N^{-a}))$. There is one orientation by unique factorization. The difference $U(qk)-w_{qk}=o_a(1)$ is uniform by the complete-sum formula for $\lambda_d$ and $H_N$ on powers of $N$. The total mass before applying either weight is $O_a(T)$ in both measures by (3) and the same two-form sieve after fixing all but the last factor. Finally $\sum_q K_q/L^2=O_a(T/L)$. This proves (4).

For the unrestricted comparator put $T_q^0=\sum_k X(N-qk)$. A prime $x\mid N$ would force $x\mid k$ and $x\ge N/4>k$ for large $N$ since $q\nmid N$. Ordinary maximal BV at moduli $q$ yields
\[
 \sum_q |T_q^0-V_q|\ll_{a,A} N L^{-A}\quad\text{for every fixed }A.       \tag{5}
\]
Indeed its main term $H/(S(q-1))$ differs from $K_q/S$ by $O(K_q/q)$, summable with a power saving. The errors of (3) are power-saving in aggregate as well. The centered mean is therefore
\[
 m_N=\frac1B\sum_{q,k} c_{qk}X(N-qk)
       =(1-G)/3+o_*(1).                                             \tag{6}
\]

## 3. A simultaneous estimate with the same prime on both slopes

We need the following absolute first moment for every fixed $E>0$:
\[
 \sum_q\left|\sum_k w_{qk}U(N-qk)-Q A_q\right|
        \ll_{a,E} N L^{-E}.                                         \tag{7}
\]
Here $q$ is allowed arbitrary bounded coefficients when the absolute values are dualized. This is a change of orientation from [the product BV argument, §2](../../../C-conditioned-rows.zh.md). It is important to retain a **different** free prime in $k$ for small conductors.

To prove (7), replace $A_q$ by $\sum_k w_{qk}$ at power-saving cost by (3). Expand $\beta_e$. Choose phases on $q$ of modulus at most one. For each $m$ partition the ordered prime factors into intervals of ratio $1+L^{-F}$, $F$ sufficiently large depending on $E$ and $a$. On each complete ordered box in the support replace $w$ by its value at a representative point, at cost $O_a(L^{-F})$ per point. There are $L^{O_{a,F}(1)}$ boxes. Points near the product endpoints, ordering boundaries and one-variable endpoints have total count
\[
 O_a(NL^{1-F}+N^{1-a}L^{O(1)}).
\]
For a product boundary count the integers $qk$ in the short band, using unique factorization. For close coordinates fix a prime $v\ge N^a$, use at most $O(vL^{-F}+1)$ choices of its neighbor and $O(N/v^2)$ for the remaining product, then sum over $v$. A single-coordinate boundary is handled by summing $N/v$ over its short band. The deleted terms weighted by $U$ are negligible by Cauchy and $\sum_{x\le N}\tau(x)^8\ll N L^{O(1)}$. Coprimality to $N$ is imposed individually on each factor. These arguments also pay the representative error for the signed phases.

On one such box split a prime $r$ belonging to $k$ from the other factors, including $q$. The hyperbolic variable lengths $X_1,X_2$ satisfy $X_1 X_2\asymp N$, $\min(X_1,X_2)\gg N^a$. The coefficients on the product of other factors have modulus at most one, since the factors are in ordered disjoint intervals. For
\[
 e\le N^{2\rho},\quad(e,N)=1,\quad
 \Delta_e=\sum_{r,z}\alpha_z1_{r\ {\rm prime},\,r\nmid N}
       (1_{rz\equiv N\bmod e}-1/\varphi(e))
\]
with variables in this box, one has $\sum_e|\Delta_e|\ll_{a,D} NL^{-D}$ for every fixed $D$. Indeed the principal-character discrepancy from $(rz,e)>1$ costs $O_a(N^{1-a}L^{O(1)})$ in total by summing first over a prime $\ell\mid e,\ \ell\ge N^a$ and using $O(N/\ell)$ products. For conductor $t>1$, write $e=tu$ and absorb $(rz,u)=1$ in the two coefficients. The outer factor is at most $1/(\varphi(t)\varphi(u))$. Up to $t\le L^{D_1}$ use Siegel–Walfisz on the prime $r$, deleting $O(L)$ primes dividing $Nu$. The prime endpoints are at least $N^a$ up to absolute factors, so any fixed logarithmic saving is available. For $t\asymp T_1>L^{D_1}$ at fixed $u$, Cauchy and the primitive multiplicative large sieve give
\[
 \frac{L^{O(1)}}{\varphi(u)T_1}
 \sqrt{X_1X_2(X_1+T_1^2)(X_2+T_1^2)}
 \ll\frac{L^{O(1)}}{\varphi(u)}
 \left(\frac{N}{T_1}+\frac{N}{\sqrt{X_1}}+\frac{N}{\sqrt{X_2}}+T_1\sqrt N\right).
\]
Here $T_1\le N^{1/2-2a}$. Choose $D_1$ sufficiently large and sum over $u$ and dyadic intervals. The extra $\tau(e)^4$ from $|\beta_e|$ is absorbed by Cauchy with higher initial log saving and $|\Delta_e|\ll N/\varphi(e)$ by unique factorization. Choose $D$ after $F$ to pay the box count. This proves (7).


For the unrestricted side we also have, uniformly in $q$,
\[
 \sum_k U(N-qk)=(1+o_a(1))QV_q.                                    \tag{8}
\]
Indeed CRT with $(k,N)=1$ gives $K_q\varphi(N)/N$ times $\sum_{(e,q)=1}\beta_e/e$, with rounding error $O(R^2N^{o(1)})=o_a(K_q/L)$ since $K_q\gg N^{1/2+a}$. Removing $(e,q)=1$ costs $O(L^{O(1)}/q)$ in the coefficient. The relation
\[
 (\varphi(N)/N)\sum_e\beta_e/e=(1+o_a(1))Q/S
\]
requires care because the density here is $1/\ell$ rather than $1/(\ell-1)$. On $\ell\le R,\ \ell\nmid N$ take independent indicators with probabilities $g_\ell=1/(\ell-1)$ and denote the squarefree product by $M$. Changing to probabilities $1/\ell$ gives
\[
 \sum_e\beta_e/e
 =\prod_{\ell\le R,\ell\nmid N}\frac{(\ell-1)^2}{\ell(\ell-2)}
  \,{\bf E}\left[U(M)\prod_{\ell\mid M}(1-g_\ell)\right].
\]
The unrestricted expectation of $U(M)$ is $Q$. The deduction caused by the extra product is at most $\sum_\ell g_\ell^2 Q_\ell$, with
$Q_\ell={\bf E}[U(M)\mid\ell\mid M]\le Q$. Indeed by [the fold in §3](../../../C-complete-whole.zh.md),
$Q_\ell=Q^2\sum_{R/\ell<d\le R,\,(\ell N,d)=1}h(d)$, where $h$ is the squarefree summand of $H_N$. For each fixed $\ell\nmid N$ this is $o_a(Q)$ uniformly as $N$ grows by the asymptotic for $H_N$. Absolute summability of $(\ell-1)^{-2}$ proves the claim. The outside product times $\varphi(N)/N$ is $(1+O(1/R))/S$. This proves (8).

## 4. From first moments to actual off-diagonal pairs

Give $q$ probability $B_q/B$ and write $\|\cdot\|_2$ for the resulting norm. Define
\[
 h_q=A_q/B_q,\quad
 z_q(Z)=B_q^{-1}\sum_k c_{qk} Z(N-qk),\quad
 u_q(Z)=B_q^{-1}\sum_k w_{qk} Z(N-qk),\quad
 v_q(Z)=h_q V_q^{-1}\sum_k Z(N-qk).
\]
Thus $z=u-v$, $0\le h\le1$ and $\|h-1\|_2=o_a(1)$ by the regularizer. Set $D_0(x)=U(x)\log x/S$. Then
\[
 \|u(D_0)-C_Nh\|_2+\|v(D_0)-C_Nh\|_2+
       \|v(X)-h\|_2=o_a(1).                                      \tag{9}
\]
For the first term initially use $L$ in place of $\log x$. Equation (7) gives $L^1$ error of arbitrarily high log saving after division by $B$. The uniform bound is polynomial in $L$ since
\[
 \sum_{k\in{\cal K}_q} U(N-qk)
 \le \sum_{e\le R^2}\tau(e)^4(K_q/e+1)\ll_a K_q L^{O(1)} ,
\]
where $q\mid e$ yields no solutions. Together with $B_q\ge K_q/L^2$ this upgrades to $L^2$ convergence. The second term uses (8) directly. Positivity now permits $\log x=L+O(1)$ at an $O_a(1/L)$ norm cost. The last term follows similarly from (5), using $T_q^0\ll K_q L/S$ and $V_q\asymp K_q/S$.

True prime support enters through $X+Y=D_0$ and $0\le X,Y\le D_0$. Consequently $z(X)+z(Y)=o_a(1)$ in $L^2$ and both norms are bounded. The diagonal removed from the square of any of these norms, or from a mixed product, costs
\[
 \frac1B\sum_q B_q^{-1}\sum_k |c_{qk}|^2 D_0(N-qk)^2
    \ll_a \frac{N^{1/2-a+o(1)}}{T}=o_a(1).                       \tag{10}
\]
This uses the divisor bound $U(x)\le N^{o(1)}$ and the full regularizer. Thus the three off-diagonal forms have the first relation in (1). Also
\[
 J(X)=m_N^2+{\rm Var}(z_q(X))+o_a(1).
\]
For the upper estimate write $r=u(X)\ge0$. By (9), $\|(r-C_N)_+\|_2=o_a(1)$, and $z(X)=r-1+o_a(1)$ in norm. Hence $\mathbb E r^2\le C_N\mathbb E r+o_a(1)$, by Cauchy on the excess. Since $\mathbb E r=1+m_N+o_a(1)$, the upper estimate is $C_N-1+(C_N-2)m_N+o_a(1)$. Equations (6) and $C_N=4+o_*(1)$ prove (1).

In particular this tests a pair estimate after removing a separate background for each $q$. The estimate is for $q$ averaged at a fixed $N$. It is not uniform for each individual $q$. Vanishing of the central count suffices for $G=0$ in (1). No substitution of a central window for the full range in the older slope threshold is used.


## 5. The full local benchmark cancels for the prime-pair form

For distinct $k,j$ define the standard local product for the three linear forms $t,N-kt,N-jt$,
\[
 {\mathfrak T}_{k,j}=\prod_\ell\frac{1-\nu_\ell/\ell}{(1-1/\ell)^3},
 \qquad \nu_\ell=\#\{t\bmod\ell:\ell\mid t(N-kt)(N-jt)\}.
\]
There is no assumption that the prime-pair sums have this asymptotic. The deterministic statement is
\[
 \frac1B\sum_q\frac1{B_q}\sum_{k\ne j} c_{qk}c_{qj}
                 {\mathfrak T}_{k,j}/S^2=o_a(1).                \tag{11}
\]
Thus even after the ordinary three-form local term is subtracted in each pair of $J(X)$ the bounds in (1) are unchanged.

For $\ell\mid N$ both slopes are units, leaving only the root 0. For $\ell\nmid N$ a slope divisible by $\ell$ gives no root of its own. When both are units the two nonzero roots coincide precisely for $k\equiv j\bmod\ell$. Direct division gives
\[
 \frac{{\mathfrak T}_{k,j}}{S^2D(k)D(j)}
 =\prod_{\ell\nmid N}(1+g_\ell(k,j)),\quad
 g_\ell(k,j)=
  1_{\ell\nmid kj}\frac{(\ell-1)1_{\ell\mid k-j}-1}{(\ell-2)^2}.
\]
This includes the potentially vanishing local factor at 3. For squarefree $(d,N)=1$ let $g_d=\prod_{\ell\mid d}g_\ell$. Character orthogonality on each component gives
\[
 g_d(k,j)=\frac{\sum_{\chi\bmod d}^{*}\chi(k)\overline{\chi(j)}}
                     {\prod_{\ell\mid d}(\ell-2)^2}.
\]
The star denotes primitive characters, with the trivial character for $d=1$. For an off-diagonal pair the product expansion converges absolutely. It must be truncated before inserting the diagonal.

Fix $Z=L^{40}$. For $d\le Z$, include the diagonal temporarily at total normalized cost $O_a(N^{-1/2-a+o(1)})$ by (10) with additional powers of $L$. The term $d=1$ is exactly zero. For every primitive character of $1<d\le Z$ and every fixed $F>0$ one has uniformly
\[
 \sum_k c_{qk}D(k)\chi(k)\ll_{a,F} K_q L^{-F}.
\]
Indeed the unrestricted part follows from the $b_N$ expansion of §2 with bound $O(d\sqrt{K_q}N^{o(1)})$ by summing complete periods. In the $w$ part replace $D(k)$ by 1 at a power-saving cost, fix all but the largest prime of $k$ as in (3), and use Siegel–Walfisz on that prime. Its allowed range is an interval minus $O(L)$ primes dividing $N$. The weight has bounded variation $O_a(1)$ there. Summation over the fixed factors costs only their bounded harmonic sum. Taking $F$ large pays all $d\le Z$ and characters, including the denominator losses $K_q/B_q\le L^2$.

For the tail put $h=|k-j|>0$. We have
\[
 \sum_{d>Z}|g_d(k,j)|
 \le Z^{-1/2}\prod_{\ell\nmid N}
 \big(1+C\ell^{-3/2}+C\ell^{-1/2}1_{\ell\mid h}\big)
 \ll Z^{-1/2}\prod_{\ell\mid h}(1+C\ell^{-1/2}).
\]
Its sum over $1\le h\le 2K_q$ is $O(K_q Z^{-1/2})$ by expanding and using $\prod_\ell(1+C\ell^{-3/2})<\infty$. The resulting off-diagonal error for fixed $q$ before normalization is $O_a(K_q^2 Z^{-1/2}(\log L)^2)$ since $D(k)\ll\log L$. After summing this is $O_a(L^3 Z^{-1/2}(\log L)^2)$. This proves (11).

## 6. Exact scope of the parity test

Use the [reflection-excluding random weights](../../endpoint-test.md) at this single $N$ and call them $A(x)$, distinct from $A_q$. In $I$ their expectation is
\[
 b_x= S D(N-x)1_{(N-x,N)=1}(1+\lambda_{\rm L}(N-x)),\qquad
 \lambda_{\rm L}(n)=(-1)^{\Omega(n)} .
\]
The choices on different reflection orbits are independent. The same realization satisfies $A(q)=P(q)$ here for large $N$. Define
\[
 X_A=A/S,\quad X_A^\#=U A/S,\qquad
 Y_A=U(\log x-A(x))/S=D_0-X_A^\# .
\]
For $A=P$, $X_A^\#=X_A$ exactly. For the surrogate the support filter in $X_A^\#$ makes a material difference. On the same typical event as the tests in the endpoint paper, augmented by the following polynomially many tests, we obtain
\[
 \boxed{\quad J(X_A)\ge1/9-o_*(1),\qquad
          J(X_A^\#)=o_a(1),\qquad J(Y_A)=o_a(1).\quad}              \tag{12}
\]
The first inequality is for the unfiltered surrogate. The last formula tests the complement of the chosen surrogate set under the original sieve. It does not replace the actual set of composite integers in $Y$ by a different definition without notice.

For the first assertion the proof of (4) applies to $A$ as follows. Its divisor sums on $I$ have errors $O_{a,F}(N/(dL^F))$ for every fixed $F$ and $d\le N^{1-a}$ coprime to $N$. This suffices for $U$ and the folded small-factor estimate since $R^2N^a\le N^{1/2-a}$, with fixed divisor-power coefficient losses. If $n=N-x$ is prime, $A(x)=0$ by the marginal, so the prime layer vanishes. The balanced semiprime strip costs $O(a)T+o_a(T)$ by the endpoint prime-slope tests, dividing the prime log weight there by its lower bound $\gg L$. The same tests with the other factors fixed bound the rough mass by $O_a(T)$, since every prime factor exceeds $N^a$ and the product of all the other factors is between $N^a$ and $N^{1-a}$ for $m\ge2$. The unrestricted comparison (5) follows from the divisor sums with $d=q$ and the unit support. Therefore $\mathbb E z_q(X_A)=1/3+o_*(1)$ where this expectation is over $q$ with the earlier weights. The deleted diagonal costs $o_a(1)$ by the bound $A\le L$. Cauchy proves the first assertion.

For the other two assertions note that $b_x\ll(\log L)^2$. With expectation over the choices, the absolute mean of the signed row $z_q(X_A^\#)$, meaning the absolute value of its expectation, is bounded by
\[
 O((\log L)^2/L)\big(u_q(D_0)+v_q(D_0)\big).
\]
This tends to zero in weighted $L^2$ by (9). For the fluctuations each row uses at most $2K_q+2$ independent reflection orbits, with range $N^{o(1)}$ per orbit for the unnormalized sum. Hoeffding with threshold $K_q^{3/4}$ gives failure probability at most $2\exp(-K_q^{1/2}N^{-o(1)})$. This survives the union over all $q$ and division by $B_q\ge K_q/L^2$ gives $o_a(1)$ uniformly. Consequently $\|z(X_A^\#)\|_2=o_a(1)$, and the same holds for $Y_A$ by (9). The diagonal estimate (10) applies to both. This proves (12).

The filter distinguishes this specified sparse model. A model already supported on integers with no prime divisor below $R$ would satisfy $U=1$ there as well. No impossibility statement for stronger surrogates follows. Neither the off-diagonal moment upper bound needed in (2) nor Goldbach has been proved.

## 7. Why plain odd-character Bessel does not supply the estimate

On one orientation of the [odd-character identity](../../endpoint-test.md), take the $kq$ in a half of the central interval and the outer $p$ on the opposite half. Keep the unique least-factor convention. The candidate vectors on that half indexed by $k$, with entries 1 at these $kq$, have disjoint supports by unique factorization. In the odd-character norm with factor $2/\varphi(N)$, their Gram matrix is exactly diagonal since reflected residues cannot both lie in the same open half. The squared norm of the $k$th vector is its candidate count $M_k$. If $R_k$ counts the actual prime hits, ordinary Bessel gives
\[
 \sum_{M_k>0} R_k^2/M_k\le\#\{p\ \text{prime in the opposite half}\}\ll H/L.
\]
No more than $O_a(H/L)$ candidates occur in total by (3) applied to the support indicator. A common bounded inflation at scale $R_k\asymp SM_k/L$ costs only $O_a(S^2H/L^3)$ in this inequality. Thus there is room of order at least $(L/S)^2$ at this scale. More strongly, the upper bound $R_k\le M_k$ already gives $\sum R_k^2/M_k\le\sum R_k$, so Bessel here adds no restriction to disjointness. In contrast (1) uses the other orientation of the incidence table, with a common prime, the support identity $P U=P$ and the separate unit-interval subtraction for each $q$.
