# Two upper weights for incompatible residue classes

12 December 2026. Paper lemma for batch 35. I checked the four frozen input digests. The analytic sieve input is specified below. This note computes the local main terms. Applying these weights to actual progressions requires a separate discrepancy estimate.

## 1. Statement

Let $N=2x$ be a sufficiently large even integer, $L=\log x$, $z=x^{.003}$, $D=x^{.020}$, $R=x^{.084}$,
\[
 \mathcal U=\{p<z:p\ \text{prime},\ p\nmid N\},\qquad
 V(\mathcal B)=\prod_{p\in\mathcal B}\left(1-\frac1{p-1}\right),\qquad
 V_N=V(\mathcal U).
\]
In particular $2\notin\mathcal U$. Write $P(\mathcal B)$ for the product of the primes in a finite set and $P_R$ for the product of all primes below $R$.

There are real arrays depending only on $N,x$ with these properties.

* $\lambda_1=1$, $|\lambda_e|\le1$, supported on $e\mid P(\mathcal U)$, $e<D$. The sum $\sum_{e\mid m}\lambda_e$ is nonnegative and majorizes $1_{(m,P(\mathcal U))=1}$ pointwise. For **every** subset $\mathcal B\subseteq\mathcal U$ with this same array,
\[
 V(\mathcal B)\ \le\
 \sum_{e\mid P(\mathcal B)}\frac{\lambda_e}{\phi(e)}
 \ \le\ 1.00005\,V(\mathcal B).                                           \tag{1}
\]
* $\rho_1=1$, $|\rho_f|\le3^{\omega(f)}$, supported on $f\mid P_R$, $f<R^2=x^{.168}$. The sum $\sum_{f\mid k}\rho_f$ is a real square, equal to one if $P^-(k)\ge R$ and nonnegative everywhere.
* The joint main term satisfies
\[
 0\le\sum_{(e,f)=1}\frac{\lambda_e\rho_f}{ef}
       \ \le\ \frac{1.00005\, V_N}{.084\,L}.                              \tag{2}
\]

Both constants can be used uniformly for all sufficiently large $N$. The factors $1.00005$ in (1) and (2) are separate upper bounds. They need not be multiplied in (2).

## 2. A single Rosser upper weight for all deleted subfamilies

I used H. Iwaniec, [*A new form of the error term in the linear sieve*, Acta Arith. 37 (1980), 307–320](https://doi.org/10.4064/aa-37-1-307-320), [full scan pp. 308–309](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37127.pdf#page=2) for condition (1) and the differential equations, [printed p. 313](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37127.pdf#page=4) for the exact weights and Lemmas 2–3, especially formula (12). The local scan with facing pages has SHA-256 a6a962b15345953fe522160e0323df2bee9b29a93102c9fba2ad2c9b047d70e9. I read the printed formulas. Lemma 3 uses just condition (1) there.

Use the upper coefficients of printed p. 313. For $e=p_1\cdots p_j$ with $p_1>\cdots>p_j$ in $\mathcal U$, set $\lambda_e=(-1)^j$ if every odd index $i\le j$ satisfies
\[
                      p_1\cdots p_{i-1}p_i^3<D .                         \tag{3}
\]
Set the other coefficients to zero, with the empty product admitted. If the last index is even, apply the test at the preceding odd index and use $p_j<p_{j-1}$. Thus the support lies strictly below $D$. Restriction to $e\mid P(\mathcal B)$ gives exactly the same construction on $\mathcal B$.

For clarity, expand the full inclusion-exclusion on the primes from $\mathcal B$ dividing $m$. Group omitted terms according to their first failed odd prefix $p_1,\dots,p_i$. The sign of the prefix is negative. The remaining sum is the indicator that no prime in $\mathcal B$ below $p_i$ divides $m$, so each omitted group has nonpositive sum. This proves pointwise majorization on every subfamily, including equality when no prime is present. Applying this to independent Bernoulli marks of probabilities $1/(p-1)$ on $\mathcal B$ gives the lower inequality in (1).

For the upper bound take $\omega(p)/p=1/(p-1)$ in Iwaniec's notation on $\mathcal B$. Uniformly for $2\le w<t$, the inverse product over $\mathcal B\cap[w,t)$ is at most
\[
 \prod_{w\le p<t}(1-1/p)^{-1}
 \prod_{\substack{w\le p<t\\p>2}}
      \left(1+\frac1{p(p-2)}\right)
 \ \le\ \frac{\log t}{\log w}\left(1+\frac{K}{\log w}\right).
\]
This follows from Mertens' product estimate and convergence with tail $O(1/w)$ for the extra factors, increasing $K$ on bounded ranges of $w$. The same $K$ applies to arbitrary deletions, even when they vary with $N$. Lemma 3, formula (12), now gives
\[
 \sum_{e\mid P(\mathcal B)}\frac{\lambda_e}{\phi(e)}
 \le V(\mathcal B)
       \big(F(20/3)+O_K((\log D)^{-1/3})\big),                           \tag{4}
\]
since $z\le D$ and $s=\log D/\log z=20/3$. This is a bound on the explicit coefficients, so no new choice of the weight is made after conditioning.

## 3. Short integer certificate for the linear sieve constant

The functions of printed pp. 308–309 satisfy $f(s)\le1\le F(s)$, $sF(s)=2e^\gamma$ up to 3 and $sf(s)=0$ up to 2. After these thresholds the derivatives of $sF(s)$ and $sf(s)$ respectively equal $f(s-1)$ and $F(s-1)$. Therefore
\[
 D_0(t)=\frac{(t+1)(F(t+1)-f(t+1))}{2e^\gamma}
\]
equals 1 for $0\le t\le1$ and satisfies $tD_0'(t)=-D_0(t-1)$ for $t>1$, also for $1<t<2$ since $f(t)=0$ there. This function is nonnegative, nonincreasing and convex on $[1,\infty)$, as $D_0(t-1)/t$ is nonincreasing. Integrating the derivative of $tD_0(t)$ gives
\[
               tD_0(t)=\int_{t-1}^t D_0(v)\,dv\qquad(t\ge1).
\]
For $1\le t\le2$ use $D_0(t)=1-\log t$ and $\log t\ge 2(t-1)/(t+1)$. At the nodes $m/3$, define upper bounds $D_0(m/3)\le b_m/10^7$ by
\[
 (b_3,b_4,b_5)=(10000000,7142858,5000000),\qquad
 b_m=\left\lceil\frac{b_{m-3}+2b_{m-2}+2b_{m-1}}{2m-1}\right\rceil
       \quad (6\le m\le17).
\]
This follows by using the three trapezoids of width $1/3$ on the preceding unit interval, which is entirely in $[1,\infty)$ for $m\ge6$. The successive integers from 6 through 17 are
\[
 3116884,\ 1798202,\ 988679,\ 511215,\ 252526,\ 119818,\
 54605,\ 24055,\ 10265,\ 4250,\ 1713,\ 673.
\]
Also $e^\gamma<2$ because $\gamma<H_6-\log6<\log2$. For the last inequality use $\log12=\log(3/2)+3\log2>2/5+3(2/3+2/81)>49/20$ by the odd-power series for the logarithm. Consequently
\[
 F(20/3)-1\le F(20/3)-f(20/3)
  <\frac{4}{20/3}\frac{673}{10^7}=.00004038.                            \tag{5}
\]
This leaves fixed room for the error in (4) and proves (1).

## 4. Exact conditional probability for the joint main term

For $p<R$ choose independent pairs of binary marks $(A_p,B_p)$ across primes. Within each pair $B_p=1$ has probability $1/p$. For $p\in\mathcal U$ also let $A_p=1$ have probability $1/p$, disjoint from $B_p=1$. Set $A_p=0$ identically outside $\mathcal U$. Write $A_e=\prod_{p\mid e}A_p$ and $B_f=\prod_{p\mid f}B_p$ for supported squarefree $e,f$.

Define $M(A)=\sum_e\lambda_e A_e$. For any real square $Q(B)=\sum_f\rho_f B_f$ supported as in §1, independence and incompatibility give the identity
\[
        \mathbb E[M(A)Q(B)]=\sum_{(e,f)=1}\frac{\lambda_e\rho_f}{ef}.
\]
Both polynomials are nonnegative. Given all $B_p$, the $A_p$ remain independent, with probability $1/(p-1)$ precisely on $\mathcal B=\{p\in\mathcal U:B_p=0\}$ and zero elsewhere. Therefore (4) gives
\[
 \mathbb E[M(A)\mid B]
 \le (F(20/3)+o(1))V_N
       \prod_{p\in\mathcal U}\left(\frac{p-1}{p-2}\right)^{B_p}.
\]
Multiply by the nonnegative $Q(B)$ and average. The normalizing constant of this last product is
\[
 C_{\mathcal U}=\prod_{p\in\mathcal U}
    \left(1-\frac1p+\frac1p\frac{p-1}{p-2}\right)
    =\prod_{p\in\mathcal U}\frac{(p-1)^2}{p(p-2)} .
\]
It lies between 1 and an absolute constant. In the resulting probability measure the $B_p$ are still independent, now with success probabilities
\[
 h(p)=
 \begin{cases}
  1/(p-1)&p\in\mathcal U,\\
  1/p& p\notin\mathcal U .
 \end{cases}
\]
In particular $h(2)=1/2$. With the new expectation denoted by $\mathbb E_h$, the original sum is at most
\[
        (F(20/3)+o(1))V_N C_{\mathcal U}\,\mathbb E_h Q(B).                \tag{6}
\]

## 5. The Selberg square

Extend $h$ to squarefree numbers multiplicatively. Put $g(p)=h(p)/(1-h(p))$, extend multiplicatively on squarefree numbers and set $g=0$ elsewhere. Define
\[
 G=\sum_{r<R}g(r),\qquad
 y_r=\mu(r)g(r)/G \quad (r<R,\ r\ \text{squarefree}).
\]
Use only squarefree indices $d<R$ for the coefficients
\[
 a_d=\frac1{h(d)}\sum_{\substack{r<R\\d\mid r\\r\ \text{squarefree}}}
                    \mu(r/d)y_r
     =\frac{\mu(d)}G\prod_{p\mid d}(1+g(p))
                   \sum_{\substack{b<R/d\\(b,d)=1}}g(b).
\]
Then $a_1=1$ and $|a_d|\le1$. Indeed the numerator of the absolute value is the sum of $g(bc)$ over $c\mid d$, $b<R/d$, $(b,d)=1$. These products are distinct since $c=(bc,d)$, and all lie below $R$. Set
\[
 Q(B)=\left(\sum_d a_d B_d\right)^2,\qquad
                 \rho_f=\sum_{[d,d']=f}a_da_{d'} .
\]
Each prime of $f$ has three possible placements. This verifies the support, coefficient and pointwise claims of §1. Inversion on multiples gives $\sum_{r\mid d}a_d h(d)=y_r$ where the sum is over the supported $d$ for fixed $r$. Using $1/h(m)=\sum_{r\mid m}1/g(r)$ for squarefree $m$ yields
\[
 \mathbb E_h Q(B)
 =\sum_{d,d'}a_da_{d'}h([d,d'])
 =\sum_{\substack{r<R\\r\ \text{squarefree}}}\frac{y_r^2}{g(r)}
 =\frac1G .                                                              \tag{7}
\]
This is the minimum under the stated support and $a_1=1$, by Cauchy applied to $1=\sum_r\mu(r)y_r$. Only the displayed value is needed.

## 6. Uniform cancellation of the normalizing constant

Extend $g$ above $R$ using the same rule, so $g(p)=1/(p-2)$ on $\mathcal U$ and $1/(p-1)$ elsewhere. Factor $g=k*(n\mapsto 1/n)$ by taking $k$ multiplicative with
\[
 k(p)=g(p)-1/p,\qquad k(p^2)=-g(p)/p,\qquad k(p^j)=0\quad(j>2).
\]
Both nontrivial local coefficients are $O(p^{-2})$ uniformly, including 2. Hence $\sum_d |k(d)| d^{1/4}\ll1$ by the Euler product. In particular
\[
 \sum_d k(d)=\prod_p(1-1/p)(1+g(p))=C_{\mathcal U}.
\]
The factor is exactly one at every prime outside $\mathcal U$. Harmonic summation gives
\[
 \begin{aligned}
 G&=\sum_{d<R}k(d)\sum_{n<R/d}\frac1n\\
  &=\log R\sum_d k(d)+O(1)
   =C_{\mathcal U}\log R+O(1).
 \end{aligned}
\]
Indeed $\sum_d |k(d)|(1+\log d)\ll1$ and $\log R\sum_{d\ge R}|k(d)|\ll1$, all uniformly in the varying prime set. Substituting into (6) and (7) gives
\[
 \sum_{(e,f)=1}\frac{\lambda_e\rho_f}{ef}
 \le \big(F(20/3)+o(1)\big)\frac{V_N}{\log R},
\]
which proves (2) by (5). This calculation never takes absolute values across the signed expansion of the two weights.

For the intended application $m=(N-v)/q$ with $q=rst$ from [the five-shape test](five-odd.md), every prime of $q$ exceeds $R$. The factors $e$ thus test divisibility of $m$ on the given progression. If the second weight is applied to $k=v/d$, it suffices here that the separately selected $d$ have no prime factor below $R$. Since $e$ is coprime to $N$, simultaneous divisibility $e\mid N-v$ and $f\mid v/d$ forces $(e,f)=1$. Actual row counts and the error in replacing them by their CRT main terms are separate steps.
