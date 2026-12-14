# R97y.2 · A global numerical upper bound for exactly the composite-modulus sum

Same fixed h, X, H, \(B_X,M_X,U_X,f,g,z,\mathcal K_f\) as
[R97y §1](deconvolve.md). With the same analytic inputs, separately for each sign,
\[
 \boxed{\limsup_X(M_X+B_X)\le5.3721869580514487 .}                \tag{1}
\]
In particular this bounds \(M_X\) itself. This is not the needed estimate.
Compare the sufficient condition \(\liminf_X M_X\le2.17586184757\).
The gap between the two **rounded thresholds** is \(\approx3.19632511\),
not a lower bound for any error or a claim that the true value attains either
threshold. Nor may one subtract separate upper bounds from the two sides.

Here is the price without a prime-count heuristic. Set \(I_*=\int_0^1g^2\),
\(K=3.243310\). Since \(R(n)=1\) on primes and every odd composite term is
nonpositive,
\[
 U_X+B_X\ \le\ [1_{\Omega(n)\ {\rm even}}R(n)^2],\qquad
 \limsup_X[1_{\Omega(n)\ {\rm even}}R(n)^2]\le K I_*/2 .         \tag{2}
\]
The exact decomposition here uses multiplicity; prime squares and all other
repeated factors have vanishing square mass by [R97r §§2–3](smooth.md)
and [R97o §2](jumps.md). For the second inequality first fix the order j and
put all prime exponents above a fixed small \(\epsilon>0\). Transfer on
fixed ordered boxes with the true extra factor \(P(n+h)\), then approximate
the bounded continuous square on this compact set:

* At \(j\ge4\) the least prime exponent is at most \(1/4+o(1)\);
  use the small-axis argument of [LD12 §3 (6)](../../round89/long-divisors/riesz.md)
  and [LD11 §3](../../round89/long-divisors/odd.md). The same small-axis
  proof works for **two** primes when the smaller exponent is at most .30:
  it is the genuine SW prime, the other axis a single prime of multiplicity
  one. At fixed \(\epsilon\), removing common prime factors with the sieve
  moduli costs \(O(X^{-\epsilon}L^{O(1)})\) in the normalized model as
  in that proof.
* At \(j=2\) with smaller exponent above .30 use the **separate**
  [R76c §1](../../round76/correlation/cap.md) bound (1), both factors above
  \(X^{.265}\). In particular from \(1/3\) through \(1/2\) this uses its
  double HB3 argument, with the [R19 §§2–4](../../round19/lead/balanced-axis.md)
  two-long-axis case; no medium-axis hypothesis on a balanced prime is used.
  The split at .30 can be covered inside the overlap of the two ranges and
  then shrunk. There is no extra factor 2 on sorted pairs.

Thus every fixed order used has limsup at most K times
\(\int |T_y g|^2d\mu_j^1\) on the corresponding ordinary simplex, after
exhausting the lower cutoff as in R97r. Pass through finitely many orders
before removing the tail by \(E_J^+\to0\) there. This does not assume a
uniform-in-j box constant. By [R97m §3 (4)](moment.md), polarization against
the reflected g gives zero signed sum because the support lies below .48.
The even orders sum to exactly \(I_*/2\) in the ordinary integral, proving
(2). No transport of an odd lower bound is needed.

Use **py -3 -B price97.py** here. The directed recurrence and the
convolution price are those of [R97y §5](deconvolve.md). Before smoothing,
sum the squares of the 4,800 upper slopes, divide by 10,000 and the square
of the lower final ordinate; this gives \(I_0\le2.0978737632643236\).
By Jensen as in R97r §2, with \(\delta=10^{-12}\),
\[
 I_*\le I_0+\frac{25\delta}{2(1-5\delta/2)^2}
 \le 2.0978737632768236,\qquad
 \mathcal K_f(.5)\le1.9701594804647714 .
\]
All operations use unrounded rationals through the final upper roundings:
\(K I_*/2\le3.4020274775866773\), and adding the convolution gives
(1) by \(M_X=U_X+\mathcal K_f(.5)+o(1)\). This is a bound for the combined
long sum **after** deconvolution, not a sum of the absolute long terms.
