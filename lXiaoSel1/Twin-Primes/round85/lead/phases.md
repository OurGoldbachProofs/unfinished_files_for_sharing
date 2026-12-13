# R85a · Same signed list, norm-one phase transfer and its precision barrier

**Status.** This is a finite representation and a test of two published-statement interfaces (preprints / source inspection only). The reduction in coefficient costs is **not** a decrease in the signed error. The separate same-sample numerical bounds use sieve pricing, not multiplicative-phase cancellation. See [R84a](../../round84/lead/threshold.md) and [R84c](../../round84/lead/joint.md) for notation and prior ledger.

## 1. No adjoining samples and no repeated-factor ambiguity

Fix \(L=\log X,\ H=\mathfrak S_2 X/L^2,\ \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2})\).
For either \(h=2,-2\),
\([A,B]_h=H^{-1}\sum_{X<n\le2X}A(n)B(n+h)\), **without conjugation**.
Put \(Y=1_{P^->X^{.161}}, P=1_{\mathbb P}, B=[P,P]_2\).
Split the allowed prime exponents \(\log_X p\) into
\[
 A=(.161,.170],\quad J=(.170,.206],\quad M=(.206,.46],\quad D=(.46,\infty).
\]
Use i,b,j,k for the respective numbers of factors **with multiplicity**, \(s=i+j\), \(\lambda=(-1)^\Omega\). On \(X<n\le2X\) the [R83](../../round83/lead/conductors.md) signed list is
\[
 f'=-P+\tfrac12(F_A+F_M)+F_D,
 \qquad F_I=1_{n=pr,\ p<r,\ \log_Xp\in I,\ p,r\ {\rm prime}} .
\]
In particular \(f'(p^2)=0\).

For \(d=8\) or \(12\), write \(z_d=e^{2\pi i/d}\), \(c_{d,l}=(1+\cos(2\pi l/d))/d\).
These weights are nonnegative, sum to one and vanish only at \(l=d/2\). Orthogonality gives
\[
 \sum_{l=0}^{d-1}c_{d,l} z_d^{lu} =
 \begin{cases}1&u=0,\\ 1/2&u=1,\\ 0&2\le u\le d-2\end{cases}
 \quad(0\le u\le d-2).
\]
For large X the following identity is **pointwise exact**, using ordinary coprime multiplicativity:
\[
 f'=\sum_l c_{8,l}g_l,\qquad
 g_l=Y\mu^2\,1_{b=0}\lambda z_8^{ls}.                         \tag{1}
\]
Indeed \(7(.161)>1\), hence \(\Omega\le6\) on Y. Two members of A or M cannot make n since \(2(.46)<1\). With at least three factors, at most one can be in D since \(.161+2(.46)>1\), so \(s\ge2\) if b=0. On prime and two-prime inputs this gives exactly \(-1,1/2,1\) as prescribed. If \(\mu^2\) is deleted, each summand is completely multiplicative and **the only change to the sum** is +1 at \(n=p^2\) in the dyad. Its unnormalized size is \(O(\sqrt X)=o(H)\); it is not an exact identity with that deletion.

No absolute coefficient total below 1 works even in the unrestricted class of one-bounded functions, by evaluation at a prime. Seven atoms are minimal in the narrower family of positive probability mixtures of \(z^s,\ |z|=1\) with this common mask and all the indicated **complex** moment constraints. The Toeplitz moment matrix indexed by 0 through 6 has diagonal 1 and first off-diagonals \(1/2\); its leading n-minors are \((n+1)/2^n\) by the continuant recursion, and each atom contributes rank one. All s occur even on squarefree integers of the dyad: for s=0 take primes, for 1 or 2 take s factors at exponent .22 and one complementary factor, for 3 and 4 take equal limiting exponents \(1/s\), for 5 take twice .166 and thrice \((1-.332)/3\), for 6 take \(1/6\). Use distinct primes in narrow intervals of constant multiplicative widths to hit the dyad, by PNT. Since conjugate terms pair, four real projections suffice. No unrestricted lower bound on the number of real measurements is asserted.

### Removing the remaining masks from the phases

For a version with globally unit modulus inside the explicit rough gate put
\[
 u=s+2b+2\#\{p>X^{.46}:p^2\mid n\},\qquad
 \widetilde g_l=\lambda z_{12}^{lu}.
\]
Then \(f'=Y\sum_l c_{12,l}\widetilde g_l\) exactly. Indeed b is at most five; if b=5, no other factor fits since \(5(.170)+.161>1\); if \(b\le4\), \(s+2b\le6+b\le10\). Any high square on the rough dyad is n itself, so u then equals 2. Thus the range is \(0\le u\le10\), and the new summands are multiplicative of modulus one. Dropping just the high-square correction gives complete multiplicativity, again up to the same square error **after recombination**. The true other axis is also exact:
\[
 P(m)=Y(m)\,\frac16\sum_{t=0}^5 z_6^{t(\Omega(m)-1)}
                  \qquad (m=n+h,\ X<n\le 2X).                  \tag{2}
\]
Indeed the rough m have \(1\le\Omega\le6\) even including the two ends. The double coefficient norm in the \(11\times6\) expansion remains one; \(7\times6\) suffices with (1).

In [R83](../../round83/lead/null.md)'s separate null test, the identity \(Y_{.265}\Im(i^\Omega)(9/16)+Y_{.265}(1-\lambda)(7/32)=P-G_{.265}/8\) has total norm one too. The same algebra with **both cutoffs** changed to .206 gives \(P-G_{.206}/8\), since the coefficient at order 4 vanishes. That is not the original null test, and its conductor estimates are not transferred here.

## 2. Actual substitutions in the original theorems

**A. Binary input.** I reread the pinned source of OurGoldbachProofs/anon-manuscript at 66d7489e5d813a3902999a437c9fa6b7950aa173, [AllScalesEPSElliott.unconditional_superpolynomial_rough_binary_elliott, lines 80–91](https://github.com/OurGoldbachProofs/anon-manuscript/blob/66d7489e5d813a3902999a437c9fa6b7950aa173/00-all-scales-eps-elliott/lean/AllScalesEPSElliott/UnconditionalMain.lean#L80-L91), and the implementation in [Stage2Elliott/RoughNumberElliott, lines 24–38, 146–168](https://github.com/OurGoldbachProofs/anon-manuscript/blob/66d7489e5d813a3902999a437c9fa6b7950aa173/00-all-scales-eps-elliott/lean/AllScalesEPSElliott/Stage2Elliott/RoughNumberElliott.lean#L146-L168). This is not a Lean replay. It allows the two unit phases \(\widetilde g_l,z_6^{t\Omega}\), \(z=X^{.161}\) on both arguments, shift 2, progression modulus 1. Take the same functions and same z in both prefixes \(T=2X,X\), not a rescaled cutoff on the second. For the reverse orientation interchange arguments, taking prefixes \(2X-2,X-2\). The first input after rough restriction vanishes at primes through z, hence its squared pretentious distance \(M^*\ge\sum_{p\le z}1/p\) eventually allows the fixed shift.

The actual bound has a \((\log z)^2\) on **both sides**. After cancellation its size is
\[
 CT\{\exp(-\beta M^*/40)+(\log T)^{-\beta/A}\},\qquad
          A\ge1000,\quad\beta=\lambda_0/2,\quad\lambda_0\le1/100
\]
for the proof's rate, by [MainTheorem, lines 14–20,55,68,88–97](https://github.com/OurGoldbachProofs/anon-manuscript/blob/66d7489e5d813a3902999a437c9fa6b7950aa173/00-all-scales-eps-elliott/lean/AllScalesEPSElliott/Stage2Elliott/MainTheorem.lean#L14-L97). The second term alone **in this upper bound**, divided by H, grows at least as a constant times \(L^{2-1/200000}\). This is not a lower bound on the actual discrepancy. Nor does differencing near endpoints give an error proportional to the new length. The alternate Liouville/Möbius theorem at lines 105–118 has genuine normalized saving, but its proof uses \(c_z\le1/256\) at RoughNumberElliott:188–191, so \(z\le\exp((\log T)^{c_z})\) fails, and our varying first phase is not a prescribed Liouville or Möbius function.

**B. Direct prime axis.** [Hughes v1, Theorem 3, Proposition 4](https://arxiv.org/html/2612.15815v1#S1) allows every \(g_l\) in (1) as a multiplicative map into the unit disk; X-dependent masks are legal. With \(\mathfrak a=1,\nu=-h\) and \(p=n+h\) genuinely prime, subtract prefixes \(T=2X+h,X+h\) with the same \(w=L^C,\ C>B_0+1\). The left side after mixing is \(\sum_{X<n\le2X} f'(n)P(n+h)\log(n+h)\). The comparator is \(\sum f'(n)\Lambda_w(n+h)\) with \(\Lambda_w=\prod_{p\le w}(1-1/p)^{-1}1_{p\nmid n+h}\) interpreted prime by prime. By the ordinary small-modulus evaluation of [R82b](../../round82/lead/signed-arcs.md), or the following directly, the comparator is \((m_{f'}+o(1))HL\):
sieve the odd primes to w by fixed-at-X Bonferroni orders \(2\lceil \log L\rceil\) and the next odd order. All moduli are \(\exp(O_C((\log L)^2))=X^{o(1)}\). Each is charged once per band after fixing the smaller prime r in a true semiprime (and once for the prime term); use BV with maximum endpoint at scale \(O(X/r)\gg\sqrt X\) and sum \(1/r=O(1)\) over the bands. The residue is reduced, every true input factor exceeds w, and the omitted Euler tail is negligible by \(\sum_{p\le w}1/(p-1)=O_C(\log\log L)\) and the factorial. The model normalization \(O_C(\log L)\) is absorbed. Local factors give 2 at p=2 and \(1-1/(p-1)^2\) at odd primes. Here \(m_{f'}=-1+\tfrac12\log((839/161)(54/46)(17/83)(397/103))\).

A log on each genuine prime costs \(L+O(1)\), with \(O(H)\) absolute support count by the R84c upper estimates. Thus the target is the **centered** discrepancy divided by \(HL=\mathfrak S_2X/L\). Even with coefficient norm one the theorem only gives \(O_\eta(L^{1/2+\eta})\) after division, not a small constant. On subintervals of length \(\Delta X\) inside this same dyad, subtraction again uses prefix errors at scale X, not \(\Delta X\); dividing by \(\Delta HL\) worsens this by \(1/\Delta\). Hughes §2 and Theorem 36 give no hidden log-power upgrade here: the marked prime bands have upper endpoint \(\exp((\log T)^\vartheta)\), \(\vartheta<1/2\), eventually below every allowed prime of n. Even a single compulsory such band misses the entire support, including after factoring out a true label and examining the remaining rough factors. Proposition 4 warns against arbitrary uniform \(o(X/L)\); it does not decide our seven fixed tests.

## 3. An uncentered shortcut is actually impossible on these inputs

Let \(A_l=[g_l,Y]_h\) for all eight modes. Inverting the s=1 coefficient and subtracting the absent s=7 coefficient gives
\[
  [F_A+F_M,Y]_h
   =\tfrac18\sum_{l\ne4}(z_8^{-l}-z_8^{-7l})A_l .
\]
All terms at s=1 are positive semiprimes. The left side has lower limit
at least \(.8767367\log((147/53)(46/54))>.753\)
by [R27 §1](../../round27/correlation/axis-lower.md) restricted to \((.265,.46]\), using \(Y\ge Y_{.265}\). The coefficient sum in absolute value is \((1+\sqrt2)/2\). Consequently \(\liminf_X\max_{l\ne4}|A_l|>.623\). These are exactly the t=0 modes in (1)–(2). For the globally unit version use u=1 minus the absent u=11, giving factor \((2+\sqrt3)/3\) and lower bound \(>.605\) on its maximum. One cannot require all uncentered correlations on **either** list to be \(o(H)\) in raw units. This is not an obstruction to an estimate on the centered weighted combination.

## 4. Optional one-sided compression (not an estimate)

On the same gate \(Y\mu^2 1_{b=0}\) take a single disk-valued multiplicative function
\[
 g=Y\mu^2 1_{b=0}\lambda((-3+7i)/8)^{i_A}((-1+9i)/16)^{j_M},
\]
where \(i_A,j_M\) are the A and M counts and i inside the constants is imaginary. Then \(f'\le \Re((1-i)g)\). There is equality on prime and semiprime inputs. To check the rest enumerate \(3\le i_A+j_M+k\le6\),
\(161i_A+206j_M+460k\le1000<170i_A+460j_M+2000k\).
The least resulting excess on these fifteen squarefree shapes is \(281/32768>0\); the attached [integer and rational check](phases.py) lists all of them. The asymptotic exponent condition on the left is safe since any strict violation costs at least .001. Hence a *raw*, unproved bound \(\liminf\Re((1-i)[g,P]_h)\le.50175\) would imply \(\limsup B>.000009\), by [R84c §4](../../round84/lead/joint.md) and \(m_{f'}>-.212635489863\). This changes the test and has coefficient modulus \(\sqrt2\); it is not a new upper bound on the original residual.

Run *py -3 -B round85/lead/phases.py* for the finite checks. No claims of novelty or formal verification.
