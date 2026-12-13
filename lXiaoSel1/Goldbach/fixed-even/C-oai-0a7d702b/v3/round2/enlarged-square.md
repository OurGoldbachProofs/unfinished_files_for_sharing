# A three-factor enlargement of the complete-complement square

Batch 18, paper calculation. The only distribution theorem needed beyond classical BV is [Maynard III, Theorem 1.2, page 3](https://ora.ox.ac.uk/objects/uuid%3Ada3b7279-d413-4ab1-962e-afa5d67507c2/files/s6w924c97m#page=3), with the [residue-order check](../scout/audit-long-prime-graphs-maynard.md). The gain applies to the nonnegative Selberg square with a modified support. The numerical single-side consequence is weaker than the signed split, which has a different mechanism.

## 1. Support and distribution

Keep [the joint definitions](../slopes/joint.md). Fix $0<a<10^{-5}$. Take $\mathcal A$ to consist of the squarefree numbers $d$ coprime to the even $N$ with either
\[
 d\le N^{1/4-a},\qquad\text{or}\qquad
 d\le N^{.25016},\quad p_2p_3\mid d,\quad
 .025\le v\le.040,\quad .1046\le v+w\le.1082,                  \tag{1}
\]
where $p_2,p_3$ are primes and $v=\log p_2/L,\ w=\log p_3/L$. This is a divisor-closed set. Losing either marker in the second case leaves a divisor in the first.

Each $e=[d,d']$, $d,d'\in\mathcal A$, and each $\ell e$ for a prime $\ell\le N^a$ obeys one of two alternatives. If both divisors are small, the product is at most $N^{1/2-a}$. Otherwise the modulus $m$ has markers as in (1), and $m\le N^{.50032+a}$. Write $m=m_1p_2p_3$. Use $\delta=.00037$ in Maynard III. Choose upper exponents $v',w'$ by rounding $v,w$ up to the next multiple of $.000005$ and adding $.000005$ each. For each fixed endpoint $X\asymp N$ in the central box, take
\[
 Q_2=X^{v'},\quad Q_3=X^{w'},\quad Q_1=X^{.50037-v'-w'}.
\]
Here $40\delta=.0148<v'<.04741=.05-7\delta$ and
\[
 .1+12\delta=.10444<v'+w'<.10823<.09852+.4v'.
\]
The three factors fit, since $.50032+a+.00002<.50037$. There are only constantly many triples of upper exponents. For any reduced residue $N$ the base class at $m_1p_2$ is $N\bmod m_1p_2$ independently of $p_3$. Hence for any fixed $A,C$ the sum of the absolute prime-count errors in that residue over the **distinct** eligible moduli, weighted by $\tau(m)^C$, is $\ll_{A,C,a} N L^{-A}$ at every such $X$. Use the unweighted theorem first, choosing one decomposition per modulus. To insert the divisor weight use Cauchy with the trivial bound $O(N\tau(m)/m)$ and the elementary divisor moments. Partial summation on the central interval gives the logarithmically weighted estimate. No maximum inside the modulus sum is needed. In particular no assertion is made for arbitrary moduli above $N^{1/2}$.

## 2. Main term

Write $h(d)=\prod_{p\mid d}(p-2)^{-1}$ on these squarefree arguments,
\[
 H_*=\sum_{d\in\mathcal A}h(d),\qquad \rho_*=SH_*/L,\quad
 \lambda_d^*=\mu(d)D(d)\sum_{\substack{m:dm\in\mathcal A}} h(m)/H_*,
 \qquad W_*(n)=\left(\sum_{d\mid n}\lambda_d^*\right)^2.
\]
The coefficients vanish off $\mathcal A$, have $|\lambda_d^*|\le D(d)$ and $\lambda_1^*=1$. Divisor closure and Möbius inversion give $\sum_{r\mid d}\lambda_d^*/\varphi(d)=\mu(r)h(r)1_{r\in\mathcal A}/H_*$ where the sum is over multiples $d$ of a fixed $r$. Thus $\sum_{d,d'}\lambda_d^*\lambda_{d'}^*/\varphi([d,d'])=1/H_*$ as in the classical square. The prime and model totals of [the complete complement (3), (5)](../../../C-complete-whole.zh.md) both become $(1/\rho_*+o(1))HS/L$. Indeed §1 handles the LCM coefficients and the model remainder is $O(N^{.75016+o(1)})$. For the model this means summing $S D(n)1_{(n,N)=1}W_*(n)$ on the complementary interval. No independent model for two-sided prime pairs has been used.

We give a conservative lower bound on $\rho_*$. By [the Euler estimate (6)](../../../C-complete.zh.md) the initial interval contributes $1/4-a+o(1)$. In the extra band $N^{.25}<d\le N^{.25016}$ count only $d=p_2p_3m$ with $m$ free of all primes in both possible marker ranges $[.025,.040]$ and $[.0646,.0832]$ in exponent coordinates. These ranges are disjoint, giving a unique marking. For fixed markers the initial $h$-mass of $m$ before imposing avoidance is $(.00016+o(1))L/S$ in its required interval. The lower endpoint exponent is at least $.1418$. Removing multiples of each forbidden prime by a union bound costs, relatively, at most
\[
 \log(.040/.025)+\log(.0832/.0646)+o(1).
\]
Indeed factor out $h(p)$ and apply the same uniform harmonic estimate on the divided interval, still above exponent $.058$. Primes dividing $N$ need no exclusion and their harmonic weight in the marker ranges is $o(1)$. Mertens applied first to $p_3$ and then $p_2$ bounds the summed weight of the pairs from below by $\log(.040/.025)\cdot .0036/.0832+o(1)$. We obtain
\[
 1/4-a+.00000090+o(1)\ \le\ \rho_*\ \le\ .25016+o(1).               \tag{2}
\]
For the strict numerical comparison use $.47000<\log(1.6)<.47001$ and $\log(.0832/.0646)<.2531$, for instance by the positive atanh series and geometric tails. The product $.00016\cdot.47000\cdot(.0036/.0832)\cdot(1-.47001-.2531)$ exceeds $.00000090$.

## 3. A row test without assuming a new bilinear distribution theorem

When $\ell\le N^a$ is prime and $\ell\nmid N$, the conditional square cost at $\ell\mid n$ is
\[
 H_*^{-2}\sum_{\substack{r\in\mathcal A,\ \ell\nmid r\\ \ell r\notin\mathcal A}}h(r).
\]
This follows by the same diagonal inversion applied to $\lambda_r^*+\lambda_{\ell r}^*$ for $\ell\nmid r$. Every such $r$ lies within a factor $\ell$ below one of $N^{1/4-a}$ and $N^{.25016}$, since multiplying by $\ell$ cannot remove the markers. The Euler estimate bounds the cost by $O(S\log\ell/L^2)$. Use §1 again with the factor $\ell$ and sum with weight $1/(\ell-1)$. The resulting small-factor mass is $O(a)$ of the normalization in both totals, as in [the folded proof](../../../C-complete-whole.zh.md). Squares of larger primes and the near-square-root semiprime slice are negligible or $O(a)$ by [joint §2](../slopes/joint.md).

Use $w_{qk}=W_*(qk)$ on the retained squarefree complete composites with least prime $q$ and zero off that support. Do **not** change $U$ inside $Y$. The notation $B_q,B,c_{qk}$ and $J$ in joint now refers to this first weight. Section 2 gives
\[
 B/T=1/\rho_*-1+o_*(1),\qquad
 T^{-1}\sum_{q,k} w_{qk}X(N-qk)=1/\rho_*-G+o_*(1).                  \tag{3}
\]
The comparator bound needs only boundedness on the fixed rough support. We justify the box step of [joint (7)](../slopes/joint.md) for this weight, since $\lambda_d^*$ is not the old triangular profile.

Expand $W_*(qk)$ into pairs of subsets of the ordered prime coordinates of $qk$. There are boundedly many at fixed $a$. For each subset product $d$ write the coefficient using its defining auxiliary sum over $m\le N^{.25016}$. The positive auxiliary weights $h(m)/H_*$ over squarefree $m$ coprime to $N$ have bounded total mass. Freeze the two auxiliary integers before using the product BV estimate. On a complete ordered box the signs are fixed, $D(d)=1+O_a(N^{-a})$, and each support indicator $dm\in\mathcal A$ is constant away from the following cuts.
* Primes dividing either auxiliary integer may be discarded in products of rough primes, at cost $O_a(N^{1-a}L^{O(1)})$ in cardinality.
* All remaining cuts test a product of a subset of the coordinates against a fixed threshold, including a possible marker pair with one or both primes in $m$. For fixed auxiliary integers there are boundedly many relevant markers (each has size $\ge N^{.025}$). Conditions involving no free coordinates are evaluated exactly. To bound a collar of relative width $O_a(L^{-F})$ of any nonempty subset product threshold $Z$, count first the subset product as an integer of size $\asymp Z$ and then its complementary factor in $O(N/Z)$ ways. By squarefreeness and bounded factor count this costs $O_a(NL^{-F}+N^{1-a})$ when the cut meets the box range.
  
The other ordering cuts are unchanged. Cauchy with the eighth divisor moment bounds these losses against the outer $U$. Arbitrary inverse log savings follow by raising $F$ and using the original box estimate for each fixed pair of auxiliary integers, then summing their normalized weights. Thus (7) still applies. The estimates for the comparator, upgrade to $L^2$ and diagonal in joint remain unchanged, since the moduli on the opposite side have never been enlarged. With the same order of limits this gives
\[
 J(Y)\ge\left(\frac{(1-G)\rho_*}{1-\rho_*}\right)^2-o_*(1).
\]
In particular on central misses the modified nonnegative-weight test has limiting lower bound at least $(.25000090/.74999910)^2>1/9$. This separates the benefit of extending the modulus range from the independent benefit of using signed weights. It does not prove any change in the original moment or in the number of exceptions.
