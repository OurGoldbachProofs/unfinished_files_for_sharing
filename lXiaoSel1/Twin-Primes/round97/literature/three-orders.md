# R97-L24b · Three consecutive orders for the near-central sharp square

This refines [L23](offcentre.md), not the smooth test of [L24](two-window.md). Use L23's \(H,\ [\,\cdot\,],\ I_l,\ A_a,\ D_y\) and fix either sign \(h=\pm2\). For any fixed \(0<b<1-\log2\), \(\delta=e^{-bj}\), \(a=1/2-\delta\), put
\[
             Z_j=2^{-j}\sum_{l=j+4}^{j+6}[I_l A_a^2] .
\]
We have
\[
       .0000188<\liminf_j\liminf_X Z_j
             \le\limsup_j\limsup_X Z_j<74 .                           \tag{1}
\]
The upper bound is \(3.243310\cdot112\cdot 2/\pi^2<74\) by [L19](angular.md), (1),(7). The reduction in the number of orders uses a genuine shifted prime and a factorized label; it does **not** identify any individual order, or give a central parity lower bound.

## 1. Three macroscopic primes in place of one

Use the order of limits X first, then \(\xi\downarrow0\), then j. Choose \(\log 2+b<c<1\), j large enough that \(\delta<.0001\). As in L23 select T, an unordered product of j distinct primes with exponents \(y=(\log_Xp:p|T)\), \(y_i>\xi,\ \min y_i<e^{-cj}/2\). Select in addition three primes \(q_1,q_2,q_3\), \(Q=q_1q_2q_3\), \(z_i=\log_X q_i\), with
\[
 \begin{gathered}
 r=\sum y_i\in(.010,.035),\quad s\in(.89,.99),\quad z=z_1+z_2+z_3=a-rs,\\
 z_1\in(.245,.2499),\qquad z_2\in(.14,.17).
 \end{gathered}
\]
Thus \(.04535<z_3<.1061\); all three ranges are disjoint. Require \(n=TQm\) squarefree and \(P^-(m)>X^\eta,\ \eta=.04\). The limiting size \(u=1-r-z=.5-(1-s)r+\delta\) of m satisfies \(.496<u<.5\). Let
\[
       W(T,Q)=D_y(a-z)^2,\qquad
       \mathcal H_j(\xi)=\int W\prod_{i=1}^3\frac{dz_i}{z_i}\,d\nu_j(y),
       \quad d\nu_j(y)=\frac1{j!}\prod_i\frac{dy_i}{y_i}
\]
on these label conditions. We show that, with no order restriction yet on m,
\[
 \liminf_X\left[\sum_{\text{admissible }T,Q}W(T,Q)\right]
       \ge \frac{2}{D}\log(D/\eta-1)\,\mathcal H_j(\xi),
                         \qquad D=.1185 .                            \tag{2}
\]

## 2. Distribution check for (2)

Use [L1 §2 branch D](forced.md) with the **detached** mark \(q_1\), via [LD39 §2](../../round96/long-divisors/labels.md) and its [R27](../../round27/correlation/axis-lower.md) and [CI](../../round20/sieve/CI-folded.md) analytic inputs. This is not a direct application of the L1 one-mark **conclusion** to \(TQ\), whose exponent can exceed .5. Here are the modifications needed for both the weights and the small markers.

* At fixed \(j,\xi\) the selected W is nonnegative, bounded and constant between finitely many hyperplanes. Use finite disjoint interior boxes on the exponents retaining their actual weights, then exhaust. For unordered T, either first order its coordinates or keep the \(1/j!\) convention and use boxes off the diagonals. The three tag primes and T are now independent factors for the distribution theorem. No arbitrary mixed selector is put across different modulus slots. The cap below uses the same test.
* Apply the lower linear sieve to m at level \(X^D\). The lower list of sieve divisors has every square-prefix test at exponent D, as \(2\eta<D\) and the even prefixes satisfy the cubic test. Reserve modulus slot 2 for \(q_1\), write
\[
                     B=(1-z_1)/2-.00005 .
\]
Prepend \(z_2,z_3,r\), in that order, to the sieve list, keeping T intact. The square tests of these first terms have left sides
\[
        2z_2<.34,\qquad z_2+2z_3<.3522,\qquad z_2+z_3+2r<.3461.
\]
For the middle inequality use \(z_2+2z_3=2z-2z_1-z_2\). For every following square test the charge is at most
\[
    z_2+z_3+r+D<.5+.11\cdot .035-z_1+.1185
                    \le B-.00010 .
\]
The first three terms are also below \(B-.0001\). Importantly **r need not exceed the subsequent sieve primes**. The two-bin rule uses the given order only: failure of both slots at current entry w forces previous load plus \(2w\) above combined capacity. The rule never requires a resorted lower Rosser coefficient.
* For a medium HB3 exponent \(v\in[2\epsilon,1/3+\epsilon]\), choose capacities \(v-\epsilon,B-v-49\epsilon\) for slots 1 and 3. Indeed \(B\ge.375\), \(2B+z_1=.9999\), \(2B+5z_1\le1.9995\). The slack allows small \(\epsilon\ll \xi\), the presieve and sufficiently fine compact boxes, using the worst box endpoints. The alternative with no medium variable has total level \(<.62235<5/8\), within CI's scope. As in L1 this is the termwise HB3 argument, not an absolute distribution estimate for arbitrary moduli.
* Keep all original order and prefix restrictions on the sieve list, with the dyadic placement and separation of L1. In a slot containing T it is recovered by choosing j prime factors of exponent \(>\xi\), so at most \(O_{j,\xi}(1)\) ways. This also applies to the individual tags. For collisions with marked primes one can apply the sieve omitting primes of \(TQ\); discarded cross-moduli in the separated sums carry a repeated factor of exponent at least \(\xi\), and have total reciprocal price \(X^{-\xi+o(1)}\) by summing multiples of its square. The true progression contribution is negligible as in L1 §2, and actual rows with repeated marked or rough primes cost \(O(X^{1-\xi+o(1)})\) before normalization. Omission in the local factors changes them by \(1+O_j(X^{-\xi})\). Thus the twin-series normalization is unchanged. The underlying model is Mertens on the tag lists, and \(2<D/\eta<4\) gives exactly (2).

## 3. Only three residual orders and a single large assignment

By the ordinary comparison in [LD12 (6)](../../round89/long-divisors/riesz.md) as used in L23 §3, the cost to remove \(\Omega(m)\ge4\) is at most
\(K\sup_{.496<u<.5}\sum_{i=4}^{12} U_i(u,\eta)\cdot\mathcal H_j(\xi)\), \(K=3.243310\); higher i are impossible eventually. The \(j!i!\) denominator after distinguished label selection is unchanged since the three tags have disjoint bands. In L23's notation symmetrizing one coordinate of \(U_i\) with \(\sum x/u=1\) and relaxing the residual simplex to \(\sum_{k<i}x_k<1/2\) give
\[
  K\sum_{i=4}^{12}U_i(u,\eta)
      \le\frac K{.496}\sum_{k=3}^{12}\sum_{d=0}^{255}B_{k,d}<10.609103,
  \qquad \frac2D\log(D/\eta-1)>11.379226 .                            \tag{3}
\]
Here \(g_d=\max(0,\log((d+1)/\max(d,512\eta)))\), \(B_{0,d}=1_{d=0}\),
\(B_{k,d}=k^{-1}\sum_{e=0}^d g_e B_{k-1,d-e}\); \(d_i=\lfloor512x_i\rfloor\) gives \(\sum d_i<256\). The last k is deliberately extra. The script below uses the same outward atanh recurrence as L23 with a zero bin below cutoff. The remaining marked lower price exceeds \(.77\mathcal H_j(\xi)\).

On the compact comparison simplex all coordinates \(<\eta\) now belong to T and every other one has size \(\ge\eta\). Normalize by \(\log_n\) as in L23 §4. A valid division consists of a subset S of the labels other than the minimum t, with \(a-t\le x_S<a\). The class of S having large part precisely \(\{q_1,q_2,q_3\}\) contributes \((-1)^3D_{x(T)}(a-x_Q)\) by pairing at t. If there is no valid R with a different large part, the full square is W up to the usual \(o_X(1)\) total cost. S uniquely recovers the tag triple (one label per range), even when another triple was possible before testing the class. Zero classes cost nothing.

The interference price of L23 §4 still applies:
\(O_\eta(j^4\delta^{-1}4^j e^{-cj})+o_X(1)\), uniformly in the lower cutoff \(\xi\) for the displayed leading bound. To see directly that none of its counting factors change, W is overcounted by ordered \(S,S'\) with the same three large labels, \(x_{S\triangle S'}\le r<.035\), so the 11 and 00 cells remain \(>.4\). For a different-large R one has \(x_{S\triangle R}\ge\eta\) and \(00(S,R)\ge 2\delta-t\); hence all unflipped and flipped pivots of L23 exist in their indicated cases. Pivot columns and free memberships are unchanged and \(l-j\le6\) as before. Thus this charge divided by \(2^j\) vanishes since \(c>b+\log2\). This is the step which fails at the exact centre.

## 4. The surviving constant

After \(\xi\downarrow0\), removing \(\min y_i<e^{-cj}/2\) in \(\mathcal H_j(0)\) adds \(o(2^j)\) by L23 §5, now integrating \(z_3\) at fixed \(z_1,z_2\); its reciprocal is bounded. Substitution \(y=rx,\ z_3=a-z_1-z_2-rs\) cancels the radial \(dr/r\) against r. No bound on the largest normalized \(x_i\) is needed since \(r<\eta\). By [L19 (1)](angular.md), each fixed interior s here has limiting ordinary mass \(1/(\pi^2\sqrt{s(1-s)})>.3\) after division by \(2^j\). Fatou and (3) give
\[
     \liminf_j\liminf_X Z_j
       \ge \frac{.77\cdot .025\cdot .10\cdot .0049\cdot .03\cdot .3}
                     {.2499\cdot .17\cdot .1061}>.0000188 .
\]
Run `py -3 -B three-orders97.py` here. It checks the rational slots and bound (3), the final coefficient, and formal minimum-pairing lists (143 isolated, 73 competing); these lists are not empirical estimates for primes.
