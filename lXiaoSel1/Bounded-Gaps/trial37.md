# 37 shifts of diameter 168: a positive model certificate and a remaining signed discrepancy

**Conditional, not a gap theorem.** Fix the first 37-tuple in [README.zh.md](README.zh.md). This is a separate construction, not an extension of the hypotheses of Song–Yue. Besides elementary asymptotics, the unconditional pruning below uses [DHJ Polymath, Theorems 2.3 and 2.5](https://arxiv.org/pdf/1407.4897#page=6). No preprint bound on $H_1$ is an input. We prove that a particular **one-sided signed** estimate (9) on the actual primes would imply $H_1\le168$. We do not establish (9).

## 1. The finite positive trial

Put $k=37,\ R=.29,\ T=.2499,\ Y=.13,\ N=16384,\ h=R/N$, and
\[
 C=\lfloor 2Y/h\rfloor=14689,\quad n_0=N-k+1=16348,\quad
 m_0=\lfloor T/h\rfloor-(k-1)+1=14083.
\]
Use half-open cells $[jh,(j+1)h)$ for $0\le j<C$. For each coordinate the reference measure is $d\nu(t)=(1-\log^+(t/Y))dt$ on $[0,2Y]$, with $\log^+0=0$; write $b_j$ for its cell mass. Put $D=10^9$. The script trial37.py defines nonnegative integers $M_j,G_j$ with
\[
 0<\eta_j=hM_j/D\le b_j,\qquad
 g_j=G_j/D=D^{-1}\left\lfloor D\left(\tfrac1{50}+\tfrac{49/50}{1+175(j+1/2)/N}\right)\right\rfloor.
\]
Specifically $M_j/D$ is the right-endpoint density rounded down, using the directed upper logarithm in §2. Define $g_j^*=g_j\sqrt{\eta_j/b_j}$. Let $F_s$ be the nonnegative integer vector in radial37.txt below $n_0$, extended by zero. In cell notation $s=\sum_{i=1}^{k} j_i,\ r=\sum_{\ell\ne i} j_\ell$, set
\[
 U=F_s\prod_{i=1}^k g^*_{j_i},\qquad
 V_i=\mathbf1_{r<m_0}\left(\prod_{\ell\ne i}g^*_{j_\ell}\right)
             \sum_{j<C}\eta_j g_j F_{r+j}.                                      \tag{1}
\]
Each function vanishes outside its coordinate cells. The total sizes are at most $R$ and $T$, respectively, **including** the complete last cells. If $E_i$ integrates the $i$th coordinate under $\nu$, then $E_iU\ge V_i$ since $b_jg^*_j=g_j\sqrt{b_j\eta_j}\ge g_j\eta_j$. In particular, writing $I=\int U^2\,d\nu^k>0$,
\[
 \frac1I\sum_i\int(2(E_i U)V_i-V_i^2)\,d\nu^{k-1}
 \ \ge\ \frac{k\int V_1^2\,d\nu^{k-1}}{I}
 \ >\ 1.000579398741 .                                                          \tag{2}
\]
This thinning is important: lowering the measure in both numerator and denominator naively need not give a lower bound.

## 2. Exact replay of the last comparison

Define integer arrays $A_j=M_jG_j^2$, $B_j=M_jG_j$, $Z=\sum A_j$, $P=(\sum A_j z^j)/Z$, $C_r=\sum_{j<C}B_j F_{r+j}$. The middle expression in (2) is exactly
\[
 \frac{kh}{ZD}\,
  \frac{\sum_{0\le r<m_0} [z^r]P^{36}\, C_r^2}
       {\sum_{0\le s<n_0}[z^s]P^{37}\,F_s^2}.                                 \tag{3}
\]
This follows from $b_j(g_j^*)^2=hA_j/D^3$ and $\sum\eta_jg_jF_{r+j}=h C_r/D^2$. All terms are nonnegative. The denominator is positive since the stored vector is nonzero at an attainable sum (positive $A_j$ for every $0\le j<C$).

For $1\le a/b\le2$ set $u=(a-b)/(a+b)\in[0,1/3]$. At scale $10^{16}$ the script floors $u$ and then each multiplication by the **exact** $u^2$, for $24$ terms of $2\sum_{j\ge0}u^{2j+1}/(2j+1)$. Each power differs by at most $9/8$ integer units, each floored summand by at most $1+2\cdot9/8$, and the omitted tail by less than one unit since $2\cdot10^{16}3^{-49}/(49(1-1/9))<1$. Adding 128 units rounds upwards safely.

For (3) the coefficients of $P$ are bounded on both sides in units of $10^{-31}$ by integer division. Repeated exact truncated convolution, flooring the lower array and ceiling the upper array after each product, propagates the interval by monotonicity. To multiply arrays $a,b$ without carry, each digit of the packed integer uses at least
$\operatorname{bits}(\max a)+\operatorname{bits}(\max b)+\operatorname{bits}(\min(|a|,|b|))$
bits, rounded up to bytes; only the needed low digits are kept. The correlation $C_r$ is a reversed convolution. Using lower coefficients of $P^{36}$ and upper coefficients of $P^{37}$ gives the certified floor after multiplication by $10^{12}$ of **1000579398741** (the exact lower bound exceeds this floor divided by $10^{12}$). The optimization used floating FFTs, not the sign check. Recheck via Python in ordinary assertion mode:

~~~text
py -3 -B trial37.py
radial37.txt SHA256 ed1b64fdde9c0b47de33cde8d0f1aa902c4021636e9541f92d5c3a0903bfec20
trial37.py   SHA256 1db1422a7edae5333d65068acebe230b54b0c671aa83e6cabf5d75919b1b15f6
~~~

## 3. Physical weights and the two main terms

Take $w>176$ fixed, $W=\prod_{p\le w}p$ and $b\bmod W$ with $(b+h_i,W)=1$ for all shifts $h_i$, available by admissibility. Take the limit $X\to\infty$ first, $w\to\infty$ second. Set
\[
 L=\log X,\quad K=L\varphi(W)/W,\quad M=(X/W)K^{37}.
\]
In each root label $\mathbf d$ take squarefree, pairwise coprime integers with prime factors in $(w,X^Y]$, and use coordinates $t_j=\log d_j/L$. For the retained labels omit $i$. Write
\[
 \psi_{p,j}(n)=\frac{1-p\mathbf1_{p\mid n+h_j}}{p-1},\quad
 \psi_{\mathbf d}(n)=\prod_{j,p\mid d_j}\psi_{p,j}(n),\quad
 A(n)=\sum_{\mathbf d}U(\mathbf t)\psi_{\mathbf d}(n),\quad
 B_i(n)=\sum_{\mathbf e}V_i(\mathbf t_{-i})\psi_{\mathbf e}(n).                     \tag{4}
\]
Each sum is finite. On $X<n\le2X$, $n\equiv b\bmod W$, use $A^2\ge2KAB_i-K^2B_i^2$ for each detected prime. Let $\mathbb E$ use independent uniform $n\bmod p$ and $\mathbb E_i$ use independent uniform $n\bmod p$ excluding $-h_i$ at each $p\in(w,X^Y]$. These are models for expectations of the products, not independence assumptions on the primes.

We have
\[
 \begin{aligned}
 K^{-37}\mathbb E A^2 &= I+O(1/w)+o_w(1),\\
 K^{-37}\mathbb E_i AB_i &= \int(E_i U)V_i\,d\nu^{36} +O(1/w)+o_w(1),\\
 K^{-36}\mathbb E_i B_i^2 &= \int V_i^2\,d\nu^{36} +O(1/w)+o_w(1).
 \end{aligned}                                                                  \tag{5}
\]
Here $o_w(1)$ denotes $X\to\infty$ at fixed $w$; constants may depend on the fixed trial. To check (5), ordinarily a single factor has mean zero, an identical product has mean $1/(p-1)$, and a distinct product has mean $-1/(p-1)^2$. Under $\mathbb E_i$, $\psi_{p,i}=1/(p-1)$; for $j\ne i$ the mean is $-1/(p-1)^2$, identical product mean $1/(p-1)+(p-2)/(p-1)^3$, and for distinct $j,\ell\ne i$ product mean $-(p+1)/(p-1)^3$. Thus in the ordinary square only matching labels are first order in $1/p$; in the mixed expectation these are matching retained labels plus an unpaired erased label on $i$. Dropping the higher order corrections and then removing coprimality between these main labels gives a total error bounded by a fixed multiple of
\[
 \left(\sum_{p>w}p^{-2}\right)
 \prod_{w<p\le X^Y}\left(1+\frac{a}{p-1}+O_k(p^{-2})\right)\ll K^a/w,
\]
with $a=37,37,36$ respectively, by Mertens. This uses boundedness of the whole fixed profile and does not require product factorization of that profile.

The one-axis law is $K^{-1}\sum\mu^2(d)/\varphi(d)$ with $p\mid d\Rightarrow w<p\le X^Y$. Without the upper prime restriction the partial sum to $X^t$ is $Kt+O_w(1)$ for $0\le t\le2Y$: peel off $\zeta(1+s)$, leaving an absolutely summable convolution with finite log moment and value $\varphi(W)/W$ at $s=0$. At most one prime exceeds $X^Y$. Subtracting it by Mertens removes the limiting mass $\int_Y^t(t-u)\,du/u$ for $t>Y$, zero otherwise (its remaining factor is $<X^Y$). Differentiating gives exactly $\nu$. Apply the resulting law on the finitely many fixed cells.

## 4. Actual CRT coefficients

In $A^2$ or in $AB_i,B_i^2$ expand the local factors of (4) into constants and divisibility indicators. In a prime pairing replace $\psi_{p,i}$ by $1/(p-1)$ before expansion; this is exact on the detected primes and in $\mathbb E_i$. Two different divisibilities at a single $p$ are incompatible because $p>w$; repeated indicators are idempotent. Each remaining term has a squarefree modulus $q$ with one selected colour $j$ per $p\mid q$, all $p\in(w,X^Y]$. In an $i$-prime pairing the corresponding residue for $t=n+h_i$ is
\[
 a\equiv b+h_i\bmod W,\qquad a\equiv h_i-h_j\bmod p\quad(p\mid q,\ j\ne i).         \tag{6}
\]
It is primitive. Let $c_{i;q,a}$ be the **signed** coefficient obtained by summing all such terms in $AB_i$ only, before multiplication by $2K$. This is an explicit finite definition from the archived vector. Write $c'_{i;q,a}$ for $B_i^2$ and similarly use ordinary $n$ residues in $A^2$.

For all three sums $\sum_a |c_{q,a}|\ll L^{C_0} C_0^{\omega(q)}$ with a fixed $C_0$: dropping supports after bounding the profile, at an unselected prime sum all constant pieces in absolute value, costing $1+O_k(1/p)$; at a selected prime all possibilities cost $O_k(1)$. Multiply over primes and use Mertens. Total support is $q\le X^{.58},X^{.5399},X^{.4998}$ respectively. Thus ordinary CRT rounding costs $O(X^{.58+o(1)})$ and
$\sum A^2=(X/W)\mathbb E A^2+o_w(M)$. The same argument does **not** control the prime discrepancy.

## 5. A reduced unpaid set

Define, for $Q=Wq$ and a primitive residue $a$,
\[
 \Delta(Q,a)=\sum_{\substack{X<t\le2X\\t\equiv a\bmod Q}}\Lambda(t)
 -\frac{1}{\varphi(Q)}\sum_{\substack{X<t\le2X\\(t,Q)=1}}\Lambda(t).
\]
Use the minorant $\mathbf1_{\mathbb P}(t)\log t/\log(2X+176)$ for prime counts. Replacing the shifted interval by this dyadic interval costs $O(L)$ per selected residue; replacing prime weights by $\Lambda$ costs $O(L(2^{\omega(Q)}(1+\sqrt X/Q)+X^{1/3}L))$ per residue. Indeed square roots of a primitive class are at most $2^{\omega(Q)}$ by squarefreeness; count all higher powers trivially. The coefficient bound makes the total $O_w(X^{.5399+1/3+o(1)}+X^{1/2+o(1)})$, before harmless log powers. Removing $(t,Q)>1$ from the main total costs only $O(\omega(Q)L)$ per $Q$ before division by $\varphi(Q)$. The remaining total $\sum\Lambda(t)\sim X$ is common to all terms, so no PNT error is multiplied by uncontrolled absolute sums. Thus the expected main contribution of a prime pairing with weight $D_i=AB_i$ or $B_i^2$ equals
\[
 \frac{\sum_{X<t\le2X}\Lambda(t)}{\varphi(W)\log(2X+176)}\,\mathbb E_i D_i
 = (1+o(1))\,\frac{X}{WK}\mathbb E_i D_i,
\]
and its error is the corresponding weighted sum of $\Delta/\log(2X+176)$ up to negligible terms.

For definiteness discard all $q\le X^{.4999}$ by Bombieri–Vinogradov with any fixed level slightly below $1/2$ and above $.4999$, absorbing $W$. This clears **all** of $B_i^2$. Further, discard the subfamily
\[
 q\le X^{.516},\qquad P^+(q)\le X^{.0118}.                                       \tag{7}
\]
Indeed Polymath's Theorem 2.5 applies with $\varpi=.00802,\delta=.0118$ since $600\varpi+180\delta=6.936<7$ and $W$ is fixed. The coherent-residue quantifier matters: for each $p>w$ in range choose independently and uniformly one of the 36 colours in (6), use the fixed class on $W$, and arbitrary primitive classes on unused primes. For any one $q$ the sum over its permissible classes of $|\Delta|$ is $36^{\omega(q)}$ times that expectation. The estimate for each global assignment is uniform. Absorb $L^{C_0}(36 C_0)^{\omega(q)}$ by Cauchy–Schwarz against $|\Delta|$, using arbitrary log savings in the first moment and $|\Delta|\ll L^2 X/Q$ plus $\sum_{q\le x} D_0^{\omega(q)}/q\ll_{D_0}(\log x)^{D_0}$ for fixed $D_0$ in the other. This works also for the BV step. No arbitrary residue depending on $q$ was passed to MPZ.

Let $\mathcal B$ contain the actual mixed moduli
\[
 X^{.4999}<q\le X^{.5399},\quad p\mid q\Rightarrow w<p\le X^{.13},
 \qquad q\text{ squarefree},\qquad q\text{ not in (7)}.                           \tag{8}
\]
It suffices, for a choice of wheel residue for each $w$, to prove
\[
 \boxed{\displaystyle
 \liminf_{w\to\infty}\limsup_{X\to\infty}
 \frac{K}{M I\log(2X+176)}
 \sum_{i=1}^{37}\sum_{q\in\mathcal B}\sum_a c_{i;q,a}\Delta(Wq,a)
  >-0.0002896993705.}                                                           \tag{9}
\]
In fact the minorized prime numerator divided by $MI$ is at least (2) plus twice the displayed normalized signed sum and $O(1/w)+o_w(1)$. The ordinary denominator in those units is $1+O(1/w)+o_w(1)$. First take sufficiently large fixed $w$ and then arbitrarily large good $X$; the strict surplus forces a translate with two primes, hence a consecutive prime gap at most 168 arbitrarily far out. A fixed BV cutoff $.4999$ may be raised to any fixed $\theta\in(.4999,.5)$; the endpoint $.5$ is not used.

**Open.** Condition (9) is a single signed, trial-dependent functional of genuine progression errors, not a table entry or an all-residue estimate. Even asserting MPZ over the whole rectangle up to $.5399$ at width $.13$ would require estimates far beyond the specific theorem used above. Neither a positive model margin nor the existence of a diameter-168 tuple settles (9).
