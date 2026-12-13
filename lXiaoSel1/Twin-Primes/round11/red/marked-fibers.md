# R11 | Moving marks from the 007 spectral engine

**Status: paper argument for independent checking.** No Lean execution.
This uses selected *intermediate* results of the ordinary two-point proof,
not just the fixed-affine conclusion. See [source audit §§1–2](../../round10/red/lean007-spectral.md)
and [68 proof-body uses](../../round10/red/lean007-spectral-paths.tsv) for
declarations, quantifiers, filenames, lines, and proof versus input status.
All references there and below are pinned at
[openai/math, 0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1).
The moving-weight and holomorphic arguments here are **not** formalized
declarations from that source. No assertion about priority or a twin-prime
lower bound is made.

## 1. Claims and scope

Write \(L=\log X\). There exist absolute \(c>0,\ \delta=c/10^5\).
Put \(T=\exp(L^\delta)\). All constants below are asymptotic only.
The main paid rectangle concerns the **recentered** identity
\(\Lambda(m)=\sum_{B\mid m}\mu(m/B)\log B\) on *both* sides.
For \(X\le Y\le 2X\),
\[
 \sup_{X\le Y\le2X}
 \left|\sum_{\substack{X<m\le Y\\ m\ {\rm odd}}}
  \sum_{\substack{B\mid m,\ Q\mid m+2\\B,Q\le T}}
   \mu(m/B)\mu((m+2)/Q)\log B\log Q\right|
   \ll X L^{-c/100}.                                             \tag{1}
\]
This is an aggregate **signed** estimate, not the sum of absolute row
errors. It holds also with any fixed smooth factor \(V(m/X)\) by partial
summation. The rectangle is superpolylogarithmic, not a fixed power of X.
It lies in the actual long-long zone for large X:
\(d=m/B,\ e=(m+2)/Q\) exceed \(\sqrt X e^{-L^{.1}}\) and
\(de>X^{1.02}\), and \(Qe-Bd=2\). Keeping the original
\(\log(d/D)\log(e/D)\) on this rectangle would lose two full logarithms;
one cannot replace those logs locally in the old identity.

Separately, for each fixed \(0<\epsilon<1\), complex marks
\(|\alpha_p|,|\beta_p|\le1\) on primes \(p>X^\epsilon\) may depend on X.
Define \(A_\alpha(m)=\sum_{p\mid m,\ p>X^\epsilon}\alpha_p\mu(m/p)\).
Then
\[
 \sup_{X\le Y\le2X}\left|
    \sum_{X<m\le Y,\ m\ {\rm odd}} A_\alpha(m)A_\beta(m+2)
 \right|\ll_\epsilon X L^{-c+4\delta}.                           \tag{2}
\]
For instance take both prime supports in \((X^{.19},X^{.39}]\); this is a
double fixed-power-width family of true rows of determinant two, not fixed
slopes in the final source theorem. The saving in (2) does **not** by itself
pay the double logarithm on those wide bands.

## 2. Uniform multiplicative transfer: statement

Take a fixed W sufficiently large so that
\(e^5 (2e^{150}/\sqrt W)\le e^{-1}\), e.g. \(W=e^{400}\).
Choose a fixed integer \(A\ge1000\) at least the exponents required by
source items 4–6 in the audit and their prefix versions; enlarging A is
harmless. Set
\[
 U=L^{1/A},\quad J=\lfloor\log U/(1200W)\rfloor,\quad \eta=e^{-J},
 \quad K=e^{4J},\quad c=1/(1200WA),\quad \delta=c/10^5.
\]
In particular \(\eta\asymp L^{-c}\), and \(T<\exp(U^{.995})\)
eventually. All bins and their cuts below use **the original fixed**
\(h=2,\ E=\{2\}\), and we use consecutive block origins (source \(l=1\)).
There is no new uniformity assumption on the source's starting point.

Let f,g be multiplicative, complex, one-bounded functions, possibly
depending on X. Assume

* \(f(p^a)=g(p^a)=(-1)^a\) for every \(T<p\le e^U,\ a\ge1\);
* for the first endpoint only,
  \(\sum_{p\le 4Xe^{3U}} |f(p)+1|/p\le .025\log\log X+O(1)\).
  The implied constant in the conclusion may depend on this O(1).

For \(X\le Y\le2X\), integer \(1\le l_0\le \exp(U^{.9})\) and any
residue b, the following holds uniformly:
\[
 \left|\frac1Y\sum_{m\le Y,\ m\equiv b\bmod l_0} f(m)g(m+2)\right|
 \ll \eta (\log T)^4 .                                          \tag{3}
\]
Here and below \(m\ge1\). There is no \(1/l_0\) on the right.
This is useful absolutely; in isolation it is trivial for many large
moduli. In (1)–(2) we use \(l_0=2,b=1\).

## 3. Dilation with a thinned mask, without changing the prime law

Use the source notation with U in place of its L. The J disjoint
centered bands \(P_i\) are primes \(1\bmod5\) with log between
\(U^{.995}e^{6W(i-1)}\) and \(U^{.995}e^{6Wi}\), excluding 2. Their
harmonic masses \(V_i\) are between W and \(2W\). Put \(V_*=\prod V_i\).
Take one prime from each band and call their product d here (this d is a
*dilation*, not the divisor in §1). The padding pool \(Q_p\) consists of
primes \(\le e^U\) not \(1\bmod5\), excluding 2; q runs over squarefree
products from this pool with \(\omega(q)\le100\log U\). Write
\(u(q)=4^{\omega(q)},\ S=\prod_{p\in Q_p}(1+4/p)\).
In bin j use the canonical pairs
\(j\eta\le\log(dq)<(j+1)\eta,\ 0\le j\eta\le100U\).
The product d obeys \(\log d\le2U\).
The full retained mass is at most \(SV_*\).

Only in the **summand/gate**, restrict to pairs with q supported on
primes \(p>T,\ p\nmid l_0\). Call the set of such pairs in a bin
\(\mathcal E_j\). No cut, denominator \(5^{\omega_{Q_p}}\), or forbidden
word is recomputed. Each label \(r=dq\) is odd and prime to \(l_0\), as
\(d\)'s prime factors exceed \(l_0\). Write
\[
 S_1=\sum_j\sum_{(d,q)\in\mathcal E_j}\frac{u(q)}{dq}.
\]
The harmonic law of q before the two size cuts independently includes
p with probability \(4/(p+4)\). Conditioning on the removed primes
being absent can only decrease its expected degree and log,
originally \(\le4\log U,\le4U\) (or the weaker bounds from the
retained-padding probability proof). Hence at least half the
conditional mass survives \(\omega(q)\le100\log U,\ \log q\le98U\)
by Markov. All these pairs are binned. By Mertens,
\[
 S_1\gg SV_*
  \left(\prod_{p\le T}(1+4/p)
         \prod_{p>T,\ p\mid l_0}(1+4/p)\right)^{-1}
 \gg SV_*(\log T)^{-4}.                                          \tag{4}
\]
Indeed \(\sum_{p>T,\ p\mid l_0}1/p\ll U^{.9}/T=o(1)\).
The conditional argument is only for this scalar mass. In every
spectral and deletion estimate we retain the original full pools.

With \(T_j=Y e^{j\eta}\), consider the raw centered sum
\[
 C_j=\frac1{T_j}\sum_{n\le T_j}
 \sum_{(d,q)\in\mathcal E_j}u(q)1_{q\mid n}1_{n\equiv bqd\ (l_0)}
   \prod_{p\mid d}(1_{p\mid n}-1/p)\, f(n)g(n+2qd).                \tag{5}
\]
All n start at 1. In the term keeping all divisibility indicators,
\(n=qd m\). Complete agreement with Liouville on the selected primes
implies \(f(qdm)g(qd(m+2))=f(m)g(m+2)\), even at collisions. The new
cutoff \(T_j/(qd)\in(Ye^{-\eta},Y]\). Thus the full-divisibility terms
sum to \(S_1\) times the mean in (3), up to \(O(S_1(\eta+1/X))\).

## 4. Centering cost with moving characters

If a nonempty set I of center indicators is replaced by constants,
let \(z=\prod_{i\in I}p_i,\ d'=d/z\). For fixed \(I,q,d',j\) put
\(Z=T_j/(qd')\) and \(n=qd'v\). Up to sign and the factor
\(u(q)/(qd')\), the resulting sum is
\[
 Z^{-1}\sum_{v\le Z}\sum_z z^{-1}
       1_{v\equiv bz\ (l_0)} f(v)g(v+2z).                         \tag{6}
\]
The z are unique, all \(\exp(U^{.995})\le z\le e^{2U}\), in an interval
of multiplicative ratio <2. Split into at most two dyads \(H\le z<2H\)
with H an integer power of two, \(\tfrac12 e^{U^{.995}}\le H\le e^{2U}\).
For a nonempty dyad, \(Z\ge Xe^{-\eta}z,\ Z\le2Xe^{2U}\).
Expand the congruence by its finite Fourier sum:
\(l_0^{-1}\sum_{a\bmod l_0} e(av/l_0)e(-abz/l_0)\), \(e(x)=e^{2\pi i x}\).
The absolute coefficient cost is one, not \(l_0\).

Here are the details that allow f,g instead of Liouville in this step.
For \(Z_1=\lfloor Z\rfloor+1\), source item 7 and the prime discrepancy
hypothesis give, uniformly over the MRT range of characters and
frequencies,
\[
 \mathbb D^2(f,\chi n^{it};Z_1)
 \ge .1\log\log Z_1-.025\log\log X-O(1)
 \ge .075\log\log Z_1-O(1).
\]
The normalized short exponential integral for f, length H, is
\(O((\log Z_1)^{-.075/20}+(\log Z_1)^{-1/700}
       +\log\log H/\log H)=O(U^{-.8})\).
This uses the **uniform** order of quantifiers of the general MRT input,
not a limiting statement for one fixed f. At integer H, integrating over
each unit interval gives the corresponding discrete average over starts.

For each Fourier mode a, put \(f_a(v)=f(v)e(av/l_0)\) and
\(P(\xi)=\sum_z e(2z\xi-abz/l_0)/z\) on the dyad. The phase is just a
translation in \(\xi\); source item 8 gives
\(\|P\|_\infty\ll U^{-.99}\), \(\int|P|^4\ll H^{-1}U^{-3.96}\).
Average the v-prefix in (6) over translations \(1\le j'\le H\),
costing \(O(H/Z)\) by boundedness. Orthogonality writes the translated
mean as
\[
 (ZH)^{-1}\sum_{v\le Z}\int_0^1
  P(\xi) F_v(\xi)G_v(\xi)\,d\xi,\quad
 F_v=\sum_{j'=1}^H f_a(v+j')e(j'\xi),\
 G_v=\sum_{i=1}^{5H}g(v+i)e(-i\xi).
\]
For \(|P|\le U^{-1.05}\), Parseval and Cauchy give \(O(U^{-1.05})\).
Else the set has measure \(O(H^{-1}U^{.24})\); there use
\(|G_v|\le5H\) and \(\sum_v|F_v(\xi)|\ll ZH U^{-.8}\) **for each
fixed** \(\xi\) to get \(O(U^{.24-.99-.8})\). No adaptive-frequency
short-sum estimate is needed. Summing over a preserves the bound.
The q and d' weights per I and bin sum to at most \(S V_*\). Summing
over the bins and subsets, the total error from (6) is
\[
 \ll S V_*\, 2^J\eta^{-1}U^{-1/20}\ll S V_*\,\eta .                \tag{7}
\]

## 5. Why the spectral estimates still apply

Take all four canonical endpoint restrictions of the original graph
(padding degree, padding density, forbidden-site, center degree).
Deleting their failures from (5) costs \(O(SV_*\eta)\) over all bins.
Indeed \(|f|,|g|\le1\), the new masks have modulus at most one, and
\(|1_{p\mid n}-1/p|\le1_{p\mid n}+1/p\); hence the cost is bounded
by the same two **positive** shifted source losses in item 6 of the
audit, at shifts 0 and \(2dq\), respectively. Nothing here extends a
signed estimate by a monotonicity assertion.

We give the directional test in detail since a single real quadratic
form cannot in general separate two endpoint functions. First work with
real bounded f,g in the retained sum; for the complex case expand their
real and imaginary parts into four such tests **only at this stage**.
Split the smaller endpoint n by \(a_0=n\bmod4\). As \(r=dq\) is odd,
the larger endpoint has residue \(a_0+2\bmod4\), different from that of
the smaller one. For this piece take one real test function equal to f
on the first class, g on the second, zero elsewhere. The symmetric gate
on two positions requires the **smaller** ambient endpoint to be
\(a_0\bmod4\), to be \(b r\bmod l_0\), and the q-thinning condition
in §3. The tuple product d is an argument of the gate and
\(q=|\mathrm{gap}|/(2d)\) is determined on every eligible edge;
take the gate false if not integral or not positive. Hence this is
a legitimate symmetric restriction, not a new weight in the walk law.

For a block origin t, local positions \(i,i'\) have ambient coordinates
\(t+i,t+i'\) (a fixed offset in the convention is harmless).
Freeze \(t\bmod 4l_0\), obtaining at most \(4l_0\) deterministic gates
on local positions and d. Apply source item 4 with **consecutive**
origins, \(l=1,\ E=\{2\}\). By the union bound the fraction bad for
any such gate is at most
\(4l_0\exp(-2\lfloor U\rfloor)\); this tends to zero exponentially in U,
uniformly for our moving modulus. Thus we may select the correct
pre-frozen gate at every origin. This does not infer uniformity over
arbitrary adaptive gates. The good-block vector test now uses the
unconditional consecutive-origin mean from item 5; that vector is fixed
on ambient sites, independent of which frozen gate was selected. The
uniform deterministic bound of item 5 pays for bad blocks.

More explicitly, the symmetric quadratic test equals twice U times
the sum of the retained increasing-edge summands inside the block:
the two factors \(5^{\omega_{Q_p}/2}\) cancel the two denominators
in [IntegerEdges:38–52](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/IntegerEdges.lean#L38-L52).
After division by \(2UM\), the mean over origins is bounded by
\[
 \ll \frac{S K (2e^{150}\sqrt W)^J}{U}
     + \frac{ K(8W)^J 5^{400\log U}}{U}\,4l_0 e^{-2\lfloor U\rfloor}.
\]
The displacement is at most \(2e^{100U+1}\), and the retained
one-orientation row absolute sum is bounded by
\(D_0=(K/U)5^{400\log U}(8W)^J\); see W/RetainedEdgeRows:37–61,
where the proof only uses absolute bounds on the two endpoint factors.
Alternatively sum first over q using the padding-density cut and then
over d via \(\prod_i(\omega_{P_i}(n)+V_i)\le(8W)^J\) on kept sites.
Averaging overlapping blocks of length \(M=\lceil e^{103U}\rceil\)
with \(N=\lfloor T_j\rfloor\) origins gives interior multiplicity
\(M-2dq\) and at most \(2M\) boundary sites. Thus the prefix cost is
\(O(D_0(e^{100U}/M+M/N+1/N))\). All terms other than the first
displayed term are exponentially small for fixed W. There are
\(O(U/\eta)\) bins; since \(V_*\ge W^J\), their total divided by
\(SV_*\) is
\[
 \ll e^{5J}(2e^{150}/\sqrt W)^J+O(e^{-U/2})\ll\eta.
\]
Together with (4), (7) and the deletion estimate this proves (3). The
specific gain is \(L^{-c+4\delta}\), however impractical its onset.

## 6. Holomorphic extension and the full small-cofactor rectangle

Use the scalar-counting variant of the interpolation (also suggested
independently by the correlation and lead lanes). Given real \(\tau\)
and complex z, define a multiplicative function \(f_{z,\tau}\) by
\(f_{z,\tau}(1)=1\) and, for every \(k\ge1\),
\[
 f_{z,\tau}(p^k)=
 \begin{cases}
 z\bigl(p^{ik\tau}-p^{i(k-1)\tau}\bigr),&p\le T,\\
 (-1)^k,&p>T.
 \end{cases}                                                     \tag{8}
\]
This uses the same z at every positive exponent of a given small prime,
not \(z^k\). For \(|z|\le1/2\) this is one-bounded and
\(\sum_{p\le4Xe^{3U}}|f_{z,\tau}(p)+1|/p
 \le2\log\log T+O(1)=2\delta\log\log X+O(1)\).
The same construction with independent real \(\tau'\) supplies g.
Consequently
\[
 P_Y(z)=Y^{-1}\sum_{m\le Y,\ m\ {\rm odd}}
             f_{z,\tau}(m)f_{z,\tau'}(m+2)
\]
is a **holomorphic polynomial**, not a Hermitian correlation.
The real and imaginary splitting in §5 is a pointwise proof of the
inner estimate; it does not change this definition. Equation (3) gives
\(\max_{|z|=1/2}|P_Y(z)|\ll L^{-c+4\delta}\).

For \(|z|\le2\), the absolute value of (8) is bounded on positive
integers by \(4^{\omega_{\le T}(n)}\). For every \(R\ge1\)
\[
 \sum_{n\le R}16^{\omega_{\le T}(n)}
 =\sum_{\substack{a\ {\rm squarefree}\\P^+(a)\le T}}
       15^{\omega(a)}\lfloor R/a\rfloor
 \le R\prod_{p\le T}(1+15/p)\ll R(\log T)^{15}.                   \tag{9}
\]
The sum includes \(a=1\). By Cauchy in m,
\(\max_{|z|=2}|P_Y(z)|\ll L^{15\delta}\).
The radius 1 is the geometric mean of \(1/2\) and 2, so Hadamard's
three-circle theorem yields
\[
 |P_Y(1)|\ll L^{-c/2+19\delta/2}.                                \tag{10}
\]
The bound is uniform in \(\tau,\tau'\); vanishing identically poses no
issue.

At \(z=1\), put
\[
 F_\tau(n)=\sum_{\substack{B\mid n\\P^+(B)\le T}}
                      B^{i\tau}\mu(n/B).
\]
This includes \(B=1\). The local factors agree with (8) at every
\(p\le T\), including \(k=1\), and at \(k=1\) for \(p>T\).
Thus the only disagreement is when \(p^2\mid n\) for some \(p>T\),
where \(F_\tau(n)=0\). By (9) applied to \(n=p^2n'\), the squared mass
of this error up to \(3X\) is \(O(X(\log T)^{15}/T)\). Cauchy gives an
error \(O(X(\log T)^{15}/\sqrt T)\) in the two-point sum. Subtract the
two prefixes Y and X in (10). It follows that uniformly in the two real
twists,
\[
 \left|\sum_{X<m\le Y,\ m\ {\rm odd}} F_\tau(m)F_{\tau'}(m+2)\right|
   \ll X L^{-c/2+19\delta/2}.                                    \tag{11}
\]

To cut off **B itself** and not only its prime factors, choose
\(\Delta=L^{-c/8}\) and a smooth compactly supported real function
\(\psi_\Delta(t)\) equal to t on \([0,1]\), zero for \(t\ge1+\Delta\),
with bounded sup norm, first derivative of bounded \(L^1\) norm and
second derivative of \(L^1\) norm \(O(\Delta^{-1})\). One can multiply
t by a fixed smooth low cutoff below zero and a rescaled upper cutoff.
Its Fourier transform has \(L^1\) norm \(O(1+\log(1/\Delta))\) by
integrating the minimum of the zeroth, first and second derivative bounds.
Fourier inversion against
\((\log T)\psi_\Delta(\log B/\log T)\) on each side uses (11) at
\(\tau=2\pi\xi/\log T\) and the independent analogous \(\tau'\).
The smoothed double sum is
\[
 \ll X L^{-c/2+23\delta/2}(1+\log L)^2.                            \tag{12}
\]
Every integer \(B\le T\) passes \(P^+(B)\le T\). For the boundary error
it is enough to count all \(T<B\le T^{1+\Delta},\ Q\le T^{1+\Delta}\)
and the transposed pairs. For odd m only odd coprime B,Q can occur; CRT
bounds the m-count by \(O(X/(BQ)+1)\). The total with weights bounded
by \(O((\log T)^2)\) is therefore
\[
 O\left((\log T)^2
    \left[X(\Delta\log T+1/T)(1+\log T)+T^{2+2\Delta}\right]\right)
 \ll X L^{-c/8+4\delta}+X^{o(1)}+O(XL^{3\delta}/T).
\]
These estimates prove (1) with slack. In particular the three-circle
trick applies to the signed two-variable aggregate, not to a sup over
B,Q after removing the Möbius signs.

## 7. Fixed-power prime marks on both sides

It suffices by four-way decomposition of each mark to consider
\(0\le\alpha_p,\beta_p\le1\). For \(t\in[0,1]\) define a multiplicative
polynomial \(a_t\) with \(a_t(1)=1\), the following local values for
\(k\ge1\), and marks set to zero outside their indicated support:
\[
 a_t(p^k)=
 \begin{cases}
 (-1)^k,&T<p\le e^U,\\
 \mu(p^k)+t\alpha_p\mu(p^{k-1}),&p>X^\epsilon,\\
 \mu(p^k),&\text{otherwise}.
 \end{cases}                                                     \tag{13}
\]
For sufficiently large X the first and second ranges are disjoint.
The marked local values are \(-1+t\alpha_p,-t\alpha_p,0,\ldots\);
hence one-bounded. The prime discrepancy is \(O_\epsilon(1)\) by
Mertens, uniformly in the marks. Make \(b_{t'}\) with independent
\(t'\in[0,1]\) and marks \(\beta\). The sum of
\(a_t(m)b_{t'}(m+2)\) on our interval, odd m, is
\(O_\epsilon(X L^{-c+4\delta})\) by (3). For \(n\le3X\) at most
\(\lceil2/\epsilon\rceil\) distinct primes above \(X^\epsilon\)
divide n. Thus the bivariate polynomial has bounded degree in each
variable. Interpolate on the product of two equally spaced grids of
degree plus one points in \([0,1]\): extracting coefficient \(tt'\)
costs only a constant depending on \(\epsilon\).

At each n the linear coefficient is exactly the marked divisor sum
with background Möbius modified only on powers in \(T<p\le e^U\).
Outside \(\bigcup_{p>T}\{n:p^2\mid n\}\) it agrees with \(A_\alpha\).
There are \(O(X/T)\) exceptions up to \(3X\), and both the coefficient
and the desired sum have magnitude \(O_\epsilon(1)\). This proves (2).
Per-prime complex twists and restrictions can be arbitrary; arbitrary
joint weights in two primes have not been asserted. For fixed power
bands, multiplying back the two logarithms by expanding them into
separate products and partial summation at best gives
\(O_\epsilon(X L^{2-c+4\delta})\) here, still far from \(o(X)\).

## 8. Optional stronger modulus observation, not used for (1)–(2)

The centered **retained operator alone** admits further conductors.
For fixed E and h, the comparison in source item 3 is uniform in the
positive progression step once it is coprime to the two prime pools.
In B/ActualPrimeAffineWordComparison:59–115 the only use of the
step-prime condition is line 115, furnishing precisely this coprimality.
B/ActualAffineIntervalMatrix:42–122 uses the step only inside that
comparison and translation, with arbitrary origin; the residue trace
itself is at fixed E,h. B/ActualAffineSpectralTail:44–69 and
B/ActualAffineCompression:54–108 add no step dependence.
Therefore on paper one can take a moving modulus R coprime to every
pool prime, group origins by \(t\bmod R\), and use **one fixed
symmetric gate per class**. If every progression has length at least
\(\exp(U^A/2)\), the bad fraction averaged over the classes is still
\(\le e^{-2\lfloor U\rfloor}\) by weighting by their actual lengths.
On the good classes use the operator bound first, then the
consecutive-origin norm of the full ambient test vector as in §5.
For any fixed \(\kappa>0\), \(R\le X^{1-\kappa}\) is admissible
after choosing a slightly smaller U so \(e^{U^A/2}\le X^\kappa/2\).
For example use \(U=(\kappa\log X)^{1/A}\) if \(0<\kappa<1\).
This is an adaptation of intermediate quantifiers, not the literal
outer theorem with moving E. It supplies an ambient bound, not
a \(1/R\) improvement. No claim that this pays the full progression
problem is used.

## 9. Validation boundary

The dependencies on 007 are specific: the proof needs a genuine
*centered* trace with frozen edge masks, a positive deletion majorant,
and the uniform short exponential theorem. Neither the root fixed-form
statement, a low-order congruence match, nor an uncentered raw operator
norm implies (1). The theorem pays the stated rectangle only under
the double recentering and leaves the large determinant rows unresolved.
