# The full B43 residual by Fouvry's bilinear modulus weight

**Claim.** In the original [B43 (6)](../batch43/third-dispersion.md#4-the-only-remaining-error-and-a-one-sided-sufficient-target), let \(D=X^{.165}\), \(f=v_1v_2v_3\), \(b=(e,3)\), \(K=pfe\), \(M=K/b\), and \(m=[6,pr'fe]=6r'M\) for odd \(e\). Keep the original actual \(p',q'\) primes, common \(s\), star, signed \(\mu(e)\kappa_f\), and original integral with denominator \(\phi(m)\). On the **whole remaining set after [B50](../batch50/uniform-left.md), \(M>X^{.502}\)**, the original signed dispersion is \(O_A(X^2(\log X)^{-A})\) for every fixed \(A\). In particular this is not an incremental change to the old absolute exponent at \(53/105\): the original moduli reach \(M\le X^{.5594}\), and the proof covers all of them in one signed average. Combining the two disjoint parts gives \(\mathfrak D_X=o(H^2)\) for B43's three-tag component. This does not settle any other long-long component or the twin-prime conjecture.

## 1. The published signed theorem fits the full range

Take [Fouvry, *Autour du théorème de Bombieri–Vinogradov II*, Ann. Sci. ENS 20 (1987), 617–640, pp. 617–619, Theorem (1.4), case (C.4)](https://www.numdam.org/article/ASENS_1987_4_20_4_617_0.pdf#page=4). On dyads \([R,2R]\), \([S,2S]\) the modulus coefficient is a single convolution \(\gamma*\xi\), with both sequences divisor-bounded. The estimate is **signed** with fixed nonzero \(a\): it sums the fixed-class error for the true convolution against \((\gamma*\xi)(K)\), centring by its \((rs,K)=1\) total divided by \(\phi(K)\). The long sequence is arbitrary divisor-bounded. The short sequence of scale \(N\) obeys (1.3), including auxiliary coprimality. With \(x_{\rm F}=4NT\) for the long scale \(T\), case (C.4) requires \(N\ge x_{\rm F}^\varepsilon\), \(|a|\le(\log x_{\rm F})^A\) and
\[
       R^2 S,\qquad N^{5/2} R S^{5/2},\qquad
       N^{5/4}R^{3/2} S^{2} \ \le\ x_{\rm F}^{1-\varepsilon}.       \tag{1}
\]
The original treats real sequences; applying it to real and imaginary parts allows the complex twists below. One need not show well-factorability for every split, or replace either data sequence by a prime count.

Here use [B50 §1](../batch50/uniform-left.md#1-do-not-put-the-mod-3-condition-into-the-sw-sequence) on the left. Fix \(r'\asymp R_0\ll X^{.016}\); the short sequence \(A_{r'}(r)\) is the original true \(r\) axis with multiplier \((r'/r)2\log r/\log(2X+2)\). The long sequence \(B_{r'}(s)\) counts \(r's-2=p'q'\) with the original true \(p',q'\), \(p'\)-weight \(\alpha_{p'}\), and \((s,6)=1\); it is bounded because the two prime-factor ranges are disjoint. The scales are \(N\asymp R_0\), \(T\asymp X/R_0\); \(A_{r'}\) satisfies the complete (1.3) by the same interval SW and bounded variation as in B50, also after restriction to **any** short-axis subinterval. For large test modulus use the trivial count and \(\phi(q)\gg\sqrt q\); excluding auxiliary prime factors removes at most their number. In particular \(r\) is **not** restricted mod 3. The left class remains \(rs\equiv2\pmod K\), even when \(3\mid e\), and \(K\) is odd since otherwise the original summand is empty.

Split the actual modulus into
\[
            d_1=pev_3,\qquad d_2=v_1v_2,\qquad K=d_1d_2.
\]
For the largest dyads \(R\ll X^{.4000}\), \(S\ll X^{.1594}\), \(N\ll X^{.016}\); also \(N\gg X^{.015}\) and \(x_{\rm F}\asymp X\). The three exponents in (1) are at most
\[
       .9594,\qquad .8385,\qquad .9388 .
\]
They leave room for a fixed \(\varepsilon=.001\). No hypothesis on \(e\) being a prime, or on the growing modulus factors having a particular class, is needed. What makes this possible is the **bilinear signed** average, not application of a prime-only theorem with factorable moduli to the \(s\)-sequence.

## 2. Preserve the actual coefficient and the unpaid cutoff

On \(M>X^{.502}\) one necessarily has \(e>X^{.1076}\), because \(pf\le X^{.3944}\). Thus \(ev_i>D\) for each tag, and the original \(\kappa_f(q,e)\) has exactly the one term \(1-\log e/\log q\). At \(Z=rs\) in the left window, \(q=(Z-2)/p\), so
\[
 \frac Z{r'}\,\kappa_f(q,e)
 =\frac Z{r'}\left[
 1-\frac{\log e}{L}\sum_{j\ge0}
       \left(\frac{\log p}{L}\right)^j
       \left(\frac{L}{\log(Z-2)}\right)^{j+1}\right],
       \qquad L=\log X .                                      \tag{2}
\]
The ratio in this expansion is at most \(.151\). Cut after \(O_A(\log L)\) terms for a uniform \(O_A((X/R_0)L^{-A})\) remainder, with saving power increased as needed. Each retained \(Z\)-multiplier has sup plus variation \(O(X/R_0)\) on the left window, uniformly in the retained orders. Its other factors, including \(\mu(e)\), \(\alpha_p\), and the possible \(\log e/L\), belong to the \(d_1\) coefficient. The outer \(2\log r'/\log(2X+2)\) stays outside. Multiplication with \(A_{r'}\) turns \(Z/r'\) into exactly one \(s\); no log or prime weight is replaced by a limiting density.

In the \(d_1\) coefficient select \(e>X^{.1076}\), \(e\le D\), the proper \(p,v_3\) ranges, odd squarefree \(e\), \((e,v_3)=1\), and handle the two possible \(b\)'s separately. These terms are bounded by \(O(\tau_3(d_1))\); the \(d_2\) coefficient is bounded by \(\tau_2(d_2)\). Two harmless collision rules are needed.

1. The original \(p\mid e\) terms can be paid absolutely before taking the bilinear estimate and restored at the end. On these terms the repeated prime gives a power from
   \(\sum_{e\le D,\,p\mid e} 1/e\ll L/p\).
   Then impose \((p,e)=1\) inside \(d_1\).
2. The rule \((e,v_1v_2)=1\) crosses two modulus slots. Temporarily allow this collision when applying the theorem, then subtract those added terms absolutely. For \(v_i\mid e\) the same harmonic bound \(L/v_i\) gives the factor \(\sum_{v_i}v_i^{-2}\ll X^{-.079}\); overlap of the two bad events may be paid by the union bound.

In both applications the raw extra count at fixed \(r,r',K\) is at most \(O(T/K+1)\) (zero if \(r\mid K\)); the left unit-centred count is \(O(T/\phi(K))\). For the original principal when removing \(p\mid e\), use \(m=6r'M\), \(\phi(m)\asymp R_0\phi(K)\), and \(\sum_{p'}X/p'\ll XL\), giving the same harmonic power. There are at most \(O(X^{.5594})\) raw modulus tuples even before the exclusions. In particular the \(+1\) boundary costs at most \(X^{1+.016+.5594+o(1)}\) on the final weighted scale after summing \(r,r'\). Thus these collisions, and the error from truncating (2), are \(O_A(X^2L^{-A})\). The simple representation counts and \(\sum 1/K,\sum 1/\phi(K)\ll L^{O(1)}\) here may be taken over the label tuples: each label is at a known positive-power scale except \(e\), and the integer harmonic sums suffice.

The threshold \(M>X^{.502}\) does not factor a priori. For each of the two \(b\)'s, use \(Y_b=\lfloor bX^{.502}\rfloor+1/2\); \(K>Y_b\) is the **exact** required condition. With \(c=1/L\) and cutoff \(J=X^6\), truncated Perron inserts this condition by
\[
       \frac1{2\pi}\int_{-J}^J
           (d_1d_2/Y_b)^{c+it}\frac{dt}{c+it}.
\]
Since \(K\) is integral, its distance from \(Y_b\) is at least \(1/2\); the pointwise truncation error is \(O(X^{-5})\) throughout the present support. The two twists \(d_1^{c+it}\), \(d_2^{c+it}\) preserve divisor bounds up to absolute constants, and the integral kernel costs \(O(L)\). **The short prime sequence is never twisted by \(t\).** This step uses the uniformity in divisor-bounded modulus coefficients in (1.4). It neither adds nor pays again any \(M\le X^{.502}\) term.

## 3. Recover the real product endpoints without an absolute-value theorem

Fouvry's theorem is for full dyad rectangles with \(x_{\rm F}=4NT\), not for the product cut. Fix \(r'\) and a common upper endpoint \(y\) with \(X+2\le y\le2X+2\). In each short-axis dyad put \(r\) into intervals with relative mesh \(L^{-B}\) and representative \(r_0\) in each interval. In that interval restrict \(s\) by \(X+2<r_0s\le y\) and by a long-axis dyad. This gives an ordinary rectangle with \(A_{r'}\) and \(B_{r'}\) each trimmed to intervals. The short SW in (1.3) has the same dyadic scale \(N\), not the short subinterval length; its uniformity on such trims follows from prime SW by partial summation. There are only polylogarithmically many rectangles, and any nonempty one has \(NT\asymp X\). Apply (1) after the cutoff separation in §2.

Reinstating the product cut changes for each \(r\) at most two \(s\)-intervals of combined length \(O(TL^{-B})\). If \((r,K)=1\) the raw cost per modulus is \(O(TL^{-B}/K+1)\), otherwise it is zero; the unit model costs \(O((TL^{-B}+1)/\phi(K))\). The modulus tuple harmonic sums and the count \(O(X^{.5594})\) give, uniformly in \(y\), a total \(O_A(XL^{-A})\) at fixed \(r'\), by first taking \(B\) large and then taking the theorem's log saving large. The same counting covers the unweighted errors before summation against (2). It does not put a separate endpoint maximum *inside* the signed modulus sum. Use partial summation on the **already summed** common endpoint error for each retained \(Z\)-multiplier in (2). This costs \(O(X/R_0)\), then \(O(R_0)\) outer \(r'\) choices. This proves the required \(O_A(X^2L^{-A})\) comparison of the true left count and its left unit-centred model.

The exact star can be imposed at the end of that comparison. If temporarily removed, offending tuples have \(|r-r'|\le\sqrt{r'}\). The fixed-\(r,r',K\) bound above gives total \(O(L^{O(1)}X^2/\sqrt{R_0}+X\sqrt{R_0}X^{.5594})\) in a dyad, and the left and original principal terms have the same first bound. The endpoint exponent is \(1+.008+.5594=1.5674<2\). Thus restoration of the star never costs a new distribution input.

## 4. Restore the unmodified \(m\)-principal term

After the absolute \(p\mid e\) charge, \(M\) is squarefree, exactly as in B50, but at this larger \(e\) a second-row prime \(p'\) may now divide \(K\) even with \(p'\ne p\). This is the only new large-prime collision in the return to the old model. Off the star edge it is empty in the true count: \(p'\mid K\) and \(p'\mid(r's-2)\) force \(p'\mid(r-r')\) but \(0<|r-r'|<p'\) (the \(s\)-class is a unit there). In the **left principal** for each \(K\), at most \(O(1)\) possibilities \(p'\mid K\) have \(p'>X^{.15}\). Each restricts \(s\) to one residue class modulo \(p'\), so the deletion costs \(O((X^2/X^{.15}+XR_0)L^{O(1)})\). The original AP model gives zero to those incompatible choices, as in B43. This also handles \(p'=p\), which B43 excludes ab initio.

The rest of [B50 §3](../batch50/uniform-left.md#3-recover-the-original-modulus-and-its-original-prime-integral) now applies on the present support, not just on the half-level subset. For clarity the essential steps are these:

- \(K=bM\) and \(m=6r'M\); the \(r'\) prime can occur once in \(e\) and gives an actual \(r'^2\) lift in \(m\). On compatibility, \(\phi(m)/(\phi(M)\phi(6r'))\) is \(1\) or \(r'/(r'-1)\) according as \(r'\nmid M\) or \(r'\mid M\). Keeping the exact factor or replacing it at cost \(O(X^2L^{O(1)}/R_0)\) makes no difference to the claimed error. Since \(M\) has only \(O(1)\) prime factors \(>X^{.015}\), the \((r,M)=1\) restriction in the principal comparison costs the same power bound if removed. At this larger cutoff a given \(K\) still has **bounded** original-label multiplicity: each of \(p,v_1,v_2,v_3\) chooses from \(O(1)\) primes \(>X^{.079}\), and \(e\) is then determined. Unique recovery of \(p\) is not claimed.
- From the left unit principal expand \((s,M)=1\); at \(3\mid K\) the long sequence already has \(s\) a unit. Small \(k\mid M\) with \(k\mid s\) puts actual \(q'\) in one reduced class modulo \(6r'k\). After fixing \(k,p'\), ordinary maximal prime BV over \(r'\) gives the original integral against \(dq'/\log q'\), including the exact same \(s(q'),q(q')\), and the small-\(k\) multiplier \(\mu(k)/(\phi(K)\phi(6r')\phi(k))\).
- On the original right side, away from \(r'\) the reduced-class test on \(M\) is \((r-r',M/(M,r'))=1\), because \(t=p'q'\equiv-2(r-r')/r\) at those factors. At \(r'\) it is always a unit, also at the lift. If \(b=3\), the additional test is \(r\equiv2r'\pmod3\) because \(t\equiv5\pmod6\). Expand the first test for \(k\le L^B\) and apply short prime SW to the one class modulo \(bk\), with multiplier \(1/\phi(bk)\). This gives the **same** coefficient, since \(\phi(b)\phi(M)=\phi(K)\). This transfer changes neither the \(p'\) prime indicator nor the original integrated weight. For fixed \(q'\), the \(r\)-weight has bounded variation with the same size \(O(X/R_0)\) and the left window is an interval, so the SW loss is unchanged.
- The two \(k>L^B\) tails are still charged by the counts \(O(T/k+1)\) and \(O(R_0/k+1)\), respectively, with \(\sum_{k\mid M}1/\phi(M)\) summed over moduli using \(\sum_{K\le X^{.5594},\,k\mid K}1/\phi(K)\ll L/\phi(k)\). For the latter formula \(b\in\{1,3\}\), \(k\mid M\) implies \(k\mid K\), and \(\phi(K)\asymp\phi(M)\). With bounded label multiplicity the tails are \(O(L^{O(1)}(X^2/L^B+XR_0+X^2/R_0))\). Thus the former calibration did not require a distribution result at \(M\), only at the small \(k\) and \(6r'k\). The larger \(M\) ceiling changes no small-prime or density hypothesis.

This identifies the signed left-centred estimate with the original error on \(M>X^{.502}\), without recreating a main term or double counting the paid part.

## 5. What closes, and what does not

Use B50 on \(M\le X^{.502}\) and the present proof only on \(M>X^{.502}\). With these disjoint errors the entire B43 (6) is \(O_A(X^2L^{-A})\). B43 (7) and (5) then give on the same sample and normalization
\[
 \mathcal Q(Z)-\mathcal Q(Z-W_3)
   =-\mathcal C(W_3,W_3)+o(H^2)
   \ \le\ -\frac{\mathcal M_3^2}{\mathcal M_{\rm all}}+o(H^2).
\]
Here \(\mathcal M_3^2/\mathcal M_{\rm all}\gg L H^2\); the sign and credit are for this one marked component, not the full \(Z\). In particular it gives no uniform moving-residue distribution theorem and no estimate for the original unmarked double-long block. A remaining research question should be about those other blocks, not about extending this same component to another small modulus box.
