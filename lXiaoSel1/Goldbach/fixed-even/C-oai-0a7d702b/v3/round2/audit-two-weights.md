# Independent check of a common upper weight and the joint residue sieve

12 December 2026. dioph, first assignment of audit 67. All four input hashes matched. The [reviewed paper](two-weights.md) has SHA-256 CED16AC32FE8303AC0FF87DC3128DBACA7536692CC93B881EB800412DFD0E8EC. I read the printed pages of the pinned Iwaniec scan, SHA-256 A6A962B15345953FE522160E0323DF2BEE9B29A93102C9FBA2AD2C9B047D70E9. The public scan did not load in the web reader. The page references below refer to the local original. No Lean execution.

**Verdict.** Both principal estimates (1) and (2) hold uniformly, for the same arrays with the stated supports and coefficient bounds. There is no second factor $1.00005$ in (2). Sections 2 and 5 below give a direct monotonicity proof and a stronger comparison with the very first main term. This is an estimate on sieve main terms. Turning it into an estimate on actual shifted progressions uses a separate discrepancy theorem and a separate cover. No effective first target is obtained.

## 1. Which theorem applies

Use $N=2x$, $z=x^{.003}$, $D=x^{.020}$, $R=x^{.084}$ and $\mathcal U=\{p<z:p\nmid N\}$ on even targets, with prime indices throughout. Thus $2\notin\mathcal U$. Put $u_p=1/(p-1)$ on $\mathcal U$ and $V(\mathcal B)=\prod_{p\in\mathcal B}(1-u_p)$ for any subset. For ordered squarefree divisors in decreasing prime order let $\lambda_e=\mu(e)$ when every odd prefix of length $i$ passes
\[
                     p_1\cdots p_{i-1}p_i^3<D
\]
and zero otherwise. Keep only divisors of $P(\mathcal U)$. The test for the last odd index implies $e<D$ whether the total length is odd or even. The empty prefix gives $\lambda_1=1$.

I checked [Iwaniec, *A new form of the error term in the linear sieve*](https://doi.org/10.4064/aa-37-1-307-320), printed pp. 307–309 and 313 (scan sheets 1, 2 and 4). The prime cutoff in $P(z)$ is strict. The upper coefficients $\mu_d^+$ defined at the top of p. 313 have precisely the odd-prefix tests with a strict cube bound. Lemma 3, display (12), estimates the sum $M^+(D,\mathcal P,z)$ **of those coefficients**, subject to condition (1) and $z\le D$. This supports the fixed-weight assertion directly. Neither the bilinear remainders of Theorem 1 nor a choice of weights made after observing each conditional set is needed. I take this classical lemma as input.

For the multiplicative density set $\omega(p)/p=u_p$. This is below one even at 3. Condition (1) of p. 308 with dimension one holds since on $2\le w<t$ the inverse product is bounded by
\[
 \prod_{w\le p<t}(1-1/p)^{-1}
 \prod_{\substack{w\le p<t\\p>2}}\left(1+\frac1{p(p-2)}\right)
 \le \frac{\log t}{\log w}\left(1+\frac K{\log w}\right).
\]
Mertens with relative error $O(1/\log w)$ and the convergent tail $O(1/w)$ suffice, enlarging the absolute $K$ at bounded $w$. Omitting primes can only lower this product. Prime-power condition (2) is not invoked by Lemma 3. One can set the densities to zero above the first prime power if an extension is desired. As $\log D/\log z=20/3$, (12) gives
\[
 Z(\mathcal U):=\sum_{e\mid P(\mathcal U)}\lambda_e/\varphi(e)
 \le V_N\big(F(20/3)+O_K((\log D)^{-1/3})\big).
\]
Here $V_N=V(\mathcal U)$. There is an absolute uniform constant for this family. No factor in the error grows with the number of excluded prime divisors of $N$.

## 2. The same coefficients on every subset

For any $\mathcal B\subseteq\mathcal U$, define $Z(\mathcal B)$ using the same $\lambda_e$ and $e\mid P(\mathcal B)$. The ordering condition on a selected list is unchanged. In the full inclusion-exclusion group the omitted lists by the first failed odd prefix $P=(p_1,\dots,p_i)$ and put $p_*=p_i$. Every subset of smaller primes may follow it. For actual available primes dividing an integer, that group has sign minus times the indicator that no available smaller prime divides the integer. This proves the pointwise majorization and nonnegativity, including equality one for a sifted integer.

Replacing the available marks by independent Bernoulli variables of means $u_p$ gives the identity
\[
 \frac{Z(\mathcal B)}{V(\mathcal B)}
 =1+\sum_{\substack{P\ \mathrm{first\ failed}\\ P\subseteq\mathcal B}}
       \left(\prod_{p\in P}u_p\right)
       \prod_{\substack{p\in\mathcal B\\p\ge p_*}}(1-u_p)^{-1}.             \tag{A}
\]
Indeed the sum over permitted suffixes before taking the ratio is exactly $\prod_{p\in\mathcal B,\ p<p_*}(1-u_p)$. Enlarging $\mathcal B$ leaves each earlier failed prefix available and can only increase its displayed contribution. Thus
\[
       1\le Z(\mathcal B)/V(\mathcal B)\le Z(\mathcal U)/V_N
\]
even for $\mathcal B$ empty or selected after seeing other marks. This supplies a second route to simultaneous uniformity from the bound for the full set alone.

## 3. The numerical margin at $20/3$

The inequalities $0\le f\le1\le F$ and the defining differential equations on pp. 308–309 give
\[
 d(t)=\frac{(t+1)(F(t+1)-f(t+1))}{2e^\gamma}=1\quad(0\le t\le1),
 \qquad td'(t)=-d(t-1)\quad(t>1).
\]
For $1<t\le2$ the upper numerator is still constant and $f(t)=0$, so the derivative formula extends to this first interval. Positivity gives monotonic decrease. The right side $-d(t-1)/t$ is nondecreasing, yielding convexity on $[1,\infty)$. Differentiation and the value at 1 prove $td(t)=\int_{t-1}^t d(v)\,dv$ there.

For $1\le t\le2$, $d(t)=1-\log t\le1-2(t-1)/(t+1)$. This gives the initial upper integers $10000000,7142858,5000000$ at $t=1,4/3,5/3$ in units $10^{-7}$. With $t=m/3$ for $m\ge6$ the three trapezoids lie wholly in the convex range. Their upper bound gives
\[
 (2m-1)d(m/3)\le d((m-3)/3)+2d((m-2)/3)+2d((m-1)/3).
\]
I independently iterated this inequality rounding upwards at every step. For $m=6,\ldots,17$ the integers are
\[
 3116884,\ 1798202,\ 988679,\ 511215,\ 252526,\ 119818,\
 54605,\ 24055,\ 10265,\ 4250,\ 1713,\ 673.
\]
Finally $H_6=49/20<334/135<\log12$ by the positive odd series for $\log(3/2)+3\log2$, so $\gamma<H_6-\log6<\log 2$. Thus
\[
 F(20/3)-1\le F(20/3)-f(20/3)
            <\frac{4\cdot673}{(20/3)10^7}=.00004038.
\]
The gap $.00000962$ to $.00005$ is fixed. Taking $x$ sufficiently large absorbs the lemma's error for every allowed target. This proves (1).

## 4. Joint law and Selberg minimization

For primes $p<R$, marks $B_p$ have law $\Pr(B_p=1)=1/p$. For $p\in\mathcal U$ use an incompatible mark $A_p$ of probability $1/p$, so the probabilities of $(A_p,B_p)=(1,0),(0,1),(0,0)$ are $1/p,1/p,1-2/p$. Elsewhere $A_p=0$. Use independent pairs across primes. For supported squarefree indices use products $A_e,B_f$ of the corresponding marks. The expectation of $A_e B_f$ is $1/(ef)$ for $(e,f)=1$ and zero otherwise. If $Q(B)=\sum_f\rho_f B_f$ is a nonnegative square, the desired joint sum $\Phi_N$ is exactly $\mathbb E[(\sum_e\lambda_e A_e)Q(B)]$.

Condition on all the $B_p$. The available primes are $\mathcal B=\{p\in\mathcal U:B_p=0\}$. Their conditional probabilities are $1/(p-1)$ and the conditional law is independent across these primes. Thus the first weight has conditional expectation $Z(\mathcal B)$. By (A) it lies between $V(\mathcal B)$ and $Z(\mathcal U)V(\mathcal B)/V_N$. As
\[
 V(\mathcal B)=V_N\prod_{p\in\mathcal U}
                     \left(\frac{p-1}{p-2}\right)^{B_p},
\]
the change of probability has total mass $C=\prod_{p\in\mathcal U}(p-1)^2/(p(p-2))$ and gives new independent success probabilities $h(p)=1/(p-1)$ on $\mathcal U$, $1/p$ elsewhere. At 2 and also at 3 if eligible, $h=1/2$. Consequently
\[
       V_N C\,\mathbb E_h Q\le\Phi_N\le Z(\mathcal U) C\,\mathbb E_h Q.       \tag{B}
\]
This step uses positivity of the square before averaging, with the signed coefficients retained.

Let $g(p)=h(p)/(1-h(p))$, extend multiplicatively on squarefree numbers and put $g=0$ otherwise. Write $G=\sum_{r<R}g(r)$. For coefficients $a_d$ on squarefree $d<R$, let $Y_r=\sum_{r\mid d}a_d h(d)$ for each fixed squarefree $r<R$. Expanding $1/h((d,d'))=\sum_{r\mid(d,d')}1/g(r)$ yields
\[
 \mathbb E_h\left(\sum_d a_d B_d\right)^2=\sum_r Y_r^2/g(r),
 \qquad a_1=\sum_r\mu(r)Y_r .
\]
Cauchy shows the minimum for $a_1=1$ is $1/G$, attained at $Y_r=\mu(r)g(r)/G$. Inversion gives
\[
 a_d=\frac{\mu(d)}G\prod_{p\mid d}(1+g(p))
                        \sum_{b<R/d,\ (b,d)=1}g(b).
\]
The numerator in absolute value counts distinct products $bc<R$, $c\mid d$, with weights $g(bc)$, since $(bc,d)=c$. Therefore $|a_d|\le1$. Taking $\rho_f=\sum_{[d,d']=f}a_da_{d'}$ gives squarefree support on $f<R^2$ with primes below $R$, $\rho_1=1$ and $|\rho_f|\le3^{\omega(f)}$ by the three placements of each prime. The square equals one when $k$ has no prime below $R$ and is nonnegative for every $k$. These coefficients depend only on the given $N,x$.

## 5. A uniform stronger normalization

Extend $h(p)=1/p$ above $R$ and let $g=k*(n\mapsto 1/n)$. The local coefficients are $k(p)=g(p)-1/p$, $k(p^2)=-g(p)/p$, zero above degree two. Both are $O(p^{-2})$ with absolute constants. Therefore
\[
 \sum_d|k(d)|d^{1/4}\ll1,\qquad \sum_d k(d)=\prod_p(1-1/p)(1+g(p))=C .
\]
The Euler factor is one outside $\mathcal U$ and $(p-1)^2/(p(p-2))$ inside. Hence $1\le C\ll1$ uniformly. This proves the normalization in the draft. More precisely, the harmonic sum at strict cutoff $R/d$ gives
\[
 G=C(\log R+\gamma)-\sum_d k(d)\log d+O(R^{-1/4}).
\]
For $d<R$, the error $O(d/R)$ is bounded by $O((d/R)^{1/4})$. On extending the main term the tail for $d\ge R$ is bounded by the same moment, since $1+\log(d/R)\ll (d/R)^{1/4}$. Absolute convergence permits evaluation of the logarithmic moment prime by prime. The local contribution after division by $C$ is
\[
   \log p\,\frac{k(p)+2k(p^2)}{1+k(p)+k(p^2)}
  =\begin{cases}
      0 & p\in\mathcal U,\\
      -\log p/(p(p-1))&p\notin\mathcal U .
    \end{cases}
\]
In particular
\[
 G/C=\log R+\gamma+\sum_{p\notin\mathcal U}\frac{\log p}{p(p-1)}
                          +O(R^{-1/4})>\log R
\]
eventually and uniformly. The sum includes 2. Inserting this and the minimizing square in (B) gives the useful sharper chain
\[
        0\le V_N C/G\le\Phi_N\le Z(\mathcal U)C/G
            \le\frac{Z(\mathcal U)}{\log R}
            \le\frac{1.00005\,V_N}{.084L}.
\]
This proves (2) using exactly the same Rosser weight as in (1).

## 6. Scope at the consumer

In [the four-pattern estimate](four-small.md), $\lambda_e$ meets the stronger unit bound, is independent of the three labels and vanishes unless $(e,N)=1$. Its center is $T Z(\mathcal U)$. In [the three-factor cover](three-S-cover.md), each marked $d$ has all factors of exponent at least $.12684$, while each prime of $q$ has exponent at least $.149$. Both exceed the square cutoff $.084$. The support and $3^{\omega(f)}=x^{o(1)}$ bounds fit the two arrays there. On $q\mid N-v$, divisibility by $e$ of $N-v$ is equivalent to divisibility by $e$ of $(N-v)/q$. Since $(qe,N)=1$, a count with $df\mid v$ also requires $(df,qe)=1$. The latter consists of two separate tests $(d,q)=1$ and $(e,f)=1$ because the cross pairs $(d,e),(q,f)$ are automatically coprime. The first test cannot be omitted from the actual progression calculation. After that reduction the second gives exactly the sum estimated in (B). The proof does not assert independence of actual counts at a finite target, or cover a new weight chosen separately for each label, divisor or conditional outcome. No repair of the reviewed weight construction is required.
