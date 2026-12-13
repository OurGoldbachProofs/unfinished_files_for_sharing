# A level above one half for averaged translates on smooth moduli

12 December 2026. Paper addendum to [the long quadratic graphs](long-prime-graphs.md). The arithmetic input is [Stadlmann, Theorem 1, p. 1, arXiv:2309.00425v3, 22 February 2025](https://arxiv.org/pdf/2309.00425v3#page=1), [published in Advances in Mathematics](https://doi.org/10.1016/j.aim.2025.110190). This applies to actual primes in an arbitrary common residue class and squarefree smooth moduli. The C4 sign is still open.

## 1. Statement

Use the notation and coefficient boxes of [§1](long-prime-graphs.md). Let $0<\epsilon<1/80$ be fixed and let $\delta(\epsilon)>0$ be as in Stadlmann. In addition to the basic support in (1) allow arbitrary pairs $(q,d)$ with
\[
     qd\le N^{0.525-2\epsilon},\qquad
     qd\mid\prod_{\ell<N^{\delta(\epsilon)/2}}\ell,                       \tag{A}
\]
where $\ell$ ranges over primes. The bounds $|\lambda_{q,d}|\le\tau(d)^c$ are unchanged. For
$T=\lceil L^K\rceil$ write
\[
 \mathcal T W_q P(A,B)
   =\frac1T\sum_{0\le i<T} W_q(Aq+B+i)P(N-q(Aq+B+i)),
\]
and use the same definition with $P^\sharp$. For any fixed $M>0$, choosing $K$ sufficiently large in terms of the fixed parameters, we have
\[
 \mathbb E_{A,B}\sup_{J\ \mathrm{interval}}
 \left|\sum_{q\in\mathcal Q\cap J} b_q
   (\mathcal T W_q P(A,B)-\mathcal T W_q P^\sharp(A,B))\right|^2
         \ll Q L^{-M}\sum_q|b_q|^2.                                     \tag{B}
\]
For two independent coefficient pairs and corresponding weights, (2) of the long-graph note holds after taking **independent** averages over $i,j<T$ on both sides of the replacement. In particular the shifted second argument is $Cq+D+j$. The average is of the product with the marked slope also shifted. The small shifts leave all reflected arguments in $I$, by the constant margin in the original boxes.

## 2. Why a short average helps

The modulus $[qd,r]$ of the original major-frequency calculation need not be squarefree even for squarefree $qd$. Restricting the estimate to squarefree $r$ would leave, for example, a frequency close to $1/4$. Instead, averaging the intercept multiplies the Fourier coefficient in (8) by
\[
 \mathcal K(h)=T^{-1}\sum_{0\le i<T}e(hi/p),\qquad
 |\mathcal K(h)|\le\min(1,1/(T\|h/p\|)).
\]
The second bound is interpreted as infinite at zero. In the enlarged full-intercept average one evaluates the periodic representatives. There is no wrap anywhere in the original average. The minor-frequency bound (9) only uses $|\mathcal K|\le1$ and the mean square (6), which still follows from the divisor bound. Choose $H=L^R$ with $R$ large enough first, reserving the additional logarithmic losses required for intervals.

Of the $O(H^2)$ major frequencies, those with $\|h/p\|\ge1/(2H)$ cost at most
\[
          Q L^{O_c(1)} H^4 T^{-2}\sum_q |b_q|^2
\]
by (6) and Cauchy applied to each coefficient. Choose $K$ to absorb this. For every remaining major frequency the approximating rational must be an integer, since a nonintegral rational of denominator $r\le H$ lies at least $1/H$ from every integer and $2H/p=o(1/H)$. Consequently $\|h/p\|\le 2H/p$ and partial summation costs only $O(1+H)$, with no additional congruence on $k$.

## 3. Arithmetic use of the remaining frequencies

For the added support the condition $d\mid k$ gives precisely $x\equiv N\bmod qd$. The nonreduced classes and the local model are handled exactly as in §2 of the long-graph note, since $qd\le N^{0.525}$ and the remaining interval length $N/(qd)$ absorbs every fixed logarithmic power. In a reduced class use Stadlmann with common residue $N$. For every $X\in[N/4,3N/4]$ and sufficiently large $N$,
\[
                    qd\le X^{0.525-\epsilon},\qquad
                    qd\mid\prod_{\ell<X^{\delta(\epsilon)}}\ell .
\]
Both margins are fixed powers of $N$. The theorem compares to $\#\{p'\le X:p'\ {\rm prime},\ (p',qd)=1\}/\varphi(qd)$. Replacing this numerator by $\pi(X)$ costs at most $O(L)$ per modulus even before division by $\varphi(qd)$.

Here are the details of uniformity. The unweighted sum of absolute errors at fixed $X$ is $O(NL^{-V})$ for every fixed $V$. Each $m=qd$ can have at most $\tau(m)$ choices of the marked prime and $d\mid m$. Hence the total coefficient cost at that modulus is at most $\tau(m)^{c+1}$. Cauchy applied to the unweighted estimate and the trivial estimate $O(N\tau(m)/m)$ per modulus absorbs that cost at any desired logarithmic saving. To control varying cutoffs, take a grid of $O(L^D)$ equally spaced points, with $D$ fixed and large. The cost between consecutive points is at most
$O(1+N\tau(m)/(mL^D))$ per modulus. Its divisor-weighted sum is $\ll N^{0.525} L^{O_c(1)}+N L^{O_c(1)-D}$. Choose $D$ first in terms of the desired saving, and then increase the exponent $V$ at the grid points. Partial summation and the prime number theorem with logarithmic savings convert the estimate to $P$ and real interval length over $\varphi(m)$.

Thus (5) holds for all the remaining frequencies. The dyadic interval decomposition in §3 of the long-graph note proves (B). Conditioning on the other line and Jensen's inequality for its translated weights give the two-graph version.

## 4. Limits

The smoothness parameter in Theorem 1 may be very small, and the label $q$ is itself one of the required small primes in (A). Neither an arbitrary large prime label nor the unrestricted exact least-prime mask follows from this argument. The translated mean of a signed error can be small even if its individual values are large. The theorem gives no bound of the same kind for a prescribed single translate.
