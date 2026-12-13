# Distinguishing two fixed composite allocations at individual even targets

12 December 2026. Batch 35, first assignment. This is a statement about a test on composite indices. It uses [Karalis–Cleveland, Proposition 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) through the [four-pattern identity](four-small.md). See [review of the distribution input](audit-k5-section7.md). The result is a paper implication with that preprint input. It makes no assumption of GRH. No claim of priority or Lean verification is made.

## Statement

Let $N=2x$ run through the even integers. Write $L=\log x$, $I=(x/2,x]$, $J=[x,3x/2)$, $S=S(N)$ for the binary singular series, $\Pi=x/(2L)$. Let $\mathcal H$ be the prime products $q=rst$ coprime to $N$ with
\[
  (\log_x r,\log_x s,\log_x t)\in
     [.149,.14901]\times[.150,.15001]\times[.20120,.20121].
\]
Put $T=\sum_{q\in\mathcal H}1/q$, $\mathcal U=\{\ell<x^{.003}:\ell\text{ prime},\ \ell\nmid N\}$, $V_N=\prod_{\ell\in\mathcal U}(1-1/(\ell-1))$, $D=xTV_N/2$. Define the linear statistic
\[
 \mathscr R(f)=D^{-1}\sum_{q\in\mathcal H}\sum_{qm\in I}
                      S f_{qm}\,1_{\ell\nmid m\ \forall\ell\in\mathcal U}.
\]
The arithmetic data are $a_n=1_{\mathbb P}(N-n)\log(N-n)/S$. The two particular comparison sequences are the dense [first allocation](switched-wall.md) and the dense [specified common scaling in §5](variable-cap-wall.md), with the original support and slow cell limit from [the model comparison](rough-model-floor.md). For these sequences
\[
 \boxed{\ \limsup\mathscr R(a)<1.00304,\qquad
 \liminf\mathscr R(a_1^*)>1.01025,\qquad
 \liminf\mathscr R(a_2^*)>1.01431.\ }
\]
In particular the separation is uniform for sufficiently large even targets and requires no averaging over them. The small reciprocal mass $T$ tends to a strictly positive product of logarithms. Neither the value of $T$ nor the implicit threshold gives a practical finite range here.

## Arithmetic side

Take exactly the common weights from [the two-weight lemma](two-weights.md) with $K=1.00005$. The first is an upper Rosser weight with $e<x^{.020}$, and the second is an independent Selberg square with $f<x^{.168}$. Since $(e,q)=1$, the divisor polynomial majorizing the cofactor condition is valid on every counted incidence. With
\[
 A_\lambda(v)=\sum_{q,e:\,qe\mid N-v}\lambda_e,\qquad M_\lambda=T\sum_e\lambda_e/\varphi(e)
\]
we have $A_\lambda(v)\ge0$ and $TV_N\le M_\lambda\le KTV_N$. Write $P_U=\sum_{v\in U}(\log v)A_\lambda(v)$, $W_U=\sum_{v\in U}\log v$ and $D_U=P_U-M_\lambda W_U$. The symbols $13,32,51,70$ denote the four admitted sets in [§1 of the identity](four-small.md), with no large prime factor. Applied to $P=J\cap\mathbb P$, that identity and positivity give
\[
 \begin{aligned}
 D\mathscr R(a)&\le P_P=M_\lambda W_P-6D_{13}+6D_{32}+30D_{51}+90D_{70}+O(xL^{-3})\\
 &\le M_\lambda(W_P+6W_{13})+6P_{32}+30P_{51}+90P_{70}+O(xL^{-3}).
 \end{aligned}
\]
The remainder is $o(D)$ since $V_N\gg1/L$. The negative incidence and the three negative model terms were discarded only after applying the signed identity.

By PNT, $W_P=x/2+o(x)$. For $13$ with $g=.42490$, $b=.14903$, put $s_0=(3g-1)/2=.13735$. At fixed first exponent $s$ the other three exponents are $\ge g-s$, with excess $1-3g+2s$ in the limiting simplex. Their product times $s$ is bounded below by $s_0(g-s_0)^3$, by the monotonicity checked in [the volume review §§5–6](audit-four-small.md). The area of that triangle and the $3!$ equal-label factor give
\[
  6W_{13}/(x/2)\le \frac{(1-3g+2b)^3}{12s_0(g-s_0)^3}+o(1)
            <.000325289+o(1).
\]
Use [the three-row cover (3) and §4](three-S-cover.md) with $K=1.00005$ to bound the three positive counts **together** by $(.002653792957872+o(1))D$. In particular the coefficient already includes the common sieve constant. Thus
\[
 \limsup\mathscr R(a)\le1.00005(1+.000325289)+.002653792957872
              =1.003029098222322 <1.00304.
\]
As a spare check, the cruder estimates of [the integer certificate](four-small.py) and $K=1.001$ without the three corner exclusions give $<1.00908$, still sufficient for the two fixed tests.

## Why the comparison is now at the right scale

The [model lower bounds](rough-model-floor.md) and their [audit](audit-rough-model-floor.md) apply to this precise statistic. The baseline has ratio within $10^{-16}+o(1)$ of 1. The cofactor restriction passes every change on the selected incidences, all of whose prime factors exceed $x^{.14868}$. Hence the two increases in raw weight are at least $(1.92+o(1))S\Pi T$ and $(2.68+o(1))S\Pi T$. The new denominator is $(1+o(1))S\Pi T/(.003e^\gamma)$. This explains why a multiplicative upper bound can distinguish these cases. Without the cofactor restriction the signal has an extra relative factor of order $S/L$, as noted in [the original scale correction](audit-direct-separation.md).

The [adaptive allocation](audit-avoid-triples.md) leaves all the multiples of these $q$ unchanged, so it passes the upper test. Moreover $q>1$, so $qm$ is never a prime in $I$. Even complete control of this statistic alone says nothing directly about the existence of a prime index with $a_n>0$. A further argument would have to force a violation on the composite indices from the absence of prime indices, or obtain a different lower bound. This is the remaining logical gap.
