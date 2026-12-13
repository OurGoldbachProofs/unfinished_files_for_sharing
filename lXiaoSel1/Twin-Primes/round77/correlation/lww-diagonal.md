# R77c | The Lü–Wang–Wu transfer: a signed main term and an actual diagonal

**Status.** Paper argument on the original dyad. It uses the prime-product sieve inputs cited below; this is not a reproof or a disproof of the cited preprint. No estimate solving the twin-prime problem is obtained. In particular the new positive row in §4 has a **semiprime**, not a prime, at the first end.

Use \(x=X,\ L=\log X,\ H=\mathfrak S_2X/L^2\) and \(\mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2)\). For this note put
\[
 \langle A,B\rangle_h=H^{-1}\sum_{X<t\le2X} A(t) B(t+h),\qquad h=\pm2,
\]
**without** averaging or conjugating. Reflection of the two entries changes h to \(-h\), at cost \(O(1/H)\) for bounded weights. Write \(Y_a=1_{P^->X^a}\), and \(P,F_a,G_a,D_a\) for its one- through four-prime layers, counted with multiplicity in \(\Omega\). Let \(f_i=Y_a i^\Omega\), with the cutoff a understood. Throughout, both-rough counts are \(O_a(H)\), by the two-root upper sieve in [R77 §2](../lead/stability.md). Logs of either endpoint may thus be replaced by L at cost \(o(HL)\) on such counts. The final \(O(X/L^5)\) fifth layer at \(a=.2\) has this negligible cost too.

## 1. Which substitutions survive?

The source is [Lü–Wang–Wu, arXiv:2610.20242v2 (PDF)](https://arxiv.org/pdf/2610.20242v2), SHA256 7ac341311b4a648c32c2b23b3029e1f4a3202258b55614a33ba7e8282423d000. The locations below use printed page numbers and equation numbers; lines refer to the pinned PDF's companion layout text split with Python splitlines.

* [pp. 4–5, (2.1)–(2.5), lines 195–258](https://arxiv.org/pdf/2610.20242v2#page=4). Keep \(U=V=X^{1/5}\), but in the **identity** (2.3) multiply by \(Y_a(t)\Phi(t)\) for any bounded test, \(a\ge1/5\). The cutoff in the paper is instead \(R_Z\) with \(Z=\exp(L^{.24})\). Then \(T_1=\sum_t Y_a(t)(\log t)\Phi(t)\), \(T_2=0\), and
\[
 T_3(\Phi)=\sum_{X<mn\le 2X;\ m,n>1}\mu(m)Y_a(m)Y_a(n)(\log n)\Phi(mn).
\]
Indeed the only divisor surviving below U is 1, and \(c_V(n)=\sum_{\ell\mid n,\ell>V}\Lambda(\ell)=\log n\) on the sifted support. Thus \(T_3\) has coefficient \(-\log t\) at every rough composite other than a prime power, and zero at a prime. Prime powers here have total error \(O(\sqrt X L^2)\) for bounded tests. This is an algebraic change, **not** a transfer of Prop. 2.2: e.g. on \(D_0<d\le2D_0,\ D_0=X^{.30}\), at \(a=.2\) and \(\chi=1,\tau=0\), the sum of \(\mu(d)Y_a(d)d^{i\tau}\) is \(-(1+o(1))D_0/\log D_0\). At \(a=.265,.302,.30438\) use \(D_0=X^{.38}\) instead. All examples have \(X^a<D_0<2D_0<X^{2a}\) eventually.
* [p. 7, (2.12)–(2.16), lines 347–404](https://arxiv.org/pdf/2610.20242v2#page=7), [pp. 69–70, (5.33) and removal, lines 4870–4916](https://arxiv.org/pdf/2610.20242v2#page=70). Each of \(K\ge1\) bands has primes in \((\exp(L^{a_j}),\exp(2L^{a_j})]\), \(1/10<a_j<1/5\), reciprocal mass \(V_j\sim\log 2\). Each factor of W includes \(\omega_j(t)\rho^{\omega_j(t)-1}/V_j\) for \(0<\rho<1\); therefore \(WY_a=0\). **Even** averaging disjoint copies as in Prop. 2.3, the residual \(1-b^{-1}\sum W_j/m_j\) is exactly 1 on the whole desired support. Its restricted mean square is the full restricted mass, not little-oh of it. For \(a=.2\) that mass, with p prime, \(Y_a(p+2)=1\), and weight \(\log p\), is \(>2.3697 HL\) for large X by [R77 (1)](../lead/fifth.md). The original order of limits, X first for fixed b, then b large, gives \(o(X)\), not a transferred \(o(HL)\) estimate.
* [pp. 71–72, §6 Prop. 6.1, lines 4924 onward](https://arxiv.org/pdf/2610.20242v2#page=71). Its unrestricted squarefree density is \(\prod_{\ell\nmid h}(1-1/(\ell(\ell-1)))\) over primes. With the rough gate imposed one can instead remove squares **before taking any signs**, by \(\sum_{\ell>X^a}^{\sqrt{3X}}3X/\ell^2\ll X^{1-a}\). Thus \(\lambda Y_a=\mu Y_a\) and \(\mu^2 Y_a=Y_a\) in sums up to negligible error, but the unrestricted Euler density is not the conditional density and this step does not distinguish parity.

## 2. What is actually needed on the full gate?

Here \(a=.2\), \(Y=Y_a\) and \(F,G,D\) omit the index. First, separately in either orientation,
\[
 \liminf\langle A,Y\rangle_h\ge b_0\,m(A),
 \quad A=F,G,\qquad b_0=\tfrac72\log3-4\log(3/2)>2.22328,                     \tag{1}
\]
where \(m\) is ordinary mass in units \(X/L\). This uses only [R27 §§2–3](../../round27/correlation/axis-lower.md) **before** the second and subsequent improvements. At \(b=(1-100\delta)/7\) the initial negative level \(4b\) and its three slots are unchanged. In the subtracted least-prime sum the part below \(1/7\) still vanishes in the limit; for \(1/7<v<1/5\) use the detached prime in slot 2 with residual level tending to \((1-v)/2\). Its ratio to v is in \([2,3]\); the lost price is precisely \(4\int_{1/7}^{1/5}dv/(v(1-v))\). Here \(2s+v=1,\ 2s+5v\le1.8\) for \(s=(1-v)/2\); the actual levels are reduced as in R27. The true least prime is a medium SW axis for G and the unbalanced part of F (now still at least \(X^{.2}\)); both-primes-above-\(1/3+\delta\) uses the same two HB3 expansions as R27. The end comparisons, presieve remainders and ordered boxes are unchanged, with input coincidences still costing \(X^{1-.2+o(1)}\). Use compact smooth minorants for a sharp-dyad lower bound and then exhaust the dyad. This explains why the proof transfers, rather than asserting that its fixed .265 statement is the .2 statement.

Use \(m(F)=\log4,\ m(G)>.40609\), and the upper bounds \(U<1.317082,\ V<.049195\) on either orientation of G,Y and D,Y in [R77 (1)](../lead/fifth.md) (the partial series through 30 already proves the cited lower mass). Put \(\Phi_0(t)=f_i(t+2)\). The **whole** rough Vaughan arm satisfies
\[
 (\Im-\Re)\frac{-T_3(\Phi_0)}{HL}
 =\langle Y-P,Y\rangle_2-2\langle Y-P,G+D\rangle_2+o(1)
 >1.25.                                                                \tag{2}
\]
Indeed \(i,-1,-i,1\) have the indicated signed prices \(1,1,-1,-1\); use (1) and subtract \(2(U+V)\). In particular this arm cannot be made \(o(X/L)\). At \(a=.265\) the same argument uses [R27 (1)](../../round27/correlation/axis-lower.md) with \(b_0=.8767367\) and the [R76c](../../round76/correlation/cap.md) G cap .316254, D absent.

For the exact nonconjugated test \(I_X=-\Im\langle f_i,f_i\rangle_2\) of [R77](../lead/fifth.md), take \(\Phi_*(t)=(i^{\Omega(t)}-i)f_i(t+2)\). This vanishes at primes. The algebra of §1 yields
\[
 I_X=N_X+\Im\frac{T_3(\Phi_*)}{HL}+o(1),\quad
 N_X=-\Re\langle Y,f_i\rangle_2
     =\langle Y,F-D\rangle_2>3.0329 .                                  \tag{3}
\]
The last inequality uses (1) in the reversed orientation. To attain \(I_X\le1.908+o(1)\) along a sequence, this arm must therefore have **negative** imaginary part below \(-1.1249 HL\) along that sequence, not merely a small modulus. Equation (3) is not an estimate of that arm: the Mangoldt side with \(\Phi_*\) loses all primes and the identity leaves the unresolved signed difference.

## 3. Deleting all labels is false as a quadratic estimate

The relevant operator is [pp. 15–16, (4.3), (4.6)–(4.8), lines 961–1070](https://arxiv.org/pdf/2610.20242v2#page=16). In a box \(m\sim M,n\sim N\), i.e. lower-open dyads, \(MN\asymp X\), it takes the square over the **same** residual h of the sum on \(mn+2=ah\), \(a=\prod p_j\), with a dyadic partition weight \(\eta(a/Y')\) and normalizer \(\prod V_j^{-1}\) inside. [Prop. 4.2, p. 18, lines 1181–1187](https://arxiv.org/pdf/2610.20242v2#page=18) chooses \(A_0,K\) given the requested saving A and estimates the difference from the major expression by \(O(MNY'L^{-A})\). [Prop. 5.3, p. 63, lines 4419–4429](https://arxiv.org/pdf/2610.20242v2#page=63) bounds the major expression on \(\alpha_m=\mu(m)R_Z(m),\ |\beta_n|\le L^C R_Z(n)\); common Mellin twists are allowed but are not needed here. In particular one must not set K to zero in the combined conclusion.

Indeed replacing the list by the empty product gives \(a=1\). Take a fixed dyadic \(Y'\) with \(\eta(1/Y')\ne0\), and strip that constant. At the permitted coefficients \(\beta_n=c_V(n)R_Z(n)\) the quadratic expression would be
\[
 Q_0(M,N)=\sum_h\left|\sum_{\substack{m\sim M,n\sim N\\mn+2=h}}
                       \mu(m)R_Z(m)c_V(n)R_Z(n)\right|^2 .                 \tag{4}
\]
Already at \(M=X^{.375},N=X^{.625}\), taking two genuine primes within the lower 10 percent of their dyads yields \(\gg X/L^2\) distinct products and values \(-\log n\) on the inner sum; no other factorization fits. Hence \(Q_0\gg X\), so the combined arbitrary saving fails. This example uses **the original \(R_Z\)** and \(M,N\ge X^{1/5}\), not the false strengthened Prop. 2.2.

More importantly, even restricting the outer h in (4) to the actual \(P+F_a\) gate, for \(a=.2,.265,.302,.30438,.30460\), some such dyadic box has
\[
                     Q_0^{\,P+F_a}(M,N)\gg X/L.                            \tag{5}
\]
This follows from §4 by pigeonholing \(O(L)\) choices of dyadic M, each allowing \(O(1)\) choices for N. Every retained semiprime product has its smaller factor of exponent very close to .375 and only this one order fits the box; hence the entry still has modulus \(\gg L\). All retained h are squarefree after a negligible deletion. This survives either choice \(R_Z\) or \(Y_a\) on m,n. On the support of §4 the unboxed, small-factor-first sum with phase \(i^{\Omega(h)}\) also has modulus \(\gg X/L\), since the two possible phases are perpendicular and the coefficient \(-\log n\) has constant sign. This **does not** force either one phase separately or control their signed real difference.

## 4. A real sample certifying (5)

Fix \(\ell=.3749,\ r=.375,\ c=.3751,\ I=(\ell,r]\). Write \(F_I\) for products of two primes with smaller exponent in I; their ordinary mass is \(m_I=\int_Idu/(u(1-u))\). For either shift separately the following are lower bounds on \(\liminf\langle F_I,P+F_a\rangle_{\pm2}\):

| a | lower bound | method |
|---|---:|---|
| .265 | \(2.0\cdot10^{-6}\) | plain reverse BV |
| .302 | \(6.1\cdot10^{-6}\) | plain reverse BV |
| .302 | \(1.16\cdot10^{-5}\) | improved corner |
| .30438 | \(1.26\cdot10^{-6}\) | improved corner |
| .30460 | \(2.75\cdot10^{-7}\) | improved corner |

The .2 version follows by inclusion from .265. Here the first endpoint is **required composite** and the shifted endpoint can be prime or semiprime. These are not improvements of a prime-input Chen exponent.

**First end.** Take \(d=\min(1-r,(2+3\ell)/5)=.62494\). On a genuine smaller prime axis of exponent \(u\in I\), the direct two-slot lower sieve in [R27 §4](../../round27/correlation/axis-lower.md) gives
\[
 \liminf\langle F_I,Y_a\rangle_{\pm2}\ge
        m_I\,\frac2d\log\frac{d-a}{a}.                                     \tag{6}
\]
To check the changed cut, \(2a<d<4a\); the first square test holds and all following square prefixes follow from the even cubic test. Thus at levels with slack the descending list splits greedily into capacities tending to \(u,d-u\): if the next item cannot fit either bin the remaining capacity is smaller than twice the item, contradicting the square test. The two conditions of [Pascadi v2 Prop. 4.4 (4.15)](https://arxiv.org/html/2505.00653v2#S4) in these two slots are \(u+d\le1,\ 5d-3u\le2\); reserve slack for the small sieve as in [R6 §2](../../round06/sieve/r6-parity-axis.md). Use the genuine prime, not a semiprime surrogacy, as the Siegel–Walfisz input. Both input primes exceed every sieve prime. This proves (6) in the same successive limits.

**Reverse charge.** Since \(a>1/4\) on the five lines of the table, it suffices to subtract \(\langle G_a,F_I\rangle_{\mp2}\). Mark the smaller F prime p, \(u=\log_Xp\in I\), leaving its cofactor to an upper sieve. On G boxes ordinary BV up to \(X^{1/2-\delta}\) gives the per-unit charge
\[
                 16\int_I\frac{du}{u}
                 \ \le\ 16(1-\ell)m_I.                                    \tag{7}
\]
Indeed the residual level tends to \(w=.5-r=.125\), so \(2/w=16\), **not 10**. Sieve the cofactor through a cutoff with level/cutoff ratio in \((2,3)\); it always lies below every mark. Thus the modulus \(p d'\) recovers p uniquely; prime factors of the G input do not coincide with the small labels and the p coprimality correction costs \(o(H)\). The BV statement here is the standard convolution version on a fixed finite product of true prime intervals, as in [R31 §2](../../round31/repository/signed-second.md): one may group the three primes into two blocks with lengths between \(X^\delta\) and \(X^{1-\delta}\), separate sharp endpoints into boxes, and use SW at small conductors and the multiplicative large sieve above the logarithmic threshold. The modulus has shift \(\pm2\) and is odd. The main mark has weight \(1/(p-1)\), giving \(du/u\); the factor 2 of the odd-input sieve is already in \(\mathfrak S_2\).

For the improved lines only, on the G region with largest exponent \(v>c\), replace the 16 in (7) by \(2/w'\), \(w'=2a-r\). Indeed \(v\le1-2a<.4\) in the limiting simplex. Take that true largest prime as SW axis, capacities \(v,2a-v\), holding p inside the first slot; \(v-u\ge c-r>0\). The remaining upper Rosser labels satisfy all square-prefix tests by their odd cubic tests, hence fit in \(v-u,2a-v\) at level tending to \(w'\le2a-u\). With the total level approaching \(2a\), one has \(v+2a\le1,\ 5(2a)-3v<2\) since \(v>.375\). This is [R6 §2](../../round06/sieve/r6-parity-axis.md) with a marked modulus in the first slot. In detail shrink the total level by \(50\delta\), take the first capacity \(v-\delta\), leave a \(\delta/10\) presieve reserve and \(O(\delta)\) cell slack. The mark is larger than the cutoff so the first-slot coefficient is still bounded after separating ordering and comparisons; use the fixed-cell Fourier procedure of [R2 §4](../../round02/repository/pascadi-upper.md). The possible mark coincidence with an input prime is harmless: in the principal term the sum with a common prime factor exceeds no more than \(X^{1-a+o(1)}\) since summing \(1/\varphi(pd')\) over p dividing a G input costs \(X^{-a+o(1)}\) per input. The true congruence cannot have that coincidence. Boundary boxes are charged by the same majorant before the partition is refined, not by bounding their raw counts in H units. First fix all slacks and boxes, let X tend to infinity, remove the presieve loss then the slack, and exhaust the fixed cells. No endpoint is invoked as a level of distribution.

The ordinary mass of this corner is at least
\[
 \kappa=\frac{(1-2a-c)^2}{4(1-2a)((1-c)/2)^2}.
\]
Indeed for fixed v the smaller of the other two exponents ranges from a to \((1-v)/2\), and the product of those two exponents is at most \(((1-c)/2)^2\). There is no permutation factor for this ordered triangle, since \(1-2c<c\). In particular the normalized **lower** price is
\[
 m_I\left\{\frac2d\log\frac{d-a}a
 -(1-\ell)\left[16m_3(a)-(16-2/w')\kappa\right]\right\},\quad
 m_3(a)=\int_1^{1/a-2}\frac{\log v}{1+v}\,dv.                             \tag{8}
\]
Omit the gain in brackets for the plain lines. [lww_check.py](lww_check.py) uses only rational arithmetic for the decisions: \(m_I\ge(r-\ell)/(r(1-r))\), atanh log series from below, and the positive \(m_3\) series of [R6 §1](../../round06/sieve/r6-parity-axis.md) through 79 with tail at most \(x^{81}/(1-x)\), \(x=(1-3a)/(1-2a)\). The printed decimals are not used for the comparisons.

Equation (5) says that deleting **all** labels is not a technical loss recoverable by improving the log bookkeeping of the same square. It does not preclude identifying a signed main term by a different argument. On the true subrow used above (4) has only the diagonal in the factorization variable, so removing that diagonal there would remove the entire signal.
