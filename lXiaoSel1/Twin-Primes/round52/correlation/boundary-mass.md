# R52c · Fixed positive density at the boundary, with common-multiplier mass

This addendum uses [exceptional-rows](exceptional-rows.md), [mixed-offmajor](../lead/mixed-offmajor.md), [moving-cover](moving-cover.md) and, for §3 only, [R51 harmonic-growth](../../round51/correlation/harmonic-growth.md) including its two-axis input. They are project paper arguments. As before, \(L_0=\log Z,\ \ell_0=\log L_0\). Put
\[
       h_0=10^{-13},\quad c_0=10^{-14},\quad T=\sqrt{L_0}\,\ell_0 .
\]

1. In the range \(\sqrt{L_0}\le\log D,\ \log(2D)\le c_0T\), at least a fixed positive fraction \(\delta_0\) of the odd d in **each** interval and multiplier class of moving-cover satisfy its full (2), with the same simultaneous prime progressions, endpoints, signs and any prescribed fixed-power accuracy. No claim of density one on this boundary is made.
2. Fix \(0<c<1/2,\ \beta>0\), put \(H_{\rm int}=Z L_0^{-\beta}\). For some constants \(\delta>0,C>0\) and all sufficiently large Z there is a family of odd squarefree \(a=e r\) with r a prime, and
\[
 \exp(c_0 T/2)<e\le\exp(c_0 T),\qquad Z^c<a<Z^{1-c},\qquad
 |\Omega(a)-\ell_0/2|\le C\sqrt{\ell_0},\qquad
                      \sum_a\frac1a\ge\delta T.                      \tag{1}
\]
For each a and each \(h=\pm2\), at least \(\delta H_{\rm int}/(aL_0^2)\) primes \(y\in(Z^c,Z^{1-c})\), \(y\nmid a\), satisfy
\[
               ay,\ ay+h\in(Z,Z+H_{\rm int}),\qquad ay+h\text{ prime}.
\]
The assigned inputs ay can be chosen distinct across all a for each sign, giving at least \(\delta^2 H_{\rm int}T/L_0^2\) inputs per sign. A single value of \(\Omega(a)\) retains mass \(\gg T/\sqrt{\ell_0}\) and the corresponding input count upon restricting the family. The two signs have different partners; these are not prime pairs with gap 2.

## 1. The precision at one cutoff

Take \(H=h_0\ell_0\) as the analytic precision for \(x\in[Z,8Z]\), not the interval length. With \(L=\log x,\ \ell=\log L\), we have \(H\le10^{-12}\ell\) and
\[
 \log(2D)\le c_0 T < 10^{-7}\sqrt{H L\ell},
       \qquad 10^{-7}\sqrt{h_0}>3\cdot10^{-14}.
\]
Thus for the profiles (3) of moving-cover at a **single** cutoff \(z=L_0^{2M_0 H}\), the off-major estimate holds. The hypothesis \(H=o(\ell)\) in exceptional-rows may be changed to this \(H\asymp h_0\ell\) for these profiles. Here are the checks:

* All Type I powers \(L^{O(H)}=\exp(O(\ell^2))\) are still negligible against \(\exp(cL^{.02})\). The character moduli \(u q\le L^{(4001+o(1))H}<\exp(\ell^3)\), and the Möbius proof with the same Page exception is unchanged.
* In the short-prime bound the log height is \(L+O(H\ell)=L+o(L)\), the ratio \((2A_s+2)/(M_0H)\) is still uniformly below \(c_z/3\), and the \(\exp(-\ell^3/3)\) saving beats the moving \(L^{O(H)}\) factors. The two discarded tails still use a fixed derivative order. The resonant calculation only requires \(\log(L^{A_0})=O(\ell^2)\) and a fixed-power saving from \(f^{-1/2+o(1)}\). The first term summed over u and the Type I terms beat every fixed power by \(H\to\infty\).
* Consequently the aggregate in exceptional-rows (1) has arbitrarily large **fixed** log-power savings. The normalizer of the model, and the fixed-grid and profile counts in moving-cover §§3–4, satisfy the same bounds, since \(\log z=O(\ell_0^2)\) and \(\log w=O(\ell^2)\).

## 2. Density and compatible classes

Use the conditional valuation law of moving-cover §2, valid also with this single z since \(\log z=o(\log D)\). Write \(\gamma=1/(2M_0),\ \lambda=\gamma/32\). In the filled independent odd-prime model the event of no factors in \((z^\lambda,z]\) has probability \(\lambda+o(1)\). Independently the cost up to \(z^\lambda\) is \(\le(\gamma/2)\log z\) except with probability at most \(2\lambda/\gamma+o(1)\). The deterministic shift from the class is at most \(\log(2 L_0^\tau)=o(\gamma\log z)\). Thus the complete small part is at most \(L_0^H\) with conditional probability at least \(\lambda/2\) for all sufficiently large Z. The large-factor square and moment exclusions in moving-cover §2 still have probability \(o(1)\): \(\log\log z=O(\log\ell_0)\), so the mean of the truncated count is \(\ell_0/2+O(\log\ell_0)\). The analytic exclusions in the whole dyad are \(o(|I|/[m,2])\) by the last two sections there. This proves statement 1 with \(\delta_0=\lambda/4\), independent of the fixed class parameters. No independence of the analytic and counting exceptional sets was used.

## 3. Rectangles and squarefree rows

Use the dyads \(D<e\le2D\) entirely inside (1). Use exactly the meshes in [R51 harmonic-growth §§2–3](../../round51/correlation/harmonic-growth.md), at interval length \(H_{\rm int}\), with \(\Delta=L_0^{-\beta}/100\), \(\tau\in(0,.04]\) satisfying \(1/2-2\tau>c\). Choose the fixed primorial \(W=\prod_{p\le R_0}p\), with \(R_0\) large enough for the strict rectangular inequality there **and** \(R_0>100/\delta_0\).

For every one of the \(O(L_0^\beta)\) multiplier cells, \(O(L_0^{1+\beta})\) P values and four sign-class pairs, apply the aggregate in §1 to \(n=u p q\) in the two chosen prime cells, with u the complete z-smooth part of e. The two scales are disjoint, so the input is an indicator. The true e mask extracts each absolute discrepancy with the prescribed sign as in R51; apply the joint u estimate *before* the \(L_0^{2.21}\) profile and coloring loss. For arbitrary fixed \(P_*>0\) this gives \(O_{P_*}(ZL_0^{2.21-P_*})\) total absolute error per cell at one test. Since each rectangle has \(\asymp (Z/D)L_0^{-2-2\beta}\) tuples, the mean maximal discrepancy in the weighted counts divided by the tuple counts is \(O_{P_*}(L_0^{5.21+4\beta-P_*})\) over the dyad, zeroing ineligible rows. Take \(P_*>10+4\beta\). Proper powers and prime logarithms are handled as in R51. Its model calculation with fixed p and BV in q still holds: \(\log w=O(\ell_0^2)\) keeps all moduli below \(\exp(O(\ell_0^3))\), factorial tails beat every fixed inverse log power, the local multiplier is \(S_WG(e)\), not \(S_W\). Consequently at least a fraction \(\delta_0\) of e in \(1\bmod W\) have all four full cell scores \(1+o(1)\) simultaneously at every P. This uses the analytic transfer for two primes, not statement 1 applied twice.

One must not simply take the intersection with a positive-density squarefree set. In \(1\bmod W\) no prime through \(R_0\) occurs, and for larger primes the number of square multiples is at most
\[
        (D/W)\sum_{p>R_0}p^{-2}+O(\sqrt{2D})
            <(\delta_0/20) D/W
\]
eventually. In the same progression the number of distinct primes from \(R_0\) to \(D^{.05}\) dividing e has mean \(\ell_0/2+\log\ell_0+O_W(1)\) and variance at most \(2\ell_0\) eventually by the one- and two-prime count (floor errors \(O_W(D^{-.9})\) in total). Choose C large enough that Chebyshev excludes at most \(\delta_0/4\) of this class when at most twenty omitted primes and r are counted. This leaves \(\gg D\) usable e uniformly per dyad.

Finally \(e=Z^{o(1)}\), so the price of R51 harmonic-growth (4) remains strictly below 4 with precisely its \(G(e)\) normalization. For each surviving e and P the four-color product contradiction gives one side and one class of mixed prime vertices r having both required degrees. The contribution is \(\gg\Delta/(eL_0)\); summing the \(\asymp L_0/\Delta\) disjoint P cells and their oppositely ordered Q cells yields \(\gg1/e\). The two prime scales and the unique power-size prime of a are also why no assignment is counted twice. Each of \(\gg T\) disjoint dyads contributes \(\gg1\), giving (1). This realizes a specified order \(T\) rather than only an unbounded multiple of \(\sqrt{L_0\ell_0}\).
