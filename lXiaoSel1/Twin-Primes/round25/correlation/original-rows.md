# R25a · Uniform return to the original two-rough rows through real shifted products

**Paper transfer, not a proof of a sign bound on those rows.** Uses [R24a](../../round24/correlation/shift-two-coefficient.md) and the shortening in [R24c](../../round24/correlation/one-window-tail.md), hence the indicated inferences from the proof of Hughes v1 and PP, not a direct application of a theorem asserting the present result. The original dyad is kept fixed, while a third observation is taken on longer dyads using a harmonic weight. The varying multiplier is never assumed to be independent of either original integer.

## 1. The row law

Let \(L=\log X,\ \ell=\log L,\ a=.265,\ S=2\prod_{p>2}(1-1/(p-1)^2), H=SX/L^2\). Fix \(\nu,\eta\) independently in \(\{2,-2\}\), and put
\[
  \mathcal C=\{X<h\le 2X:\ P^-(h),P^-(h+\nu)>X^a\},
 \quad Y_k(n)=1_{\{P^-(n)>X^a,\ \Omega(n)=k\}}\quad(k=1,2,3).
\]
The threshold in all three tests is \(X^a\), even at a longer argument. Use the parameters of [R24b §1](../../round24/correlation/one-window-two-parities.md) with \(Z=\log z=L^\alpha,\ Y=\log y=L^\theta,\ M=Y/Z=L^{\theta-\alpha}\), and \(B_*=\exp(Y\ell^2)=X^{o(1)}\). Write \(\mathcal B=\{1<b\le B_*:p\mid b\Rightarrow z<p\le y\}\). Let \(\mathcal I\) be any **one common interval** of b. For any common function \(F\) of the integer \(\Omega(b)\), \(|F|\le1\), set
\[
 B_F=\sum_{b\in\mathcal B\cap\mathcal I}\frac{F(\Omega(b))}b,\qquad
 Z_{k,F}(h)=\frac L{S c_k}\sum_{b\in\mathcal B\cap\mathcal I}
      \frac{F(\Omega(b))}b\,Y_k(hb+\eta),
\]
where \(c_1=1,\ c_2=\log(147/53),\ c_3=\int_1^{1/a-2}\log t\,dt/(1+t)\). Then, for a fixed C depending only on the fixed parameters,
\[
        \sum_{h\in\mathcal C}|Z_{k,F}(h)-B_F|
                    \ll H (1+\ell)^C .                                   \tag{1}
\]
For \(\mathcal I=(y^R,B_*]\) at the calibration of [R24c §3](../../round24/correlation/one-window-tail.md), \(R=(1+o(1))\log M/\log\log M\), the right hand side improves to
\[
                          H M^{-1+o(1)} .                                 \tag{2}
\]
The implied bounds are uniform in the common interval and F, which may depend on X, **not** a sum of rowwise maxima over those choices. The absolute value permits arbitrary extra factors \(|u_h|\le1\) on the original rows, including any sign, selection of original classes or function of the original pair informed by seeing all the data. A bounded collection of F's or intervals selected independently per row is allowed by taking the sum of the bounds over that collection. Constants are for one orientation.

For calibration with \(B_1=1+O(1/z)\), (2) holds with 1 in place of \(B_1\); also the same bound holds with zero central value for \(F(r)=(-1)^r\), by the signed radial tail of R23. The total number of original rows has order H, by the [real lower bound](../../round24/lead/rough-pairs.md) and a two-root upper sieve. Consequently for all but \(O(HM^{-1/2+o(1)})\) original rows, **each** k has normalized harmonic mass \(1/2+O(M^{-1/2})\) for **each** multiplier parity, simultaneously for both choices of \(\eta\). This is an almost-every-row statement on the original two-rough core, not on the larger ambient interval. It forces \(\gg y^R/L\) choices of b per such class and row since each term has harmonic weight \(\le y^{-R}\). For fixed \(\eta\), the same extended integer cannot come from two different h's or b's: the complete factorization of \(hb\) separates the window uniquely. A given h has at most one possible \(\nu\) by reduction modulo 3. When both \(\eta\)'s are counted an extended number has multiplicity at most two. Reversing an original edge changes the dyad at a bounded number of endpoints only; such an endpoint contributes at most \(O(LM)\) after normalization.

## 2. The additional true neighbour and the light estimate

Dualize the absolute value with arbitrary complex \(u_h\), supported on \(\mathcal C\), bounded by one. Split b dyadically into \((B,2B]\), so the ranges in use have \(2B\ge z\). Sum the costs of the \(O(L)\) dyads only on errors with arbitrary sufficient logarithmic savings, not on the light estimates. In this proof \(B_0=\sum_{\mathcal B\cap\mathcal I}1/b\ll M\) denotes a positive mass, distinct from the source parameters.

For fixed b, the three forms \(h,\ h+\nu,\ bh+\eta\) have three distinct roots at odd primes not dividing \(b(\nu b-\eta)\). This integer is nonzero since \(b>1\). The loss from exceptional primes in a dimension-three upper sieve is at most
\[
        \prod_{3<p\mid b(\nu b-\eta)}(1+O(1/p))\ll (1+\ell)^{C_1}.
\]
Split at L and use Mertens below L and \(O(L)\) prime factors above. At 2 and 3 use the actual allowed classes; if all are forbidden the count is zero. The Selberg square argument in [R23 §2](../../round23/correlation/outer-matching.md), now with up to three roots through \(X^{.01}\) and square level \(X^{.10}\), costs
\(O(X(1+\ell)^{C_1}/L^3)\) for the true test \(Y_k(hb+\eta)\). Its expected log divisor is at most \((.03+o(1))L\), enough for this level. For the normalized Cramér weight through \(w=L^{C_2}\) the analogous cost is \(O(X(1+\ell)^{C_1}/L^2)\) before division by L: the third root only through w removes \(1/\log w\), canceled by normalization.

For \(k=2,3\), label a prime p as in [R24b §2](../../round24/correlation/one-window-two-parities.md), \(P_2=\sqrt X e^{-\sqrt L}, P_3=X^{.37}\). Since \(2XB_*+2<X^{1.005}\) eventually, at most one triple factor exceeds \(P_3\); the weights \(1/2,1/3\) of that argument still restore exactly one. Repeated factors cost a power saving even summed over the b-range, since \(B_*=X^{o(1)}\) and each square exceeds \(X^{2a}\) with prime above \(X^a\). Equivalently sum by the single integer \(hb\) and use the uniqueness in §1. For each missed two-prime smaller factor \(P_2<p\le\sqrt{2XB_*+2}\), put \(h=h_0+pr\) in the unique residue class with \(p\mid hb+\eta\); b and p are coprime. The three forms
\[
             h_0+pr,\quad h_0+\nu+pr,\quad (h_0 b+\eta)/p +br
\]
have the same root exceptions as above through \(X^{.01}\), since p exceeds that cutoff. At level \(X^{.10}\) on length \(X/p\ge X^{.5-o(1)}\) the cost is \(O(X(1+\ell)^{C_1}/(pL^3))\) when the last quotient is prime, and the p-reciprocals in this strip total \(O(L^{-1/2})\). This costs \(O(H B_0(1+\ell)^{C_1}/\sqrt L)\) after normalization in (1). For the proxy \(U_k\) use the third sieve only through \(w_*=\exp(\ell^2)\) and its multiplier \(O(\log w_*/L)\); the same \(1/(pL^3)\) cost follows. All labeled p harmonics sum to \(O(1)\). The square errors \(O(X^{.2+o(1)})\) per progression are harmless.

Use the four colors of [R23](../../round23/correlation/outer-matching.md). The light exceptional lists therefore cost at most
\[
        H (1+\ell)^{C_3}
        \begin{cases}
             1 &\text{any interval},\\
             \exp(-R\log R+O(R)) &\text{the tail},
        \end{cases}
\]
after normalization. Indeed on each list the reciprocal b mass is bounded by a fixed constant or the corresponding bound from [R23 upper tail (3)](../../round23/correlation/upper-tail.md). Taking \(M=L^{\theta-\alpha}\) makes the tail cost \(HM^{-1+o(1)}\). This is why one cannot simply sum an error for all h in R24c and then divide by the density of a second roughness constraint.

## 3. Transfer with an arbitrary original row coefficient

On a b-dyad use the ambient parameter \(x=XB\) (and \(2XB\) as necessary for the two log-prime dyads; bounded endpoints are negligible). The four starts \(2^jL^\kappa/16\), \(0\le j\le3\), are admissible since \(\log x=L+O(Y\ell^2)\), and \(\theta<\vartheta\). For \(k=1\) use Hughes v1, Theorems 12 and 36 with \(-\eta\); use one common nonintegral \(w\asymp L^{C_2}\) with \(C_2\) sufficiently large for all the dyads. For \(k=2,3\) use the coefficient substitution of [R24a](../../round24/correlation/shift-two-coefficient.md) and §1 of [R24c](../../round24/correlation/one-window-tail.md). All dyads meeting the product cut have the original power margins of those arguments. The quotient profile uses \(\log_X v\) and \(X^{.265},X^{.37}\), not adjusted endpoints; the low Mellin density calculation is on these actual intervals, and the high-frequency dyadic power margins allow \(x=X^{1+o(1)}\).

In each case let \(a'\) be the product of the K selected primes in the first heavy color and \(t=hb/a'\). Then t determines the exact original h, all conditions on the original pair and coefficient \(u_h\), unselected occupancy restrictions, inverse multiplicity and also \(F(\Omega(b))\), since \(\Omega(b)=K+\Omega(t/h)\). At squares use the same Cauchy bound as R23. Use Perron on \(a't=hb\) with thresholds h times the truncated endpoints of the b-interval, rounded at half-integers, real part \(1/\log x\), height \(x^4\). The selected primes carry a product of one-bounded powers; all other terms are absorbed in the cofactor coefficient at fixed frequency. Impose \(1/b\) by partial summation at additional cost \(O(1/B)\). The bound per ambient dyad \(O_A(XB L^{-A})\) before the harmonic weight therefore suffices, with a large fixed precision chosen before K. Endpoint shifts between the dyads of \(hb\) and \(hb+\eta\) for \(k=1\) cost only a bounded number of integers with divisor-weight losses. Higher powers are negligible by the same dyadic sum. The prime log weight can be replaced by L: its relative error \(O((1+\log B_*)/L)=o(L^{-1/2})\) is multiplied by the fixed-b upper bound of §2. This proves transfer on all original rows with an arbitrary dual sign, paying the light price of §2.

## 4. Distribution of the two axes together

The fixed-b BV argument of R24b is **not** applicable to arbitrary \(u_h\). Instead set \(v_b=F(\Omega(b))1_{\mathcal B\cap\mathcal I}(b)/b\). For any fixed A we claim
\[
 \sum_{q}\max_{(r,q)=1}
 \left|\sum_{hb\equiv r\ (q)}u_h v_b
       -\frac{\sum_h u_h\sum_b v_b}{\varphi(q)}\right|\ll_A X L^{-A}.        \tag{3}
\]
Here \(q=d\) or \(q=pd\), for squarefree \(d\le\exp(C_4\ell^3)\) with factors below z, p a prime in \((X^a,\sqrt X e^{-\sqrt L}]\); \(C_4\) is any fixed constant. These moduli are distinct within each collection and at most \(\sqrt X\,\exp(-\tfrac12\sqrt L)\).

Both h and b are coprime to d, and \(p\nmid b\). For \(q=pd\) the principal correction and passage to induced primitive characters lose at most \(O(X M/(p(p-1)))\) per q, as in [R24b §4](../../round24/correlation/one-window-two-parities.md): only the \(\varphi(d)\) characters with conductor prime to p can lose terms on \(p\mid h\). The total is \(O(X^{1-a+o(1)})\). For every nonprincipal primitive conductor f, summing the reciprocal \(\varphi\)-weights over its multiples costs \(O(L/\varphi(f))\).

For \(f\le L^{C_5}\), it is **the b-axis**, not the arbitrary h-axis, which supplies Siegel–Walfisz. Split into dyads \(b\sim B\) and write \(b=b'p'\) with \(p'\) its largest prime, including ties. All b exceed one. For fixed \(b'\) the weight \(F(\Omega(b')+1)\) is constant, the allowed primes lie in a single interval of \((B/b',2B/b']\) above z, and the harmonic prime character sum has any inverse-log saving by Siegel–Walfisz and partial summation, since \(\log z=L^\alpha\). The reciprocal \(b'\)-sum and the number of dyads cost only log powers. This pays all small conductors even with \(|\sum u_h\chi(h)|\le X\).

For \(f\sim R'>L^{C_5}/2\) the multiplicative large sieve and Cauchy give on a b-dyad, apart from log powers,
\[
 \frac1{R'}\sqrt{((R')^2+X)X\,((R')^2+B)/B}
 \ll R'\sqrt{X/B}+\sqrt X+X/\sqrt B+X/R'.
\]
Use \(B\ge z/2\), the upper conductor limit and sufficiently large \(C_5\) to get (3). There is no variable h-dependent interval or multiplier weight in (3).

## 5. Evaluation and absolute scale

For \(k=1\) expand the model through w, for \(k=2,3\) the quotient through \(w_*\), to ordinary Bonferroni depth \(J=\lceil C_6\ell\rceil\) for a sufficiently large fixed \(C_6\). The relevant output is odd and only odd d occur. Congruences are \(hb\equiv-\eta\bmod d\) or modulo \(pd\). In the absolute remainder replace \(u_h,v_b\) by their moduli; these also satisfy (3). All errors are \(O_A(XL^{-A})\) at the required precision by (3) and the symmetric tail bound in R24b, taking \(C_4\) large enough after \(C_6\). For the profile replacement \(d_k(\log_X v)=d_k(1-\log_X p)+O((1+\log B_*)/L)\), one can disregard quotient roughness: \(|\mathcal C|\ll H\), at most three labels occur, and the cost after normalization is \(O(H B_0\ell^2(1+\log B_*)/L)\). The principal product equals S up to \(O(1/w+1/w_*)\), as b and h have no prime below either small sieve. The p-sums of R24b give \(c_k+O(L^{-1/2})\). Thus after normalization the main term is \(\sum_h u_h B_F\).

The algebraic and balanced errors are at most \(O(H B_0(1+\ell)^{C_7}/\sqrt L)\). For general intervals \(B_0\ll M=o(\sqrt L)\); on the calibrated tail \(B_0=1+o(1)\), so this too is at most \(H M^{-1+o(1)}\). Duality proves (1) and (2). Neither argument presumes a sign law for the original rows.
