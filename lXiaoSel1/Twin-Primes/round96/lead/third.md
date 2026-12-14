# R96b · A true third-failure count and two-coordinate control

Paper derivation, using [R96a](quantile.md)'s distribution inputs, not a formalization or a claim of a twin lower bound. Fix \(h=+2\) or \(-2\), write \(H=\mathfrak S_2X/\log^2X\) and \([f]=H^{-1}\sum_{X<n\le2X}f(n)1_{\mathbb P}(n+h)\). All symbols \(B,V_j,W,I,I_i,S,J,b,\alpha,\eta,t_i,\sigma_p,N_{p,s},c,d_S,C_p(S),D(S),\nu_S,L\) in the testing statements have the meanings in R96a: in particular \(I=(.206,71/321]\), \(J=(.206,.25]\), \(\alpha=.568\), \(\eta=.000086478849492\). A price improvement is a **replacement** inside that proof.

## 1. Results and observable inputs

For a prime p with \(v=\log_X p\in J\), put
\[
 d=(1-v)/2,\qquad \sigma_p=((p-1)(1-v))^{-1},\qquad
 N_{p,s}=[1_{\{p\mid n,\ P^-(n/p)>X^{d/s}\}}].
\]
Use primes \(l_1>l_2>l_3\) of **the quotient** \(n/p\), writing \(Q,R,T\) for their logarithms to base \(X^d\). Define \(Y_{p,l_3,s}\) as the bracket counting choices of \(l_1,l_2\) with
\[
 p\mid n,\quad l_1l_2l_3\mid n/p,\quad l_3=P^-(n/p),\quad
 1/s>Q>R>T,\qquad Q+R+3T>1.                                  \tag{1}
\]
Put \(Y_{p,s}=\sum_{l_3}Y_{p,l_3,s}\). These are actual multiplicities, not PNT substitutes and not a condition on the primality of the last cofactor. Neither p nor the three labels can repeat one another. These rows are **outside** \(N_{p,s}\). We have \(T>1/9\) and \(l_1l_2l_3<X^d\); a further factor must be present. In particular each witness has at least five prime factors with multiplicities and a prime at distance 2.

The deterministic nonnegative step functions \(P_s(v),O_s(v)\) of §3 are supported in \((.206,.226]\). At \(s=3\), the letters P and O distinguish a previously **present** and **omitted** contribution. Set
\[
 N'_{p,s}=N_{p,s}+P_s(v)\sigma_p+\max\{Y_{p,s},O_s(v)\sigma_p\}.
\]
The main estimates are
\[
 \sum_{p:\,v\in J}\sup_{3\le s\le5}(N'_{p,s}-c(s)\sigma_p)_+=o(1),
 \qquad
 \liminf\sum_{p:\,v\in J}Y_{p,3}>.0000005602597 .                  \tag{2}
\]
In the second assertion the **individual** p and \(l_3\) are also controlled in one-sided total variation, as in (6) below. Since \(n/p\) has fewer than 18 prime factors for all large X (indeed 18 or more would give \(\log_{X^d}(n/p)\ge Q+R+16T>1+13T>1+13/9\), whereas the total is \(\le 2+o(1)\)), and n has at most four p marks, division by \(4\binom{16}{2}=480\) proves a lower limit \(>1.167\cdot10^{-9}\) in H units for **distinct** n in (1), \(s=3\). This latter auxiliary lower bound is not a second saving.

For the all-paid version, write \(W_{75}=W-V_2((0,1/75])-V_3((0,1/75])\). The same tests as taking \(S=I\) and **no** observed quantile correction in R96a now satisfy
\[
\begin{array}{c|cc}
 \liminf\ \text{of expression}>&\text{either sign}&h=-2\text{ with R93r-A}\\ \hline
 B+W-\alpha V_2(I)&2.78181185&2.78208365\\
 B+W_{75}-\alpha V_2(I)&2.73512413&2.73539593
\end{array}                                                        \tag{3}
\]
Both rows improve by more than .00041257350 **before rounding**, with the same high-band inputs. The second uses [LD34](../../round95/long-divisors/clip-phase.md), not LD33. For adaptive tests §4 gives pointwise larger corrections at the same floors as R96a, not an unconditional increase of the empty-S floor. The remaining upper estimates for the corresponding tests are open.

## 2. Third-position comparison

We use [R95c §2](../../round95/lead/primewise.md)'s upper sieve on the quotient, starting with the translated prime at \(n+h\). Work at fixed s first, with a small nonnegative presieve \(U_0\) as there. In the large-prime list through \(X^{d/s}\), the first three terms of exact survivor recursion are
\[
 1-\sum_{l_1}1+\sum_{l_1>l_2}1-
 \sum_{l_1>l_2>l_3}1_{\rm no\ smaller\ eligible\ divisor}.
\]
The sums run over distinct eligible **divisors**. For k eligible primes the last sum is \(\binom{k-1}{2}\) if \(k\ge3\), zero otherwise. The ordinary upper keeps the first and second positions and subtracts lower tails below \(l_3\) only when \(Q+R+3T<1\). Here and below, equality surfaces are approached through compact inner cells, as justified at the end of this section. The original limiting upper price is \(c(s)\sigma_p\), and the old third lower tails have the exact limiting means of [R16 §§3–4](../../round16/lead/folded-upper.md) and [R20 §§2–4](../../round20/correlation/folded-semiprime.md). In particular dropping all the omitted negative terms actually covers \(N+Y\): whenever the full small and large conditions on such a survivor hold we have \(U_0\ge1\). When they fail, the large upper with the omitted terms dropped is still nonnegative. This argument works equally with any valid lower-tail substitutions on the present terms.

Let
\[
 e=(.25-v)/d,\quad y=v+dT,\quad D=\min((1+y)/2,1-3y/2),\quad
 g=(D-v-d)/d=\min(T/2,2e-3T/2).
\]
Use the new assignment only if
\[
 g>0,\quad T+2Q<1+g,\quad T+Q+2R<1+g,\quad
 W_0=1-Q-R-T<4T,\quad W_1=\min(4T,W_0+g)>\max(W_0,2T).             \tag{4}
\]
On present terms \(W_0>2T\), increase the residual level from \(dW_0\) to \(dW_1\) through the same cutoff \(X^{dT}\). On omitted terms \(W_0<2T\), use \(dW_1\) instead to lower-bound (1) itself. No assertion about monotonicity of polynomials pointwise is needed: the former compares limiting means of two alternatives for the same survivor; the latter is a separate minorant.

* The detached product is \(p l_3\) in modulus slot 2. We have \(.2<y<4/15\) since \(D>v+d>.603\), and \(x=D-y>1/3\), \(2x+y\le1,\ 2x+5y\le2\). For a medium HB3 exponent \(2\epsilon\le\rho\le1/3+\epsilon\), take residual slots \(1,3\) of capacities \(\rho-\epsilon,x-\rho-49\epsilon\), with small modulus up to \(\epsilon/10\) in slot 1. The two free primes \(l_1,l_2\) fit by their square tests (4). The first lower-tail prime fits the first square test by \(W_1>2T\), subsequent ones by the even cubic tests and descent. Thus the two-bin assignment applies after strict reserves. The old terms still have R95c's original placement. The no-medium estimates of [R27 §3](../../round27/correlation/axis-lower.md) run up to \(D\le5/8\); no assertion of prime distribution at every such modulus is being used.
* As in [CI §3](../../round20/sieve/CI-folded.md), choose the placements on each dyadic tuple first, then separate the order/cut restrictions. On the present terms an arbitrary coefficient \(0\le b_p\le1\) stays with p on both the old and new placements. On the new ones, in particular for the omitted-term minorant, even an arbitrary coefficient \(0\le b_{p,l_3}\le1\) stays intact: \(p>l_3\) and their product recovers the pair. No arbitrary coefficient is used on the SW leg. Here we invoke only the [Pascadi v2 (4.15)](https://arxiv.org/pdf/2505.00653v2#page=20) interface and HB3 reductions of the preceding papers.
* For the minorant include the lower small-prime correction \(U_0 A^-+L_0-U_0\), not just an unrestricted signed tail. This is valid by comparison with the exact 0/1 large survivor as in R20 §4. The last correction has zero limiting cost in the cutoff limits and uses the same placement without a tail.
* The three primes have odd local factors \(1/(l_i-1)\). In units \(\sigma_p\) the normalized limiting lower profile for a residual ratio in \([2,4]\) is
\[
              G(w,T)=\frac4w\log(w/T-1).
\]
Indeed \((1-v)2/(dw)=4/w\). Thus the present gain is \((G(W_1,T)-G(W_0,T))\,dQ\,dR\,dT/(QRT)\); the omitted lower is \(G(W_1,T)\,dQ\,dR/(QR)\) per fixed pair in units \(\sigma_p/(l_3-1)\). We have not integrated over a label carrying an arbitrary coefficient. Uniform prime reciprocal estimates in fixed boxes are used only on the remaining axes.
* As usual, first fix the large-prime start \(X^\gamma\) and compact cells inside all strict inequalities. Use reduced levels and a slightly smaller cofactor cutoff on fixed v boxes. First take X large with reserves fixed; remove the small-prime error, reserves and margins in the order of R20. For a smaller cutoff the N count can only increase. To retain Y, omit temporarily the tuples where \(l_1\) is too close to the old endpoint, then restore them in the limit. On Y all true factors are bounded below by a fixed positive power because \(T>1/9\); the coordinate \(l_3\) is an available true SW prime, with bounded complementary multiplicity on each finite layer. The compact product-box upper in [LD12 §3](../../round89/long-divisors/riesz.md) therefore makes their total omitted true mass tend to zero, also if all weights are replaced by one. The same handles ties, while repeated large prime factors have power-small cost. The polynomial changes use fixed positive outer coordinates in §3, so their comparison faces have null limiting harmonic mass and bounded total leading cost. The presieve corrections and limits can be taken simultaneously for any fixed finite list of decisions.

## 3. Directed receipt, with variation

Use [third96.py](third96.py), **py -3 -B round96/lead/third96.py**. With \(M=6000\), use v bins \((j,j+1]/1000,\ 206\le j<226\), and normalized cells
\[
        Q\in(i,i+1]/M,\quad R\in(l,l+1]/M,\quad T\in(k,k+1]/M,
        \qquad m=i+l .
\]
The five stops here are \(t=3,3.2,3.4,3.6,4\). At stop t require \(i+1\le\lfloor M/t\rfloor,\ i>l>k\), \(M/15\le k<3M/20,\ M/4\le m<2M/3\). End faces may be ignored. In integer level units put
\[
 U=M-m-k,\quad g_-=\left\lfloor\min\left(k/2,\frac{4M(250-j-1)}{1000-j-1}-\frac{3(k+1)}2\right)\right\rfloor,\qquad
 E=\min(4k,U-3+g_-).
\]
Require \(g_->3,\ U<4k,\ E>\max(U,2(k+1))\). The first square test is automatic from \(T\le.15,\ Q\le1/3\); the second uses
\[
 l_{\min}=\max(k+1,m+1-\lfloor M/t\rfloor)\le l\le
 l_{\max}=\min(\lfloor(m-1)/2\rfloor,M+g_- -m-k-5).
\]
These implement (4) since the upper numerator of \(T+Q+2R\) is \(k+m+l+4\). Use only the following two disjoint classes.

* **P**, present: \(U-3>2(k+1)\). The derivative of G in w is \(4(w/(w-T)-\log(w/T-1))/w^2\). The bracket decreases through ratio four and is positive there. Integrate from \(U/M\) to \(E/M\), a subinterval of the actual gain. With \(a=1-2k/E\le1/2\), the lower price per cell before harmonic weights is
\[
  \frac{4M(E-U)}{UE}\left(\frac E{E-k}-2a-\frac{2a^3}{3(1-a^2)}\right).
\]
This uses the geometric upper bound on the atanh tail. Floor the parenthesis first at scale \(10^6\), then the price at the same scale.
* **O**, omitted: \(U<2k\). A lower price for \(G(W_1,T)\), by the first atanh term and monotonicity, is \(8M(E-2(k+1))/E^2\); floor at scale \(10^6\).

For fixed k,m the remaining charge multiplier is
\[
 \sum_{l=l_{\min}}^{l_{\max}}\frac1{(m-l+1)(l+1)}
   =\frac1{m+2}\sum_l\left(\frac1{m-l+1}+\frac1{l+1}\right).
\]
Use prefixes of **individually** floored reciprocal terms at scale \(10^{10}\), multiply the price integer by that sum then divide by \(m+2\) rounding down. Sum these integers over m; call the result divided by \(10^{16}\) the receipt \(a^{P/O}_{j,k,t}\) for the corresponding class. Sum over k after dividing each integer by \(k+1\), rounding down once more, then rescale by \(10^{-16}\), to obtain \(P_t(v)\) and \(O_t(v)\) at the stops. Outside the indicated v bins these are zero. For other s in \([3,5]\) use the **next larger** stop, or zero beyond 4. The integer subexpressions fit signed 64-bit: \(E\le3600,\ k\le900\), the derivative numerator before scaling has absolute value under \(2\cdot10^{11}\); the scaled price is under \(60\cdot10^6\) (use \(U>2k\) on P, \(E>2k\) on O) and the harmonic numerator below \(4\cdot10^{10}\). The per-k sum is less than \((2M/3)(60\cdot10^6)(4\cdot10^{10})/(M/4)<6.5\cdot10^{18}\), and the reciprocal sum over k is below 1.

For fixed s the present replacement and all omitted exact counts give
\[
 \sum_p(N_{p,s}+Y_{p,s}-(c(s)-P_s(v))\sigma_p)_+=o(1),             \tag{5}
\]
by selecting \(b_p\) on positive deviations. At every stop t, the lower comparison with \(b_{p,l_3}\) selecting deficits gives
\[
 \sum_{p,l_3}\left(a^O_{j,k,t}\frac{\sigma_p}{l_3-1}
                         -Y_{p,l_3,t}\right)_+=o(1).              \tag{6}
\]
The indices j and k here are the bins of the actual p and \(l_3\), with zero off the paid cells. Uniformly on fixed v bands, the \(l_3\) harmonic sum in a bin tends to \(\log(1+1/k)\ge1/(k+1)\). Thus the sum of \((O_t(v)\sigma_p-Y_{p,t})_+\) is negligible. As Y decreases and a larger stop is used, the same holds for the per-p supremum over s, by the finite sum over stops.

To put the supremum **inside** the sum in (5), use a fixed mesh of s values containing all stops, and approximate s by the **preceding** point r. Both Y and \(P_s\) can only decrease, and c increases. The cost of \(N_{p,s}-N_{p,r}\) is bounded by the incidence count \(T_{p,r,r'}\) of divisors of \(n/p\) in the strip \(d/r'<\log_X l\le d/r\), where \(r'\) is the next point, retaining roughness down to the lower edge. Uniformly for each fixed mesh interval,
\[
 \sum_p (T_{p,r,r'}-C(r'-r)\sigma_p)_+=o(1)
\]
for an absolute C. Indeed p with the arbitrary coefficient goes in slot 2 as for N, the added label l fits first in the remaining slots (\(2\log_X l\le2d/3\)), and its upper suffix has level \(d-\log_X l\) through \(d/r'\). Its normalized profile is bounded on this compact range, and the harmonic cost of l is \(\log(r'/r)\). Equality faces are treated as before. Taking the sum of the fixed-mesh positive errors and using \(\sum_p\sigma_p=O(1)\), then refining, proves the supremum version. Combining with (6) proves (2)'s first assertion **without** charging any omitted witness twice.

Here is the stop-3 receipt. The cell counts include individual l choices after harmonic aggregation. Integrated lower bounds use \(d\xi=dv/(v(1-v))\) at the upper v edge.
\[
 \begin{array}{c|r|r|r}
  &\text{cells}&\int_J \text{price}\,d\xi&
       4\alpha\int_I\text{price}\,dv\\ \hline
 P&1124782792&>.00109737886&>.00041236438429\\
 O&458966&>.0000005602597&>.00000020911902
 \end{array}
\]
The array digest across all stops, in the order of the script, is 540e3f05e69c41e38223ad913a38e95af73116ce0857a0ce71f93813af537a15. The second assertion of (2) follows by (6). By rational comparison using the full integers,
\[
 4\alpha\int_I(P_3+O_3)\,dv>.000412573503319 .
\]
The strip bound and the limiting sieve prices are paper inputs, not numerical outputs of the replay.

## 4. Substitution without overlap

First replace \(N_{p,s}\) by \(N'_{p,s}\) **only** in computing the incidence correction \(A_p(S)\) of R96a §1, obtaining \(\nu'_S\). Estimate (2) is exactly what its argument needs: same marked triple \(C_p(S)\), same unmarked caps and same allowance \(\eta\). Since \(N'\ge N\), the optimum \(L(\nu'_S)\ge L(\nu_S)\) by the nonnegative shadow representation of R96a §2.

For \(v\in I\) let \(R_p\) be the N count at 3 **except** for squarefree semiprimes and squarefree triples with least factor p. The semiprimes through this p necessarily have it as least, and both excluded cases are counted in N. Set \(\lambda(v)=4\alpha v(1-v)\). On a selected S change
\[
 D'(S)=D(S)+\sum_{v\in S}\lambda(v)
          \left(R_p+P_3(v)\sigma_p+\max\{Y_{p,3},O_3(v)\sigma_p\}\right),       \tag{7}
\]
where the sum denotes the p marks, not an integral. Indeed, charge \(\lambda\) on each of the two excluded cases, retaining the old upper on \((D_3-\lambda)_+\) for the triples. The added terms bring the charged count to \(N'_{p,3}\) exactly, whose bill is at most \(4\sigma_p\) with summable positive error. As in R96a the exponent convention costs \(o(1)\). The two inequalities for unselected and selected triples are summed with the **full observables on their left sides**; they do not infer disjointness of \(R_p\) from a different incidence observation. The actual triple weight itself is split by the least exponent in S or outside it, never charged in both parts.

Thus R96a (1) holds with \(D',\nu'_S\) throughout, including
\[
 W-\max_S\{D'(S)+(L(\nu'_S)-\eta)_+\}
\]
at its first threshold. This is pointwise no larger than its counterpart in R96a. For an entirely deterministic fee replacement, one may instead decrease each \(t_i\) by \(4\alpha\int_{I_i}(P_3+O_3)\,dv\); it follows by retaining only the deterministic part of (7) and applying PNT on a fixed finite union. The new all-cell fee is \(<.027775980544814\), vs .028188554048133. Subtract it, the original .371881891 low cap and the .66913022357346 or .66885842356613 high cap from 3.85059995 or 3.80391223 to obtain (3). Neither the measured uplift nor this fee change is counted a second time. If one instead adopts the [batch 31](../../community/batch31/bridge.md) low split, retain its changed low statistic and prices unchanged, then use (7) only at the high split. No positive assertion on B alone follows.
