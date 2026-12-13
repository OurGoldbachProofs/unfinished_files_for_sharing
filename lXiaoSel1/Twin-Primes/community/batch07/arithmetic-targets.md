# DG and LC · A divisor discrepancy and a late first-factor charge

**Two open questions, with a paper reduction.** The real output at every stage is on the same b. These are distribution tests, not the two total-count thresholds [SD and SA](../batch06/common-multiplier.md). They are not claimed to force twins by themselves.

## 1. Statements

Adopt [the one-sided row law](row-law.md) with \(Y=\sum_{k=1}^3Y_k\), \(c=\sum c_k\), \(n_1=bh+2,\ n_2=(h+2)b-2\), \(a=.265\), \(D=\exp(L^{1/500}),\ v=\exp(L^{1/600})\). For these extended integers the union in Y is exactly \(P^->X^a\) eventually. Denote
\[
 Z_h(t)=\sum_b\pi_bY(n_1)1_{P^-(n_2)>t},\quad
 J_h(d)=\sum_b\pi_bY(n_1)1_{d\mid n_2},\qquad
 \alpha_d(h)=\prod_{p\mid d}\frac{1_{p\nmid h+1}}{p-2}.
\]
Here d is squarefree, coprime to six; \(Z_h(3)=J_h(1)\) by the forced residues.

* **DG.** Is
\[
     \sum_{h\in\mathcal C}\sum_{d\le D}
         |J_h(d)-\alpha_d(h)J_h(1)|\ \ll X L^{-3-1/400}?                \tag{1}
\]
* **LC.** With \(\gamma\) Euler's constant, is
\[
   \sum_{h\in\mathcal C}
       \left|Z_h(X^a)-c e^\gamma L^{1/600-1}Z_h(v)\right|=o(X/L^4)?       \tag{2}
\]

In (2), \(Z_h(v)-Z_h(X^a)\) counts exactly the **first** prime divisor of \(n_2\) between the two cutoffs (least prime strictly above v, at most \(X^a\)). The required *net* deficit is much smaller than the whole subtracted term. The heuristic factor is \(e^\gamma\omega(1/a)\log v/(aL)\), with \(\omega(1/a)=a c\) from the two Buchstab recursions. A pure independent-prime product through \(X^a\) would give a different answer. No asymptotic equidistribution at the final scale is assumed in the lemmas below.

## 2. What is unconditional in the proxy for DG?

Work separately at each k with the nonnegative fully labeled proxy M in [row-law §§2–3](row-law.md). In particular p below is the genuine large label for \(k=2,3\), not a window prime. Write \(J^M\) for J with this substitution. For every fixed N, the **frozen** version \(M_0\) satisfies
\[
  \sum_h\sum_{d\le D}|J_h^{M_0}(d)-\alpha_d(h)J_h^{M_0}(1)|
          \ll_N XL^{-N},                                                \tag{3}
\]
when its small sieve cutoff w is at least a sufficiently large fixed log power depending on N. We give the proof, since it does **not** follow by adding up (3) of row-law once per d. No such range for true heavy transfers is being asserted.

### The weighted b-axis for small primitive conductors

For \(2\le f\le D^4\) take primitive characters modulo f. Then, with \(\tau\) the divisor count and \(N\) as large as desired,
\[
 \sum_{2\le f\le D^4}\frac{\tau(f)}{\varphi(f)}
       \sum_{\chi\bmod f}^{*}\left|\sum_b\pi_b\chi(b)\right|
   \ll_N L^{-N}.                                                        \tag{4}
\]
As in R25a write b as its largest prime \(p'\) times \(b'\), including ties. On a dyad \(p'\sim T\) the permitted primes form one interval above z (so \(T\ge z/2\)). The factor \(16^{-\Omega(b')-1}\) is constant at fixed \(b'\). The \(1/b'\) mass and number of dyads cost only powers of L. Conductors \(f\le L^{C}\) are paid by Siegel–Walfisz and partial summation as in R25a. On \(R<f\le2R\), \(R\ge L^C/2\), the sum of absolute values of prime character sums weighted by \(1/p'\), before the \(\tau/\varphi\) price, is at most \(O((\log T)^{C_0})\), uniformly in the interval.

Indeed replace primes by \(\Lambda\), remove the log and \(p'\) by partial summation and divide by T. Prime powers cost \(O(R^2 T^{-1/2}(\log T)^2)\). To verify the asserted bound for \(\Lambda\), let \(U=T^{1/4}\), and write * for Dirichlet convolution. The identity
\[
 \Lambda=\Lambda_{\le U}+\mu_{\le U}*\log
   -\mu_{\le U}*1*\Lambda_{\le U} +(\mu_{>U}*1)*\Lambda_{>U}
\]
follows by expanding \(\log=1*\Lambda\). The first term vanishes for large T. In the next two, the outer product is at most \(U^2\); periodicity and partial summation give a total \(O(R^3 U^2(\log T)^2)\) across primitive characters with conductor in the dyad. This is \(o(T)\) since \(D^4=T^{o(1)}\) uniformly. In the last convolution both axes exceed U. Split into dyads of lengths \(T_1,T_2\), product comparable to T. Remove interval endpoints on the product by the truncated Perron integral at half-integers, height \(T^4\), real part \(1/\log T\); the cost is \(O(\log T)\) and an absolute negligible error (relative distance \(\gg1/T\) from each endpoint). The character factors on the two axes are identical, with bounded real powers and unit twists. The sums of squares of the coefficients are \(O(T_i(\log T)^{O(1)})\) by the divisor-square moment. Cauchy and the multiplicative large sieve cost
\(\ll(\log T)^{O(1)}\sqrt{(T_1+R^2)T_1(T_2+R^2)T_2}\ll T(\log T)^{O(1)}\).
Thus the prime estimate follows. The elementary \(\tau(f)/\varphi(f)\ll R^{-1/2}\) now suffices, increasing C before summing dyads. This proves (4).

### The two congruences and large conductors

For the moment freeze the label profile as in row-law and let \(w_0=w\) or \(w_*\) be the applicable proxy cutoff. In the d term discard h with \(p'\mid d,h+1\) for some \(p'\le w_0\): \(n_1\) would fail its own sieve. On remaining rows the small primes of d cannot divide \(n_1\) if \(d\mid n_2\). Expand the proxy sieve **outside d** to depth \(\lceil C_6\ell\rceil\) by Bonferroni. There are two simultaneous conditions
\[
        b(h+2)\equiv 2\bmod d,\qquad bh\equiv-2\bmod ep,               \tag{5}
\]
where \(e\le\exp(O(\ell^3))\) is an odd squarefree product of sieve primes coprime to d; omit p for \(k=1\). All these conditions, including the first omitted depth, admit a principal-term evaluation summed against any bounded coefficients \(u_{h,d}\), with arbitrary fixed log savings. The other coefficients coming from the labels and normalizations are bounded by log powers; use absolute values in their summation.

To check this, set \(m=dep\) (or \(de\)). All b are units modulo m since \(D<z,\ w_0<z,\ p>y\); h and \(h+2\) are units away from the large label. Use characters modulo m on b and the respective characters modulo d and ep on \(h+2,h\), respectively, from (5). Replace these by characters of primitive conductor f and drop the restriction \(p\nmid h\) when the inducing character does not see p. As in R25a the resulting error, including in the principal term, is \(O(X/(p(p-1)))\) per d,e,p before log factors: at most \(\varphi(de)\) characters miss p, and \(O(X/p)\) h are multiples of p. Thus the total is \(O(X^{1-a+o(1)})\). For any m the possible p is unique and the remaining d,e have at most \(\tau(m)\) choices. Hence the total \(1/\varphi(m)\) price of a fixed f dividing m is at most \(L^{O(1)}\tau(f)/\varphi(f)\) by divisor summation. Formula (4) pays all nonprincipal \(f\le D^4\) after bounding the h-sum by X.

For \(f\sim R>D^4/2\) group first by d and write \(g=(f,d)\), \(f=g r\). At fixed d no multiplicity in m remains and the reciprocal totient price is at most \(L^{O(1)}/R\). The character on \(h+2\) has conductor g; the character on h has conductor r. At fixed g and its primitive character apply the large sieve to the latter, treating the former and the h-dependent coefficients as bounded weights. The total square on h at fixed d is at most
\[
  \ll\sum_{g\mid d}\varphi(g)((2R/g)^2+X)X\ll D(R^2+X)X .
\]
For b on a dyad \(b\sim B\), the square sum is \(\ll (R^2+B)/B\) by the large sieve. The averaged error is therefore at most, up to log powers, after adding d,
\[
    D^{3/2}(R\sqrt{X/B}+\sqrt X+X/\sqrt B+X/R).
\]
It has arbitrary log savings since \(B\ge z/2\),
\(R\ll\sqrt X\exp(-\sqrt L/2)\), and \(R>D^4/2\). Dyadic summations also cost at most log powers. This proves the asserted evaluation of (5).

### The principal product

The principal terms assign one residue to b at d and one at ep, with total weight \(1/\varphi(dep)\) per unrestricted h. The first omitted symmetric sum after expanding the small sieve is negligible at any fixed log precision: \(\sum_{p'\le w_0}1/(p'-1)=O(1+\log\ell)\) for odd \(p'\), while \(C_6\ell\) factors are required. The sums of \(1/\varphi(d)\) up to D, the absolute label weight and the reciprocal model normalization cost only log powers. Compared with the principal term for d=1, each \(p'\mid d\) through \(w_0\) replaces \(1-1/(p'-1)\) by \(1/(p'-1)\) or by zero. Beyond \(w_0\), the factor is simply \(1/(p'-1)\). Replacing this last factor by \(\alpha_{p'}(h)\) costs, after summing h, \(O(X/(p')^2)\): the ordinary difference is \(O(1/(p')^2)\), and \(p'\mid h+1\) occurs on \(O(X/p')\) rows. Telescoping over primes and summing all remaining d-factors costs \(O(\prod_{5\le q\le D}(1+1/(q-2)))\ll\log D\). Thus this change is \(O(X\log D/w_0)\), before fixed log factors. The same \(\sum_d\alpha_d(h)\ll\log D\) allows the d=1 estimate with arbitrary row signs to be subtracted. This proves (3).

## 3. Precisely what is missing for (1)

Use a fixed heavy/light split as in [row-law §2](row-law.md), and at each k use the **unfrozen** M. Write \(J^{J-M}_{h,\rm Hvy}(d)\) for the actual labeled test minus M, restricted to the heavy multipliers and with the original \(\pi_b\). It suffices to prove
\[
       \sum_{h,d\le D}^{\dagger}|J^{J-M}_{h,\rm Hvy}(d)|
                \ll X L^{-3-1/400},                                    \tag{6}
\]
where the dagger means \(h\in\mathcal C,\ d\le D\) with no other bound on h. The d=1 term in (6), **when multiplied by** \(\sum_{d\le D}\alpha_d(h)\), uses instead the arbitrary fixed-log heavy transfer in row-law §2 for that single modulus. The character cost of the same proof over **all** d here is not affordable. A potential attack is a mean square on the selected K-prime product before taking a supremum over the attached characters, preserving the shift and its actual complementary row signs. Formula (4) alone concerns the proxy, not this step.

Here are the errors in this reduction. For a fixed b and d meeting (5)'s first condition, h runs along one progression of step d. In the actual three-root upper test in R25a §2 take h in this progression. Primes dividing d may all be omitted at a multiplicative cost
\(\ll\prod_{p'\mid d}(1+O(1/p'))\ll(1+\ell)^{O(1)}\)
by splitting at L, as for the b exceptions. The true test costs \(O(X(1+\ell)^{O(1)}/(dL^3))\). The analogous proxy upper bound holds with its third root only through its own cutoff and with its normalization. At a large prime label use the simultaneous progressions of step dp (or dp for a missed balanced pair), which are coprime in their two moduli, and divide the third form by p; the cost gains \(1/p\). All these lengths are \(\ge X^{1/2-o(1)}\), so square level \(X^{.10}\) and the errors of R25a §2 remain valid. The repeated or higher powers remain power-saving even summed over \(D=X^{o(1)}\) choices. After adding d by the harmonic sum and using the light multiplier mass bound of R25a, the total removed cost in both the actual and proxy light pieces is
\[
      \ll X L^{-3}(1+\ell)^{O(1)}L^{1/500}/W=o(XL^{-3-1/400})
\]
since \(1/128-1/500>1/400\). The analogous d=1 light estimate multiplied by \(\sum\alpha_d\) is included. The full balanced-miss, log-weight and profile-freezing costs are \(O(X L^{-3-1/2+1/500}(1+\ell)^{O(1)})\) by the same bounds, using the uniform relative profile estimate. Thus the reduction to (6) is valid. In particular the real inequality (1) **does follow for the shorter range** \(d\le L^B\), any fixed B: (6) there follows summing the heavy transfer with dual row signs. No such proof is claimed through D.

## 4. The exact bridge, and the remaining parity question

Put
\[
 K(h)=\prod_{\substack{p>3\\p\mid h+1}}\frac{p-2}{p-3},\qquad
 T=3\prod_{p>3}\frac{p(p-3)}{(p-1)(p-2)}.
\]
Uniformly, \(K(h)\ll1+\ell\) by Mertens through L and the number of prime factors thereafter. Moreover \(\sum_{h\in\mathcal C}K(h)\ll H\). Indeed expand over squarefree \(d\mid h+1\) prime to six, coefficient \(\prod_{p\mid d}1/(p-3)\). Through \(X^{.1}\) the two-root upper sieve on this progression costs \(O(X/(dL^2)\prod_{p\mid d}(1-2/p)^{-1})\), giving a convergent Euler bound. For larger d use \(O(X/d)\) and the convergence after multiplying each summand by \(\sqrt d\). The omitted primes beyond v change the product relatively by \(O(L/v)\); hence
\[
        Q_v(h)=(1+o(1))\,e^{-\gamma}T K(h)/\log v .
\]

If DG holds, the sandwich in [row-law §4](row-law.md) uses only \(d\le v^{4s+4}\le D\) for fixed s eventually. Its coefficients are \(O(1+\ell)\). Thus
\[
   \sum_{h\in\mathcal C}|Z_h(v)-Q_v(h)J_h(1)|
     \ll \epsilon_s\sum_{h\in\mathcal C}Q_v(h)J_h(1)
           +O((1+\ell)XL^{-3-1/400}).
\]
The R25a d=1 law gives \(\sum_h|LJ_h(1)-Sc|\ll H(1+\ell)^{O(1)}/W\). Thus the main sum on the right is \(O(H/(L\log v))\), and the final error is little-oh at that scale since \(1/600<1/400\). Send s to infinity last. If also LC holds, its comparison gives
\[
  \sum_{h\in\mathcal C}\big|L^2 Z_h(X^a)-S c^2 T K(h)\big|=o(H).           \tag{7}
\]
This would identify the actual common-multiplier law with an explicit local weighting of the **original** rows for every bounded row choice, including adversarial signs. In particular (7) transforms the two batch 06 scores into
\[
 D_X=S^2 c^2 T\,H^{-1}\sum_{\mathcal C}K(h)+o(1),\quad
 A_X=S^2 c^2 T\,H^{-1}\sum_{\mathcal C}K(h)4^{-\Omega(h)-\Omega(h+2)}+o(1).
\]
The right sides are not independent-model integrals. Even a proof of both DG and LC leaves a genuine row-sign problem: if the original rows never contain two primes, the second right side cannot exceed \(1/64\) of the first up to \(o(1)\). Thus these two new intermediate problems do not replace SD or SA or give two more additive credits. A proof for just one of k=1,2,3 in (6) is a concrete partial result; a leading-term upper bound for the first-factor loss without its residual scale in (2) is not.
