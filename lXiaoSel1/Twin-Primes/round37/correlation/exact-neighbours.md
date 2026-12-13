# R37b · Actual two-prime cofactors in a single dyad and in prime-replacement neighbourhoods

**Paper deduction.** Input: the second estimates of [Hughes, arXiv:2612.15815v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10), as printed, not an independent replay; for the 30% statement also the medium-axis transfer in [folded rows §3](../repository/folded-rows.md). The 24% alternative needs no folded transfer. Neither an individual specified multiplier nor d=1 is covered. No priority claim.

## 1. Statement and normalizations

Fix \(0<\delta<1/2,\ 0<s<r\le 1/2,\ B\ge1,\ 0<\varepsilon<1/2\). Let \(X^\delta\le D\le X^{1-\delta}\), \(L=\log X,\ \ell=\log L,\ Y=X/D,\ W_d=\log_X(X/d),\ W_0=\log_X Y\). Use \(S,H=SX/L^2,G(d)\) as in [Chen rows](../lead/chen-rows.md). For odd \(D<d\le 2D\), either \(h=\pm2\), define
\[
 N_d=\#\{p,q\ {\rm primes}:\ Y^s<p\le(Y/2)^r,\ X<dpq\le2X,\ dpq+h\ {\rm prime}\},
 \qquad Z_d=\frac{dW_d N_d}{H G(d)},\quad
 c=\log\frac{r(1-s)}{s(1-r)}.
\]
Here \(p<q\) always, and \(p>(X/d)^s,\ p\le (X/d)^r\); these are **exactly two distinct primes** on the cofactor side. For each sign separately,
\[
 \frac2D\sum_{d\ {\rm odd},\,d\sim D} Z_d=c+O(L^{-1/2+\varepsilon}). \tag{1}
\]
In this dyad more than **24%** of odd d have \(Z_d>.019c\); if \(rW_0\le1/3\), more than **30%** do. For instance \(s=.2,\ r=1/3\) gives \(c=\log 2\) and the latter conclusion throughout. For \(D=X^{1/4}\) even \(r=4/9\) is permitted in the 30% assertion.

Here is a finer localization. Fix \(0<\alpha<\theta<1/2\) with \(\theta-\alpha>1/2-\varepsilon\), put \(z=\exp(L^\alpha), y=\exp(L^\theta)\). There is a fixed K, independent of X and D. For all but \(O(DL^{-1/2+\varepsilon})\) odd d in the dyad, replace **one distinct prime factor in each of K specified disjoint bands** inside \((z,y]\) by a prime from that same band. Keep the resulting \(d'\) squarefree *in the window*, in the same dyad, in the same one of \(\lceil L^B\rceil\) equal subintervals of the dyad and in the same residue class modulo \(j\), for any \(j\le L^B\). Every resulting neighbourhood, defined precisely below, has the same respective positive proportions of good \(d'\), for each sign separately. This holds simultaneously for those j. Prime powers outside the window are unchanged, as are \(\Omega,\omega,\lambda\). Identity substitutions are allowed. The exceptional set can contain **every prime multiplier**.
 
## 2. The positive model and upper tail, separately

Use \(w\asymp L^{B_0}\), nonintegral, \(B_0\ge4\) fixed but sufficiently large for Hughes. With the p,q restrictions of §1 but **without** the output test let \(V_d\), \(V^0_d\) be the respective sums of \(\Lambda(dpq+h)\) and \(\Lambda_w(dpq+h)\), where \(\Lambda_w(n)=1_{P^-(n)>w}/\prod_{\ell'\le w,\ \ell'\,{\rm prime}}(1-1/\ell')\). Then **uniformly in d**
\[
 V^0_d=(c+O(1/L))\frac{SXG(d)}{dW_d L}. \tag{2}
\]
Indeed for fixed p sieve the prime q in \(X/(dp)<q\le 2X/(dp)\) by avoiding one reduced class per odd prime \(\ell'\le w,\ \ell'\nmid d\); the primes dividing d give no restriction. Inclusion-exclusion through the two parities around \(100\ell\) uses distinct squarefree moduli up to \(\exp(O_{B_0}(\ell^2))\), far below the ordinary prime Bombieri–Vinogradov range as \(X/(dp)\gg X^{\delta/2}\). The sum of comparison probabilities at that order is bounded by \((\log\log w+O(1))^{\lfloor100\ell\rfloor}/\lfloor100\ell\rfloor!\), negligible to arbitrary log accuracy. Thus BV with maximal residue gives arbitrary log savings relative to \(X/(dp)\), before summing p. The local ratio after normalization is \(SG(d)(1+O(1/L))\), since the omitted divisors above w have reciprocal sum at most \(O(L/w)\). The ordinary prime tuple count by PNT is
\[
 \frac{X}{dW_dL}\left(\int_s^r\frac{du}{u(1-u)}+O(1/L)\right);
\]
the factor 2 in the cutoff and \(W_d-W_0=O(1/L)\) are harmless here. This proves (2).

For arbitrary \(0\le\xi_d\le1\), every fixed \(\tau>0,\ J>0\), we have
\[
 \sum_{d\sim D,\ {\rm odd}}\xi_d N_d
 \le (K_*c+\tau)\sum_d\xi_d\frac{H G(d)}{dW_d}+O_{\tau,J}(XL^{-J}),
 \qquad K_*=4,\quad\text{or }3.268322\text{ if }rW_0\le1/3 .       \tag{3}
\]
In the latter case use [folded rows §3](../repository/folded-rows.md) with p itself the genuine SW axis in \([X^{s\delta},X^{1/3}]\); choose all distribution margins sufficiently small compared with \(s\delta\). The complementary coefficient on \(dq\) includes the entire selection, with bounded multiplicity since \(q\gg X^{\delta/2}\). No ordering cut is imposed on p. The local factor is \(G(d)(1+O(X^{-c_0}))\) for some fixed \(c_0>0\) on the presieve, and the deletion of any large primes dividing dpq has negligible effect per input as in that reference. All folds apply to the output, not to p or q.

For \(K_*=4\) use the same two input axes, but the ordinary convolution BV proof of [R17 §2](../../round17/lead/polylog-dilations.md), at scale X, for the fixed reduced residue \(-h\) on odd moduli, up to \(X^{1/2-\gamma}\), fixed small \(\gamma>0\). In detail, on clipped rectangles the scales \(M,N\) have product \(\asymp X\) and both exceed a fixed power of X. For conductor \(f\asymp F>L^J\) (increase J as needed) and modulus \(fk\) impose coprimality to k on both axes. The primitive large sieve and Cauchy give \(\ll\sqrt{MN(M+F^2)(N+F^2)}/(F\varphi(k))\); summing dyads and k loses only log powers. For smaller nontrivial conductors use prime SW on p, deleting the boundedly many primes dividing k. Clipping the product endpoints to relative width \(L^{-J'}\) costs arbitrary inverse logs by the bounded representation count, divisor moments and Cauchy as in [R5 §2.2](../../round05/repository/prime-support-transfer.md). Use the upper linear sieve through \(X^{.2}\) (ratio near 2.5), with comparison \(1_{(dpq,e)=1}/\varphi(e)\) at modulus e, as in folded rows but without the modifications. This gives limiting price 4 as \(\gamma\downarrow0\), on the selected mass itself. In both cases the ordinary tuple count above finishes (3). In particular, for any fixed \(\tau_1>0\), any \(J_1>0\),
\[
 \sum_d (Z_d-(K_*+\tau_1)c)_+\ll_{\tau_1,J_1} D L^{-J_1}.       \tag{4}
\]
Use \(\xi_d=dW_d/(2DG(d))\) on the terms with positive excess and zero elsewhere, choosing \(\tau<\tau_1c\) and increasing J first.

## 3. Fractional cells of heavy multipliers

Fix a large A, say \(A=100+20B\), in Hughes 36, with band parameter 2, \(\theta<\vartheta<1/2\), \(0<\kappa<\min(\alpha,\vartheta,(1-2\vartheta)/3)\). Use four starts \(2^i L^\kappa/16,\ i=0,1,2,3\), with the same fixed K and \(B_0\) chosen large enough as in [R23 §2](../../round23/lead/window-matching.md). The bands \((\exp(u),\exp(2u)]\) in one colour have successive u in ratio 16; together they tile up to two partial boundary bands when only whole bands in \((z,y]\) are retained. There are \(O(\ell)\) of them.

Discard d having a repeated window prime, at cost \(O(D/z)\). Call the rest heavy if one colour has at least K occupied bands, and take the first such colour and its first K occupied bands T in the natural orders. The number of nonheavy d is
\[
             O(D L^{\alpha-\theta}(1+\ell)^{4K}).                     \tag{5}
\]
Indeed, delete at most \(4K\) bands and sieve out all the others. For each choice, integer Bonferroni through \(100\ell+O(1)\) costs \(y^{O(\ell)}=X^{o(1)}\) in endpoint errors and a negligible factorial tail. The remaining product is \(\ll_K L^{\alpha-\theta}\) by Mertens. This is a bound on integers, not on shifted primes.

For each heavy d write \(d=ab\), picking exactly one prime in a from each band in T. All
\[
      n(d)=\prod_{i\in T}\omega_i(d)
\]
choices are made with weight \(1/n(d)\) each, where \(\omega_i\) counts the distinct prime factors in band i. For fixed j partition these representations into cells C by \((b,T,\text{subinterval index of }d,d\bmod j)\). These are precisely the neighbourhoods of §1, one per representation: keeping b and T, replacing selected primes within their own bands and retaining window squarefreeness preserves the complete band counts, hence the canonical choice of T. No d occurs twice in one cell. The weight \(\pi_C=1/\prod_{i\in T}(1+\omega_i(b))=1/n(d)\) is constant in the cell and \(\sum_{C\ni d}\pi_C=1\) on heavy rows.

We claim, for each j and each sign,
\[
 \sum_C\pi_C
 \left|\sum_{d\in C}\frac{d}{2D G(d)}(V_d-V_d^0)\right|
 \ll X L^{-20-3B}.                                                     \tag{6}
\]
To see this, insert arbitrary signs on the cells. For each T and interval index, change variables to \(t=bpq\) and the chosen a. For fixed t, the number of pairs p,q is \(O_{\delta,s}(1)\), because both primes exceed a fixed power of X. Sum over those possibilities in the free t-coefficient with b then determined. All tests on b, including its window squarefreeness and whether adding one occurrence in each selected band gives the correct canonical T, are free tests there. The product condition uses \(at+h\), so apply the second estimate of Hughes 12 via 36, \(\nu=-h\); moving the endpoints by h costs \(X^{o(1)}\) by divisor bounds. The reciprocal \(\pi_C/G(b)\) belongs in the t-coefficient. The factors \(\prod_{p'\mid a}(p'-2)/(p'-1)\) are allowed prime weights. For now omit \((a,b)=1\); the extra representations have d divisible by a repeated window prime. Summed over cells their cost is negligible to every log power: before separation at most \(\tau(d)\) decompositions with \(a\mid d\), \(O(X/d)\) tuples per d, summands \(O(L)\), and \(\sum_{d\sim D,\ {\rm repeated}}\tau(d)\ll D L^2/\sqrt z\) by Cauchy. On the remaining rows \(G(a)G(b)=G(d)\).

For the residue test the signed cell coefficient is a bounded function of \(a\bmod j\) for each fixed b. Expand on the units (all the chosen primes exceed j); at most j characters of modulus j occur with coefficients of modulus at most 1. No condition on \((b,j)\) is needed. Insert \(d/(2D)=\int_0^1 1_{d\ge2Du}\,du\). In the resulting intersection of intervals on \(ab\), use Perron at half-integers, real part \(1/L\), height \(X^4\). The pointwise truncation error is \(O(X^{-3})\) since the endpoints are \(O(X)\); there are \(O(XL^{O(1)})\) terms before the interval cuts by the divisors of \(at\asymp X\). Each endpoint costs \(O(L)\) in absolute weight, its a-part a product of permitted prime twists, and its b-part bounded. This is within (6), since the theorem absorbs the arbitrary bounded cofactor by the absolute outer sum, and the losses over indices, characters and \(O((1+\ell)^K)\) choices of T are fixed. Crucially, there is **no arbitrary sign depending on the whole d** here.

## 4. From cells to localized existence

The proper powers in \(V_d\), after weighting by \(d/(2DG(d))\) and summing representations with weights \(\pi_C\), cost \(O(X^{1/2+o(1)})\) by the divisor bound on \(dpq\). On genuine primes the logarithm is \(L+O(1)\). Multiply (6) by \(2D W_0/(HL)\); (2) and \(W_0/W_d=1+O(1/L)\) imply
\[
 \sum_C\pi_C\left(\left|\sum_{d\in C} Z_d-c|C|\right|
            -C_0|C|/L\right)_+ \ll D L^{-10-2B},                     \tag{7}
\]
for fixed \(C_0\). Indeed a relative \(O(1/L)\) error on the nonnegative prime total is absorbed on the left, leaving \(O(c|C|/L)\) plus a constant times the absolute discrepancy and the proper-power error. Equations (4), (5) and (7) summed at j=1 prove (1), treating light and repeated rows by their number and (4).

For each j, exclude cells with average below \(.999c\), or with average positive excess over \((K_*+.0001)c\) above \(.001c\). Equations (7) and (4) give \(\sum_{\rm excluded}\pi_C|C|\ll D L^{-10-2B}\). For all but \(O_M(DL^{-M})\) integers d for each fixed M, \(\omega(d)\le\ell^2\), by \(2^{\omega(d)}\le\tau(d)\) and the elementary mean divisor bound. On these retained rows \(n(d)\le\ell^{2K}\le L\) eventually. Thus even the number of d incident with **any** excluded cell for any j and either sign is \(O(DL^{-8})\), after deleting that high-multiplicity tail. Add (5) and the repeated-prime count. In each remaining cell, with fraction u above the threshold \(.019c\), we have
\[
 .999\le .019(1-u)+(K_*+.0001)u+.001,
 \qquad u\ge .979/(K_*+.0001-.019).
\]
This exceeds .30 or .24 respectively. The same argument on the whole dyad follows from (1) and (4). All sign assertions are separate; no common successful row is inferred.

The result concerns an actual prime output at the original shift on each successful row, and an actual product of two large primes on its quotient side. The switched rows share a prescribed partial factorization of the **multiplier**, not its exact value. A prime multiplier, a multiplier rough past y and d=1 have no such representation. The estimates neither imply \(Z_d>0\) on almost every row nor separate the two quotient types on the rough multipliers of a twin-prime argument.
