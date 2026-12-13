# Two single-error terms on the exact AD diagonal

This is a paper reduction **within** [AD](adjacent-rows.md), not a third question. Use the project transfer [FL update (B)](../batch13/fl-update.md) with arbitrarily large **fixed** precision after modifying the parameters as detailed in [AD §2](adjacent-rows.md). All constants implicit in the analytic estimates may depend on that precision. No assertion here uses a growing-parameter version of Hughes's theorem.

## 1. Statement

Keep the sample of AD, now with \(a'=a\) throughout. Put
\[
 w=L^{400},\qquad W(v)=\Lambda_w(v),\qquad
 C_*=9\prod_{p>3,\ p\ {\rm prime}}\left(1-\frac1{(p-1)^2}+
                  \frac2{(p-1)^3}+\frac2{(p-1)^4}\right).
\]
Note \(C_*\ge81/16\). For either \((i,j)=(1,2),(2,1)\) one has, under that transfer,
\[
 \lim_{m\to\infty}\limsup_{X\to\infty}
  \mathbb E_a\left|
  \mathbb E_{b,h}\Phi(N_i)W(N_j)-C_*\right|=0.                      \tag{1}
\]
The two \(W\)'s together give \(C_*+o_m(1)\) uniformly in a, by AD §§2–3 without the transfer. Thus (AD) is equivalent to the single inequality
\[
 \liminf_{m\to\infty}\liminf_{X\to\infty}
  \mathbb E_{a,b,h}(\Phi-W)(N_1)(\Phi-W)(N_2)\ge1-C_* .              \tag{2}
\]
Indeed the difference of the two statistics in (AD) and (2) tends to \(C_*\) in the indicated iterated sense, so the corresponding iterated lower limits differ by this constant. Both residuals are real and signed; nonnegativity of \(\Phi\) alone does not give (2).

## 2. Low-complexity upper and lower envelopes

Write \(c_y=\prod_{p\le y}p/(p-1)\). We need to handle W as a nonnegative multiplier while testing \(\Phi\) on the other form. We use a blockwise form of Bonferroni, as in [R51a §1](../../round51/correlation/factor-range.md), not an arbitrary full expansion of W.

Fix an integer \(r\ge2\), only then allow m to be sufficiently large. Split the primes \(3<p\le w\) into disjoint blocks indexed by \(s\ge0\) with
\(2^{-s-1}\log w<\log p\le2^{-s}\log w\), omitting empty blocks. For \(N_j\) let \(U_s,L_s\) be the inclusion-exclusion polynomials of the nondivisibility event in block s through degrees \(2(r+s),2(r+s)+1\). Then
\[
 P_+=\prod_s U_s,\qquad
 P_-=\prod_s U_s-\sum_s(U_s-L_s)\prod_{t\ne s}U_t,\qquad
 c_wP_-\le W(N_j)\le c_wP_+ .                                      \tag{3}
\]
The tests at 2,3 always pass. Each upper polynomial majorizes the true nonnegative indicator and each lower polynomial minorizes it; telescope the products, bounding all the undifferenced factors by the nonnegative uppers. Every term is a signed indicator \(d\mid N_j\), where
\[
 d\le w^{4r+6}=L^T,\qquad T=400(4r+6).
\]
Indeed \(\sum_{s\ge0}(2(r+s)+1)2^{-s}=4r+6\). A given d occurs at most once in each of the two resulting polynomials: in a subtracted product it must exceed the upper degree in precisely the indicated block, by precisely one.

Fix a precision \(A>3T+100\). The assumption in §1 lets us replace \(\Phi(N_i)\) by \(\Lambda_z(N_i)\) in either \(c_wP_\pm\) average, with \(z=(\log x)^{B_0}\), \(B_0>500\) chosen sufficiently large for A. We require \(m>B_0+2\) and the other fixed lower bounds for the transfer at A. To see the cost, for each d split a by all residues \(a\equiv c\bmod d\) in the a coefficient and include any phase depending on a there. The complementary coefficient at \(n=bh\) for \(i=1\) or \(n=b(h+2)\) for \(i=2\) counts exactly the allowed b,h representations satisfying \(d\mid N_j(c)\) with the other active multiplier set to c. It is bounded by four, independent of d and the phase. **Primality of h is still imposed on both sides.** Taking the supremum over phases bounds the error in the average over a of the absolute conditional errors over b,h. The total cost is
\[
 O_m\left(c_w L^{2T}\big(L^{2-A}(\log L)^m+x^{-1/2+o(1)}\big)\right)
       =o_m(1),
\]
using the same proper-power count as AD §2. This does not require \(A>B_0\), which would be incompatible with the proof of (B).

## 3. Main terms and the order of limits

For each fixed a, evaluate the two remaining quantities
\[
                 c_zc_w\mathbb E_{b,h}1_{P^-(N_i)>z} P_\pm .
\]
Their difference from the independent local CRT expectations is \(o_m(1)\), uniformly in a. In detail, for each squarefree \(d\le L^T\) in (3), bracket the **first** indicator (on \(N_i\)) by ordinary Bonferroni through adjacent orders about \(100\log L\), multiplied by \(1_{d\mid N_j}\). This is done before applying the sign of d. For each modulus f from the new truncation use the modulus \([d,f]\); at most one allowed h class per b at each prime is imposed by the simultaneous divisibility requirements (possibly none). For fixed d, each combined modulus occurs at most \(2^{\omega(d)}\le L^T\) times. The moduli are \(\exp(O_{m,r}((\log L)^2))\). The successive prime counts in h and b of AD §2 with fixed log saving greater than \(4T+100\) absorb these repetitions and all d terms. In the local model, the raw unsigned mass at the last Bonferroni degree even **without** \(d\mid N_j\) is at most \((O_m(1+\log\log L))^{\lceil100\log L\rceil}/\lceil100\log L\rceil!\) up to an immaterial adjacent degree. Thus the total bracketing loss in this evaluation, even multiplied by \(L^Tc_zc_w\), tends to zero. This is an evaluation of the two truncated polynomials; it does not assume small relative error for an alternating sum.

Under independent local draws, condition on passing the first indicator at every prime up to z. This leaves independent prime blocks. For \(3<p\le w\), the conditional probability of \(p\mid N_j\) is at most
\[
               \frac{1/(p-1)}{1-1/(p-1)}=\frac1{p-2},
\]
since a is a unit, and given b at most one unit h is prohibited by either form separately. The sum of these bounds in each block is \(O(1)\); the conditional survival in the block is bounded below by an absolute positive constant. Thus the conditional expected width \(U_s-L_s\) is at most \(C^{2(r+s)+1}/(2(r+s)+1)!\). The sum of these widths divided by the corresponding block survivals is at most \(\eta_r=o_{r\to\infty}(1)\), uniformly in z,w and a. Independence gives relative error \(O(\eta_r)\) for each bracketing polynomial: the upper product divided by the exact survival is at most \(\exp(\eta_r)\), and the total subtraction in (3) is at most \(\eta_r\) times the upper product in expectation.

The exact local joint survival times \(c_zc_w\) equals \(C_*+o_m(1)\). Up to w use AD §3 on the diagonal. For \(w<p\le z\) only one output is tested. Its normalized factor is \((1+1/(p-1))(1-1/(p-1))\) on the first form, and \((1+1/(p-1))(1-1/(p-1)+1/(p-1)^2)\) on the second. Both are \(1+O(1/p^2)\). Hence the upper and lower conditional averages in §2, **after replacement**, differ from \(C_*\) by at most \(O(\eta_r)+o_m(1)\).

Before replacement (3) sandwiches the desired quantity because \(\Phi(N_i)\ge0\). The mean absolute conditional error is therefore \(O(\eta_r)+o_m(1)\) as well, using the two absolute transfer estimates separately. For each fixed r all this is valid for every m above a threshold depending on r. Take X to infinity first, then m, and only then r, giving (1). The additional model cutoff z was essential: one cannot simply ask the transfer for enough precision to absorb the full expansion of its own model cutoff.
