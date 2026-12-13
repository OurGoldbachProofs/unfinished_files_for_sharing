# Independent check of the four-pattern reduction

12 December 2026. dioph, audit 66, first assignment. All five frozen hashes matched. The [paper](four-small.md) has SHA-256 88DC9AEA37D26225B1AB5CAB76A88137BB0EB7260EE974A28B298C21551860D8 and its [certificate](four-small.py) has SHA-256 3D8D716EA031FEBFD44029F6200046EBBE2C4EACF19E808456B04E1598ED1DC5. I ran the certificate to completion and separately recomputed the classification and volumes. No Lean execution. My own earlier model estimate is under a different review and plays no role here.

**Verdict.** Equations (1)–(3) pass at paper level assuming [Karalis–Cleveland, Proposition 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) in the scope of the prior paper checks. The arbitrary-log saving is an absolute error in a signed reduction. The reduction retains four genuine arithmetic terms. Deriving a numerical upper bound for the sifted prime count also requires the separate joint-sieve estimates. I give the short positivity justification for the center in §5 and two optional tighter volume bounds in §6.

## 1. Where the center is valid

Use $N=2x$, $J=[x,3x/2)$, $L=\log x$, $q=rst$ in the three prime bands of the paper, $T=\sum_{q\in\mathcal H}1/q$. Every prime of $e\le x^{.020}$ is below every prime of $q$. Thus $(q,e)=1$ even for nonsquarefree $e$. The map $(r,s,t,e)\mapsto qe$ is injective by recovering the three primes in their disjoint bands. Both properties are used. The coefficients $\lambda_e$ may vary with the target but must be independent of the labels and the integer $v$ being tested.

I checked the transfer from [the extended presieve (A)–(B)](../scout/audit-stopped-presieve.md) and [the factored divisor check §1](audit-divisor-with-factor.md). Before presieving the correct residual weight is
\[
 F_*(v)=\sum_{q,e}\lambda_e
       \left(1_{qe\mid N-v}-\frac{1_{(v,qe)=1}}{\varphi(qe)}\right).
\]
The Type I comparison at $d\le x^{.6051}$, $qe\le x^{.52023}$ with the prescribed factor $r$ handles the whole signed divisor array. Incompatibility $(d,qe)>1$ kills both the incidence and the local center, since $(qe,N)=1$. On compatible pairs the center summed over multiples of $d$ gives $|J'|/(dqe)+O(\tau(qe)/\varphi(qe))$ on any subinterval $J'$. The accumulated latter error is $O(x^{.6051}L^4)$ by injectivity. In the stopped presieve the uncompleted prefixes multiply the original support through at most $x^{.604+.0005}$. The enlarged comparison has sufficient room. The small product variable in the stopped branch and the subsequent prime deletion through exponent $.09$ use the two prior K5 groupings $(1,t,rse)$ and $(e,t,rs)$ with split at $.03$. Their largest three left exponents are respectively $(.89925,1.89284,1.82190)$ and $(.97925,1.93284,1.90190)$ after including the shift. The first slot has spare exponent at least $.00001$ or $.01$ respectively. Thus the additional $e$ is covered throughout the prior estimate.

Upon reaching $P^-(v)\ge x^{.09}$, $(v,e)=1$ identically. Replacing the $q$ part of the center by $1/q$ against any bounded coefficient costs at most
\[
 \ll \sum_e\frac1{\varphi(e)}\sum_q\frac1q
 \left(x^{1-.149}+\sum_{\ell\mid q,\ \ell\ {\rm prime}}(x/\ell+1)\right)
 \ll x^{1-.149}L^2 T.
\]
Here $q/\varphi(q)=1+O(x^{-.149})$. The resulting center is $M_\lambda=T\sum_e\lambda_e/\varphi(e)$. Using $1/e$ here, or dropping the unit restriction on $v$ against $e$ before the sieve, would generally give a main-term error.

## 2. The divisor polynomial and its moving cutoff

The counts $i,j$ of distinct prime divisors in $S,M$ and $h$ above $\sqrt v$ through $x^{.577}$ yield the displayed polynomial
\[
 H=1-i-j-h+\binom i2+2ij+\binom j2-3j\binom i2-3\binom i4 .
\]
At a frozen lower threshold $R$ in $h$, each monomial is a sum over a prescribed squarefree divisor. The bands of $i,j,h$ are disjoint, so no coefficients accumulate between terms. Their absolute bounds are at most 3. The largest support exponent is $\max(.577,2(.301),.301+2(.14903),4(.14903))=.602$. For presieve (A) use its divisor cutoff $x^{.604}$ and put the frozen $R$ inside the coefficients, dividing by 3. All factors of every nontrivial divisor are at least $x^{.09}$. The polynomial is bounded on $J$ since at most eleven such factors can divide $v$ eventually. The presieve therefore supplies arbitrary fixed logarithmic accuracy on the squarefree sifted support for every fixed $R$ and interval.

Take $\omega=L^{-B}$ and freeze $R$ at square roots of left endpoints on a partition of mesh $O(\omega x)$. A changed term requires $v=pm$ with $p\asymp\sqrt x$ and $|m-p|\ll\omega\sqrt x+1$. Thus $O(\omega x+\sqrt x)$ terms cover the whole error. Injectivity gives $|A_\lambda(v)|\le\tau(N-v)$, with $N-v$ positive and of order $x$. As $\sum_{n\le2x}\tau(n)^2\ll xL^3$ and $|M_\lambda|\ll L^2$, every exceptional support $\mathcal E$ with bounded multiplicity costs
\[
                  O\left(\sqrt{x|\mathcal E|}\,L^2\right)
\]
before log weighting. This is enough even when $e$ is unrestricted apart from the original bound and coprimality. Choose $B>2A+10$ for the final target error $O_A(xL^{-A})$, and increase the requested saving in the presieve to absorb its $O(L^B)$ subintervals. The prime-box partition below can start after restoring the square root. Its errors do not have to be paid on each interval separately.

## 3. Every grouped-product deletion

In K5 lines 1633–1698, take the scale $X=PM\asymp x$ of the two product variables and the residue $a=N\le X(\log X)^2$ eventually. For the left and right endpoints $l,u$ of the tested first product and upper exponents $(a_1,a_2,a_3)$ of the modulus slots, I evaluated
\[
 l-a_1,\quad 1-2u-a_2-2a_3,\quad
 57/32-u-a_1-5a_2-2a_3,\quad 2-2u-a_1-4a_2-3a_3.
\]
The third entry includes the cost of the moving residue. The following are in units of $10^{-5}$.

| slots | upper exponents | margins |
|---|---|---|
| $r,t,se$ | $14901,20121,17001$ | $2,1177,6267,8912$ |
| $te,s,r$ | $22121,15001,14901$ | $229,397,23797,18372$ |
| $rs,t,e$ | $29902,20121,2000$ | $198,879,6118,8614$ |
| $ste,r,1$ | $37122,14901,0$ | $378,119,24008,18294$ |

The smallest margin $.00002$ is positive. Fixed $\epsilon=10^{-7}$ leaves room for the respective losses $\epsilon,8\epsilon,15\epsilon,15\epsilon$ and $O(1/L)$ from scales and base changes. Integer one is allowed with dyadic scale $1/2$, including a singleton $e=1$ in its own slot. Each independent slot coefficient recovers the labels and the possible small part uniquely. There is no absolute value inside the signed K5 modulus sum.

For the prime factors of $v$, use ordered lists of length at most eleven and divide by their factorial. Partition at ratio $1+\omega$, including the band cuts, upper stop of $h$, the two internal grouping breaks and membership cuts for all subsets. The total product endpoints cost $O(\omega x+1)$ integers. A crossed subproduct cut at $x^\theta$ puts a divisor in a relative $O(\omega)$ strip there, costing $O(x(\omega+x^{-\theta}))$ multiples by harmonic summation, with $\theta\ge.09$. A crossed square-root comparison has the preceding near-square bound. Prime repetitions cost $O(x^{1-.09})$ by summing over squares. Each of these bounds is for the entire discarded union per cut. There are only boundedly many subset choices, and ordered multiplicity is bounded on the rough support. Hence the weighted bound in §2 preserves arbitrary logarithmic accuracy. Exact equalities are covered by the same strips.

On a remaining box the polynomial and a fixed first offending subset are constant. Each of the two arrays counts labelled prime products independently, after allowing repetitions at the preceding cost. Normalize by a fixed factorial bound. Roughness in K5 holds since every prime has exponent at least $.09$. For Siegel–Walfisz fix the other prime labels of the chosen subset. A fixed product failing coprimality to the exclusion integer or test modulus gives zero on both sides for a reduced class. Otherwise use the prime-interval statement immediately before K5 Proposition 7.1 with the transformed reduced residue and the same exclusion integer. The free interval has scale at least a fixed multiple of $x^{.09}$, and the number of fixed tuples is bounded by a constant times the ratio of product scale to free scale. This gives uniform data for the grouped array, even in a short rectangle. The principal comparison of §1 applies with bounded tuple multiplicity. All $O(L^{11(B+1)+3})$ boxes and modulus dyads can be covered by asking for a sufficiently large fixed saving. The argument is uniform with one extra interval cutoff, so partial summation inserts $\log v$ at cost $O(L)$. This proves the signed estimate on the admitted support.

## 4. Independent enumeration

Write $g=.42490$, $a=.14903$, $m=.274$. For any admitted product the sum of an $S$ pair is at least $.274$, since it lies strictly between the end of $S$ and the start of $G$. It is at most $.29806$. Three $S$ coordinates sum to at least $.411$ by the pair bound, and hence to at least $g$ by admission. Each $S,M$ pair also sums to at least $g$. These facts yield exactly the two lower estimates of the paper by averaging all pairs or triples and separately matching disjoint mixed pairs. Let $b(i,j)$ be their maximum in ordinary exponent units and $c(i,j)=ai+.301j$.

The count limits $i\le11,j\le3,k\le2$ follow from the individual floors. With two $G$ only $i=j=0$ or $(i,j)=(1,0)$ are possible. In the first case the larger prime exceeds $\sqrt v$ by squarefreeness and is at most $x^{.57510+O(1/L)}$, giving $h=1$. In the second either large factor has exponent at most $.48510+O(1/L)$, so $h=0$. Both give $H=0$.

With one $G$, retain $b(i,j)\le1-g$ and at least one other prime. The following complementary ranges bracket the large exponent up to $O(1/L)$.

| $(i,j)$ | $1-c(i,j)$ | $1-b(i,j)$ | $h$ |
|---|---:|---:|---:|
| $(0,1)$ | .699 | .726 | 0 |
| $(0,2)$ | .398 | .452 | 0 |
| $(1,0)$ | .85097 | .910 | 0 |
| $(1,1)$ | .54997 | .57510 | 1 |
| $(2,0)$ | .70194 | .726 | 0 |
| $(2,1)$ | .40094 | .452 | 0 |
| $(3,0)$ | .55291 | .57510 | 1 |
| $(4,0)$ | .40388 | .433467 upper | 0 |

These give $H=0$. The isolated prime in $J$ exceeds the upper stop, so $H=1$. With no $G$, for each $j=0,1,2,3$ the necessary range $b(i,j)\le1\le c(i,j)$ leaves only $i=7,5,3,1$, respectively. The finitely many strict exclusions survive $\log_x v=1+O(1/L)$. In that order $H=-90,-30,-6,6$. As a check on actual support, interior examples use seven coordinates $1/7$, five $.142$ with one $.29$, three $.142$ with two $.287$, and one $.145$ with three $.285$. They admit sum-preserving perturbations and the $O(1/L)$ shift. Transposing the four terms gives precisely $-6D_{13}+6D_{32}+30D_{51}+90D_{70}$ in (1).

## 5. Positivity and the model volume

If $\sum_{e\mid n}\lambda_e\ge0$ for every positive integer $n$, then $A_\lambda(v)\ge0$ by grouping over $q$ and using the cofactor $(N-v)/q$. The upper-bound argument also needs $M_\lambda\ge0$. To see this, take $E$ the least common multiple of the supported $e$ (one for empty support). Average $\sum_{e\mid N-u}\lambda_e$ over units $u\bmod E$ using the congruence interpretation, or add a multiple of $E$ to make the integer positive. Since $(N,E)=1$, the probability of $u\equiv N\bmod e$ is $1/\varphi(e)$ by CRT. This proves the missing sign immediately. The rows with positive coefficients can therefore drop their subtracted centers for an upper bound. Their coefficients $6,30,90$ are bounded by $6\binom i3$ for $i=3,5,7$. Thus counting every marked unordered $S$ triple is safe, and every admitted product is already sifted beyond $.084$ in the remaining factors. On the negative row $-6D_{13}$ one drops its nonnegative incidence term and retains $6M_\lambda$ times its ordinary log mass.

For $SM^3$, write $s$ for the small coordinate. In the limiting simplex of sum 1, each of the three others must satisfy $m_i\ge g-s$. Thus $s\ge s_0=(3g-1)/2=.13735$. At a fixed $s$ the two free $M$ coordinates range over a triangle of area $(1-3g+2s)^2/2$. These coordinates automatically satisfy the original $M$ cuts since $g-a=.27587>m$ and $m_i\le1+s-2g\le.29923<.301$. All larger subproducts are admitted as well. Only the $M$ labels are permuted. Hence the script's volume bound is
\[
 V_{13}\le\frac1{6s_0m^3}\int_{s_0}^a\frac{(1-3g+2s)^2}{2}\,ds
 =\frac{(1-3g+2a)^3}{72s_0m^3}
 =\frac{99588352}{1589289005475}.
\]
The ordinary log mass is $(x/2)(V_{13}+o(1))$ by PNT on a final prime and harmonic summation, or the log-coordinate Jacobian of [the two-prime argument §4](pair-modulus-odd.md). Here the cuts are defined to base $x$, so their displacement relative to base $v$ is $O(1/L)$ and suffices for this limiting volume. This step alone gives no arbitrary-log accuracy for replacing the discrete mass by its limiting value. In the intended application $M_\lambda\ll T V_N$ and a relative $o(1)$ on the volume is sufficient in units $xT V_N/2$. The arbitrary-log statement for the exact $D_{ij}$ does not require this volume approximation.

## 6. The certificate and two optional geometric refinements

For the marked triple harmonic sum set $r_i=a-s_i\ge0$, $r=\sum_i r_i\le\delta=3a-g$. On this simplex $\prod s_i\ge a^2(a-r)$ by expansion or concavity of the log product. Dropping restrictions beyond the triple sum gives the upper bound in the code,
\[
 V_{SSS}\le\frac{\delta^3}{36a^2(g-2a)}
             =\frac{31855013}{295673237712}.
\]
The volume factor here is $1/(3!3!)$, one factorial for the unordered prime labels and one for the three-dimensional simplex. The code outputs $6V_{13}\le .000375974$, $6V_{SSS}/.084\le .007695516$ using upward rounding. The combination with the proposed factor $1.001$ has value between $1.009079$ and $1.009080$. This verifies its arithmetic only. It requires a separate upper estimate for the sum on sifted multiples of the marked triples and a compatible bound for $M_\lambda$.

For a tighter bound on $V_{13}$ use
\[
 s\prod_i m_i\ge s(g-s)^2(1+s-2g)\ge s_0(g-s_0)^3 .
\]
The first inequality expands the product above its three lower floors. For the second, the log derivative of the middle expression is at least $1/a-2/(g-a)+1/(1+a-2g)>2.8$. This gives $6V_{13}<.000325289$. For $V_{SSS}$ take the secant of the convex function $1/(a-r)$ between $0$ and $\delta$. The mean of $r$ on the simplex is $3\delta/4$, since its marginal density is proportional to $r^2$. Hence the old upper bound can be multiplied by $1-\delta/(4a)$. This gives $6V_{SSS}/.084<.007409058$. Under the same external joint estimates the resulting arithmetic would be bounded by
\[
             1.001(1+.000325289+.007409058)<1.008743.
\]
These refinements leave the proof of the joint estimates separate. Neither the signed four-pattern identity nor this numerical check establishes a claim about every allocation or the Goldbach conjecture.
