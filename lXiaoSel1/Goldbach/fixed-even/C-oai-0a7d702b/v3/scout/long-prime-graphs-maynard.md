# Three-factor extension of the long prime graph estimate

12 December 2026. Paper addendum to [the two quadratic polynomials](long-prime-graphs.md), using its notation. The source is James Maynard, *Primes in arithmetic progressions to large moduli III*, [Oxford record, Memoirs AMS 306 (1544), 2025](https://ora.ox.ac.uk/objects/uuid%3Ada3b7279-d413-4ab1-962e-afa5d67507c2), [author PDF Theorem 1.2, p. 3](https://ora.ox.ac.uk/objects/uuid%3Ada3b7279-d413-4ab1-962e-afa5d67507c2/files/s6w924c97m#page=3), [arXiv:2006.08250v1, Theorem 1.2](https://arxiv.org/html/2006.08250#S1). The Oxford PDF SHA-256 is 5e211cf002dce5d5e9a500426e76060b4a658e5b225f96a1c558d24665052cee, with the statement in extracted lines 174–204.

## Extension

Keep $|\lambda_{q,d}|\le\tau(d)^c$. In (1) allow, in addition to the initial range, arbitrary supported pairs $(q,d)$ for which there is a factorization
\[
                 qd=u v w,\qquad
 u\le N^{0.3897},\qquad v\le N^{0.0399},\qquad w\le N^{0.0709}.          \tag{A}
\]
The conclusions (2) and (3) are unchanged. The three exponents sum to $0.5005$. In particular a polynomial extension of the modulus range is possible on a specified support. Neither the coefficient nor the assignment of the three factors needs to split multiplicatively. Prime $q$ may occur anywhere in the factorization.

## Checking the residue restriction

In the proof of (5) take a major frequency with denominator $r\le L^R$. Fix the slope class $k\equiv s\bmod r$. Since $q>r$, the two conditions on $x=N-qk$ are exactly
\[
                   x\equiv N\bmod qd,\qquad
                   x\equiv N-qs\bmod r .
\]
They either conflict or give one class modulo $m=[qd,r]=q[d,r]$. Nonreduced classes are treated as before. Split $q$ into its $r$ possible classes modulo $r$ at logarithmic cost and set $e\equiv N-qs\bmod r$ on one such part.

Fix one choice of (A) for each pair, and write
\[
 t=\frac{r}{(r,uv)},\quad m_1=u t,\quad m_2=v,\quad
 m_3=\frac{w}{(w,t)}.
\]
Then $m_1m_2=[uv,r]$ and $m_1m_2m_3=m$. For fixed $u,v,t$ the class modulo $m_1m_2$ is the solution of
\[
                    x\equiv N\bmod uv,\qquad x\equiv e\bmod r .
\]
Thus it is independent of $w$ and of the choice of the remaining prime $q$ in its fixed class. This is exactly the order of quantifiers in Theorem 1.2, which takes the supremum over the base class outside the sum in $m_3$. Repeated prime factors do not change the identities.

For each real cutoff $X\in[N/4,3N/4]$ take $\delta=0.0008$ and
\[
 Q_1=X^{0.3898},\qquad Q_2=X^{0.0400},\qquad Q_3=X^{0.0710}.
\]
The exponents add to $1/2+\delta$. The two strict conditions of the theorem reduce to
\[
             0.032<0.0400<0.0444,\qquad
             0.0696<0.0710<0.0728 .
\]
Since $t\le L^R$, the margin $0.0001$ in each position pays both the change of scale and the extra factor in $m_1$. Therefore $m_i\le Q_i$ for all large $N$.

## Multiplicity, weights and cutoffs

For fixed $m_1,m_2$ there are at most $\tau(m_1)$ possible $t$ and $u=m_1/t$, with $v=m_2$. Each such choice gives one base class, so summing over those choices costs at most $\tau(m_1)$ times the supremum over base classes **after** aggregating in $m_3$. For given $t,m_3$ there are at most $\tau(t)$ choices of $w=m_3(w,t)$. The remaining number of pairs $q,d$ with $qd=uvw$ is at most $\tau(uvw)\le\tau(m)$. These multiplicities and $\tau(d)^c$ can thus be absorbed in a fixed power of $\tau(m)$.

For precision, apply Cauchy before the supremum in each weighted sum over $m_3$ and then over $m_1,m_2$. Equivalently, choose for every $(m_1,m_2)$ a base class maximizing the divisor-weighted inner sum. For those classes the unweighted absolute error sum is bounded by Maynard. The error sum with **squared** divisor weights is $\ll N L^{O_c(1)}$ by the trivial bound $O(N\tau(m)/m)$ per progression, since the number of factorizations of $m$ into three positive integers is at most $\tau(m)^2$. The weighted absolute error at fixed $X$ therefore saves any prescribed logarithmic power.

To pass from fixed $X$ to arbitrary subintervals of $I$, use $O(L^K)$ equally spaced cutoffs. For a fixed progression the elementary interpolation cost between adjacent cutoffs is
$O(1+N\tau(m)/(m L^K))$. After all divisor multiplicities it is $\ll N^{0.5008} L^{O_c(1)}+NL^{O_c(1)-K}$. Take $K$ sufficiently large and pay the grid size by invoking Maynard with a larger logarithmic exponent. Partial summation converts $\pi$ to the log-weighted prime count at another logarithmic cost. The replacement of its unrestricted prime count by real interval length uses the ordinary prime number theorem with arbitrary logarithmic saving, also implied at modulus $1$ by maximal Bombieri–Vinogradov.

This supplies the weighted progression bound needed in (5) on the added support. The proof for the local model, including the treatment of nonreduced classes, uses only $m\le N^{0.5008}$, divisor-bounded multiplicity and $q>r$. All the large-frequency and second-moment steps remain unchanged.

## Scope

For a direct example take $q$ at exponent $0.36$ and $d$ with factors at exponents $0.0296,0.03985,0.07085$. Then $qd$ has exponent $0.50030$ and meets (A) for all sufficiently large $N$, by including $q$ in $u$. In contrast a prime $q>N^{0.3897}$ cannot occur in (A), and the least-prime condition on the slope still has many unsupported moduli. This result does not give the marked C4 sign.
