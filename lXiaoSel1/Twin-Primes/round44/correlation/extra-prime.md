# R44 · Keeping one prime of size X^.001 to X^.006 fixed in the shared multiplier

**Scope.** This supplements [R43, half-rectangles](../../round43/correlation/half-rectangles.md), §§1–4, and [R43, one-change](../../round43/lead/one-change.md), §§2–3. It only concerns the half level and the unselected means. It does **not** transfer R43's stronger large-by-large subset price to a power multiplier. All references to Hughes below are to [v1, Theorems 12, 36, second estimates](https://arxiv.org/html/2612.15815v1#S10).

## 1. Samples and the half-level rectangles

Keep the parameters, fixed modulus W, prime cells of signs \(\pm1\bmod W\), \(S_W\), and \(n\) small intervals \(\mathcal P_i\) of R43. Write \(L=\log X,\  .001\le\delta\le .006\). Besides the two power pools \(\mathcal Q_z,\ z=.35,.65\), take a prime
\[
            X^\delta< r\le1.1X^\delta,\qquad r\equiv b\bmod W
\]
with **one prescribed** \(b\in\{1,-1\}\), chosen uniformly and independently. The estimates are uniform in this range of \(\delta\); the interval stays separated from all micro and macro intervals, and all prime/BV estimates on it are at a uniformly positive power. Delete the uniform slot i, put \(e_0=\prod_{j\ne i}p_j\), \(e=r e_0\) and \(\varepsilon=b\prod_{j\ne i} r_j\), where \(r_j\) is the sign of the j-th micro prime. For two distinct remaining vertex pools of scales \(U,V\in\{Y_i,X^{.35},X^{.65}\}\) and signs \(u,v\), put
\(h=-2\varepsilon uv\). Throughout use the **pair normalization** \(\log(UV)/S_W\), not \(\log(eUV)/S_W\). Write \(d_z=z/(z+\delta)\) and \(d_1=1/(1+\delta)\).

For fixed \(i,e\) and arbitrary selectors A,B of proportions \(\alpha,\beta\) in the two specified cells,
\[
 \frac{\log(UV)}{S_W}\mathbb E_{p,q} A(p)B(q)1_{\mathbb P}(epq+h)
 \le 4(\alpha\beta+36/(R-1))+o(1).                                    \tag{1}
\]
The expectation uses uniform primes in the full cells. This is uniform **before** averaging r. To check it, inspect R43 half-rectangles §§2–3. The restriction \(e\le L^C\) there is stronger than needed: removing primes dividing e from the divisor sum costs \(O(\sum_{\ell\mid e}1/(\ell-2))=o(1)\), since the number of prime factors stays fixed and all exceed \(L^{2000}\). The remaining moduli are prime to e, so the residue \(-h/e\) is a unit and e gives only a unit phase. Both Bessel estimates are on the input cells themselves. The level is \((UV)^{1/2-2\gamma}\) for fixed small \(\gamma>0\), independent of e; the output exceeds \((UV)^{1/4-\gamma}\). The large-sieve bounds and the exceptional moduli argument therefore apply verbatim, followed by \(\gamma\downarrow0\). No level on size \(eUV\) is claimed.

## 2. Micro-by-power means

Let \(0<\tau,\zeta<1\), let K be as in R43, and take fixed \(n\ge K+1,\ n>100K/(\zeta\tau^2)\). Then with probability \(>1-\zeta\) over \(i,e_0,r\) all eight micro-by-power cells have pair-normalized counts within \(\tau\) of \(d_z\), not 1.

Indeed fix z, the two prescribed classes b,v and the complete micro sign vector. Put \(a=\prod_j p_j,\ x=X^{z+\delta}\prod_j Y_j,\ h=-2bv\prod_j r_j\). Use the function
\[
        F(r,\mathbf p)=\frac{zL}{S_W}\Pr_{q\in\mathcal Q_z,\ q\equiv v}
                        (ra q+h\in\mathbb P).
\]
The linear upper sieve on q at level \((X^z)^{1/2-\gamma}\) gives \(0\le F\le4+o(1)\) uniformly: at primes outside War the forbidden class has density \(1/(\ell-1)\), primes of \(ar\) cost \(1+o(1)\), and at fixed W prime BV handles all residues. Neither the multiplier size nor dependence of its unit residue on r affects this estimate.

For each K-subset T of micro slots let \(E_T\) average only those slots. Then
\[
                  \|E_T(F-d_z)\|_{L^2(r,\mathbf p)}=o(1).             \tag{2}
\]
For the first absolute moment use Hughes on x, with the selected cell weights on the disjoint bands starting at \(C_*\log L\). The start is admissible exactly as in R43, and the products lie between x and \(1.1^2 e^{.01}x<2x\). The free factor \(r q\prod_{j\notin T}p_j\) identifies r, q and every other label by their mutually disjoint sizes. Thus r remains **inside the outer absolute-moment average**, not fixed by invoking Hughes separately for each of its values. The full tuple count is \(\gg_{W,n,C_*}x/(L^2(\log L)^n)\), sufficient for the \(O(x/(\log x)^{50})\) error, including the usual harmless endpoint adjustment and prime powers as in R43. At each fixed ra, the model average over q is \(S_W+o(1)\) by the R43 Bonferroni/BV argument: all primes through R are already avoided; the factor r is beyond the polylogarithmic model cutoff, and the small labels cost \(1+o(1)\) regardless of that cutoff. The actual prime logarithm is \((z+\delta)L+O_n(\log L)\), yielding precisely \(d_z+o(1)\). Boundedness of F gives (2).

Decompose \(F-d_z\) in the micro variables for each fixed r and then integrate r. Equation (2) removes the total squared norm of components missing at least K slots, since n is fixed. Every other component survives at most \(K-1\) single-slot averages. The total squared norm is at most \(4d_z-d_z^2+o(1)\le3+o(1)\). Thus the R43 union bound remains \((24(K-1)+o(1))/(n\tau^2)\): averaging the omitted sign forces a factor 2, the two power choices and their two classes another factor 4. Replacing \(zL\) by \(\log(Y_i X^z)\) costs \(o(1)\) uniformly. This proves the assertion, including the order of the choices.

## 3. Power-by-power means and moments

For fixed i, the outer micro signs and the power-cell signs \(u,v\),
\[
   \mathbb E_{e_0,r,p,q}\frac L{S_W}1_{\mathbb P}(epq-2\varepsilon uv)
                         =d_1+o(1),                                  \tag{3}
\]
where p and q are the two uniform power primes and r is still in its one prescribed cell. Use K of the \(n-1\) outer micro slots and \(x=X^{1+\delta}\prod_{j\ne i}Y_j\). The tuple interval is bounded above by \(1.1^3e^{.01}x<2x\), and the tuple count is \(\gg x/(L^3(\log L)^{n-1})\). The free factor recovers r and both power primes; the model, prime logarithm and errors work as above. This is an **averaged** identity. It gives no power-by-power mean at each individual r.

All one-vertex second moments in R43 one-change §3 stay uniformly bounded, including before averaging r. The determinant factors there acquire at worst an extra prime \(r>X^\delta\), with multiplicative cost \(1+o(1)\); all other progression widths and the three-form diagonal are unchanged. In particular if a set of vertex exceptions has proportion \(\le c_0=\lambda^2/C_0\) per cell, the lost normalized mass after coloring both endpoints still costs at most \(4\lambda\) per pair rectangle. The four-corner inequalities now have \(d_z\) in place of 1; they must not be substituted with the old constants unless the corresponding slack is checked afresh.
