# The signed gap-two estimate after censoring a second large prime

**Paper reduction. Two complementary lower bounds at the end remain open.** We exclude an entire family of moduli, not by bounding their signed sum by zero but by changing the selection rule. The exclusion applies to the discrepancy here, not to the other observable ZZ.

## 1. Observable and proved comparison

Let \(X\to\infty\) through positive integers, \(V\ge0\) smooth of integral one and compact support in \((1,2)\), and
\[
 H=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)X/\log^2 X,\qquad
 [f,g]=H^{-1}\sum_m V(m/X)f(m)g(m+2).
\]
Let P denote the prime indicator and F the indicator of a squarefree product of four primes with three of their exponents \(\log_X p\) in \((.144,.272]\), the other above .272. Put \(PP=[P,P]\), \(J_h=H^{-1}\sum_m V(m/X)F(m)P(m+h)\), \(h=\pm2\). Use \(e=.0002,\ \eta=.45,\ w=X^\sigma,\ 0<\sigma<.001,\ \lambda=23e/19,\ \kappa=17/4\). Put \(R=3/2\),
\[
 K_e(z)=z(z-\lambda)+e^2q(z/e),\quad
 q(t)=\begin{cases}23t/19-t^2&0\le t\le1,\\
 4(t^3-3R^2t+2R^3)/19&1<t<R,\\0&t\ge R.\end{cases}
\]
This kernel vanishes through e. Let d run over the squarefree integers with
\[
 X^{.49}<d<X^{1-e},\quad w<P^-(d),\quad P^+(d)<X^{1/2},\quad
 \#\{p\mid d:p>X^{.001}\}\le40,\quad
 \color{blue}{\#\{p\mid d:p>X^\eta\}\le1}.                         \tag{1}
\]
Powers on the boundaries, including the square root, are immaterial to limiting statements. Let \(D=(\log_X p)_{p\mid d}\) and use exactly \(\Psi'\) of [EC (2)](finite-interfaces.md) with all medium pairs forbidden and \(\alpha\equiv1/2\). Every d in (1) already avoids these pairs. This nonnegative bounded price applies the repair only on selecting a medium prime and three smaller primes whose log sum is at most \(1-p-\eta\), where p in this test is the medium **exponent**. Let \(I_h=\int V(u/X)\,du/\log(u+h)\). Put
\[
 \mathcal D_{h,\sigma}
 =H^{-1}\sum_{d\ {\rm in}\ (1)}\mu(d)\Psi'(D)K_e(1-\log_X d)
 \left(\sum_{\substack{d\mid m\\P^-(m)>w}}V(m/X)P(m+h)
       -\frac{I_h}{\varphi(d)}\prod_{2<r\le w,\ r\ {\rm prime}}
                        (1-1/(r-1))\right).
\]
The Möbius sign concerns d, not the complementary quotient. Write \(\overline{\mathcal D}\) for the average over the two signs at the same X and \(\sigma\).

We prove, using [R33](../../round33/lead/merge.md) with the same parameters,
\[
 \liminf_{\sigma\downarrow0}\liminf_X (J_h+\kappa PP-\mathcal D_{h,\sigma})
                    > .1101 .                                      \tag{2}
\]
With only the classical \(C=4\) density comparison this becomes \(>.1032\). Using [batch 05 §2](../batch05/arithmetic-targets.md), with its exact Z, and shifting V by two at cost \(o(1)\),
\[
 5.25\limsup_X PP\ \ge\
 \limsup_{\sigma\downarrow0}\limsup_X\big([Z,Z]+\overline{\mathcal D}\big)
                 -3.6099879500324+.1101.                            \tag{3}
\]
In particular **3.50 on this joint observable would suffice**. The limits in the two directions are not optimised separately.

## 2. Ordinary integral of the deleted and repaired terms

The finite inequality required before smoothing is [EC (1)–(3)](finite-interfaces.md). We replay R33 §§3–4 with it. To avoid any circularity, we use the ordinary lower estimate **before** subtracting the R33 smoothing and cap costs, then keep all those costs and pay additional ones below. The difference \(T-T'\) has no globally assumed sign.

Use the ordinary factor-list measure \(\mu_{\sigma,v}\) of [R31](../../round31/repository/signed-second.md): on n labels \(\ge\sigma\) of total v its density is \(1/(n!\prod x_i)\) in the first \(n-1\) coordinates. For a nonempty residual list of total v the unrestricted alternating sum of \(K_0(z)=z(z-\lambda)\) has ordinary integral \(v-\lambda+(v-2\sigma)_+\) when \(v\ge\sigma\), hence \(2v-\lambda\) in the limit. The empty residual has transform zero. This follows by taking the singleton and pair terms; higher differences vanish. All such integral formulas have uniformly bounded integrands in the marked variables after summing the residual signs, so tiny remaining totals are harmless at this stage.

Write \(S=1-2\eta,\ I=\log(1/(2\eta)),\ H_1=\log((1-\eta)/\eta)\). We allow \(.45\le\eta<.5\) in these calculations. For a forbidden pair of exponents \(p,q\in(\eta,.5)\) write \(s=1-p-q\), and use \(P_0,D_i,E_{ij}\) from EC §3. First integrate the deleted G over the residual lists of total s. Extracting an ordered small label cancels its reciprocal. In the limit the respective degree 0–3 contributions are
\[
 P_0(2s-\lambda),\quad
 -\int_0^s D_x(2(s-x)-\lambda)\,dx,\quad
 \int_{x+y<s}E_{xy}(2(s-x-y)-\lambda)\,dx\,dy,\quad
 -\int_{x+y+z<s} c(x,y,z)(2(s-x-y-z)-\lambda)\,dx\,dy\,dz.
\]
We have \(P_0\le10.01-19.5s\). Indeed \(x c(x)=1/((1-x)(1-x-\lambda))\cdot(1-\lambda)-1\); its derivative dominates that at \(\lambda=0\), by subtracting \(x\lambda/((1-x)^2(1-x-\lambda))\) to recover the unperturbed function. Hence the secant slope to .5 is at least \((4-1/.55^2)/.05>13.8\), and \(12pq\le3-5.7s\). Also \(29.27\le D_x\le43\). Thus the sum is at most
\[
 2s(10.01-19.5s)-29.27s^2+43\lambda s+(61/3)s^3+6.01\lambda s^3/6
              \le20.04s-66s^2 .
\]
With the unordered-pair density \(dp\,dq/(2pq)\), the cost is at most
\[
 A=\tfrac{\kappa}{2}(20.04J_1-66J_2),\quad J_1=I(I-S),\quad
 J_2=I^2-2SI+(.25-\eta^2)I+S^2/2 .                                    \tag{4}
\]
These are the first and second moments of s against \(dp\,dq/(pq)\), not a product of means.

In the repair term choose p and an ordered small triple A. Once p is selected no other part larger than \(\eta\) is eligible. The remaining total \(v=1-p-\sum A\) lies between \(\eta\) and \(1-\eta\), so at most one such part occurs. The alternating residual equals the unrestricted one **plus** the unrestricted one on deleting that part, integrated against \(dr/r,\ \eta<r<v\). This follows by pairing subsets and works for every kernel below. The limiting upper price is at most \(2(1-\eta)(1+H_1)\). With the sign of the four marks positive the total additional debit is bounded by
\[
 A_1=\kappa Z_*\,2(1-\eta)(1+H_1),\qquad
 Z_*=(6.01/2)\,I S^3/6,                                             \tag{5}
\]
using the simplex volume of the triple, not an extra combinatorial factor.

## 3. Signed smoothing, truncation and transfer

Use the same domination \(0\le\nu\le C\mu_{\sigma,1}\) as R33, \(C=3.269\) via R20 test A or 4 via R31. Against \(\nu-\mu\) each **incremental** absolute ordinary estimate costs at most \(C-1\); no centering discount is taken here. [R32 centered §§3–4](../../round32/lead/centered.md) bounds the absolute ordinary integral of the unrestricted smoothing difference at a fixed remaining total \(\ge6e\) by \(3.14e+o(1)\), and on free lists of total less than \(6e\) by \(44e^2+o(1)\). The empty list has zero error.

Let
\[
 B=10.01+43S+61S^2/2+6.01S^3/6,\qquad R_0=\kappa(C-1).
\]
For the forbidden pair use \(I^2/2\) for its mass, and when the remaining total is short eliminate q with density at most \(1/\eta\) after p and all smaller marks are fixed. In the repair \(v\ge\eta\), so the short case arises only when deleting a further part above \(\eta\), with the same density bound. Thus the two costs, up to \(o(1)\), are
\[
 A_2=R_0 B\left(\tfrac{I^2}2 3.14e+\tfrac{I}{2\eta}44e^2\right),\qquad
 A_3=R_0 Z_*\left(3.14e(1+H_1)+44e^2/\eta\right).                     \tag{6}
\]

To truncate only the selected labels above .001 use [R31 (11)](../../round31/repository/signed-second.md) on each residual, excluding all ineligible labels. Already marked are at most \(2+3=5\) or \(1+3=4\), so at least 36 further labels are needed. After extracting \(\ell\ge M\ge36\) of them the remaining alternating transform has ordinary absolute integral below 6 at totals \(\ge6e\): use R33's unrestricted 3, plus at most \(3H_1+.001/\eta\) after deleting a possible ineligible part in the repair. The short free-list integral is below .001; no ineligible part can occur there. Mass and total-size density of the extracted labels cost at most \(7^\ell/\ell!\) and \(1000\cdot7^{\ell-1}/\ell!\) respectively. Majorise the inversion coefficient by \(\binom\ell M\) and sum using \(\exp(7)<1100\). This gives a further cost
\[
 A_4=R_0\cdot 7\cdot1100\cdot \frac{7^{36}}{36!}
                      (I^2 B/2+Z_*).                                \tag{7}
\]
The two stages are essential: truncating all subsets absolutely before the alternating differences would not give (7).

All new selection conditions are fixed linear cuts at fixed \(\sigma\); their exceptional planes have zero ordinary measure. In particular equality in the repair threshold fixes a complementary total \(\eta>0\), not the automatic total-one plane. Bounded prices allow [R31 §5](../../round31/repository/signed-second.md) to drop moduli through \(X^{.49}\) by BV, with the same true presieve and order of limits, and to evaluate the ordinary harmonic subtraction; full selections have zero weight. Thus subtract (4)–(7) from the R33 certified \(N_e\), not from an estimate of its signed remainder. [price_check.py](price_check.py) uses rational interval bounds on each logarithm via the positive atanh series and its geometric tail; all gate comparisons use fractions. For \(\eta=.45,e=.0002,C=3.269\), the certified lower comparison is above .11016; at \(\eta=.46\) it is above .11978. The test with \(e=.00005\) reaches a larger modulus, hence its prices may not be interchanged with these.

## 4. What is still open

Let \(D_0,D_1\) be the pieces of the two-direction average with **zero** or **one** selected prime above \(X^{.45}\), respectively. The split is by the modulus d, not m. A sufficient pair of questions for every fixed V is
\[
 \liminf_{\sigma\downarrow0}\liminf_X D_0\ge-.015,\qquad
 \liminf_{\sigma\downarrow0}\liminf_X D_1\ge-.015.
\]
The budget split is illustrative; an estimate of \(\overline{\mathcal D}\) directly to \(-.03\) would suffice together with [batch 05 ZZ](../batch05/arithmetic-targets.md). The stronger route here is the single observable (3), requiring no separate lower limits.

**No conclusion of (2) bounds either error by itself.** All true signs, the dyadic window, the true small-factor exclusion and the main term are compulsory. There is no assertion of complete multiplicative independence of the errors, or of the two tests over different scales.
