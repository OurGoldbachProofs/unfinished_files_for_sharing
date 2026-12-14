# R91a · An operator exceptional set for translates of an arbitrary double mask

**Main point.** Two unrelated arbitrary sparse lists at one prime, not merely ordered intervals, can be used **outside a set of at most \(p^{1/2-\delta}\) relative translations**. This is a saving compared to the *natural list size*, not only to the p-sized space of translations. All exceptional translations can be fixed before seeing either vector. We use the complete h-range of [R90s (1)](../../round90/sieve/discriminant.md); the estimate for a preselected small-doubling h-window alone would not justify it. No claim on a prescribed possibly exceptional translation, or on the full shifted-prime remainder, is made.

## 1. Translation theorem, with arbitrary fixed edge weights

For an odd prime p write \(m=p-1,\ \Gamma=\mathbb Z/m,\ g(t)=p^{-1/2}\sum_{x\ne0}e_p(x)\chi^t(x)\) where \(\chi\) generates the multiplicative characters. Set \(N=\sqrt p\). Use counting norms; columns have index i and rows j. Let
\[
  K_\rho(j,i)=\frac{\sqrt p}{m}g(i-j+\rho)c_{ji},\quad |c_{ji}|\le1.
\]
Let \(E=\operatorname{supp}c\). There are absolute \(\kappa,\delta>0\) such that, for p sufficiently large, the conditions
\[
  |E|\le p^{1+\kappa},\quad E\subseteq\{(j,i): Ai+Bj\in S\},\quad
  |S|\le Np^\kappa,\quad \gcd(A,m),\gcd(B,m)\le p^\kappa                  \tag{1}
\]
imply
\[
 \boxed{\qquad
   \#\{\rho:\|K_\rho\|_{\rm op}>p^{-\delta}\}\le N p^{-\delta}.
 \qquad}                                                               \tag{2}
\]
There is **no gcd condition on \(A+B\)** in (2) itself. Only the extra sparsity \(|E|\le p^{1+\kappa}\) permits arbitrary fixed phases per edge here. The coefficients must be common to the translates, up to separate row and column unit phases, which leave norms unchanged. The supremum in the operator norm already permits different optimizing vectors on different translates. A nonzero additive Gauss frequency may vary with the translate, as it adds only separated phases.

**Proof.** If false, there is a sequence \(p\to\infty\) with the losses in (1) being \(p^{o(1)}\) and a set \(\mathcal B\) of at least \(N p^{-o(1)}\) translations on which the norms are \(\ge p^{-o(1)}\). Use scalar unit extremizers \(a_\rho,b_\rho\), with the scalar made real and positive by a common phase for each \(\rho\in\mathcal B\). The maximum row and column degrees are \(\le Np^{o(1)}\) since the number of lifts in each congruence is bounded by the relevant gcd.

First restrict to common column and row sets \(I_0,J_0\) of size \(\le Np^{o(1)}\). Indeed remove vertices of degree below \(N p^{-\epsilon}\), with \(\epsilon\to0\) sufficiently slowly to dominate the preceding losses: the Schur cost for each removed side is at most \(p^{-\epsilon/2+o(\epsilon)}\). The remaining vertex counts follow from the edge bound in (1). Also remove vector entries with squared modulus \(>N^{-1}p^{\epsilon'}\) for a sufficiently slowly decreasing \(\epsilon'\). This last removal can depend on \(\rho\); each side costs at most
\[
 O\left((N p^{-\epsilon'}\cdot N p^{o(\epsilon')}/p)^{1/2}\right)
\]
by the Hilbert–Schmidt bound. Formally one may take \(\epsilon=\epsilon'=\sqrt{\Delta_p}\), where \(\Delta_p\to0\) bounds the initial exponent losses and is at least \(1/\sqrt{\log p}\). Denote the unrenormalized vectors by the same letters.

Put
\[
  H_{ji}=\mathbb E_{\rho\in\mathcal B}
              g(i-j+\rho)a_\rho(i)\overline{b_\rho(j)} .
\]
We have \(\max|H_{ji}|\le N^{-1}p^{o(1)}\), and \(\sum_{(j,i)\in E}|H_{ji}|\ge Np^{-o(1)}\), since **the same** c occurs before averaging. Thus there is a subset \(E'\) of at least \(N^2p^{-o(1)}\) edges on which \(|H_{ji}|\ge N^{-1}p^{-o(1)}\): discard those below half the actual average over E. It stays inside \(J_0\times I_0\).

## 2. Getting common small-difference axes

We prove there exist \(I\subseteq I_0,\ J\subseteq J_0\), each of size \(Np^{o(1)}\), such that
\[
   |I-I|,|J-J|\le Np^{o(1)},\qquad
              \sum_{i\in I,j\in J}|H_{ji}|^2\ge p^{-o(1)}.              \tag{3}
\]
Only one slant is needed. For any \(I',J'\) carrying \(\ge N^2p^{-o(1)}\) of these edges, put \(D=AI', F=BJ'\). Then
\[
   \sum_{s\in S}(1_D*1_F)(s)\ge N^2p^{-o(1)}
\]
since there are at most \(p^{o(1)}\) lifts for the pair. Cauchy in s and then in additive Fourier space give
\(\min(E_2(D),E_2(F))\ge N^3p^{-o(1)}\), where \(E_2\) denotes the additive energy: the mixed squared norm is \(\ge N^3p^{-o(1)}\), at most the geometric mean of the two energies, each at most \(N^3p^{o(1)}\). Each of D and F therefore has a subset of size \(N p^{-o(1)}\) and difference-set size \(\le Np^{o(1)}\) by the symmetric-probability BSG calculation of [R90b §2](../../round90/literature/four-trace.md), in additive notation. Taking the full preimage inside the original axis preserves these bounds up to the gcd factor.

To keep the edges, first take \(I'\) to be the columns of \(E'\) of degree at least \(|E'|/(2|I_0|)\), with \(J'=J_0\). Select only the extracted input set I. Its full degrees give \(\ge N^2p^{-o(1)}\) edges between I and \(J_0\). Now keep I and restrict \(J_0\) to rows with at least half the new average degree, and extract the output set J. This preserves the same lower order of magnitude in edges **between** I and J. The lower bound defining \(E'\) proves (3). No restriction of an originally signed operator to an arbitrarily selected subgraph was used.

## 3. Freeze one translation, sum all the others

Expand the **full rectangle** on the left of (3). Each diagonal \(\rho=\rho'\) contributes at most 1 before averaging. At distinct \(\rho,\rho'\), let \(h=\rho'-\rho\) and
\[
      (M_h)_{j,k}=p^{-1/2}g(k-j)\overline{g(k-j+h)} .
\]
The inner scalar has absolute value at most
\[
   \sqrt p\,
   \|a_\rho\overline{a_{\rho'}}\|_2
   \|b_\rho\overline{b_{\rho'}}\|_2
             \|1_J M_h 1_{I+\rho}\|_{\rm op}
    \le p^{o(1)}\|1_J M_h 1_{I+\rho}\|_{\rm op}.                       \tag{4}
\]
The change from i to \(k=i+\rho\) is an exact permutation. Its support \(I+\rho\) has the same size and difference bound as I. Now **fix** \(\rho\); the inner translations give different nonzero h. [R90s (1)](../../round90/sieve/discriminant.md) gives, with an absolute \(\delta_6>0\),
\[
       \sum_{h\ne0}\|1_J M_h 1_{I+\rho}\|_{S_6}^6\le Np^{-\delta_6}.
\]
Consequently the average of (4) over \(\rho'\in\mathcal B\setminus\{\rho\}\), normalized by \(|\mathcal B|\), is at most \(p^{o(1)}(Np^{-\delta_6}/|\mathcal B|)^{1/6}\). This and the diagonal \(1/|\mathcal B|\) contradict (3). In particular no assumption on the difference set of \(\mathcal B\) was necessary. This proves (2).

## 4. Two arbitrary lists and their exact union

Take \(s=Ai+Bj,\ t=Ci+Dj\), and two arbitrary prescribed lists \(S,T\subseteq\Gamma\). Suppose
\[
 \max_{x=A,B,C,D,A+B,C+D,AD-BC}\gcd(x,m)\le p^\nu,\qquad
 |S|,|T|\le Np^\nu .
\]
For sufficiently small absolute \(\nu>0\), there exists \(\gamma>0\) such that for all but \(\le Np^{-\gamma}\) choices of \(\tau\in\Gamma\) each of the following has operator norm \(\le p^{-\gamma}\), with \(\mathcal D_{ji}=\sqrt p\,g(i-j)/m\):
\[
   \mathcal D\,\odot\,1_{\{s\in S,\ t+\tau\in T\}},\qquad
   \mathcal D\,\odot\,1_{\{s\in S\ {\rm or}\ t+\tau\in T\}}.                \tag{5}
\]
The exceptional set may depend on S,T and the slopes, but not on the vectors. For the intersection we can use any fixed scalar coefficients of modulus at most 1 depending on \((s,t+\tau)\); for the union one may put fixed coefficients on the two individual lists and a fixed choice of overlap correction. They must be fixed across translations. Here \(\odot\) is entrywise multiplication.

Indeed the homomorphism \((i,j)\mapsto(s,t)\) has kernel and cokernel of size at most \(\gcd(AD-BC,m)^2\), by the adjugate and equal group sizes. Split the translations into at most \(p^{2\nu}\) classes modulo its image on the second axis, and fix one representative \(\tau_0\) per class. For each \(\tau\) in its class choose \((i_\tau,j_\tau)\) with \(Ai_\tau+Bj_\tau=0,\ Ci_\tau+Dj_\tau=\tau-\tau_0\). Change indices to \(i+i_\tau,j+j_\tau\); then the labels in (5) are exactly the fixed ones \(s,t+\tau_0\) on the new variables. Only the Gauss index changes, by \(\rho=j_\tau-i_\tau\). Given \(\rho\), \((A+B)i_\tau=-B\rho\) has at most \(p^\nu\) choices, hence at most \(p^\nu\) original translations. Each representative graph has at most \(p^{1+4\nu}\) edges, so (2) applies as soon as \(4\nu\le\kappa\). The bad count after all classes is at most \(N p^{-\delta+3\nu}\). For the union apply [R90 (1)](../../round90/lead/bare.md) to the two individual masks, subtract the intersection exactly and shrink the exponent. Choose \(\nu\) smaller than the R90 exponent, \(\kappa/4\), and \(\delta/6\).

At every prime of [R90 §2](../../round90/lead/bare.md), with fixed lists, choosing any nonexceptional translate in (5) costs \(o(X)\) in the signed log-weighted sum, i.e. \(o(H)\) in counts. This is the identical complete-row first-hit norm argument at those primes. For this version there is **no** absolute value per adaptive matching after the shift: only the norm of the chosen operator is used. Old separated unit phases preserve it, and on forced coordinates one uses the old absolute allowance. A prescribed translation, notably zero, might be exceptional. If a contiguous range of more than \(Np^{-\gamma}\) possible translations is allowed, one is good, but returning from this translated graph to the original one costs an unproved boundary estimate for arbitrary T.

## 5. A separate fixed-vector inequality with adaptive labels

Without a determinant condition there is a different statement allowing arbitrary matching phases **after** translation, for two fixed unit-ball Hilbert-valued vectors a,b. Use only the first slant's hypotheses in [R90 (1)](../../round90/lead/bare.md). For any additional forms \(t_j=C_j i+D_j j'\) (here \(j'\) is the row index), fixed functions \(v_j\) of modulus \(\le1\) on \(\Gamma\), and independent translation coordinates \(\tau_j\), set
\[
 Z_s(\boldsymbol\tau)=
    \sum_{Ai+Bj'=s}\mathcal D_{j'i}\langle a_i,b_{j'}\rangle
                                \prod_j v_j(t_j+\tau_j).
\]
For sufficiently small first-slant exponent and some \(\gamma'>0\),
\[
 \boxed{\quad
 \sum_{\boldsymbol\tau}\left(\sum_{s\in S}|Z_s(\boldsymbol\tau)|\right)^2
            \ll p^{-\gamma'}\prod_j \|v_j\|_2^2 .\quad}                  \tag{6}
\]
Expand the v's in characters. At each frequency tuple, the modulation is a product of separate phases on i and \(j'\). Thus for the unweighted matching scalars of the modulated vectors, R90 bounds the sum on S by \(p^{-\gamma_0}\); each one is bounded by \(O(p^{-1/2+\nu})\) via the two gcds and Cauchy on its edges. By Parseval in the independent translations, the sum of squares on S over all translates is at most \(O(p^{-1/2+\nu-\gamma_0})\prod_j\|v_j\|_2^2\). Cauchy on S gives (6) for \(2\nu<\gamma_0\). For indicator functions the exceptional count at a small power threshold is therefore controlled by \(\prod_j |T_j|\) times a negative power, not by the full number of translation tuples. This statement neither chooses the vectors after the translations nor requires a priori short second lists.
