# R67b · A separated two-step collision by short-modulus differencing

**Status.** Internal paper argument, not formalized. This concerns the *single* full-versus-empty change in the proof variant of [Hughes §§5–8](https://arxiv.org/html/2612.15815v1#S7). It gives no estimate on the double-full block. It supplements [two-step §§2–5](../repository/two-step.md), treating precisely its excluded, disjoint-omission case. Letters a and b follow that note, not the reversed convention of the cycle filter.

## 1. A rare second transfer, even with adversarial labels

Let \(5\le K\le11\). For sufficiently large \(Y\), the slot scales have product Y, and every individual slot prime lies in \([Y^{.03},Y^{.27}]\). In particular this holds in the near-equal boxes of interest. Take \(L=\log x,\ J=\lfloor L^{.98}\rfloor,\ B=K\lceil L^{.986}\rceil\); the application below assumes \(Y\ge L^{10^{15}}\), with the existing upper cutoff and first-goodness requirements. Denote \(\eta=10^{-10}\). Require, for every omission product D at the initial state with slope v,
\[
             \|Dv h\|\ge Y^{-\eta}/h,\qquad 1\le h\le Y.             \tag{1}
\]
This is an **additional** test, stronger than [two-step, (2)](../repository/two-step.md) at these parameters. It costs \(O_K((J+1)^K Y^{-\eta}\log(2Y))\) to the failed-slope measure, with logarithmic boundary complexity \(O_K((1+J)\log Y)\). It need not replace the other tests. The fixed-power applications can increase the lower exponent if needed elsewhere; the negligible state losses here are for the cutoffs and precision in [small-balanced §2](../../round66/lead/small-balanced.md).

Fix the starting state, frame, and first omission b. Write \(D=Ho\), where o is the **entire** tuple of second omissions, all belonging to D. The first inserted tuple a is fresh and disjoint from all these sets. The second insertion \(b'\) from the excited set enlarged by b has all its lines prescribed, independently of a. Thus \(o,b'\) are coprime squarefree, \(a\) is coprime to \(ob'\), and all of \(a,b,o,b'\asymp_K Y\). We claim: **for each** \(o,b'\) and each prescription, the number of possible a allowing such a two-step path is
\[
                          O_K(Y^{1-10^{-9}}).                         \tag{2}
\]
There is no union over prescriptions inside (1).

Indeed specialize [two-step, (4)–(5)](../repository/two-step.md) to \(A=1,\ c=a\), putting \(x_1=b-a,\ w_1=1+u\). In the basis of the initial primitive position z and \(w_z\), the two positions have coordinates \((l,Dx_1)\), \((w_1,Hy)\). Therefore
\[
 ly-o x_1 w_1=(o-b')a,\qquad
 |x_1|\ll_K Y,\quad |l+Dv x_1|\ll1,\quad |y|\ll_K Y^2,\quad
 |o w_1+Dv y|\ll_K Y .                                               \tag{3}
\]
The first position is primitive, so \((l,x_1)=1\). Modulo each prime of \(M=ob'\) the pair \((y,o w_1)\) is constrained to a line through zero: the second coordinate is zero modulo primes of o, and the specified projective line at primes of \(b'\) transfers by an invertible change of basis since \(H,o\) are units there. The right side of the determinant equation is a unit at **all** these primes. This also handles line labels at infinity. We count even when no other position restrictions are imposed.

## 2. Two coordinates and a small CRT arc

Choose a unimodular integer matrix \(Q=\left(\begin{smallmatrix}A&B'\\ C&D'\end{smallmatrix}\right)\) with determinant 1 such that, for \(\theta=Dv\),
\[
 |A|,|B'|\ll Y^{1/2+\eta},\qquad
 |C+\theta A|,|D'+\theta B'|\ll Y^{-1/2+\eta}.
\]
Indeed the lattice \((Y^{-1/2}a_0,Y^{1/2}(a_1+\theta a_0))\) for integer \(a_0,a_1\) has determinant 1 and shortest nonzero vector of length \(\gg Y^{-\eta/2}\) by (1), with the cases \(a_0=0\) and \(|a_0|>Y\) immediate. Take a shortest vector (bounded in length by the elementary area bound) and a complementary basis vector reduced along it. This avoids any lower bound on \(\theta\) itself.

Put \(g=o-b'\ne0,\ c=gb\), and define integers by
\[
 (x_1,l)^t=Q(m,n)^t,\qquad
 (y,o w_1)^t=Q(t-g B',s+g A)^t .
\]
The second translation just adds \((0,g)\) in the original coordinates. Thus (3) gives
\[
 nt-ms=c,\quad(m,n)=1,\quad
 |m|,|n|\le N,\quad |t|,|s|\ll_K Y^{3/2+\eta},\qquad
 N=\lceil C_K Y^{1/2+\eta}\rceil                                  \tag{4}
\]
for a sufficiently large fixed \(C_K\), by the displayed basis bounds and the inverse matrix. The signs follow by computing \(l y-x_1 o w_1=nt-ms-g x_1\). Discard all pairs with \(|n|<Y^{.49}\) or \((n,M)>1\), costing \(O_K(NY^{.49}+N^2Y^{-.03})\), since M is a product of \(2K\) large primes.


Fix one of the remaining n and put \(n_0=|n|\). For each \(p\mid M\) write the prescribed line as
\(\alpha_p y+\beta_p o w_1=0\bmod p\), put \(r=\alpha_p A+\beta_p C,\ r'=\alpha_p B'+\beta_p D'\), and use (4) to eliminate t. Then
\[
              (rm+r'n)s=-\beta_p g n-r c\bmod p.
\]
Here \(rm+r'n\) cannot vanish on a solution: this would put \((x_1,l)\) on the line of \((y,o w_1)\), contradicting the unit determinant. Thus \(s\bmod p\) is a function of \(m\bmod p\); extend it arbitrarily to excluded residues. Moreover \(s=-c\bar m\bmod n_0\). The CRT and the small size of s give
\[
 \left\|-\frac{c\overline M\overline m}{n_0}
          +\sum_{p\mid M}\frac{F_{p,n}(m)}p\right\|
   \ll_K \frac{Y^{1.5+\eta}}{n_0 M}\ll_K Y^{-.98},                   \tag{5}
\]
where each \(F_{p,n}\) is p-periodic and incorporates the CRT inverse at p.

Apply the nonnegative kernel \(|D_0^{-1}\sum_{j=1}^{D_0} e(jv)|^2\) to the circle variable in (5), \(D_0=\lfloor Y^{.005}\rfloor\). This is at least \(1/4\) on (5), has mean \(1/D_0\), and its Fourier coefficients have sum of absolute values 1. Thus the mean costs \(O_K(N^2Y^{-.005})\). For the remaining frequencies it suffices to prove, for \(0<|k|\le D_0\),
\[
 \sum_n |S_n|\ll_K N^2Y^{-2\cdot10^{-9}},\qquad
 S_n=\sum_{|m|\le N}f_n(m)\prod_{p\mid M}g_{p,n}(m),\qquad
 f_n(m)=1_{(m,n_0)=1}\,e_{n_0}(-k c\bar M\bar m),                    \tag{6}
\]
where the n-sum retains the above restrictions, \(e_a(v)=e^{2\pi i v/a}\) and the \(g_{p,n}\) are **arbitrary** 1-bounded p-periodic functions. In (5) these functions are \(e_p(k F_{p,n})\). We count \((m,n)\), which determine a, not all possible second positions.

## 3. Removing all the label moduli before completion

Write \(M=\prod_{i=1}^d p_i,\ d=2K\le22,\ H_0=\lfloor Y^{.12}\rfloor\), so \(H_0p_i\le Y^{.39}\ll N\). Difference in m one modulus at a time. With \(\mathcal C\) complex conjugation, this gives
\[
 \left(\frac{\sum_n |S_n|}{N^2}\right)^{2^d}
 \ll_K \frac1{H_0}
 +\frac1{N^2 H_0^d}\!
  \sum_{1\le h_i\le H_0}\sum_n
  \left|\sum_{m\in I_{\bf h}}
   \prod_{\omega\in\{0,1\}^d}\mathcal C^{|\omega|}
    f_n\left(m+\sum_i\omega_i h_i p_i\right)\right|.                \tag{7}
\]
Indeed, at step i average the translated summands over all shifts \(p_i u,\ 1\le u\le H_0\), including translated interval indicators. The factor of period \(p_i\) is common. Cauchy on the enlarged interval of length \(O_K(N)\) removes it; expanding the squared sum, the diagonal divided by \(N^2\) costs \(O_K(1/H_0)\), and each nonzero absolute difference \(h_i\) has coefficient at most \(2/H_0\) in the average of the new normalized correlations. Translating back leaves intersections of intervals, still intervals of length \(O_K(N)\). Jensen over n and all prior shifts iterates this estimate; all constants depend at most on K. In particular no Fourier completion of length M occurs.

Exclude tuples with
\[
 T({\bf h})=\prod_{\delta\in\{-1,0,1\}^d\setminus\{0\}}
                           \left(\sum_i\delta_i h_i p_i\right)=0 ,
\]
cost \(O_K(1/H_0)\) on the right of (7), by fixing all but one coordinate in each linear equation. For every remaining tuple \(0<|kcT|\le Y^{O_K(1)}\). Exclude n with
\[
 (n_0,kcT)>Y^{.04}\qquad\text{or}\qquad
 \prod_{p^a\parallel n_0,\ a\ge2} p^a>Y^{.04}.
\]
The first exceptional set has size \(O_K(NY^{-.04+o(1)})\), summing over divisors of \(kcT\). The second has size \(O(NY^{-.02})\): every squarefull number is \(a^2b^3\), with at most \(O(\sqrt u)\) such numbers up to u, hence their reciprocal tail above u is \(O(u^{-1/2})\). For the remaining n the product of good primes is
\[
         n_g=\prod_{p\parallel n_0,\ p\nmid kcT} p
             \ge Y^{.49-.08}=Y^{.41}.
\]

Complete the inner interval in (7) only modulo \(n_0\). On each good prime, the complete sum at each Fourier frequency has a linear term and \(2^d\) distinct simple reciprocal poles with nonzero numerators, including a pole at zero. Its absolute value is \(O_K(\sqrt p)\) by the classical Weil bound, in the form of [Maier–Rassias, Lemma 3.1, p.526](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8FCB735178F5389D7AB6385677B7711E/S0008439519000602a.pdf/cotangent-sums-related-to-the-riemann-hypothesis-for-various-shifts-of-the-argument.pdf#page=5), with distinctness and nonvanishing **modulo p**. For the other prime powers use the trivial bound. Thus CRT and the geometric-progression bound for the interval give
\[
 \ll_K \big(N/n_0+\log(2n_0)\big)n_0 n_g^{-1/2} C_K^{\omega(n_0)}
 \le N Y^{-.205+o(1)}.
\]
Together the right side in (7) is \(O_K(Y^{-.019})\). Since \(.019/2^{22}>4\cdot10^{-9}\), this proves (6) with room to spare. In (4) we lose \(Y^{2\eta}\) compared to Y, where \(2\eta=2\cdot10^{-10}\); the exclusions, mean, and (6) prove (2).

## 4. Schur interface

In the raw full-versus-empty block, mark an edge bad if at the fully excited endpoint there exists another raw transfer with a different pair of transferred tuples leading back to the opposite side. This split lives **only in the line-frame argument**, not as a new arithmetic path condition. Viewed from the empty-choice side at fixed b, the case of a shared prime in the omissions was handled in [two-step §§2–4](../repository/two-step.md), at cost \(O_K(Y P_*^{-1/3})\) per prescription with \(P_*=\min_i P_i\). That argument only needs \(\log Y=O_K(\log P_*)\) for its divisor bound. If no omitted prime is shared, apply (2). For each a there are boundedly many intermediate positions, and its weight is \(O_K(1/(VY))\), \(V=\prod_i V_i,\ V_i\ge L^{-.001}\). With the \(O_K((J+1)^K(B+K)^K)\) choices of the second prescription this bounds the empty-side bad Schur mass by
\[
 O_K\left(V^{-1}(J+1)^K(B+K)^K
                     \big(Y^{-10^{-9}}+P_*^{-1/3}\big)\right).
\]
The other mass is trivially \(O_K(B^K/V)\). Thus the bad norm is negligible. The full side of the good part permits at most **one** pair of transferred tuples, still allowing a bounded number of positions. Applying the same Schur accounting as [two-step §5](../repository/two-step.md), the full-side mass is \(O_K(V^{-1}(J+1)^{-K})\), the empty-side mass \(O_K(1)\), whence the norm is
\[
                       O_K(L^{-(.98-.001)K/2}).
\]
At \(K=5,7,9\) the savings are respectively \(2.4475,3.4265,4.4055\). This clears the proposed \(2.40,3.40,4.38\) thresholds **in this block only**. In particular this is not an odd-K row theorem without further control of both-full sectors, proper sectors, comparisons, and transfer to the arithmetic sum. Nothing here takes a one-prime multiplier or the value 1 as a special case.
