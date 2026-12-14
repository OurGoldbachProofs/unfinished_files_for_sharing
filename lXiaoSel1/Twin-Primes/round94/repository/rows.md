# R94r-B · Moving deletions of the genuine semiprime rows, from a second Lean chain

**Status.** Static source audit with a paper transfer. No Lean build, no external code run, no priority claim. This is not just substituting .568 for a band cap, and is not a proof of twins. Use \(X<n\le2X,\ n-2\) prime, \(L=\log X,\ \mathfrak S=2\prod_{p>2}(1-1/(p-1)^2),\ H=\mathfrak S X/L^2\). X may be taken integral (otherwise start with \(\lfloor X\rfloor\) and trim the limiting exponent edges). We use only this sign.

Take \(N_{.3045}\) of [A](lift.md). To remove semiprimes, allow each prime \(X^{.3045}<r\le\sqrt{2X}\) its **own** union \(\mathcal J_r\subset(X/r,2X/r]\) of intervals. Remove \(n=rq\) with \(r<q\) prime and \(q\in\mathcal J_r\); no deletion if n is prime. Suppose
\[
             |\mathcal J_r|\le X/(900r)
\]
in ordinary length, and at most \(L^B\) intervals per r, for any fixed \(B\ge0\). These intervals can depend on **all of the data**, including the actual primes, and need not have any minimum length. Then uniformly for these deletions,
\[
    \liminf_{X\to\infty} H^{-1} N_{.3045}^{\,\rm retained}>.00001876.      \tag{1}
\]
For \(B<1\) the source step is the literal rectangle theorem below. For general B the stronger log error is a paper adaptation of its actual proof. The almost-all-row result in §3 uses this same adaptation. No implication that the retained count must contain a prime-prime pair: it can consist entirely of semiprimes. In particular this addresses concentration after small row-dependent interval exclusions, **not** arbitrary exclusions of the prime q vertices.

## 1. What the public source actually supplies

Pin [CGandGameEngineLearner/goldbach-proofs at b7915e0f7172b5a939700f953cc5a8b577d6841e](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes). File paths below start there; thereafter S/ denotes its subdirectory RedTeamSplitSwitchUpper/. See also the [Desk tie](../../round80/repository/desk-proof.md) for the BalancedSwitchBand0568 entry, not an assertion that each imported file was independently accepted at this commit.

* [BalancedSwitchBand0568.lean:7–22,30–57](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/BalancedSwitchBand0568.lean#L7-L57) bounds **all** \(r<q,\ X/2<rq\le X,\ rq-2\) prime, \(r\in[X^{.45},X^{.49}]\) by \((.568+\epsilon)\mathfrak S X/(2\log^2X)\). This is not itself new on our full band: the older genuine product price \(3.243310\) times its ordinary mass is smaller than .568. The proof calls TwinSwitch.OrdinaryBand.half_count (BlueBalancedSwitchLower.lean:186ff) with starts 0 and 80. Both take the **same** argument TwinSwitch.Sieve.rectUpper. We use that argument, not the coarsened total and not the independent marked split condition.
* [S/FinishShape.lean:8–26](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/RedTeamSplitSwitchUpper/FinishShape.lean#L8-L26) defines RectUpper. For i from 0 to 159, \(l=.45+i/4000,\ h=l+1/4000\), every fixed positive tolerance and all sufficiently large natural X: let \(t\in[l,h],\ X^t/2\le N\le2X^t,\ X/3\le NU\le2X,\ 0\le2(V-U)\le U\), with N,U,V natural. Take **any subset** I of the primes in \((N,2N]\), but **all primes** \(Q(U,V]\) in \((U,V]\). Then
\[
 \sum_{r\in I,\ q\in Q(U,V]}1_{\mathbb P}(rq-2)
 \le (K_i+\epsilon)\mathfrak S\,|I|\,\#Q(U,V]/L + X/L^4.                \tag{2}
\]
No fixed subset restriction before the large-X quantifier. The factor is half the Lean rate because ChenCore.twinConst in ../Goldbach/WeakChen17693SmallFactorTail/Core.lean:51–52 is \(\mathfrak S/2\). S/SieveNumbers.lean:17–25 gives
\[
 a=.4(1+l),\quad b=\mathbf1_{i<80}(.00224-.0665(l-.45)),\quad
 \theta_i=a+b-.000002,\quad z_i=a-h-10b-.000025,
\quad K_i=\frac2{\theta_i}
     \left(1+\mathbf1_{i<80}\frac{\theta_i(\theta_i-5z_i)_+^4}{480z_i^5}\right).
\]
No interpolation over the change at i=80. E.g. at i=40 we can take \(t=.46,\ N=\lfloor X^{.46}\rfloor,\ U=\lfloor X/N\rfloor,\ V=U+\lfloor U/10\rfloor\); \(\theta_i=.585573,\ z_i=.107975,\ K_i<3.416697\). The source estimate must be applied before treating the second prime interval as data dependent.

## 2. Dependency and log-error audit

1. S/Rect.lean:7–8 proves rectUpper by rectUpper_of_distribution (Disp.rectangleDistribution ETwo.spectralInput). S/Disp.lean:7–8 uses dyadicHighDistribution then rectangleDistribution_of_dyadic. S/DispDyadic.lean:21–53 sets a slack of \(1/(2\cdot10^7)\), using mixedTwo_power, smoothThree_power hspec, firstOne_power and main_power. S/DispRectOuter.lean:139–162 combines high_global with **norm_lowRect_shape**, not a silent deletion of all low conductors.
2. S/ETwoDI.lean:41–62 defines the needed spectral input. For \(x^{.3}\le N\le x,\ N>1\), a common smooth cutoff equal to 1 on \([N,2N]\) works for \(x^{.016}\le U\le x,\ 1\le V\le x,\ 1\le W\le UV\) and either sign of the frequency. These local letters are not the rectangle endpoints. For arbitrary complex B the square estimate uses the sum of \(|B|^2\), multiplied by \(C x^{10^{-12}}\) and
\[
  NV(UV+W)(N+NU)+N^3V\sqrt{(UV+W)U}+N^2WU.
\]
S/Spectral.lean:244–282 gets it from physical_classical_bound_M0 in S/DIBound02.lean:917–945, including the j-wise window lower/upper constraints there, verified via scale_inputs. This is correctedKSq (S/DIBound00.lean:86–88) with \(D=C=N,\ Q=W\); the \(N^2WU\) term is present. It does not supply a free sign gain on a prime Fourier matrix.
3. [S/SieveRemainder.lean:358–372](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/RedTeamSplitSwitchUpper/SieveRemainder.lean#L358-L372) gives RectangleDistribution with **every fixed** log saving exponent and divisor bound exponent. It is one weighted sum over odd factors up to \(X^q,X^r,X^s\) with real coefficients \(\alpha(d_1)\beta(d_2,d_3)\) bounded by fixed divisor powers; active \(d_2d_3\) has all factors at least \(X^{u_0}\), \(u_0>0\) fixed. S/SieveNumbers.lean:8–15 requires nonnegative \(q,r,s\), \(q<t,\ s<1-2t\) and
\[
 t/2+q/2+4(r+s)-s/2<1,\qquad t+q/2+2.5(r+s)-s/4<1
\]
with the indicated slack. E.g. \((t,q,r,s)=(.46,.459,.072,.055)\) has left sides .94, .99325 and total .586; this checks an admissible shape, not arbitrary weights on all moduli at that total.
4. **Paper log-power recovery.** [S/SieveFinal.lean:466–537](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/RedTeamSplitSwitchUpper/SieveFinal.lean#L466-L537) first chooses the normalization and fixed R. With \(m=(R+1)^2\) line 472 asks for log saving \(m+5\) and divisor exponent \(2(R+1)\). Lines 516–522 cover the count by the main price plus the signed remainder. No other additive error is introduced. Lines 523–537 call S/SieveRemainder.lean:671–687 bound_pruned_remainder with an **arbitrary nonnegative err** (seed exponent J=0), giving total error at most \(\mathrm{err}\sum_{r=0}^R\mathrm{rosserExpansionCost}(X,r)\). S/SieveFinal.lean:83–126 bounds the sum by \(O_R((1+L)^m)\). Request \(m+D+1\) instead at line 472, change the bound in 523 accordingly, and apply the same inequality. Thus (2) holds on paper with \(X/L^D\) for every fixed positive integer D. Neither the bin, the normalization nor the real main-term tolerance changes. This modification is not a Lean declaration.

## 3. Simultaneous price and a deletion that needs the better band

Use (2) for \(X^{.45}\le r\le X^{.49}\), choosing a half-open convention for adjacent bins. For other r exponents in \([.3045,.5+O(1/L)]\) the corresponding upper coefficient \(K=4\) with error \(X/L^D\) follows from the [product BV argument in R38 §2](../../round38/repository/dense-core.md). More explicitly on rectangles both scales exceed \(X^{.30}\) and their product is comparable to X. The high primitive conductors give arbitrary log saving by the multiplicative large sieve and Cauchy through \(X^{1/2-\delta}\). For the polylog conductors use Siegel–Walfisz **on the unselected q interval**, with the coprimality deletions for the extra modulus. This is uniform in both endpoints, and applies even when the product rectangle contains both orders. Both prime factors avoid primes through \(X^{.2}\); the linear upper sieve at that cutoff gives \(2/(1/2-\delta)\), tending to 4. Use \(\delta\) fixed small depending on the requested tolerance. This invocation does not assert any log rate on convergence of the main coefficient itself.

In a dyad \(N<r\le2N\) and one bin choose t the exponent of any eligible r in the dyad. Write \(Y=X/N\). Fixed grid intervals between \(Y/2\) and \(2Y\), of comparable lengths \(Y/L^J\), suffice (round their endpoints down to naturals). They obey (2) for large X. For any A, B fixed and \(\epsilon>0\), except for \(O(N/L^A)\) primes in this dyad, all intervals \(I_r\subset(X/r,2X/r]\) of length at least \(X/(rL^B)\) satisfy
\[
 \#\{q\in I_r:\ q,rq-2\ {\rm prime}\}
       \le (K(r)+\epsilon)\frac{\mathfrak S |I_r|}{L\log(X/r)}.           \tag{3}
\]
Here \(K(r)=K_i\) in the 160 bins and 4 elsewhere. Indeed choose \(J>B\) fixed positive. On a single grid cell take precisely those bad rows in (2) for which the same bound with \(\epsilon/2\) fails on this cell, use tolerance \(\epsilon/8\) in (2), and the usual PNT with arbitrary fixed log savings. Each such row spends \(\gg_\epsilon Y/L^{J+2}\) of the error \(X/L^D\) since \(\log(X/r)=\log Y+O(1)\). The union over \(O(L^J)\) cells costs \(O(NL^{2J+2-D})\). Choose D larger than \(2J+2+A\). Sum over the grid cells meeting the chosen interval: the two-end overhead is negligible, proving (3). This form needs the log-power recovery if large A or B are claimed.

For (1) there is an even simpler approach. Enlarge \(\mathcal J_r\) in each row to the union of all grid cells it meets. Added total length per row is \(O(YL^{B-J})=o(X/r)\). On each grid cell apply (2) to the subset consisting of precisely the r declaring this cell deleted. The same argument applies on the other bins using K=4. There are \(O(L^{J+1})\) cells over all dyads and bins, costing \(O(H L^{J+3-D})\). The literal D=4 proof works with **\(B<1\)** by \(B<J<1\); for all larger B invoke §2 with \(D>J+3\). The PNT gives the main term as in (3) after summation, with widths now those of the enlarged unions. Normalize by H and let the tolerance tend to zero. The worst removed mass is at most
\[
 \frac1{900}\lim_{X\to\infty}\sum_r \frac{K(r)}{r(1-\log_X r)}
 =\frac1{900}\left[
  4\left(\log\frac{.6955}{.3045}-\log\frac{.55\cdot.49}{.45\cdot.51}\right)
      +\sum_{i=0}^{159}K_i\log\frac{h_i(1-l_i)}{l_i(1-h_i)}
 \right]<\frac{3.207105388}{900}.
\]
The equality is partial summation over primes, with the thin strip \(r>\sqrt X\) negligible. There is no 2 for exchanging the two primes. On a square there is only \(O(\sqrt X)\) contribution in any event.

The bracket with generic K=4 instead would exceed 3.3038: at deletion rate \(1/900\) the generic proof runs out of its certified .0035822107273 margin for \(N_{.3045}/H\). The new bracket divided by 900 leaves \(>.00001876\) after subtracting it from that margin. This comparison concerns the **given receipts**, not optimality over all methods. The weighted band term alone is .54592713359389…; its sixth part .09098785559898… also explains the separate .091 split-input price of S/FinishAssembly.lean:677–695,739ff. We did not assume that one sixth of the actual shifted hits split.

## 4. Reproduction

Run **py -3 -B row94.py --source** in this directory. It checks Git object identities and selected line anchors of 14 files in the existing local bare clone (read-only, no fetching or executing outside code), validates the exponent sample, and bounds all logs by rational series with positive tail majorants. Omit the flag for arithmetic only. A finite example at \(X=10^6\) enumerates 55 short rows in the balanced band, 10,501 ordinary pairs there, 921 with \(rq-2\) prime, 3 in the first \(X/(200r)\) of each row combined. This last illustration uses a different fraction, 1/200 on just the band, and tests **only** the orientation and finite counts, not an effective threshold for (2) or (3).
