## Decision

**ACCEPT**, conditional only on Review24’s finite certificates. The coarse split gives either the delegated singleton licence or a fixed \(W\)-licence with reserves \(9e/20\) and \(e\). Corner lifting yields the full pre-greedy square invariant. The seed is uniform for \(q_0<1\) and \(q_0>1\), with both \(u_1,u_2\) checked. A first triple refusal gives exactly \(B>x^{v_0}\), \(ABP_3'<D\), and \(B<x^{u_0}\); thereafter only groups 1 and 3 are tested. The no-failure capacities give all four moments. No numerical, signed-PP, or new density claim is made.

## Proof

Write \(q=q_0\), \(v=v_0\), and let \(\mathcal B\) be a coarse box.

### 1. Coarse licence dichotomy

Because every eligible branch infimum is at most \(\Lambda<\Theta\),
\[
\lambda=\min(\Theta-2e,\Gamma_{\mathcal B}-2e)
       =\Gamma_{\mathcal B}-2e.
\]
Moreover,
\[
\operatorname{osc}_{\mathcal B}A_1
 \le \frac{\chi}{2}<\frac e{20}.
\]

If
\[
\inf_{\mathcal B}A_1\ge \lambda+\frac e2,
\]
put \(\ell=\lambda+e/4\). The \(A_1\)-singleton is separated from \(\ell\) by \(e/4\), so this is precisely the independent selected-licence case.

Otherwise
\[
\inf_{\mathcal B}A_1
 <\lambda+\frac e2
 =\Gamma_{\mathcal B}-\frac{3e}{2}.
\]
Choose a point where this strict inequality holds. Since the \(W\)-entry is assumed to maximize \(\Gamma_{\mathcal B}\),
\[
\Gamma_{\mathcal B}
 =\inf_{\mathcal B}\max(A_1,W_i).
\]
At that point the \(A_1\)-term is below \(\Gamma_{\mathcal B}\), hence the fixed coarse entry \(W_i\) is at least \(\Gamma_{\mathcal B}\). Therefore
\[
\sup_{\mathcal B}A_1
 <\Gamma_{\mathcal B}-\frac{3e}{2}+\frac e{20}
 =\lambda+\frac{11e}{20}.
\]
Set
\[
\ell=\lambda+e=\Gamma_{\mathcal B}-e.
\]
Then, throughout every fine refinement,
\[
\ell-\sup_{\mathcal B}A_1>\frac{9e}{20},
\qquad
W_i-\ell\ge e.
\]
Thus \(\ell\) is fixed once and for all. Equality and inherited labels remain with their licensed histories; no assertion \(A_1<\lambda\) is used.

For completeness, the two inner-envelope lines meet at
\[
\frac{1+t}{2}=\frac{57}{64}-\frac{3t}{2}
\iff t=\frac{25}{128}=\mu,
\]
with common value
\[
\frac{1+\mu}{2}=\frac{153}{256}=\Lambda.
\]
Hence a full-envelope box below \(\mu-4e\) stays on the first line, while other boxes use the stated branch infimum; there is no interior switching.

Let \(z=t_3\), or \(z=t_2\) when that is the active \(W_i\). Since \(W\) decreases,
\[
W(t_2)\le W(t_3),\qquad W_i=W(z),
\]
and the preceding reserve gives
\[
\ell\le W(z)-e. \tag{1}
\]

The first-prime cutoff gives \(z\le t_1\le\rho_0-4e\), so
\[
W(z)\ge W(\rho_0)
=\Lambda-\frac{3\rho_0}{8}
=\frac{67}{128}.
\]
Thus \(\Gamma_{\mathcal B}\ge67/128\), while \(\Gamma_{\mathcal B}\le\Lambda\). Choosing \(q\) close enough to \(1\) and \(\zeta\) small gives
\[
\frac12<T=q\ell+2\zeta<\frac58. \tag{2}
\]

### 2. Ordered endpoint invariant

Let \(t_j^+\) be the ordered upper fine endpoint and let \(\tau\) include all endpoint and fixed dyadic-multiplier errors. For a directly certified odd cube, the selected-corner statement is
\[
S_{j-1}+3t_j\le\lambda,
\]
strict at an odd-final upper corner; an even-final lower corner uses \(\le\). For an even \(W\)-descendant,
\[
S_{j-1}+2t_j\le S_{j-2}+3t_{j-1},
\]
whose right side is the preceding certified cube corner.

Lifting from the selected corner to upper endpoints adds at most \((J+2)\tau\). Consequently, for every needed \(j\),
\[
S_{j-1}^{+}+2t_j^+
 \le \lambda+(J+2)\tau.
\]
Choose
\[
(J+2)\tau<\ell-\lambda=e. \tag{3}
\]
Then
\[
S_{j-1}^{+}+2t_j^+<\ell,
\qquad
\prod_{i<j}P_i\,P_j^2
 =N^{S_{j-1}^{+}+2t_j^+}
 <N^\ell=D. \tag{4}
\]
This includes the rank-two lower-corner/descendant case and the direct rank-three odd-cube case. It uses only endpoint certificates, never an interior tuple.

The activated rough base has \(p_3\ge N^\omega\). If a separate convention excludes equality \(p=w\), choose \((J+2)\tau+\omega<e\) and charge that one prime once to the remaining strict reserve; no density history is changed.

### 3. The seed

First consider the algebraic point \(q=\alpha=1,\zeta=0\). From the coarse reserve,
\[
t_1^+\le 2\sup_{\mathcal B}A_1-1+\tau
 \le 2\ell-1-\frac{9e}{10}+\tau. \tag{5}
\]
Since \(t_2^+\le t_1^+\),
\[
2t_2^+\le4\ell-2-\frac{9e}{5}+2\tau.
\]
Using \(\ell\le\Lambda-e\),
\[
\begin{aligned}
1-\ell-2t_2^+
&\ge 3-5\ell+\frac{9e}{5}-2\tau\\
&\ge 3-5\Lambda+\frac{34e}{5}-2\tau\\
&=\frac{3}{256}+\frac{34e}{5}-2\tau>0,
\end{aligned} \tag{6}
\]
where
\[
3-5\Lambda=1-\Lambda-2\mu=\frac{3}{256}.
\]
Thus at the model point,
\[
P_1\le x^{2\ell-1}=x^v,\qquad
P_2^2\le x^{1-\ell}.
\]

These inequalities are stable for either sign of \(q-1\). Indeed,
\[
v-qt_1^+
=2q\ell+4\zeta-1-qt_1^+
\ge(q-1)+q\Bigl(\frac{9e}{10}-\tau\Bigr)+4\zeta,
\]
which is positive both for \(q<1\) and \(q>1\) after choosing
\[
|q-1|,\zeta,\tau
\]
sufficiently small. Similarly,
\[
1-T-2\zeta-2qt_2^+
=1-q(\ell+2t_2^+)-4\zeta,
\]
and (6) supplies a uniform positive margin. Fixed dyadic factors are absorbed into \(\tau\) or into the final \(x\ge x_0\) threshold. Hence
\[
P_1\le x^v,\qquad P_2^2\le x^{1-T-2\zeta}. \tag{7}
\]

It remains to check the third seed against both \(u\)-lines. At \(q=\alpha=1,\zeta=0,T=W(z)\),
\[
u_2-v-z=0,
\]
while
\[
u_1-v-z=\frac{525}{8704}+\frac{49z}{272}>0. \tag{8}
\]
For the actual \(T<W(z)\),
\[
u_2-v-z
=\frac{8(W(z)-T)-g(\alpha-1)}{3},
\]
and
\[
u_1-v-z
=\frac{525}{8704}+\frac{49z}{272}
 +\frac{8-6g}{3-4g}\bigl(W(z)-T\bigr).
\]
By (1), choosing \(q,\alpha,\zeta\) sufficiently close to their model values makes both right sides positive by a fixed margin. Since
\[
t_3^+\le z+\tau
\]
whether \(z=t_3\) or \(z=t_2\), choose \(\tau\) below that margin. Then
\[
P_3=N^{t_3^+}\le x^{u_0-v},\qquad u_0=\min(u_1,u_2). \tag{9}
\]
This proves the third seed from the two actual lines, not merely from \(u_0\ge v\).

### 4. Initial capacities and first failed insertion

Put the seed prime satisfying (7) into group 2. For the other prime \(p\):

- if \(p\le A\), put it in group 1;
- if \(p>A\), then
  \[
  Ap<p^2\le x^{1-T-2\zeta},
  \]
  so
  \[
  p<\frac{x^{1-T-2\zeta}}A
   =\frac{D}{Ax^v},
  \]
  because \(v=2T-1\) and \(D=x^{T-2\zeta}\).

Thus the initial capacities
\[
A,\qquad x^v,\qquad \frac{D}{Ax^v} \tag{10}
\]
are legal, and one of groups 1 or 3 takes the second slot.

Now let \(P_1',P_2',P_3'\) be the current group products before the next ordered slot \(p\). By (4),
\[
P_1'P_2'P_3'p^2\le D. \tag{11}
\]
Suppose all three groups refuse:
\[
P_1'p>A,\qquad
P_2'p>x^v,\qquad
P_3'p>\frac{D}{Ax^v}. \tag{12}
\]
Set
\[
B=P_2'p.
\]
The second refusal gives
\[
B>x^v. \tag{13}
\]
The first refusal and (11) give
\[
ABP_3'
 <(P_1'p)(P_2'p)P_3'
 =P_1'P_2'P_3'p^2
 \le D. \tag{14}
\]
Thus the old group-3 contents remain legal under the new cap
\[
C'=\frac{D}{AB}<C_0=\frac{D}{Ax^v}.
\]

For the upper bound on \(B\), the third refusal and (11) yield
\[
P_1'B(P_3'p)\le D
\quad\Longrightarrow\quad
P_1'B<Ax^v.
\]
The first refusal gives \(A/P_1'<p\), hence
\[
B<\frac{Ax^v}{P_1'}<px^v.
\]
Every later ordered slot is at most the seed slot \(P_3\), so by (9)
\[
p\le x^{u_0-v}.
\]
Therefore
\[
B<x^{u_0}. \tag{15}
\]
This is the required first-failure rescue.

After this point group 2 is frozen. For any later slot \(r\le p\), if group 1 refuses, then
\[
P_1'r>A.
\]
Using the corresponding ordered invariant,
\[
P_1'BP_3'r^2\le D,
\]
we obtain
\[
ABP_3'r
 <(P_1'r)BP_3'r
 =P_1'BP_3'r^2
 \le D.
\]
Hence
\[
P_3'r<\frac{D}{AB},
\]
so group 3 accepts. Thus every remaining slot passes the two-group test with \(B\) fixed. No prime is reassigned according to tuple, discrepancy, or mode.

If there is no failure, the final products simply satisfy
\[
Q_1\le A,\qquad Q_2\le x^v,\qquad
Q_3\le\frac{D}{Ax^v}, \tag{16}
\]
with no lower bound on the actual \(Q_2\).

### 5. Moment algebra

Write
\[
r=\log_xU,\qquad a=\log_xA=r-\zeta,\qquad
d=\log_xD=T-2\zeta,\qquad v=2T-1.
\]
Thus
\[
\frac UA=x^\zeta.
\]

#### No failure

From (16),
\[
\begin{aligned}
U^2Q_2Q_3^2
&\le U^2x^v\left(\frac{D}{Ax^v}\right)^2\\
&=\left(\frac UA\right)^2\frac{D^2}{x^v}\\
&=x^{2\zeta+2T-4\zeta-(2T-1)}
=x^{1-2\zeta}. \tag{17}
\end{aligned}
\]

Likewise,
\[
\begin{aligned}
\log_x\!\left(N^gUQ_1Q_2^5Q_3^2\right)
&\le qg+r+a+5v+2(d-a-v)\\
&=qg+8T-3-3\zeta. \tag{18}
\end{aligned}
\]
Since \(q\le\alpha\), and the perturbative choice can ensure
\[
8T+\alpha g<8\Lambda+g=5,
\]
(18) is strictly below \(2-3\zeta\).

Finally,
\[
\begin{aligned}
\log_x\!\left(
U^{1+2g}Q_1Q_2^{5-2g}Q_3^{2+2g}
\right)
&\le(1+2g)r+a+(5-2g)v+(2+2g)(d-a-v)\\
&=(8-6g)T-(3-4g)-(3+2g)\zeta. \tag{19}
\end{aligned}
\]
Here \(T<\Lambda\), and
\[
(8-6g)\Lambda-(3-4g)
=2-\frac{525}{4096}<2.
\]
Thus (19) is strictly below \(2-(3+2g)\zeta\).

#### First-failure case

Now
\[
Q_1\le A,\qquad Q_2=B\le x^{u_0},\qquad
Q_3\le\frac{D}{AB},
\]
with \(B>x^v\). Therefore
\[
U^2Q_2Q_3^2
\le\left(\frac UA\right)^2\frac{D^2}{B}
<x^{1-2\zeta}. \tag{20}
\]

Also,
\[
\begin{aligned}
\log_x\!\left(N^gUQ_1Q_2^5Q_3^2\right)
&\le qg+\zeta+3u_0+2T-4\zeta\\
&\le qg+3u_2+2T-3\zeta\\
&=2-(\alpha-q)g-3\zeta\\
&\le2-3\zeta, \tag{21}
\end{aligned}
\]
using
\[
3u_2=2-2T-\alpha g.
\]

Similarly,
\[
\begin{aligned}
\log_x\!\left(
U^{1+2g}Q_1Q_2^{5-2g}Q_3^{2+2g}
\right)
&\le(3-4g)u_0+(2+2g)T-(3+2g)\zeta\\
&\le(3-4g)u_1+(2+2g)T-(3+2g)\zeta\\
&=2-(3+2g)\zeta. \tag{22}
\end{aligned}
\]

Set
\[
\sigma=\frac{\zeta}{2000}.
\]
Since
\[
\zeta>\sigma,\qquad 2\zeta>8\sigma,\qquad
3\zeta>15\sigma,\qquad
(3+2g)\zeta>15\sigma,
\]
(17)–(22), together with \(Q_1\le A=Ux^{-\zeta}\), give the four strict conclusions
\[
\boxed{Q_1<Ux^{-\sigma}},
\]
\[
\boxed{U^2Q_2Q_3^2<x^{1-8\sigma}},
\]
\[
\boxed{N^gUQ_1Q_2^5Q_3^2<x^{2-15\sigma}},
\]
\[
\boxed{U^{1+2g}Q_1Q_2^{5-2g}Q_3^{2+2g}
<x^{2-15\sigma}}.
\]

The physical \(\beta\)-factor only replaces \(Q_3\) by at most
\[
N^{\ell_\beta}Q_3.
\]
Choose \(\eta\) so that
\[
q(2+2g)\ell_\beta<\sigma.
\]
Then it is absorbed by the strict gaps above. Groups 1 and 2 remain unit groups; the finite density/divisor valuations contribute only bounded constants, absorbed after fixing the moment orders and taking \(x\ge x_0\).

### 6. Parameter hierarchy

Choose parameters in this order:

1. Fix the coarse reserves \(e,\chi\) and the outer prime cutoff.
2. Choose \(\zeta>0\) sufficiently small and set
   \[
   \sigma=\frac{\zeta}{2000}.
   \]
3. Fix the allowed \(\nu_0>0\), then choose \(\eta\) small and set
   \[
   \ell_\beta=\nu_0\eta,\qquad \omega=\nu_0\eta^2.
   \]
4. Fix the actual finite rank \(J\), then choose \(\tau\) satisfying (3), including the separate \(p=w\) allowance if needed.
5. Fix the finite moment/divisor orders and their bounded constants.
6. Finally shrink
   \[
   \kappa\le
   \min\!\left(\kappa_*,\frac{\sigma}{200},
                    \frac1{2K_{\rm mom}}\right),
   \]
   and
   \[
   \kappa_0<
   \min\!\left(\omega,\frac{\kappa}{4(1+\kappa)}\right),
   \]
   also ensuring
   \[
   \frac{.599}{1-\kappa_0}<\frac{1199}{2000}.
   \]
This preserves Review24’s remaining mesh and \(\beta\)-allowances.

## Self-audit

- The proof never assumes an ALL-U assertion; it uses only the stated coarse branch, finite corner certificates, and Review24 premises.
- The coarse reserve is \(9e/20\) above the \(A_1\)-gate and \(e\) below \(W_i\); no \(A_1<\lambda\) is imposed.
- The endpoint argument includes ranks \(2,3\), both corner conventions, even descendants, and fixed dyadic errors.
- The seed checks \(q-1\) in both signs and checks \(u_1-v-z\) and \(u_2-v-z\) separately.
- In the failed insertion, group-1 refusal proves the new group-3 cap legal, group-2 refusal proves the lower bound on \(B\), and group-3 refusal plus the full square proves the upper bound.
- The no-failure calculation uses only upper capacities and makes no lower-bound assumption on group 2.
- No numerical improvement, full signed prime-pair estimate, or fresh density theorem is claimed.
