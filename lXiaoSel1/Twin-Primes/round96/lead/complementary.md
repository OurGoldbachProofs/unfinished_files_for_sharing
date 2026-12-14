# R96d · Complementary placements and a real high-mark refund

**Scope.** Same fixed sign separately, same dyad and same \(H,[f],B,V_j\) as [R96a](quantile.md). Paper estimates with the inherited distribution inputs of [R96b](third.md) and [batch 30 witness](../../community/batch30/witness-credit.md). We do not alter a polynomial according to the axis of a signed HB3 term. The first novelty is a joint assignment criterion weaker than the two square tests for a *prescribed* assignment. We also subtract actual extra hits, this time on the high marks \(t>.206\); the previous witness ticket in [batch 31 reroute](../../community/batch31/reroute.md) covered only \(t\le.206\). This gives a smaller deterministic upper bound on the **unchanged** test, without any new empirical hypothesis. The remaining sign question is open.

## 1. A route around a failed square

Throughout let \(p\) be prime, \(t=\log_X p\in(.206,.25]\), \(d=(1-t)/2,\ w=d/3,\ \sigma_p=((p-1)(1-t))^{-1}\), \(\theta(y)=\min((1+y)/2,1-3y/2)\). In this section q,r,z are **exponents to base X**, not the primes. Put
\[
      q>r>z>0,\quad A=t+z,\quad B'=q+r,\qquad
      t+d<D\le\min\{\theta(A),\theta(B')\},\quad D-t-q-r-z>2z.
                                                                    \tag{1}
\]
Suppose \(q+2r\le d,\ 2q<1/3\). Then after the four indicated labels one may still use any lower tail with cutoff z and level in
\[
             (2z,D-t-q-r-z].
\]
In particular it is **not necessary** that \(q+2r+z<D-t\). For comparison the latter was the second square test in R96b (4) when only A could occupy the middle slot.

Proof. In (1), each eligible group y lies between t and \(2d/3\), so \(D-y>(1+5t)/6>1/3\). Also \(2(D-y)+y\le1\) and \(2(D-y)+5y\le2\). For a medium HB3 exponent u we therefore have slots of limiting capacities \(u,y,D-y-u\), putting the whole group y in slot 2. Write \(a_0=D-t-B'\).

* For \(u\le a_0\) use \(y=B'\), placing t in slot 3. If \(u\ge z\) put z in slot 1, else it too fits slot 3 since \(a_0>3z\).
* For \(u\ge t\) use the same \(y=B'\) but put t in slot 1. If \(u\ge t+z\) put z with it, else z fits slot 3 since \(a_0>3z\).
* For \(a_0<u<t\) use \(y=A\). The first free slot exceeds \(a_0>d-q-r\ge r\). The other exceeds \(D-2t-z>d-t-z>d/3\ge r\) by \(A<2d/3\) and \(q+2r\le d\). At least one fits q by \(2q<1/3<D-A\).

The two open slots have combined remainder \(D-t-q-r-z\). The lower suffix begins with a valid square test since twice its first item is at most \(2z\); all subsequent ones follow from descent and the even cubic guards. Thus the same two-bin fill and the same tail polynomial work on every medium term. Concretely on compact cells use the middle rule already when \(u>a_0-100\epsilon,\ u<t+100\epsilon\); strict margins persist. On the outer rules use slot 3 rather than slot 1 for z if the slot-1 slack above z would be \(<100\epsilon\), using \(a_0>3z\). As in R96b the free slots then allow reduction by \(\epsilon,49\epsilon\) and the small presieve in slot 1. Use a common reduced suffix level, for example subtract \(100\epsilon\). First work away from every equality, then exhaust the cells; sets where only the upper total level is saturated are handled by the reductions.

Use the exact distribution procedure of R96b §2: HB3 for the prime at \(n+h\), no-medium estimates through \(5/8\), medium placements on refined boxes before separating comparisons, the same lower small-prime correction \(U_0A^-+L_0-U_0\). For any \(0\le b_p\le1\) the coefficient stays on p whichever slot contains it. Multiplicities are bounded for fixed positive outer cutoffs, by first specifying the labelled large prime factors. We do **not** use an arbitrary joint coefficient on p and the z-prime when the two may split.

Example: \(t=.2065,\ d=.39675,\ q=.131,\ r=.130,\ z=.046,\ D=.608\). Here A=.2525 and \(B'=.261\), the two allowed maxima are .62125 and .6085, the last remainder is .0945, and the failed old test is \(q+2r+z=.437>D-t=.4015\).

## 2. Previously unpriced third children

Use \(N_{p,s},Y_{p,s},P_s,O_s,c(s)\) as in R96b. At \(s=3\), \(q=dQ,\ r=dR,\ z=dT\) in the notation of that paper. Thus \(q+2r<d,\ 2q<1/3\). Take
\[
 D=\min\{\theta(t+z),\theta(q+r)\},\qquad
 \beta_*=D-t-q-r-z.
\]
When (1) holds use the new suffix level \(\min(4z,\beta_*)\). We use only cells **not yet paid** by R96b's directed lower estimate, and keep its old cells unchanged. For a present child \(d-q-r-z>2z\), subtract its old lower mean when taking an increment. For an omitted child \(d-q-r-z<2z\), lower-bound the actual Y witness instead. The proof is the first-failure expansion in R96b §2, now with (1) as the distribution certificate. In particular increasing the lower *mean* for a present child does not also give an actual Y witness.

Here are the exact additional cells for [boost96.py](boost96.py); all conventions not changed are R96b §3. Use \(M=6000\), stop 3, the same \(i,j,k\) for Q,R,T, \(m=i+j,\ U=M-m-k\), and \(t\in(\ell,\ell+1]/1000,\ v=\ell+1,\ 206\le\ell<226\). Write g for the integer \(g_-\) of R96b. Set
\[
 g_2=\left\lfloor\min\left(\frac{m-2Mv/(1000-v)}2,
                            M-\tfrac32(m+2)\right)\right\rfloor,
 \quad E=\min(4k,U-3+\min(g,g_2)).
\]
Indeed \((\theta(q+r)-t-d)/d\) is \(\min((Q+R-t/d)/2,1-3(Q+R)/2)\). Keep the R96b grid and require \(3m>M,\ g,g_2>3,\ E>2(k+1),\ E>U\), and
\[
 \max(k+1,m+1-M/3,M+g-m-k-4)\le j\le\lfloor(m-1)/2\rfloor.
\]
The last lower guard on j exceeds the old upper guard by one. These cells are disjoint **as grid entries** even at the strip where the previous integer comparison lost a unit. The choice of old third lower or omission is unchanged. Use the two R96b lower kernels, respectively on \(U-3>2(k+1)\) and \(U<2k\), with this E, and the same harmonic aggregation at scales \(10^6,10^{10}\). Put the resulting extra rates in \(\sigma_p\) units as \(P_+(t),O_+(t)\), zero elsewhere.

For present labels apply the replacement over all the disjoint entries, choosing \(b_p\) on positive excesses. For omitted labels take just these new cells for a **separate** minorant with arbitrary \(b_p\), choosing it on deficits. Combine with the former omitted minorants, retaining there only their consequence on disjoint old cells. Thus, writing \(P=P_3+P_+,\ O=O_3+O_+\),
\[
 \sum_p(N_{p,3}+Y_{p,3}-(4-P)\sigma_p)_+=o(1),\qquad
 \sum_p(O\sigma_p-Y_{p,3})_+=o(1).                                 \tag{2}
\]
Here the omitted lower estimate is on the sum over the z-prime, not the stronger prior statement on individual pairs. It follows that the \(N'\) upper in R96b (2) still holds with stop 3 changed to
\[
 N^+_{p,3}=N_{p,3}+P\sigma_p+\max(Y_{p,3},O\sigma_p).
\]
For \(s>3\) use the former \(N'\) unchanged. This supremum follows simply by adding the positive errors at the single improved stop and on the prior interval.

## 3. Extra real hits beyond the charged layers

Use the same high p, the actual **least** prime of \(n/p\) with exponent \(q=w+\epsilon\), \(0<\epsilon\le.003\), \(q<1/7\). Count these incidences in bracket units as \(Z_p\), once per p. Such a hit is inside \(N_{p,3}\), outside every charged high semiprime or triple in R96a and outside the p-incidences charged by the double-mark test. This is a different use of (1), not another count of Y, which lies outside \(N_{p,3}\).

Fix t,q first in exponent cells. If the quotient after these two labels is m, set \(x=(d-q)/2=w-\epsilon/2\). As in [witness-credit §§2–3](../../community/batch30/witness-credit.md), lower-sieve m first through x, at level \(2x\), whose starting mean is zero. Modify the positive second positions \(r>z\) below x. The old contribution has level \(\beta=2x-r-z\) through z if \(\beta>2z\), zero otherwise. With \(\theta_A=\theta(t+z)\) use
\[
 D=\begin{cases}
 \theta_A,&\theta_A-t-z>1/3,\quad\theta_A-t-z>\max(2q,q+2r),\\
 \min(\theta_A,\theta(q+r)),&\text{otherwise}.
 \end{cases}
\]
Require \(D>t+d\), \(\beta<4z\) and \(E=\min(4z,D-t-q-r-z)>\max(\beta,2z)\). The first rule is the original square-prefix one, and (1) proves the second since \(r<x\) gives \(q+2r<d\); here \(2q<2/7\). A lower credit per \(dt\,dq/(tq)\) is the integral of
\[
 [g(E,z)-g(\max(\beta,2z),z)]\,\frac{dr\,dz}{rz},\qquad
 g(y,z)=\frac2y\log(y/z-1),\quad 2z\le y\le4z.                      \tag{3}
\]
One may also voluntarily use the smaller common D where the first would have been admissible. The old assignment on the unmodified list puts t in slot 2, q first of the remaining labels, then the square-valid suffix through x. This is legitimate for \(2q<d,\ 2d+5t\le2\) with the usual reductions, exactly as in witness-credit.

The transition x to q costs at most
\[
 \frac{1.85}x\log(q/x)\ \le\frac{11.1\epsilon}{(2w-\epsilon)^2}.       \tag{4}
\]
Indeed any lost hit has another prime with exponent in \((x,q]\), leaving a cofactor rough through x. For the finite bands used below \(x>.12,\ (1-t-2q)/x>2\). Apply the Buchstab upper \(.57/x\) on the **ordinary product density** and the true shifted-prime multiplier \(3.243310\), as in witness-credit §3. For the required weighted version, use the q-prime as genuine SW axis (\(.12<q<1/7\)); the other factors carry \(b_p\) in a bounded-multiplicity product coefficient. All detached offers have free capacity \(>1/3\) and their free factors pass the same square tests as in [R76c](../../round76/correlation/cap.md). The shared-prime principal correction is \(O(X^{-.12}\log^C X)\) up to polynomial-log factors by the same argument as R96a. Thus neither the lost-hit price nor (3) requires an average of \(b_p\) as if it were on a SW prime. Singular local factors on the occupied label agree with \((p-1)^{-1}\) up to a summably negligible error. As usual take fixed strict interior cells first, then remove reserves and faces. The strip costs are bounded uniformly by giving p weight 1. Repeated primes on these compact rough rows cost \(o(1)\).

Taking the positive parts of the **net lower bounds per fixed \(t,\epsilon\) cell** gives the directed step function \(J(t)\) below in \(\sigma_p\) units. Choose \(b_p\) to select the deficits. We obtain
\[
        \sum_p(J(t)\sigma_p-Z_p)_+=o(1).                              \tag{5}
\]
One may restrict Z to the selected \(\epsilon\)-cells; in (5) we kept the entire stated band.

## 4. Directed receipt, bounds and substitution

Run **py -3 -B round96/lead/refund96.py**, optionally with **--table**, using NumPy. It imports [boost96.py](boost96.py) and the pinned R96b harmonic grid. **--short** is a different lower calculation, not the main receipt. All certificate comparisons are rational or integral; float prints are diagnostic.

For (5) take \(N=120000\), t lower integer from \(.206N\) to \(<.228N\) in steps 30, \(\epsilon\) upper integer e from 12 to 360 in steps 12; r,z lower integers in steps 30 from \(.025N\), stopping before .134N and .060N respectively. Work in these integer units and keep \(r>z,\ r+5z>.24N\). Put
\[
 T=t+30,\ R=r+30,\ Z=z+30,\quad
 w_-=(N-T)/6,\ w_+=(N-t)/6,\ q_-=w_-+e-12,\ q_+=w_++e.
\]
Use \(2R<2w_--e\), \(7q_+<N\). For a group with lower/upper integers \(b,B_1\) take \(D_0(b,B_1)=\min(N+b,2N-3B_1)\) at scale \(2N\). Set \(D_A=D_0(t+z,T+Z),\ D_B=D_0(q_-+r,q_++R)\). Start with \(D_*=D_A\) if \(D_A-2(T+Z)>2q_++4R\) and the other two single-route tests hold, otherwise take the minimum of the two offers. On all used cells the other tests \(3(D_A-2(T+Z))>2N,\ D_A-2(T+Z)>4q_+\) are checked. Require \(D_*>N+T\), then
\[
 b_0=2w_+-e+12-r-z<4z,\qquad E_-=\min(4z,\lfloor D_*/2\rfloor-T-q_+-R-Z)>\max(b_0,2Z).
\]
Use the valid lower difference \(N[g(E_-,Z)-g(\max(b_0,2z),z)]\); g increases in its first variable in this range, by \(y/(y-z)-\log(y/z-1)>0\), and decreases in z. For each log take the lower atanh sum from powers 1 through 19, argument \(1-2z/y\le1/2\) with the appropriate arguments substituted. Floor the initial argument and successive odd powers by multiplication by the **exact** rational square, and each term, at scale \(10^7\). Add 80 units for an upper log: the power losses are \(<4/3\) per term before the factor \(2/j\), ten further floors cost at most 10, and the tail costs \(2\cdot10^7(1/2)^{21}\cdot4/(3\cdot21)<1\). Floor the first g and floor plus one on the second. Clip negative credits to zero. Multiply by \(30^2/(RZ)\), flooring at scale \(10^{11}\). The integer power products are at most \(10^7(4\cdot7200)^2\), the price product before division at most \(60\cdot10^{11}30^2\), and each of fewer than 65000 cell terms in a sum is \(<3\cdot10^{10}\); signed 64-bit suffices. Other row aggregations use Python integers.

Subtract (4) above as \(111Ne/(10(2w_--e)^2)\); keep only positive nets. Multiply by \(12/q_+\) rounding down at \(10^{11}\) and sum over e; multiply by \((N-T)/N\) and floor again. This is \(J(t)\) since the fixed-p factor in (3) is \(1/(p-1)\), whereas \(\sigma_p\) is larger by \(1/(1-t)\). The 556 net-positive cells include 10,709,154 positive replacements of which 1,816,626 use the joint route. Digests: additional third arrays adf7e205808f2f00545563a25459ae043f7f967177a02abab99df70c88afd321, high witness rows 2f310d6ffe7626ae9a1117c44d45565a3b32601371ba0e16e0a43ff480178959.

For a rate R, the three columns below mean \(\int R\,d\xi\), \(\int 4t^2 R\,d\xi\) and \(\int_I 4\alpha t(1-t) R\,d\xi\), with \(d\xi=dt/(t(1-t)),\ I=(.206,71/321],\ \alpha=.568\). Use respectively the right endpoint of \(t(1-t)\), the left of \(4t/(1-t)\), and the exact intersection length. The totals are rounded down from full rationals.

| additional rate | mass | double-mark | all-paid |
|---|---:|---:|---:|
|\(P_+\), 63,795,967 cells|.00014837059993|.00002659187490|.00005476444575|
|\(O_+\), 4,995,946 cells|.00001243572096|.00000214805635|.00000466149867|
|J|.00006053633264|.00001055470456|.00002273084557|
|total|.00022134265354|.00003929463581|.00008215679000|

Only the last two individual mass rows are lower bounds for counts: the first is a **change of sieve mean**. For example \(\liminf\sum_pY_{p,3}>.0000129959806\) on combining R96b's original omitted estimate with (2). Each n has at most four p marks; the quotient has at most 14 factors because 15 would force \(Q+R+13T>1+10/9>2+o(1)\). Thus each n occurs at most \(4\binom{13}2=312\) times, yielding \(>4.16\cdot10^{-8}\) in H units of distinct n at the lower limit. They all have at least five prime factors with multiplicities, not a prime n.

For any nonnegative row \(C_p\) bounded by \(N_{p,3}-Z_p\), (2) and (5) imply
\[
 \sum_p(C_p-\sigma_p(4-P-O-J))_+=o(1).                             \tag{6}
\]
In particular one may decrease \(k_v\) of R96c by the additional rate \(P_++O_++J\) on its original least-prime rows. In [R96b (3)](third.md) one may refund the all-paid column **once**: the incidences with weight \(\lambda=4\alpha t(1-t)\) use (6), and the residual \((D_3-\lambda)_+\) is unchanged. For LD31 this gives
\[
 \liminf(B+W-\alpha V_2(I))>
 \begin{cases}2.78189401&\text{either sign},\\
                2.78216581&h=-2\text{ with R93r-A.}
 \end{cases}
\]
If retaining R96b's empirical extras instead, use \(N^+\) in the old tests and replace the true \(Z_p\) contained in the extras by \(\max(Z_p,J\sigma_p)\) at stop 3; this adds at most \(o(1)\) by (5). Do not refund J separately.

For [batch 31](../../community/batch31/second-axis.zh.md) write
\(a=1/7,\ b=2/7,\ \psi(t)=1_{a<t\le b}\min(4t^2,.26)\),
\(J_2(\psi)=[1_{\{\mu^2(n)=1,\Omega(n)=2\}}\psi(\log_n P^-(n))]\).
The p-incidence \(C_p\) counts these semiprimes and triples with least exponent \(>a\), always requiring \(p\mid n\). It satisfies (6) since \(q<a<t\) on the new real witness, \(w<a\), and the semiprime's other prime has exponent \(\ge1-t\). The earlier low inputs and every unmarked charge remain unchanged. Subtract the double-mark column from the prior upper prices 1.299035242081 / 1.298763057223. Thus **without changing that test**,
\[
 \limsup\{J_2(\psi)+V_3((a,1])\}<
 \begin{cases}1.298995947446&\text{either sign},\\
                1.298723762588&h=-2\text{ with R93r-A.}
 \end{cases}
\]
Equivalently put \(R_c=V_2((c,1])-J_2(\psi)+V_3((c,a])\), c=0 for LD31, c=1/75 for [LD35](../long-divisors/cube.md). Then \(\liminf(B+R_c)\) exceeds the matching price below. M, I and II refer to the three different R96-L1 inputs as in R96c (I and II use Li v2); these are alternatives.

|input|either sign|minus with source|
|---|---:|---:|
|LD31|2.55160400|2.55187618|
|LD35 original|2.51174099|2.51201317|
|LD35 M|2.51396783|2.51424001|
|LD35 I|2.51639400|2.51666618|
|LD35 II|2.52126408|2.52153627|

The optional high observation in reroute §2 must be **recentered** if used. Replace its \(A_p\) by the positive part of
\[
 \sup_{3\le s\le5}\{N^+_{p,s}-C_p-(c(s)-4)\sigma_p\}-(P+O+J)\sigma_p .
\]
The negative part before clipping is negligible by (5) at \(s=3\); alternatively use (6) together with the upper on the supremum. Do not also add the old high \(A_p\). No step supplies the missing upper estimate for \(R_c\) or for its corrected observable.
