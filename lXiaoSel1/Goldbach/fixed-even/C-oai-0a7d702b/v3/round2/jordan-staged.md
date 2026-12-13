# Changing the Selberg square after one prime is marked

Local V3 paper candidate. Batches 55–57. The estimated object below has changed from the original pair statistic. The necessary excess on hypothetical missed even numbers is positive. Its **upper bound on the actual prime-supported input remains open**. Nothing here establishes an unconditional prime-pair lower bound. All logarithms are natural. [Outward certificate](jordan-staged.py).

## The proposed reduction

Use the setting and the fixed-simplex comparison of [the explicit argument §2](jordan-explicit.md), and the compact moment, arithmetic transfer and small-label formula of [the square calculation §§1–3](jordan-kernel.md). Fix $N=2x$, $I=(x/2,x]$, $L=\log x$, $\Pi=x/(2L)$, $t(d)=\log_xd$, $a_n=1_{\mathbb P}(N-n)\log(N-n)/S(N)$ with the [same singular series and model $b_n$](../scout/ford-window.md). A miss means $a_n=0$ at all primes in $I$. This includes every failure of binary Goldbach. For the finite windows write
\[
 \alpha=1/6,\quad b=9/20,\quad e=4999/10000,\quad
 U_0=(e-\alpha)/2,\quad U_i=(e-r_i)/2,
\]
where $[\ell_i,r_i)$ partition $[\alpha,b)$ in $J$ equal parts. The subscript $i$ starts at 1. For $F_i(t)=(1-t/U_i)_+^{m_i}$ and $H_i(n)=\sum_{d\mid n}\mu(d)F_i(t(d))$ set
\[
 d_c(n)=\#\{p\mid n:t(p)<c\},\qquad
 G(n)=(d_\alpha(n)-1)H_0(n)^2+
 \sum_{i=1}^J\sum_{\substack{p\mid n\\\ell_i\le t(p)<r_i}}H_i(n)^2 .
\]
Only distinct primes are marked. A marked prime is larger than the support of the kernel, so $H_i(n)=H_i(n/p)$ on that summand. Let
\[
 T_K=\Pi^{-1}\!\!\sum_{\substack{n\in I\ {\rm squarefree}\\3\le\Omega(n)\le K}}(1-a_n)G(n).
\]
For **any** unbounded sequence of misses the following estimates are proposed, with separate choices of weights.

1. $K=9$, $J=170$, $m_0=5$. For each $i$ take the least minimizer of $z^{-9}M_z(1-\ell_i,U_i;z)$ over integers $2\le z\le6$ as $m_i$. Then $\liminf T_9>.095$.
2. $K=8$, $J=68$, **all** $m_i=3$ including $m_0$. Then $\liminf T_8>.1606$.

Thus e.g. a uniform $\limsup T_8\le .1606$ would exclude arbitrarily large misses. It would suffice to prove the upper bound just on the hypothetical missed subsequence. The quantity is signed. A comparison on average over $N$, a simulation, or a bound for a different weight does not supply it.

## 1. Why varying cutoffs are legal

On a prime, $G=-1$. On a semiprime with distinct factors the larger factor is above $x^b$ for large $x$. If the smaller factor has exponent below $\alpha$, the first coefficient is zero and there are no marks in the other bins. If it is in a marked bin, both relevant squares are 1 and cancel. If both are at least $x^b$, then $G=-1$. Repeated prime squares are negligible. Whenever $\Omega(n)\ge3$ and $d_\alpha\ge1$ all terms are nonnegative. If $d_\alpha=0$ then every square equals 1 and $G=d_b-1\ge0$ since the least exponent is at most $1/3$. This reasoning includes repetitions.

For each of the finitely many powers smooth first, with value 1 at zero, support on the positive side up to $U_i+\delta$, $\delta<10^{-5}$, and convergence in $H^{m_i}$ and uniformly with bounded first derivatives as in §2 of the square calculation. Then $U_i+\delta<\alpha$ and every modulus from a marked square has exponent at most $e+2\delta<1/2$. The same divisor-multiplicity argument there gives $\sum_{I}(a_n-b_n)G_\delta(n)=o_\delta(\Pi)$. Each bin is a difference of two distinct-prime count functions multiplying a fixed smooth square. No extra free prime is inserted in this bound.

The prime contribution to that sum on a miss is $(1+o(1))\Pi$. The balanced semiprimes contribute at worst $-3\Pi\log((1-b)/b)+o(\Pi)$ by the lower bound for $b_n-a_n$ from the fixed-simplex comparison. On $k>K$ the debit in $b_n-a_n$ uses only $b_n$, since $G_\delta\ge0$. Tiny prime and repeated-factor bounds of [§2.1](jordan-kernel.md) apply to the sum of finitely many $(1+\omega)H_{i,\delta}^2$. First fix smoothing, then remove tiny primes after taking the large scale limit, then pass back to the polynomial squares by the $z=2$ direct-sum bound there. At the retained depths the same uniform first derivative bound and deletion argument permit replacing $b_n$ by 1 in the pressure. Limits are for the same even $N$ in every term.

Define $A_k(y,U;m)=\int(\Delta_v F)^2\,d\mu_{k,y}$ with the normalization of (1) in the square calculation, $F(t)=(1-t/U)_+^m$. Write $M_z=\sum_{k\ge1}z^k A_k$, given by (3) there for integral $1\le z\le m$ and $y\ge U$. It is increasing (weakly) in $y$ by the positive integral (1). Marking one coordinate $v$ replaces $1/k!$ by $1/(k-1)!$ because all $k$ choices occur. Since $v\ge\alpha>U_i$ the difference loses that coordinate. Hence
\[
 \liminf T_K\ \ge\ 1-3\log((1-b)/b)-D_K,
\quad
 D_K=\sum_{k>K}(k-1)A_k(1,U_0;m_0)
 +\sum_i\int_{\ell_i}^{r_i}\sum_{j\ge K}A_j(1-v,U_i;m_i)\,\frac{dv}v. \tag{1}
\]
This upper debit overcounts the first row by replacing $d_\alpha-1$ with $k-1$, and bounds the other rows at their actual marked scales. There is no factor $k$ left in the marked integral.

## 2. Short check for nine factors

Use $(k-1)/5^k\le K/5^{K+1}$ for $k>K$. In each integral use $z^{-j}\le z^{-K}$, the upper endpoint for $y=1-v$ and $\log(r_i/\ell_i)\le(r_i-\ell_i)/\ell_i$. The rational certificate with 170 bins gives base debit below .066825604, marked debit below .236032020, and balanced debit below .602012087. Their sum is below .904869711. With only 100 bins the certified margin was .089196068, insufficient for .09. No gamma series or Buchstab recursion is needed at depth nine.

## 3. The all-small case at depth eight

The constant power 3 permits the following sharper computation. For the tail starting at depth 30 in the base and residual-depth 30 after marking, use $M_2$ times $29/2^{30}$ or $1/2^{30}$ respectively. In the remaining sum let $h$ be the number of labels of size at most $U$. Normalize lengths by $U$, and set $Y=y/U$. The small-label coefficients $B_h(m,m)$ are (7) in [the square calculation](jordan-kernel.md) at $m=2,3$. The proof there holds verbatim at 3 as all its convergence bounds require only $m\ge2$. In particular they are nonnegative.

For $l\ge1$ large labels the contribution for any $h,l$ is at most
\[
 U^{-1}B_h(3,3)\sup_{Y-h\le R\le Y}L_l(R),\qquad
 L_1(R)=1_{R>1}/R,\quad L_l(R)=R^{-1}\int_0^{R-1}L_{l-1}(t)\,dt ,
\]
with zero below support. The factorials cancel as in (8) of the square calculation. Sum the allowed $l$ with their nonnegative weights **inside** the supremum. Use $Y$ between the two rescaled endpoints of its bin.

If **all** $h$ labels are small, this argument cannot be applied. The contribution vanishes for $hU<y$. Otherwise insert $\sum v_i/y=1$ in the density and integrate out one variable. In the remaining $h-1$ scaled variables $w$, let
$g(t)=\Delta_{w,t}P_3$, $P_m(s)=(1-s)_+^m$. We have $g(0)=0$ and $g'(t)=3\Delta_w P_2(t+\cdot)$, where the differences act on the shifted argument. For $0\le t\le1$,
\[
 |g(t)|^2\le2\left(\int_0^1 |g(u)|^2\,du/u\right)^{1/2}
              \left(\int_0^1 |g'(u)|^2\,du\right)^{1/2}.
\]
Use this at $t=Y-\sum w_i$ when it lies in $[0,1]$, then enlarge the remaining integration to the full cube. Cauchy with $(h-1)!^{-1}\prod dw_i/w_i$ gives
\[
 A_h^{\rm all\ small}(y,U;3)\le\frac2y\sqrt{h B_h(3,3) C_{h-1}},
\quad C_i=\frac{1}{i!}\int_{(0,1]^i}\int_0^1 |3\Delta_w P_2(u+\cdot)|^2\,du\,\prod dw_j/w_j .
\]
To compute $C_i$, scale the variables by $1-u$. Those at most $1-u$ give the small-label coefficients of $P_2$. Each larger variable drops from the difference and contributes $\log(1/(1-u))$ to its measure. Thus coefficientwise
\[
 \sum_i C_i z^i=9\sum_i B_i(2,2)z^i\int_0^1(1-u)^{4-z}du
             =\frac{9}{5-z}\sum_i B_i(2,2)z^i .
\]
This also handles $i=0$. There is exactly one $1/y$ in the all-small estimate, in place of $1/U$.

## 4. Reproduction and limits

Run the linked Python file without optimization. It uses rational arithmetic and outward integers only. The grid for $L_l$ has cells $[i/M,(i+1)/M]$, $M=240$. At scale $10^{46}$, use the ceiling of $M/i$ for $L_1$ on $i\ge M$. For $l>1$ the integrated cells run from 0 through $i-M$ inclusive, divided by $i$ since numerator and denominator both contribute $1/M$. At boundary 1 the right cell bounds the chosen value as well. Each grid range includes both extreme cells. Zeta tails use lower and upper integrals after 3000 and the logarithm uses the positive odd series with a geometric tail. Reported decimals enclose the **certificate values**, not the unknown arithmetic densities.

For eight factors the three components (at least one large, all small, depth at least 30) cost less than $(.037306378,.024909150,.000003308)$ and $(.167521983,.007551988,.000000364)$ for base and marked rows. The retained margin is above .160694745. At depth seven the identical upper-debit procedure leaves a negative margin near $-.41963$. This is a failure of this certificate only. A lower bound on the retained prime-weighted composite mass remains necessary even after reducing depth.
