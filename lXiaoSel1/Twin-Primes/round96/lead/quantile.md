# R96a · A quantile test on actual prime rows, with a free choice of paid cells

**Scope.** Fixed shifts separately, same dyad and same quadratic divisor weight as [R95a](../../round95/lead/overlap.md). Paper derivation using its cited distribution inputs; not a formalization, a priority claim or a positive lower bound for twins. Innovations relative to R95c are the rerouting on a genuine unweighted axis, the simultaneous choice of *where* to pay the fractional upper, and the exact post-sample choice of *all* compatible shadow weights. In particular, the two ways to debit the high layers are combined by a partition, not by assuming their effects independent. The centering is revised; the new score does **not** majorize the old R95c statistic in every sample.

## 1. Test and numbers

Use \(H=\mathfrak S_2X/\log^2 X,\ [f]=H^{-1}\sum_{X<n\le2X} f(n)1_{\mathbb P}(n+h)\), and put
\[
 B=[1_{\mathbb P}],\quad F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2,\quad
 V_j(I)=[1_{\{\mu^2(n)=1,\,\Omega(n)=j,\,\log_X P^-(n)\in I\}}F(n)] .
\]
Write \(V_j\) for the whole layer. Set \(a=.182,\ b=.206,\ J=(b,1/4],\ I=(b,71/321],\ \alpha=.568\) and
\[
 W=V_2-V_2((a,b])+V_3((0,a]).
\]
For \(R=18000\) use the 274 nonempty cells \(I_i=I\cap(i/R,(i+1)/R]\) and fees \(t_i\) in §5. Let S be **any union** of these cells. Write \(i\in S\) for the corresponding indices.

Use all primes p with \(v=\log_Xp\in J\). As in [R95c](../../round95/lead/primewise.md) let
\[
 \sigma_p=\frac1{(p-1)(1-v)},\qquad c(s)=4\left(1+\int_1^{s-2}\frac{\log t}{1+t}\,dt\right),
 \qquad N_{p,s}=[1_{\{p\mid n,\ P^-(n/p)>X^{(1-v)/(2s)}\}}],\quad 3\le s\le5.
\]
Let \(C_p(S)\) count, in bracket units, the squarefree three-prime rows with p as one factor, **all** factors above \(X^b\), and least exponent **outside** S. Then \(E_{p,s}(S)=N_{p,s}-C_p(S)\) is nonnegative and may be measured by rejecting just the stated triples in the rough rows. In particular, a triple with least exponent in S is now among the extras, if its p is marked. There is no test on a prime n.

Define
\[
 A_p(S)=\left(\sup_{3\le s\le5}\{E_{p,s}(S)-(c(s)-d_S(v))\sigma_p\}\right)_+,
 \qquad \nu_S=\sum_p A_p(S)\delta_v,\quad M_S=\nu_S(J).
\]
The deterministic center \(d_S\) is specified in (4). For a finite positive atomic measure \(\nu\) of mass M on J let \(Q_\nu(t)\), \(0<t<M\), denote its nondecreasing quantile **without dividing by M**. Put
\[
 L(\nu)=4\int_0^M Q_\nu(t)Q_\nu(M-t)\,dt,\quad L(0)=0,\qquad
 D(S)=\sum_{i\in S}(\alpha V_2(I_i)-t_i).
\]
All choices are at the observed X and on that one sign. Two conclusions are
\[
\begin{array}{c|cc}
 \liminf (B+\text{test})> & h=\pm2\ \text{separately}& h=-2\ \text{with R93r-A}\\\hline
 W-\max_S D(S)& 2.80958783&2.80985963\\
 W-\max_S\{D(S)+L(\nu_S)\}&2.80950135&2.80977315
\end{array}                                                        \tag{1}
\]
The second line uses **no subtraction from the observed quantile correction**. Equivalently, at the first line's threshold one may also subtract the quantile score after a single global allowance \(\eta=.000086478849492\): use \(W-\max_S\{D(S)+(L(\nu_S)-\eta)_+\}\). The costs in both lines include the [.182–.206 extra-witness rebate](../../community/batch30/SUPPLEMENT.zh.md), not an additional copy of that rebate. The unmarked result alone raises the old same-W floors 2.80942627 and 2.80970330 before any observed correction.

## 2. Universal two-mark optimization

A **shadow** is a nonnegative function w on \([b,1/4]\) satisfying
\[
 w(v)+w(v')\le8vv'\quad\text{for all pairs}.                         \tag{2}
\]
In particular \(w(v)\le4v^2\). For any finite positive atomic measure \(\nu\),
\[
 \sup_w\int w\,d\nu=L(\nu).
\]
It suffices to take 2-Lipschitz shadows. Indeed pair increasing quantiles with decreasing ones to obtain the upper bound. In the finite support list \(v_1<\cdots<v_k\), mark a link \((i,j)\) if \((v_i,v_j)\) occurs with positive mass in this pairing. The links are in reversed order, with ties and split atoms allowed. Define a continuous concave g with \(g(b)=0\), slope \(1/4\) before the first atom, the **smallest** linked partner of \(v_i\) between \(v_i,v_{i+1}\), and slope b after the last atom. Each linked partner is a supergradient at its first atom, with the one-sided interpretation at endpoints. Put \(f(y)=\min_{x\in[b,1/4]}(xy-g(x))\). Then \(g(x)+f(y)\le xy\), equality on links. Both functions are \(1/4\)-Lipschitz and nonnegative, since \(g\le(1/4-b)/4<b^2\). Thus \(w=4(g+f)\) is admissible and attains the displayed value. This proves the optimization by elementary finite matching.

For ordered triple exponents \(x\le y\le z,\ x+y+z=1,\ x>b\), the weight is \(D_3=8xy-2(1-2z)_+^2\). At most two coordinates are in J, up to null faces. If two, \(z\ge1/2\), so (2) applies. With one, \(D_3\ge8b^2>1/4\) by monotonicity in y for fixed x. Therefore the remaining weight \(D_3-\sum_{v\in J}w(v)\) is nonnegative. The use of \(\log_n\) in F and \(\log_X\) in the tests costs \(o(1)\) by the earlier compact product caps. The quantile family includes \(w(v)=4v^2-8(v-.228)^2\) and improves even the best such parabola on some samples, see §5. This exact optimization only concerns the constraints (2); it claims no optimality among different upper sieves.

## 3. Price improvement and arbitrary-mark support

Use the old nonnegative upper test through .2 of [R85b](../../round85/lead/upper.md), including all its steps through position seven. In the missing third corner of [R85c §§1,3](../../round85/lead/corner.md) keep *all* its guards (1) and integration rules, but let
\[
                 p+t+2r<D\le\theta(t),\qquad \theta(t)=\min((1+t)/2,1-3t/2).
                                                                    \tag{3}
\]
In this paragraph only, p is the first selected prime exponent **on the opposed argument**; \(p<.2,\ t=q+r\) for the second and third selected prime exponents q,r. There is no longer any \(1-2p\) or second-bridge constraint. This is not valid for an arbitrary HB3 term. Here we always have a **true SW prime axis** of exponent \(u\in(b,.375]\) on the input triple, with the other two factors an arbitrary bounded-multiplicity complementary coefficient (one of them may carry a weight in \([0,1]\)). Indeed:

* If \(u\le1/3\) the original placements work. In the corner u exceeds p, so the outer R85c placement \((u,t,D-t-u)\) takes p in slot 1 and leaves two open slots. Since \(D>.6,\ t<4/15\), one has \(D-t>1/3\).
* For \(1/3<u\le .375\) the **base** upper has square prefixes and admits \((u,.6-u,0)\) by [R27 §4](../../round27/correlation/axis-lower.md). Each detached offer of total level D and group t, including (3), has \(.2<t<4/15,\ H'=D-t>1/3,\ 2D-t\le1,\ 2D+3t\le2\). When \(u\le H'\) use the old placement above. When \(u>H'\), put t in slot 1, opening the residual capacities \(u-t,D-u\) in slots 1 and 2 as in R27 §3. Now \(D+u\le1,\ 5D-3u<2D+3t\le2\). In (3) force p into slot 2, since \(D-u>.225>.2\); its lower suffix at \(d=D-p-t>2r\) passes the square tests. In all other offers the omitted labels and suffix already have the square-prefix property at level \(H'\). Thus the two-bin argument applies. The old child is evaluated on its original placement.
* As usual, use compact interior boxes, reduce the level by \(50\delta\) and slot 1 by \(\delta\), reserving the presieve of size \(\le\delta/10\); switch to the second placement already for \(u>H'-50\delta\) on the large-axis part, so the possible \(150\delta\) deficit in the second test is absorbed by the \(245\delta\) reduction. At a near-tie in the corner the fixed gap \(u-t>0\) is uniform on the large-axis part. Small presieve, separation of comparisons, endpoint slacks and application of [Pascadi v2 Prop. 4.4, (4.15)](https://arxiv.org/pdf/2505.00653v2#page=20) follow R95c §2. This extension of placement to .375 was suggested by the sieve seat.

For (3), apply [corner96.py](corner96.py) with exactly the R85c mesh except that \(d=\min((1+t_0)/2,1-1.5T)-P_1-T\). The old child is absent in this region, and the other position gains are disjoint as in R85c. The 60000 mesh has 2,146,102 positive cells and lower numerator 1781960523630549 at scale \(10^{18}\). **Replace** the whole previous bridge, not the other entries. Relative to the R95a base
\[
 K=1215623893230371/375000000000000-.001011851410971
\]
this saves \(G=.000770109112659\) per unit ordinary mass.

The other choices below are the **unchanged** R95a uniform R74 medium discounts \(M_i\), including index .278, and shoulder subtraction \(P_i\) taken at an eligible axis of exponent \(\le1/3\). Use \(P_i=\max(\text{PRICE},\text{strip})\) on that axis. The subtraction from [R86b §§1–2](../../round86/lead/fixed-axis.md) concerns true rows with opposed least prime in \((.2,.206]\), disjoint from primes and included in the upper test through .2. The alternative strip in [R84c §2](../../round84/lead/joint.md) instead uses \(.2<v<\min(u,5/24)\), which may extend above .206; none of these actual rows is prime either. The first estimate needs \(u>.206,\ u\le1/3\), not that this genuine SW axis be the smallest: its inequalities use \(v\le.206<u\), where here v denotes the opposed mark in R86b. The other two true factors form the same bounded complementary coefficient as in R95c. Thus, without marking an arbitrary coefficient, the best subtraction on either of the smaller two axes can accompany the best **.2 upper** on either axis. A marked axis itself cannot be used as SW.

For the alternative [R28 §2](../../round28/lead/triple.md), the base .21 upper uses the second or third SW axis as there, only for the eligible levels rounded down to thousandths in R95a. On its improved nodes use any unmarked true axis in \((b,.375]\) with the preceding placements. In particular this option is available with the least factor marked if the second exponent is at most .375. If the second is marked and at most .25, neither the second nor the third is in \((1/3,.4)\), so there is no such alternative. We allow also \(b<x\le .21\): when the opposed marks can meet a true factor, the omitted principal nonunit terms per input are \(O((\log X)^C X^{-b})\) by [R84c §1](../../round84/lead/joint.md); the actual classes are reduced. The R28 price never receives the shoulder subtraction.

When the least is marked and the next exponent \(y>.375\), instead use just the base upper through .21 at level \(1-y\) with slots \(y,1-2y,0\), giving \(2/(1-y)\) since \(1<(1-y)/.21<3\). Here \(y\le(1-b)/2=.397\) in the limit. No R28 change requiring a third SW axis is used in this case.

## 4. Matching cells and incidences

Use the ordered triangle \(b<x\le y\le z,\ z=1-x-y\) and write \(d\tau=dx\,dy/(xyz)\), \(d\xi(v)=dv/(v(1-v))\). Cases 0, 1 and 2 mean respectively unmarked, x carrying the arbitrary prime coefficient, and y carrying it. Only a coordinate in J can be marked. Define \(\kappa_r=K-\omega^r\) by the following instructions. For the mesh \(R=18000\), keep full cells
\[
 i/R<x\le(i+1)/R,\quad j/R<y\le(j+1)/R,\quad
 i\ge3708,\quad j\ge i+2,\quad j+1\le k-2,\quad k=R-i-j .
\]
Use \(D_*=10^{15}\) as price scale and \(M_i,P_i\) as in §3, zero outside their eligibility ranges. For the R28 option put
\[
 l=\left\lfloor\frac{1000}{5R}
 \max\{\min(5(R-j-1),2R+3j),\min(5(R-k),2R+3(k-2))\}\right\rfloor,\qquad
 H_{ij}=\left(\frac{\mathtt{old}[l]}{D_*}-(10/3-.065011441946548-K)\right)_+.
\]
Here old is the table in [R72](../../round72/lead/bounds.py.txt) as imported by [overlap95.py](../../round95/lead/overlap95.py). Take
\[
\begin{aligned}
 \omega^1&=\begin{cases}
 \max(H_{ij},\max(M_j,G)+P_j),& j<.375R,\\
 \lfloor D_*(K-2R/(R-j-1))\rfloor/D_*,&j\ge.375R;
 \end{cases}\\
 \omega^2&=\max(H_{ij},G+P_i),\\
 \omega^0&=\max\{H_{ij},\max(M_i,M_j,G)+\max(P_i,P_j),\omega^1\}.
\end{aligned}
\]
In the last line \(\omega^1\) represents the same unmarked-axis option even when x is not marked. On omitted cells use zero discounts except \(\omega^1=K-10/3\) for \(y\ge.375\). Thus \(\kappa_0\le\kappa_r\) in every applicable case. The assigned rates are upper prices, **not** asserted values of densities.

For \(v\in J,\ b<t\le(1-v)/2\), put \(x=\min(v,t),y=\max(v,t)\) and use r=1 if \(v\le t\), r=2 otherwise. The third exponent is the largest since \(v\le1/4\). Define
\[
 d_S(v)=\int_b^{(1-v)/2} 1_{\{x\notin S\}}\,\kappa_r(x,y)
                     \frac{(1-v)\,dt}{t(1-v-t)} .                     \tag{4}
\]
This is an explicitly bounded piecewise log sum, using primitive \(\log(t/(1-v-t))\) on each constant piece. With p as in §1,
\[
 \sum_p (C_p(S)-d_S(v)\sigma_p)_+=o(1),\qquad
 \sum_p \sup_{3\le s\le5}(N_{p,s}-c(s)\sigma_p)_+=o(1).             \tag{5}
\]
For the first, use arbitrary weights \(b_p\in[0,1]\) and the marked estimates of §3. The complementary coefficient is bounded by 2 and no arbitrary weight occurs on the SW leg. PNT on the other two ordered primes gives the integral in (4) per p against \(1/(p(1-v))\), with \(o(1/p)\) error on fixed boxes away from order and dyad edges, and the replacement of p by \(p-1\) in this denominator is harmless. As in R95c §2, boundary layers may be bounded with all weights 1 and then shrunk. Taking \(b_p\) to select positive deviations proves the estimate. The second is precisely R95c (4), including the supremum by fixed finite meshes from above and continuity of c. Both estimates are uniform in S since its entire family is fixed and finite.

Since \(N_{p,s}=C_p(S)+E_{p,s}(S)\),
\[
 C_p(S)+A_p(S)\le d_S(v)\sigma_p+
 (C_p(S)-d_S(v)\sigma_p)_++\sup_s (N_{p,s}-c(s)\sigma_p)_+ .
\]
In particular \(\sum_p A_p(S)=O(1)\). For a fixed 2-Lipschitz shadow w, charge the unmarked residual \(D_3-\sum_{v\in J}w(v)\) by \(\kappa_0\) on \(x\notin S\). Use the last inequality to charge the incidences, including the measured correction \(w(v) A_p(S)\), by (4). In fact
\[
 \int_J w(v)d_S(v)d\xi(v)
      =\int_{x\notin S}\sum_{v\in\{x,y\}\cap J}w(v)\kappa_{r(v)}\,d\tau .
\]
Both sides count a double mark twice, once per factor. Therefore over the unmarked bill the surcharge is at most
\[
 \int_{x>b}\sum_{v\in\{x,y\}\cap J}4v^2(\kappa_{r(v)}-\kappa_0)\,d\tau
       \ \le\ \eta=.000086478849492.                                \tag{6}
\]
No density claim is used for the actual measure \(\nu_S\). By the uniform mass bound and a fixed finite sup-norm net of the compact shadow family, then refinement after the limsup, we may take the optimum \(L(\nu_S)\). With \(w=0\) simply omit (6).

On the **disjoint** part \(x\in S\), charge \(\alpha V_2(S)\) together with the triples there. Use [R95a (3)–(5)](../../round95/lead/overlap.md) with its true least-prime bound 4 and the new unmarked rate \(\kappa_0\); thus the bill is
\[
 4\int_S\alpha D_2\,d\xi+\int_{x\in S}\kappa_0(D_3-\alpha D_2)_+\,d\tau ,
 \qquad D_2=4x(1-x).
\]
A triple from S contributing to an E count is not in \(C_p(S)\), and is not charged as a triple a second time in the incidence argument. Finally on \(x>2/7\), disjoint from S and from all marks, one may use [R93r-A (1)](../../round93/repository/lean-triangle.md) for minus only. Relative to \(K\int D_3d\tau\), pay the entire uniform part \(30/49\) by that source, saving \(E=(30/49)(K m_3(2/7)-3/20)\) as in R95a, and apply \(\omega^0\) only to \(D_3-30/49\). Here \(m_3(u)=\int_{x>u}d\tau\); without that source set \(E=0\) and apply the full discount. This gives a simultaneous bound on \(V_3((b,1])+\alpha V_2(S)+L(\nu_S)\). No second deduction of any older shoulder or source saving is made.

## 5. Directed receipt and limits

Run **py -3 -B round96/lead/quantile96.py --corner --small**; add **--table** for the 274 prices. This uses NumPy, the pinned import of R95a and its stored parent entries. The following integers are in units of \(10^{-15}\), not in H units before division.

* The unmarked discounts on 3,935,365 kept cells, with S empty, are 1969924423425 without the source and 1600253915327 with it. Integrate using \(R/((i+1)(j+1)k)\) below the harmonic mass and the lower weight \((8ij-2(R-2(k-2))_+^2)/R^2\), rounded down to \(10^{-6}\). Subtract \(30/49\) rounded up to that precision if using the source and \(7(i+1)>2R\), taking positive part. Floor each mass times discount at \(10^{-15}\), multiply by directed weight then floor again.
* With \(r_0=\log((2-\alpha)/\alpha)\), set \(t_i\) equal to
\[
 4\alpha |I_i|(4-Kr_0)
 -8K\int_{I_i}\log\frac{2(1-2x)}{(2-\alpha)(1-x)}\,dx
 +\text{lost credit on row i},
\]
rounded up exactly as in R95a §4. Lost credit is the difference of the directed credits before and after subtracting \(4\alpha(i+1)(R-i-1)/R^2\), rounded up to \(10^{-6}\), from the lower weight and then taking positive part, even on the last partial cell. This debit never overlaps the source rows. The 274 fees total 28188554048133 units; row-table digest (SHA-256) 1ee69337727e125f43cd9eb9296b74ff0b78aaaeef9ec380daf2a9de7778f8a4.
* The three debits for (6) are 83047295499, 924537221 and 2507016772. For kept cells with a possible first or second mark use \(R/(ij(k-2))\) **above** the mass, and multiply by the corresponding rate difference \(\omega^0-\omega^r\), rounding up at \(10^{-15}\). Multiply by \(4(i+1)^2/R^2\) or \(4(j+1)^2/R^2\) rounded up to \(10^{-6}\), then round the product up at \(10^{-15}\). For omitted cells only \(y\ge.375\) with the first mark matters. Sum \(R(10/3-K)/(4ij(k-2))\), rounded up, for \(3708\le i<4500,\ \max(6750,\lfloor(R-i-3)/2\rfloor+1)\le j\le\lfloor(R-i)/2\rfloor\). These include all such missing pieces, even if only a fraction of a cell is admissible. The maximum kept-cell rate difference is 85270125553902 units. Before multiplying by R all scaled rates and differences used in a product are below \(2\cdot 10^{14}\); after harmonic division the integers are below \(10^8\), and the weight multipliers at most \(10^6\). Row sums fit signed 64-bit, then convert to Python integers.

The resulting unmarked empty-S bill \(K\int_{x>b}D_3d\tau-E-\text{discount}\) is at most .66913022357346 either sign, .66885842356613 for minus with the source. Add \(\sum_{i\in S}t_i\) for the fractional payments, and at most (6) for the quantile. Subtract this and the low bill .371881891 from [LD31](../../round95/long-divisors/phase.md)'s \(3.85059995\), for each S. Maximize jointly over the **same** S throughout; this proves (1). Alternatively, use [LD33](../../round95/long-divisors/truncate.md)'s \(3.79859526\) at \(V=75\) and remove \(V_2((0,1/75])+V_3((0,1/75])\) from W. The floors in table order become 2.75758314 / 2.75785494 and 2.75749666 / 2.75776846. No N count reaches that small-exponent layer. These are alternatives, not additive gains.

For a finite check, take atoms .207, .214, .222, .243, .247 with weights 2, 1, 6, 3, 4. The fixed R95c parabola gives \(168311/50000\), the best center gives \(6733281/2000000\), and reversed matching gives \(52634/15625\), strictly larger. The script also checks the matching equality on 101 lists with ties. This is an optimization check only. A liminf of a displayed test no larger than its matching threshold would imply positive \(\limsup B\); no such true upper estimate is obtained here.
