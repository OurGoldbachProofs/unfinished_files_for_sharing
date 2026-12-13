# R8. Paying a two-parameter region by a common-zero window and a sparse Gauss sum

**Paper result for audit.** This extends [R7 signed arcs](../../round07/correlation/signed-arcs.md) for the true signed rough inputs, not yet for arbitrary row selectors. It does not prove the required complementary integral is small. Its analytic inputs are classical; in particular it uses neither a zeta-only exponent for characters, nor the asserted preprint zero-free half-plane.

## 1. Shape, domain and cost

Take $1/4\le a,\beta<1/3$, $m\in I=(X,2X]$, $n\in I'=I+2$, and the true
$$
 F(m)=1_I(m)R_a(m)(\lambda(m)+d),\qquad
 G(n)=1_{I'}(n)R_\beta(n)(1-\lambda(n))/2
$$
of R7, where $0\le d<1$, $R_a(m)=1_{P^-(m)>X^a}$ and $\lambda=(-1)^\Omega$. Keep $e(t)=\exp(2\pi it)$, $L=\log X$, $S=2\prod_{p>2}(1-1/(p-1)^2)$, $H=SX/L^2$ and
$$
 \mathcal C(U)=H^{-1}\int_U\widehat F(\alpha)\overline{\widehat G(\alpha)} e(2\alpha)\,d\alpha,
 \qquad \widehat F(\alpha)=\sum_m F(m)e(\alpha m).
$$
Fix $0<\delta<1/12$, $\theta=5/6-\delta$, $u=\min(a,\beta)$. Form the **union**, not the multiplicity sum,
$$
 \mathfrak D=
 \bigcup_{r\le X^u}\ \bigcup_{\substack{c\bmod r\\(c,r)=1}}
 \{\,\alpha:\ \|\alpha-c/r\|\le X^{\theta-1}/r^2\,\}.
$$
Then
$$
 \boxed{\mathcal C(\mathfrak D)=
 \left[(1+d)\log\frac{1-a}{a}-(1-d)(1+c_3(a))\right] (1+c_3(\beta))+o(1).} \tag{1}
$$
Here $c_3(a)=\int_1^{1/a-2}\log z\,dz/(1+z)$. The same argument allows prime G alone, deleting $c_3(\beta)$, and any fixed real d. In particular it applies to $a=.265,\ d=-.14$ with prime G, giving the same limiting main term as [the P test](../../round07/lead/curved-window.md), **not** another reduction to subtract from it.

Arcs of one dyad of denominators are disjoint, but the whole collection need not be. We give priority to the smallest denominator containing a point. If a center $c/r$ has its arc cut by one with denominator $s<r$, then spacing gives $1/(rs)\le 2X^{\theta-1}/s^2$, hence $s\le 2rX^{\theta-1}$. The nonzero integer $cs-ar$ (using a lifted numerator a here only) has absolute value $\le 2rX^{\theta-1}/s$. For fixed s and integer difference h there are at most $(r,s)$ choices of c modulo r, and only h divisible by $(r,s)$ are possible. Thus at most $O(rX^{\theta-1}/s)$ choices of c per s are cut. In all, the number at r is
$$
 O(rX^{\theta-1} L).\tag{2}
$$
This handles partial cuts as well as discarded arcs. All moduli in the proof are below the rough prime factors, hence even when non-squarefree both inputs are units on the required residues.

## 2. Classical inputs and smooth prime axes

Use exactly the primitive-family bound stated in [Koukoulopoulos, *Primes in short arithmetic progressions*, p. 2, (1.2) and the following lines](https://arxiv.org/pdf/1405.6592#page=2):
$$
 \sum_{f\le Q}\sum_{\chi\bmod f}^{*} N(\sigma,Y,\chi)
 \ll_\epsilon (Q^2Y)^{(12/5+\epsilon)(1-\sigma)}
    \log^{14}(2QY),\quad 1/2\le\sigma\le1,\quad Y\ge2.\tag{3}
$$
This form with epsilon **inside** the coefficient of $1-\sigma$ is useful close to 1. It follows from Montgomery and Huxley as identified there. Also use the [same source p. 5, just before (2.3)](https://arxiv.org/pdf/1405.6592#page=5): for any fixed $D,A$ a primitive character of conductor $\le L^A$ has no nontrivial zero with real part $\ge1-D\log L/L$ up to height X for large X. This is the usual Korobov–Vinogradov zero-free region for small conductors and Siegel's theorem; there is no effectivity claim. The single conductor-one pole is kept separate.

Discard the quartic endpoint and replace prime-product layers by ordered tuples divided by the appropriate factorial as in R7 §3. Smooth each *prime-axis cutoff* into its allowed range with transition width $L^{-100}$ relative to the endpoint. Use a smooth dyadic partition of unity on the axes; smooth the product interval into its allowed interval with the same relative transition. The number of integers lost to product edges is $O(X L^{-100}+1)$. At a factor edge of scale M it is bounded by $\sum_{p\ {\rm in\ edge}} O(X/p)\ll X(L^{-100}+1/M)$, so even with polynomially many (at most $O(L^3)$) boxes the changes, except for the already paid quartic endpoint, have squared norm $\ll X L^{-90}$. All layer multiplicities are bounded. Parseval on the **union** thus transfers (1) between the sharp and smoothed problem at $o(H)$ unnormalized cost. Denote the smoothed coefficients by $F_*,G_*$. From here onward any negligible amount from smoothing is charged only on a disjoint union.

On a dyad $R\le r<2R$ set $Y=X^\theta/R^2$. We may take $R\le X^u$ and $Y\ge X^{1/12}$, with all r truncated at $X^u$. A box of j prime axes, $j\le3$, has lengths $M_i\gg X^{1/4}$, $\prod_i M_i\asymp X$. Before the common smooth product cutoff, its polynomial is
$$
 D_\chi(t)=\prod_i \sum_p w_i(p/M_i)\chi(p)p^{it}.
$$
Here each $w_i$ is compactly supported in $[1/2,4]$, with derivatives $O_j(L^{100j})$ of order j; throughout $\chi$ denotes a primitive character, allowing conductor 1. For $|t|\le100Y$,
$$
 |D_\chi(t)|^2
 \ll L^{C_0}\left(X+1_{f=1}X^2(1+|t|)^{-J}
   +\sum_{\substack{\rho=\sigma+i\gamma\ {\rm nontrivial}\\
                    \sigma\ge1/2,\ |\gamma|\le200Y}}
     X^{2\sigma}(1+|t+\gamma|)^{-J}\right) .\tag{4}
$$
Take a fixed large J, for example 500, with $C_0$ fixed accordingly.

To verify (4), put $h_i(y)=w_i(y)/\log(M_i y)$. Mellin inversion of $h_i$ against $-L'/L(s-it,\chi) M_i^s$ on $\Re s=2$ gives the prime sum after subtracting prime powers, which cost $O(\sqrt{M_i} L^2)$. Move to $\Re s=-1/2$. On that line the functional equation and absolutely convergent reflected series bound the logarithmic derivative by $O(\log(2f(2+|\Im s-t|)))$. The only other residues are the possible pole, the zeros $\rho+it$, and a possible trivial zero at $it$. This is the standard smooth explicit formula: choose horizontal endpoints avoiding zeros by $\gg1/\log(2f(2+|\Im s-t|))$, possible by the $O(\log(2f(2+|v|)))$ zero count in a unit strip at height v; the local partial fraction expansion there gives a log-squared bound on the horizontals. The Mellin transform decays as $O_J(L^{C_J}(1+|\Im s|)^{-J})$ throughout the strip. Terms below real part $1/2$, or with $|\gamma|>200Y$, cost $O(\sqrt{M_i}L^{C_J})$ by the unit-strip count and $Y\ge X^{1/12}$. Thus each axis has the analogous first-power bound with $M_i$ replacing X and exponent $\sigma$ in place of $2\sigma$.

Crucially these axes use **the same character, zeros, and frequency t**. Regard the square-root term, the pole and the zeros as atoms with exponents $1/2,1,\sigma$, respectively, and positive masses $1,(1+|t|)^{-J},(1+|t+\gamma|)^{-J}$. Their summed mass is $O(L)$. With $M=\prod M_i$ and $\nu_i=\log M_i/\log M$, Jensen gives
$\sum w M_i^\sigma=\sum w(M^\sigma)^{\nu_i}\le(\sum w)^{1-\nu_i}(\sum w M^\sigma)^{\nu_i}$.
Multiply over i and use weighted Cauchy once to square. This proves (4), with harmless fixed log powers. No separate zero-density loss at the shortest prime factor appears.

## 3. Paying the regular spectrum with the correct scale

Choose $\epsilon>0$ so $\kappa=2-\theta(12/5+\epsilon)>0$. Given any fixed, sufficiently large D, call a primitive character exceptional if it has a zero with $\sigma\ge \sigma_0=1-D\log L/L$ and $|\gamma|\le200Y$; **do not** include the pole yet. By (3) there are at most $O(L^{C_1})$ such characters for a fixed $C_1=C_1(D)$ on the dyad, since $(2R)^2(200Y)=800X^\theta$. Summing and integrating (4) over all nonexceptional primitive characters of conductors $\le2R$, ignoring the pole term on its right side for this estimate only, costs at most
$$
 \ll L^{C_2} \left(X^{1+\theta}+X^2 L^{-\kappa D}\right).\tag{5}
$$
Indeed group the zeros by strips of real-part width $1/L$. Each strip with left endpoint s costs at most
$O(X^{2s}(800X^\theta)^{(12/5+\epsilon)(1-s)}L^{14})$, and $1-s\ge D\log L/L$ up to a harmless $1/L$ rounding. The weight in t is integrable. The exponent $C_2$ can cover all boxes and does not depend on D. Choose D so that (5) is $O(X^2 L^{-100})$.

For clarity on the uncertainty conversion, write $z=X\xi$, and write $w(x/X)$ for the smooth common cutoff, supported on $[X,3X]$ in x. The primitive additive transform $P_\chi(\xi)=\sum_m F_*(m)\chi(m)e(\xi m)$, or its G counterpart, is on each box the integral
$$
 (2\pi)^{-1}\int_\mathbb R D_\chi(t) X^{-it}K_z(t)\,dt,\quad
 K_z(t)=\int w(e^v)e(z e^v)e^{-itv}\,dv .
$$
When $|z|\le Y$ and $|t|>100Y$, integration by parts J times gives $\ll_J L^{100J}|t|^{-J}$, by the first derivative bound with the phase scaled by t. Summing even the trivial bounds on all axes and characters gives negligible error. For a function D restricted to $|t|\le100Y$ the operator above has $L^2(dt)\to L^2(dz)$ norm $O(1)$: apply Plancherel in v, set $y=e^v\in[1,3]$, and apply it again in y. In particular the switch back to $d\xi$ supplies a factor $X^{-1}$ in the squared norm. Consequently, excluding conductor one and exceptional characters,
$$
 \sum_{f\le2R}\sum_{\chi\bmod f}^{*,{\rm reg}}
   \int_{|\xi|\le Y/X}|P_\chi(\xi)|^2\,d\xi\ll X L^{-90}.\tag{6}
$$
The exponents 100 and 90 can be increased first by increasing D.

At each modulus r, expand the additive numerator via characters on the units. An induced character from conductor f has exactly the primitive polynomial since the supports are units; its coefficient on the numerator c has modulus at most $\sqrt f/\varphi(r)$ and character dependence in c. Orthogonality in c therefore bounds the squared norm of the regular part summed over all numerators by $\sum_{f\mid r}(f/\varphi(r))\sum_\chi^{*,{\rm reg}} |P_\chi(\xi)|^2$. Each f costs $O(L)$ after summing over the dyad's multiples, by $\varphi(r)^{-1}\ll L/r$. Enlarging to full arcs is legitimate for this nonnegative energy. By (6), and even after summing over the dyads, the regular part has squared norm $O(X L^{-85})$ on the union. Thus its pairing with the full opposite transform costs $o(H)$ by Parseval. On the disjoint assignment, the remaining part also has norm $O(\sqrt X)$ by subtraction.

## 4. The pole, sporadic characters and cut edges

For each dyad $R>L^A$ with fixed $A>4C_1+100$, include conductor one in the exceptional list for both F and G. For the complete arcs, sum over the reduced numerator c **before** taking absolute values. The fixed shift supplies the frequency-2 Gauss sum of a product character, bounded by $3\sqrt r$ by [R7 §4](../../round07/correlation/signed-arcs.md). A primitive pair of conductors f,g thus costs at most
$$
 \ll X L^2 R^{-3/2}\sqrt{fg}\,
          \#\{r\asymp R:[f,g]\mid r\}
 \ll X L^2 R^{-1/2}.\tag{7}
$$
We used $\int |P_\chi(\xi)P'_\psi(\xi)|d\xi\ll X$ on any interval of length at most 1 by Parseval, with $P'$ the opposite transform; the full widths may vary with r but are independent of c. To subtract parts assigned to smaller denominators do not assume Gauss cancellation on a truncated numerator set. Instead use (2) with the same absolute integral bound. Each pair costs at most
$$
 \ll X L^3 X^{\theta-1}\frac{\sqrt{fg}}{[f,g]}\ll L^3 X^\theta .\tag{8}
$$
Both (7) and (8) are $o(H)$ even after $O(L^{2C_1})$ pairs and $O(L)$ dyads. Using Parseval on marked pieces whose multiplicity was not removed would not have justified (6)–(8).

For the initial dyads $R\le L^A$, there are no exceptional zeros at all for large X by §2: here $200Y<X$, $f\le2L^A$. Only the conductor-one pole requires care. On the exterior portion $L^B<|z|\le Y$ choose a sufficiently large fixed B. For $|t|<L^B$ the kernel is nonstationary there, $|K_z(t)|\ll_J L^{100J}|z|^{-J}$; its integral against even a trivial bound on D has arbitrarily small log-power cost in squared norm by choosing B. For $|t|\ge L^B$ the pole term on the right of (4) has integral $\ll X^2 L^{C_0-B(J-1)}$, again negligible. Thus (6) applies on these exterior portions also to conductor one. There is no presumption that the pole itself is a zero.

The remaining arcs have polylogarithmic denominator and common radius $L^B/X$, comfortably inside their assigned windows. They are not cut by earlier denominators. Use [R7 §3](../../round07/correlation/signed-arcs.md) with the fixed exponent bounds enlarged to cover these moduli and widths. One may go back to the original sharp transforms on this disjoint set by §2. The absolutely convergent rational factor is S; the full continuous integral uses the shift $+2$ and gives (1). This completes the claimed calculation.

## 5. What is left

At denominator scale $R=X^\rho$ and additive offset $T=\max(1,X\|\alpha-c/r\|)=X^\tau$, the new domain reaches
$$
 0\le\rho\le u,\quad 2\rho+\tau\le5/6-\delta .
$$
The complement is exactly the set missing *every* admissible reduced approximation in §1. For an assigned rational approximation, the two independent obstacles outside the domain are:

1. $\rho>u$: primes of the input may divide the modulus. It is not legitimate to drop the zero classes for free when summing many arc energies.
2. $2\rho+\tau>5/6-\delta$: in (5) the mass cap near real part $\sigma$ has normalized exponent $((2\rho+\tau)(12/5+\epsilon)-2)(1-\sigma)$. At the scaling $T\asymp X/R^2$ this is positive for $1/2<\sigma<1$ with this density majorant. The Gauss saving was justified for a sparse list of characters only, not for this whole set. Even a density coefficient exactly 2 alone would give no log margin at equality. The scale $X/R^2$ is not a uniform disjoint Farey cell width; actual edge cuts need a separate count.

The union has measure $\ll X^{\theta-1}L=o(1)$. Being able to evaluate it does not imply smallness on its complement. The remaining normalized integral must satisfy the same one-sided thresholds as [R7 §5](../../round07/correlation/signed-arcs.md), now with $\mathfrak D^c$ as its domain. All earlier arcs for this signed problem lie inside $\mathfrak D$ eventually but **their main terms are not added again**.
