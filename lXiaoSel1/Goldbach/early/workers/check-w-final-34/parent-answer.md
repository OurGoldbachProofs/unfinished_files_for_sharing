**Verdict (≤150 words).** REJECT as written, but no fatal W-branch gap remains under the pinned finite-source premises. The cap conclusion is valid only for BASE-W-LAST histories; the submitted proof misidentifies the source’s “first cube” and never supplies the exact mode-support consumer. It also imposes \(\alpha=1+\delta\) instead of allowing the ledger value \(\alpha=1+3\kappa\), does not quantify \(qg+8T\), leaves \(\beta\)/dyadic budgets vague, and describes \(z\) imprecisely. The corrected proof below retains actual rank-three tests without assuming \(p_1p_2p_3^3\) admission, uses tagged upper endpoints, handles both \(q\)-signs and both \(u\)-lines, and budgets every endpoint and \(\beta\) factor. No selected-branch, density, PP, GRH, or Lean claim is made.

## Corrected proof

### 1. Frozen coarse cap and the \(W\)-entry

The two lines defining \(v(t)\) meet at
\[
\frac{1+t}{2}=\frac{57}{64}-\frac{3t}{2}
\iff t=\frac{25}{128}=\mu,
\]
with common value \(\Lambda=153/256\). Thus the prescribed coarse envelope has no interior switch.

Let \(B\) be the frozen third coarse box. Since every eligible branch infimum is at most \(\Lambda<\Theta\),
\[
\lambda_B=\min(\nu,\Gamma_B-2e)=\Gamma_B-2e,
\qquad \nu=\Theta-2e. \tag{1}
\]
Moreover,
\[
\operatorname{osc}_B A_1\le \frac{\chi}{2}<\frac e{20}.
\]
If \(\inf_BA_1\ge\lambda_B+e/2\), then \(\ell=\lambda_B+e/4\) is delegated to the selected-licence branch and is not claimed here.

Otherwise,
\[
\sup_BA_1
<\lambda_B+\frac e2+\frac e{20}
=\lambda_B+\frac{11e}{20}
=\Gamma_B-\frac{29e}{20}<\Gamma_B. \tag{2}
\]
By hypothesis the \(W\)-entry maximizes the branch infimum, so
\[
\Gamma_B=\inf_B\max(A_1,W_i).
\]
For every coarse coordinate in \(B\), the function inside the infimum is at least its infimum. Hence (2) implies pointwise
\[
W_i\ge\Gamma_B,
\]
and therefore
\[
\Gamma_B=\inf_BW_i. \tag{3}
\]
No constancy of \(W_i\) is used.

Let \(a\) be the active ordered coordinate in \(W_i=W(a)\): the source ordering gives \(a=t_3\), or \(a=t_2\) in the indicated alternative. Define precisely
\[
z:=\sup_B a,
\]
using the coarse upper endpoint. Since \(W(t)=\Lambda-3t/8\) is decreasing,
\[
\Gamma_B=W(z),\qquad t_3^+\le z+\tau. \tag{4}
\]
Set
\[
\ell=\lambda_B+e=\Gamma_B-e. \tag{5}
\]
Then
\[
\ell-\sup_BA_1>\frac{9e}{20},
\qquad W_i-\ell\ge e. \tag{6}
\]
Also \(z\le\rho_0-4e\), so
\[
\frac{67}{128}+\frac e2
\le W(\rho_0-4e)\le\Gamma_B\le\Lambda,
\]
and consequently
\[
\frac{67}{128}+\frac e2\le\ell\le\Lambda-e,
\qquad \ell\le W(z)-e. \tag{7}
\]

### 2. Exact BASE-W-LAST cap history

The finite cap list is frozen before the small-prime precision and fine grid. Its first three coarse labels fix \(B\) and \(\lambda_B\). The compiled convention is
\[
\text{small primes }<w,\qquad \text{rough primes }\ge w.
\]
Every rough rank-three node in this branch has \(p_3\ge w=N^\omega\), equality included, so the base ordinary support is activated at \(N^{\lambda_B}\). No equality-prime density payment is introduced.

The source’s “first cube” is the ordinary \(p_1^3\) test, not the rank-three test \(p_1p_2p_3^3\). Indeed, after choosing \(\tau<e/100\),
\[
t_1^+\le\rho_0-4e+\tau
\]
and
\[
\nu-3t_1^+
\ge \Theta-3\rho_0+10e-3\tau
=\frac{17}{4000}+10e-3\tau>0. \tag{8}
\]
Thus \(p_1^3<N^\nu\); the old rank-one \(\nu\)-rule is not replaced.

By contrast, \(p_1p_2p_3^3\) can fail. A retained rank-three node has passed its actual historical test; rejected nodes are not automatically admitted.

For later gates, the source rules are exhaustive:

- a rank-four upgrade preserves its rank-four node and changes later odd tests;
- a rank-five upgrade replaces the fifth test itself;
- a rank-six upgrade preserves its rank-six node and changes only tests \(7,9,\ldots\);
- an inactive or reverted gate restores the inherited rule.

In the stipulated BASE-W-LAST class no ordinary upgrade is active, and no new \(W\)-entry occurs at ranks \(4,5,6\). Therefore every relevant retained odd test at \(j\ge3\) uses the inherited frozen cap
\[
\lambda_j=\lambda_B. \tag{9}
\]
This is not asserted for a history with an active ordinary selector upgrade.

### 3. Tagged upper-endpoint full-square invariant

Choose \(\tau\) after \(J\) so that
\[
(J+2)\tau<e=\ell-\lambda_B,\qquad \tau<e/100. \tag{10}
\]
The fine endpoint may be rounded by at most \(\tau\). From (6),
\[
t_1^+<2\ell-1-\frac{9e}{10}+\tau. \tag{11}
\]
Also \(t_1^+<1/5\), and hence
\[
2t_1^+<A_1(t_1^+)<\ell,
\]
while
\[
t_1^++2t_2^+\le3t_1^+<A_1(t_1^+)<\ell. \tag{12}
\]
Thus the rank-one and rank-two square bounds hold directly:
\[
P_1^2<N^\ell,\qquad P_1P_2^2<N^\ell,
\qquad P_j:=N^{t_j^+}. \tag{13}
\]

For retained odd tests, the source uses the lower corner and \(\le\) for an even final rank, and the upper corner and \(<\) for an odd final rank. At an even slot \(j\), it also supplies
\[
S_{j-1}+2t_j\le S_{j-2}+3t_{j-1},
\]
whose right side is the preceding retained odd-cube test. The certified corner-to-upper-endpoint lift loses at most \((J+2)\tau\). Therefore, for every needed \(j\ge3\),
\[
S_{j-1}^++2t_j^+
\le\lambda_B+(J+2)\tau<\ell. \tag{14}
\]
Together with (13),
\[
\boxed{\left(\prod_{i<j}P_i\right)P_j^2\le N^\ell=D} \tag{15}
\]
for every needed tagged slot. Repeated endpoint values remain distinct tagged slots.

The possible failure of \(p_1p_2p_3^3\) does not invalidate (15): the retained corner passed its actual test, while (15) is a numerical upper-endpoint bound for its fine box. Rejection may remove tuples, but does not alter or enlarge that box bound.

### 4. Uniform two-sided \(q\)-seed

Put
\[
\delta=\frac e{100},\qquad
1-\delta\le q:=\log_xN\le1+\delta,
\]
and require only
\[
1\le\alpha\le1+\delta,\qquad \alpha\ge q,\qquad
0<\zeta\le\delta. \tag{16}
\]
Thus the common-ledger choice \(\alpha=1+3\kappa\) is allowed whenever
\[
q\le1+3\kappa\le1+\delta.
\]
No equality \(\alpha=1+\delta\) is used.

Let
\[
T=q\ell+2\zeta,\qquad v=2T-1.
\]
From (7),
\[
T\ge(1-\delta)\left(\frac{67}{128}+\frac e2\right)>\frac12,
\]
while
\[
T\le(1+\delta)(\Lambda-e)+2\delta
<\Lambda-e+3\delta
=\Lambda-\frac{97e}{100}<\Lambda-\frac{9e}{10}<\frac58. \tag{17}
\]
Hence \(v>0\).

Set
\[
\rho=\frac{9e}{10}-\tau>0.
\]
By (11),
\[
t_1^+<2\ell-1-\rho.
\]
Consequently
\[
\begin{aligned}
v-qt_1^+
&\ge2q\ell+4\zeta-1-q(2\ell-1-\rho)\\
&=(q-1)+q\rho+4\zeta\\
&\ge-\delta+(1-\delta)\rho+4\zeta>0.
\end{aligned} \tag{18}
\]
Thus
\[
P_1=x^{qt_1^+}\le x^v. \tag{19}
\]

Since \(t_2^+\le t_1^+\),
\[
\begin{aligned}
1-T-2\zeta-2qt_2^+
&\ge3-5\ell+2\rho
 +(q-1)(2-5\ell+2\rho)-4\zeta.
\end{aligned} \tag{20}
\]
Here
\[
3-5\ell+2\rho
\ge\frac3{256}+\frac{34e}{5}-2\tau>0,
\]
and \(\lvert2-5\ell+2\rho\rvert<3\). Thus the adverse perturbation in (20) is at most
\[
3\delta+4\zeta\le7\delta,
\]
so (20) is positive. Therefore
\[
P_2^2\le x^{1-T-2\zeta}. \tag{21}
\]

For the third seed, define
\[
E:=W(z)-T,\qquad \Delta:=qt_3^+-z.
\]
Using \(W(z)-\ell\ge e\), \(q-1\le\delta\), \(\ell<3/5\), and \(\zeta\le\delta\),
\[
E\ge e-\delta\ell-2\zeta>\frac{9e}{10}. \tag{22}
\]
From (4), \(z<1/5\), and both signs of \(q-1\),
\[
\Delta\le(q-1)z+q\tau
\le\frac{\delta}{5}+2\tau
\le\frac{11\delta}{5}. \tag{23}
\]
For
\[
u_1=\frac{2-(2+2g)T}{3-4g},\qquad
u_2=\frac{2-2T-\alpha g}{3},
\qquad u_0=\min(u_1,u_2),
\]
the exact identities are
\[
u_2-v-qt_3^+
=\frac{8E-g(\alpha-1)}3-\Delta, \tag{24}
\]
and
\[
u_1-v-qt_3^+
=\frac{525}{8704}+\frac{49z}{272}
+\frac{107}{34}E-\Delta. \tag{25}
\]
In (24), the worst value is \(\alpha-1\le\delta\), and the right side is positive by (22)–(23). The right side of (25) is also positive. Hence both \(u\)-lines hold uniformly:
\[
P_3=x^{qt_3^+}\le x^{u_0-v}. \tag{26}
\]
Equations (18), (20), and (23) explicitly cover both \(q<1\) and \(q>1\).

### 5. Legal capacities and deterministic endpoint packing

Write
\[
r=\log_xU,\qquad A=Ux^{-\zeta}.
\]
The assumptions
\[
x^{2\zeta}\le U\le x^{1/3+\zeta/2}
\]
give
\[
A\ge x^\zeta>1,\qquad A\le x^{1/3-\zeta/2}.
\]
Let
\[
C_0=\frac{D}{Ax^v},\qquad D=x^{T-2\zeta}.
\]
Then
\[
\log_xC_0=1-T-r-\zeta
\ge\frac23-T-\frac{3\zeta}{2}
>\frac1{24}-\frac{3\zeta}{2}.
\]
Choose \(\zeta<1/144\). Then \(C_0>1\). Thus
\[
A,\qquad x^v,\qquad C_0
\]
are legal initial capacities. Moreover,
\[
AC_0=\frac D{x^v}=x^{1-T-2\zeta}. \tag{27}
\]

Place tagged slot \(P_1\) in group \(2\), using (19). For \(P_2\):

- if \(P_2\le A\), place it in group \(1\);
- if \(P_2>A\), then by (21) and (27),
  \[
  AP_2<P_2^2\le AC_0,
  \]
  so \(P_2<C_0\), and place it in group \(3\).

For later slots use the fixed priority
\[
1,\ 2,\ 3.
\]
The partition depends only on \((U,x,N)\), the fixed endpoint box, and the tagged vector \((P_j)\), never on actual tuples, modes, masks, or discrepancy signs.

Let \(R_1,R_2,R_3\) be the current endpoint products before the next slot \(p=P_j\). Then
\[
R_1R_2R_3p^2\le D. \tag{28}
\]

Suppose all three groups refuse:
\[
R_1p>A,\qquad R_2p>x^v,\qquad R_3p>C_0. \tag{29}
\]
Set
\[
M=R_2p.
\]
The second refusal gives
\[
M>x^v. \tag{30}
\]
The first refusal and (28) give
\[
AMR_3<(R_1p)(R_2p)R_3\le D. \tag{31}
\]
Thus the old third-group contents remain legal under the decreased cap
\[
C'=\frac{D}{AM}<C_0,\qquad R_3<C'. \tag{32}
\]

The third refusal and (28) give
\[
R_1M(R_3p)\le D,\qquad R_3p>C_0,
\]
hence
\[
R_1M<Ax^v.
\]
Since \(R_1p>A\),
\[
M<\frac{Ax^v}{R_1}<px^v.
\]
Every later ordered slot satisfies \(p\le P_3\), so by (26),
\[
M<P_3x^v\le x^{u_0}. \tag{33}
\]
Therefore
\[
x^v<M<x^{u_0},\qquad AMR_3<D. \tag{34}
\]

Freeze group \(2\) at \(M\). For any later slot \(r\), (15) gives
\[
R_1MR_3r^2\le D.
\]
If group \(1\) refuses, then \(R_1r>A\), and hence
\[
AMR_3r<(R_1r)MR_3r\le D.
\]
Thus
\[
R_3r<C',
\]
so group \(3\) accepts. Every remaining slot is assigned.

If no refusal occurs, the final endpoint products satisfy
\[
B_1\le A,\qquad B_2\le x^v,\qquad
B_3\le\frac{D}{Ax^v}. \tag{35}
\]
No lower bound on \(B_2\) is used.

### 6. Pre-\(\beta\) monomials

In the no-refusal case, (35) gives
\[
\begin{aligned}
A^2B_2B_3^2
&\le\frac{D^2}{x^v}
=x^{1-4\zeta},\\
N^gAB_1B_2^5B_3^2
&\le N^gD^2x^{3v}
=x^{qg+8T-3-4\zeta},\\
A^{1+2g}B_1B_2^{5-2g}B_3^{2+2g}
&\le D^{2+2g}x^{(3-4g)v}\\
&=x^{(8-6g)T-(3-4g)-(4+4g)\zeta}.
\end{aligned} \tag{36}
\]

In the first-refusal case,
\[
B_1\le A,\qquad B_2=M,\qquad B_3\le\frac{D}{AM},
\]
and (30)–(34) give
\[
\begin{aligned}
A^2B_2B_3^2
&<\frac{D^2}{x^v}
=x^{1-4\zeta},\\
N^gAB_1B_2^5B_3^2
&\le N^gD^2M^3\\
&<x^{qg+2T-4\zeta+3u_2}\\
&=x^{2-(\alpha-q)g-4\zeta}
\le x^{2-4\zeta},\\
A^{1+2g}B_1B_2^{5-2g}B_3^{2+2g}
&\le D^{2+2g}M^{3-4g}\\
&<x^{(2+2g)T-(4+4g)\zeta+(3-4g)u_1}\\
&=x^{2-(4+4g)\zeta}.
\end{aligned} \tag{37}
\]

The quantitative \(qg+8T\) estimate is
\[
\begin{aligned}
qg+8T
&\le(1+\delta)g+8\left(\Lambda-\frac{9e}{10}\right)\\
&=5-\left(\frac{36}{5}-\frac{7}{3200}\right)e<5. 
\end{aligned} \tag{38}
\]
Also, since \(g=7/32\),
\[
(8-6g)\Lambda-(3-4g)
=\frac{107}{16}\frac{153}{256}-\frac{17}{8}
=2-\frac{525}{4096}. \tag{39}
\]

### 7. Dyadic constants, \(\beta\), and the four targets

Let \(\widehat B_i\) denote the physical group factors obtained from the exact dyadic slot endpoints. After \(J\) and all finite orders are fixed, let \(C_{\rm dy}\ge1\) bound every endpoint-normalization ratio. A group contains at most \(J\) slots, and the total group-weight in each displayed target is at most \(8\). Choose the final threshold so that
\[
8J\log_xC_{\rm dy}<\varepsilon_x<\frac{\sigma}{10},
\qquad \sigma=\frac{\zeta}{2000}. \tag{40}
\]
This pays only the exact interval-endpoint constants; no physical exponent error is absorbed.

Since \(U/A=x^\zeta\), replacing \(A\) by \(U\) in (36)–(37) gives the common normalized bounds
\[
U^2B_2B_3^2\le x^{1-2\zeta}, \tag{41}
\]
\[
N^gUB_1B_2^5B_3^2<x^{2-3\zeta}, \tag{42}
\]
and
\[
U^{1+2g}B_1B_2^{5-2g}B_3^{2+2g}
<x^{2-(3+2g)\zeta}. \tag{43}
\]
For the no-refusal third line, there is additionally the reserve \(525/4096\).

Choose the \(J\)-independent condition
\[
\ell_\beta<\frac{\zeta}{200},\qquad q<2, \tag{44}
\]
and let \(\beta\) multiply only group \(3\) by at most \(N^{\ell_\beta}\). Thus
\[
Q_1=\widehat B_1,\qquad Q_2=\widehat B_2,\qquad
Q_3\le N^{\ell_\beta}\widehat B_3.
\]
Groups \(1,2\) are unchanged by \(\beta\); a group is a unit only when its assigned slot set is empty.

Using (40)–(44),
\[
Q_1\le Ux^{-\zeta+\varepsilon_x}<Ux^{-\sigma},
\]
\[
U^2Q_2Q_3^2
\le x^{1-2\zeta+2q\ell_\beta+\varepsilon_x}
<x^{1-8\sigma},
\]
\[
N^gUQ_1Q_2^5Q_3^2
<x^{2-3\zeta+2q\ell_\beta+\varepsilon_x}
<x^{2-15\sigma},
\]
and
\[
\begin{aligned}
U^{1+2g}Q_1Q_2^{5-2g}Q_3^{2+2g}
&<x^{2-(3+2g)\zeta+(2+2g)q\ell_\beta+\varepsilon_x}\\
&<x^{2-15\sigma}.
\end{aligned}
\]
Indeed,
\[
2q\ell_\beta<\frac{\zeta}{50},
\qquad
(2+2g)q\ell_\beta
<\frac{39\zeta}{1600},
\]
whereas \(8\sigma=\zeta/250\), \(15\sigma=3\zeta/400\), and
\[
3+2g=\frac{55}{16}.
\]
This proves all four strict physical conclusions.

### 8. Exact mode-support consumer

At the last tagged slot \(j\), (15) and \(P_j\ge1\) imply
\[
\prod_{i\le j}P_i
=\left(\prod_{i<j}P_i\right)P_j
\le\left(\prod_{i<j}P_i\right)P_j^2
\le N^\ell. \tag{45}
\]
For a raw tuple in the fixed fine box, each physical slot is at most \(C_{\rm dy}P_i\). Therefore its rough product, including repeated slots and masks later rejected by historical tests, is at most
\[
C_{\rm dy}^{j}N^\ell.
\]
Equal-label permutations do not change this product bound. Fourier characters have modulus at most \(1\), slot and mask indicators are at most \(1\), and exact dyadic refinement only restricts support. Hence they add no endpoint factor.

Choose additionally
\[
J\log_NC_{\rm dy}<\varepsilon_N<\frac{\sigma}{10}. \tag{46}
\]
Multiplying by the explicit \(\beta\)-support gives, for every mode convolution,
\[
\left|\text{mode convolution}\right|
\le N^{\ell+\ell_\beta+\varepsilon_N}. \tag{47}
\]
This is the absolute support-envelope bound, not merely a bound for a coefficient after summing one masked contribution.

The fixed finite endpoint list contains all tagged dyadic interval endpoints. It does **not** include \(\beta\), mask, or Fourier-mode indicators: those are handled separately and have modulus at most \(1\). Any compiled interval-endpoint normalization is precisely the factor budgeted by \(C_{\rm dy}\).

Choose \(\ell_\beta<1/4000\). Since \(\zeta<1/144\),
\[
\frac{\sigma}{10}<\frac1{2\,880\,000}.
\]
Thus
\[
\ell+\ell_\beta+\varepsilon_N
<\frac{153}{256}+\frac1{4000}+\frac1{2\,880\,000}
<0.599<0.5995. \tag{48}
\]
This mode argument would apply to the selected branch only after all of its full-square invariants are proved; no such claim is made here.

### 9. Compatible parameter order

1. Freeze \(e,\chi\), the outer cutoff, the coarse boxes, and the finite cap list.
2. Set \(\delta=e/100\), choose
   \[
   0<\zeta<\min(\delta,1/144),\qquad \sigma=\zeta/2000.
   \]
3. Fix the allowed \(\nu_0>0\), choose \(\eta\) sufficiently small, and set
   \[
   \ell_\beta=\nu_0\eta<\min(\zeta/200,1/4000),
   \qquad \omega=\nu_0\eta^2.
   \]
4. Choose
   \[
   J>\Theta/\omega+2,
   \]
   then choose
   \[
   \tau<\min\left(\delta,\frac{e}{2(J+2)}\right).
   \]
5. Fix all finite moment, divisor, logarithmic, Fourier, and dyadic orders, thereby fixing \(C_{\rm dy}\).
6. Finally shrink the common-ledger parameter \(\kappa\) so that
   \[
   3\kappa\le\delta,\qquad
   \kappa\le\min\left(\kappa_*,\frac{\sigma}{200},
          \frac1{2K_{\rm mom}}\right),
   \]
   and take \(\alpha=1+3\kappa\), with the common complete-\(x\) ledger enforcing
   \[
   1-\delta\le q\le\alpha\le1+\delta.
   \]
   Choose
   \[
   \kappa_0<
   \min\left(\omega,\frac{\kappa}{4(1+\kappa)}\right),
   \qquad
   \frac{.599}{1-\kappa_0}<\frac{1199}{2000}.
   \]
7. At the final even-\(N\) threshold, enforce (40), (46), and the complete-\(x\) bounds. The physical \(\rho\), density cap, and history remain unchanged.

## Self-audit

- The cap claim is restricted to BASE-W-LAST histories and uses the source’s upgrade/reversion rules; it is not generalized to arbitrary histories.
- The source’s first cube is correctly identified as \(p_1^3\). No automatic admission of \(p_1p_2p_3^3\) is assumed.
- The old rank-one \(\nu\)-rule is preserved, while ranks one and two are proved directly.
- The pointwise implication \(W_i\ge\Gamma_B\) is valid; no constancy of \(W_i\) is assumed. The endpoint \(z\) is explicitly the coarse supremum of the active coordinate.
- All packing values are tagged normalized upper endpoints. Assignments are deterministic and precede tuples, masks, modes, and discrepancy signs.
- Both signs of \(q-1\), both \(u\)-lines, \(C_0\ge1\), old-group preservation at first refusal, and the no-lower-bound no-failure case are explicit.
- The ledger value \(\alpha=1+3\kappa\) is allowed; only \(1\le\alpha\le1+\delta\) and \(\alpha\ge q\) are used.
- The constants \(525/8704\), \(525/4096\), all three pre-\(\beta\) monomials, and all four post-\(\beta\) targets are checked.
- Dyadic endpoint factors and \(\beta\) are budgeted separately; no physical error is hidden in them.
- The exact mode-support consumer includes repetitions, rejected masks, equal-label permutations, Fourier characters, and dyadic refinements.
- No selected-branch proof, HB globalization, new density theorem, global PP, GRH, numerical Goldbach result, quadrature replay, or Lean claim is asserted.
