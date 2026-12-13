# AX applied to primes · Changing only two of m small factors

**Local paper claim, conditional on the project's analytic input.** The shorter route uses [few-tags (1), K=10](../../round50/repository/few-tags.md) with the [finite-start check](../../round52/repository/fixed-order.md) in its §2. This is the project's modification of the proof of [Hughes v1](https://arxiv.org/html/2612.15815v1), not an invocation of that paper's stated theorem with ten primes. **Section 3a gives an alternative route using just its printed Theorems 12 and 36 and a larger fixed number of primes.** The projection step below is independent of the analytic input.

## 1. The average being estimated

As in [AD](../batch14/adjacent-rows.md), fix a large integer m **before** taking the integer \(X\to\infty\). Put \(L=\log X,\ B=X^{1/3},\ Y_i=L^{m16^{i-1}},\ A_0=\prod_iY_i,\ x=A_0BX\). Draw independent primes uniformly as follows:
\[
 t_i\in(Y_i,(1+.01/m)Y_i],\quad b\in(B,1.05B],\quad
 h\in(X,1.10X],\qquad t_i,b\equiv1,\ h\equiv-1\pmod 3.
\]
Set \(a=\prod t_i,\ \Phi(n)=(\log n)1_{n\ {\rm prime}}\) and
\[
 F_1=\Phi(abh+2),\qquad F_2=\Phi(ab(h+2)-2).
\]
The operators \(P_i\) independently resample the corresponding \(t_i\), **not b or h**. Set \(P_S=\prod_{i\in S}P_i\) and let \(\mathbb E_{|S|=j}\) take a uniform independent j-subset. Put
\[
 T_j=\mathbb E_{|S|=j}\mathbb E[(P_S F_1)(P_S F_2)] .
\]
Equivalently use the original a in the first test and resample S only in the second. We do not require \(h+2\) to be prime.

Write, for \(r_p=p-1\),
\[
 D_1=3\prod_{p>3}(1-r_p^{-2}),\qquad
 D_2(h)=D_1\prod_{\substack{p>3\\p\mid h+2}}\frac{r_p}{r_p-1},
 \quad
 D_{12}=D_1^2\prod_{p>3}\left(1+\frac1{r_p(r_p-1)}\right).
\]
Products are over primes. Under the stated input,
\[
 \begin{split}
 \limsup_{X\to\infty}\mathbb E_{|S|=2}\|P_S F_j-D_j\|_2^2&\ll 1/m
                     \qquad(j=1,2),\\
 \limsup_{X\to\infty}|T_2-D_{12}|&\ll 1/m.                           \tag{1}
 \end{split}
\]
The constants are absolute for all sufficiently large m. In particular \(D_{12}\ge81/16\) by \(\prod_{n\ge4}(1-n^{-2})=3/4\). Only **two** independently resampled factors suffice for this mean and this is not a result for every prescribed pair of positions. It is harmless to require each replacement genuinely different: for fixed m the probability of an equality at a given position is \(O_m(L^{-m}\log L)\); even \(O(L^2)\) per collision is negligible.

## 2. Averaging ten slots against an arbitrary test on their complement

Write \(W(n)=\Lambda_w(n)=1_{P^-(n)>w}\prod_{p\le w}p/(p-1)\), where \(w=(\log x)^{B_0}\) uses the fixed large constant of the input, and \(W_j\) for the two corresponding weights. For every ten-element S,
\[
                  \|P_S(F_j-W_j)\|_1\ll_m L^{-.17}.                  \tag{2}
\]
Indeed the changed factor \(u=\prod_{i\in S}t_i\) lies in \((C,1.02C]\), \(C=\prod_{i\in S}Y_i\). The slots obey \(w_{i+1}\ge16w_i\) for their starting logarithms even after skipping slots. For sufficiently large m, fixed, their minimum base is at least \((\log x)^{2M_0}\), their starting logs are \(O_m(\log L)\), and each harmonic mass is \(\asymp_m1/\log L\). They satisfy the size and mass conditions of the two references. All pairs in the support give \(x<u n\mp2\le2x\), including the additive shift, since \(1<a/A_0<1.02\), \(1<b/B\le1.05\) and \(1<h/X\le1.10\).

Fix any signs of the external records \((c,b,h)\), \(c=\prod_{i\notin S}t_i\). Put them together by \(n=cbh\) or \(n=cb(h+2)\), as appropriate. The first map is injective. **Do not fix c and then pay a full-height error for each c.** For the second map, discard h with at least \(\lceil(\log L)^2\rceil\) distinct prime divisors of \(h+2\) in the union of the small prime slots. This costs less than every fixed power of \(L^{-1}\) in relative measure: with \(r=\lceil(\log L)^2\rceil\), count h first as integers, obtaining at most
\[
   O\left(X(\sum_{p\ {\rm in\ slots}}p^{-1})^r/r!\right)
        +\exp(O_m((\log L)^3)).
\]
The sum of reciprocals is \(O_m(1/\log L)\), and the allowed h count is \(\asymp X/L\). The discarded contribution is negligible even with a factor \(O(L)\). On the remaining n there are at most five choices of b by size, at most \((m+r)^m\) choices of c by factorization, and then h is determined. Thus the aggregated weight is \(L^{o_m(1)}\); normalize it before applying the input.

In either case there are \(O((x/C)L^{-2})\) choices of n, since there are \(O(A_0/C)\) possible c and \(O(BX/L^2)\) pairs b,h. Use few-tags with \(\delta=2,\ E_*=4.38,\ \kappa=.001\). With \(V=\prod_{i\in S}\sum_{p\ {\rm in\ slot}\ i}1/p\) the unnormalized cost is
\[
                  \ll xV L^{1+.001-1-4.38/2+o_m(1)}.
\]
There are \(\asymp_m x/(L^2(\log L)^m)\) full records. Proper powers cost at most \(x^{1/2+o(1)}\) in total: each shifted power has only a fixed-order divisor function many encodings at fixed m. Dividing gives \(L^{-.189+o_m(1)}\); maximizing over the external signs gives (2). In particular this argument retains the actual joint records, without a cutoff-dependent error multiplied by the number of c.

## 3. A one-slot bound with no m in the limiting constant

For either j and each position i,
\[
                   \limsup_X\mathbb E(P_i F_j)^3\ll1.               \tag{3}
\]
Open the cube, keeping c (now the product *outside one slot*) and b fixed. Repeated draws among the three independent primes \(t,t',t''\) have contribution \(O_m(L^{3-m}\log L)\). For distinct values \(t_l\), put \(e_l=bct_l\). In h the four forms are h and the three \(e_l h+2\), or h and the three \(e_l(h+2)-2\). For \(p>3\) their root count is at most four and is four except possibly at
\[
 p\mid bc\prod_l t_l\prod_{l<l'}(t_l-t_{l'})\prod_l(e_l-1).
\]
Here for the last product one may keep it even for the plus sign. For \(p\mid e_l\) the corresponding form is nonzero constant. At \(p=5\) the four-root bound is still strictly below p.

The Selberg square in [AD §4](../batch14/adjacent-rows.md) works verbatim in dimension four: take \(Z=X^{1/10}\), trial product primes \(3<p\le X^{.01}\). The logarithmic first moment of the associated divisor is at most \(.04L+O(1)\), so at least half its mass remains. The floor errors total \(O(X^{.2+o(1)})\) since at most \(4^{\omega([d,e])}\) classes occur. Divide by the count of permitted prime h and insert at most \((2L)^3\). This gives for the conditional third moment an upper bound
\[
                      \ll \prod_{p\ {\rm bad}}(1+C_0/p)+o(1)
\]
with absolute constants. Primes dividing \(bc\prod_l t_l\) cost \(1+o_m(1)\). The average of the remaining factors is bounded absolutely, as follows.

* For one affine term \(e_l-1\), condition on all the small primes and average over b. For a difference of two t's condition on the first and average over the second, excluding equality. Hölder with exponent six reduces the product of the six penalties to these individual sixth moments, setting the integrand to zero in any excluded equality. Their expanded weights are bounded by \(C_1^{\omega(d)}/d\) on squarefree d coprime to 6, for an absolute \(C_1\).
* In either case let P denote the lower bound of the varying prime p (B or \(Y_i\)). The nonzero integer whose divisors are selected has size at most \(P^{2}\) for large X at fixed m. For \(d>P^{.4}\), the contribution is \(O(P^{-.4}(1+C_1)^{\omega(\text{integer})})=o(1)\) uniformly. For smaller d at most one unit class is required; if the coefficient in \(e_l-1\) is not invertible, there is none. Use the prime Bombieri–Vinogradov estimate at scale P, moduli \(3d\): the error weights \(C_1^{\omega(d)}/d\) are bounded, so the normalized error tends to zero even in the slot of relative width \(.01/m\), since m is fixed first. The normalized main term is bounded by an absolute constant times \(\sum_d C_1^{\omega(d)}/(d\varphi(d))<\infty\). No inverse slot width remains in the limiting constant.

This proves (3), hence also the same upper bound for the second moments. By Jensen it applies after resampling any nonempty set of slots. Since \(W\ll\log L\), interpolation between (2) and the third moment bound for the difference gives
\[
                 \|P_S(F_j-W_j)\|_2=o_m(1)\quad (|S|=10).           \tag{4}
\]
The slots are fixed and finite in number at this limit. In particular the third-moment estimate does not require a uniform version of the modified transfer in m.

### 3a. A route using only the printed theorem

There is a useful trade-off. **Replace ten everywhere in §§2–3 by a sufficiently large, but absolute, integer K**, and take m sufficiently large after K. Then (2) and (4) follow directly from [Hughes v1 Theorem 36](https://arxiv.org/html/2612.15815v1#S10) with the second estimate of Theorem 12. No modified operator or small-order parameter claim is needed for this route.

In detail, choose the constants there for \(A=20,c=2,\ \vartheta=1/4,\ \kappa=1/10\), and both fixed shifts. These choices give the *same* K, first-band constant and model exponent, independent of the shift. Use \(L_x=\log x\asymp L\), \(w=L_x^{B_0}\) with fixed \(B_0\) at least the theorem threshold; take m larger than twice this exponent and twice the start constant. Use the complete sequence of bands starting at \(m\log L\); all first m exist since \(2m16^{m-1}\log L=o_m(L_x^{1/4})\), and the start is between \(C_{\flat}\log L_x\) and \(L_x^{1/10}\). Select the K indices in S. The restriction on each selected prime to its short interval and residue is an **individual prime coefficient**, so the inner-product weight is multiplicative in the precise sense required in Theorem 12. There is no arbitrary sign on u in §2. The absolute-value estimate in the complementary variable n permits the aggregated coefficient there, after dividing by its \(L^{o_m(1)}\) bound. The error after normalization is \(O_m(L^{-18+o_m(1)})\) plus the negligible tails of §2. Thus (4) holds with \(|S|=K\). The printed theorem is used as an external input, not claimed as independently verified here.

## 4. Single-slot model averages

We show, for each fixed sufficiently large m and for either choice of cutoff above,
\[
                  \|P_iW_j-D_j\|_2=o_m(1).                           \tag{5}
\]
This also holds for \(P_S\) whenever S contains i, since \(D_j\) depends only on h. The second local factor must account for \(p\mid h+2\); simply squaring the first prediction would be incorrect.

First make a finite cutoff \(R>3\), held fixed, and replace all w in \(W_j\) by R. Holding the other slots, b and h fixed, the resampled prime is equidistributed on units at every \(3<p\le R\) jointly by the fixed-modulus prime number theorem, since \(Y_i\to\infty\). All fixed factors except possibly \(h+2\) are units there. For the first sign the normalized survival factor is \(1-r_p^{-2}\): one forbidden unit. For the second it is the same, except when \(p\mid h+2\), when no unit is forbidden and the factor is multiplied by \(r_p/(r_p-1)\). Primes 2 and 3 always contribute 3 together. This gives (5) for both functions truncated at R, uniformly in the other factors, with an error tending to zero as X grows. To remove the cutoff in \(D_2(h)\), the factors at \(p>R,\ p\mid h+2\) have product tending to one in every fixed mean power as R grows after X: expand on squarefree divisors of \(h+2\) as in §3, with P=X, and the omitted positive coefficient sum is \(O(1/R)\) for each fixed power. This also bounds the moments of the full \(D_2\). In particular
\[
                      \lim_X\mathbb E_h D_1D_2(h)=D_{12},            \tag{6}
\]
by CRT on prime h followed by the tail bound. This limit does not involve m.

For the model itself compare the three products with cutoffs \((w,w),(w,R),(R,R)\) after one independent draw t and one redraw \(t'\) of the same small prime. The diagonal \(t=t'\) contributes \(o_m(1)\) by the elementary upper bound \(O((\log L)^2)\) on each product. For distinct draws put \(e=ct,\ e'=ct'\), excluding b in this notation. Average over b,h at these **fixed** e,e'. Each product agrees with its product of local expectations on independent units, up to \(o_m(1)\) uniformly, by the two-stage Bonferroni and prime Bombieri–Vinogradov calculation of [AD §2](../batch14/adjacent-rows.md). That calculation uses at most two unit h roots for each fixed b at each prime, with no assumption they are distinct; above the smaller cutoff use just the one active form and one normalization. Its squarefree moduli are bounded by \(\exp(O_{B_0}((\log L)^2))\). The fixed multiplicative classes modulo 3 are kept in both applications.

Up to R all three products have identical local factors. At any \(3<p\le w\), all small multiplier primes exceed w. For either sign a single active form has normalized factor \(1+O(p^{-2})\), after averaging b: a root is always a unit for sign 1, while for sign 2 it is zero for one unit b. For two active forms with the **same** sign, the two roots coincide precisely at \(p\mid t-t'\); otherwise they are distinct and any zero-root correction again has probability \(O(1/p)\) over b. Thus the normalized factors differ from 1 by at most
\[
                    C(p^{-2}+1_{p\mid t-t'}/p)
\]
with an absolute C, independent of the products c. All three local products have bounded mean over distinct t and t'. The mean cost of replacing the factors above R by 1 is \(O(1/R)+o_m(1)\): telescope in absolute value against the product of \(1+C(p^{-2}+1_{p\mid t-t'}/p)\). Expand the difference-prime part with at least one required prime above R, using the §3 argument in \(t'\) with P=\(Y_i\). Its convergent majorant has tail \(O(1/R)\). The smooth \(p^{-2}\) contribution obeys the same bound. This compares the three mixed products, so the squared norm of the difference between the one-slot model averages at w and R is \(O(1/R)+o_m(1)\). Taking limits in that order proves (5).

## 5. Why two positions suffice

Take \(f=F_j-D_j\) for either j. For fixed b,h decompose f into orthogonal components \(f_T\) as in [AX §2](finite-interfaces.md), in the m product coordinates only. Write \(v_l=\sum_{|T|=m-l}\|f_T\|_2^2\), now integrating over b,h as well. If \(B_r(f)=\mathbb E_{|S|=r}\|P_S f\|_2^2\), then
\[
                   B_r(f)=\sum_{l\ge r}
                    \frac{\binom l r}{\binom m r}v_l.
\]
From (3), (5) and the moment bound on the local targets, \(\limsup_X B_1(f)\ll1\) with an absolute constant. Equations (4)–(5) give \(B_K(f)=o_m(1)\), where K is either 10 or the fixed number in §3a. For \(2\le l<K\), the ratio of the two-slot weight to the one-slot weight is \((l-1)/(m-1)\). For \(l\ge K\), the K-slot weight is at least \(1/\binom m K\). Hence
\[
              B_2(f)\le \frac{K-2}{m-1} B_1(f)
                               +\binom m K B_K(f).                  \tag{7}
\]
The possibly huge combinatorial factor is fixed **before** \(X\to\infty\). This gives the first part of (1). For the second part write \(F_j=D_j+f_j\). Cross terms with one \(D_j\) tend to zero for fixed m by projecting the other factor on any K-slot mean and applying Cauchy. The double residual is bounded by \(\sqrt{B_2(f_1)B_2(f_2)}\) by Cauchy over the same S. Now use (6). This proves (1) via either input, without any uniform transfer in growing m.

## 6. The remaining one-position component

The question [AX1](one-switch.md) asks whether the same average after replacing just **one** position is at least one in the iterated lower limit. In fact for each fixed sufficiently large m, with \(T^{(i)}=\{1,\ldots,m\}\setminus\{i\}\),
\[
 T_1=D_{12}
   +\frac1m\sum_i\langle(f_1)_{T^{(i)}},(f_2)_{T^{(i)}}\rangle
   +\sum_{l=2}^{K-1}\frac lm\sum_{|T|=m-l}
           \langle(f_1)_T,(f_2)_T\rangle+o_m(1).                     \tag{8}
\]
Terms with \(l\ge K\) are small by (4)–(5) and orthogonality. The middle sum over \(2\le l<K\) is *not* automatically negligible for \(T_1\) by (7), because those modes have weight l/m rather than \(l(l-1)/(m(m-1))\). The finite example in [AX §3](finite-interfaces.md) has just the first of these exposed levels for its signed colour difference. This is a diagnostic for a genuine missing input, not an arithmetic disproof.
