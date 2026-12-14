# R96-L4 · Charge a positive quotient only where the marked prime really is least

## 1. A marked upper estimate

Keep [L2](integer-tv.md)'s \(h=\pm2\) separately, \(H=\mathfrak S X/\log^2X,\ [f]=H^{-1}\sum_{X<n\le2X} f(n)1_{\mathbb P}(n+h)\), \(F(m)=\sum_{d\mid m}\mu(d)(1-2\log_m d)_+^2\). Mark a prime p, put \(m=n/p,\ x=\log_Xp,\ \sigma_p=((p-1)(1-x))^{-1},\ [f]_p=[1_{p\mid n} f(n/p)]\). The new row restriction matters: this is **not** a lowering of the price for every multiple of p. With the same branches as [L3](staircase.md), let
\[
 b_M=b_I=.074,\quad b_{II}=.084,\qquad
 C_i=10^{-6}\,\mathrm{costs}(\mathrm{branch})[i]\quad\text{in [right_min.py]},\quad i=\lfloor1000x\rfloor.
\]
For any fixed \(l>0\), the positive excess satisfies
\[
 \sum_{l\le x<b}
 \left([1_{P^-(m)>p}F_+(m)]_p-C_i\sigma_p\right)_+=o(1).               \tag{1}
\]
Here \(F_+=\max(F,0)\). At \(i=37\), for example, branch II gives \(C_{37}=4.202515\) instead of 4.563424 on the unrestricted quotient. The estimates include \(x>1/15\) in II: there we do **not** use an unavailable signed law at the central cut.

For squarefree n in the true \(n+h\) prime sample, let \(U(e)\) be the bracket of \(F(n)\) on \(\Omega(n)=2,3,\ \log_XP^-(n)\le e\). A stand-alone consequence, before any extra occupancy rebates:

| branch | \(\limsup U(.163)<\) | \(\limsup U(.169)<\) | \(\limsup U(.182)<\) |
|:--|--:|--:|--:|
| M | 2.57086331 | 2.66485010 | 2.86824473 |
| I | 2.56805480 | 2.66204160 | 2.86543622 |
| II | 2.55532155 | 2.64930834 | 2.85270297 |

The previous II ceilings in [L2 §4](integer-tv.md) were 2.604683, 2.698670, 2.902064. These are alternative upper certificates on the **same** observable. They cannot be added to a saving for deleting those same low layers. No column proves that the remaining composite statistic meets the twin-prime threshold. I and II depend on the distinct Li v2 preprint assertions, not a reproof of them.

## 2. The signed price on the right part of a row

Take \(i\ge1\) and \(a=.001\min(i,63)\), so \(a<x/(1-x)\) on this cell. Set \(W=X/p,\ Y=W^a<p,\ V=1/a,\ U=V/2\). We upper bound \(1_{P^-(m)>p}F_+(m)\) by \(1_{P^-(m)>Y}F_+(m)\) **before** replacing it by signed F plus its negative part. In this section price the signed sum \(G_p=[1_{P^-(m)>Y}F(m)]_p\). All prices in units \(\sigma_p\) mean bounds with summable positive excess, obtained by testing arbitrary coefficients \(0\le b_p\le1\). No PNT on a chosen b subsequence is needed.

Write \(X_i=(i+1)/1000\). In M and I use \(k=19,17\) respectively and
\[
 \delta=\min\{1/(2k+4),(.5-5X_i)/7,(.5-X_i)/k\}-10^{-5}.
\]
In II use \(\delta=.0333\). Set \(w_0=\max(X_i,2\delta)\). As in [L3 §2](staircase.md), M and I have \(7\delta+5w_0<.5,\ k\delta+w_0<.5\); II has \(16\delta+91w_0<12.5,\ \delta<1/30\).

In the d-expansion on rough m take \(r=(1-x)/2-\log_X d\), initially \(r\ge0\). At \(r>0\) we can use any positive sieve exponent below
\[
 z_*=\min(2r,r+\delta-x/2),\qquad
 T_*=x+\log_Xd+z_*=.5+\eta,\quad \eta=\min(x/2+r,\delta).
\]
Indeed with \(z=z_*-\epsilon>0\), split the well-factorable remainder as in L3 §2, placing p and level \(X^j,\ j=\min(z,(2\eta-x)_+)\), in the small slot; d and level \(X^{z-j}\) in the other. Then \(w=x+j\le w_0\), \(w\ge2\eta-\epsilon\), since \(x+z_*\ge2\eta\); thus \(2(T_*-\epsilon)-w\le1-\epsilon\). Use [Maynard I Thm 1.1](https://arxiv.org/pdf/2006.06572v2#page=3) in M (small slot first), [Li v2 Thm 1.1 (7) or (8)](https://arxiv.org/html/2611.29075v2#S1.SS2) in I or II (small slot second). No unseparated sign is used: the coefficient stays on p. For II in particular make **one signed** [Iwaniec sieve](https://arxiv.org/pdf/2109.02851#page=8) application on each common box, not an assertion of absolute summability over all moduli. Nonnegative b can equivalently be integrated over its threshold indicators.

Here are the uniformity details specific to the extra p:

* Use arbitrarily fine fixed p exponent cells and common cutoffs on each, with d of one fixed sign, rough above that cutoff and in fixed exponent cells. To approximate \(Y=W^a\) from both sides use a constant cutoff at each end of the p cell; apply the appropriate side according to the sign of \(\mu(d)\), expanding at that same cutoff for d and its remaining cofactor. For cells where a d-prime meets this cutoff, use the unconditional integer cover below and the corresponding harmonic strip mass tending to zero. This argument uses only positive tests before recombination. Ties within a fixed exponent mesh are equally harmless.
* On each cell one recovers p from its slot uniquely, since all sieve factors are \(\le Y<p\); d is recovered from the other by the same separation. The squarefree restriction on e costs the Fourier twists and negligible tail of L3 §2, since \(\sum_{p,d}1/(pd)=O_l(1)\) over the rough boxes. The e=1 main mass correction, if using the actual sequence cardinality rather than its formal mean, uses the **same two slots p and d with no sieve factors**; the exponents only decrease. The density is \(1/(\phi(p)\phi(d))\) outside \(p\mid d\). The latter case contributes \(o(1)\): \(p^2\mid n\) is negligible by direct counting with bounded divisor multiplicity on the rough sample; in the progression model charge the corresponding \(1/p^2\) sum, or split out the intersecting prime cells first.
* When \(z_*\le0\) or when preferable, upper-sieve the remaining integer \(m/d\asymp W/d\) at radius \(W^{.249}\), with roots as in [R95-L4 §3](../../round95/literature/least-tv.md): one at 2, two at odd primes up to Y, one above Y, zero at prime factors of pd. These exceptional odd primes exceed Y and are bounded in number. **Radius normalization.** The two forms are \(k,\ pdk+h\) on \(k\asymp W/d\). The integer upper sieve actually gives
\[
 \frac{\mathfrak S\,X/(pd)}{e^\gamma a(.249-a)\log^2 W}\,\frac1H
 \le \frac{\sigma_p}{a\phi(d)}\frac{e^{-\gamma}}{(1-x)(.249-a)}(1+o(1)).
\]
The extra \(1/(1-x)\) must be included in the plateau. Specifically use
\[
 \Gamma_i={.281\over (1-X_i)(.249-a)}<1.65,\qquad
 g_i(v)=\begin{cases}\Gamma_i&v\le0,\\
 \min(\Gamma_i,1/v)&0<v\le1,\\
 \rho(v-1)/v&v>1.
 \end{cases}
\]
The upper and lower directional costs about \(e^{-\gamma}\), divided by the common unit, sum to \(2g_i(v)\), by [L3 §3](staircase.md) and the zero lower/integer upper on the plateau. The integer sieve also controls the moving cutoff strips, \(d>\sqrt W\) edge and the \(\log_m\)-to-\(\log_W\) difference. Each has vanishing cost on refinement or as \(X\to\infty\). All boxes are fixed before the X limit; the levels can lose arbitrarily small fixed margins before passing to the continuous profile.

Put \(t=r/((1-x)a),\ D=(\delta-X_i/2)/((1-X_i)a)\). Since \((\delta-x/2)/(1-x)\) decreases, the attained ratio, extended by the plateau, costs no more than at \(\min(2t,t+D)\). As in [LD32 §3](../../round95/long-divisors/coarse.md), \(\mu(d)/\phi(d)\) and \(\mu^2(d)/\phi(d)\) in \(\log_Y d=u=U-t\) converge to \(d\rho\) and the atom 1 at zero plus \(\omega_{\mathcal B}(u)du\), respectively. This is just boundedly many prime-product integrals for each fixed a, uniformly in the base \(W\to\infty\), before the summable \(b_p\sigma_p\) weights. At \(u>0\) each sign density is at most
\[
 c(u)=\begin{cases}
  1&1\le u<2,\\ .5&2\le u<3,\\ .335&3\le u<3.55,\\
  .302&3.55\le u<4,\\ .29&4\le u<5,\\ .284&u\ge 5 .
 \end{cases}
\]
Indeed the first two ranges contain just primes (density \(1/u\)) or pairs as well (density \(\log(u-1)/u\)). Above 3 use \((\omega_{\mathcal B}+|\rho'|)/2\), L3's bounds and \(\rho(2)<.31,\rho(3)<.05\). The price for signed \(G_p\) in units \(\sigma_p\) is thus at most
\[
 C^{(0)}_i=4-8a+4ae^{-\gamma}J(U)
 +8a\left\{U^2 g_i(\min(U,U+D))+\int_0^{U-1}t^2 c(U-t)g_i(\min(2t,t+D))dt\right\}.          \tag{2}
\]
Here \(J\) is L3's Dickman tail. The atom d=1 has no sign partner and uses the whole sum of directional errors, conservatively at \(\min(U,U+D)\), also when D is negative.

## 3. The negative part on the same cut

Use [LD33 §2](../../round95/long-divisors/truncate.md)'s ordinary masses \(I_k(a)=\int_{\min y_j>a}D_k\,d\nu_k\) on the simplex, \(D_k=\sum_S(-1)^{|S|}(1-2y_S)_+^2,\ d\nu_k=\prod_{j<k}dy_j/(k!\prod_{j\le k}y_j)\). Let \(K=3.243310\). The true price of the negative part of F on \(P^-(m)>Y\) is at most K times its ordinary integral in units \(\sigma_p\), with summable positive excess. Indeed the proof of L2 §3 (3) applies without using (1) there: the least of the at least five quotient primes has exponent to base X at most \(1/5+o(1)\) and bounded below by a fixed power. That prime, **not** the arbitrary p mark, is the genuine SW variable. The coefficient on the complementary product includes p and has bounded multiplicity. Hence the product-box cap from [LD12 §3](../../round89/long-divisors/riesz.md) and [R76c](../../round76/correlation/cap.md) applies, independent of the L2 central cutoff limit on p. PNT gives the conditional ordinary coefficient \(1/(p(1-x))\sim\sigma_p\), uniformly on each compact band. Repeated primes cost \(o(1)\) directly on this fixed rough domain. All boundaries between \(\log_W\) and \(\log_m\) versions are negligible by the compact product estimate or the bounded vanishing weight at the edge.

Here \(I_1=1,\ I_2=2-4a\); layers 1–3 are nonnegative, even layers \(\ge4\) vanish and 5 is nonpositive. Therefore K times the ordinary negative integral is bounded by
\[
 K\{3-4a+I_3(a)-\textstyle\sum_{k\ge1} I_k(a)\}+T_a ,
\]
where \(T_a\) bounds K times the **ordinary positive integral** at odd \(k\ge7\). This is available from [LD36](../long-divisors/curve.md)'s upper bounds on \(K(T_{7,9}+T_{11+}+I_{\rm hi})/2\), not just from a true-prime inequality: use its first \(V'\) with \(V'a\ge1\), by inclusion. Below \(a=.01\) use [LD31](../../round95/long-divisors/phase.md) on the full simplex, .149400042.

For the three-layer subtraction,
\[
 I_3(a)\le 1.127656-P(a),\qquad
 P(a)=8a(.69314718)-4a^2-\frac{40 a^3}{9(1-2a)}.
\]
The full integral is \(4\log2-\pi^2/6\). At least coordinate \(u\le a\), write \(u\le y\le z,\ u+y+z=1\). Integrating \(8uy/(uyz)\) in y gives \(8\log(2(1-2u)/(1-u))\). The penalty \(2(1-2z)_+^2/(uyz)\) integrates to at most \(4u^2/(3(1-2u))\) since on that part \(yz\ge(1-2u)/4\), and \(w=1-2z\) runs from 0 to u with \(dy=dw/2\). Now \(\log((1-u)/(1-2u))\le u+3u^2/(2(1-2u))\) by the power series; integrate to get P.

By LD33 (4),
\[
 \sum I_k(a)\ge4-8a-o_a,\qquad
 o_a=\frac{4V}{\lfloor3U/2\rfloor!}
   +\frac{V}{2\lfloor U\rfloor!\lfloor U/2\rfloor!}.
\]
Here \(o_a\) denotes the displayed explicit number. Indeed in \(V\int_{0^-}^U(1-s/U)^2\omega_{\mathcal B}(V-s)d\rho(s)\) split at \(U/2\). The absolute masses of \(d\rho\) are at most 2 and \(\rho(U/2)\), and on the second part the squared weight is at most \(1/4\). Use \(|\omega_{\mathcal B}(t)-e^{-\gamma}|\le2/\lfloor t\rfloor!\) as in LD33; the remaining \(J(U)\) correction to the baseline is nonnegative. This argument works for \(U\ge7\) without using an error assertion confined to larger V.

In conclusion the desired upper value before rounding is
\[
 C^{(0)}_i+K(.127656+4a-P(a)+o_a)+T_a.                                 \tag{3}
\]
For \(i=0\) use the old L2 (3) directly. The script allows taking its minimum with (3) only when the entire cell is in L2's range. This proves (1).

## 4. Returning to true two- and three-prime n

On these rows mark **only** the least p; then \(P^-(m)>p\) automatically. The price at fixed x is at most
\[
 D_i(x)=.55 C_i+.9(1-x)/(.6-x)+.028357322
\]
in units \(4x(1-x)\sigma_p\). This is L2 §§3–4 with (1) replacing the positive F cost: the residual majorant on a quotient pair has \(u=\log_m q\) for the smaller factor q and \(g=(2u-2.2u(1-u))_+\), independent of x. The prime contribution retains .45. Upper cumulative bounds can still use unrestricted quotient counts because g is nonnegative. L2 (4) holds for the whole range needed here: in [R95-L1](../../round95/literature/strong-quotient.md) \(x\le.084<2/15,\ 2x+(.6-x)/s<.4\) for \(s\ge3\), and the terminal cap uses an unmarked true quotient prime of exponent at most .15. Neither uses the central signed law beyond its own range.

The bound is \(4\int_0^b D_i(x)dx\) up to b, by Mertens and removing the very bottom by LD12 (5). The continuation beyond b uses only R95-L1 (4) there; in the Fubini term subtract b from the first width, leaving the second unchanged. This yields the opening table.

**Reproduction.** Run [right_min.py](right_min.py) with optional **--rows** to print all \(10^6 C_i\). The Dickman grid is L3's directed recursion with N=2000. In (2) round D down, use the left g value (truncate its argument at 16 from above), right \(t^2\), and the larger c on a crossing cell. D is always \(>-1\), so beyond \(t=14\) the integral costs at most \(\sum_{j\ge14}(j+1)^2/((j-1)(j-2)!)<22/12!\). Also \(J(U)\le3/\lfloor U\rfloor!\) by the factorial bound. R95-L3 supplies the Machin lower bound for \(\pi\) and the directed logarithm and integration primitives. At \(X=2^{18}\), p=5 through 43 (a deliberately widened range), 18543 and 18574 prime-neighbor incidences on minus and plus give 13005 and 12998 with a quotient factor \(\le p\), including 11232 and 11186 with strictly positive quotient F. The 4861 and 4867 retained pair/triple rows pass the least-mark inequality. This is a bookkeeping stress test only, not an asymptotic estimate.
