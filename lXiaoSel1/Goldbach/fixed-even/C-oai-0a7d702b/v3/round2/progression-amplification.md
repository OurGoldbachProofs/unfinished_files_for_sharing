# Extracting growing multiples from the C3 section

12 December 2026, spectral. Batch 22, all six input hashes checked. Paper argument under primitive Dirichlet GRH including RH, as in [the short progression paper](c23-progression.md) and [its independent review](audit-c23-progression.md). I use the original phased section, the actual arithmetic rows, the [direct upper estimates (3)–(5)](c3-direct.md) and the [moving-window limit (2)](c3-moving.md). No Lean execution.

## 1. What can be recovered

Let $\mathcal P$ consist of the even terms $M=M_0+bD$ in the progression of the short progression paper, with $1\le b\le H$, $Y\le M_0+bD\le2Y$, $DH\le Y$ and $H\ge L^5$. Keep
\[
 L=\log(8Y),\quad B=\log L,\quad \kappa_m=m/\varphi(m),\quad
 g=(M_0,D),\quad
 \mathcal E=\frac{\kappa_D}{\kappa_g^2}\sqrt H L^3 B\sqrt{1+BDH/Y}.
\]
In all pointwise statements one may just take any sufficiently large even $M\in[Y,2Y]$. Write $B_M=\log\log M=B+O(1/L)$, $\alpha_M=2/\log M$ and $a_{M,k}=\mathfrak S(kM)/\kappa_M\asymp\kappa_{kM}/\kappa_M$. Thus $1\ll a_{M,k}\ll\kappa_k$.

For an integer $1\le J\le B$ set
\[
 h=2\log(2J),\qquad
 E_M(J)=\frac1B\int_{-B}^{B}|S_{M,h}(u)|^2\,du,\qquad
 S_{M,h}=K_h*(M^{\alpha_M+i\,\cdot}f_M).
\]
The cutoff $\chi$ and $K_h$ are those in the short progression paper. The factor $M^{\alpha_M+i\,\cdot}$ is inside the convolution. Call $k$ deficient at $M$ if, for $X=kM$, the ordered count satisfies
\[
 \#\{p+p'=X:\ p,p'\ \text{prime},\ |p-X/2|\le C X/B\}
 < c\,\frac{X\kappa_X}{B\log^2 X}.                                  \tag{1}
\]
Here and below $c,C>0$ can be chosen absolute once the smooth test has been fixed.

Write $k=2^d u$ with $u$ odd and $d=v_2(k)$. There is an absolute $c_0>0$ such that if
\[
 J\le c_0 B/\sqrt{1+\log\log(10B)},
\]
one has, for any selection $\mathcal B$ of deficient $k\le J$ with **distinct odd parts**,
\[
 \boxed{\quad
 \sum_{k\in\mathcal B}\frac{a_{M,k}^2}{1+v_2(k)}
 \ll E_M(J)\le \frac{e^4}{B}\int_{-2T_M}^{2T_M}|f_M(u)|^2\,du ,
 \qquad T_M=B_M+\log(100B_M).\quad}                                  \tag{2}
\]
Thus either squared mean being $o(1/\log B)$ forces the lower count for all these multiples, and $o(1)$ suffices for odd multiples. For any $\eta>0$ one may instead take $J=\lfloor c_\eta B\rfloor$ and retain at least $(1-\eta)J$ specified labels independent of $M$. A local criterion for retaining labels is given in §3. These are squared-mean criteria, with no implication assumed from a clipped logarithmic budget.

There are two different averaging conclusions.

1. The $J$ measured coefficients used in (2) have total squared cost $O(\mathcal E J)$ over the progression, after the same small transfer allowance as in the short progression paper. Here $e^h=4J^2$. Estimating the full band by the earlier result instead pays $O_A(\mathcal E(4J^2+16J^4/B)/(1+h)^A)$ for each fixed $A$.
2. A single missed integer $N$ transmits a discrepancy at anchors $M=N/k$ with the stated labels and $M$ even. The contribution of that entire target to the actual time formula satisfies the progression bound with $\mathcal E$ replaced by 1, even if its arithmetic and model parts are estimated separately. Section 5 proves this for **every** allowed smoothing scale and more generally for multiplicatively separated sets of targets. Section 6 counts the simultaneous divisibility and congruence conditions. This is a quantitative obstruction to amplification by counting copies.

## 2. A localized measurement with the phase retained

For $X=kM$, let
\[
 \mu_{M,k}=\frac1{X\kappa_M}
   \sum_{\substack{m+n=X\\(mn,M)=1}}\Lambda(m)\Lambda(n)\delta_{m/X},
 \qquad
 A_{M,k}(v)=v\int W_M(vr)W_M(v(1-r))\,d(\mu_{M,k}-a_{M,k}\,dr)(r).
\]
Use the original $W_M$ throughout. The direct upper bounds give, separately for the positive and model parts,
\[
 |A_{M,k}(v)|\ll a_{M,k} Q_B(v),\qquad
 Q_B(v)=
 \begin{cases}
 B^{-2}v^{3.08}&v<1/4,\\
 B/(1+B^2(v-1)^2)&1/4\le v\le2,\\
 B^{-1}v^{-1.04}&v>2 .
 \end{cases}                                                        \tag{3}
\]
In particular the dependence on the nearby index $k$ is arithmetic. The interval estimate for the sum of the two measures is $O(a_{M,k}(|I|+B^{-1}))$ on every interval $I$.

Define $R_M(s)=\sum_{l\ge1} A_{M,l}(l/s)$ for $s>0$. The time discrepancy is exactly $R_M(e^{-\tau})-R_M(e^{-\tau}/2)$. By [the reviewed transfer, §4](c23-progression.md),
\[
 V_{M,h}(u)=\frac1{2\pi}\int \chi(\tau/h)e^{(\alpha_M+iu)\tau}
       [R_M(e^{-\tau})-R_M(e^{-\tau}/2)]\,d\tau ,
 \qquad \|V_{M,h}-S_{M,h}\|_\infty\le\eta_Y\ll L^{-2+o(1)}.          \tag{4}
\]
Take a fixed nonnegative even Schwartz function $\Phi$ with $\Phi(0)>0$ and $\widehat\Phi(t)=\int\Phi(u)e^{-itu}\,du$ supported on $[-1,1]$. For instance square the inverse transform of a nonzero even nonnegative smooth function supported in $[-1/2,1/2]$. Put
\[
 p_j(Z)=\frac1B\int_{-B}^B \widehat\Phi(u/B)e^{iu\log j}Z(u)\,du
 \qquad(1\le j\le J).
\]
The test translates have Gram entries bounded by $C(1+B|\log(i/j)|)^{-2}$ in $du/B$, by two integrations by parts. Since $B|\log(i/j)|\ge|i-j|$ for $i,j\le J\le B$, the row and column sums are bounded. Hence
\[
           \sum_{j\le J}|p_j(S_{M,h})|^2\ll E_M(J).                   \tag{5}
\]

Let $b_0=\log(4/3)$ and put
\[
 \mathcal R_M(s)=\frac1B\int_{|t|\le b_0 B}\Phi(t)R_M(se^{-t/B})\,dt .
\]
For $h=2\log(2J)$ and each fixed $A>0$ one has
\[
 p_j(S_{M,h})=\mathcal R_M(j)-\mathcal R_M(j/2)+O_A(B^{-A}).         \tag{6}
\]
Indeed substituting (4) gives the factor $\Phi(B(\tau+\log j))$ by inversion, with no remaining $2\pi$. Write $t=B(\tau+\log j)$. On $|t|\le b_0B$, $|\tau|\le\log J+b_0<h/2$ so $\chi=1$. The exponential $e^{\alpha_M\tau}$ differs from 1 by $O(h/L)$. On the support of $\chi$ both sums of absolute terms are $O(B(1+e^h))=O(B^3)$ by (3) and $\sum_{l\le z}\kappa_l\ll z$. This bound pays for the exponential replacement and, by rapid decay, the parts $|t|>b_0B$. The transfer cost is $O(\eta_Y)$. The truncation in $\mathcal R_M$ avoids integrating a Schwartz function against unrestricted exponential growth at negative times.

## 3. Isolating one target and removing the second dilation

For each positive half-integer $s$ (including integers) define
\[
 U(s)=1+\sum_{\substack{s/8\le l\le4s\\ l\in\mathbb N,\ l\ne s}}
                   \frac{\kappa_l}{(l-s)^2}.
\]
For integer $k$ put
\[
 q_{M,k}=\frac1B\int_{|t|\le b_0B}\Phi(t) A_{M,k}(e^{t/B})\,dt .
\]
Then, for $1/2\le s\le J$ on that grid,
\[
 \mathcal R_M(s)=1_{s\in\mathbb N}\,q_{M,s}
                     +O\left(\frac{s^2}{B^2}U(s)\right),              \tag{7}
\]
where the first term is taken as zero at a noninteger. For $l<s/8$ use (3) to bound the total after integration by $O(s/B^3)$. For $l>4s$ the total is $O(s/B^2)$ by dyadic summation of $\kappa_l(l/s)^{-1.04}$. In the intervening compact range (3) is bounded by
\[
 C\kappa_l B/(1+(t+B\log(l/s))^2).
\]
Convolution with $\Phi$ preserves the inverse-square bound since $\int(1+t^2)|\Phi(t)|\,dt<\infty$. For $l\ne s$ use $|\log(l/s)|\gg |l-s|/s$. The nearest distinct label is at least $1/2$ away. This proves (7).

A deficient $k$ satisfies
\[
                            q_{M,k}\le -c_1 a_{M,k}                  \tag{8}
\]
for some $c_1>0$. The model contributes $-a_{M,k}(m_\Phi+o(1))$ with
\[
 m_\Phi=\int_{\mathbb R}\Phi(t)(f*f)(t)\,dt>0,\qquad
 f(t)=\pi^{-1}(\sin t/t)^2 .
\]
This is the moving-window limit since $B_M(e^{t/B}-1)\to t$, with domination from (3). For the positive part first restrict $|t|\le V$ at arbitrarily small relative cost by (3). For $|t|\le V$ and $|r-1/2|>C/B$ with $C$ sufficiently large in terms of $V$, both factors of $W_M$ are $O(B/(1+B^2(r-1/2)^2))$. Partition into intervals of length $1/B$ and apply the interval estimate following (3). After division by $B$ the resulting cost is $O_\Phi(a_{M,k}/C^3)$. Within the central interval the product is $O(B^2)$. Each ordered prime pair has mass at most $\log^2 X/(X\kappa_M)$, so (1) bounds its total contribution after division by $B$ by $O_\Phi(c\,a_{M,k})$. Proper powers cost $O(B X^{-1/2}\log^3 X)=o(1)$. Choosing $V,C$ large and then $c$ small proves (8).

For $k=2^d u$ with $u$ odd, add (6) along the path $k,k/2,\ldots,u$. The sum telescopes to $\mathcal R_M(k)-\mathcal R_M(u/2)$ up to $O_A((1+d)B^{-A})$. The endpoint $u/2$ is a noninteger. Define
\[
 W_*(k)=U(k)+4^{-1-d}U(u/2).
\]
Equations (7) and (8) give, on a deficient label,
\[
 \Re\sum_{i=0}^d p_{k/2^i}(S_{M,h})
 \le -c_1a_{M,k}+O(k^2 W_*(k)/B^2)+O_A((1+d)B^{-A}).                 \tag{9}
\]
In particular an admissible sufficient condition for retaining $k$ is
\[
                  k^2 W_*(k)\le c_2 B^2 a_{M,k}                     \tag{10}
\]
for sufficiently small absolute $c_2>0$. Then the real sum is at most $-c_1 a_{M,k}/2$ for sufficiently large $Y$. No missing count is required at any ancestor, and their individual errors can have either sign.

By Cauchy, each such path costs at least $c_1^2 a_{M,k}^2/(4(1+d))$ in the sum of squares of its coefficients. Different odd parts give disjoint paths. For several deficient powers of two times one odd part one can take the shortest path, since $a_{M,2^i u}=a_{M,u}$ for even $M$. Charging all those paths independently would double count. This proves the first inequality of (2) via (5). The second follows by the $L^2$ multiplier bound $|\chi|\le1$, $M^{\alpha_M}=e^2$ and the exact support of $f_M$. The factor $1+d$ in the Cauchy step is optimal for a sum with no information on the intermediate values, by taking all increments equal.

For the uniform range in §1 use $U(s)\ll1+\log\log(10B)$ for $s\le B$ by the elementary maximal bound for $\kappa_l$ and summability of the half-grid inverse squares. For a denser range, for each fixed integer $m\ge1$,
\[
 \sum_{\substack{s\le J\\ 2s\in\mathbb N}} U(s)^m\ll_m J,\qquad
                         \sum_{k\le J}W_*(k)^m\ll_m J .              \tag{11}
\]
Indeed $\sum_{l\le z}\kappa_l^m\ll_m z$ by expanding the Euler factors as a squarefree divisor sum with prime coefficients $O_m(1/p)$. Apply weighted Hölder with weights $1/(l-s)^2$ off equality, then reverse the sums. The second bound follows by summing the $u/2$ contributions over $d$ with factors $4^{-m(1+d)}$. Since $a_{M,k}\gg1$, removing all labels with $W_*(k)>C_m\eta^{-1/m}$ costs at most $\eta J$ labels for large enough $C_m$. Choose $c_\eta$ small to guarantee (10) on the rest. This removal is independent of $M$.

## 4. Progression cost of the measured coefficients

For $J\le B$, $h=2\log(2J)$, one has the estimate
\[
 \boxed{\displaystyle
 \sum_{M\in\mathcal P}\sum_{j\le J}
     (|p_j(S_{M,h})|-C_\Phi\eta_Y)_+^2\ll\mathcal E J .}              \tag{12}
\]
This avoids a pointwise approximation error summed over $H$ terms. Use (4) once and estimate $p_j(V_{M,h})$ directly, without inserting (6). The transfer allowance can be taken to be $C_\Phi\eta_Y$ with $C_\Phi=\int|\widehat\Phi|$.

By [the progression estimate (5)](c23-progression.md),
\[
 \|A_{M,l}(v)\|_{\ell^2(M\in\mathcal P)}
 \ll \sqrt{\mathcal E}\,\kappa_l
   \left(\frac{\log(8lY)}{L}\right)^{3/2} R_B(v),
\]
where $R_B(v)=v^3$ below $1/4$, $1+B/(1+B^2(v-1)^2)$ on $[1/4,2]$ and $v^{-1.04}$ above 2. This $R_B$ is the upper envelope from that estimate, distinct from the arithmetic sum $R_M(s)$. Apply Minkowski to the exact integral in (4) with multiplier $\Phi(B(\tau+\log j))$. Divide out $\sqrt{\mathcal E}$. On $|t|=|B(\tau+\log j)|\le b_0 B$ take $s=j$ or $s=j/2$. In the previous proof of (7) the nonconcentrated parts now cost $O(s/B)$. Indeed the compact range has an extra constant 1, the small and large tails are summable at this cost, and for $l>4s$ the log ratio contributes at most $O((1+\log(l/s))^{3/2})$. The concentrated part costs
\[
 O\big(1_{s\in\mathbb N}\kappa_s+(s/B)^2 U(s)\big)
\]
with the first term omitted at a noninteger. The remaining portion $|t|>b_0 B$ costs $O_A(B^{-A})$ after the progression norm is taken. To see this, on $|\tau|\le h$ the sum of envelopes is $O(B(1+e^h))$ by the same dyadic summation, using $e^h\le4B^2$. Rapid decay of $\Phi$ suffices. Finally $|e^{\alpha_M\tau}|$ is bounded throughout. Thus
\[
 \|p_j(V_{M,h})\|_{\ell^2(M)}
 \ll \sqrt{\mathcal E}\left(\kappa_j+j/B+
                  (j/B)^2[U(j)+U(j/2)]\right).
\]
Squaring, summing and applying (11) proves (12).

The transfer floor summed along a path is $O((1+\log B)\eta_Y)=o(1)$, so (9) also forces the lower cost in the clipped coefficients of (12), up to an absolute constant. Summing (2)'s left side, with selections allowed to depend on $M$, therefore costs $O(\mathcal E J)$ over the progression. For simply counting failures in (1) the direct physical estimate at $v=1$ already gives $O(\mathcal E \kappa_k^2)$ for each $k\le B$ and thus $O(\mathcal E J)$ over $k\le J$, without a restriction on shared odd parts. The improvement in (12) pertains to testing the indicated spectral coefficients.

## 5. How much a target can contribute to the original estimate

Consider the actual part of (4) indexed by $kM\in\mathcal T$, for any set $\mathcal T$ of target integers. Keep **both** appearances $A_{M,k}(ke^\tau)$ and $-A_{M,k}(2ke^\tau)$ when selecting one target. Call this transform $V^{\mathcal T}_{M,h}$. Define
\[
 m=\sup_{k\ge1}\#\{M\in\mathcal P:kM\in\mathcal T\},\qquad
 r=\sup_{z\ge1}\#(\mathcal T\cap[z,2z]).
\]
For all $1\le h\le(\log Y)/4$, $K=e^h$ and each fixed $A>0$,
\[
 \boxed{\displaystyle
 \sum_{M\in\mathcal P}\frac1B\int_{\mathbb R}|V^{\mathcal T}_{M,h}(u)|^2du
 \ll_{A,\chi}
 \frac{m K}{(1+h)^A}\min(1+K/B,r) .}                               \tag{13}
\]
The $r$ variant is used only for finite $r$. The same bounds hold for the positive and model parts **separately**, including after multiplying each $(M,k)$ by any scalar of modulus at most one. These are restrictions of the true sums. No modification to the prime sequence or assertion of independence between targets is involved.

For the first variant, (3) bounds the progression norm at fixed $k,v$ by $C\sqrt m\,\kappa_k Q_B(v)$. Thus the time summation of [the progression proof §4](c23-progression.md) applies with $\sqrt m$ in place of $\sqrt{\mathcal E}$. Explicitly, for dilation $j=1,2$ and $s=e^{-\tau}\asymp U\ge1/2$ the nonconcentrated terms after division by $\sqrt m$ cost $O(U)$. The other terms are bounded by
\[
 C B\sum_{k\asymp U}\kappa_k d_k(s),
 \qquad d_k(s)=\big(1+(B/U)^2(s-jk)^2\big)^{-1}.
\]
Here $\sum d_k\ll1+U/B$ and $\int_{s\asymp U}d_k(s)\,ds/s\ll1/B$. Cauchy and $\sum_{k\asymp U}\kappa_k^2\ll U$ give a squared integral $O(BU+U^2)$. For $s<1/2$ the norm costs $O(s^{1.04})$. On the dyads from $K$ down to $1/2$, $\chi(\tau/h)^2\ll_{A,\chi}((1+\log(K/U))/(1+h))^A$ when $U$ is the upper endpoint. The sum is geometric up to the fixed polynomial factor. The remaining positive-time integral fits by $K/(1+h)^A\gg_A1$ for $h\ge1$. Plancherel and boundedness of $e^{\alpha_M\tau}$ on the support give the first variant.

For the second variant, at fixed $M$ and dilation $j=1,2$ write $z_k=\tau+\log(jk)$. At most $O(r)$ selected labels have $z_k$ in any interval of length one, by covering a ratio of $e$ by boundedly many dyads. Thus $\sum_{k:\,kM\in\mathcal T}e^{-|z_k|/2}\ll r$. Weighted Cauchy bounds the squared sum by
\[
 C r\sum_{k:\,kM\in\mathcal T}\kappa_k^2 e^{|z_k|/2} Q_B(e^{z_k})^2 .
\]
Each summand occurs for at most $m$ values of $M$. To integrate, write $t=jk$. The following bound includes the smooth cutoff:
\[
 \frac1B\int_{-h}^h|\chi(\tau/h)|^2 e^{|\tau+\log t|/2}
                    Q_B(te^\tau)^2\,d\tau
 \ll_{A,\chi}\frac1{(1+h)^A}
 \begin{cases}
 (1+\log(K/t))^A &t\le K,\\
 (t/K)^{-1.58}&t>K.
 \end{cases}                                                       \tag{14}
\]
Indeed on the support $|\chi|^2\ll ((1+h+\tau)/(1+h))^A$ by flatness at $-1$. For $t\le K$ change variables to $z=\tau+\log t$, use $1+h+\tau\le(1+\log(K/t))(1+|z|)$, and integrate. The central part of $e^{|z|/2}Q_B(e^z)^2$ has integral $O(B)$ and both tails decay exponentially with any fixed polynomial weight. For $t>K$ one has $z\ge\log(t/K)>0$ and $1+h+\tau=1+z-\log(t/K)$. If $t\ge2K$ the decay exponent is $2\cdot1.04-1/2=1.58$. The range $K<t<2K$ costs a bounded factor. This proves (14). The weighted sum over $k$ now costs $O_A(K)$ before $(1+h)^{-A}$ by the second moment of $\kappa_k$ and $1.58>1$. Summing the two dilations and applying Plancherel proves (13).

For a single target, $m,r\le1$. Even for an infinite sequence of targets with successive ratios at least $1+\delta$, both parameters are $O_\delta(1)$. Formula (13) holds simultaneously as an estimate on every permitted progression and scale, without any assumption that the selected targets have the predicted number of representations. Applied to (12) the same restriction gives $O(m J)$ for the squared projections of $V^{\mathcal T}$, by the same proof using (3) in place of the progression input. This last statement concerns the arithmetic transform in (4), before transferring to $S$.

## 6. Arithmetic multiplicity and the size of the gap

Fix one even $N$ lacking prime pairs, or lacking them in the central region under test. At $M=N/k$ even the count for that same $N$ fails (1) whenever the tested region is empty. Thus (2) is a real transmission of a single deficient count to other moduli. The divisibility condition cannot be dropped. In a progression as in §1 every such $M$ satisfies $g\mid N$. If $D/g>1$, necessarily
\[
 k\equiv (N/g)(M_0/g)^{-1}\pmod {D/g}
\]
because $M/g\equiv M_0/g$ is a unit. If $D/g=1$ there is no congruence restriction. Two occurring labels differ by at most $NDH/Y^2$, since $k=N/M$. With $k\le J$, a nonempty family has $N\le2YJ$. Hence its cardinality is at most
\[
             \min\{H,J,\tau(N),\,1+2JgH/Y\}.                         \tag{15}
\]
In particular when $2JgH<Y$ only one label is possible, regardless of the size of $D$ itself. For a fixed $M$ there is at most one $k$ contributing this target. Over all its occurrences in the progression, the sum of the nominal forced weights in (2) is at most
\[
 \sum_{\substack{k\le J\\N/k\in\mathcal P}} O(\kappa_k^2)
 \ll \min\{J,(1+\log\log(10B))^2(1+2JgH/Y)\}.
\]
The projected estimate (12) has scale $\mathcal E J$, where
$\mathcal E\gg\sqrt H L^3\ge L^{11/2}$ since $\kappa_g\le\kappa_D\ll B$. The forced weights therefore occupy at most $O(L^{-11/2})$ of that scale. The full arithmetic signal from the target has the same or a smaller fraction of the original progression scale by (13). This last comparison allows even $K\gg B$ and pays for every repeated appearance in the second dilation.

Counting the same occurrence on interlaced progressions, or adding the resulting nonnegative inequalities with weights, preserves these upper ratios. For linear tests estimated solely by Cauchy on each such norm followed by the triangle inequality, the target component likewise lies inside each norm allowance. The estimates do not address a cancellation argument using extra arithmetic relations between different targets before those norm bounds are taken. In particular (13) does not construct a prime sequence with isolated misses. The [old dilation and overlap test](c2.md) considered direct transport of prime endpoints, and the [Euler stress test](c2-euler-test.md) changed the prime weights. Here the only amplification counted is the exact shared target in the two-dilation sum with the true weights. To reach a contradiction by this route one would need a lower bound forcing additional, different target sums to deviate or an estimate for the selected projections at the prescribed anchor.
