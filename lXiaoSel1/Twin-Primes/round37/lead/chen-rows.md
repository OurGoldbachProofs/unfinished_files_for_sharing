# R37 · Rough Chen cofactors for almost every odd multiplier, with quantitative exceptions

This is a paper deduction using the analytic inputs of [R5](../../round05/repository/prime-support-transfer.md), in particular [Pascadi v2, Propositions 4.4 and 5.2](https://arxiv.org/html/2505.00653v2#S4) and [Maynard II, Proposition 5.2](https://arxiv.org/pdf/2006.07088v1#page=7). It does not separate primes from products of two primes, and makes no claim of priority. The multiplier is applied **before** adding the fixed shift; no uniformity in the shift of these inputs is needed.

## 1. Statement

Write \(L=\log X,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=SX/L^2\). For odd d set
\[
 W_d=\log_X(X/d),\quad G(d)=\prod_{p\mid d}(p-1)/(p-2),\quad
 N_d(s;h)=\#\{X<dm\le2X:\ dm+h\text{ prime},\
 P^-(m)>(X/d)^s,\ 1\le\Omega(m)\le2\}.
\]
For any fixed \(A>0\), uniformly on every \(D<d\le2D\), \(D\ge1/2\), among the **odd integers** there with \(d\le X^\beta\), all but \(O_A(D/L^A)\) satisfy, simultaneously for \(h=\pm2\),
\[
                     N_d(s;h)\ \ge\ c\, H G(d)/(dW_d).                 \tag{1}
\]

| β | s | c |
|---:|---:|---:|
| .25 | .18 | .2918 |
| .25 | .20 | .2185 |
| .25 | .22 | .0095 |
| .26 | .18 | .0502 |
| .261 | .18 | .0222 |

The exceptional *integers* include at most this many primes, so a dyad of primes with \(2D\le X^\beta\), D of fixed power size, is also covered up to relative \(O_A(L^{-A})\) after changing A. This goes beyond bounding the reciprocal sum in a whole power band. For \(d=1\) the result is a Chen-type lower bound, not a lower bound on twin primes.

## 2. Positive rough total from a distinguished modulus

Fix a row of the table and put \(v=\log_X d,\ W=1-v,\ T(v)=\min(W/2,1-5v/2),\ \lambda=T(\beta)/(1-\beta)\). Thus \(T(v)\ge.3475\), \(T(v)+v\le5/8\), \(T(v)/W\ge\lambda\). On the given dyad put \(W_+=\log_X(X/D)\) and use the **common stronger cutoff** \(z=X^{s W_+}\). Uniformly \(W_+=W+O(1/L)\). Take \(0\le\xi_d\le1\) arbitrary supported on the stated odd moduli. Let \(R_d\) be the count in §1 with this new cutoff but no restriction on Ω. For each fixed \(\epsilon>0,\ B>0\) we have
\[
 \sum_d\xi_d R_d\ \ge\
 \left(\frac2\lambda\log(\lambda/s-1)-\epsilon\right)
 \sum_d \xi_d \frac{H G(d)}{dW_d}-O_{\epsilon,B}(X L^{-B}).         \tag{2}
\]

Here and below all *relative* losses in the main terms apply to the selected mass itself. To verify (2), take a sufficiently small fixed \(\delta>0\); with w the largest exponent in the dyad clipped at β, use the lower large-prime support at depth \(X^{T(w)-50\delta}\) and the small presieve of R5 §3 at depth \(X^{\delta/10}\), cutoff \(X^\eta\), \(\eta\ll\delta\). Large primes are tested up to z. The lower weight is \(U_0 L_1+L_0-U_0\), applied on m. The modulus in the prime progression is **the product** \(de\), where e is a sieve divisor, even when the two are not coprime.

For a medium SW scale \(X^u\), \(2\delta\le u\le1/3+\delta\), take d **entirely** in slot 2. Slots 1 and 3 have capacities \(u-\delta\) and \(T(w)-u-49\delta>0\) for the large sieve labels. The first square fits since \(2sW_+<T(w)-50\delta\); every subsequent square-prefix test follows from the even cubic tests as in [R26 §2](../../round26/lead/two-slots.md). Hence each tuple can be split greedily. Append the presieve to slot 1. The other tests in (4.15) are bounded by
\(2T(w)+w-98\delta\le1-98\delta\)
and \(2T(w)+5w-98\delta\le2-98\delta\).
The coefficients in slots 1 and 3 are separated by the finite set of order and prefix Fourier cuts of R5 §2.1, frozen on occupied dyadic tuples; the coefficient in slot 2 is just the original row selection. Proposition 4.4 requires each slot coprime to h, not pairwise coprimality. No condition on the prime factors of d is used.

Apply the R5 §§2.2–2.4 prime decomposition, with residue h. Two details concerning log savings: the recombined modulus coefficients are now \(O_\eta(\tau(q))\) at modulus q by the choices of \(d\mid q\); this is allowed in all endpoint and product-axis moment truncations by increasing the fixed powers there. For one free long axis the rounding exponent is at most \(10\delta+5/8+o(1)<1\); for two use the absolute Maynard estimate there, as \(5/8<(1-8\delta)(2/3-.003)\). To absorb the extra divisor factor discard \(\tau(q)>L^J\) by \(O(X/\varphi(q))\) per modulus times fixed divisor powers and logs in the summed estimates (or use Cauchy on the product variable and its shifted divisor moments as in R5 §2.2). More explicitly the absolute sum over these q on the progression side is at most
\[
 L^{O(1)-J}\sum_{n\asymp X}\tau_6(n)\tau(|n-h|)^3,
\]
and the comparison side uses \(\sum_{q\le X}\tau(q)^2/\varphi(q)\ll L^{O(1)}\). Take J sufficiently large, then the log saving in Maynard sufficiently large. This gives the error in (2), uniformly in the coefficients.

The selection main term starts with \(X/(L\varphi(d))\) up to a uniform relative \(o(1)\). The independent model for the sieve on the quotient uses
\(g_d(p)=1/p\) for \(p\mid d\), \(1/(p-1)\) otherwise at odd primes, by the exact ratio \(\varphi(d)/\varphi(de)\). There is no factor at 2. The dimension-one sieve bounds of R5 §3 are uniform since \(g_d\le g_1\). Above the presieve even the sum of the modified probabilities is \(O_\eta(X^{-\eta})\); below it the product includes all the local corrections without approximation. Thus
\[
 \frac1{\varphi(d)}\prod_{2<p\le z}(1-g_d(p))
 =\frac{S e^{-\gamma}}{\log z}\frac{G(d)}d(1+o(1))
\]
uniformly; primes dividing d above z cost only \(O_s(z^{-1})\) relatively. The R5 correction for the small range costs \(o_{\eta\to0}(1)\) relatively at fixed δ with X first. Since \(2<T(v)/(sW)<3\), the lower price is \(2\log(T(v)/(sW)-1)/T(v)\), increasing as a function of \(T(v)/W\) after multiplication by W. First choose δ and then η sufficiently small for the desired fixed slack. This proves (2).

## 3. Removing three or more prime factors without losing row selection

Let \(E_d\) be the part of \(R_d\) with \(\Omega(m)\ge3\). Write \(m_j(s)\) for the ordinary mass of j prime factors with exponents above s summing to 1, namely the integral of \(1/(j!\prod_i x_i)\) in the first \(j-1\) coordinates with \(x_j=1-\sum_{i<j}x_i\). Put \(M(s)=\sum_{j\ge3}m_j(s)\). Then
\[
 \sum_d \xi_d E_d
 \ \le\ \left(\frac{10}3 M(s)+\epsilon\right)
 \sum_d \xi_d \frac{H G(d)}{dW_d}+O_{\epsilon,B}(XL^{-B}).       \tag{3}
\]
Here is the reason the reverse estimate works even for an arbitrary moving selection of d.

Sieve \(dm+h\) from above through \(X^{.2}\), using the R5 positive support of level \(X^{.6-50\delta}\) and its small presieve. For a fixed j in the tail, arrange the genuine factors of m in increasing order. Treat the smallest as the SW coordinate; its exponent is at least \(.18(1-.261)>.13\) and at most \(1/3+O(1/L)\). It satisfies the prime SW condition and roughness of Proposition 4.4. In detail, auxiliary coprimality only deletes primes dividing the auxiliary integer, bounded by its divisor function; use ordinary prime SW for log-sized moduli and the trivial progression bound beyond. Place d **in the complementary input**, not in the modulus. For fixed complementary product the list of the other prime factors of m can be selected in \(O(1)\) ways, since each exceeds \(X^{.13}\); d is then determined. Retain \(\xi_d\) on that very coefficient. To avoid putting arbitrary phases on the SW prime, partition instead by the number of factors in the *least occupied dyad*, count all orderings inside each dyad, and divide by the corresponding factorial. Pick one coordinate in that least dyad. Repetitions of a prime in m are negligible even before the output test, by \(\sum_{p>z}O(X/(dp^2))\) per d. With this last convention no cross-axis order restriction remains. The end condition \(X<dm\le2X\) uses the clipped SW rectangles of R5 §2.2. This is just the medium-axis case: by Proposition 5.2 all moduli have the required placement, and the error is as in (3).

In the main term the comparison is \(1_{(dm,e)=1}/\varphi(e)\), not \(1/\varphi(e)\) for every e. At odd primes dividing d the local hitting probability is zero instead of \(1/(p-1)\), giving exactly the factor G(d) up to a relative \(o(1)\) for large omitted primes. Further primes dividing m cost \(O(1/z)\) relatively in the product; each is above the small presieve. The uniform upper sieve main estimate at limiting ratio 3 therefore gives at most \((10/3+o(1))SG(d)/L\) per input, with arbitrarily small extra fixed relative slack as in §2. Ordinary PNT in the fixed j simplexes, at scale \(X/d\ge X^{.739}\), gives at most \((M(s)+o(1))X/(dW_dL)\) such inputs **per d**. One can use the weaker cutoff \((X/d)^s\) for this last upper bound. This proves (3), without an SW assumption on d or a uniform estimate on any individual exceptional row.

## 4. Numerical bounds and exceptions

For each table entry [chen_rows.py](chen_rows.py) checks
\[
 \frac{2}{\lambda}\log(\lambda/s-1)-\frac{10}3 M(s)>c
\]
by integer arithmetic. The mass recursion at total x is \(x m_j(x)=\int_s^x m_{j-1}(x-u)\,du\) by symmetry, starting with \(1_{x>s}/x\). On cells of width \(1/300000\), upper sums include the last cell, divide by the lower x endpoint and round up; the final evaluation is at x=1. The logarithm is bounded below by 24 terms of the positive atanh series rounded down. The three upper bounds on \(M(.18),M(.20),M(.22)\) are .602883, .420986 and .286535.

Choose \(\epsilon\) less than one third of the strict gap. In (2) and (3) take the **same** \(\xi_d\), the indicator of the violating set of (1) for one shift. Because \(N_d\ge R_d-E_d\), the selected main mass is \(O_B(XL^{-B})\). Each selected row contributes at least \(H/(2D)\) to that mass, giving the stated bound by taking \(B>A+2\) and a finite union over signs and entries. No limiting mesh or moving presieve has to pay the inverse mass of a thin selection.
