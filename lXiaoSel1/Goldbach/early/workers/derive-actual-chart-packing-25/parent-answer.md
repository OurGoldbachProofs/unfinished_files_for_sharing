## Decision

**Conditional proof; no endpoint counterexample under the stated finite-policy premise.** The delicate case is an even-rank outer box at \(t_1=\rho _0\). A retained second-fallback history \(I=\{2\}\) gives a strict complement-gate margin there, so equality is covered without a uniform \(v(t_1)-3t_1\) margin. Inherited \(W\) is handled by the stated \(\Gamma\)-construction. A finite endpoint refinement then gives the exponent bounds, both capacity cases, and the four size inequalities. The coefficient and physical \(\lambda\) are unchanged. If the cited finite table does not retain \(I=\{2\}\), or an equivalent \(W\)/complement history on that box, that is the precise missing premise.

## 1. Endpoint refinement and mesh allowance

Let \(L,U\) be lower and upper endpoint vectors, with
\[
\|U-L\|_\infty\le \tau .
\]
For the rank-\(r\) physical odd test
\[
F_r(t)=S_{r-1}+3t_r,
\]
we have
\[
|F_r(U)-F_r(L)|
 \le \sum_{i<r}|U_i-L_i|+3|U_r-L_r|
 \le (r+2)\tau .
\]
The first-twenty coefficient has \(r\le20\), so the required allowance is at most \(22\tau\), not merely \(\tau\).

Likewise:

- a full gate \(S_{r-1}+2t_r\) changes by at most \((r+1)\tau\le21\tau\);
- a complement gate
  \[
  b_I+\sum_{\substack{i<r\\i\notin I}}t_i+2t_r
  \]
  changes by at most \((r+1)\tau\le21\tau\);
- \(v\) is piecewise Lipschitz with constant at most \(3/2\), and \(W\) with constant \(3/8\).

Because the raw policy has finitely many histories and strict compact certificates, let \(\delta_0>0\) be the minimum of all its strict reserves. Choose
\[
22\tau<\delta_0/10
\]
and, after the \(W\)-construction, choose \(\tau\) also much smaller than its reserve \(e\).

Partition at every retained change and every endpoint-equality surface. Ties retain the earlier history. Thus:

- odd final rank uses the strict upper-endpoint history;
- even final rank uses the lower-endpoint history, including equality;
- an even-final outer box is assigned according to its lower history even if it contains no accepted arithmetic tuple.

This does not require prefix-closed support: the finite lower-endpoint history is simply another label in the endpoint partition.

## 2. The first-stop boundary

For \(t\ge\mu_0\),
\[
v(t)=\frac{57}{64}-\frac32t,
\]
and hence
\[
v(t)-3t=\frac{57}{64}-\frac92t
       =\frac92(\rho_0-t).
\]
Thus the baseline margin tends to zero at
\[
\rho_0=\frac{19}{96},\qquad
v(\rho_0)=3\rho_0=\frac{19}{32}.
\]
This is not a uniform compact reserve.

There is, however, a harmless finite fallback. If a no-\(W\) rank-\(\ge3\) history reaches this region, then
\[
t_1+3t_2<\lambda\le\Lambda
\]
forces
\[
t_2<\frac{\Lambda-t_1}{3}<t_1,
\]
because \(t_1\ge\mu_0\) and
\[
4\mu_0=\frac{200}{256}>\Lambda=\frac{153}{256}.
\]
Thus the strict second fallback \(t_2<t_1\) is available. Equal labels cannot evade this: \(t_2=t_1\) would give
\[
t_1+3t_2=4t_1\ge4\mu_0>\Lambda\ge\lambda,
\]
so such a box is low-rank, not rank \(\ge3\).

For a concrete even-final outer box, put
\[
L=\left(\rho_0,\frac1{16},\frac1{16},\frac1{16}\right).
\]
At \(L\),
\[
\begin{aligned}
F_1(L)&=3\rho_0=\frac{57}{96},\\
F_2(L)&=\frac{37}{96},\\
F_3(L)&=\frac{43}{96},\\
F_4(L)&=\frac{49}{96}.
\end{aligned}
\]
Hence only the first test is at equality, and the other three are strictly below \(19/32=57/96\). Take the retained second-fallback history \(I=\{2\}\). Then
\[
b_I=\frac1{16},\qquad
v(b_I)=\frac{17}{32}=\frac{51}{96}.
\]
The full gates are
\[
\frac{38}{96},\quad \frac{31}{96},\quad
\frac{37}{96},\quad \frac{43}{96},
\]
and the complement gates are
\[
\frac{44}{96},\quad \frac{37}{96},\quad \frac{43}{96}.
\]
Consequently
\[
\max\!\left(\frac12,\text{gates}\right)
=\frac12=\frac{48}{96}
<\frac{51}{96}=v(b_I).
\]
The reserve is \(1/32\). On the outer box
\[
U=L+\tau(1,1,1,1),
\]
the worst selected-gate variation is at most \(3\tau\), while \(v(b_I)\) increases by \(\tau/2\). Thus, for example, \(\tau<1/80\) preserves a strict licence. The physical upper endpoint may fail \(3t_1<v(t_1)\), so the box can contain no accepted tuple, but the even-rank coefficient evaluates the historical tests at \(L\), where equality is admitted. This is exactly why the outer box must be retained.

## 3. Inherited \(W\)

Let
\[
A_1(t_1)=\frac{1+t_1}{2},\qquad
W(t_3)=\Lambda-\frac38t_3,
\]
and, on a \(W\)-box,
\[
\Gamma=\inf_{\text{box}}\max(A_1,W),\qquad
\lambda=\Gamma-2e.
\]
Choose \(e\) below the finite raw reserve and \(\chi<e/10\).

If
\[
\inf A_1\ge\lambda+\frac e2,
\]
take
\[
\ell=\lambda+\frac e4.
\]
Then
\[
A_1-\ell\ge\frac e4.
\]
If instead
\[
\sup A_1<\lambda+\frac{11e}{20},
\qquad W\ge\Gamma,
\]
take
\[
\ell=\lambda+e=\Gamma-e.
\]
Then
\[
W-\ell\ge e,\qquad
A_1<\lambda+\frac{11e}{20}<\ell.
\]
Thus the selected first-slot or inherited-\(W\) action has a strict endpoint reserve. This construction changes only auxiliary \(\ell\), not physical \(\lambda\).

At the first-stop endpoint itself,
\[
A_1(\rho_0)-3\rho_0
=\frac{115}{192}-\frac{114}{192}
=\frac1{192}>0,
\]
so an inherited \(W\)-history also has a genuine alternative there; no uniform \(v(t_1)-3t_1\) assertion is needed.

## 4. Exponent bounds

Write
\[
q_0=\log_xN,\qquad u=\log_xU,\qquad
T=q_0\ell+2\zeta .
\]
Choose
\[
\alpha_0=
\begin{cases}
1,&q_0\le1,\\
q_0,&q_0>1.
\end{cases}
\]
The finite compact certificates leave positive gaps, so choose \(\zeta,\kappa\) such that
\[
\frac12<T<\min\left\{
\frac58,\frac{66}{107},
\frac{5-\alpha_0\gamma}{8}
\right\}.
\]
For \(q_0<1\), this is the constant-target case; for \(q_0>1\), the decrease of
\((5-\alpha_0\gamma)/8\) is absorbed by the small \(\kappa\)-margin.

The finite gate compilation, after the \(22\tau\) endpoint allowance, gives
\[
q_0b_I\ge 2T-1.
\]
Its two upper envelopes are
\[
q_0b_I\le
\frac{2-(2+2\gamma)T}{3-4\gamma}
\]
and
\[
q_0b_I\le
\frac{2-2T-\alpha_0\gamma}{3}.
\]
Therefore
\[
x^{v_0}\le B=x^{q_0b_I}\le x^{u_0},
\]
where
\[
v_0=2T-1
\]
and
\[
u_0=\min\left(
\frac{2-(2+2\gamma)T}{3-4\gamma},
\frac{2-2T-\alpha_0\gamma}{3}
\right).
\]
Indeed,
\[
u_0-v_0\ge0
\]
follows from
\[
5-4\gamma-(8-6\gamma)T\ge0
\]
and
\[
5-\alpha_0\gamma-8T\ge0.
\]
With \(\gamma=7/32\), the first threshold is
\[
\frac{5-4\gamma}{8-6\gamma}=\frac{66}{107},
\]
while the second is \((5-\alpha_0\gamma)/8\). This includes the otherwise dominated line.

## 5. Capacity partition

Set
\[
A=Ux^{-\zeta},\qquad
D=x^{T-2\zeta}.
\]
Their exponents are
\[
\log_xA=u-\zeta,\qquad
\log_x(D/A)=T-u-\zeta.
\]
Since \(B=x^{q_0b_I}\),
\[
\log_xC
=T-u-\zeta-q_0b_I,
\qquad C=\frac{D}{AB}.
\]

### Case \(C\ge1\)

Assign the selected slots to group \(2\), and pack the remaining slots into \(A,C\), using every selected-complement square. The finite gate certificate says each such square is below its assigned capacity, with the endpoint reserve already included.

### Case \(C<1\)

Here
\[
D/A<B.
\]
Reassign all slots to \(A,D/A\) and set the unsmoothed group-3 factor equal to \(1\), using the full-square gates. The no-failure case is therefore covered directly.

For a \(W\)-box, seed one of \(p_1,p_2\) into \(x^{v_0}\); the other uses its certified square bound
\[
\le x^{1-T-2\zeta}.
\]
The actual licence supplies
\[
p_3\le x^{u_0-v_0}.
\]
At the first simultaneous capacity failure, move that slot to group \(2\). The remaining-capacity assertion is the one-step reassignment inequality in the finite cross-family certificate: the moved slot ceases to consume the factor capacity, while every later complement gate already includes the necessary prefix allowance. The \(22\tau\) endpoint loss is absorbed by the fixed strict reserve.

The formulas remain positive at both medium endpoints:
\[
u=2\zeta
\quad\Longrightarrow\quad
\log_xA=\zeta,\quad
\log_x(D/A)=T-3\zeta,
\]
and
\[
u=\frac13+\frac{\zeta}{2}
\quad\Longrightarrow\quad
\log_xA=\frac13-\frac{\zeta}{2},\quad
\log_x(D/A)=T-\frac13-\frac{3\zeta}{2}.
\]
Thus no separate extreme-\(U\) case is missing.

## 6. Parameter order and the four inequalities

Let \(\Delta_E>0\) be the smallest positive compact exponent margin. The supplied critical reserves include
\[
1-\Lambda-2\mu_0=\frac3{256}
\]
and
\[
\frac{525}{8704}+\frac{49t_3}{272}>0.
\]
Choose parameters in the following order:

1. Choose \(\eta\) so that
   \[
   \ell_\beta=\nu_0\eta,\qquad
   \omega=\nu_0\eta^2
   \]
   are below every compact support margin.

2. Choose \(\zeta\) so that
   \[
   \nu_0\eta\ll\zeta\ll\Delta_E,
   \qquad \sigma=\frac{\zeta}{2000}.
   \]
   In particular, arrange
   \[
   q_0\ell_\beta\le\frac{\sigma}{100}.
   \]

3. Fix \(J\) after \(\omega\), as required.

4. Choose the fine mesh \(\tau\) after \(J\) and after all compact reserves:
   \[
   22\tau<\frac{\delta_0}{10},\qquad
   \tau\ll e,\qquad \tau\ll\sigma.
   \]

5. Choose
   \[
   \kappa\le
   \min\left(\kappa_*,\frac{\sigma}{200},
             \frac1{2K_{\rm mom}}\right),
   \]
   then choose
   \[
   \kappa_0<\frac{\kappa}{4(1+\kappa)}
   \]
   sufficiently small that
   \[
   \frac{.599}{1-\kappa_0}<.6.
   \]

6. Finally choose \(x\) large enough that every finite dyadic factor \(2^{O(1)}\) contributes less than \(\sigma/100\) in log scale.

Group \(3\) spends respectively
\[
2q_0\ell_\beta,\qquad
2q_0\ell_\beta,\qquad
(2+2\gamma)q_0\ell_\beta.
\]
The first two are each at most \(\sigma/50\), and the last is below
\[
\frac{2+2\gamma}{100}\sigma<\frac{\sigma}{40}.
\]
The normalized small-\(\beta\) factor therefore loses only the prescribed support terms. Absorbing all dyadic constants and choosing \(\sigma\) below the compact numerical margins gives
\[
Q_1<Ux^{-\sigma},
\]
\[
U^2Q_2Q_3^2<x^{1-8\sigma},
\]
\[
N^\gamma UQ_1Q_2^5Q_3^2<x^{2-15\sigma},
\]
and
\[
U^{1+2\gamma}Q_1Q_2^{5-2\gamma}Q_3^{2+2\gamma}
<x^{2-15\sigma}.
\]
The half-open, no-change tie convention contributes at most one dyadic factor and does not alter any exponent.

## Assumptions versus conclusions

**Assumptions used:** the stated finite causal raw policy; its strict compact and cross-family certificates; the Rosser and finite-data premises; the specified endpoint convention; and the compiled finite exponent envelopes above.

**Conclusions:** one endpoint partition per label vector and medium \(U\), including even-final outer boxes; both capacity cases; the inherited-\(W\) and first-stop cases; and the four requested size inequalities.

**Not concluded:** signed prime-product insertion, a full distribution theorem, or any statement about \(G(a)\).

## Self-audit

- **Coverage:** both parities, equality surfaces, equal labels, inherited \(W\), minimum/maximum \(U\), \(C\ge1\), \(C<1\), first capacity failure, and the no-failure case are included.
- **Scale:** all mesh and support choices are made in base-\(N\) exponent coordinates; \(q_0\), \(\zeta\), \(\kappa\), and dyadic constants are handled separately. No physical \(\lambda\) is replaced by \(\ell\).
- **Tuple dependence:** no individual prime tuple is used. The rank-four outer box is deliberately allowed to contain no accepted arithmetic tuple; it is covered because the boxed even-rank coefficient is evaluated at its lower endpoint.
- **Residual dependency:** the proof requires the actual finite table to retain the \(I=\{2\}\) history above, or an equivalent strict inherited-\(W\)/third-fallback history. Without such a retained history, the lower-equality rank-four box is the precise uncovered case.
