# R93c · Removing all bounded-complexity curve traces simultaneously from the full-square problem

**Paper reduction.** The result here is a restriction on any hypothetical obstruction, not the missing full power saving. We use [the six sparse axes](../../round91/sieve/six-axes.md), [the six chirp tests](../../round91/lead/chirp.md) and [the transverse transform](../../round92/lead/transverse.md). The extra projection below is at essentially \(p^{-1/4}\) on the new family; bounding every atom only by its counting norm in the projection argument would not give that scale.

## 1. Statement

Let \(p\) be odd, \(m=p-1,\ \Gamma=\mathbb Z/m,\ G=\mathbb F_p^\times\), fix a primitive multiplicative character \(\chi\), and set
\[
 g_c(i)=p^{-1/2}\sum_{t\in G}e_p(ct)\chi^i(t),\qquad
 \mathcal T_c(a,b,f)=\sum_{i,j\in\Gamma}g_c(i-j)a_i b_j f_{i+j}
                   \quad(c\in G).
\]
Use the three unitaries \(U\) from \(\Gamma\) to G with entries \(m^{-1/2}\chi^{\pm i}(z)\) and respective signs \(+,-,-\). All norms are counting. A **trace slot** means the function \(t_F\) of any complex \(F\in\mathscr C\) on \(\mathbf G_m\) as in [R92b §2](../../round92/lead/iteration.md), with a companion \(F^\dagger\in\mathscr C\) realizing the conjugate trace. Put \(K_F=\max(1,c(F),c(F^\dagger))\), using quantitative sheaf complexity. The slot includes \(p^{-1/2}\) times any ordinary weight-zero trace admitting a companion, by shift and twist (the common minus sign is immaterial), and also includes genuine punctual complexes.

For every fixed \(0<\eta<1/8\) there are \(\epsilon,\theta,\nu>0\) with the following property. Each counting unit-ball vector x in **each** leg has a replacement y in that ball satisfying simultaneously
\[
\begin{split}
  &\max(\|y\|_\infty,\|Uy\|_\infty)\le p^{-1/4-\theta},\\
  &|\langle y,\gamma\rangle|,\ |\langle Uy,\gamma'\rangle|\le p^{-\nu}
       \qquad\text{for all R91b good unit chirps in the indicated bases},\\
  &\boxed{\quad|\langle Uy,t_F\rangle|\ll K_F p^{-1/4+\eta}
                         \qquad\text{for every trace slot.}\quad}    \tag{1}
\end{split}
\]
Here chirps on G use discrete-log coordinates. A change in this one leg costs
\[
                \sup_{c,\ \text{other two unit-ball legs}}
                          |\mathcal T_c(\ldots,x-y,\ldots)|
                          \ll_\eta p^{1/4-\epsilon}.                \tag{2}
\]
Thus the three replacements can be made independently, with a total change of the same order. They are independent of c and the opposite vectors. In particular the full-square saving (some \(\gamma>0\) in \(\sup|\mathcal T_c|\ll p^{1/4-\gamma}\)) is equivalent to such a saving on the **single** restricted class (1), for any one fixed \(\eta\) in the given range.

For example, for any products W in [R92c (2)](../../round92/lead/transverse.md) of d Gauss factors with \(0<|k_\nu|\le K_0<p\), (1) implies
\[
             |\langle y,W/\sqrt m\rangle|
                           \ll C_{K_0}^{d} p^{-1/4+\eta}.            \tag{3}
\]
The complexity includes the translated, possibly inverted argument on G. This is uniform in all frequencies, multiplicative modulations, shifts, repetitions and cancellations. There is no union bound over the list of slots; for \(d=o(\log p)\) at fixed \(K_0\) the cost in (3) is \(p^{-1/4+\eta+o(1)}\).

## 2. A two-sided decomposition of one slot

Let \(V=U^*\). There are vectors \(P_F\) on G, \(Q_F\) on \(\Gamma\), and \(R_F\) on G with
\[
 t_F=P_F+UQ_F+R_F,\qquad
 \|P_F\|_1+\|Q_F\|_1\ll K_F,\qquad
 \|R_F\|_\infty+\|VR_F\|_\infty\ll K_F/\sqrt p .                   \tag{4}
\]
We do not assume the complex to be a lisse sheaf or a shifted middle extension. We use the complexity inequalities of [Sawin–Forey–Fresán–Kowalski, *Quantitative sheaf theory*, Theorem 6.8, Proposition 6.19, Proposition 7.5](https://arxiv.org/pdf/2101.00635#page=54) as in R92b/c. Total stalk Betti numbers, the generic rank of each ordinary cohomology sheaf, and total compact cohomology Betti numbers are \(O(K_F)\). This remains true after a Kummer twist, uniformly in its order: first restrict the standard Kummer sheaf of complexity one to the torus and tensor, treating the trivial twist separately.

Take \(P_F\) to be the trace of \(\mathcal H^0(F)\). It has 1-norm \(O(K_F)\): in the compact spectral sequence
\[
 E_2^{a,b}=H_c^a(U_{\rm geom},\mathcal H^b(F))\Longrightarrow H_c^{a+b}(U_{\rm geom},F)
\]
the term \((0,0)\) counts the sum of the geometric stalk dimensions of this punctual sheaf. It can lose dimension only to \((2,-1)\), of dimension at most the generic rank of \(\mathcal H^{-1}\) by the curve coinvariant formula. All dimensions surviving into the abutment sum to \(O(K_F)\). The strict negative weights now give \(\|t_F-P_F\|_\infty\ll K_F/\sqrt p\) by the total stalk bound.

For each index i use the compact trace formula twisted by the Kummer character with exponent \(\mp i\). This gives \((Vt_F)_i\) as the alternating Frobenius trace divided by \(\sqrt m\). Degree 1 is the highest possible degree, by the same spectral sequence and the finite support in degree zero. Let \(Q_F(i)\) be just this signed degree-one contribution. Its absolute value is bounded by \(\sqrt{p/m}\) times the dimension of that cohomology group. This dimension is at most the multiplicity in the geometric generic \(\mathcal H^{-1}(F)\) of the inverse Kummer character, by the \((2,-1)\) term. Indeed a quotient of dimension r with trivial action after twisting accounts for at least r copies of that constituent. Distinct indices give distinct geometric Kummer characters (use tame inertia at zero), so summing costs at most the one generic rank times \(\sqrt{p/m}\). Remaining degrees have weights \(\le0\), hence their supremum after division is \(O(K_F/\sqrt p)\). This argument uses Weil II in the same form as R92b.

Finally \(VP_F,UQ_F\) have sup norms \(O(K_F/\sqrt p)\) by flatness of U. This proves (4). One cannot simply skip either exception: a skyscraper has a unit point mass, while the constant sheaf shifted and twisted to weight \(-1\) gives one Mellin coordinate of order one.

For the functional (2), \(VR_F/K_F\) costs \(O(1)\), uniformly in the leg. Indeed \(Vt_F\) costs \(O(K_F)\) by the three substitutions of R92c §4 and its equation (1), which work for **any** trace slot. To subtract \(VP_F,Q_F\) use the one-coordinate bounds of six-axes §§2–3: the original slices have norm at most one, the transformed ones at most \(\sqrt2\), also for \(c\ne1\). The latter follows directly from the two-to-one squaring map. The result is a family of physical vectors
\[
                z_F=VR_F/K_F,\quad
                \|z_F\|_\infty+\|Uz_F\|_\infty\ll p^{-1/2}
\]
each inexpensive against every pair of opponents.

## 3. One projection rather than successive clipping

Denote the sparse-axis exponents of six-axes (2) by \(\rho,\gamma>0\); they hold for all c by separate unit modulations (translations in the transformed bases). Use \(\sigma>0\) in [R91b (2)](../../round91/lead/chirp.md). Put
\[
 q_*=p^{-1/4-\theta},\qquad u_*=p^{-\nu},\qquad v_*=p^{-1/4+\eta},
\]
taking \(2\theta<\min(\rho,\gamma/2),\ \nu<\min(\sigma/2,\gamma/2)\).
Project x in the real Euclidean metric onto the intersection of the coordinate and chirp disks in (1) and the disks \(|\langle y,z_F\rangle|\le v_*\). It suffices first to include any finite list of the last constraints. Zero is strictly feasible and \(\|y\|_2\le1\), \(\|x-y\|_2\le1\). By the finite active-normal argument of six-axes §4,
\[
 x-y=d+Ve+R+S,\qquad
 q_*(\|d\|_1+\|e\|_1)+u_*J+v_*I
       =\operatorname{Re}\langle y,x-y\rangle\le1/4 .                \tag{5}
\]
Here d,e are supported on the active coordinate sets in their respective bases, each of size \(\le q_*^{-2}\). R is a phased sum of the active unit chirps in the two bases of total coefficient mass J. S is a phased sum of active \(z_F\) of total coefficient mass I. In the last two sums the coefficients are those of the vectors themselves, not of unit vectors obtained by dividing them by their norms.

Thus \(\|R\|_2\le J\ll p^\nu\). Crucially, **on the support** of d,
\[
            \|S|_{\operatorname{supp}d}\|_2
                 \ll q_*^{-1} I p^{-1/2}\ll p^{\theta-\eta},
\]
and the same holds for \(US\) on the support of e. Restricting (5) first to one, then the other support, yields
\[
          \|d\|_2+\|e\|_2
             \ll 1+\frac1{\sqrt m q_*^2}+p^\nu+p^{\theta-\eta}
             \ll p^{2\theta}+p^\nu .
\]
In particular we have not charged \(p^{1/4-\eta}\) to the sparse vectors' 2-norms. Applying the sparse estimate to d and Ve, the good chirp bound to R and the end of §2 to S proves (2), with any
\(\epsilon<\min(\gamma-\max(2\theta,\nu),\sigma-\nu,\eta)\).

The last line of (1) follows by restoring the two 1-norm exceptions from (4), at cost \(O(K_F q_*)\). All constants are independent of the finite list. For fixed p, the closed sets of replacements satisfying (1) on finite lists, (2) with its uniform constant, and the unit-ball requirement have the finite intersection property in a compact ball. This proves simultaneous existence. Equivalently, take the projection on all the constraints at once as the limit of the finite projections, using uniqueness.

## 4. Limits in the matching application

For \(D(c)_{ji}=\sqrt p\,g_c(i-j)/m\), replacing just one physical input vector on the p-row, the r largest absolute changes to its matching sums cost \(O_\eta(p^{-1/4-\epsilon}\sqrt r)\) against an arbitrary opposite unit vector. This follows by testing the matching leg with the selected phases divided by \(\sqrt r\); (2) is uniform in that vector too. It is a power saving only up to \(r\le p^{1/2+\epsilon}\) as written, not on the full set of labels. This last range is not a claimed advance over R90. The actual reduction is (1)–(2), for the full-square exponent problem. Full simultaneous trace flatness is not a hypothesis verified for the raw prime inputs, and no sign or smallness of their remaining integrated interaction is inferred.
