# R5 supplementary: an arbitrary-selector upper bound with a moving marked modulus

**Paper candidate.** This replaces the BFI estimate in [low-row-occupancy.md, §3](low-row-occupancy.md) and extends the band. It does not provide any new *lower* bound. Input: [prime-support-transfer.md, §§2–3](prime-support-transfer.md), especially its reduction of the exact prime discrepancy to [Pascadi, Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4) in the medium-axis case. We do not require Prop. 5.2 for the following special moduli.

Let $a=.175\le l<u<2/7$ with $(u-l)<.01$, and put
$$
 t(u)=\min((1-u)/2,\ 1-5u/2),\qquad \theta(u)=u+t(u).
$$
On primes $X^l<q\le X^u$ let $0\le\xi_q\le1$ be arbitrary. Then, writing $q_m=P^-(m)$, the **full rough least-factor rows** satisfy
$$
 H^{-1}\sum_{\substack{m\in R_a,\ m+2\ {\rm prime}\\ X^l<q_m\le X^u}}\xi_{q_m}
 \le \frac{2}{t(u)}\sum_{X^l<q\le X^u}\frac{\xi_q}{\varphi(q)}+o(1),\tag{1}
$$
where the right sum is over primes. In particular this applies to the subset $\Omega(m)=2,3$. It gives a normalized upper cap (with respect to the **two-shell** row mass $M_q$, not the full rough row mass)
$$
 f_*(u)=\frac{2}{t(u)g(u)}=
 \begin{cases}
  4/(1+\log((1-2u)/u)),&a<u\le1/4,\\
  2/((1-5u/2)g(u)),&1/4<u<2/7 .
 \end{cases}
$$
Precisely, $\sum_{a<u_q<2/7}w_q(y_q-f_*(u_q))_+=o(1)$ for the $y_q$ of [the lead paper](../lead/adaptive-debit.md), hence the same for $x_q$. For the final passage to the full open interval use compact cells and control the narrow strip about $2/7$ by the existing uniform row bound for $x_q$: $y_q=x_q$ when $u_q>1/4+\varepsilon$. Here $q_m=q$ always identifies the least factor; the sieve superset below is allowed to count additional hits.

## Exact two-slot routing

Write $t=t(u)$ and take $0<\delta<10^{-5}$ sufficiently small, in particular $100\delta<t-u$. On $h=(p-2)/q$ for prime $p\equiv2\bmod q$ use the §3 positive product of the prime transfer above. The large Rosser level is $D'=X^{t-50\delta}$ and the small-prime level $D_0=X^{\delta/10}$. Sieve below $z=\lfloor X^{\min(l,(t-50\delta)/2)}\rfloor+1$ so that $q\ge z$ and the survival count majorizes all the indicated rows. The limiting $s=(t-50\delta)/\min(l,(t-50\delta)/2)$ belongs to $[2,3)$ (if necessary round the second endpoint down rather than up, so that $s\ge2$ already before taking limits). The resulting coefficient will thus be $2/(t-50\delta)$. For $\delta$ fixed one can instead always reduce the cutoff exponent by $\delta$ to put the limiting $s$ strictly inside $(2,3)$.

Write $d=p_1\cdots p_k$ for the unmarked large part in descending order. Every prefix satisfies
$$
 p_1\cdots p_{j-1}p_j^2<D'.
$$
For odd $j$ use the cubic test, for even $j$ the preceding odd cubic test. Thus for **any two slots** of capacities $A,B\ge1$ with $AB\ge D'$, the tuple splits into products at most $A,B$. Indeed route each successive prime to any slot with enough current capacity; otherwise the product of the two remaining capacities would be $<p_j^2$, impossible. The weights used in the original sums remain unchanged. Only the way we apply the discrepancy estimate varies with $N$.

Let $N=X^\rho$ denote a medium SW scale, $2\delta\le\rho\le1/3+\delta$. We give bounds for grouped moduli before appending $d_0$ to group 1. Write $Q_i\le X^{v_i}$ to describe their exponent capacities. Ordinary dyadic rounding of a tuple and its group products costs a bounded factor for each fixed presieve exponent, as in the prime transfer. The three required tests with positive margins are
$$
 v_1<\rho,\qquad 2\rho+v_2+2v_3<1,\qquad 2\rho+5v_2+2v_3<2.
$$

* If $\rho\le t-10\delta$, place $q$ in group 2. Split $d$ between 1 and 3 with
$$
 v_1=\min(\rho-\delta,t-50\delta),\quad v_2=u,\quad v_3=t-50\delta-v_1 .
$$
If $v_3>0$, the last two test left sides are $2t+u-98\delta$ and $2t+5u-98\delta$; both pass since $2t+u\le1,\ 2t+5u\le2$. If $v_3=0$ the same bounds hold with $20\delta$ instead of $98\delta$.
* If $\rho>t-10\delta$, necessarily $u>1/4$ and $t=1-5u/2$. Place $q$ in group 1 and split $d$ between groups 1 and 2 with
$$
 v_1=\rho-\delta,\qquad v_2=u+t-50\delta-v_1,\qquad v_3=0 .
$$
Here the capacities **for $d$** are $X^{v_1-u}$ and $X^{v_2}$, both at least 1 by $100\delta<t-u$ and $u+t>4/7$. The second test has left side $\rho+u+t-49\delta\le1/3+5/8-48\delta<1-10\delta$. The third has left side
$$
 5(u+t)-3\rho-245\delta < 5u+2t-215\delta =2-215\delta .
$$
At $\rho=t$ the two limiting tests $2t+5u=2$ and $5(u+t)-3\rho=2$ meet exactly.

The slack absorbs $d_0$, dyadic constants and the $\epsilon=\delta/100$ of Prop. 4.4. The separated products, bounded multiplicities and integer-cut Fourier separation are the same as in §2.1 of the prime transfer, with the marked $q$ weighted by $\xi_q$ in its assigned group. In fact $q$ is now strictly larger than any prime dividing $d$. No arbitrary modulus-dependent sign is claimed on $qd$ jointly.

The Heath-Brown expansion, rough SW and truncation checks are exactly as in §§2.2–2.4 there. For clarity, the modulus is now $\le X^{5/8-49\delta}$ rather than $\le X^{3/5}$. The one-long-variable total rounding error is at most $X^{5/8+10\delta+o(1)}=o(XL^{-A})$; the two-long-variable case remains within the range $(X/M)^{2/3-3\epsilon}$ of [Maynard II v1, Prop. 5.2](https://arxiv.org/pdf/2006.07088v1#page=7), since $M\ll X^{8\delta}$ and $\epsilon=.001$. Main terms factor with $\varphi(qd_0d)=\varphi(q)\varphi(d_0d)$. Taking the prime transfer limits yields (1). The positive-part statement follows by taking the selector of the excess on each fixed cell, using the continuous envelopes for $g$ and $t$, and then refining the partition.

**Scope.** This controls the full rough hit rows on arbitrary selected primes. It improves the BFI level $4/7$ up to $5/8$ at $u=1/4$, not uniformly $5/8$. On true two-shell rows it may be intersected with R4's $10/3$ cap. No lower bound with $P^-(h)>q$ follows when $t(u)<2u$: shortening $z$ in that direction makes a lower bound inapplicable to a least-factor claim.
