# R82c · A one-sided true band inside the signed test

This is a paper calculation. It uses the analytic inputs already used by [R80](../../round80/lead/unweighted.md), not just the character moment. The moment gives the frequency localization; the numerical upper bound uses instead a different placement of the **first actual hit** on the opposite endpoint. No bound is being proved here for the whole signed discrepancy.

## 1. Statement and orientation

Keep the notation of [R82b §§1,4](signed-arcs.md), in particular \(P=1_{\mathbb P}\), \(L=\log X\), \(H=\mathfrak S_2X/L^2\), \([c,P]=H^{-1}\sum_{X<n\le2X}c(n)P(n+2)\). A band \(J=(l,h]\) below means the list
\[
 F_J(n)=1_{n=rs,\ r<s\ {\rm primes},\ u=\log_X r\in J}.
\]
For \(J=(.170,.206]\), we obtain
\[
 \limsup[F_J,P]<.765070412,\qquad
 \limsup\tfrac12\mathcal R_{F_J}<.264325221.                     \tag{1}
\]
Here \(\mathcal R\) is **the whole residual**, including the part on the complement of the selected arcs; the second inequality is not a bound on either integral separately. Every such n contributes \(+1/2\) to \(\lambda W_+\): the other prime exceeds \(X^{.46}\). The list is disjoint from the negative prime term, the balanced two-prime term and the rest of the half-weight term. The residual benchmark uses the actual band mass \(m_J=\log(h(1-l)/(l(1-h)))\), not the measure of a set of frequencies.

## 2. Subtract disjoint survivors on the opposite endpoint

Let \(a=.161\), \(Y_t(x)=1_{P^-(x)>X^t}\), and work at \(x=n+2\). For sufficiently large X,
\[
 P(x)\le Y_a(x)-
 \sum_{\substack{p\mid x,\ p\ {\rm prime}\\X^a<p\le X^{5/24}}}
       1_{P^-(x)\ge p}=Y_{5/24}(x).                              \tag{2}
\]
A repeated least prime is counted just once. We can drop any of the subtracted **true** terms and can bound each retained term from below separately. This does not compare two signed sieve polynomials pointwise.

For the first term apply the clipped [R80 upper expansion](../../round80/lead/clip.md), including exactly its four stored upper gains. It costs per unit of ordinary input mass at most
\[
       U=3.62656751-.033040937948637.
\]
The expansion acts on the right, with r a genuine medium Siegel–Walfisz axis in the left product and s the second genuine prime. This is the medium case in the proof of R80, not a long-axis extrapolation: \(2\sigma<u<1/3\) for small distribution margin \(\sigma\); the two endpoints use the same X. Every individual divisor label in this first expansion is \(<r\).

Write \(v=\log_X p\). For a retained term in (2) absorb p into the odd modulus and apply a **lower** Rosser test to absence of smaller prime divisors of x. Its residual level exponent is \(\rho\). The following two placements are available up to arbitrarily small fixed losses; only use a choice with \(\rho>2v\):
\[
\begin{array}{c|c|c}
\text{fixed slot}&\text{capacities }(x_1,x_2,x_3)&\rho\\ \hline
1\quad (v<u)&(v,.25,.375-u)&.625-u\\
3 &(u,\rho-u,v)&\min(1-u-2v,\ .4+.6u-.4v).
\end{array}                                                        \tag{3}
\]
Indeed, the limiting tests from [Pascadi v2, Prop. 4.4 (4.15)](https://arxiv.org/html/2505.00653v2#S4) here are
\(x_1\le u,\ 2u+x_2+2x_3\le1,\ 2u+5x_2+2x_3\le2\).
In the first row the last two are equalities. In the second row they are exactly the two displayed upper bounds for \(\rho\), and \(\rho-u>0\) since \(2v>u\). In both rows the two nonfixed slots sum to \(\rho\). This reuses the placements of [R71 §2](../../round71/lead/three-slots.md) but for one *real least* label and this smaller input axis; no assumption \(u>.279\) is used in these three size tests.

At compact strict cells lower the two free capacities by sufficiently large multiples of \(\sigma\), reduce the residual level accordingly, and reserve the small presieve modulus in slot 1 (in row 1 use \(v<u\)). A lower suffix of descending exponents \(v_i<v\) satisfies
\(\sum_{j<i} v_j+2v_i\le\rho_{\rm reduced}\):
the first step follows from the strict threshold, an even step from its cubic test, and an odd step after the first from the preceding even cubic. If neither remaining slot could hold the next prime its combined remaining capacity would be less than twice that exponent. Thus the two-bin greedy assignment works. As in [R2 §§2,4](../../round02/repository/pascadi-upper.md), decide placements on refined dyadic witnesses, separate the bounded list of order and size comparisons, then use the three separately bounded modulus coefficients. The strict room absorbs the dyadic factors. The modulus is of the form p times a product of smaller primes and the small presieve factor, not a primitive character of conductor p.

All these distributions are on \(n\equiv-2\) modulo odd moduli. Both input primes are odd, hence 2 is absent from the sieve, with its local contribution in \(\mathfrak S_2\). In the subtractions a label can now be as large as r. The actual class already implies coprimality. To remove the coprimality condition from its principal term, recombine on the true input: for each \(n=rs\) the cost is
\[
 \sum_{\substack{d\le X\\(d,n)>1}}\frac{\tau(d)^C}{\phi(d)}
      \ll_C L^{C'}(1/r+1/s)\ll_C L^{C'}X^{-.170}.
\]
Indeed split over \(r\mid d,\ s\mid d\), use \(\phi(ab)\ge\phi(a)\phi(b)\) and the fixed divisor moments. The descending suffix and the label p have bounded multiplicities at fixed choices. This is a power saving even after summing over inputs. Insert the exact small-prime indicator on the modulus side as in [CI §3](../../round20/sieve/CI-folded.md) and R80 §2: an unsigned large-list bound and presieve error \(O(\Delta_K\eta^{-4})\) suffice, with \(y=X^\eta,\ \eta=\sigma/K^2\). The extra mark ranges in a fixed compact interval and costs bounded harmonic mass. The order of limits is X first at fixed choices, then presieve accuracy, then removal of slack and boundary strips. The ordinary product density is \(du/(u(1-u))\) by PNT and partial summation. The sharp dyad may also be approached with smooth nonnegative bounds as in R80.

In the subtractions the fixed mark has principal factor \(1/(p-1)\), yielding \(dv/v\) after passage to the limit. The lower linear-sieve coefficient for the suffix is
\[
        G(\rho,v)=2\log(\rho/v-1)/\rho.
\]
Indeed \(2<\rho/v<3\) on the used cells, since \(\rho+v\le5/8,\ v>.161\). This is the lower profile of R71 §3 in the same normalization. Thus the improvement to U is obtained by integrating \(G\,dv/v\) over retained cells with the better single placement (3). No downstream gains from a different calculation are added to (2).

## 3. Directed certificate

Use \(R=20000,\ Q=10^{14}\), \(i/R<u\le(i+1)/R,\ (j-1)/R<v\le j/R\), \(3400\le i<4120,\ 3221\le j\le\lfloor5R/24\rfloor\). A whole-cell admissible limiting \(\rho\) is \(t/(5R)\), where
\[
 t=\max\left\{\min(5(R-i-1-2j),2R+3i-2j),\
              5(5R/8-i-1)\,1_{j\le i}\right\}.
\]
Use only \(t>10j\). The row with slot 1 is used only when all interior points have \(v<u\). Remove null boundaries before taking strict margins. On this range G increases in \(\rho\) (derivative sign \(s/(s-1)-\log(s-1)>0,\ s=\rho/v\)), decreases in v and the harmonic width is at least \(1/j\). With \(z=t-10j\), a lower discount on this cell is
\[
  Q^{-1}\left\lfloor \frac{20RQ}{jt}
                 \sum_{k=0}^4\frac{(z/t)^{2k+1}}{2k+1}\right\rfloor,
\]
by the positive series for the log. Let \(d_i\) be the sum in row i. Compare to the numerical benchmark
\(K_0=10/3-.090023419712347\) from [R76c](../../round76/correlation/cap.md). We do not need to assume its stated input range extends to .170. In every row \(K_0-U+d_i>0\); therefore
\[
 \limsup [F_J,P]\le K_0m_J-\Delta_J,\qquad
 \Delta_J=\sum_{lR\le i<hR}(K_0-U+d_i)\frac R{(i+1)(R-i)}.
\]
The factor is a lower bound for the ordinary input mass of the row. For the half residual the bound is \(((K_0-1)m_J-\Delta_J)/2\), with the **same** mass and positive coefficient. These are differences of limiting main terms, not subtractions of unrelated upper bounds.

Run **py -3 -B round82/lead/band.py** in the report directory, assertions on. The [script](band.py) uses integer floors and rational comparisons; the displayed floats in its output are not inputs. The only previously computed numerical inputs are R80's upper bound and clipped gain and the R76c reference price. Each row in the following table is separate; the last three rows are checks, not three additional disjoint gains.

| J | \(\max_i(U-d_i)<\) | \(\Delta_J>\) | \(\limsup[F_J,P]<\) | \(\limsup\mathcal R_{F_J}/2<\) |
|:--|--:|--:|--:|--:|
| (.170,.206] | 3.240038 | .001712824 | .765070412 | .264325221 |
| (.176,.179] | 3.231026 | .000257705 | .066389820 | .022920295 |
| (.200,.206] | 3.239678 | .000260146 | .120024712 | .041468822 |
| (.170,.200] | 3.240038 | .001452678 | .645045701 | .222856399 |

## 4. What is still needed

For the first row alone put \(f' = f-F_J/2\), using [R82b (8)](signed-arcs.md). By linearity, a sufficient **unproved** input is
\[
                            \liminf\mathcal R_{f'}\le .333424.
\]
It gives \(\liminf D_X\le -1+\tfrac12\log(839/161)+\tfrac12\log(54/46)+.333424+.264325221<.503323717\), and then \(\limsup B>.0000104\) by [R81 §3](../../round81/lead/bridge.md). This numerical reduction is not a claim that removing a band makes the remainder better behaved. The gain \(\Delta_J\) is only against the homogeneous band benchmark. It cannot be subtracted from a global product or ordinary-candidate estimate that did not book that band at \(K_0m_J\). The two large-conductor terms and the complementary full test of R82b remain unpaid.
