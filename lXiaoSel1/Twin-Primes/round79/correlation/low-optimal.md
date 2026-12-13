# R79c supplement | Sharp one-sided cost of arbitrary low-modulus corrections

This strengthens [ATG pass 2, §3](atg-residual.md) on **the same sample**. Even grant exact signed payment of any number of terms having at least one low-modulus leg on *either* orientation. If one then pays Cauchy on arbitrary rank-one pieces of the remainder, the best one-sided bound still costs order L in H units. The statement concerns this precise certificate class, not arbitrary uses of shifted-prime estimates.

## 1. The two low spaces together

Use the notation and the sufficiently large fixed B of [§§1–2](atg-residual.md); take absolute-error exponent 30 also with a divisor weight in (2), increasing B if necessary. Work in the real Hilbert space of arrays on the dyad with inner product
\(\langle x,y\rangle=(L/X)\sum x(n)y(n)\).
For fixed real layer functions g as there put \(g_h(n)=g(n+h)\), \(h=0,2\). Let U be the span of **both** lists
\[
 \psi_{q,h}(n)=\sqrt{2/L}\ 1_{2\nmid n}
                       K_q(n+h)/\sqrt{\varphi(q)}\qquad
 (q\le D,\ q\text{ odd squarefree},\ h=0,2).
\]
Keep the q=1 column only once. Write E for orthogonal projection onto U and J for \(1-E\). Then
\[
    \|E g_h-P_g(\cdot+h)\|=o(1),\qquad
    \langle E g_0,E k_2\rangle=o(1).                                 \tag{1}
\]

**Conditioning.** The Gram matrix of these columns is, in operator norm, within \(O(D^2\log(2D)/X)\) of a unit block for q=1 and the direct sum, over \(q>1\), of
\[
             \begin{pmatrix}1&\mu(q)/\varphi(q)\\
                        \mu(q)/\varphi(q)&1\end{pmatrix}.
\]
Indeed first use all the distinct primitive frequencies \(a/q\), replacing K by a single exponential in the column definition and omitting the \(\sqrt{\varphi(q)}\) divisor. On odd n the frequencies \(2a/q\bmod1\) are distinct with circular spacing at least \(1/D^2\). The normalized interval geometric sum off the diagonal is \(O(1/(X\|2a/q-2b/r\|_{\mathbb R/\mathbb Z}))\). Each absolute row sum off the diagonal is \(O(D^2\log(2D)/X)\) by spacing; the diagonal is \(1+O(1/X)\). The map to the two Ramanujan columns per modulus has norm at most \(\sqrt2\), since each of its two vectors is a unit vector supported on that modulus. Their inner product is \(c_q(2)/\varphi(q)=\mu(q)/\varphi(q)\). The block lower bound \(1/2\) thus gives a uniformly bounded Gram inverse for large X. Complex exponentials here only compute the real Gram.

**Cross coefficients.** For \(b\in\{-2,2\}\) let
\(d_q=(L/X)\sum g(n)K_q(n+b)\), and decompose \(d_q=m_q+e_q\) by inserting the principal and discrepancy terms of pass 2, (2), at \(d\mid q\). The Euler product in §1 there gives
\[
  \sup_q |m_q|\ll1,\qquad \sum_{q\le D}|m_q|/\varphi(q)\ll1.
\]
Indeed the absolute local factors after summing q are \(1+(p-1)^{-2}\) off n and \(1+(p-1)^{-1}\) at its boundedly many prime factors, and \((L/X)\sum |g|\ll1\). For the errors the trivial bound per progression gives \(|e_q|\ll L^2\tau(q)\). If \(\Delta(d)\) is its unnormalized progression discrepancy at \(-b\bmod d\), then
\[
 \sum_q\frac{|e_q|^2}{\varphi(q)}
 \ll L^2\sum_q\frac{\tau(q)|e_q|}{\varphi(q)}
 \ll\frac{L^6}X\sum_{d\le D,\ d\ {\rm odd}}\tau(d)|\Delta(d)|=o(1).
\]
For the last step use \(q=dr\) squarefree, \(d/\varphi(d)\ll L\) and
\(\sum_{r\le D}\tau(r)/\varphi(r)\ll L^2\) (Euler factors \(1+2/(p-1)\) suffice on the squarefree r here). This uses **fixed-shift** BV, not an independent progression choice at each coordinate.

Thus the vector of inner products of \(g_h\) with the opposite list has Euclidean norm \(O(L^{-1/2})\). Moving endpoints by two costs \(o(L^{-1/2})\) in this vector by the bounded synthesis norm above and an \(O(\sqrt{L/X})\) change on the translated dyad (the same Gram bound holds there). The own-list coefficients are
\[
     a_q=\sqrt{2/L}\ b_g(q)/\sqrt{\varphi(q)}
\]
up to the same negligible endpoint change. Their norm is bounded and the own-list synthesis is exactly \(P_g(\cdot+h)\) using the unshifted \(a_q\). Its opposite-list analysis has norm \(o(1)\): the Gram error tends to zero and
\[
 |a_1|^2+\sum_{q>1}|a_q|^2/\varphi(q)^2\ll 1/L
\]
by bounded \(b_g\) and absolute convergence. On its own list the Gram is \(1+o(1)\) in operator norm. Hence all inner products of \(g_h-P_g(\cdot+h)\) with the combined list have total squared modulus \(o(1)\); use the bounded inverse for the first assertion in (1). For the second use the cross coefficients with the bounded own-list synthesis of k.

## 2. Exact one-sided optimization

For \(x\otimes y:v\mapsto x\langle y,v\rangle\), write the original signed statistic in these units as \({\rm tr}\,T\) where
\[
 T=\sum_{i,j} C_{ij}(g_i)_0\otimes (g_j)_2
\]
for a fixed finite list of real layer functions and fixed real matrix C. Multiply the trace by \(L/\mathfrak S_2\) for H units. Allow any correction S with \(JSJ=0\), equivalently any sum of simple tensors having at least one leg in U. **Give its exact trace for free**, including negative traces. Allow an arbitrary decomposition \(T-S=\sum_l x_l\otimes y_l\), of arbitrary finite length at each X, charging \(\sum_l\|x_l\|\|y_l\|\). Then the infimum of the resulting upper bounds is precisely
\[
 \inf\Big({\rm tr}\,S+\sum_l\|x_l\|\|y_l\|\Big)
   = {\rm tr}(ETE)+\|JTJ\|_* .                                       \tag{2}
\]
Here \(\|\cdot\|_*\) is the sum of singular values. The upper bound uses \(S=T-JTJ\) and a singular value decomposition. For the converse let W be identity on U and an optimal norm-at-most-one dual witness for \(JTJ\) on \(U^\perp\) (the polar factor from that decomposition). Then \({\rm tr}(W^\top S)={\rm tr}\,S\) as \(JSJ=0\); every remaining term pairs with W for at most its Cauchy charge. Now \({\rm tr}(W^\top T)\) is the right side of (2). This also rules out gaining by using very large negative known corrections. For a lower bound take \(-T\).

By (1), \({\rm tr}(ETE)=o(1)\). Write R for the limiting real residual Gram of the \(g_i\), by polarization of \(R_g\) in [pass 2 (3)](atg-residual.md). Both residual lists have this same limiting Gram by (1). By polar decomposition on each list and continuity of the square root on positive semidefinite matrices, \(\|JTJ\|_*\to\|R^{1/2} C R^{1/2}\|_*\), also if R is singular. Thus:

* For \(g_1=\Re f_i,g_2=\Im f_i\) at .2 and \(C_{12}=C_{21}=-1,\ C_{11}=C_{22}=0\), this limit is exactly \(2\sqrt{R_{11}R_{22}}\): the matrix is symmetric with trace \(-2R_{12}\) and determinant \(-\det R\), so its singular values sum to \(\sqrt{4R_{12}^2+4\det R}\).
* For the .170 comparison, with the composite and prime inputs in that order and only \(C_{12}=1\), it is \(\sqrt{R_{11}R_{22}}\), before dividing by the composite mass.

The sharp leading multipliers of \(L/\mathfrak S_2\) are therefore in \((1.45,1.48)\) and \((.49,.52)\), respectively, with the same integer replay. This optimality is for a fixed **tensor** T and a precisely specified low-leg subspace, not for all representations with the same scalar trace. In particular a new structural estimate for the actual high-high trace, or a new arithmetic identity changing that tensor, is outside (2).
