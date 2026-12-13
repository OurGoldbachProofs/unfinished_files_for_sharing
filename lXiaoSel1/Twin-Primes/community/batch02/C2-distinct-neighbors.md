# C2 · Different nearby prime rows, with the entire current row removed

**Paper candidate.** The reduction below is proved subject to the stated prior inputs. The proposed upper inequality is **not** proved. A finite contact tangent already appears in [R6 red §2](../../round06/red/cap-and-biparity.md); changing that contact point is not a new task. The new step is to eliminate every same-row pair while localizing the remaining rows to gaps of only a slowly growing multiple of \(\log X\), with an optional common congruence. No distribution of primes in individual short intervals is assumed.

## 1. Exact setup and the new statistic

Use \(I=(X,2X]\cap\mathbb Z,\ L=\log X,\ a=7/40,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ M_0=X/L,\ H=S X/L^2\). Let \(E\) be the set of \(m\in I\) having least prime factor \(q>X^a\) and \(\Omega(m)\in\{2,3\}\), counted with multiplicity in \(\Omega\). Write \(B=\#\{m\in I:m,m+2\ {\rm prime}\}\) and \(N(E)=\#\{m\in E:m+2\ {\rm prime}\}\).

For each prime \(X^a<q\le\sqrt X\) put
\[
 {\cal H}_q=\{h:qh\in E,\ P^-(qh)=q\},\quad M_q=|{\cal H}_q|,\quad
 w_q=M_q/M_0,\quad x_q=\frac{L}{S M_q}\#\{h\in{\cal H}_q:qh+2\ {\rm prime}\}.
\]
Ignore empty rows. Each m in E with this q range appears once. The weight here uses **actual primes**, not a residue model or even prime powers.

Take positive integers \(D,r\) with \(D=o(X^a)\) and \(rL/D\to0\). Split the above primes by the integer block \(\lfloor q/D\rfloor\) and by \(q\bmod r\); the nonempty cells are denoted by b. Concrete choices are \(r=1,D=\lceil L\log L\rceil\), or \(r=\lfloor\log L\rfloor,\ D=\lceil L(\log L)^2\rceil\). In any cell b set
\[
 W_b=\sum_{q\in b}w_q,\quad y_b=W_b^{-1}\sum_{q\in b}w_qx_q,\quad
 y_{b,-q}=y_b-w_qx_q/W_b.
\]
The denominator **does not** shrink with deletion. For a fixed \(t>0\), put
\[
 F_t(v)=
 \begin{cases} v,&0\le v\le t,\\ 2t-t^2/v,&v>t,\end{cases}
 \qquad
 {\cal J}_{D,r,t}=\sum_b\sum_{q\in b}w_qx_q F_t(y_{b,-q}).                 \tag{1}
\]
Every inner hit uses a prime \(q'\ne q\) with \(0<|q'-q|<D,\ q'\equiv q\bmod r\). The outer hit is excluded along with its entire row. In an isolated row the contribution is zero. In fact each ordered edge \(q\ne q'\) in a cell contributes
\[
 \frac{w_qx_q\,w_{q'}x_{q'}}{W_b}\,\vartheta_t(y_{b,-q}),
 \qquad \vartheta_t(v)=F_t(v)/v\ (v>0),\quad \vartheta_t(0)=1.
\]
This factor is in [0,1]; it depends on the other hits, not just the geometry.

## 2. An aggregate diagonal estimate not needing prime gaps

The inputs from [R3 repository §§2–3](../../round03/repository/factorial-moment.md) on the retained rows are \(w_q\ll1/q,\ x_q\ll1\), and the neglected rows \(q>\sqrt X\) have negligible first moment. For the last fact one can also use their total mass \(O(1/L)\) and negligible second moment from the same note by Cauchy. Hence
\[
 \sum w_qx_q=N(E)/H+o(1).
\]
Here the true \(x_q\) is bounded by its von Mangoldt analogue since \(\log(qh+2)>L\) on the prime support.

Since \(0\le F_t'\le1\),
\[
 0\le\sum_b W_b y_b F_t(y_b)-{\cal J}_{D,r,t}
 \le\sum_b\frac{\sum_{q\in b}(w_qx_q)^2}{W_b}
 \ll\sum_b\max_{q\in b}w_q
 \ll r\left(X^{-a}+\frac L D\right)=o(1).                           \tag{2}
\]
For the last inequality, each integer block [kD,(k+1)D) has at most r occupied cells and each cell maximum is \(\ll1/(kD)\). Sum over \(k\) from \(\lfloor X^a/D\rfloor\) to \(\lfloor\sqrt X/D\rfloor\); the first block is \(\ll rX^{-a}\). In particular empty or singleton cells cannot invalidate (2), even without a pointwise prime-gap estimate.

## 3. Convenient sufficient gates, and where the new work lies

The convex function \(\psi_t(v)=vF_t(v)\) equals \(v^2\) up to t and \(2tv-t^2\) thereafter. Thus \(\psi_t(v)\ge 2tv-t^2\). With the **separate** arithmetic inputs of [R6 red §1](../../round06/red/cap-and-biparity.md),
\[
 \sum w_q\le C+o(1),\quad (B+N(E))/H\ge T+o(1),\qquad
 C=2.155,\quad T=2.70230,
\]
(2) implies
\[
 \frac B H\ge T-\frac{{\cal J}_{D,r,t}+t^2 C}{2t}+o(1).             \tag{3}
\]
At \(t=5/4\), an upper bound **\({\cal J}_{D,r,t}\le3.388+o(1)\)** along unbounded X leaves at least .000225. At \(t=6/5\), the bound 3.38 leaves more than .00096. Neither upper bound is known here. The first moment and (2) suffice for the reduction; the stronger row-selector estimate below is used only for comparison to CB.

Jensen in each cell, followed by (2), gives
\[
 {\cal J}_{D,r,t}\le\sum w_q\psi_t(x_q).
\]
Let \(K=12/5\). For \(t=6/5\), \(\psi_t(x)\le x\min(x,K)\) for every \(x\ge0\), directly from the tangent. For \(t=5/4\),
\[
 \psi_t(x)\le x\min(x,K)+\tfrac1{10}(x-125/8)_+ .
\]
This holds up to K by \(\psi_t(x)\le x^2\); beyond K subtract Kx and use \(2t-K=.1,\ t^2=25/16\). The excess is negligible by the [R4 selector estimate as recorded in R6](../../round06/red/cap-and-biparity.md), \(\sum w_q(x_q-4)_+=o(1)\); the true x is smaller than the corresponding Mangoldt x. Finally the clipped **inclusive** Mangoldt sum is the same as the [CB leave-one-hit-out](../batch01/targets.md) statistic to \(o(1)\), by the Lipschitz diagonal bound \(O(\sqrt X L^2/M_0)\) and the normalization by fixed S. The omitted high rows have nonnegative clipped contributions. Thus CB would imply the C2 upper test in either version.

There is no converse inequality on abstract row data. In a cell of 2n equally weighted rows of combined mass 2.15, take n values 0 and n values 2. The original inclusive clipped value is 4.30, whereas (1) tends to 2.15 for both t choices. The total first moment is 2.15 and the same-row deletion costs \(O(1/n)\). These are numerical rows, not actual prime counts. They establish strict separation of the tests at the level of the inequalities, not a model counterexample to any arithmetic assertion.

## 4. Research direction: one genuine off-diagonal problem

Use the explicit \(D=\lceil L\log L\rceil,\ r=1,\ t=5/4\). The open neighbor target is (1) ≤3.388 along an unbounded sequence. First count the **untapered** ordered edges by their even gap \(q'-q\) with the cell boundaries retained, or build a majorant for the taper using the remaining hits. The four primality conditions on the two row labels and the two shifted outputs share local factors when the gap has small prime divisors. Their main terms must therefore be priced before averaging gaps. The denominators \(W_b\) are the actual input candidate counts, not an assumed prime density in each block.

A credible intermediate result would save a fixed positive amount against a starting **edge** majorant on a nonzero exponent band, uniformly accounting for anomalously light cells. It does not suffice to bound a single fixed gap without the remaining ones, nor to replace \(F_t(y_{b,-q})\) by the mean of independently sampled rows. The target no longer asks about identical q; this makes a new attack possible but does not by itself supply the missing signed or upper estimate.

Finite arithmetic and worst-case checks: c2_check.py. The paper theorem and the open bound are recorded separately in the batch index.
