## CORRECTED PASS — restricted scope

The arithmetic encoding and the conditional analytic-uniformity use are sound after the following corrections. This does not assess the separate multiplicity/ordered-coefficient identity or prove an all-policy theorem.

### 1. Arithmetic encoding

Let \(\mathcal A_N\) be the finite set of tuples permitted by the fixed source interval restrictions, not necessarily all primes in the broad range. All cuts and equality clusters should be defined using only \(\mathcal A_N\). If an interval restriction is itself one of the policy walls, it is encoded by the same construction; otherwise it remains part of the underlying summation restriction.

For
\[
R=\prod_i p_i^{k_i},\qquad K=\sum_i|k_i|,\qquad B=\frac{19}{96}K,
\]
negative exponents and cancellation cause no problem: the reduced numerator divides the product of the positive-exponent factors, and similarly for the denominator. Thus both are at most \(N^B\). If \(R=a/b\ne R'=a'/b'\), then
\[
|R-R'|\ge \frac1{bb'}\ge N^{-2B}.
\]
Moreover \(N^{-B}\le R,R'\le N^B\). Assuming \(R'>R\),
\[
\log R'-\log R
=\log\!\left(1+\frac{R'-R}{R}\right)
\ge \frac{R'-R}{R'}
\ge N^{-3B}.
\]
So the claimed \(N^{-3B}\) logarithmic separation is valid, including arbitrary cancellation and repeated factors. When \(K=0\), all products equal \(1\), so there are no distinct products to separate.

The floor estimate is correct for negative as well as positive slopes:
\[
H\log R-J<s(\mathbf p)\le H\log R.
\]
Consequently every equal-product score set lies in an interval of length \(J\), while distinct product clusters are separated because
\[
H|\log R-\log R'|\gg N^2>J
\]
for large \(N\). Equal rational products may therefore have distinct scores, but no score from another rational product enters their cluster.

A fixed translation should be stated explicitly. Since
\[
|s|\le HB\log N+J,
\]
put
\[
M=\left\lceil HB\log N+J\right\rceil,\qquad \tau=M.
\]
Then \(0\le s+\tau\le 2M<L=\lceil N^{3B+4}\rceil\) after the stated finite small-\(N\) enlargement. Thus no translated score wraps, and \(\tau\) is independent of the tuple and threshold. Its character contributes only a scalar root of unity, which is harmless in the subsequent factorization.

The cut rule needs the usual outer cases. If \(T\) is not attainable, use the gap between adjacent clusters when one exists; if \(T\) is below every attainable product or above every attainable product, use the empty or full cyclic interval. This also handles \(K=0\): there is one score, and a constant wall is represented by an empty/full interval, equivalently by its zero mode alone. If \(T=R_0\), bracketing the entire equal-product cluster gives the strict and non-strict masks exactly. Equality itself is the union of singleton intervals for the actual scores in that cluster. Hence arbitrary proximity of \(T\) to an attainable rational does not affect \(H,L\), or any uniform bound.

### 2. Fourier bound and finite policies

The displayed nonzero-frequency estimate in the candidate is missing a factor \(2\). For a cyclic interval,
\[
\widehat{1_I}(h)
=\frac1L\sum_{s\in I}e^{-2\pi ihs/L},
\]
and the geometric-series numerator has modulus at most \(2\). The correct bound is
\[
|\widehat{1_I}(h)|
\le \frac{2}{L|1-e^{-2\pi ih/L}|},\qquad h\ne0.
\]
For example, the candidate’s bound without \(2\) is already false for a singleton when \(L\) is even and \(h=L/2\). Nevertheless,
\[
\sum_{h\bmod L}|\widehat{1_I}(h)|
\le 1+\frac{2}{L}\sum_{h=1}^{L-1}
 \frac1{|1-e^{-2\pi ih/L}|}
\ll \log L\ll\log N,
\]
using symmetry and \(\sin(\pi h/L)\gg \min(h,L-h)/L\). Thus the omission does not change the polylogarithmic norm conclusion.

Multiplication, complementation, and disjunction preserve the absolute Fourier norm bound submultiplicatively. For a fixed policy, finitely many wall, order, and equality expansions therefore give
\[
\sum_\nu |c_\nu|\le(\log N)^{C_{\mathcal P}},
\]
with \(C_{\mathcal P}\) independent of the cut and its Diophantine distance. The number of modes is polynomial, and representatives may be chosen with \(|h|\le L/2\), so the logarithmic phase coefficient is at most of order \(H=N^{3B+O(1)}\), uniformly in the fixed policy.

### 3. Conditional analytic use

Taking the separately authenticated occurrence/provenance factorization as a premise, each translated mode factors into three modulus sequences. The translation contributes only a scalar phase. A Fourier coefficient \(c_\nu\) depending on the threshold can be normalized into one group, leaving its scalar modulus outside and a one-bounded phase inside. Thus threshold dependence enters only through uniformly bounded scalar twists; no lower bound involving the threshold is used.

The required analytic hypothesis is exactly that the local medium estimate be uniform in the resulting \(N\)-, mode-, cut-, and provenance-dependent one-bounded sequences, and that it be applied modewise before summing. Under that hypothesis, the Fourier norm is absorbed by increasing the logarithmic saving, and no polynomial logarithmic phase is inserted into \(\alpha\) or an original smooth weight.

There is one necessary wording qualification concerning a physical divisor-bound \(\beta\). If the third factor is actually \(\beta(q_3)\gamma_{h,3}(q_3)\), that whole factor is not one-bounded. The invoked local estimate must therefore include the authenticated divisor-bound slot and remain valid after multiplication by the arbitrary root. Uniformity over one-bounded sequences alone would not suffice. The candidate’s opening invokes the source divisor-bound hypothesis, so this is compatible with its conditional scope, but that hypothesis must remain part of the premise.

Finally, for an arbitrary real \(\lambda-c\), the cut is existentially well-defined but need not be effectively computable: deciding equality or order against the finite list of rational products can encode a noncomputable real comparison. The Fourier coefficients are therefore not necessarily algorithmically obtainable. No effective-construction claim should be read into the result.
