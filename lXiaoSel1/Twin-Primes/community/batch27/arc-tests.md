# The artificial arrays also pass the signed small-arc test

## 1. Scope and what must be tested

Use the notation of [Fourier round 2, (5)](../../route-fourier/round2.md) with **the first** choice of parameters:
\[
 B=L^{256},\quad \eta=.005,\quad
 {\cal A}:B<q\le X^{.32},\quad {\cal B}:X^{.32}<q\le X^{.48},
 \quad |\beta|\le q^\eta/X,\quad H_q=\min(X^{.16},X^{.98}/q^2).
\]
As there take all reduced numerators, with \(\alpha=a/q+\beta\). In this note a in a fraction is a numerator; the rough exponent will be written .265. For an array F on the circle write \(F_>\) for the orthogonal projection, **in the numerator variable at each fixed \(q,\beta\)**, onto the multiplicative characters modulo q of primitive conductor exceeding \(H_q\). For primes this is precisely the notation of (5). On nonunits it would be wrong to extend prime character sums without a correction.

For **each** of the two arrays in [the model](fourier-model.md), \(F=S_i\),
\[
 \int_{\cal A}v_q(\beta)|F|^2 e(-2\alpha)\,d\alpha=o(X),\qquad
 \int_{\cal B}v_q(\beta)(|F|^2-|F_>|^2)e(-2\alpha)\,d\alpha=o(X) .        \tag{1}
\]
The estimates are uniform for \(|v_q|\le1\), measurable and independent of the numerator. Thus even the two signed tests in (5), with this choice of arcs, do not force the one-sided residual in (6). All claims concern the constructed arrays only. The proof below is in addition to the whole-circle sup tests; those alone would not justify (1).

**Preparatory replacements.** Write \(W_\beta=1+X|\beta|\). Both arrays have full integrated power \(D\ll XL\); the deterministic marginal w does too. Replace the arrays first by w and then by its ordered-product version, allowing repetitions with the ordered \(1/k!\) coefficients. For the first replacement undo the final affine matching before comparing to w. Undoing it has full-circle squared cost \(O_A(XL^{-A})\) by Parseval. Before matching the sup difference to w is \(O(\sqrt X L^2)\), and the volume of the arcs is \(O(X^{-.0376})\). The repeated-product correction has full-circle squared cost \(O(X^{1-.265}L^2)\). All these squared costs on the arcs are \(o(X/L)\); the same holds after orthogonal projection. Cauchy proves the replacements are harmless. Denote the resulting ordered weights by b(n). They are nonnegative and bounded by \(O(L)\).

## 2. The primitive sums before accounting for nonunits

Let
\[
 T_d=\sum_{\chi\bmod d}^*\left|\sum_n b(n)\chi(n)e(n\beta)\right|,\quad
 R_G(q,U)=\sum_{d\mid q,\ d\in U}\sqrt{d/q}\ T_d .
\]
For \(Z\le 2X^{.48}\) we will use
\[
 \sum_{d\le Z}T_d\ll W_\beta X L^C
      (1+Z^2X^{-1/2}+ZX^{-1/6}),\qquad
 R_G(q,{\rm all})\ll_\epsilon W_\beta X^{1+\epsilon}\quad(q\le X^{.32}).
                                                                         \tag{2}
\]
Here C is absolute and can be taken as 15 in the **first** estimate if \(Z\le2X^{.1}\). To see this last assertion use R2 (9) as is for the prime case. For fixed \(k=2,3\) use the split into one prime and the other product in [the model §3](fourier-model.md), both lengths \(\gg X^{.265}\), bounded multiplicities, \(O(L^2)\) dyadic boxes, Perron at cost \(O(L)\), and the two multiplicative large sieves. Smooth amplitude and additive phase restored by Abel cost \(O(LW_\beta)\). This proves the claim in this small range.

For the general range the prime contribution follows from R2 (9)–(10): its extra \(Z^{3/2}X^{-1/3}\) is the geometric mean of the other two nonconstant terms in (2). In the three-prime case at least one prime exceeds \(X^{1/3}\), none exceeds \(2X^{.47}\). Specify the first one exceeding \(X^{1/3}\) and use it as the axis; the constraints on the other primes are separate. Use the same argument for two primes both at least \(X^{1/3}\). When the smaller prime r is \(<X^{1/3}\), expand the larger factor with the three-fold Heath-Brown identity as in [short-conductor §3](short-conductor.md), keeping r as the marked axis. Its complementary prime has length \(\gg X^{2/3}\); no endpoint other than the product cut restricts it. The prime-power correction, for \(r\asymp R,\ s\asymp S,\ RS\asymp X\), costs
\[
 \ll W_\beta L^C\sqrt{(R+Z^2)R(S+Z^2) S^{1/2}}
\]
in the first estimate, as there. This fits (2) by \(X^{.265}\ll R\le X^{1/3}\), or by expanding the product of the two parenthesized factors. For a single modulus \(q\le X^{.32}\) the trivial \(O(W_\beta L^C q X^{2/3})\) suffices. The factor \(1/\log s\) is separated as in that proof by the geometric series and Abel before the boxes, with the numerator power on r alone.

After this expansion the product axes have total exponent 1 up to \(O(1/L)\). If they split into two groups of exponents in \([1/3,2/3]\) up to \(O(1/L)\), the two multiplicative large sieves after Perron cost, excluding the common \(W_\beta L^C\),
\[
 \sqrt{X(M+Z^2)(N+Z^2)}
 \ll X(1+ZX^{-1/6}+Z^2X^{-1/2}),\qquad MN\asymp X.
\]
For a fixed conductor d dividing q, use the two ordinary character orthogonalities at that d, replacing \(Z^2\) by d. Summing over divisors costs \(O_\epsilon(X^\epsilon)\) with arbitrary exponent slack. Fixed divisor moments throughout cost only log powers.

Otherwise some axis has exponent \(>2/3-O(1/L)\): greedily cross \(1/3\) if each is smaller. Such a long axis is free, not r and not a Möbius axis. For a fixed modulus d use the original sharp interval: summing the free axis by periodicity at a nonprincipal character costs \(O(dL)\), and multiplying by d characters and the short total \(\ll X^{1/3}\) fits the second estimate in (2). The principal part is harmless. For the first estimate write \(Z=X^\rho\), let A be the short total exponent, and use Perron as in [short-conductor §2](short-conductor.md) at \(T=X^h\). The two hybrid large sieves give the same bound as the preceding display with the mixed term \(ZX^{-(A+h)/2}\) in place of \(ZX^{-1/6}\). This suffices if \(A+h\ge\min(1/3,1-2\rho)\). In the remaining case Pólya–Vinogradov with the full T loss on the long axis and trivial elsewhere costs
\[
 \ll X^{A+h+5\rho/2}\ \le\ X^{\max(5/6+\rho,\,1/2+2\rho)}
\]
up to log factors, by splitting at \(\rho=1/3\). This finishes (2).

## 3. The nonunit correction

Form G on the unit numerators by the usual Fourier expansion on the multiplicative group, but use the primitive values \(\chi^*(n)\) instead of \(\chi(n)\) for a character modulo q. Thus for each term with conductor d the coefficient is
\[
 \frac{\tau_q(\bar\chi;1)}{\varphi(q)}
       \sum_n b(n)\chi^*(n)e(n\beta).
\]
Every n is rough. A nonunit can occur only for \(q=pv,\ p>X^{.265}\) prime, \(v<X^{.215}<p\), with \(n=pm\); the possible p is unique. The n contribution to G has the multiplicative average over the p-unit coordinate: nontrivial characters on that coordinate vanish on n even at their primitive conductor. The resulting exponential there is \(-1/(p-1)\), while the v coordinate contributes \(e(am/v)\). Hence the actual Fourier sum is \(G+U\), where
\[
 U(a)=\frac p{p-1}\sum_m b(pm)e(pm\beta)e(am/v).
\]
Take \(U=0\) if p is absent. Every m in this sum is coprime to v. For a conductor subset E define
\[
 T'_{p,d}=\sum_{\chi\bmod d}^*\left|\sum_m b(pm)\chi(m)e(pm\beta)\right|,
 \qquad R_U(q,E)=\sqrt p\sum_{\substack{d\mid v\\d\in E}}\sqrt{d/v}\ T'_{p,d}.
\]
Projection of U merely restricts its expansion modulo v to E, since the p-coordinate is constant. Because \(\varphi(q)= (p-1)\varphi(v)\), its coefficient magnitudes have sum at most \(\sqrt q R_U(q,E)/\varphi(q)\), by the same Gauss bound as for G.

For \(q\le X^{.48}\), uniformly,
\[
 R_U(q,{\rm all})\ll_\epsilon W_\beta X^{1+\epsilon}p^{-1/2},\qquad
 R_U(q,\{d\le H_q\})\ll W_\beta XL^C\sqrt{H_q/q}.                          \tag{3}
\]
For the proof let \(M=X/p\). Keeping the original log and profile at pm, each k-prime ordered weight at pm equals the \((k-1)\)-prime ordered weight at m times \(1/(1+v_p(m))\): if \(p\nmid m\) all k possible insertion sites cancel the factorial ratio; if \(p\mid m\), each resulting tuple arises \(1+v_p(m)\) times. Replacing this factor by one costs trivially
\[
 O(L\,v M/p)
\]
for the sum of characters modulo v (or after summing over primitive conductors dividing v). For the **second** bound one needs instead a total of \(O(ML^C)\) over all \(d\le\min(v,H_q)\) if using (1) of short-conductor. Do not sum that correction over all conductors: perform the restriction \(d\mid v\) on it **before** charging \(O(LvM/p)\). The inequality \(v<p\) suffices. The amplitude \(\log(pm)/m(\log(pm)/L)\), where the denominator is the profile of the model, costs \(O(LW_\beta)\) by Abel; any prime logarithm can be inserted or removed on its entire range by the same method.

The prime m part obeys the fixed-modulus estimate R2 (10) with size M, since
\(v\le X^{.48}/p < M^{.32}\)
for all large X. For the part with two primes each axis exceeds \(X^{.265}>v\), so the ordinary character orthogonalities modulo v suffice. No m has a prime factor dividing v, and hence the primitive character sums over \(d\mid v\) are exactly the corresponding imprimitive sums. This proves the first assertion. For the second, with \(p=X^c,\ q=X^b\),
\[
 \log_X\min(v,H_q)\le \min(b-c,.98-2b)
       \le(.98-2c)/3 \le (10/49)(1-c)<.2045(1-c).
\]
Both factors of a two-prime m exceed \(X^{.265}>M^{.35}\). If one is \(<M^{.41}\), its partner exceeds \(M^{.59}\) and automatically exceeds \(X^{.265}\) because \(M\ge X^{.52}\). Apply [short-conductor (1)](short-conductor.md) and the preceding correction, giving
\(R_U(q,{\rm low})\ll W_\beta L^C\sqrt{pH_q/v}\, M\), as required.

## 4. Paying the signed tests

Use a dyadic block \(Q<q\le2Q\), trimmed to the corresponding range. For any two projected pieces \(V_1,V_2\) of G or U the complete numerator sum of \(e(-2a/q)V_1(a)\overline{V_2(a)}\) has modulus
\[
                    \ll L^2Q^{-1/2}R_{V_1}(q)R_{V_2}(q)                \tag{4}
\]
by [R2 (7)](../../route-fourier/round2.md): the product of the two characters has Gauss sum at frequency \(-2\) of size \(O(\sqrt q)\). This uses the sign, not an absolute moment.

The G-only proof is [R2 §§4–5](../../route-fourier/round2.md) with (2). To detail the log and power margins, if \(Q\le X^{.1}\) use (8) there directly: the sum in (4) over q is \(\ll W_\beta^2 X^2 L^{32}Q^{-1/2}\); U is absent. After integration the dyadic prices in units of X sum to \(O(L^{32} B^{-.485})\). Above \(X^{.1}\) allow an arbitrarily small \(X^\epsilon\) in all bounds below; the additive factor after integration is \(O(Q^{.015})\) times the stated price for (4) in \(W_\beta^2 X^2\) units. Put
\[
 P(Q,Y)=Y^{-1/2}+Q^{3/2}X^{-1/2}+Q^{1/2}X^{-1/6},\quad
 H_Q=\min(X^{.16},X^{.98}/Q^2).
\]
Dyadic summation of (2) gives
\(\sum_{q\sim Q}R_G(q,\{d>Y\})\ll W_\beta XL^{C+1}\sqrt Q\,P(Q,Y)\);
for all d use \(Y=1\) and add \(d=1\). On \({\cal A}\), use [R2 (8)](../../route-fourier/round2.md) for \(d,e\le\sqrt Q\), and otherwise the single-modulus bound on one side and the dyadic sum on the other. The G-only price is \(\ll Q^{-1/2}+P(Q,\sqrt Q)\). On \({\cal B}\) pay only terms with at least one low leg. On that leg \(R_G(q,{\rm low})\ll W_\beta XL^C\sqrt{H_Q/Q}\) by (2) since \(H_Q\le X^{.16}\). Thus the G-only price is \(\ll\sqrt{H_Q/Q}P(Q,1)\). These have a strict power saving even after \(Q^{.015}\): the worst terms at the outer edges are bounded respectively by \(X^{-.0018}\) and \(X^{-.0028}\) up to constants.

For U against U the uniform price is \(Q^{1/2}X^{-.265}\) by (3), enough through \(Q=X^{.48}\). For U against G on \({\cal A}\) use (3) on U and sum G; this gives \(X^{-.265/2}P(Q,1)\). On \({\cal B}\) a low U against all G costs at most the G-only price. If G is low, use its same uniform low bound and sum U trivially: the price is at most \(H_Q^{1/2}X^{-.265/2}\). Each remains power saving with \(Q^{.015}\). These estimates cover either orientation and the numerator-independent multipliers. This proves (1).
