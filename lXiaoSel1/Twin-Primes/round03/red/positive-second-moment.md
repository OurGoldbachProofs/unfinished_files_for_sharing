# R3 red: an uncentered pair target suffices; what centering costs

Paper draft, not a proof of the input below. Let \(L=\log X,\ S=\mathfrak S_2\) in the [lead's normalization](../../round01/lead/B1-contract.md). At the .175 cutoff let \(q\) run over actual primes \(X^{.175}<q\le\sqrt{2X}\). Define the **true row**
\[
 \mathcal H_q=\{h:X<qh\le2X,\ h\ {\rm prime},\ h\ge q\}
 \ \dot\cup\ \{h=st:X<qst\le2X,\ q\le s\le t,\ s,t\ {\rm prime}\}.
\]
Here \(H_q=|\mathcal H_q|\) counts actual candidates, not all integers, a sieve mass or a model prediction. Each integer in \(E_2\cup E_3\) appears once by its smallest prime and the sorted remaining factors, including repeated primes. Omit empty rows in every denominator. Put \(T=\sum_q H_q=|E_2\cup E_3|\), \(Y_{qh}=\Lambda(qh+2)\), \(R_q=\sum_{h\in\mathcal H_q}Y_{qh}\), \(\bar y=\sum_q R_q/T\). The same calculation applies to any fixed positive-width subband with total mass \(\gg X/L\).

## Sufficient input needing no first-moment lower bound

It suffices on unbounded common scales to have the following **upper** bound on the raw off-diagonal ordered pair sum:
\[
 \mathcal U=\sum_{q:H_q>0}\frac1{H_q}
   \sum_{\substack{h,h'\in\mathcal H_q\\h\ne h'}} Y_{qh}Y_{qh'}
   \le 1.4884 S^2 T+o(T). \tag{U22}
\]
Indeed \(T\gg X/L\) already follows by taking \(X^{.18}<q\le X^{.19}\) and one prime \(h\in(X/q,2X/q]\), using the prime number theorem and \(\sum_{X^{.18}<q\le X^{.19}}1/q\to\log(19/18)>0\). In a single nonempty row the diagonal contribution after division by \(H_q\) is at most \(\log^2(2X+2)\), so
\[
 \mathcal D=\sum_q H_q^{-1}\sum_hY_{qh}^2
      \ll\sqrt X\,L^2=o(T).
\]
Cauchy–Schwarz yields
\[
 \bar y^2\le\frac1T\sum_q\frac{R_q^2}{H_q}
      =(\mathcal U+\mathcal D)/T.
\]
The nonnegative mean is therefore at most \((1.22+o(1))S\). Each prime hit contributes at least \(L\), and proper prime powers are nonnegative, hence
\(N(E_2\cup E_3)\le(1.22+o(1))ST/L\). In the [R2 .175 package](../../round02/lead/handoff.md) the remaining normalized margin is at least \(2.6479-1.22(2.155)=0.0188\) before \(o(1)\). This therefore suffices for infinitely many twins without needing an exact rate of 1.22 for each finite \(X\). The identical argument for the .156 package uses \(1.19^2=1.4161\); the two cutoffs must not be mixed.

## Cost of the moment, and why the raw upper bound is useful

With weights \(H_q/T\), put \(y_q=R_q/H_q\) and let \(V\) be the weighted variance of \(y_q\). The exact identity is
\[
 (\mathcal U+\mathcal D)/T=\bar y^2+V.
\]
Thus (U22) is **stronger** than the required first-moment upper bound: at a hypothetical \(\bar y=S\), it permits \(V\le .4884S^2+o(1)\); at \(\bar y=1.22S\) it effectively requires \(V=o(1)\). A conventional centered estimate around \(S\) that suffices by Cauchy is \(V+(\bar y-S)^2\le .0484 S^2+o(1)\), drastically more restrictive at the former mean and even excluding some low means that would help us. If this centered estimate holds, the triangle inequality for the weighted Euclidean norm implies the uncentered threshold, but not conversely. No first-moment lower bound is required in (U22). Analogously for the 1.19 budget the two variances at \(\bar y=S\) are \(0.4161S^2\) and \(0.0361S^2\).

One may also split the positive target into fixed row bands \(B\) of masses \(T_B\) and budget the nonnegative quantities as
\[
 \sum_B\sqrt{T_B(\mathcal U_B+\mathcal D_B)}\le (1.22+o(1))S T.
\]
This follows by applying Cauchy in each band; as a **sufficient condition** it is weaker than the global raw second-moment bound. If separate \(h\)-prime and \(h\)-semiprime rows are easier to estimate, treating them as two bands in this last formula avoids any mixed prime/semiprime cross term. It can lose the benefit of pooling different row variances; no theorem pays these local bounds here. Endpoint bands of negligible total hit mass can instead be bounded directly, without demanding a second moment there.

## Local correction

For fixed even primorial \(W\), define \(\Lambda_W(n)=\frac W{\phi(W)}1_{(n,W)=1}\) and \(S_W=2\prod_{2<\ell\mid W}(1-(\ell-1)^{-2})\), product over primes. Uniformly for \(q\) in a compact exponent band inside \((0,1/2)\) for prime \(h\), or \((0,1/3)\) for \(h=st,\ q\le s\le t\), one has
\[
 \sum_{h}\Lambda_W(qh+2)=S_W H_q+O_{W,A}(X/(qL^A)).
\]
For prime \(h\) use the fixed-modulus PNT on reduced classes; for \(h=st\) fix \(s\) and do the same for \(t\ge s\) in its actual interval, paying \(O_{W,A}(X/(qsL^A))\) by the endpoint errors and using a bounded reciprocal sum over \(s\). Endpoint rounding costs at most one per \(s\), absorbable here. Multiplication by \(q\) or \(qs\) permutes reduced classes. The fraction surviving at an odd \(\ell\mid W\) equals \((\ell-2)/(\ell-1)\); the factor at 2 is 1. This gives the displayed constant after the \(W/\phi(W)\) multiplier. The same proof gives an additive estimate near the upper boundary, but one need not use it at all for (U22). See [Maynard I (1.1)](https://arxiv.org/pdf/2006.06572#page=2) for the fixed-modulus prime-count input.

Replacing \(W\) by a larger fixed primorial \(W'\) on these **full true rows** changes the normalized local prediction by \(S_{W'}-S_W\le0\). Thus the easy residue bias in an arbitrary-coefficient counterexample is not automatically a positive obstruction after one fixes \(q,h\) to full prime classes. At fixed \(W\), \(S_W>S\), so a centered sufficient certificate must budget \(S_W-S\) rather than silently identifying the two numbers. Passing \(W\to\infty\) is a second limit after the fixed-\(W\) proof.

For completely unrestricted coefficients, take an odd prime \(\ell\nmid W\) and restrict \(q\equiv1,\ h\equiv-2\pmod\ell\) with both reduced modulo \(W\) and \(qh+2\) coprime to \(W\). Then \(qh+2\) is never prime at this scale. Its prime-power exceptions contribute only \(O_\ell(L^2)\) with unique sorted factorization. The negative discrepancy already disproves a two-sided uniform cancellation claim on such subweights. It is not a positive violation of the desired upper bound. For the positive failure of pure marginal inference, see [the separate synthetic construction](marginal-countermodel.md), which keeps the genuine \(q,h\) sets but explicitly does not keep the output prime predicate.

**Remaining input.** No estimate of (U22) or of the weaker band formula is claimed. Squaring moved the problem from a mean of a restricted sequence to simultaneous hits \(qh+2,qh'+2\) with shared prime \(q\); it did not create the required saving.
