# A paired quadratic test for the two macro classes

**Supplement to [excess-clip](excess-clip.md).** Keep its notation, including K for the fixed external band count. We can take \(n\ge K+1\) and
\[
                             n>10.295(K-1)                            \tag{1}
\]
under the same analytic inputs, with the same conclusion. Under a further rectangle input admitting \(k\to16/5,\ D\to1\) we can instead take \(n>5.154(K-1)\). These bounds do not evaluate K. We do not combine two separate refunds; the calculation below replaces the scalar second moment after clipping the positive tail.

## 1. Finite inequality, with an exact rational certificate

Set \(\lambda=.19,\ C=1.18031\). For \(u_i\in[0,1]\) and \(0\le z_i\le u_i(1-u_{i+1})\) read indices cyclically. Then
\[
 Q_\lambda(z):=\sum z_i^2-2\lambda(z_4z_1+z_2z_3)
        \ \ge\ (1-\lambda)/4+C\big(\sum z_i-1\big).                    \tag{2}
\]
The claim concerns one **fixed pairing** of adjacent edges. No optimality is asserted. By [SQ §1](second-price.md) we may change the u's to obtain equality in **all four capacities**, even though the objective contains cross terms.

Here are the certificate details for [paired_price.py](../../round21/repository/paired_price.py). At \(|v_i|=|u_i-1/2|\le1/64\) put \(g_i=z_i-1/4=(v_i-v_{i+1})/2-v_iv_{i+1}\). The difference in (2) is
\[
          Q_\lambda(g)+(C-(1-\lambda)/2)\sum v_iv_{i+1}.
\]
Use \(Q_\lambda(g)\ge(1-\lambda)\sum g_i^2\). In the last sum the quadratic contribution is \((\sum v_i^2-\sum v_i v_{i+1})/2\), cubic loss at most \(2\sum v_i^2/64\), and the quartic is nonnegative. As \(C>1-\lambda\), the difference is at least
\[
             ((1-\lambda)(3/2-2/64)-C)\sum v_i^2\ge0 .
\]

Elsewhere subdivide the unit cube into equal dyadic boxes until certified. Let \(P/Q=\lambda,\ K_0/Q=C,\ Q=10^5\) and on an axis use the interval \([a/d,(a+1)/d]\). In the degree-two Bernstein basis denote the coefficient numerators for the coordinate and its square by \(u,h\) with denominators \(2d,d^2\) respectively. Their three choices are
\[
              (2a,a^2),\quad(2a+1,a(a+1)),\quad(2a+2,(a+1)^2).
\]
For the complement take \(v,g\) from the same list at \(d-1-a\) in reverse order. For the coordinate times its complement the numerator is \(o=du-2h\) at denominator \(2d^2\). At indices on three consecutive axes numbered locally \(0,1,2\), with the middle one odd in the four-cycle, the two paired edges contribute the following to the coefficients of the difference after scaling by \(4Qd^4\):
\[
 4Q(h_0g_1+h_1g_2)-K_0d^2(u_0v_1+u_1v_2)-P u_0 o_1 v_2.
\]
Sum this twice and add \((4K_0-Q+P)d^4\). The minimum over the two odd indices separates when the even ones are fixed. Nonnegative coefficients suffice by nonnegativity and partition of unity of the Bernstein basis. The exact script certifies all boxes using **147 splits, 2192 polynomial leaves and 14 central leaves**. A depth guard fails rather than accepting an uncertified box.

## 2. Upper bound retaining the class pairing

For a fixed full small sign vector pair the two scores \(F_+,F_-\) for the two macro residue classes, each already averaged over its own full macro class. They are not assigned independent small primes. Set
\[
                 q_\lambda(u,v)=(u^2+v^2)/2-\lambda uv.
\]
This is a positive definite quadratic form with \(q_\lambda(D,D)=(1-\lambda)D^2\). In particular the orthogonal product-space proof of [low-omega (2)](../../round46/repository/low-omega.md) applies to the vector in this inner product (or to its sum and difference coordinates separately). The K-slot averages still converge to the constant vector in squared mean, by the two scalar estimates. By (2) of [excess-clip](excess-clip.md) on each macro class and nonnegativity of the product, the original expected quadratic form is at most \(kD+O(1/R_0)+o(1)\).

When the missing small axis i retains one sign and its value is averaged out, the two macro scores are on the two edges meeting that small cell. In the cyclic indexing of [CC §4](finite-interfaces.md) these are edges 4 and 1, or 2 and 3 for the other small sign. Write \(z_j\) now for the **actual full normalized** four counts, before dividing by k. Average over the sign vector, including the equally likely two signs at i, and over i. Multiplying by \(L_i/L=1+o(1)\) as in low-omega, one obtains
\[
 \mathbb E Q_\lambda(z)/4
 \le (1-\lambda)D^2
   +\frac{K-1}{n}\{kD-(1-\lambda)D^2\}
   +O(1/R_0)+o(1).                                                     \tag{3}
\]
This pairing, unlike comparing counts at independent small inputs, is literal: for the two macro classes the same micro tuple was used before applying the averaging projection.

## 3. Consequence of (2)

Assume for contradiction the small-exception hypothesis of low-omega (3) with threshold \(\lambda_0\) (not the fixed .19 above). Use the clipped vector defined there: off exceptional samples subtract \(4\lambda_0+k/(R_0-2)+o(1)\) from each count, taking positive parts and dividing by k; on exceptional samples set all four entries to zero. It is eligible for (2). The entries of z are bounded by \(4+o(1)\), and the exceptional probability is at most \(\lambda_0\), so the correction costs \(O(\lambda_0+1/R_0)+o(1)\) also for each cross term. Using the full mean D, (2) implies
\[
  \mathbb E Q_\lambda(z)/4
      \ge kCD+\frac{k^2}4\big((1-\lambda)/4-C\big)
                      -O(\lambda_0+1/R_0)-o(1).                       \tag{4}
\]
At \(D=1,k=18/5\) the right side without errors exceeds \(1-\lambda\) by exactly \(677529/2500000\). The available excess coefficient \(k-1+\lambda\) divided by this gap is \(10.2947623\ldots\) up to rounding, strictly below 10.295. At \(D=1,k=16/5\) the corresponding gap is \(144937/312500\), giving \(5.153102\) as a strict upper estimate. Choose the analytic parameters with fixed slack and then the finite tolerances as in excess-clip. The contradiction proves (1), or the conditional alternative for the second price. The finite certificate for (2) does not certify either external distribution input.
