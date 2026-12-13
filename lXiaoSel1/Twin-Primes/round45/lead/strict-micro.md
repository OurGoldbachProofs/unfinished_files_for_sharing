# R45 · A strict rectangle bound at a stretched-log prime axis

**Paper lemma.** Use [micro-dispersion](../repository/micro-dispersion.md) for the projected two-factor estimate with the additional tiny prefactor. The remaining sieve input is [Iwaniec, as stated in Lichtman, Theorem 2.10](https://arxiv.org/pdf/2109.02851#page=8), as used in [R43](../../round43/repository/boosted.md). In particular this is not an invocation of a positive-power short-axis theorem on an axis below its range.

Let \(x=NM,\ \mathscr L=\log x,\ \log N\asymp\mathscr L^\alpha\), fixed \(0<\alpha<1/20\), and \(1\le e\le x^{.02}\) odd. Let A and B be arbitrary subsets of the primes in \((N,2N]\) and \((M,2M]\) respectively, and \(a=\pm2\). Put
\[
 S=2\prod_{\ell>2}(1-(\ell-1)^{-2}),\quad G(e)=\prod_{\ell\mid e}\frac{\ell-1}{\ell-2},\qquad
 \mathcal M_T=\sum_{\substack{f\le T\\(f,2e)=1}}
 \frac{\mu(f)}{\prod_{\ell\mid f}(\ell-2)}\sum_{\chi\bmod f}^*
 \chi(e)\overline{\chi(a)}\sum_{p\in A}\chi(p)\sum_{q\in B}\chi(q).
\]
Here \(\ell\) is prime and the star denotes primitive characters, including the trivial character of conductor one. Take \(T=\mathscr L^B\) with exponent B sufficiently large and fixed (unrelated to the selection B). For every fixed \(\eta>0\) and sufficiently large x, uniformly in the selectors,
\[
 \#\{p\in A,q\in B:epq-a\text{ prime}\}
 \le (200/51+\eta)\frac{SG(e)}{\mathscr L}\,\mathcal M_T
                  +O_{\eta}(x\mathscr L^{-8}).                       \tag{1}
\]
A negligible negative part of the main term is harmless as proved below.

## 1. Exactly presieve the very small primes

Use \(w=\exp(\mathscr L^{\alpha/10}), D=x^{.51}, z=D^{1/2}\). Let \(\mathcal P\) consist of the primes in \([w,z)\) not dividing e, excluding **the entire band** \((N,2N]\). Let \(A_v\) count pairs in the selected sets for which \(epq-a\) has no prime below w and is divisible by v. Write \(g(\ell)=1/(\ell-1)\) for odd primes, \(V(y)=\prod_{2<\ell<y}(1-g(\ell))\) and \(V_e(y)\) the same product omitting divisors of e. Then
\[
 \begin{split}
 A_1&=V_e(w)\mathcal M_T+O(x\mathscr L^{-30}),\\
 \sum_{r\le x^{.36},\,s\le x^{.15}}^\dagger
       \gamma_r\nu_s(A_{rs}-A_1/\varphi(rs))&\ll x\mathscr L^{-30}.    \tag{2}
 \end{split}
\]
Here the dagger requires rs squarefree on \(\mathcal P\), the two sequences are separately 1-bounded, with arbitrary shorter cutoffs allowed. In the first line one can and will initially take exponent 40.

Indeed use Bonferroni through \(J=\lceil C\log\mathscr L\rceil\) prime factors below w not dividing 2e. The additional modulus \(j\le w^{J+1}<N^{.1}\) fits in its own slot. The total error, even summed absolutely over the displayed r,s, is
\[
 \ll x\mathscr L^2
 \frac{((\alpha/10)\log\mathscr L+O(1))^{J+1}}{(J+1)!},
\]
since distinct pq in a given admissible class modulo jrs have count \(O(x/(jrs))\). This can save any fixed log power. Apply micro-dispersion with error exponent 50, choose the conductor exponent accordingly, and only then choose C large enough. The restrictions on j are internal to that coefficient; r,s are individually squarefree on \(\mathcal P\). To remove the cross coprimality in the projected discrepancy, pairs sharing a prime \(\ell\ge w\) cost \(O(x\mathscr L^{O(1)}/w)\) by summing \(1/\ell^2\) and the trivial bound \(O(x(1+T^2)\mathscr L/(jrs))\) from the progression and the low modes. This step does not need r,s independent in the selected arithmetic data, only in the two modulus coefficients.

Every retained conductor dividing jrs divides j, since \(T<w\). The omitted band ensures no prime p or q meets jrs. The low-mode coefficient at f factors by \(1/\varphi(rs)\) times
\[
 \sum_{f\mid j}\frac{\mu(j)}{\varphi(j)}
      =V_e(w)\mu(f)/\prod_{\ell\mid f}(\ell-2)
\]
after extending over all squarefree j composed of the presieving primes. The extension error is bounded by the same factorial tail with \(1/(\ell-1)\) in place of \(1/\ell\), times \(xT^2\mathscr L^{O(1)}\). This proves (2), using the stronger first-line error when re-centering the second line. In particular \(\mathcal M_T\ge -O(x\mathscr L^{-39})\) by positivity.

## 2. Reinsert the missing primes artificially

Let \(\mathcal U\) consist of **all** odd primes below z outside \(\mathcal P\); thus it includes the tiny primes, divisors of e, and the omitted prime band. Attach independent Bernoulli tests of means \(g(\ell)\) to every presieved pair at these primes, and retain genuine tests on \(\mathcal P\). This is an ordinary nonnegative sieve problem by realizing the rational probabilities as counts via CRT and dividing by the common multiplicity. Write \(V_\mathcal U=\prod_{\ell\in\mathcal U}(1-g(\ell))\). The resulting sifted count is at least \(V_\mathcal U\) times the desired prime count. Its mass is \(A_1\), the full dimension condition is the usual one by Mertens, and a squarefree odd d below level has remainder
\[
                 g(d_\mathcal U)(A_{d_\mathcal P}-A_1/\varphi(d_\mathcal P)),
\]
with multiplicative extension of g. Each Iwaniec upper remainder piece splits at \(x^{.36},x^{.15}\). At fixed artificial parts of the two divisors, their genuine parts still have the separate coefficients and cutoffs in (2). The artificial factors cost at most
\(\prod_{\ell\in\mathcal U}(1+g(\ell))^2\ll\mathscr L^2\)
after summation; disjointness between artificial and genuine primes is automatic. Thus (2) pays all pieces, a fixed number for each fixed accuracy. The incident prime band is lost only in the final Euler factor:
\[
 \frac{V_e(w)}{V_\mathcal U}
 =G(e)(1+O(\mathscr L/w))\prod_{N<\ell\le2N,\ \ell\nmid e}(1-g(\ell))^{-1}
 =G(e)(1+o(1)).
\]
Indeed the omitted divisors of e above z have reciprocal sum \(O(\mathscr L/z)\). Since \(V_\mathcal U^{-1}\ll\mathscr L\), inserting (2), \(F(2)=e^\gamma\), and \(V(z)\sim S e^{-\gamma}/\log z\) proves (1). The relative \(o(1)\) here multiplies the recombined signed main term with negligible negative part, **not** the absolute sum of all of its characters.

## 3. Local classes

Fix \(R\ge 10,\ W=\prod_{\ell\le R}\ell,\ S_W=(W/\varphi(W))\prod_{\ell>R}(1-(\ell-1)^{-2})\). Suppose \(e\equiv\pm1\bmod W,\ G(e)=1+o(1)\). Each input cell lies in one fixed unit class mod W, of relative interval width between \(\mathscr L^{-1}\) and 1 within its dyadic interval. Suppose the whole rectangle avoids divisibility by W-primes in \(epq-a\). Use uniform probability over primes in the cells; write \(a_0,b_0\) for the proportions selected there by A,B. Then
\[
 \frac{\log(NM)}{S_W}\mathbb E_{p,q}1_A(p)1_B(q)1_{\mathbb P}(epq-a)
             \le \frac{200}{51}\big(a_0 b_0+1/(R-2)\big)+o(1).         \tag{3}
\]
To see this, use (1) and [R43 one-change §2](../../round43/lead/one-change.md). Both prime cells have Siegel–Walfisz estimates with arbitrary power savings in \(\mathscr L\) even at conductors up to \(W T^2\), since \(\log N\asymp\mathscr L^\alpha\). Their lengths and counts absorb the corresponding fixed powers, so the normalized Gram bound is \(1+o(1)\) including for the smaller cell. The product of the two counts is \(\gg_W x/\mathscr L^4\), enough for (1). Sum the W-part of the conductors first as there, giving \(S_W/S\); the remaining modes coprime to 2eW get the identical Bessel bound, with the incomplete tail negligible. Now take the upper limit and let \(\eta\downarrow0\).
