# Doubling the three-large-prime coefficient

Batch 25. This paper test changes the coefficient of *selected divisors*, rather than imposing an extra hypothesis on the actual prime sequence. Inputs are [the Möbius window](../scout/mu-window.md), [its review](../scout/audit-mu-window.md), the [positive-part calculation](audit-window-addenda.md), and the [compact](ford-compact.md) and [variance](ford-variance.md) transfers with their reviews. No GRH input. The needed signed estimate remains open.

## 1. Change to the test

Let $x=N/2$, $L=\log x$, $\Pi=x/(2L)$, $\nu\in\{.1511,.1515\}$, $z=x^{\nu-2\varepsilon}$ with sufficiently small fixed $\varepsilon>0$, $D=x^{1/2-\varepsilon}$, $Y=x^{1/2-2\varepsilon}$. Use $a_n,b_n,w_n,d_+$ from the Möbius window. Replace its divisor coefficient by
\[
 \lambda'(d)=\mu(d)1_{d_+\le Y}\big(1+1_{\Omega(d_+)=3}\big),
 \qquad H'(n)=\sum_{d\mid n,\ d\le D}\lambda'(d).
\]
Write $\mathcal M'$ for the boundary sum of that paper (1) with the same extra multiplier inside its divisor sum. Equivalently this is $\sum_{x/2<n\le x,\ P^-(n)<z} w_n H'(n)$, by pairing on the least prime. No other condition on $n$ enters this hard-cutoff sum. For the two choices respectively the following holds for every sufficiently large even $N$:
\[
 \frac{\sum_{x/2<p\le x}a_p+\mathcal M'}{\Pi}
  \ \ge\ C'-O(\varepsilon)-o_\varepsilon(1),\qquad
 \begin{array}{c|c|c}
 \nu& \text{certified lower bound on } C' &
  \text{available fixed margin } c\text{ after transfer}\\ \hline
 .1511 & .00031278 & .00030\\
 .1515 & .00457004 & .00450
 \end{array}                                                     \tag{1}
\]
The signed term is different in the two rows, and also different from that for pure Möbius. At .1511 the same fourfold cost calculation for pure Möbius, even charging only its exact positive part, has coefficient **less than** $-.00058409$. This is a failure of that particular bound, not of the actual prime sequence. The change makes the bound positive.

## 2. Accounting

The level estimate still applies since $|\lambda'|\le2$. On the rough range each nonzero divisor is $\le Y$, and away from the deleted boundary bands only subsets of size at most three can occur. Write $V_k$ for the simplex measure with density $1/(k!\prod t_i)$ in the usual projection with all $t_i\ge\nu$, and $B_3,I_5,J,R$ as in the Möbius window §§3–4. Since $\nu>.15$ we can use the fourfold estimate (4) there. Ignore repeated factors and the same $O(\varepsilon)$ strips, at the stated cost.

The extra term subtracts the number of triples of sum below $1/2$. For two and three factors no such triple occurs. For four, there is exactly one if the largest factor exceeds half, none otherwise. Its negative cost is
\[
 W_4=\frac16\int_{3\nu}^{1/2}F_3(s)F_1(1-s)\,ds.
\]
For six, there are ten, with cost $W_6=F_6(1)/72$. The $F_i$ are exactly the ordered densities of the Möbius window. For five, the new coefficient is $H'=6-3R$, where $R$ counts pairs whose sum exceeds half. Such pairs are mutually intersecting. A triangle would have three coordinates summing to more than $3/4$, impossible with two remaining coordinates larger than $.15$. Hence if $R\ge3$ there is a unique star center. Write $V_j^*=V_5(R=j)$ and
\[
 T_3=V_3^*+4V_4^*,\qquad T_4=V_4^*.
\]
These count unordered triples and quadruples of edges with the same center. At five factors only, replace the actual part by its upper cost $4(H')_+$, retaining the model with its sign. Thus the combined five-factor contribution is
\[
 \int(H'-4(H')_+)\,dV_5
 =-18I_5+\tfrac92 J-12V_3^*-24V_4^*
 =-18I_5+\tfrac92 J-12T_3+24T_4 .
\]
Check at $R=0,1,2,3,4$: the individual prices are $-18,-9,0,-3,-6$. Consequently
\[
 C'=B_3-18I_5+\tfrac92 J-12T_3+24T_4-W_4-W_6.
\]
For the exact pure comparator the corresponding expression is $B_3-18I_5+3J-8T_4$. Neither step assumes that actual product masses attain their upper envelope.

## 3. Two one-dimensional star bounds

Fix the center $c$, put $b=\max(\nu,1/2-c)$, $d_j=(1-c-jb-(4-j)\nu)_+$. A choice of $j$ leaves above the threshold has simplex volume $d_j^3/6$ by translation. The center must exceed $1/4$ since at least three of its edges are large and the remaining leaf has positive mass. Its maximum is $1-4\nu$. For $j=3$, the product of the leaves is at least $b^3\nu(1+d_3/b)$ by expanding the product of their four normalized increments. For $j=4$ that product is at most $((1-c)/4)^4$ by AM–GM. There are $5\binom4j$ choices. Therefore, with both integrals over $[1/4,1-4\nu]$,
\[
 T_3\le\int\frac{d_3^3\,dc}{36c\,b^2\nu(b+d_3)},\qquad
 T_4\ge\int\frac{d_4^3\,dc}{144c\,((1-c)/4)^4}.
\]
No ordering of the four leaves is imposed. A star with four edges is counted four times in $T_3$, as required.

The [integer certificate](triple-certificate.py) uses 400,000 cells, scale $10^{15}$ and the recurrence in [the earlier certificate](../scout/mu-window.md). Its bounds for $T_3,T_4$ are the upper and lower cell sums in this display. The quotient $d^3/(b+d)$ is increasing in $d\ge0$, so both independent endpoint substitutions in the first integral have the correct direction. Each projection step is rounded outwards and all outer arithmetic is rational. Running it with Python 3 gave the following **floors** of the already outward bounds in units of $10^{-12}$. For an upper bound from the display add one unit.

| $\nu$ | upper for $T_3$ | lower for $T_4$ | lower for $C'$ | upper for pure comparator |
|---|---:|---:|---:|---:|
| .1511 | 209862034 | 45932777 | 312786142 | −584095628 |
| .1515 | 188578770 | 41309550 | 4570041314 | 3735300340 |

## 4. Consequences and what is missing

The sufficient Type II statement of [the Möbius window (3)](../scout/mu-window.md) transfers without a changed log exponent since $|\lambda'|\le2$ and the new multiplier is independent of all primes below $z$. In the compact version, first change the hard cutoff to $\Phi$ by applying the level estimate to the total difference. On the rough region there is no change. The Fourier cost on the large-prime part is at most $2\cdot2^6$. The small-prime factors, deletion of nonsquarefree terms, band partition and same-band removal therefore transfer in the original order of parameters. Choose the fixed thin-layer and cutoff losses, small-factor loss and mesh loss each below $0.000003\Pi$ after the limiting operation, and take $N$ sufficiently large. The remaining margin gives each stated $c$ at the corresponding $\nu$. If using the released finite grouping statement with coefficient bound one, divide the coefficient by two throughout that step.

For the positive ordered pair statistic in [the variance paper](ford-variance.md) take the new $\zeta=\nu-2\varepsilon$ and the corresponding fixed small cutoff $\eta$. In the constant $D_*$ of [the variance addendum](audit-ford-variance.md) allow a factor **four** in all three terms, since $|A|\le2\cdot2^K$ and the Fourier bound on the large-prime expansion doubles in norm. The small-prime multiplier there is unchanged. This gives
\[
 \liminf_{\text{misses}}(Q-V)/\Pi\ge c^2/(4D_*).
\]
For the row at .1515 this coarse rescaling does not improve the previous unscaled $0.0029^2/D_*$ at common parameters. The useful changes are the signed margin for its own coefficient and the shorter range at .1511. The upper bound in [the positive pair estimate](pair-upper.md) still falls far short of excluding the required excess. No claim on the full conjecture is made.
