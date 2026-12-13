# A two-divisor estimate with the Poisson frequency included

12 December 2026. Paper estimate for [the direct minorant §1](../round2/direct-minorant.md). Its external input is [S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, Theorem 1, (1.2) p. 2](https://arxiv.org/pdf/1502.00769v1#page=2), local text lines 84–115, PDF SHA-256 439665281e775e8369e222c959f2cad0221aa57dc7d1338efdae1c99029d7f20. The bound with the same dependence on the multiplier is restated in [Dong–Robles–Zeindler 2601.00292v3 p. 2](https://arxiv.org/pdf/2601.00292v3#page=2), local text lines 91–108. No GRH or K5 input is used in the estimate. A prime count still requires a sieve or additional information.

## 1. Available region

Let $x=N/2,\ J=[x,3x/2)$ and let $0<u,v<1$ be fixed. Assume $z=u+v-1\ge0$, $w=\max(u,v)$, and
\[
       .85+.7z+.25w<1,\qquad .875+.875z+.125w<1.                       \tag{1}
\]
Then for some $\kappa>0$ depending only on $u,v$ and any coefficients $|c_d|,|b_q|\le x^{o(1)}$,
\[
 \sum_{\substack{d\le x^u,\ q\le x^v\\(d,q)=1}}
 c_d b_q
 \left(\#\{a\in J:d\mid a,\ q\mid N-a\}-\frac{|J|}{dq}\right)
                       \ll x^{1-\kappa}.                               \tag{2}
\]
The coefficients may depend on $N$. The sign and separation of the arrays are unrestricted subject to the product form $c_d b_q$. In particular one need not suppose that $q$ is coprime to $N$. The sum is over coprime pairs $d,q$ throughout. For $u+v<1$ one may simply use the elementary error $O(x^{u+v+o(1)})$.

| $u$ | $v$ | first exponent of (1) | second exponent |
|---:|---:|---:|---:|
| .515 | .515 | .999750 | .965625 |
| .526 | .50023 | .999861 | .96370125 |
| .501 | .524 | .998500 | .962375 |

The symmetric range extends to any $u=v<17/33$ with $u\ge1/2$. For $u=1/2$ the admissible $v\ge1/2$ extend to $v<10/19$. The inequalities are strict.

## 2. Proof

Take a sufficiently small fixed $\epsilon>0$ and put $\delta=x^{-\epsilon}$. Replace $1_J(a)$ by a smooth $W(a/x)$ supported on $[1,3/2]$, bounded by 1 and equal to 1 except on two edge strips of width $\delta$ in the scaled argument. Use $\|W^{(j)}\|_1\ll_j\delta^{1-j}$ for every $j\ge1$. This and the corresponding change in the length main term cost $O(x^{1-\epsilon+o(1)})$, using the divisor bound on $a,N-a\asymp x$ and the double harmonic sum. For coprime $d,q$, Poisson summation on $a=dm$, $m\equiv N\bar d\bmod q$, cancels the main term exactly. The remaining terms have weight and phase
\[
        U(h,d,q)=\frac{x}{dq}\widehat W\left(\frac{hx}{dq}\right),
       \qquad e\left(\frac{N h\bar d}{q}\right),\qquad h\ne0.             \tag{3}
\]

Divide the $d,q$ sums into dyadic rectangles with upper endpoints $D,Q$, $Y=DQ$. When $Y\le x^{1-\epsilon}$ use the elementary counting error for the smooth progression, which is $O(1)$ by bounded total variation. The total from such rectangles is $O(x^{1-\epsilon+o(1)})$. In all others we may restrict $|h|\le x^{2\epsilon}Y/x$ at negligible cost to any desired power, by repeated integration by parts. In detail, for fixed $j>1$ the sum of the weight bounds over the larger frequencies for each $d,q$ is
$O_j((\delta x^{2\epsilon})^{1-j})$. Taking $j$ large depending on $\epsilon$ absorbs the polynomial number of pairs.

For a dyadic block $|h|\asymp H$, treat the two signs separately. Every mixed logarithmic derivative of $U$ using each of the three variables at most once has absolute value
\[
               \ll \frac{x}{Y}x^{6\epsilon}.                            \tag{4}
\]
In fact each differentiation generates a bounded number of factors of $hx/(dq)$ and derivatives of $\widehat W$ of order at most three. The latter derivatives are bounded by absolute constants by the compact support of $W$. Here $|hx/(dq)|\ll x^{2\epsilon}$. Thus three-variable partial summation costs at most the bound in (4) times the supremum of the unweighted exponential sum over partial rectangles. Restrictions to partial rectangles are absorbed in the three arrays.

The cited Theorem 1 applies to the inverse phase with multiplier $N$ or $-N$, indices $d,q,|h|$, and a 1-bounded third coefficient. The product of the three Euclidean norms is at most $x^{o(1)}(HY)^{1/2}$. By the frequency cutoff,
\[
   (1+NH/Y)^{1/2}\ll x^\epsilon,\qquad
   HY\ll x^{2\epsilon}Y^2/x,\qquad
   H(D+Q)\ll x^{2\epsilon}x^{z+w}.
\]
With the theorem's small exponent equal to $\epsilon$, its two terms after partial summation are together bounded by
\[
 \begin{split}
 &x^{O(\epsilon)+o(1)}
   \frac{x}{Y}(HY)^{1/2}
   \left((HY)^{7/20}(D+Q)^{1/4}
             +(HY)^{3/8}(H(D+Q))^{1/8}\right)\\
 &\hspace{10mm}\ll x^{O(\epsilon)+o(1)}
      \left(x^{.85+.7z+.25w}+x^{.875+.875z+.125w}\right).
 \end{split}
\]
The key inequalities are $(x/Y)(HY)^{1/2}\ll x^{1/2+\epsilon}$ and $Y^2/x\le x^{1+2z}$. Taking $\epsilon$ small relative to (1) and summing logarithmically many blocks proves (2). This argument uses the exact large-multiplier factor in the cited theorem. A fixed-multiplier bound would not justify it.

## 3. Consumer and limitation

For any family $\mathcal H$ of three-prime moduli $q_0\le x^{.504}$ one may replace $b_q$ by
\[
         b_q=\sum_{\substack{q=q_0 e,\ q_0\in\mathcal H\\ e\le x^{.011}}}
                      b'_{q_0}\lambda_e
\]
with bounded arrays, and use $d\le x^{.515}$ in (2). A divisor bound handles the multiplicity even without unique extraction. The main term retains $(d,q_0 e)=1$, and one may impose $(q_0e,N)=1$ in $b_q$. Similarly a small presieve divisor can be folded into $d$ up to this total limit. Thus this step permits an additional cofactor sieve when testing moduli above the protected $x^{.502}$ range of [the comparison §5](../round2/audit-direct-separation.md).

The bound is on the signed sum of divisor discrepancies of the full integer sequence. It gives no arbitrary-subset estimate on the prime variable. To use a deletion of good prime factors with the expanded $q$ one must separately verify the resulting modulus bounds in K5 (7.1) for each assignment. Moreover the comparison signal can be only a secondary term of relative size $S(N)/L$ as established in [the separation audit §4](../round2/audit-direct-separation.md). A fixed-size relative variation of a full prime main term is insufficient.
