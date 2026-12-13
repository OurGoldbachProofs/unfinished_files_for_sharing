# R48b · Clip the microscopic score at its live macro-column fraction

**Result.** In the one-pool variance step, assuming the inputs in §1, it suffices that
\[
             n\ge K+1,\qquad n\ge \frac{20}{7}(K-1).                    \tag{1}
\]
This uses the small-\(\gamma\) [spectral rectangle estimate](../../round46/repository/spectral-micro.md), not the larger explicit multiplier exponent in [reciprocal](../../round46/repository/reciprocal.md). The finite calculation below has an exact rational [certificate](conditional_cap.py). No assumption on the signs of actual primes beyond those analytic inputs is made. As before the two signs use different replacement primes, not simultaneous shifts at one input.

## 1. Inputs and normalization

Use the two-by-two experiment in [R45 one-pool §§2–3](../../round45/lead/one-pool.md) and the [R46 orthogonal decomposition](../../round46/repository/low-omega.md). Work at fixed n. Let \(k=2/d,\ d=5/8-2\eta\) for small fixed \(\eta>0\); let \(D=1/(1+\gamma)\) where the auxiliary power \(\gamma\) is sufficiently small after \(\eta\), or zero with that factor omitted. Take \(F\) to be the long-prime average of the hit indicator multiplied by \(L/S_W\). Put \(f=F/k,\ \mu=D/k\). All four legal rectangles are normalized with the same \(L=\log X\); replacing \(\log(XY_i)\) by L changes the estimates by \(o(1)\). We require:

* For each fixed class vector, \(0\le F\le4+o(1)\) and averaging F over any K micro axes gives \(D+o_{L^2}(1)\) in the other coordinates, including the auxiliary factor. In an experiment stratified by the complete vector of small interval indices, these hypotheses may instead hold in integrated squared mean over the strata, with the classes and i still uniform and the axes independent **conditionally** in each stratum.
* For each realization of i and all other labels (including the stratum if used), forms on the two remaining prime pools, normalized by \(L/(kS_W)\), have mass at most \(ab+1/(R_0-2)+o(1)\) for **arbitrary** subsets of relative sizes a and b. This is the conclusion of spectral-micro §3 for the widths specified there, with the same proof for fixed inverse-log widths at least \(1/\log(XY_i)\) as in [strict-micro](../../round45/lead/strict-micro.md). The uniform degree second moment bound \(C_0\) of one-pool §3 is also used. No pointwise degree bound in the reverse direction is needed.

Expectations are over all samples (i, outside labels and classes), and also over a uniform rectangle when there is no subscript j. In one sample write \(f_j(p)\) for f as a function of the opened micro prime in rectangle j, and \(z_j=\mathbb E_p f_j(p)\). The inputs give \(\mathbb E z=\mu+o(1)\). By (1) and orthogonality, with \(R=7/20\),
\[
       \mathbb E z^2\ \le\ (1-R)\mu^2+R\,\mathbb E f^2+o(1).           \tag{2}
\]
Indeed average over i after expanding at fixed classes and outside parameters. All components omitting at least K coordinates have integrated squared norm \(o(1)\) by the first input and finite union over K-sets; a remaining component survives fraction at most \((K-1)/n\) of the projections. The same argument integrates over strata. Increasing this fraction to R only weakens the variance bound, without replacing the coefficient of \(\mu^2\) separately.

## 2. Conditional second moment in one column

Assume for contradiction that at most a fraction \(\lambda\) of samples have any vertex cell with fraction \(>\lambda^2/C_0\) of vertices meeting both normalized degree thresholds \(\lambda\), for a small fixed \(\lambda>0\). On each nonexceptional sample color each vertex by its higher degree, assigning ties in either direction. For one legal rectangle loss at a wrong-colored endpoint is at most \(2\lambda\) by Cauchy on the exception and the degree threshold elsewhere, exactly as in one-pool. This remains true in f normalization since \(k>1\).

Write the micro classes as rows and the macro classes as columns. In a fixed column the signs alternate, so the fractions colored correctly for the two rows are complementary. Denote the macro fractions, read across rows, by
\[
                   y=(u,v,1-u,1-v).
\]
Likewise the two micro fractions within a row are complementary; write these as \(x=(a,1-a,b,1-b)\). With \(\epsilon=4\lambda+1/(R_0-2)+o(1)\), where the last term is a uniform nonnegative error, one has
\[
             z_j\le x_jy_j+\epsilon,\qquad
             \mathbb E_p (f_j(p)-y_j)_+\le\epsilon.                    \tag{3}
\]
For the first inequality restrict both ends to the required colors. For the **second** take as micro selector all p with \(f_j(p)>y_j\), and on the macro side take the correctly colored primes of fraction \(y_j\). Wrong macro endpoints cost at most \(2\lambda\) in the whole rectangle, hence also on this selected subset. Subtract \(y_j\) times the relative size of the selected micro set. The arbitrary-selector bound is uniform, and the two sets are now fixed given the sample. This is stronger than clipping only at 1 and is not a claim that \(f_j\le y_j\) pointwise.

By the uniform full bound on f,
\[
                 \mathbb E_p f_j^2\le y_jz_j+O(\epsilon).
\]
Set \(q_j=(z_j-\epsilon)_+\) off the exceptional samples, zero on the rest; choose arbitrary legal capacities on exceptional samples. Then \(q_j\le x_jy_j\), and the first and second moments of q and z differ by \(O(\epsilon+\lambda)\). The same holds for mixed first moments against any bounded multiplier. After inserting in (2), for \(C=11/10\) we obtain
\[
 \mathbb E_{\rm samples}\sum_{j=1}^4
       (q_j^2-Ry_jq_j-Cq_j)
 \ \le\ 4\big((1-R)\mu^2-C\mu\big)
          +O(\lambda+1/(R_0-2))+o(1).                               \tag{4}
\]
All implicit constants in this last tolerance may be taken bounded as \(\eta,\gamma\downarrow0\); \(C_0\) appears only in the fraction defining the exception. In particular the estimate uses the actual conditional full-score second moment, not the square of its mean.

## 3. Four-capacity calculation

For any \(u,v,a,b\in[0,1]\), \(0\le q_j\le x_j y_j\) as above, and \(\mu_0=5/16\), we have
\[
     \sum_j(q_j^2-Ry_jq_j-Cq_j)
       >4((1-R)\mu_0^2-C\mu_0)+1/1000.                              \tag{5}
\]
To verify this claim, minimize in each row for fixed macro fractions u and v. Their joint feasible set is \(q_1/u+q_2/v\le1\) in the first quadrant, interpreting a zero denominator as forcing the corresponding q to vanish. For both denominators positive the unconstrained quadratic minimizer has ratio sum \(R+C(1/u+1/v)/2>1\); hence the constrained minimizer lies on the oblique edge. This also follows by increasing a coordinate if the ratio sum is less than 1 and some coordinate is below its scalar minimizer. Thus we may take \(q_1=u(1/2+t),q_2=v(1/2-t)\), \(|t|\le1/2\). If either denominator is zero this same parametrization already covers the whole feasible segment. The row minimum is
\[
 \frac{1-2R}{4}A-\frac C2 s-
   \max_{0\le t\le1/2}(Bt-At^2),\qquad
 s=u+v,\ \delta=|u-v|,\ A=\frac{s^2+\delta^2}{2},\
 B=\delta\left|C-(1-R)s\right|.                                    \tag{6}
\]
The other row replaces s by \(2-s\), leaving \(\delta\) unchanged. Interchanging the rows if necessary, \(0\le\delta\le s\le1\).

The script [conditional_cap.py](conditional_cap.py) subdivides this triangle by dyadic boxes. It keeps the sum of the two linear terms in (6) exactly \(-C\), bounds the remaining positive coefficient of A by its lower endpoint, and upper-bounds the rebate using the lower endpoint of A and the upper bound for B on each box. The rebate is \(B/2-A/4\) for \(B\ge A\) (including \(A=0\)) and \(B^2/(4A)\) otherwise. All operations are rational. Boxes with lower \(\delta\) above upper s are skipped. The check terminates in 664 retained boxes, depth at most 11, and gives a lower bound for the difference from \(4((1-R)\mu_0^2-C\mu_0)\) of
\[
                    1106093737853/1104271743385600>1/1000 .
\]
Since \(\mu\to\mu_0\) as \(\eta,\gamma\to0\), choose first \(\eta\) small, then \(\gamma\) small enough to keep the spectral margin and to make the change to the right side of (5) less than half this slack. Next choose \(R_0\) large, then \(\lambda\) small, finally X large. Equations (4) and (5) contradict one another. This gives a positive fraction of samples and a positive fraction of vertices in one cell with both target scores. Extraction is as in one-pool §4.

## 4. Optional fixed-cell application

For a concrete application independent of any linked-cell gain, take \(K\ge 100000\) fixed, \(n=\lfloor20K/7\rfloor\), \(\alpha=.00005,\ \beta=.20\). Use [sparse-gains §§1–4](sparse-gains.md) with \(j=.98,\ r=.986,\ b=.2001,\ E_*=.389K,\ D_*=.191K\). Slope-net has \(2E_*<(.98-.2001)K-.986\), and \(E_*-2D_*=.007K\). In the tuple comparison the exponent is at most
\[
            8.4+(.2001\cdot13/14-.191)K<8.4-.0051K.
\]
The other width hypotheses hold, and (1) follows by rounding. This gives actual inputs and shifted prime outputs in the common relative width \((\log Z_0)^{-.20}\) of the [R47 fixed-width construction](../../round47/lead/fixed-width.md), for this choice of n, with its \(J_0\) exponent replaced by \(\alpha\) and its multiplier size exponent by some sufficiently small fixed positive number. Here \(Z_0\) denotes the final interval center, not the roughness cutoff. The improvement in (1) concerns the ratio to K; this illustration does not assert that a fixed preassigned multiplier is admissible.
