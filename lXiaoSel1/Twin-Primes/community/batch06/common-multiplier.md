# One common multiplier, not two independent ones

**Two open questions SD, SA.** Sections 2–5 give a paper reduction, unconditional moment ceilings and local calculations. They do **not** establish either requested threshold. No simultaneous-extension law is assumed.

## 1. Two positive measurements

Use integers \(X\to\infty,\ L=\log X,\ \ell=\log L\). Let
\[
 z=e^{L^{1/8}},\quad y=e^{L^{1/4}},\quad B_*=\exp(L^{1/4}\ell^2),\quad
 \mathcal B=\{1<b\le B_*:\ p\mid b\Rightarrow z<p\le y\}.
\]
Here b is integral, p prime; \(\Omega\) counts prime factors with multiplicity. Define \(w_b=16^{-\Omega(b)}/b,\ W=\sum_{\mathcal B}w_b,\ \pi_b=w_b/W\). For an integer \(X<h\le2X\) take \(U(h,b)=1\) precisely when the **four** positive integers
\[
                  h,\quad h+2,\quad bh+2,\quad b(h+2)-2                   \tag{1}
\]
all have least prime factor strictly greater than \(X^{53/200}\). Otherwise \(U=0\). In every sum use this same b on both sides.

* **SD (open).** Does the upper limit of
\[
             D_X=\frac{L^4}{XW}\sum_{h,b}w_b\,U(h,b)
\]
stay at most **115**?
* **SA (open).** Is the upper limit of
\[
       A_X=\frac{L^4}{XW}\sum_{h,b}
       \frac{U(h,b)}{b}\,4^{-\Omega(bh)-\Omega(b(h+2))}
\]
at least **1.9**?

The divisor W and the power-four normalization are identical. No singular series is built into either score. There is no sign, primality or count threshold in the definitions of the two samples. Their difference is **not** measurable by a product of the separate b averages in [R25](../../round25/correlation/rough-only-bridge.md). If both last signs in (1) were equal, reduction modulo 3 would already make the sample empty: \(h\equiv-1\pmod3\) and b is a unit. With the indicated opposite signs one needs \(b\equiv1\pmod3\). At b=1 the two extra forms repeat the original pair, and the intended dimension is lost. This is why 1 is explicitly excluded.

## 2. What joint success would actually prove

Write \(R(h)=\sum_b\pi_b U(h,b)\) and let \(N_2(X)\) count h in the dyad with both h and \(h+2\) prime. Complete additivity gives exactly
\[
 A_X-D_X/64=\frac{L^4}{X}\sum_h R(h)
              \big(4^{-\Omega(h)-\Omega(h+2)}-1/64\big).
\]
Only two primes give a positive summand, then with multiplier \(3/64\). We prove in §§3–5
\[
    \limsup D_X<1912,\qquad
    \limsup\frac{L^6}{X}\sum_h R(h)^2 <46425\cdot18.6 .                 \tag{2}
\]
Consequently Cauchy gives
\[
 \limsup\frac{L^2 N_2(X)}X\ \ge\
 \frac{(64/3)^2\big(\limsup(A_X-D_X/64)\big)_+^2}{46425\cdot18.6}.
\]
If SD and SA hold, take a subsequence approaching the *upper* limit of A; the upper bound on D holds eventually there with arbitrary slack. The right side is then at least \((11/5)^2/(46425\cdot18.6)>5.6\cdot10^{-6}\). This is a **conditional** dyadic positive-density conclusion, not merely a statement about the multiplier-weighted total. More generally any simultaneous price \(A_{\rm lower}>D_{\rm upper}/64\) suffices. In particular (2) alone fails to give that comparison, even with SA added.

## 3. The local product and why the diagonal is separate

Use k=1 or 2 independent copies of b under \(\pi\), for the first and second moments respectively; each copy appears on both its own extensions. For k=2 remove \(b=c\). It costs at most \(X\sum_b\pi_b^2\le X/(zW)=o(X/L^6)\). Use \(s=2+2k\) forms from (1) with the first two forms listed just once. For each prime p let \(\nu(p)\) count the forbidden h residues. Put
\[
             \mathfrak S(\boldsymbol b)=\prod_p\frac{1-\nu(p)/p}{(1-1/p)^s}.
\]
When any local factor vanishes the actual count is zero for all sufficiently large X, since then \(p\le s\). Outside primes dividing
\[
 2b(b-1)(b-2)\quad\text{or, with two copies,}\quad
 2b(b-1)(b-2)c(c-1)(c-2)(b-c)(bc-b-c),
\]
the number of roots is s. This follows by comparing \(0,-2,-2/b,-2+2/b\) and their c analogues. The displayed integers are nonzero for distinct b,c in the window. Denote their absolute values by J. We have \(\log J=O(L^{1/4}\ell^2)\) uniformly.

For fixed p, average over uniform h and k independent uniform *units* for the multipliers. At odd p, given the first two avoidances there is one exceptional \(h=-1\), with \(p-2\) possible b values, and \(p-3\) other h values with \(p-3\) choices each. At 2 the survival probability is \(1/2\). Thus the expected factor is
\[
 \sigma_{s,2}=2^{s-1},\qquad
 \sigma_{s,p}=\frac{(p-2)^k+(p-3)^{k+1}}{p(p-1)^k(1-1/p)^s}\quad(p>2).
\]
Use \(\mathfrak S_s=\prod_p\sigma_{s,p}\). Conditional on h the two copies are independent in this finite calculation; unconditionally they are not. For example, writing \(\sigma_{2,p}=(1-2/p)/(1-1/p)^2\) for odd p, the ratio \(\sigma_{2,p}\sigma_{6,p}/\sigma_{4,p}^2=1+(p-3)/(p^2-5p+7)^2\) is greater than one for \(p\ge5\). Replacing the sixth product by a square of fourth products gives the wrong normalization.

## 4. Average singular series over actual weighted window products

We prove that the \(\prod\pi\)-average of \(\mathfrak S(\boldsymbol b)\) off the diagonal, without renormalizing, tends to \(\mathfrak S_s\). Only the usual prime number theorem in **fixed** progressions, prime Mertens and an elementary one-dimensional upper sieve are needed here. This is not a claim about simultaneous roughness at a fixed-power bound.

Let \(\lambda=1/16,\ M=\log y/\log z\). The unrestricted harmonic product is
\(\prod_{z<p\le y}(1-\lambda/p)^{-1}\sim M^\lambda\).
Its tail above \(B_*\) is \(O(M^\lambda e^{-\ell^2})\) by inserting \((b/B_*)^{1/\log y}\), using \(\sum_{p\le y}(p^{1/\log y}-1)/p=O(1)\) by partial summation. Hence \(W\sim M^\lambda\) even after removing 1.

Two useful consequences are:
\[
 \begin{split}
 \Pr_\pi(b\equiv a\bmod d)&\longrightarrow 1/\varphi(d)
           &&\text{for fixed d and reduced a},\\
 \Pr_\pi(b\equiv a\bmod d)&\ll 1/\varphi(d)+1/z
           &&(1\le d\le e^{\ell^2},\ (a,d)=1).                    \tag{3}
 \end{split}
\]
For a proof, discard repeated prime factors at relative cost \(O(\sum_{p>z}p^{-2})=O(1/z)\). In a fixed positive factor count j the unrestricted squarefree weight is the product of j prime harmonic measures, with ordering factor \(\lambda^j/j!\), restricted to distinct primes. Allowing repeats in these ordered products has the same total relative cost by the exponential series (mark two equal indices). The unrestricted positive-count total divided by W tends to one. For an **upper** bound it is legitimate to omit the size cutoff first. For the **limit** its negligible cost was shown above. Fix all coordinates but one: a product in a prescribed unit class then prescribes one unit class for the remaining prime. Its harmonic distribution is asymptotically uniform for fixed d and bounded by \(O(1/\varphi(d))\) in the stated growing range. These estimates are uniform in j since only one coordinate is used and the modulus is coprime to every window prime.

For the latter upper bound, on a dyad \((R,2R]\), \(R\ge z/2\), we have \(d\le R^{.1}\) eventually. In one reduced class sieve the progression by primes up to \(R^{.2}\) not dividing d. The Selberg square with divisor cutoff \(Q=R^{.2}\) has denominator
\(\sum_{n\le Q,(n,d)=1}\mu^2(n)/\varphi(n)\ge\sum_{m\le Q,(m,d)=1}1/m\ge(\varphi(d)/d)\log Q\).
The first inequality groups by the radical of m, the second restores all primes of d by an Euler product. The rounding cost \(R^{.4+o(1)}\) is negligible. Thus the prime count is \(O(R/(\varphi(d)\log R))\); summing dyadically gives the claimed bound after division by the prime harmonic mass \(\sim\log M\).

For a fixed constant C, the products
\(\prod_{p\mid J}(1+C/p)\)
over distinct b,c have bounded means, and the contribution from primes larger than a cutoff Y to the excess over 1 tends to zero in mean as \(Y\to\infty\) after X. Here are details for the uniformity. The primes \(p>L\) cost \(1+o(1)\) by the bound on \(\log J\). Expand the squarefree factors for \(p\le L\). In the two-copy case treat \(c(c-1)(c-2)\) separately and condition on c for the product \(b(b-1)(b-2)(b-c)(bc-b-c)\). The latter has at most five roots modulo any prime; if \(c=1\bmod p\) the last factor is the constant \(-1\). For either product the tail of the expansion at \(d>e^{\ell^2}\) is bounded uniformly by
\[
 e^{-\ell}\prod_{p\le L}(1+C p^{-1+1/\ell})=o(1).
\]
For smaller d, CRT and (3) bound the expectation by the convergent sum \(\sum_{d\,{\rm sqfree}}(5C)^{\omega(d)}/(d\varphi(d))\), plus an error \(O(z^{-1}\ell^{O_C(1)})\) using the finite harmonic Euler product. The part with any prime \(>Y\) tends to zero by the same convergence. Use this conditional estimate first, and then the one for c. Repeated primes between these two products may be overcounted for an upper bound. For the tail difference in the full product, bound by the sum of the differences for the two pieces times the other full product, so no independence assumption is needed.

For \(p>s\) the generic factor differs from one by \(O_s(p^{-2})\); exceptional factors differ by \(O_s(1/p)\). Thus the above estimates permit truncation of the singular series in mean. For a fixed truncation, (3) and CRT give the local average in §3; the deleted diagonal has vanishing probability. This proves the stated limit.

## 5. Uniform Selberg bounds with the actual cutoff

Fix either s and an admissible multiplier tuple above. Write \(a=.265,\ T=X^{1/2-\epsilon}\) with \(a<1/2-\epsilon\), and take the squarefree Selberg square at divisor level T on all forbidden classes through \(X^a\). We use the same elementary square as [R23 §2](../../round23/correlation/outer-matching.md), now with at most six classes. For clarity put \(g(p)=\nu(p)/p,\ f(p)=g(p)/(1-g(p))\), extending both multiplicatively to squarefree numbers and as zero on nonsquarefree numbers. Then
\[
 G(T)=\sum_{d\le T,\ P^+(d)\le X^a}f(d)
\]
includes 1. The sifted count is bounded above by \(X/G(T)+X^{1-2\epsilon+o(1)}\). Indeed for real coefficients \(\lambda_1=1\) on that downward closed set, square the sum of coefficients whose d divides the product of the s forms. Its main quadratic expression is \(\sum_{d,e}\lambda_d\lambda_e g([d,e])=\sum_r f(r)^{-1}(\sum_{r\mid d}g(d)\lambda_d)^2\), using \([d,e]\) here for the least common multiple only. Take the inner sums equal to \(\mu(r)f(r)/G(T)\); Möbius inversion gives \(\lambda_1=1\) and \(|\lambda_d|\le f(d)/g(d)\ll L^{O_s(1)}\). The boundary cost follows by CRT, at most \(s^{\omega([d,e])}\) classes per pair.

Define \(G_\infty(t)=\sum_{d\le t}f(d)\) without the cutoff. Uniformly in the tuple and \(1\le t\le T\),
\[
 G_\infty(t)=\frac{(\log t)^s}{s!\mathfrak S(\boldsymbol b)}
          +O_s\big((1+\ell)^{O_s(1)}(1+\log t)^{s-1}\big).                \tag{4}
\]
To see this, factor \(f(n)=(\tau_s(n)/n)*j(n)\) by Dirichlet convolution. At p the local polynomial for j is \((1+f(p)Z)(1-Z/p)^s\). The coefficient of Z is \(O_s(p^{-2})\) outside \(p\mid J\), \(O_s(p^{-1})\) on them; the higher coefficients are \(O_s(p^{-i})\) in degree i. Thus
\(\sum_n|j(n)|(1+\log n)\ll(1+\ell)^{O_s(1)}\):
multiply the local absolute sums, and for the log insert one distinguished prime-power factor. Indeed \(\sum_{p\mid J}1/p\le\log(1+\ell)+O(1)\) by splitting at L, and \(\sum_{p\mid J}(\log p)/p=O(1+\ell)\). Also \(\sum j(n)=\mathfrak S(\boldsymbol b)^{-1}\). The elementary estimate \(\sum_{n\le t}\tau_s(n)/n=(\log t)^s/s!+O_s((1+\log t)^{s-1})\) follows by induction with harmonic summation. Convolving proves (4), since changing \((\log(t/n))_+^s\) to \((\log t)^s\) costs at most \(s(1+\log t)^{s-1}\log n\), also for the tail \(n>t\).

At most one prime exceeding \(X^a\) divides a counted d, since \(2a>1/2\). All such primes are generic for sufficiently large X, since \(J=X^{o(1)}\). Hence
\[
 G(T)=G_\infty(T)-\sum_{X^a<p\le T}\frac{s}{p-s}G_\infty(T/p).
\]
Here \(T/p<p\), so no squarefreeness correction occurs. Use (4) and harmonic prime summation, with \(v=\log p/\log T\), to get
\[
 G(T)=\frac{(\log T)^s}{s!\mathfrak S(\boldsymbol b)}
   \left(1-s\int_{a/(1/2-\epsilon)}^1\frac{(1-v)^s}{v}\,dv+o(1)\right).
\]
The relative error is uniform since the singular series is bounded by \((1+\ell)^{O_s(1)}\) for all admissible tuples. Average the count with the actual multiplier probability, use §4, then send \(\epsilon\) down to zero. The upper constants multiplying \(\mathfrak S_s\) are
\[
             C_s=\frac{2^s s!}{1-s\sum_{j=s+1}^{\infty}.47^j/j}.
\]
This establishes (2), including true common multipliers and the deleted diagonal restored with its negligible error.

[common_check.py](common_check.py) checks the local counts through p=37 by enumeration and uses exact rational factors through 10,000 for the products. For p above 10,000 the local ratios are below 1 and above \(1-s/p^2\): subtract the numerator from the denominator to get respectively \(3p^3-10p^2+5p-1\) over \((p-1)^5\), and \(5p^6-33p^5+70p^4-56p^3+28p^2-8p+1\) over \((p-1)^8\). Thus the omitted product is between \(1-s/10000\) and 1. Sum the positive series through j=100 and bound the rest by its first term divided by .53. In particular
\[
 4.8243<\mathfrak S_4<4.8263,\quad 18.5757<\mathfrak S_6<18.5870,\quad
 C_4<396.075,\quad C_6<46425,\quad C_4\mathfrak S_4<1912.
\]
The second-moment inequality uses the six-form product, not the fourth product applied twice.

## 6. Calibration and research directions

These thresholds were **not** chosen from observed integer frequencies. To calibrate only, combine the local product with independent log-factor counts on the four forms, with one-variable masses \(1,c_2,c_3\) from [R27 §1](../../round27/correlation/axis-lower.md), \(c_2\simeq1.02014,\ c_3\simeq.09751\). Writing \(c=1+c_2+c_3\), this predicts
\[
 D_{\rm model}=\mathfrak S_4 c^4\simeq97,\qquad
 A_{\rm model}=\mathfrak S_4 c^2(1+c_2/4+c_3/16)^2/16\simeq2.15 .
\]
Their simultaneous truth does not follow from the local product. Even in the local model the two output forms share a multiplier. The differing growth of the scales \(Xb\) and X is subpower, so \(\log(Xb)/L=1+o(1)\); this alone does not justify any independence.

**SD attack.** The hard loss is now explicit: the actual Selberg bound 1912 must be reduced, and the target is 115. Try splitting by a smallest genuine factor on one extension before paying the other three roughness conditions. Isolate terms where two congruences have the same root, especially \(b=2\) or \(b=1\) modulo an odd prime; the calculation in §4 shows their average, not their independence of the chosen factors. A uniform saving on a partition of positive local mass, after summing the complementary boxes at the original price, is a checkable partial result.

**SA attack.** For \(x=bh\), the second extension starts at \(x+2b\). A product-box or dispersion argument must preserve this line, not replace it with a second independent choice of b. Try freezing one factor shared by the two multipliers and averaging the others separately before estimating the error on setting them equal. Another check is to evaluate the corresponding count using the true four rough tests but with prime exclusions stopped at a smaller exponent; an extension of a comparison to .265 needs a signed error below the proposed surplus. A bound for the same-b count on one fixed factor class is useful only with its actual normalization. The weight on the inputs is completely multiplicative and nonnegative; a cancellation estimate for the ordinary Liouville signs by itself is not such a bound.

These questions probe a joint four-form event that the earlier Cartesian return formula does not test. They are not assertions that an extension of that formula is already available.
