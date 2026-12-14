# Repricing the *same* double-mark test

Addendum to [bridge](bridge.md), not a new problem. Under the indicated paper inputs; no claim of a twin-prime lower bound or formal verification. The useful comparison here is on an unchanged statistic. Do not add this credit to the different test in [bridge §5](bridge.md).

## 1. What stays fixed

Use the bracket, F, H and \(B,V_j\) in bridge §1, always with **one** fixed \(h=\pm2\). Revert to [batch 30 double-mark](../batch30/double-mark.md) (DM) notation
\[
 a=1/7,\quad b=2/7,\quad \psi(t)=1_{a<t\le b}\min(4t^2,.26),
 \qquad J_2(\psi)=[1_{\mu^2(n)=1,\Omega(n)=2}\psi(\log_n P^-(n))].
\]
There is no further factor F inside \(J_2\). Put
\[
 R_c=V_2((c,1])-J_2(\psi)+V_3((c,a]),\qquad c=0\ \text{or}\ 1/75 .
\]
Then
\[
 \limsup_X\{J_2(\psi)+V_3((a,1])+\mathcal T\}<
 \begin{cases}
  1.299636940&\text{either h, separately},\\
  1.299364755&h=-2\ \text{with the additional R93r-A source}.
 \end{cases}                                                   \tag{1}
\]
Here \(\mathcal T\ge0\) is the observed correction defined below. **One may take \(\mathcal T=0\)** everywhere for the original DM test. Replacing the old upper cost once gives:

|alternative lower input on \(B+V_2((c,1])+V_3((c,1])\)|c|input price|\(\liminf (B+R_c-\mathcal T)>\), either h|minus with source|
|---|---|---:|---:|---:|
|[LD31](../../round95/long-divisors/phase.md)|0|3.85059995|2.55096301|2.55123519|
|[LD34](../../round95/long-divisors/clip-phase.md)|1/75|3.80391223|2.50427529|2.50454747|
|[R96-L1](../../round96/literature/two-sides.md) M|1/75|3.80613906|2.50650212|2.50677430|
|R96-L1 I|1/75|3.80856523|2.50892829|2.50920047|
|R96-L1 II|1/75|3.81343532|2.51379838|2.51407056|

Use the unrounded upper costs in §4. M uses Maynard I; I and II depend on the respective inputs from Li v2 as in R96-L1. These are **alternatives**, not cumulative savings. Relative to LD34 with the frozen DM and [old witness](../batch30/witness-credit.md), the either-sign threshold goes from 2.50072264 to 2.50427529 at the same c and with no new test term required.

## 2. Two disjoint ranges for the incidence cost

For a prime p, \(t=\log_X p\in(a,b]\), write \(C_p\) for the bracket counting \(p\mid n\) and either a squarefree semiprime n or a squarefree three-prime n with least exponent above a. A triple can carry two marks. A semiprime with a mark has just the one, at the least prime. Only the **coefficient** \(\psi(t)\) is charged for each such incidence. Replacing \(\log_n\) by \(\log_X\) here costs \(o(1)\) by DM §1. Set \(d(t)=\min((1-t)/2,1-5t/2)\), \(C(t)=2(1-t)/d(t)\), \(d\xi=dt/(t(1-t))\). By DM §2 the unadjusted cost is \(\int_a^b C\psi\,d\xi\); C is 4 up to \(1/4\).

**Low marks \(a<t\le.206\).** Put \(z_0=d/5,\ w=d/3\). Use \(N_p,T_{pq}\) of bridge §2, with the range of \(u=\log_X q\) now \(z_0<u<a\). Since \(w<a<t\),
\[
 C_p+\sum_{z_0<u<a} T_{pq}\ \le N_p .
\]
Indeed q is the unique least factor of \(n/p\) in each subtracted row. Such a row cannot be a charged triple; a charged semiprime would have the other exponent at least \(1-t\). It is immaterial that another mark can count the same integer elsewhere.

On \(z_0<u\le w\) use \(G=g(d-u,u)+G_1+G_2+G_3\) from bridge §2 **with weight \(\psi(t)\) throughout**, no fee strip. To check the extension: \(u>.079,\ t>d/3,\ d>1/3,\ 2d+5t=1+4t<2,\ d+t<5/8\). On the first improvement \(4t+3u<1\), since \(t+u>1/5\), whence \(t+u<(1-t)/3<2/7\). This replaces the earlier limiting value .277; it still gives \(\theta(t+u)-t-u>t+u\), so the two-slot switch remains valid. Use compact interior margins first, then exhaust, since at \(t=a\) there is no strict \(t>d/3\). All subsequent placements retain exactly the comparisons (4) of bridge. The weighted lower proof for each interval Q, retaining coefficients on p alone, is unchanged. In particular let
\[
 \mathcal T_L=\sum_{a<t\le.206}\psi(t)\sup_Q
 \left\{\sum_{\substack{z_0<u\le w\\u\in Q}}T_{pq}
 -\frac1{p-1}\int_{(z_0,w]\cap Q}G(t,u)\frac{du}u\right\}.
\]
The outer sum is over p, Q ranges over intervals including the empty one. By the complement argument of bridge §3 this agrees up to \(o(1)\) with using the full interval. It does not claim a further fixed numerical gain from adapting Q.

Against the \(s=5\) price the unchanged \(g(d-u,u)\) returns exactly the amount in excess of 4. The increments
\[
       G_*=\sum_{k=1}^3\int_a^{.206}\int_{z_0}^w
                 \psi(t)G_k(t,u)\frac{du\,dt}{ut}
\]
**replace** the original .0055997651 discount. In the separate range \(w<u<a\) retain the true lower receipt \(>.00020942\) of [witness-credit (2)](../batch30/witness-credit.md), interchanging names of its two primes. Here \(t>.150\) on that receipt. No other witness, bridge belt, or supplementary credit is added.

**High marks \(.206<t\le1/4\).** Use [R96b §§1–3](../../round96/lead/third.md) with \(v=t,\ \sigma_p=1/((1-t)(p-1))\), \(c(s)=4(1+\int_1^{s-2}\log j\,dj/(1+j))\). In particular
\[
 \begin{split}
 N_{p,s}&=[1_{\{p\mid n,\ P^-(n/p)>X^{d(t)/s}\}}],\\
 N'_{p,s}&=N_{p,s}+P_s(t)\sigma_p+\max\{Y_{p,s},O_s(t)\sigma_p\},\\
 \sum_{.206<t\le1/4}\sup_{3\le s\le5}(N'_{p,s}-c(s)\sigma_p)_+&=o(1).
 \end{split}
\]
Here Y counts the actual omitted-third configurations of R96b (1), with their stated multiplicities. \(P_s,O_s\) are the deterministic step prices there; both vanish outside \((.206,.226]\). All incidences in our \(C_p\) are counted by each \(N_{p,s}\) since \(d(t)/3<a\). We do **not** use R96a's different \(C_p(S)\). Set
\[
 \Delta_p=(P_3(t)+O_3(t))\sigma_p,\quad
 A_p=\sup_{3\le s\le5}
       \{N'_{p,s}-C_p-(c(s)-4)\sigma_p\}-\Delta_p .
\]
At \(s=3\) the expression gives a nonnegative value after the subtraction. Thus
\[
 \mathcal T_H=\sum_{.206<t\le1/4}\psi(t)A_p\ge0,\qquad
 \sum_{.206<t\le1/4}\psi(t)(C_p+A_p)
 \le4\int_{.206}^{1/4}\psi\,d\xi-H_*+o(1),\quad
 H_*=\int_{.206}^{.226}\psi(P_3+O_3)\,d\xi .
\]
Use PNT on the fixed t cells for the two deterministic terms. This retains \(N'-C_p\) in full before subtracting the floor, not an extra payment of Y. The supremum need not test primality of n, since \(p\mid n\) is required.

On \(1/4<t\le b\) use the unaltered \(C(t)\) cap. With \(\mathcal T=\mathcal T_L+\mathcal T_H\), the result is
\[
  \limsup_X\left(\sum_p\psi(t)C_p+\mathcal T\right)
  \ \le\ \int_a^b C\psi\,d\xi-G_*-.00020942-H_* .                  \tag{2}
\]
The two observables refer to different **p** ranges, not necessarily disjoint n. The bound includes precisely the observed quantities themselves. If \(c=1/75\), all cofactors involved have least exponent above c, including the witnesses with \(T>1/9\) to base \(X^{d(t)}\) in R96b.

## 3. Only the residual weight gets a density discount

For ordered exponents \(x\le y\le z,\ x+y+z=1\) put
\[
 D_3=8xy-2(1-2z)_+^2,\quad W=(D_3-\psi(x)-\psi(y))_+,\qquad
 d\nu=dx\,dy/(xyz).
\]
The target on the left of (1) is at most the left of (2) plus the bracket of W on the squarefree triple set \(x>a\), up to \(o(1)\). This is an **unmarked** W: no dependence on individual choices left in (2). A double charge exceeding \(D_3\) simply wastes that excess. In particular no marked loss fees of R96a are needed on this remainder.

Use
\[
 K=\frac{1215623893230371}{375000000000000}-.001011851410971
     =3.240651863870\ldots
\]
for this residual on \(x>a\), not the coarser product cap used in bridge. Here [R85e](../../round85/lead/second-bridge.md) is the upper test through .2 of [R85b](../../round85/lead/upper.md) with revised slot assignments of [R85c](../../round85/lead/corner.md) and R85e. Its premium depends on *opposed* modulus labels, not on the selected numerical value of the input axis. As in [R84c](../../round84/lead/joint.md) and DM §1, the genuine least factor supplies a medium SW axis on any interior ordered triple box (\(x\in[1/7,1/3]\)); the other two actual factors are a bounded convolution. Retain all genuine input factors in the count. A shared mark from the opposed .2 upper expansion costs at most \(O(L^{C'}X^{-1/7+o(1)})\) in the main term by the same harmonic correction; on genuine hits the two ends cannot share a prime \(>2\). Shrink away boundary strips as in DM. Thus the same assignment tests on every medium axis suffice; no new presieve at \(1/7\) is being asserted.

Improve the price only on \(x>.206\), by \(\omega^0\) of [R96a §3](../../round96/lead/quantile.md), on **W**. In the optional \(h=-2\) version first take out \(30/49\) on \(x>b\), since \(W=D_3\ge30/49\) there. Price the constant once by [R93r-A](../../round93/repository/lean-triangle.md) as in DM §3. If \(m_3(b)=\int_{x>b}d\nu\), the saving over this K is
\[
 E=\frac{30}{49}(K\,m_3(b)-.15).
\]
Then use \(\omega^0\) on \(W-(30/49)1_{x>b}\) only. Let \(\chi=0\) without the source and \(\chi=1\) with it, and
\[
 D_\chi=\int_{x>.206}\omega^0
        \{W-\chi(30/49)1_{x>b}\}\,d\nu .
\]
No other uniform unmarked or .15 discounts are taken. The resulting bill is
\[
  \int_a^b C\psi\,d\xi+K\int_{x>a} W\,d\nu
       -G_*-.00020942-H_*-\chi E-D_\chi .                            \tag{3}
\]

## 4. Reproduction and the unresolved direction

Run **py -3 -B reroute.py** (NumPy). The hash-pinned prior helpers are reused. For the old scalar receipts use [double_mark_check.py](../batch30/double_mark_check.py) and DM §§3–4:
\[
 \int C\psi\,d\xi<.632687647,\qquad
 \int_{x>a} W\,d\nu<.432803068-.082432314-.141845782 .
\]
All costs use directed rational/integer arithmetic; decimal prints are for reference.

* \(G_*\): use [bridge §4](bridge.md)'s three meshes, retaining cells \(i\ge\lceil N/7\rceil,\ i+1\le .206N\). Truncate the u grid at .14 even where the true upper end is larger, since only nonnegative increments are integrated numerically. Replace the outer factor by \(4i/N^2\) because \(\psi(t)/t=4t\) in this band. The three positive cell counts are 18,976 / 2,180,532 / 1,639,221; lower credits exceed .0016014395999 / .0043997284521 / .0012232057031 respectively, their exact sum exceeds .00722437375. The same continuous \(\ell,\beta\) are used before the lower and upper rounding as in bridge.
* \(H_*\): call [third96.py](../../round96/lead/third96.py) on M=6000, stop 3. For a step height r on \((j,j+1]/1000,\ 206\le j\le225\), the contribution is at least \(4jr/(1000(1000-j))\), by monotonicity of \(4t/(1-t)\). P and O give \(>.00019325859381,\ >.00000009565313\); retain their full lower rational sum, \(>.00019335424695\). Do not use R96b's fee for \(\alpha D_2\), which is a different weight.
* \(D_\chi\): reuse [quantile96.py](../../round96/lead/quantile96.py)'s 3,935,365 kept cells of mesh \(R=18000\), lower coordinates \(i,j\), \(k=R-i-j\). Its row's unmarked rate is \(h_0/10^{15}=\omega^0\). Take the lower numerator \(8ij-2(2(i+j+2)-R)_+^2\) for \(D_3R^2\). Upper-bound each marked weight at index i by \(\min(.26,4(i+1)^2/R^2)\) if \(7i<2R\), else 0; similarly for j. For \(\chi=1\) omit the grid row straddling b and subtract \(30/49\) also if \(7i\ge2R\). Round the initial weight down, each deduction up to \(10^{-6}\), then take positive part. Multiply by \(\lfloor h_0R/((i+1)(j+1)k)\rfloor\) in units \(10^{-15}\) and round down again before summing. This gives \(D_0\ge.001180399147878,\ D_1\ge.000811113490309\). The initial product \(h_0R<3.6\cdot10^{18}\), the mass numerator after division is \(<10^8\), and each row sum is below \(18000\cdot10^8\). Use the existing directed lower bound for \(m_3(b)\) to get \(E>.00064147051542\).

The computed right sides of (3), with all these directed endpoints before decimal display, are below 1.299636939026 and 1.299364754168. Subtract once from an applicable total and round down in units \(10^{-8}\) to obtain §1. **Still open:** \(\liminf_X(R_c-\mathcal T)\) at most the corresponding entry. A proof of even one such bound gives positive \(\limsup B\) on that fixed shift. No estimate here supplies the bound.

For scale only: with \(\mathcal T=0\), DM's ordinary comparison is below 2.5420601 at \(c=0\). Subtracting \(4c+8c\log(2(1-2c))\) at \(c=1/75\) as in [LD32 §5](../../round95/long-divisors/coarse.md) puts this reference below 2.417674126. Its distance below the LD34 either-sign threshold exceeds .08660116. That difference is **not** a gain in the true residual. Neither the ordinary model nor the permitted concentration on even layers can be substituted for the actual prime-conditioned counts.
