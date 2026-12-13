# MX · Sharp local dependence for a pair and a shared multiplier

**Standalone finite theorem.** For \(m\ge2\), choose a residue pair \((h,b)\) modulo m uniformly among those with
\[
       \gcd(bh(h+2)(bh+2)(b(h+2)-2),m)=1.
\]
Use the induced marginal laws on h and b, **not** uniform marginals on their supports. Find the least nonnegative constant \(c(m)\) such that for all real functions f and g
\[
 |\operatorname{Cov}(f(h),g(b))|\le c(m)
       \sqrt{\operatorname{Var}f(h)\operatorname{Var}g(b)}.               \tag{1}
\]
Determine when the uniform constant over all m is attained. This is a local obstruction calculation for the [common-multiplier questions](common-multiplier.md), not a decorrelation inequality for the genuine integers with growing cutoffs.

## 1. Prime moduli

Write T for conditional averaging from functions of h to functions of b, and \(T^*\) for averaging in the other direction. They are adjoints for the probability inner products by expanding the same sum over admissible pairs. Constants are preserved. The optimal squared constant in (1) is the largest eigenvalue of \(T^*T\) on the centered row space (zero for a trivial space), by Cauchy and the spectral theorem. When positive this value is attained by a centered eigenfunction f and \(g=Tf\).

At 2 or 3 there is only one allowed pair. For a prime \(p\ge5\) the rows are \(h\ne0,-2\) and the columns \(b\ne0\). Use the coordinate \(x=-2/h\) on the rows; x ranges over \(b\ne0,1\). The two excluded columns are precisely
\[
                          x,\quad x/(x-1).
\]
The latter map is an involution with one fixed point 2. Thus one row, \(h=-1\), excludes just column 2. The other \(p-3\) rows form \(d=(p-3)/2\) pairs, and each pair excludes exactly the associated two-column block. Column 1 is always allowed. The two row degrees are \(p-2,p-3\); column degrees for 1, 2 and a paired column are \(p-2,p-3,p-4\).

Row differences inside pairs have eigenvalue zero. A function constant on each pair, of values \(f_i\) summing to zero over the d pairs and zero at the special row, has \(Tf=0\) in columns 1 and 2 and \(Tf=-2f_i/(p-4)\) in the ith pair of columns. Averaging back gives the eigenvalue
\[
                         \frac4{(p-3)(p-4)}                             \tag{2}
\]
with multiplicity \(d-1\), hence **absent at p=5**.

On the remaining two-dimensional space, the row-special versus ordinary-row partition is preserved. In the two-step row transition, the probability of ending at the special row from that row itself, and from any ordinary row respectively, is
\[
 a=\frac1{(p-2)^2}+\frac{p-3}{(p-2)(p-4)},\qquad
 b_*=\frac1{(p-3)(p-2)}+\frac{p-5}{(p-3)(p-4)} .
\]
Indeed column 2 cannot lead to the special row, and column 1 and every paired column admitted at the first step can. The two eigenvalues are 1 and
\[
              a-b_*=\frac{p^2-4p+6}{(p-2)^2(p-3)(p-4)} .               \tag{3}
\]
This exhausts the dimensions. At 5, (3) is \(11/18\); for \(p\ge7\) the larger nonconstant eigenvalue is (2), at most \(1/3\).

## 2. Powers and products

All conditions at \(p^e\) involve residues only modulo p. Conditional on an admissible base pair the two lifts are independent uniform lifts. This adds only zero eigenvalues off the lifted row space. The Chinese remainder theorem makes the global edge law the product of the prime-power laws. In tensor products of local row eigenbases the two-step eigenvalues multiply. The all-constant factor gives 1; the largest remaining one is the largest local centered value because every eigenvalue lies in \([0,1]\) and one may take a nonconstant eigenfunction in just one coordinate.

Consequently
\[
 c(m)^2=
 \begin{cases}
 11/18,&5\mid m,\\
 4/((p-3)(p-4)),&5\nmid m,\quad p=\min\{q\ge7:q\text{ prime},\ q\mid m\},\\
 0,&m=2^i3^j.
 \end{cases}
\]
In particular the optimal uniform constant is \(\sqrt{11/18}\), attained in positive variances precisely on moduli divisible by 5. There a centered indicator of \(h=-1\bmod5\), together with its conditional mean given b, is an explicit attaining pair. This is also a warning against replacing the shared multiplier by independent local outputs. The normalized root count and its first two moments are [computed separately](common-multiplier.md#3-the-local-product-and-why-the-diagonal-is-separate); a maximal covariance is not one of those moments.
