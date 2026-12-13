## Checker verdict

The two repairs pass, subject to one explicit noncircularity convention: Fourier-expand the **original** \(w\) before inserting the endpoint smoothers. Then its Fourier \(\ell^1\) cost is independent of \(\delta\). If the endpoint smoothers are instead inserted into \(w\) before Fourier expansion, their \(\delta^{-c}\) derivative cost must be propagated into \(D_w\); it cannot be ignored.

### 1. High-frequency tail, including the diagonal

Let the off-diagonal absolute majorant, including both the physical and exact-mean sides, be
\[
\sum_{\substack{b\le Cx\\b\ne N}}
 \tau(b)^{R_0}\tau(|b-N|)^{S_0}
 \ll x(\log x)^{C_{\rm abs}},
\]
after choosing fixed orders covering both sides. At \(b=N\), the stated tuple multiplicity and congruence bound give
\[
\sum_{q\le D}\sum_{\prod n_i=N}|\text{weight}|
 \ll D N^{o(1)}.
\]
This remains true for any finite collection of profiles or endpoint strips.

Consequently the omitted Fourier mass satisfies
\[
E_{\rm HF}
 \ll \frac{D_w}{H}
 \left(x(\log x)^{C_{\rm abs}}+D N^{o(1)}\right).
\]
Indeed, this is only a triangle-inequality estimate; no high-frequency core input is used.

Choose
\[
H=(\log x)^{C_H},
\qquad
C_H>C_w+C_{\rm abs}+A+1.
\]
Then
\[
\frac{D_w}{H}x(\log x)^{C_{\rm abs}}
 \ll \frac{x}{(\log x)^A}.
\]
For the diagonal, fix \(\eta>0\) with
\[
\Theta+(1+\kappa)\eta<1.
\]
Uniformly in the physical parameters,
\[
D N^{o(1)}
 \le x^\Theta N^\eta
 \le x^{\Theta+(1+\kappa)\eta}.
\]
Thus its contribution is power-saving, and hence eventually \(O_A(x/\log^A x)\). Constants depend only on the fixed orders, \(s,\kappa,\Theta,A\), not on \(N\) or the intervals. This uses only \(\Theta<1\), so the stated \(\Theta<3/5\) is more than sufficient.

The split at \(b=N\) occurs only in this absolute upper bound. The retained smooth core must still be evaluated on the original, unmasked tuple set, including \(\prod n_i=N\); no forbidden joint mask is introduced.

### 2. Endpoint-strip lemma

For one endpoint of a long variable \(U_j\ge x^\nu\), the number of integers in the relative strip is
\[
O(\delta U_j+1).
\]
The other intervals contain \(O(U_i+1)\) integers. Since \(U_i\ge1\), including the case \(U_i=1\),
\[
U_i+1\le 2U_i,
\]
so the total number of tuples in the strip is
\[
O_s\!\left((\delta U_j+1)\prod_{i\ne j}U_i\right)
 \ll_s \delta x+\frac{x}{U_j}
 \ll_s \delta x+x^{1-\nu}.
\]
If \(T\) is the set of resulting products, rather than the tuple multiset, then
\[
|T|\ll_s\delta x+x^{1-\nu}.
\]
A finite union of at most \(2s\) endpoint strips satisfies the same estimate after changing the constant.

Choose the moment orders before fixing \(\kappa\), and take doubled orders covering both the physical and mean majorants. For the physical side, Cauchy gives
\[
\begin{aligned}
\sum_{\substack{b\in T\\b\ne N}}
 \tau(b)^R\tau(|b-N|)^S
&\le |T|^{1/2}
 \left(\sum_{\substack{b\le Cx\\b\ne N}}
 \tau(b)^{2R}\tau(|b-N|)^{2S}\right)^{1/2}  \\
&\ll x(\log x)^{C_{\rm strip}}
 \left(\sqrt{\delta}+x^{-\nu/2}\right).
\end{aligned}
\]
The exact-mean side is identical, using its unshifted majorant and its chosen doubled orders. Its \(b=N\) contribution, if present, is bounded by the same \(D N^{o(1)}\) estimate. Therefore the total absolute endpoint error is
\[
E_{\rm strip}
 \ll x(\log x)^{C_{\rm strip}}
 \left(\sqrt{\delta}+x^{-\nu/2}\right)
 +D N^{o(1)}.
\]
With \(\delta=(\log x)^{-B_{\rm strip}}\), choose
\[
B_{\rm strip}>
2\bigl(A+C_{\rm strip}+C_{\ell^1}+1\bigr),
\]
where \(C_{\ell^1}\) records the fixed chart/Fourier \(\ell^1\) cost. The second term is power-saving, and the diagonal is again power-saving.

Retained frequencies are summed using
\[
\sum_{\xi}|\widehat w(\xi)|\ll D_w,
\]
not by bounding the number of frequencies in the cube. Hence no \(H^s\) factor appears.

### 3. Complex retained profiles

Use the fixed log coordinate \(u=\log n\). Suppose a retained long profile has the form
\[
g_i(e^u)=\chi_i(u)e^{it_i u},\qquad |t_i|\le H,
\]
where \(\chi_i\ge0\) is a fixed \(C^2\) cutoff supported in the enlarged interval and its transition has log-width comparable to \(\delta\), with
\[
\|\chi_i^{(r)}\|_\infty\ll_r\delta^{-r},
\qquad 0\le r\le2.
\]
A relative transition of width \(\delta\) has log-width \(\asymp\delta\), so no derivative rescaling is being made. Any logarithmic amplitude may be retained in the original \(w\); otherwise include its fixed logarithmic norm in the bounds below.

Choose a frequency-independent nonnegative envelope \(\psi_i\ge|g_i|\), supported in the same enlarged interval, with
\[
\|\psi_i^{(r)}\|_\infty\ll_r L\delta^{-r},
\qquad r\le2,
\]
where \(L\) is the fixed logarithmic amplitude bound. For the pure twist above, simply take \(\psi_i=\chi_i\).

Define
\[
h_{i,R}^{\pm}=\frac{\psi_i\pm\Re g_i}{2},
\qquad
h_{i,I}^{\pm}=\frac{\psi_i\pm\Im g_i}{2}.
\]
They are nonnegative, smooth, and
\[
g_i=\frac12(h_{i,R}^+-h_{i,R}^-)
 +\frac i2(h_{i,I}^+-h_{i,I}^-).
\]
Moreover,
\[
\partial_u^r g_i
=e^{it_i u}\sum_{a\le r}\binom ra
 \chi_i^{(a)}(it_i)^{r-a},
\]
so
\[
\|h_{i,*}^{\pm}\|_{C^2}
 \ll L(1+H)^2\delta^{-2}.
\]
Expanding the product over \(s\) variables produces at most \(4^s\) products of nonnegative profiles. Their \(C^2\) norms satisfy
\[
\left\|\prod_i h_{i,*}^{\varepsilon_i}\right\|_{C^2}
 \ll_s L^s(1+H)^2\delta^{-2}.
\]
Thus this decomposition removes any need to infer a multidimensional
\(\|\nabla w\|_\infty\le D_w\) mollification bound. It is valid provided the downstream core accepts finitely many nonnegative \(C^2\) profiles with the displayed support and derivative bounds.

### 4. Noncircular parameter order

1. Choose all physical and exact-mean orders, including their doubled Cauchy orders.
2. Choose the corresponding \(K_{\rm mom}\), then fix
   \[
   \kappa\le \frac1{2K_{\rm mom}},
   \]
   followed by the fixed trim parameters and \(k_0\), before treating \(N\) as fixed.
3. Fix the target \(A\), the finite charts, and the original-\(w\) Fourier \(\ell^1\) cost.
4. Choose \(C_H\) from the original high-frequency tail.
5. Choose \(B_{\rm strip}\) from the proved Cauchy strip estimate.
6. Only then choose the asymptotic threshold.

The derivative losses are fixed powers of \(H\) and \(\delta^{-1}\), hence of \(\log x\). They may enter \(C_{\rm core}\), but
\[
(\log x)^C\varepsilon_x=o_A((\log x)^{-A})
\]
because
\[
\varepsilon_x=\exp\!\left(-c(\log\log x)^2\log\log\log x\right).
\]
Likewise \(y=x^{o(1)}\) absorbs every fixed logarithmic loss, while
\[
20\zeta+\Theta<1,\qquad
40\zeta+\frac32\Theta<1
\]
provide the stated power margins for the remaining core terms.

Therefore this entry addendum yields an arbitrary logarithmic saving after all fixed choices, not an overall fixed-power estimate, and it makes no claim about other PP entries or a global \(K\).
