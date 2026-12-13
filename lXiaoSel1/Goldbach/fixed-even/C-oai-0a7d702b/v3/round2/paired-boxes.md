# Integrating the improved paired-prime price on the no-large-pair region

Batch 29, 12 December 2026. Combine [the local paired-prime sieve](../scout/paired-prime-cap.md), [its review](audit-paired-prime-cap.md), [the K5 application](../scout/k5-window.md) and [the nonconstant triple multiplier](local-triple-price.md). The preprint and sieve inputs are retained. No GRH enters the deduction. The signed estimates remain open.

## 1. Three options

Use $N,x=N/2,L,\Pi=x/(2L),a,b,w,D,Y,z$ and the least-prime boundary sum $\mathcal M$ of [the pricing note §1](local-triple-price.md), always taking sufficiently small fixed $\varepsilon>0$. Choose the divisor multiplier only on the part with three large prime factors. The first row uses ordinary Möbius with the cutoff $d_+\le Y$. The second doubles the triple coefficient. The third uses the rule of that note on the **128 by 128** grid at the indicated new floor. In all three rows,
\[
     \frac{\sum_{x/2<p\le x}a_p+\mathcal M}{\Pi}
        \ge C-O(\varepsilon)-o_\varepsilon(1).
\]

| $\nu$ | multiplier | base lower bound | added lower bound | usable $C$ | fixed margin on a miss |
|---|---|---:|---:|---:|---:|
| .14975 | 1 | −.001174229592111 | .001240593689618 | .00006636 | .000060 |
| .14970 | 2 | −.001067948554952 | .001239396579851 | .00017144 | .000160 |
| .14965 | local 2 or 5 | −.001189649421593 | .001227159137001 | .00003750 | .000035 |

For instance, an upper bound $\mathcal M\le .000150\Pi$ for **the second row** at every sufficiently large candidate miss for one sufficiently small fixed $\varepsilon$ suffices. This option has a simple coefficient and the largest slack in this table. The third row has the smallest short-side exponent. The boundary statistics are not interchangeable.

## 2. Disjointness of the gain

Let $t$ be the five log sizes divided by $\log n$ and $R$ count pairs summing above $1/2$. On $R=0$ no triple is below half, by complementation. The original, doubled and adaptive coefficients are all **exactly six** there. We replace only their common positive-part cost, and only on that region. For $p=t_i+t_j$ put $h(p)=\min(1-p,57/160+3p/5)$ on $[.37,.43]$. The paired-prime upper envelope is $K(t)=\min(3.443,\min_{i<j}2/h(t_i+t_j))$, omitting nonqualifying pairs. The extra contribution is
\[
                      6\int_{R=0}(3.443-K(t))\,dV_5(t).
\]
Everywhere else retain the old cost, in particular in the entire $R=1$ calculation of the local multiplier. Boundary planes are negligible by fixed-box upper bounds, including when the original logarithm is $\log x$.

## 3. Four sorted coordinates

[paired-boxes.py](paired-boxes.py) uses $M=100000$, $v=M\nu$, $e=75$, $A=\lfloor(M-5v)/e\rfloor$. Sort the coordinates. Take ordered bin indices $0\le i\le j\le k\le l$ for the first four. Bin $b$ represents $[v+be,v+(b+1)e)$ in units of $1/M$. The fifth coordinate is forced by the sum. Retain only
\[
             i+j+k+2l+5\le A,\qquad 3v+(i+j+k)e>M/2.
\]
The first inequality puts the fifth above the fourth throughout. The second puts the sum of the two largest below half. Omitting other boxes can only weaken the nonnegative gain. The coefficient $1/120$ in the simplex measure disappears on sorting all five coordinates. Inside equal bins impose order. The projection volume is $(e/M)^4$ divided by the product of factorials of repeated bin sizes. The code computes this denominator by multiplying the number of occurrences so far at each entry. It divides 24 exactly.

For a pair of the first four coordinates with index sum $b$, the range lies in $[2v+eb,2v+e(b+2)]$. For a pair with the fifth coordinate, let $b$ be the index sum of the other three. Then the range lies in $[M-3v-e(b+3),M-3v-eb]$. For any interval $[B,C]\subset[37000,43000]$ put $W=\min(160(M-C),57M+96B)$. The certified per-pair gain in millionths is
\[
          \max(0,3443000-\lceil 2\cdot160 M\cdot10^6/W\rceil).
\]
Otherwise use zero. Take the **maximum**, never the sum, of the ten gains for a box. This is a finite choice before counting primes. AM–GM gives $1/\prod t_i\ge3125$ throughout.

Let $Z$ be the sum of these integer maxima multiplied by 24 divided by their respective factorial denominators. The lower bound is $6\cdot3125(e/M)^4 Z/(24\cdot10^6)$. The three $Z$ in table order are $5018737533507,5013894707233,4964388963118$. The integer totals for each NumPy vector are bounded by $24\cdot10^6(A+1)^4<2^{63}$. The final division uses exact Python integers.

## 4. Baseline

[paired-baseline.py](paired-baseline.py) reuses the $400000$-cell integral recursions from [the K5 script](../scout/k5-certificate.py) and the local rule. For the local rule the upper mesh node for $s$ is justified by [the monotonicity check](audit-local-triple-paper.md). In every row $s\le 1-3(.14965)$, even the upper node is below $4\nu$, and $F_2$ is increasing there. Its derivative on the positive range has the sign of $s/(s-\nu)-\log((s-\nu)/\nu)>0$. Then $F_3=(3/s)\int_{2\nu}^{s-\nu}F_2$ is increasing there too. Thus one may round up the argument in these functions while retaining the original factor $s$. In the last row 4459 cells are selected. Their lower increment is $.000382520259851$ over the base doubled rule.

Changing $\nu$ changes the support of the sufficient hypothesis. No upper estimate for the true sum has been obtained from the price calculation.
