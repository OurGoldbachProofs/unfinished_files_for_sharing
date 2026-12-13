# Independent review of the hard cutoff in the signed prime test

12 December 2026, spectral. All four audit 78 bindings matched on first read. The original bytes hash to 74899bc01d44b3fd977fa6d42345ec60737df3149c651c66e23d2dd0d400e16c. The [revised proof](compact-bridge.md) matches audit 79 at SHA-256 09991a6ac5faedb1cc3d85142b7cbb5e5327916fffb319cea4910058dcf1e879.

**Paper pass on the revised bytes.** The original bracket estimate in §2 had an unsupported factor $e^{-\gamma}$. I reported it and verified bytewise that the revision only deletes this factor. Both floors, the finite-band approximation and the implication on a miss survive. I use the [reviewed signed criterion](audit-bridge.md), its [arithmetic inputs](asym-four.md), including the Karalis–Cleveland preprint, and the [reviewed compact Fourier estimate](audit-ford-compact.md). No signed Type II upper bound is proved by this deduction.

## 1. The two Rosser sums and the exact comparison

Take for example $0<\eta\le10^{-4}$, decreasing it after fixing $\varepsilon,\Phi$. Then $\eta<E'/2$, $s=\kappa/\eta>2$ and $E'+\kappa=.027$. I checked Iwaniec's printed pp. 308–309 and p. 313, especially Lemma 3 (12)–(13). For distinct primes in decreasing order the upper or lower rule tests the cube of the current prime times all earlier primes at each odd or even position respectively. A failed first prefix makes the omitted inclusion-exclusion group nonpositive for the upper rule and nonnegative for the lower. The support lies strictly below the level by the last tested prefix, with a possible single untested prime in the lower rule smaller than its level. Here $x^\eta\le(x^\kappa)^{1/2}$ as needed for (13).

The reciprocal Euler product for density $1/(p-1)$ satisfies Iwaniec's dimension-one bound uniformly after arbitrary prime deletions, by comparison with Mertens and the extra factors $1+1/(p(p-2))$ for odd $p$. The prime 2 divides $N$. Restriction to any retained subset preserves the original prefix tests. Thus the bounds for $Z_0^\pm,Z_1$ hold for these very coefficients, including after deletions. The levels multiply to $x^{.027}$, with unique factorization between $U_0,U_1$ and all indices coprime to $N$. Write
\[
 U=\Lambda_0^+\Lambda_1,\quad D=\Lambda_0^-\Lambda_1,\quad
 J(m)=1_{P^-(m)\ge x^\eta}\Lambda_1(m).
\]
Then $0\le J\le U$. Also $D\le J$ except possibly on multiples of primes $\ell\mid N$ below $x^\eta$.

For the upper product the [conditional square calculation](two-weights.md) with radius exponent $R=.065$ gives
\[
 Z_0^+Z_1\le (F(s)e^\gamma+o(1))V_0V_1,\quad
 0\le\sum_{(e,f)=1}\frac{\lambda_e^+\rho_f}{ef}
 \le (F(s)e^\gamma+o(1))\frac{V_0V_1}{RL},
\]
where $\lambda_e^+$ denotes the product coefficients. Indeed, conditioning on the second marks deletes exactly the first primes hit, and the two disjoint retained subsets give the product of their bounds. The tilt normalizer for the union cancels the same leading constant of the square's denominator. This square can be chosen once since the union is fixed across the cells. Mertens gives $e^\gamma V_0V_1=(2/E'+o(1))S/L$, with the tail from prime divisors of $N$ above $x^{E'/2}$ negligible.

For either product the [model calculation](variable-rosser.md) gives $xT_B Z_0^\pm Z_1/(2S)+O_A(xL^{-A})$. The absolute coefficient bound is one, $qe\le x^{.547}$, and restoring factors of $e$ above $y$ costs relative $O(L/y)$ against the absolute sums. In the four-row proof center the actual upper product with $T_B Z_0^+Z_1$. The $13$ row discards a nonnegative incidence with a negative sign. The other three discard nonpositive centers and use the nonnegative joint majorant before expansion. The two displayed upper bounds therefore multiply both old costs by $F(s)E/E'$ to leading order. The argument uses the independent full array below exponent $.027$ and the same $df$ range, at most $3(.15401)+.130=.59203<.5981$. This proves (2) before the factor $3/2$.

For the switch to $J$, pointwise $wJ-wU\le b(U-J)$ since $a\ge0$. The model vanishes on the exceptional multiples with $\ell<y$. For $\ell\ge y$ on the exception, $D-J\le\Lambda_1$ by the lower Rosser property. Its total possible positive model error on a cell is
\[
 \ll C_y L\left(xL/y+x^{.547}\right)=o(\Pi)
\]
by counting multiples of $qe\ell$, with $e$ now a high-support divisor. Thus the normalized switch cost is bounded by
\[
 \frac{L}{S} T_B Z_1(Z_0^+-Z_0^-)+o(1)
 \le \frac{2}{E'}T_B(F(s)-f(s))+o(1).
\]
In particular the upper $e^\gamma$ from $Z_1$ cancels the reciprocal factor from $V_0V_1$. A lower estimate on genuine prime discrepancies would have the wrong role here.

## 2. Global sign and order of limits

Write $P$ for prime indices in $I$, $C$ for rough composites at threshold $z$, and $B$ for all indices below that roughness threshold. Set $h=H_\Phi-G^\sharp$. Then
\[
 \sum_P a+\sum_B wh=\sum_P b+\sum_I wH_\Phi-\sum_I wG^\sharp-\sum_C wh .
\]
On $P$, $H_\Phi=1$ and $G^\sharp=0$. On $C$, since $t(Y)<1/2-7\varepsilon/4$, $H_\Phi=H$, and the cofactor polynomial and hard indicator equal one on every mark. Thus every overlap count and the bound $-wh\ge bh-ah_+$ on $C$ are unchanged. On all of $I$, the divisor coefficients of $H_\Phi$ are bounded by two and vanish above $x^{1/2-5\varepsilon/4}<x^{1/2-\varepsilon}$.

The added normalized global price is at most
\[
 \frac32\sum_{\mathcal B}T_{\mathcal B}\left[
 (F(s)E/E'-1)c_{\mathcal B}
 +\frac2{E'}(F(s)-f(s))\right]+o_{\eta}(1).
\]
The fixed grid has bounded total harmonic mass and bounded prices. Taking the upper limit in $x$ first, the displayed cost tends to zero as $\eta\downarrow0$. No reselection of cells is needed when a net becomes slightly smaller.

On $P^-(n)<x^\eta$ the mark vanishes. Fourier inversion still gives the product over distinct primes below $z$ of $1-e^{i\xi t(p)}$. The separate large-part sum now costs at most $2\cdot2^6$ as $7(\nu-2\varepsilon)>1$. Hence [the frequency bound](ford-compact.md) gives total normalized cost $O_\Phi(\eta)$, including repeated factors. On the remaining compact support all multiplicities are bounded for fixed $\eta$, and removing nonsquarefree rows costs $O_\eta(x^{1-\eta}L)$. Choose $\varepsilon$ first for the old rough strips, then $\Phi$, then $\eta$ for both new costs. No uniformity for $\eta=\eta(N)$ is required.

## 3. Independent bound on all finite-band errors

For $e\le x^{.30}$ with $P^-(e)\ge x^\eta$ (including $e=1$), one has
\[
 \sum_{n\in I,\ e\mid n,\ P^-(n)\ge x^\eta}(a_n+b_n)
       \ll_\eta x/(eL).
\]
Indeed for $n=ej$ sieve $j$ below $x^{\eta/2}$ and $N-ej$ below that same cutoff or $y$, respectively. The sieving primes are units modulo the multiplier in the sense $(p,e)=1$. The forbidden classes coincide just at $p\mid N$ when both tests occur. The [compact proof §2](ford-compact.md) with no random omissions gives Euler product $\ll S/(\log(x^{\eta/2})\log V)$ for the corresponding second cutoff $V$, and endpoint error $O(x^{.42})$ before weights. The weight costs $O(\log V/S)$ with a constant depending on $\eta$. This proves the claim since $x/e\ge x^{.70}$.

Write $n=pr$ with $p$ least, on squarefree compact rows. Factors dividing $N$ may be discarded and restored at $O_\eta(x^{1-\eta}L)$ cost. The same-band loss takes $e=pp'<z^2<x^{.30}$. Summing first $1/p'$ over the band of $p$, then $1/p$, gives total $O_\eta(\Delta)\Pi+o_{\eta,\Delta}(\Pi)$ by Mertens. The smooth weight pairs $d,pd$ exactly, and changing $t(p)$ to the left endpoint costs $O_{\eta,\Phi}(\Delta)\Pi$ by the bound for $e=1$.

For the high polynomial all marks $q$ divide $r$. Terms excluding $p$ are independent of it. In terms including $p$, its position in decreasing order is last. A change within a band requires a prior admitted prefix $d\mid r/q$ of even length, with $d=1$ allowed. Here $d<x^{E'}$, $p<x^{E'/2}$ because $E'/2$ is a band face, and $|t(d)+3t(p)-E'|\le3\Delta$. Take $e=dp<x^{.0405}$. For each $d$, the possible $p$ have reciprocal mass $O_\eta(\Delta)+o_\eta(1)$ uniformly, including equality. Also
\[
 \sum_d 1/d\le\prod_{\ell\in U_1}(1+1/\ell)\ll_\eta1 .
\]
The incidence count at any $n$ is bounded in terms of $\eta$ alone. This gives the claimed slab estimate without a factor counting the bands. The actual coefficient on $r$ is obtained by these left-endpoint substitutions, imposing $P^-(r)\ge x^{u_{j+1}}$ and squarefreeness. It may be zero-extended off the working range. Choose the mesh after $\eta$ and before $N$.

## 4. Numerical check

I reran the three audit 74 arithmetic files locally with their matching hashes and exit code zero. For $v=10^5\nu$ I computed
\[
 \left\lfloor10^{18}\left(\mathrm{baseline}(v)[1]+\mathrm{boxes}(v,75)[-1]\right)\right\rfloor+
 \mathrm{calc}(v,10,15400).
\]
The three inputs were [the doubled baseline](paired-baseline.py), [paired gain](paired-boxes.py) and [selected mark prices](bridge-price.py). The integer outputs agree with [the numerical audit](audit-bridge-price.md).

| $v$ | Selected boxes | Total in units of $10^{-18}$ | Retained lower bound | Finite-band lower bound on a miss | Sufficient upper target |
|---:|---:|---:|---:|---:|---:|
| 14970 | 2131173 | 689777002350402 | .000687 | .000686 | .000680 |
| 14964 | 2178725 | 82965909802241 | .000082 | .0000815 | .000080 |

Even the rounded starting constants $.00068977,.00008296$ leave $.00000277,.00000096$ for the successive analytic losses. The finite-band column then allows approximation errors $10^{-6},5\cdot10^{-7}$ respectively. All real entries use units of $\Pi$. The strict gaps yield the claimed sufficient implications at each sufficiently large even integer. Neither signed upper target is established here.
