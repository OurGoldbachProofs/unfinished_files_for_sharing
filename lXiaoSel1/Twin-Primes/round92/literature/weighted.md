# R92d · A log-mass Chebyshev detector with cap 2 and no primes

**Paper test of hypotheses, not a counterexample on actual primes.** Extend the repository seat's degree-D detector by replacing the *number* of marks with their total logarithmic mass. This gives one fixed sequence for each choice of D. No priority claim. Throughout λ denotes the Liouville function.

## 1. Statement and comparison

Let \(A=11/25,\ B=27/20\), \(D\ge3\) integer, and fix
\[
       0\le\nu<1-B/D,\qquad 0\le\alpha<A/D^2 .
\]
There is an explicit sequence \(0\le a_n\le2\), with \(a_p=0\) for every prime, such that on every interval \(I\subset(X,2X]\) and every fixed \(J>0\)
\[
 \begin{split}
  \sum_{n\in I,\ d\mid n}(a_n-1)&\ll_{D,J,\nu}(X/d)(\log X)^{-J}
       &&(d\le X^\nu),\\
  \sum_{n\in I,\ d\mid n}\sigma(n)(a_n-1)&\ll_{D,J,\alpha}(X/d)(\log X)^{-J}
       &&(d\le X^\alpha,\ \sigma=\lambda,\mu).
 \end{split}                                                        \tag{1}
\]
The second assertion also holds with \(a_n\) itself. The estimates are per d, including d=1; summing with fixed divisor powers costs only logarithms. For prescribed \(\nu\ge1/2\), choose \(D=\lfloor B/(1-\nu)\rfloor+1\): the admissible upper endpoint for α is asymptotic to \((176/729)(1-\nu)^2\) as \(\nu\to1\). E.g. at \(\nu=.533\) one can take \(D=3,\ \alpha<11/225\).

* [Aquila 2611.01251v1 §6 pp.9,12](https://hexagonmath.org/pdf/2611.01251v1#page=12) uses a linear compensated log-mark in the partial converse at ordinary exponent \(\gamma>1/2\); \(a_p=1-h/2\) there, not 0. Select \(h=1-\nu-\alpha\) for the comparison. Theorem 6 there gives an obstruction when h is sufficiently small relative to \(\min(1-\gamma,2\gamma-1)\), not a grant of full removal here. At ordinary exponent one half, [Theorem 3](https://hexagonmath.org/pdf/2611.01251v1#page=2) already reports cap below two up to strict twist .13. [Aquila 2611.00798v1 Theorem A](https://hexagonmath.org/pdf/2611.00798v1#page=3) adds a short Type II range at that ordinary level and reaches strict twist 4/15 with a bounded family. We do not add Type II or improve that .5-level range.
* [Ford 2005 pp.1665–66](https://ford126.web.illinois.edu/wwwpapers/asymsieve.pdf#page=3) has a tension between the global parity-bias statement and the following Hooley remark if d=1 is included. [2612.01296v1 §§5–5.1](https://hexagonmath.org/pdf/2612.01296v1#page=4) explicitly notes it; its Theorem A′ has all fixed ordinary levels below one and a moving signed exponent \(1/(7\log\log X)\), not this trade at fixed positive α. We use none of those assertions as inputs.
* The degree and cap come from the repository seat's count-mark idea. The weighted mark permits \(D>1.35/(1-\nu)\), without replacing a prime divisor repeated in a power expansion by a condition on its square. This paper only proves the indicated ordinary and signed tests; it does not assert every other feature of a count-based model transfers.

## 2. A rational certificate for the centering

Let \(S\) be the sum of the locations of a Poisson process on \((A,B]\) of intensity \(dt/t\). Equivalently use just the finite moments \(m_0=1\),
\[
 m_j=\sum_{i=1}^j {j-1\choose i-1}m_{j-i}\frac{B^i-A^i}{i}.
\]
Indeed the cumulants come from \(\log E e^{zS}=\int_A^B(e^{tz}-1)\,dt/t\). Write \(Q_D(u)=T_D(1-2u/D^2)\) for the Chebyshev polynomial, and \(c_D=E Q_D(S)\). Then
\[
 c_D=\sum_{j=0}^D\frac{(-4)^j m_j}{(2j)!}
       \prod_{i=1}^{j-1}(1-i^2/D^2)<-0.002 .                         \tag{2}
\]
The coefficients follow by the Chebyshev differential equation at 1. Here is an elementary sign certificate, avoiding any tail assumption on S outside the Chebyshev interval. For \(D=3,4,5\) the exact values are
\(-1649699/136687500,\ -1319603293/153600000000,\ -12405454120637/1907348632812500\), respectively. For \(D\ge6\) write \(P_5(z)\) for the terms up to 5 with \(1/D^2=z\). The rational calculation in weighted_check.py gives \(P_5(0)<-.0032,\ P'_5(z)<-.05\) for \(0\le z\le1/36\) (retain only the positive nonconstant terms of the derivative for an upper bound), and \(4^6m_6/12!<.00104\).

To justify the remainder at **all** \(S\ge0\), the higher terms as a whole cannot be estimated by Taylor on an unbounded interval. Instead use a bounded proxy with the same first D moments up to a vanishing error: let independent Bernoulli variables \(B_p\) have means \(1/p\) on \(X^{A/D^2}<p\le X^{B/D^2}\), but replace their joint law by sampling a single \(N\) uniformly in \((X,2X]\) and taking \(B_p=1_{p\mid N}\). Set \(S_X=D^2\sum B_p\log_X p\). For each \(j\le D\) the expansion into distinct primes has total rounding error \(O_D(X^{-1+B/D}\log^D X)=o(1)\), since each product of at most D primes is at most \(X^{B/D}\), each determined by its squarefree value and boundedly many assignments. Thus \(E S_X^j\to m_j\) by prime harmonic summation, or by the partition calculation in §3. Also \(0\le S_X\le D^2\log_X(2X)\); replacing it by \(\min(S_X,D^2)\) leaves the limiting moments unchanged. On \([0,D^2]\) the fifth Taylor remainder of \(Q_D\) at 0 has modulus at most \(4^6u^6/12!\), since \(\max_{[-1,1]}|T_D^{(6)}|\le T_D^{(6)}(1)\). The latter follows by iterating \(T_j'=j\sin(j\theta)/\sin\theta\) at \(x=\cos\theta\), a sum of cosines with nonnegative coefficients. Pass to the limit using only the first D moments. Thus \(c_D\le P_5(0)+4^6m_6/12!<-.002\). In particular no evaluation of the unbounded Poisson tail by a bounded polynomial approximation is being made.

## 3. Transfer to actual integers

For \(n>1\) put
\[
 U(n)=D^2\!\!\sum_{\substack{p\mid n\\ A<D^2\log_n p\le B}}\log_n p,\qquad
 F(n)=\frac{Q_D(U(n))-c_D}{1-c_D},\qquad a_n=1+\lambda(n)F(n).
\]
Use \(a_1=1\). Distinct prime divisors have total log-mass at most one, so \(|Q_D|\le1\) and \(|F|\le1\). On primes \(U=0\), so \(F=1\).

Expand \(U(n)^j\) for \(j\le D\) by partitions of the j labelled slots. A block of size i contributes weight \((D^2\log_n p)^i\) and just one condition \(p\mid n\); **distinct blocks have distinct primes**. Fix one tuple and let P be the product of its distinct primes, including \(P=1\) for the empty tuple. Its n-support in I is an interval by monotonicity, with total weight variation \(O_D(1)\); \(P\le(2X)^{B/D}\) when nonempty. For \(d\le X^\nu\), \([P,d]\ll X^{\nu+B/D}\). On multiples of this lcm, complete multiplicativity and the prime number theorem for λ give an error \(O_{D,\nu,J}(X/[P,d]\cdot(\log X)^{-J})\), by partial summation on this interval, including arbitrary endpoints. Over tuples \(\sum 1/[P,d]\ll_D1/d\): a new prime dividing d has \(O_D(1)\) choices since \(p>X^{A/D^2}\), and other primes cost bounded harmonic sums. This proves the ordinary assertion.

For the signed assertion \(d\le X^\alpha\), all chosen primes are prime to d. The λ-twist removes λ, while the μ-twist leaves \(\mu^2\). On multiples of \(dP\), replace 1 by density \(1/(dP)\) with \(O_D(1)\) error; for \(\mu^2\), the density is
\[
 c(d)\prod_{p\mid P}\frac1{p+1},\quad
 c(d)=\frac{\mu^2(d)}{\zeta(2)}\prod_{p\mid d}\frac1{p+1},
\]
with interval error \(O_D(\tau(dP)\sqrt{X/(dP)})\), by expanding square divisibility of the quotient and imposing its coprimality to \(dP\) (nonsquarefree d gives zero). Partial summation preserves both bounds. Since \(dP\ll X^{\alpha+B/D}\) with \(\alpha+B/D<1\), summing either error is power-saving relative to \(X/d\), using \(\tau(dP)=X^{o(1)}\) and the same bounded harmonic sum.

Under the resulting integral at each real \(x\in I\), each block of size i costs
\[
 \sum_{A<D^2\log_x p\le B}\frac{(D^2\log_x p)^i}{p}
 =\int_A^B t^i\,dt/t+O_{D,J}((\log X)^{-J})
\]
by the ordinary PNT with logarithmic savings. Replacing \(1/p\) by \(1/(p+1)\) and omitting collisions between blocks cost a power by \(\sum_{p>X^{A/D^2}}p^{-2}\). Summing partitions gives exactly \(m_j\), grouping by the block containing slot 1. Thus the polynomial and \(c_D\) cancel to arbitrary logarithmic order. For the uncentered signed condition, λ on multiples of d was handled above; μ on them is zero for nonsquarefree d, else reduce to \(\mu(m)1_{(m,d)=1}\) using the uniform Möbius PNT as in [LD19 (3)](../long-divisors/complement.md).

Reproduction: weighted_check.py uses exact rationals for the certificate, then tests actual \(D=3,\ X=65536\) tag expansion; 5709 primes, 23594 integers with a repeated power in the band, 266516 monomials with repeated slots. This is a countermodel to sufficiency of (1) alone, not a substitute for a true signed estimate at prime shift \(+2\).
