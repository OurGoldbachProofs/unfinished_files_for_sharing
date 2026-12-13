# R13 | Simultaneous saturation of the Hua–Pan smooth two-kernel tests

**Model calculation.** This uses [cycle-cap](cycle-cap.md), not a
transfer to integers. It explains why the particular *shifted*
matrix in [Hua–Pan §5](../sieve/hua-pan.md) can have a negative determinant
even after including the natural mixed and full-factor tests. All limits
here are in the model parameter \(\sigma\downarrow0\). No exchange of
that limit with an integer asymptotic is made.

## 1. A scalar moment identity, self-contained

Write \(P_\sigma\) for the unnormalized partition measure of
[cycle-witness (1)](cycle-witness.md). If f is continuously differentiable
on \([0,\infty)\) and supported in \([0,.55]\), define
\[
 F_f(U)=\sum_{I\subseteq U}(-1)^{|I|}
                    f\!\left(\sum_{i\in I}u_i\right).
\]
Subsets are of indexed parts. We claim
\[
                \int F_f\,dP_\sigma\longrightarrow -f'(0).        \tag{1}
\]

Here are details for the normalization and the error. On the positive
half-line put \(a(x)=1_{x\ge1}/x\). In additive convolution write
\[
 \delta_0+w=\sum_{k\ge0}a^{*k}/k!,\qquad
 \delta_0+r=\sum_{k\ge0}(-1)^k a^{*k}/k!.
\]
These are locally finite sums; the empty convolution is a unit atom
at zero. Multiplying by the coordinate x inside each convolution,
and using \(x a(x)=1_{x\ge1}\), gives for \(x>1\)
\[
 x w(x)=1+\int_0^{x-1}w(t)\,dt,\qquad
 x r(x)=-\rho(x-1),\qquad \rho(x)=1+\int_0^x r(t)\,dt .
\]
In particular \(\rho=1\) on \([0,1]\) and
\(x\rho(x)=\int_{x-1}^x\rho(t)\,dt\) for \(x\ge1\), by differentiation
and equality at one. A first zero would contradict the last identity;
thus \(\rho>0\), it is decreasing from 1 onwards, and
\(\rho(x)\le \rho(x-1)/x\). In particular \(\rho\) has a factorial
tail and \(J=\int_0^\infty\rho>0\) is finite.

Also \(w(x)=1/x\) on \((1,2)\) and for \(x>2\)
\(xw'(x)=w(x-1)-w(x)\). For integers \(j\ge2\), the sup norm of the
derivative on \((j,j+1)\) satisfies
\(D_j\le\max(D_{j-1},D_j)/j\) by integrating on \([x-1,x]\).
These suprema are finite by the displayed recurrence and local
boundedness; w is continuous at the internal integer knots above 1.
Thus \(D_j\le D_{j-1}/j\). It follows that w tends to a constant B
with factorial error. Finally the two convolution exponentials are
inverses, so convolving their product with \(1_{[0,\infty)}\) gives
\(\rho+w*\rho=1\). By dominated convergence \(BJ=1\).
No numerical evaluation of B or J is needed.

Splitting each partition into the selected and unselected blocks in
(1) now gives the exact expression
\[
 \int f(t)\left(\delta_0(dt)+\frac1\sigma r(t/\sigma)dt\right)
                         \frac1\sigma w((1-t)/\sigma).
\]
Indeed the binomial coefficient splits \(1/k!\) into the two factorial
denominators; the unselected mass is at least .45 and has no empty
atom. The signed selected measure has total variation at most 2 since
\(\rho\) decreases to zero. Thus replace the last factor by \(B/\sigma\)
with \(o(1)\) error by factorial decay. Integration by parts cancels
the selected empty atom, leaving
\[
            -B\int_0^\infty f'(\sigma x)\rho(x)\,dx+o(1)
                 \longrightarrow -f'(0)
\]
by \(BJ=1\). This proves (1).

## 2. Actual shape of the shifted test in the model

Take any fixed smooth \(\chi=1\) through .48 and 0 from .49.
Set \(M=F_\chi,\ K=F_{-t\chi(t)}\). The vector of P-integrals
is \(a=(o(1),1+o(1))^\top\) by (1), and the vector of evaluations
at \(\mathfrak p=(1)\) is exactly \(v=(1,0)^\top\).
Write \(T(U)=(M(U),K(U))^\top\). Under the nonnegative measure
\(\nu_t\) of [cycle-cap (1)](cycle-cap.md), the full two-axis integral
of \(T(U)T(U')^\top\) is exactly \(aa^\top\). The mixed products
with a prime test have integrals \(av^\top,va^\top\). Consequently
on pairs of nonsingleton configurations the integral is
\[
       aa^\top-av^\top-va^\top+(1+t)vv^\top
             =\begin{pmatrix}1+t&-1\\-1&1\end{pmatrix}+o(1).
\]
Every value \(1+t\in[0,2]\), in particular zero, is compatible with
these moments. The construction works **simultaneously** for all
such smooth tests, not just for one choice of \(\chi\). More generally
one axis can be tested by any bounded function of its whole
configuration for each fixed \(\sigma\); the other must remain a
linear selection statistic up to .55. A product of two cutoff
statistics on **one** axis need not stay in that class. This is
a reason to look for complement-sensitive data or additional signed
arithmetic information, not evidence against twin primes.
