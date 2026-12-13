# R7: simultaneous marked quotients and the surviving energy of the true prime label

**Status.** Paper derivation for independent review. This is a test on the original true prime label, not a pseudo-prime construction. Part A uses the cited OpenAI paper through the R6 scalar argument. The local mean-square computation in Part B is elementary apart from Siegel–Walfisz and Mertens/PNT; the final calibration also uses the R6 proxy mass from ordinary BV. No estimate on the **sign** of the remaining covariance is claimed.

## A. What the marked estimate permits

### 1. The common space and simultaneous projection

Use the notation of [R6 literature §§1–3](../../round06/literature/third-integer-covariance.md) and [the normalization note](../../round06/literature/third-integer-normalization.md). Fix a cell \(X^l<q\le X^u\), \(7/40\le l<u\le1/2-\delta\), q prime. Put \(X<qh\le2X,\ t=qh-1,\ n=t+3,\ L=\log X,\ W=\exp(L^{.24}),\ \gamma=\min(u,.4)\) and
\[
 \alpha(h)=J_\gamma(h)-U_\gamma(h),\qquad
 U_\gamma(h)=\frac{d_\gamma(\log_X h)}{L V(W)}1_{P^-(h)>W},
 \qquad V(W)=\prod_{\ell\le W}(1-1/\ell).
\]
Here \(J_\gamma\) marks primes and two-prime products with all factors \(>X^\gamma\); the bounded density in R6 is bounded below by a positive constant. The selectors used below satisfy \(1\le\xi_q\le3.4\), as do the constant 1 and the capped secant. The sign calculation alone allows arbitrary bounded real selectors. Put \(\theta(n)=1_{\mathbb P}(n)\log n\).

Take d disjoint blocks of K prime groups, with fixed distinct exponents in \((.1,.2)\), each carrying the R6 mark \(B_j(t)\) with damping \(1/2\). Let \(k_j(t)\) be the **entire** part of t supported on the jth block, with all valuations, and \(b_j=t/k_j\). Define
\[
 B_U=\prod_{j=1}^d B_j,\qquad
 d\nu(q,h)=|\xi_q\alpha(h)|B_U(t)\quad\text{(counting mass)},\qquad s(q,h)=\operatorname{sgn}(\xi_q\alpha(h)).
\]
Let \(P_j\) be conditional expectation in this finite positive mass on \(b_j\), with zero assigned to unpopulated fibers. The underlying interval and cell are fixed. All bounded functions on the populated values of \(b_j\) extend by zero to the other band-free integers, and then to every positive integer by erasing the entire jth part.

The precise input is [Artin manuscript, lines 24–122](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026/build/sections/08-type-ii.tex#L24-L122). The original test accepts one scalar **invariant under multiplication by each prime in the active groups, for every positive argument**, not an arbitrary function of the two bilinear coordinates. The estimate with our alpha is by the coefficient criterion and the R6 long-twist check, not a direct application of the prime-only theorem. For each j the product of all other marks is a bounded function of \(b_j\) alone. Thus for fixed d and sufficiently large fixed K,
\[
 \left|\int s\,P_j Z\,d\nu\right|\ll X L^{-3}
 \quad (\|Z\|_\infty\le 2^{d+1}L).                                 \tag{1}
\]
The factor \(2^{d+1}\) and fixed bounds for the other marks are absorbed by rescaling F, not by changing any X-dependent exponent. The proof of R6 (5) already includes the sharp product cut and permits F to be chosen after seeing the data.

In **any** order set \(R=(I-P_1)\cdots(I-P_d)\). Then
\[
 \int s\,\theta(n)\,d\nu=\int s\,R\theta(n)\,d\nu+O_d(X L^{-3}).     \tag{2}
\]
In the telescoping identity \(I-R=\sum_{j=1}^d P_j(I-P_{j+1})\cdots(I-P_d)\), every term starts on the left with a paid projection. Commutativity, independence under the actual weights and an orthogonal ANOVA decomposition are **not** needed. In particular R is not claimed to be a projection onto the joint kernel.

Averaging (2) over N disjoint tuples, with K and d fixed first, recovers R6 (6) with the residual \(R\theta\) instead of the one-step residual: each \(B_U\) is a single joint mark of dK groups, so the normalizing factor is \(N m_{dK}\) and the normalization loss uses \(A_{dK}/N\) under the square root. The bound (1) still requires K sufficiently large in **each** component. N can be chosen as large as necessary before sending X to infinity. There is no moving-d conclusion.

There is an exact reason not to merge the quotients into one F: for \(i\ne j\),
\[
                        \mathrm{lcm}(b_i,b_j)=t .
\]
Consequently a joint function could already be \(\theta(\mathrm{lcm}(b_i,b_j)+3)\). It need not be invariant under either block. Marking the union of the blocks as the active set instead permits only functions of \(t/(k_i k_j)\), not their lcm. A literal replacement \(qh-1\mapsto qh-c\) for many different c is also not the quoted theorem: its Cauchy collision contains \(b-a\), not \(c(b-a)\), and its entire scalar input must be rechecked for any proposed change of variables.

### 2. A usable enlargement: smooth characters of the erased multiplier

For any fixed \(C,A>0\), after choosing K large enough, the scalar estimate on a fixed block j also permits tests
\[
 B_U(t) F(b_j)\,k_j^{i\tau}\,1_{k_j\equiv r\bmod D},
 \quad \|F\|_\infty\le1,\quad |\tau|\le XL^C,\quad D\le L^C,          \tag{3}
\]
in the **signed** sum against \(\xi_q\alpha(h)\), with error \(O(XL^{-A})\). The frequency and residue are fixed for each summand of a linear combination, not freely chosen for each b. This estimate allows arbitrary finite combinations of (3) with polylogarithmic total absolute coefficient cost by increasing A before K.

To prove this, \(k_j^{i\tau}=b_j^{-i\tau}(qh)^{i\tau}(1-1/(qh))^{i\tau}\). The first term is admissible in F, the second separates onto the two axes, the last has total variation \(O(L^C)\) on \(X<qh\le2X\). Use partial summation with the sharp cuts of R6 (5), refining the relative rectangles to \(L^{-B}\) with fixed B large for the requested accuracy. Multiplying alpha by \(h^{i\tau}\chi(h)\) for a character of polylogarithmic modulus preserves its long-twist criterion, by taking larger fixed exponents in (4) of R6. The same applies to separate bounded residue indicators on q, with arbitrary additional bounded q labels.

For the modulus condition let \(e=\prod_{p\mid D}p^{v_p(b_j)}\), which is also the entire D-supported part of t, since the marked primes exceed D. For \(e>L^B\) discard absolutely: the number of t is at most
\[
 2X L^{-B/2}\prod_{p\mid D}(1-p^{-1/2})^{-1}\ll X L^{-B/2+o(1)}.
\]
The product bound follows from \(\sum_{p\mid D}p^{-1/2}=O(\sqrt{\log L})\). Each t admits only \(O(1)\) eligible q by divisibility of \(t+1\). On the rest partition by e and \(b_j/e\bmod D\), using F. Now \(k_j\equiv r\bmod D\) is precisely \(qh-1\equiv e(b_j/e)r\bmod eD\). Split q and h into residue classes modulo \(eD\); both are units by W-roughness, so ordinary characters handle the h indicator. All splitting costs are fixed powers of L, absorbed by the requested preprint accuracy. This proves (3).

This pays low-modulus and individually high-frequency smooth tests, not a bound for the full prime function of \(k_j b_j+3\). In particular a pointwise Fourier representation with unaccounted coefficient cost is not an application of (3).


## B. A quantitative energy obstruction on the original true-weight space

For each fixed setup as in §1, the following bounds do **not** require the marked Type II estimate:
\[
 \nu(1)\ll X/L,\qquad \|\theta\|_{L^2(\nu)}^2\ll X,\qquad
 \boxed{\ \|P_j\theta\|_{L^2(\nu)}^2\ll X/L\ }.                      \tag{4}
\]
The first two follow from boundedness of the joint mark, the elementary two-form upper sieve and the size of the proxy, as in R6 normalization §3. The third is proved below. It uses the true arithmetic of \(n=t+3\), not Boolean resampling. The lower bound \(1\le\xi_q\) is used to supply mass in the denominator.

### 3. A presieved incidence has a predictable denominator

Take \(Y\) with \(\log Y\asymp L^\eta,\ .1<\eta<.2\) fixed. Let \(\mathcal P\) be the primes in an interval inside \([Y/2,3Y]\) of length \(\ge Y/L^3\), M its size. Let v run through an interval of size \(T_v\asymp X/(YL^3)\), \(v\asymp X/Y\). Averages in v are denoted by \(\mathbb E\). Let \(\mathcal Q\) be the q-cell and \(Q=\sum_{q\in\mathcal Q}1/q\asymp1\), with constants allowed to depend on the cell. Set
\[
 Z(v)=\frac1{M Q V(W)}
 \sum_{p\in\mathcal P}1_{P^-(pv+1)>W}\sum_{q\in\mathcal Q}1_{q\mid pv+1},\qquad
 G(v)=\prod_{\ell\le W}\frac{1-1_{\ell\nmid v}/(\ell-1)}{1-1/\ell}.
\]
Here and throughout, local product indices \(\ell\) are prime. For every fixed A we have
\[
                         \mathbb E|Z-G|^2\ll_A L^{-A}.              \tag{5}
\]
This is an unweighted v-average. In particular, on all but \(O_A(T_vL^{-A})\) even v, \(Z\ge S/2\), since for even v
\[
 G(v)=S_W \prod_{2<\ell\le W,\ \ell\mid v}\left(1+\frac1{\ell-2}\right)\ge S,\quad
 S_W=2\prod_{2<\ell\le W}(1-(\ell-1)^{-2}).
\]

**Proof of (5).** Two uniform elementary estimates will be used. M is comparable with the interval length divided by \(\log Y\). For every fixed B and \(d'\le L^B\), the proportion of these primes in any unit class is \(1/\varphi(d')+O_{A,B}(L^{-A})\), with arbitrary accuracy, by [Siegel–Walfisz, e.g. Theorem 5.4](https://arxiv.org/pdf/1403.4085#page=17), subtracting endpoints and partial summation. This is valid because \(L^B\) is polynomial in \(\log Y\), and the interval loses only a power of L. For \(d'\le Y^{1/2}\) the proportion is \(\ll1/\varphi(d')\). One may use Brun–Titchmarsh, or the elementary upper sieve on the progression: its length is \(\gg Y^{1/2}/L^3\), one class is excluded per prime not dividing \(d'\) up to \(Y^{.01}\), and the missing Euler factors cost at most \(d'/\varphi(d')\). The Selberg proof in [R5 §3](../../round05/literature/row-psd-radius.md), using these roots, has negligible rounding error.

Expand \(Z^2\). Terms \(p=p'\) are negligible at every log accuracy, by \(M\gg Y/L^4\) and the bounded number of q divisors per \(pv+1\). When \(p\ne p'\) a common q is impossible, as \(0<|p-p'|<q\) and \(v\) must be a unit modulo q. For distinct q and q' the two divisibilities impose one class modulo \(qq'\). The W-conditions are independent of this modulus. At a prime \(\ell\le W\) there are two excluded residues in v except if \(\ell\mid p-p'\), when there is one, or \(\ell=p,p'\), when there is also just one. For the latter two primes, replacing the local factor by the two-root version gives relative error \(O(1/Y)\). After division by \(V(W)^2\), the main term becomes
\[
 \mathbb E Z^2=
 \frac{S_W}{M^2}\sum_{p\ne p'}\prod_{2<\ell\le W,\ \ell\mid p-p'}
       \left(1+\frac1{\ell-2}\right)+O_A(L^{-A}).                  \tag{6}
\]
The discarded diagonal in \(Q^2\) is \(O(X^{-l})\). To justify this CRT computation, use consecutive even/odd inclusion-exclusion orders \(\asymp C_A\log L\) on the union of the forbidden prime events. The principal gap is bounded by the factorial tail with parameter \(2\sum_{\ell\le W}1/\ell=O(\log L)\), saving any prescribed power of L. The moduli from W and the summed numbers of classes per fixed \(p,p',q,q'\) cost at most \((2W)^{O_A(\log L)}=X^{o(1)}\). The total rounding cost divided by \(T_v\) is \(O(X^{2u-1+o(1)})\), since \(M^2\) cancels and \(V(W)^{-2}\) is polylogarithmic. This is where the fixed \(\delta>0\) matters. The same argument applies to the first moment with an extra fixed class of polylogarithmic modulus as used below, removing its overlapping small primes explicitly.

Let \(\mathcal D\) denote the squarefree products of odd primes \(\le W\), and \(c_e=\prod_{\ell\mid e}1/(\ell-2)\) on \(\mathcal D\). Then \(c_e\ll_\epsilon e^{-1+\epsilon}\), \(\sum c_e\ll\log W\). Expand (6). For \(e\le L^B\) the proportion of ordered pairs with \(e\mid p-p'\) is \(1/\varphi(e)+O_{A,B}(L^{-A})\) by the first prime estimate above (diagonal removal negligible). For \(L^B<e\le\sqrt Y\) it is \(\ll1/\varphi(e)\), so the total tail here is \(\ll_\epsilon L^{-B(1-\epsilon)}\) after adjusting \(\epsilon\). Larger e dividing a given nonzero difference cost \(O_\epsilon(Y^{-1/2+\epsilon})\) by the divisor bound. Taking B large first,
\[
 \mathbb E Z^2=S_W\sum_{e\in\mathcal D}\frac{c_e}{\varphi(e)}+O_A(L^{-A}).
\]
The main term is exactly the mean square of G on the independent uniform residues \(v\bmod\ell\), \(\ell\le W\). For instance, on that finite space choose p and \(p'\) independently among the units at each prime. Given v, the normalized probability of each rough test is G; given \(p,p'\), the normalized joint probability is the product in (6), averaged by the factors \(1/\varphi(e)\). On the actual interval, expand \(G=1_{2\mid v} S_W\sum_{e\mid v,\ e\in\mathcal D}c_e\); hence the difference in the second moment is \(O((\log W)^2/T_v)\), by one rounding error per pair of divisors, regardless of their sizes.

For the cross term \(ZG\), first truncate this expansion of G at \(e\le L^B\). The omitted \(L^2\) norm is at most
\[
 O\left(\sum_{e>L^B,\ e\in\mathcal D} c_e(e^{-1/2}+T_v^{-1/2})\right)
 \ll_\epsilon L^{-B(1/2-\epsilon)}+T_v^{-1/2}\log W.
\]
For \(2e\mid v\), the excluded W-classes in the one-prime calculation disappear at all primes dividing \(2e\), while \(\ell=p\) costs relative \(1+O(1/Y)\). The same CRT calculation thus gives
\[
 \mathbb E[1_{2e\mid v}Z(v)]=\frac{1}{2e}\prod_{\ell\mid 2e}(1-1/\ell)^{-1}+O_{A,B}(L^{-A}).
\]
This is the corresponding independent-residue moment for G, and the interval rounding in \(\mathbb E[1_{2e\mid v}G]\) is \(O(\log W/T_v)\). By the second-moment bounds and Cauchy, taking B large proves \(\mathbb E ZG=\mathbb E G^2+O_A(L^{-A})\). This finishes (5).


### 4. A simultaneous true-hit second moment

With v and \(\mathcal P\) as in §3 define
\[
 H(v)=\sum_{p\in\mathcal P}\ \sum_{\substack{q\in\mathcal Q,\ h\\
                                qh=pv+1\in I}}
              |\xi_q\alpha(h)|\,1_{\mathbb P}(pv+3).
\]
Then
\[
                              \mathbb E H^2\ll M^2/L^4.             \tag{7}
\]
For fixed \(p,v\) there are \(O(1)\) possible q. On the indicator part J of alpha, \(pv+1\) is \(X^{7/40}\)-rough; on the proxy part it is W-rough, with extra coefficient \(O((L V(W))^{-1})\). It is enough to prove
\[
 \mathbb E\left(\sum_{p\in\mathcal P}
        1_{P^-(pv+1)>z}\,1_{P^-(pv+3)>D_0}\right)^2
       \ll \frac{M^2}{(\log z)^2(\log D_0)^2}
 \quad (D_0=X^{.01},\ z=D_0\text{ or }W),
\]
and use \(V(W)\asymp1/\log W\). The diagonal is trivial since M dominates any fixed power of L.

For distinct primes \(p,p'\) remove from the sieve the primes \(2,3\) and those dividing
\[
                    \Delta=pp'(p-p')(3p-p')(p-3p')\ne0.
\]
For each remaining prime \(\ell\le D_0\) there are \(2+2\cdot1_{\ell\le z}\) distinct forbidden roots in v. As in [R6 normalization §2](../../round06/literature/third-integer-normalization.md), Selberg weights on squarefree moduli up to \(D_0\) give the upper bound
\[
 \ll \frac{\prod_{\ell\mid\Delta}(1+C/\ell)}{(\log z)^2(\log D_0)^2}
             +O(D_0^6/T_v)
\]
for the proportion of admissible v. Indeed take \(g(\ell)=\nu(\ell)/\ell\) with \(\nu(\ell)\le4\) the root count, omitting primes with zero roots. The same triangular inversion gives \(|\lambda_d|\le1\). The complete product of local \(1+g/(1-g)\) up to \(D_0^{1/16}\) has expected sampled log-divisor \(\le(1/4+o(1))\log D_0\), so a constant proportion contributes below \(D_0\). Mertens gives the displayed denominator, paying the removed Euler factors at the stated cost for an absolute C. The lcm has at most \(4^{\omega([d,e])}\le D_0^4\) roots per pair, giving the stated rounding bound.

The mean of the displayed product over distinct \(p,p'\) is bounded. The factors p and \(p'\) are harmless. By Hölder it suffices to bound the third moment for each linear form \(p-p',3p-p',p-3p'\). Pull out 2 and 3. Expand each cubed product over squarefree divisors e with coefficient \(O_\epsilon(e^{-1+\epsilon})\). For fixed p, \(1<e\le\sqrt Y\) determines one unit class of \(p'\); its share is \(O(1/\varphi(e))\) by the upper estimate in §3. For the larger divisors sum directly on each nonzero form of size \(O(Y)\), using the divisor bound. This proves (7). In particular this step uses a positive rough-output majorant only on the squared incidence, not an independence assumption or a pointwise density assertion within every fiber.

### 5. Refining a conditional projection

Fix j and one group in that block with exponent \(\eta\), lower endpoint \(P=\exp(L^\eta)\) and upper endpoint \(P^2\). Lift the measure \(\nu\) by distinguishing one **distinct** prime p in this group dividing t. Split the weight equally over its \(\omega\) possible choices, so the numerator \(\omega c^{\omega-1}\) of its mark becomes \(c^{\omega-1}\), \(c=1/2\). Zero choices had zero mass. Put \(v=t/p\). Revealing v refines the \(b_j\) partition, because \(b_j\) is recovered by removing all the jth block primes from v. Also reveal whether \(p\mid v\). This repeated-prime event costs \(O(X L^2/P)=o(X/L)\) in squared label energy by boundedness of all fixed weights, the bounded q multiplicity and \(\sum_{p\ge P}p^{-2}\ll1/P\). On its complement the extra joint mark after lifting is a bounded function of **v alone**: the selected group's remaining exponent is exactly \(\omega(v)\); none of the other group counts change.

Given v on this complement, p runs over the primes in
\[
 \mathcal I(v)=[P,P^2]\cap((X-1)/v,(2X-1)/v],\qquad p\nmid v .
\]
Write \(D(v)\) for the sum of \(|\xi_q\alpha(h)|\) over these p and \(qh=pv+1\) in the cell, and \(H_0(v)\) for its prime-output part. By conditional Jensen (or weighted Cauchy) the unrefined projection energy is at most
\[
             O(L^2)\sum_{v\ {\rm even}}\frac{H_0(v)^2}{D(v)}+o(X/L), \tag{8}
\]
interpreting a zero denominator as zero. Odd v cannot give prime n for such odd p. The common lifted mark is first canceled in the conditional mean, then bounded by a constant outside.

Here are the endpoint details for summing (8). Partition the feasible v range into multiplicative cells \([V,(1+L^{-3})V)\), keeping whole cells even at the ends, and write \(Y=X/V\). There are \(O(L^{3+\eta})\) cells, each of length \(T_v\asymp V/L^3\); \(\log Y\asymp L^\eta\). The two moving endpoints change by \(O(Y/L^3)\). If all allowed intervals in a cell have length at most \(100Y/L^3\), their union contains \(O(Y/(L^3\log Y))\) primes by PNT in the same range as §3. The quotient is bounded by \(H_0(v)\), hence by that many terms times a constant. Otherwise there is a common inner interval and an outer interval containing the union, both inside \([Y/2,3Y]\), of comparable lengths at least \(Y/L^3\). Denote their prime counts by \(M_-,M_+\asymp M_-\).

On all but \(O_A(T_vL^{-A})\) even v of the latter cells,
\[
                              D(v)\gg M_-/L.                       \tag{9}
\]
Indeed \(U_\gamma(h)=o(1)\), so \(|\alpha(h)|\ge U_\gamma(h)\), even when \(J_\gamma=1\). As \(q>W\), W-roughness of h is equivalent to that of \(pv+1\). Apply (5) on the inner interval and multiply by the proxy lower coefficient \(\gg1/(L V(W))\). The \(p\mid v\) exclusions remove at most \(O(L)\) choices and hence do not affect (9). On the good v use (7) on the outer interval, so the mean quotient in (8) is \(O(M_+/L^3)\). On the exceptional v use \(H_0^2/D\le H_0\ll M_+\), taking \(A\ge4\). In either type of cell the total is \(O(T_vY/(L^3\log Y))\). Summing the cells gives \(O(X/L^3)\), proving (4) by (8).

### 6. Consequence and limitation

By contractivity of every \(I-P_j\), the difference between \((I-P_{j+1})\cdots(I-P_d)\theta\) and \(\theta\) in norm is at most \(\sum_{k>j}\|P_k\theta\|_2=O_d(\sqrt{X/L})\). Pythagoras at every step now gives the finite-order stability
\[
 0\le\|\theta\|_{L^2(\nu)}^2-\|R\theta\|_{L^2(\nu)}^2
    =\sum_j\|P_j(I-P_{j+1})\cdots(I-P_d)\theta\|_{L^2(\nu)}^2
    \ll_d X/L.                                                     \tag{10}
\]
The constants also depend on the fixed cells, K and groups. For the normalized average over enough disjoint tuples in §1 the initial energy is \(\asymp X\): before marking, \(|\xi\alpha|\ge U_\gamma\), and the [R6 proxy identity (3)](../../round06/literature/third-integer-covariance.md) gives \(\sum U_\gamma(h)\theta(qh+2)\gg X/L\) on the fixed cell. The normalizing error for \(\theta\) can be made less than half of this by choosing N large for dK groups, by [R6 normalization (4)](../../round06/literature/third-integer-normalization.md). On primes \(\theta^2\ge L\theta\). Thus the normalized total true-label energy retained is \(1-O(1/L)\) as a fraction, with fixed setup. This is **not** a lower bound per arbitrary tuple or on the signed covariance.

Equations (2) and (10) separate the useful cancellation from what is not paid. For any fixed number of these independent block choices the signed integral survives up to arbitrary log accuracy, while the repeated conditional subtractions also leave nearly all the true label's squared energy on this space. A Cauchy estimate using only \(\|s\|_2\ll\sqrt{X/L}\) and \(\|R\theta\|_2\ll\sqrt X\) has scale \(X/\sqrt L\), too large by \(\sqrt L\) relative to \(M_0\). This does not rule out a **signed** calculation, a different geometry, or genuinely uniform growing-order estimates. It does rule out a proof by fixed repetitions and decay of this particular residual norm alone.
