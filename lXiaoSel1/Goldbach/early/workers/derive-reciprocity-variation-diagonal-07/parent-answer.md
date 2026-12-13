## Scope and source convention

I treat the displayed clean \(E_3(d)\) and \(W_4\) formulas as exact supplied inputs. The phase identity, variation estimate, counting lemma, and obstruction below are new consequences of those inputs. I do not certify the reduction to clean \(E_3\), the non-Cartesian Cauchy step, the multiplicity estimate, or any spectral endpoint.

## 1. Reciprocity and the five-variable variation

### 1.1 Exact phase identity

Put
\[
M=qdw_1,\qquad A=n_1w_2,\qquad B=n_2M,\qquad \Delta=n_1-n_2.
\]
The supplied coprimality assumptions imply
\[
(A,M)=(B,w_2)=(B,A)=(M,A)=1.
\]
Indeed:

- \((n_1,M)=1\) follows from \((n_1,n_2qdw_1)=1\);
- \((w_2,M)=1\) follows from \((w_2,aqdw_1)=1\);
- \((n_2,w_2)=1\) follows from \((n_2,n_1qdw_2)=1\);
- the remaining gcds follow from these and \((n_1,n_2)=1\).

Thus all the following inverses exist. Write
\[
u=\overline A^{\,M},\quad
v=\overline B^{\,w_2},\quad
z=\overline B^{\,A},\quad
\rho=\overline M^{\,A}.
\]

The ordinary reciprocity identity is
\[
\frac{u}{M}+\frac{\rho}{A}\equiv \frac1{MA}\pmod 1.
\]
For completeness, the numerator
\[
Au+M\rho-1
\]
is divisible by \(M\) because \(Au\equiv1\pmod M\), and divisible by \(A\) because \(M\rho\equiv1\pmod A\). Since \((A,M)=1\), it is divisible by \(AM\).

The second needed modular identity is
\[
n_1v\equiv \rho+\Delta z\pmod A.
\]
To prove it, multiply the difference by \(B\). Since \(Bv=1+w_2r\) for some \(r\),
\[
Bn_1v=n_1+n_1w_2r\equiv n_1\pmod A.
\]
Also,
\[
B\rho=n_2M\rho\equiv n_2\pmod A,\qquad
B\Delta z\equiv\Delta\pmod A.
\]
Hence
\[
B(n_1v-\rho-\Delta z)\equiv n_1-n_2-\Delta\equiv0\pmod A.
\]
Because \((B,A)=1\), the claimed congruence follows. Therefore
\[
\frac{v}{w_2}=\frac{n_1v}{A}
 \equiv\frac{\rho+\Delta z}{A}\pmod1.
\]
Combining the two identities gives
\[
\frac{u}{M}+\frac{v}{w_2}
\equiv
\frac1{MA}-\frac{\rho}{A}
+\frac{\rho+\Delta z}{A}
=
\frac1{MA}+\frac{\Delta z}{A}\pmod1.
\]
Substituting the definitions,
\[
\boxed{
\frac{\overline{n_1w_2}^{\,qdw_1}}{qdw_1}
+
\frac{\overline{n_2qdw_1}^{\,w_2}}{w_2}
\equiv
(n_1-n_2)\frac{\overline{n_2qdw_1}^{\,n_1w_2}}{n_1w_2}
+
\frac1{qdw_1w_2n_1}
\pmod1.}
\]
Thus the supplied phase factors equal
\[
e\!\left(
ah(n_1-n_2)\frac{\overline{n_2qdw_1}^{\,n_1w_2}}{n_1w_2}
\right)
e\!\left(\frac{ah}{qdw_1w_2n_1}\right)
\]
exactly, with no sign change. Notice that \(n_1\equiv n_2\pmod{qd}\) is not needed for this identity; it is needed later to make
\[
f=\frac{n_1-n_2}{dq}
\]
integral.

### 1.2 The rectangular partial-summation lemma

For a finite integer interval \(I=[L,R]\), put
\[
C(t)=\sum_{m=L}^{t}c_m.
\]
One-dimensional Abel summation is
\[
\sum_{m=L}^{R}c_mF(m)
=
C(R)F(R)+\sum_{m=L}^{R-1}C(m)\bigl(F(m)-F(m+1)\bigr).
\]
Iterating this identity in five coordinates gives a finite collection of anchored rectangular partial sums, multiplied by mixed finite differences of \(F\). Every mixed finite difference is bounded by the corresponding continuous mixed derivative, after normalization. Thus, for coordinates
\[
(q,w_1,w_2,n_1,k),\qquad k=|h|,
\]
and any coefficient \(c\) vanishing off the arithmetic support,
\[
\left|\sum c(q,w_1,w_2,n_1,k)F(q,w_1,w_2,n_1,k)\right|
\ll
\sup_{\mathcal R}
\left|\sum_{\mathcal R}c(q,w_1,w_2,n_1,k)\right|
\max_{\delta\in\{0,1\}^5}
\|\partial^\delta F\|_\infty.
\]
The implied constant is absolute in five dimensions. The rectangles are anchored at the fixed lower endpoints of the ambient dyadic intervals.

This does not replace the arithmetic support by a product support: define \(c\) to be zero unless every supplied congruence, coprimality, interval, factorization, and separation condition holds. All such conditions remain inside the rectangular partial sum. The \(n_2\)-sum may be absorbed into \(c\), so \(n_2\) is not a differentiation variable.

Apply the \(k\)-summation first. For \(h>0\), an anchored \(k\)-partial sum is
\[
1\le k\le K,
\]
which is the signed interval \(1\le h\le K\). For \(h<0\), it is
\[
1\le k\le K,
\]
which is the signed interval \(-K\le h\le-1\). Hence the resulting endpoint weight can be taken as
\[
\omega_h=\mathbf 1_{\{\varepsilon h>0,\ 1\le |h|\le K\}},
\qquad \varepsilon=\operatorname{sgn}(h),
\]
with \(K\) fixed once the rectangle is selected and independent of the raw \(q,w_1,w_2,n_1,n_2\) values inside it. No cutoff depending on those variables has been introduced. If an ambient interval is empty, both sides are zero.

### 1.3 The actual phase and Poisson-weight derivatives

After the phase identity, split \(h=\varepsilon k\), \(\varepsilon=\pm1\). Put the smooth factors
\[
F_\varepsilon
=
\psi(q/Q)\,
\widehat\psi\!\left(\frac{\varepsilon kV}{qdw_1w_2}\right)
e\!\left(\frac{a\varepsilon k}{qdw_1w_2n_1}\right)
\]
into the differentiated function. The remaining coefficient contains
\[
\frac{\Lambda_d(w_1)\overline{\Lambda_d(w_2)}
      \alpha(n_1)\overline{\alpha(n_2)}}{q w_1w_2}
\]
and the first phase, together with the exact arithmetic-support indicator. No \(1/d\) from \(E_2\) is inserted here.

Normalize
\[
q=q_0\xi,\qquad
w_i=\mathcal R\eta_i,\qquad
n_1=U\nu,\qquad
k=H\tau.
\]
The normalized variables lie in fixed compact ranges, except that \(\tau\in[H^{-1},1]\); this causes no loss because the phases are linear in \(\tau\).

Set
\[
C_a=\frac{aH}{q_0d\mathcal R^2U},
\qquad
T_0=\frac{HV}{q_0d\mathcal R^2}.
\]
Then
\[
P_\varepsilon
=
\varepsilon C_a
\frac{\tau}{\xi\eta_1\eta_2\nu},
\qquad
T_\varepsilon
=
\varepsilon T_0
\frac{\tau}{\xi\eta_1\eta_2}.
\]
Using
\[
H\asymp QD\mathcal R^2(\log x)^5/V,\qquad x=UV,
\]
we obtain
\[
|C_a|
\ll
\frac{|a|}{x}\frac Q{q_0}\frac Dd(\log x)^5
\ll x^\kappa(\log x)^5
\]
and
\[
|T_0|
\ll
\frac Q{q_0}\frac Dd(\log x)^5
\ll(\log x)^5.
\]

For every subset of the five normalized coordinates, the nonzero mixed derivatives of \(P_\varepsilon\) are explicitly of the following form. If the subset does not contain \(\tau\),
\[
\partial_J P_\varepsilon
=
(-1)^{|J|}
\frac{P_\varepsilon}{\prod_{j\in J}j}.
\]
If it contains \(\tau\),
\[
\partial_J P_\varepsilon
=
(-1)^{|J|-1}
\frac{\varepsilon C_a}
{\xi\eta_1\eta_2\nu
 \prod_{j\in J\setminus\{\tau\}}j}.
\]
Thus every such derivative is \(O(|C_a|)\); there is no \(1/\tau\) factor. The same calculation gives
\[
|\partial_JT_\varepsilon|\ll |T_0|,
\]
with derivatives in \(\nu\) equal to zero.

For a multi-index \(\delta\in\{0,1\}^5\), the generalized chain rule gives
\[
\partial^\delta e(P_\varepsilon)
=
e(P_\varepsilon)
\sum_{\pi}
\prod_{J\in\pi}(2\pi i\,\partial^J P_\varepsilon),
\]
where \(\pi\) runs over the finitely many partitions of the differentiated coordinates. Hence
\[
|\partial^\delta e(P_\varepsilon)|
\ll (1+|C_a|)^{|\delta|}
\le (1+|C_a|)^5.
\]
Likewise, Faà di Bruno gives
\[
|\partial^\delta\widehat\psi(T_\varepsilon)|
\ll (1+|T_0|)^{|\delta|}.
\]
Here one may use the direct compact-support bound
\[
\widehat\psi^{(j)}(t)
=
\int (2\pi i u)^j\psi(u)e(-tu)\,du
\ll_j1
\]
for the finitely many \(j\le5\). Finally,
\[
\left|\partial^\delta\psi\!\left(\frac{q_0}{Q}\xi\right)\right|
\ll1.
\]
Leibniz's rule therefore yields, uniformly over all \(32\) choices of \(\delta\),
\[
\|\partial^\delta F_\varepsilon\|_\infty
\ll
(1+|C_a|)^5(1+|T_0|)^5
\ll x^{5\kappa+o(1)}.
\]

Consequently, for each fixed \(d\) and each sign of \(h\),
\[
\boxed{
\left|\sum c_\varepsilon F_\varepsilon\right|
\ll
x^{5\kappa+o(1)}
\sup_{\mathcal R\text{ anchored}}
\left|\sum_{\mathcal R}c_\varepsilon\right|.}
\]
The two signs cost only a factor \(2\). The \(x^{5\kappa}\) factor is charged once: each of the five coordinates can differentiate the rational phase at most once in the iterated Abel argument, and the phase and Poisson weight are differentiated together, not by two successive five-variable partial summations. The outer \(1/d\) belonging to \(E_2=\sum_dE_3(d)/d\) has not been used.

No subsequent Poisson frequency \(m\) has appeared. The interval generated above is solely the signed endpoint interval for the source variable \(h\).

---

## 2. The \(W_4\) equality count and the zero-mode issue

### 2.1 The requested counting estimate

After expanding the square in the supplied \(W_4\), consider the sub-sum
\[
h_1s_1=h_2s_2.
\]
All coefficients \(\lambda'_s,\omega_h\) and the fixed \(\psi\)-weights are one-bounded. Thus it suffices to count the tuples
\[
s_1,s_2\asymp S,\qquad 0<|h_1|,|h_2|\le H,\qquad h_1s_1=h_2s_2.
\]

Write uniquely
\[
g=(s_1,s_2),\qquad s_1=gr,\qquad s_2=gt,\qquad (r,t)=1.
\]
The equality becomes
\[
h_1r=h_2t.
\]
Therefore
\[
h_1=jt,\qquad h_2=jr
\]
for a nonzero integer \(j\). The restrictions \(|h_i|\le H\) give
\[
0<|j|\le \frac{H}{\max(r,t)}.
\]
Since \(s_i\asymp S\), for a fixed constant \(K\),
\[
g\le KS,\qquad r,t\le KS/g.
\]
Hence the number of equality tuples is at most
\[
\begin{aligned}
N_{\rm eq}
&\le
2H\sum_{g\le KS}
\sum_{\substack{r,t\le KS/g\\(r,t)=1}}
\frac1{\max(r,t)}\\
&\le
2H\sum_{g\le KS}
\sum_{r,t\le KS/g}\frac1{\max(r,t)}.
\end{aligned}
\]
For \(X\ge1\),
\[
\sum_{r,t\le X}\frac1{\max(r,t)}
=
\sum_{m\le X}\frac{2m-1}{m}
\ll X.
\]
Thus
\[
N_{\rm eq}
\ll
H\sum_{g\le KS}\frac{KS}{g}
\ll HS\log(2S)
\ll_\epsilon x^\epsilon HS.
\]
The gcd parameterization is unique, so no divisor multiplicity is introduced. Dropping \((s_i,ac)=1\), \((b,c)=1\), and all other restrictions can only enlarge the count. There are \(O(B)\), \(O(C_0)\), and \(O(F)\) choices of \(b,c,f\). Therefore the equality sub-sum satisfies
\[
\boxed{
|D_{h_1s_1=h_2s_2}|
\ll_\epsilon
x^\epsilon HSBC_0F.}
\]
This is the requested scalar counting estimate. The exponent phase need not be bounded or used: after an exact expansion of the positive square, one may take absolute values on this selected sub-sum. No all-\(y\) norm is involved, and \(f\) remains outside the square.

### 2.2 First genuine obstruction: it is not the displayed phase's \(y=0\) set

For the exact supplied phase
\[
e\!\left(ahf\,\frac{\overline{bs}}c\right),
\]
the relevant equality is not \(h_1s_1=h_2s_2\). Indeed, because \((b,c)=1\) and \((s_i,c)=1\), put \(z=s_1s_2\). Then
\[
\overline{bs_i}\equiv \bar b\,\bar{s_i}\pmod c,
\]
and
\[
\bar{s_1}\equiv s_2\bar z,\qquad
\bar{s_2}\equiv s_1\bar z\pmod c.
\]
Consequently,
\[
h_1\overline{bs_1}-h_2\overline{bs_2}
\equiv
\bar b\,\bar z\,(h_1s_2-h_2s_1)\pmod c.
\]
Thus the natural algebraic zero mode is
\[
\boxed{h_1s_2=h_2s_1,}
\]
not \(h_1s_1=h_2s_2\).

A direct example is
\[
b=1,\quad c=5,\quad s_1=1,\quad s_2=2,\quad h_1=2,\quad h_2=1.
\]
Then \(h_1s_1=h_2s_2=2\), but
\[
\overline{bs_1}=1,\qquad \overline{bs_2}=\overline2=3\pmod5,
\]
so
\[
h_1\overline{bs_1}-h_2\overline{bs_2}
\equiv 2-3\equiv-1\pmod5.
\]
For any \(a,f\) with \(5\nmid af\), the corresponding phase is not \(1\).

The correct cross-equality has the same count. With
\[
s_1=gr,\qquad s_2=gt,\qquad (r,t)=1,
\]
the equality \(h_1s_2=h_2s_1\) gives
\[
h_1t=h_2r,\qquad h_1=jr,\qquad h_2=jt,
\]
and again
\[
|j|\le H/\max(r,t).
\]
Hence its scalar diagonal contribution also satisfies
\[
\ll_\epsilon x^\epsilon HSBC_0F.
\]

The least repair is therefore one of the following:

1. replace the diagonal condition by \(h_1s_2=h_2s_1\); or
2. replace the displayed \(W_4\) phase \(\overline{bs}/c\) by a phase whose exponent is linear in \(s\), such as \(\bar b\,s/c\).

Without one of these changes, the \(h_1s_1=h_2s_2\) count is a valid standalone counting bound, but it is not the actual zero-mode contribution of the supplied \(W_4\).

### 2.3 The \(S=H=1\) all-\(y\) norm counterexample

Choose the one-bounded coefficients so that
\[
\lambda'_1=1,\qquad \omega_1=1,
\]
and all other relevant values are zero. Let \(\mathcal F\) be a signed dyadic interval containing \(F\) integers. With \(s_1=s_2=1\) and \(h_1=h_2=1\), one has
\[
h_1s_1-h_2s_2=0
\]
for every \(f\in\mathcal F\).

If one inappropriately folds \(f\) into a coefficient
\[
\beta(y,z)
\]
before taking the squared norm, all \(F\) choices of \(f\) contribute coherently at
\[
y=0,\qquad z=s_1s_2=1.
\]
Thus
\[
\beta(0,1)=F
\]
and consequently
\[
\sum_{y,z}|\beta(y,z)|^2\ge F^2.
\]
This is the claimed \(F^2\) counterexample.

In the actual scalar \(W_4\), however,
\[
\sum_{f\sim F}\left|\sum_{s,h}\cdots\right|^2
\]
has \(f\) outside the square. The selected diagonal contributes one bounded term for each \(f\), hence \(O(F)\), not \(F^2\). Therefore an all-\(y\) squared beta norm is the wrong object for this scalar diagonal.

## Self-audit

1. **Exact phase identity:** proved. All required inverses exist, signs are correct, and the identity holds modulo \(1\). The congruence \(n_1\equiv n_2\pmod{qd}\) is not needed for this step.

2. **Five-variable variation:** proved for fixed \(d\), separately for \(h>0\) and \(h<0\). The differentiated variables are exactly \(q,w_1,w_2,n_1,|h|\). The \(n_2\)-sum and all arithmetic restrictions remain inside the rectangular partial sums. No Cartesianization of the coprimality support is made.

3. **Variation cost:** each coordinate differentiates the second phase at most once, giving at most five powers of \(x^\kappa\). The actual \(\widehat\psi\)-weight contributes only logarithmic chain factors. The bound is uniform in the moving integer \(a\), since it uses only \(|a|/x\le x^\kappa\).

4. **Cutoffs:** the \(h\)-partial sum gives a signed interval \([1,K]\) or \([-K,-1]\), fixed independently of the remaining raw variables. No \(h\)-dependent cutoff was suppressed, and no later Poisson frequency \(m\) was introduced.

5. **Weights:** \(1/q\) and \(1/(w_1w_2)\) remain in the rectangular coefficient. The outer \(1/d\) in \(E_2\) was not inserted into \(E_3(d)\) or counted again.

6. **Scalar diagonal count:** the \(h_1s_1=h_2s_2\) tuple count is \(O_\epsilon(x^\epsilon HS)\), so its selected contribution is \(O_\epsilon(x^\epsilon HSBC_0F)\). Complex conjugates are retained when expanding the square; absolute values are taken only afterward.

7. **Earliest unsupported implication:** the assertion that \(h_1s_1=h_2s_2\) is the actual \(y=0\) set of the displayed \(W_4\). It is false for the supplied phase \(\overline{bs}/c\). The exact rewrite gives \(h_1s_2=h_2s_1\).

8. **Quantitative norm warning:** aggregating \(f\) into an all-\(y\) beta coefficient can cost \(F^2\), whereas the scalar \(W_4\) diagonal costs only \(F\). Keeping \(f\) outside the square is essential.

9. **Not proved here:** the assumed reduction to clean \(E_3\), the non-Cartesian Cauchy partition, independent factorizations inside the two \(\Lambda_d\)'s, the full \(W_{\rm bare}\) extraction, any nonzero packet or multiplicity estimate, and any spectral endpoint. No claim about \(E_2\), Step2, Chan, or a numerical value of \(a\) follows.
