# R97-L15 · A rowwise boundary law and a signed face carried entirely by high orders

Use [L14](boundary-operator.md) throughout; \(H=\mathfrak S_2X/\log^2 X\) and the genuine prime condition \(n+h\in\mathbb P\) with \(h=2\) or \(-2\) separately are unchanged. Take k sufficiently large, fixed first as X tends to infinity. We do **not** assume any equidistribution of rough shape boxes at fixed shift.

## 1. A total-variation statement, not just fixed test functions

Take \(\ell=1,2,3\). Index by actual unordered products \(Q=q_1\cdots q_\ell<\sqrt X\) of **distinct** primes \(q_i>X^{1/8}\); any subfamily is allowed. Use
\[
 r(Q)=1/2-\log_X Q,\qquad r_0=e^{-U_k}/2,\qquad v(Q)=\log(r(Q)/r_0).
\]
On a squarefree n divisible by Q, use the T-labels of Q in L14: write \(D_Q=D_T,\ P_Q=P_T((L_k,U_k];x)\), still with **base n** for the actual shape; these expressions themselves only require \(x_T<1/2\). They are set to zero if \(Q\nmid n\). Keep the minimum-coordinate cutoff in the two brackets. Define the signed kernel \(Y\) by
\[
 Y(v)=1-(Y*\kappa)(v),\qquad
 \kappa(v)=\min(16(1-e^{-v}),4)\quad(v\ge0)
\]
and zero-extend Y to negative arguments. Then
\[
 \boxed{\displaystyle
 \limsup_X\sum_Q\left|
 [D_Q]_{\rm low}-(-1)^\ell[P_Q]_{\rm high}
         -\frac{4Y(v(Q))}{r(Q)\phi(Q)}\right|
 \ll e^{-k/80}.}                                                        \tag{1}
\]
Here and below a displayed contribution with \(Y(v)=0\) is zero. In particular any real signs chosen after seeing the **actual prime-labelled rows** can be used in (1). This does not allow dependence on n inside a Q-row.

## 2. Why total variation is valid

First,
\[
  \limsup_X\sum_Q\left| [F_T1_{Q\mid n}]_{\rm low}
                              -\frac{8r(Q)}{\phi(Q)}\right|
       \ll e^{-k/80}.                                                   \tag{2}
\]
This is [L14 §3](boundary-operator.md) before taking the reciprocal prime limit on Q. Indeed BV is applied to the **absolute** sum over \(Qe\), with bounded multiplicity of Q; the top strip is paid absolutely, and the odd Möbius reciprocal moment has uniform error \(O(1/(L\phi(Q)))\) after normalization, \(L=\log X\). All subsequent truncations, order tails and changes of base there are estimates of absolute sums. A q between \(X^{1/8}\) and \(n^{1/8}\) has negligible cost here and in the arguments below: cut at fixed orders and positive minimum exponent first, then control this vanishing-width coordinate strip by the two-root estimate with a complementary large prime free. For the smooth term the order and tiny-coordinate tails are as in L14 (4). Thus (3) there applies at vanishing additional cost.

The key **conditional integration** is
\[
 \limsup_X\sum_Q\left|
     [1_{Q\mid n}P_T([0,\infty);x)]_{\rm low}+[P_Q]_{\rm high}
        -\frac{4\,1_{r\ge r_0}}{r\phi(Q)}A_r(v(Q))\right|
          \ll e^{-k/80},                                               \tag{3}
\]
where \(A_r\) is the cumulative (7) of L14. We give details because weak convergence in the Q-variable alone would not suffice.

* First restore the tiny coordinates at low orders, using L14 §5 for \(D_T\), (2) and its absolute deletions for \(F_T\), and L14 (3). The unmarked membership of Q at the \(1/8\) edge can equivalently be transferred by the absolute incidence bounds of R97ℓ (3), first on compact cuts then by exhaustion at fixed orders. Similarly restore high tiny coordinates using R97ℓ (13). Discard the low outside \(w_S>U_k\) and insert the missing high inside \(w_S\le L_k\) by R97ℓ (7) and the **absolute** version of its estimate immediately below (8), respectively. These four estimates are sums of absolute errors, with a multiplier at most \(i^3\) on each i-entry core accounting for all possible Q. For the high-inside term one uses \(i^5\le(80k)^5\) and \((4/3)^{-k}e^{41L_k/6}\); the resulting extra polynomial in k is harmless. Consequently the left actual data in (3) may be taken on all squarefree orders \(2,\ldots,80k\), with \(0\le w_S\le U_k\), at the claimed cost.
* At each fixed core order \(i\le80k\) use the full arithmetic square [R97j (11)](../lead/volterra.md) as in [R97ℓ (4)](../lead/annulus.md). Its BV model error was proved in **absolute norm per core t**. A core t is a product of i primes with \(t<\sqrt X\), \(u_t=1/2-\log_Xt\ge r_0\), and Q divides t. It admits at most \(i^3\) label choices. In the compact pullback fix all primes above \(X^\eta\) first; the supplementary restriction \(\eta<r_0/4\) suffices in the conditional Gram estimate. Repetitions are negligible, all total orders are bounded at this cut, and changing base or displacing an endpoint costs o(1) for fixed cut by the absolute two-root estimate. Removing the complementary orders beyond \(80k-i\) uses R97ℓ (3) exactly as in L14 (9), with \(O((1+80k)^5(4/3)^{1-80k}e^{41U_k/6})\) cost after the sum over i. The full model on the compact core cut is
\[
   \frac4{\phi(Q)}
   \sum_{\substack{t=Qd,\ \omega(t)=i,\ \mu^2(t)=1,\ u_t\ge r_0\\
                          P^-(t)>X^\eta}}
        \frac{b((\log_X p)_{p\mid t})}{u_t\phi(d)} .                  \tag{4}
\]
The finite product of \((p-1)/(p-2)\) in R97j (11) is \(1+o_\eta(1)\) here. The omitted tiny factors in passing from the arithmetic square to compact cuts have vanishing limiting cost as \(\eta\downarrow0\), by the same argument as R97ℓ (4) since the extra label coefficients are bounded at each fixed i.
* The remaining reciprocal limit in (4) only concerns d, **not Q**. For \(i=\ell\) the sum is the single \(b_0^T/r\) at \(r\ge r_0\). For \(j=i-\ell\ge1\), discard coincidences with Q or between d-primes at \(O_{k,\eta}(X^{-\eta})\) inside the sum. Mertens' theorem gives the reciprocal product integral with factor \(1/j!\) **uniformly** in the macro coordinates: the compact integrand away from the moving boundary is uniformly continuous jointly in the two lists, and the strip \(|\sum y_a-r+r_0|\le\xi\) has measure \(O_{k,\eta}(\xi)\) uniformly. A fixed finite mesh followed by \(\xi\downarrow0\) gives the assertion, including \(r=r_0\). Since \(\sum_Q1/\phi(Q)\ll1\), this costs \(o_X(1)\) in the required norm. As \(\eta\downarrow0\) the missing limiting d-coordinates have uniformly vanishing cost: each first difference in the b-recursion gives a bound \(\ll_{k}\min_{a\le j} y_a/r_0\), and its geometric-mean majorant is integrable against \(\prod dy_a/y_a\).
* With \(s=\sum y_a\) the resulting inner integral is
\[
  1_{r\ge r_0}\int_0^{r-r_0}
      \left(\int b_j^T(y)\,d\mu_j^s(y)\right)\frac{ds}{r-s}
\]
for \(j\ge1\). Formula (6) of L14 makes the integrand independent of the individual macro labels at fixed r. The sum over all j including the atom is \(1_{r\ge r_0}A_r(v(Q))/r\). To justify the extension past \(i=80k\) under the absolute Q-sum, the full signed target \(A_r(v)/r\) is bounded and piecewise continuous on the fixed cut \(r\ge r_0\) with at most a jump at \(r=r_0\), as are the finite-order terms. Thus at fixed k we may take the actual reciprocal Q-limit of the **absolute difference** between the two. The continuum absolute excess of orders \(i>80k\) is at most
\[
  O\left(\sum_{i>80k}i^3\int_0^{U_k} E_i(w)\,dw\right)
   \ll (1+80k)^3(4/3)^{-80k}e^{13U_k/2}
\]
by disintegration and [R97k (8)](../lead/bulk.md). This proves (3).

Apply L14 (3) on the low rows to (3), and use (2). For \(r\ge r_0\) formula (7) of L14 gives
\[
 8r-(-1)^\ell\frac4r A_r(v)
    =\frac4rY(v)+32r\int_v^\infty Y(z)\,dz-16rY(v).
\]
The last two terms are \(O(r e^{-v/2})=O(\sqrt{r_0})\); for \(0<r<r_0\) the remaining \(8r\) has the same bound. Multiplication by \(1/\phi(Q)\) and summation prove (1).

## 3. A true signed boundary layer entirely at high orders

On \(0\le v(Q)\le k/20\), \(w_T=U_k-v(Q)\ge63k/20\) with base X. With base n the discrepancy is \(o_X(1)\) uniformly at fixed k. All cores containing T satisfy \(w_S\ge w_T\). By R97ℓ (7) with its start moved to \(63k/20-o_X(1)\), the total absolute low price of \(P_T([0,\infty))\) on this strip is at most
\[
 O\big(k^5\,10^k\exp(-(1-1/10-4/25)\cdot63k/20)\big)
       \ll e^{-k/80},
\]
since \(.74\cdot3.15-\log10>1/80\). The smooth term (2) on it costs \(O(e^{-63k/20}+e^{-k/80})\). Thus (1) holds on this strip with the low row removed:
\[
 \limsup_X\sum_{0\le v(Q)\le k/20}\left|
 [P_Q]_{\rm high}-(-1)^{\ell+1}\frac{4Y(v(Q))}{r(Q)\phi(Q)}
 \right|\ll e^{-k/80}.                                                 \tag{5}
\]

For a bounded Riemann-integrable test \(a\) on \([0,k/20]\), \(|a|\le1\), multiply (5) by \(a(v(Q))\) and sum. Taking the reciprocal limit now on Q, with \(r=r_0 e^v\), gives the main value
\[
  (-1)^{\ell+1}4 f_\ell(1/2)\int_0^{k/20} a(v)Y(v)dv                  \tag{6}
\]
to the same precision (here \(f_\ell\) is L14 with \(\alpha=1/8,\ \psi=1\)). Indeed over this strip \(f_\ell(1/2-r)=f_\ell(1/2)+O(e^{-63k/20})\). On the whole strip \(a=1\), (6) is \((-1)^{\ell+1} f_\ell(1/2)+O(e^{-k/80})\) since \(\int Y=1/4\) and the omitted tail costs \(O(e^{-k/40})\). In particular a single prime mark gives **+2**, and two marks give **\(-2\log 3\)** (integrate \(1/(2x(1/2-x))\) from \(1/8\) to \(3/8\)).

For \(\ell=1\), write \(\mathcal R\) for the selected \(Q=q\) with \(0\le v\le1/2\). The signed high price on this smaller face is
\[
 \limsup_X\left|
 \sum_{q\in\mathcal R}[P_q]_{\rm high}-8\int_0^{1/2} Y(v)dv\right|
       \ll e^{-k/80},\qquad
  2.1844441066<8\int_0^{1/2}Y(v)dv<2.1844441068.                      \tag{7}
\]
Consequently the remaining portion \(1/2<v\le k/20\) costs **less than \(-.18444\)** in limiting upper price for k sufficiently large. The sign refers to \(+P_q\), not the preceding minus sign in the twin statistic. These statements use actual integer prime marks and actual high composites. There is no duplicate core on the strip: since \(r\le e^{-63k/20}/2<1/8\), a core containing T contains no further coordinate above \(1/8\) (up to the same negligible edge strips if the bases differ).

Here is a reproducible evaluation of (7). Let \(b=\log(4/3),\ \lambda^2=63/4,\ c(t)=\cos(\lambda t),\ s(t)=\sin(\lambda t)/\lambda\). Differentiating the convolution twice gives
\(Y''+Y'+16Y=12Y(v-b)\) on the two open pieces, \(Y(0)=1,\ Y'(0^+)=0\). At b the values and first derivatives are continuous. For \(0\le v\le2b\),
\[
 y(v)=e^{-v/2}\big(c(v)+s(v)/2\big),\quad
 j(t)=6 e^{-t/2}\{ts(t)+(s(t)-tc(t))/(2\lambda^2)\},
 \qquad Y(v)=y(v)+1_{v\ge b} j(v-b).
\]
Substitution uses \(s'=c,\ c'=-\lambda^2s\). Integration of the differential equation gives
\[
 8\int_0^vY
  =\tfrac12\left(1-Y(v)-Y'(v)+\tfrac34(1-y(v-b)-y'(v-b))\right)
                  \qquad(b\le v\le2b).
\]
Use the accompanying exact rational interval script at \(v=1/2\).

**Limit on the inference.** Deleting (7) in the original R97ℓ equation leaves the new identity
\[
 B_X+[A]_{\rm low}-
       [\mathcal P_{(L_k,U_k]}-\textstyle\sum_{q\in\mathcal R}P_q]_{\rm high}
        =8\int_0^{1/2}Y+O(e^{-k/80})
\]
in limiting error, with the original odd-only low test. The residual is different. In fact a whole near-terminal w-band of all cores has tiny net by R97ℓ (8)–(9) and the same low estimate. The positive and negative prices above therefore demonstrate genuine cancellation, **not** fresh unpaired income, a numerical bound for the unselected part, or a lower bound for twins.
