# Capacity under an asymmetric three-prime test

Astra, lean_check, 12 December 2026. Batch 37, fourth assignment. Paper analysis of the $3.30$ dense [template](variable-cap-wall.md) with the classes, signs, finite constraints and maximal estimates of [audit 63](audit-critical-cap.md). The underlying genuine-prime estimate is a separate question.

**Conclusion.** Put $\nu=.14868,\theta=.500001,g=1-\theta$. For $N=2x,\ I=(x/2,x],\ L=\log x,\ \Pi=x/(2L)$ take all squarefree $q$ coprime to $N$ with three ordered prime exponents to base $x$ satisfying
\[
 \nu\le a\le b\le c,\qquad a\le A,\qquad \theta<a+b+c<h .
\]
Use $T=\sum_q1/q$ and $E=\sum_q\sum_{n\in I,\ q\mid n}(a_n^*-b_n)$. At $A=.156,h=.520$ every allocation must have $E\ge(1.127789-o(1))\Pi T$. Even after imposing **both** additional cuts $a+b<.3333$ and $c<.2155$, every allocation must have $E\ge(1.097581-o(1))\Pi T$ with the restricted $T$. The first extra inequality is equivalently $c>a+b+c-.3333$. The leading threshold for a single aggregate constraint is within $10^{-6}$ of each of these numbers.

## 1. Optimal response

Only upward increments $u_n$ on quintuples can contribute. A changed triple would equal $q<x/2$, and on a compensator the prime above $x^\theta$ cannot occur in $q$ since every label is below $.525-2\nu$. The remaining prescribed product is below $x^g/2$. Cofactor sieves below $x^\nu$ preserve the entire increment. Ignoring the unit restriction when computing capacity changes the cost by $o(\Pi)$ because only boundedly many primes above $x^\nu$ divide $N$, each affected index has bounded multiplicity and the dense weights are $O(L)$. For constructions one may forbid marks even at nonunit moduli.

The required unit marginal is $(B'+o(1))\Pi$. Each unit of increment contributes 6 on $\mathcal F$, 4 on $\mathcal G$. The pointwise maximum increment is $\alpha b_n$ with $\alpha=2.30$. Each distinguished triple row on $\mathcal G$ is capped by the model mass of its compensating prime. These are the only further binding constraints by [the finite criterion](audit-variable-cap-criterion.md) and [the uniform realization](audit-variable-cap-realization.md).

Let $C_0$ be the limiting maximum unit capacity in units $\Pi$ when all marked increments are forbidden. Then
\[
 \Delta=B'-C_0,\qquad \liminf E/\Pi\ge[\Delta]_+/6.                 \tag{1}
\]
Indeed the remaining increments after deletion meet the caps and each marked increment contributes at most six times its incidence cost to the marginal. The maximal direct error allows aggregate $o(\Pi)$ slack in the unit constraint and summed row caps by [audit 63, §3](audit-critical-cap.md). If the $\mathcal F$ mass $F_1$ with exactly one mark satisfies $6\alpha F_1>[\Delta]_+$, this leading cost is attained. Fill unmarked capacities first, adding exactly the needed fraction of the one-mark class, or contracting the unmarked increments if already sufficient. Positive slack works on every cell for any fixed partition exponent, then along a sufficiently slow diagonal. A strict surplus already at $C_0$ permits exact avoidance. For $\Delta>0$ with this slack, $t_*=\Delta/(6T_\infty)$, $T_\infty=\lim T$, is the sharp threshold for $E\le t\Pi T$ with strict inequalities on either side. No assertion at equality is needed. With separate budgets on slices, their sum suffices for exclusion, and the converse need not hold.

## 2. Marked and unmarked geometry

Order the five coordinates $a\le b\le c\le d\le e$, now using $a,b,c$ for the **three smallest**. Put $s=a+b+c$, $S=1-s$. In the limit $d+e=S$. Product and cutoff constants shift faces by $O(1/L)$ with negligible limiting mass, as in [audit 63, §2](audit-critical-cap.md). Use $B=C=1$ for the original test or $B=.3333,C=.2155$ for the restricted test.

All $\mathcal F$ triples exceed the lower threshold. All other inequalities are coordinatewise downward closed, so a mark exists exactly when the smallest triple $(a,b,c)$ qualifies. On $\mathcal G$ the distinguished triple is $(a,b,c)$ with $s<g$. All nine other triples exceed the lower threshold and $(a,b,d)$ is the least of them coordinatewise. On rows with $a\le A,\ a+b<B$ a mark therefore exists exactly when
\[
 d\le D=\min(C,h-a-b).
\]
On a marked $\mathcal F$ quintuple the same test determines the presence of a **second** mark. Endpoints do not affect the integrals. For $s\le h\le.525$, $D\le.525-2\nu=.22764<S/2$. On $\mathcal G$ the original lower limit of $d$ is $\theta-a-b>c$ because the largest cross pair $c+e$ must lie below $g$. Both choices of $C$ exceed $\theta-2\nu$, so $D$ is above that lower limit.

## 3. Integrals

Put $p=s-c$, $l=\max(\nu,s-2c)$ and $u=\min(A,p/2)$. Integrate $da/[a(p-a)]$ on $[l,u]$ with $a\le b=p-a\le c$. This converts $da\,db\,dc/(abc)$ to
\[
 d\mu_A=\frac{1}{cp}\left[\log\frac{u(p-l)}{l(p-u)}\right]_+ds\,dc,\qquad
 s/3\le c\le s-2\nu .
\]
Include the cuts $p<B,c<C$ when indicated. The latter is automatic on $\mathcal G$. Increasing labels require no factorial.

Write $J(y)=S^{-1}\log((S-y)/y)$ and $R(y)=\min(1,\alpha\log((S-y)/y))$. On the part with $\theta<s<h$ and the above cuts,
\[
 T_\infty=\int d\mu_A,\qquad F=\int J(c)\,d\mu_A,\qquad F_1=\int J(D)\,d\mu_A .
\]
Here $F$ is the entire marked $\mathcal F$ mass since $J(y)=\int_y^{S/2}dv/[v(S-v)]$ with the smaller residual coordinate designated. On $3\nu<s<g$ use
\[
 G=\int R(\theta-p)\frac{d\mu_{\infty}}S,\qquad
 G_{\rm loss}=\int [R(\theta-p)-R(D)]\frac{d\mu_A}S .
\]
The first integral has **no** extra cuts. It uses $A=.2$ in the scripts since $a\le g/3$. The second uses the stated cuts. The clipping acts before integration because each distinguished triple row has its own compensator with normalized density $1/S$. With $U'$ the entire $\mathcal F$ mass,
\[
 C_0=13.8(U'-F)+4(G-G_{\rm loss}),\qquad
 \Delta=B'-13.8U'-4G+13.8F+4G_{\rm loss}.                              \tag{2}
\]
These limits follow by the fixed-floor last-prime estimate, then harmonic integration over the first factors. Uniformity for the clipped rows follows by fixing the first three primes. The added conditions are interval cuts with linearly moving endpoints and taking a minimum is Lipschitz. The [earlier numerical bounds](audit-switched-numeric.md) give $B'\in[.056052483052,.056052483306]$, $U'\in[.003850423591,.003850423594]$.

## 4. Results and missing subregions

Here are outward bounds from [the full script](asym-cap.py) and the restricted script. The common $G$ lies in $(.00200641989,.00200642001)$.

| $A=.156,\ h=.520$ | Full | Restricted |
|---|---:|---:|
| $T_\infty$ | $(.00080035969,.00080035981)$ | $(.00078073649,.00078073661)$ |
| $F$ | $(.00070440189,.00070440201)$ | $(.00068818829,.00068818841)$ |
| $F_1$ | $(.00057305739,.00057305751)$ | $(.00055939909,.00055939921)$ |
| $G_{\rm loss}$ | $(.00020102979,.00020102991)$ | $(.00018839369,.00018839381)$ |
| $\Delta$ | $(.0054158239,.0054158248)$ | $(.0051415317,.0051415326)$ |
| $6\alpha F_1-\Delta$ exceeds | $.0024923678$ | $.0025781750$ |
| $t_*$ | $(1.127789,1.127790)$ | $(1.097581,1.097582)$ |

The lost forced capacity from the two cuts is less than $.000274294$. The $\mathcal F$ part is $13.8(F_{\rm full}-F_{\rm restricted})$ and the $\mathcal G$ part is $4(G_{{\rm loss,full}}-G_{{\rm loss,restricted}})$, using the clipped rows. Even a coarse deduction of $.0014$ in **unit capacity** from the full deficit permits an average $t<.836253$ on the full mass scale. A deduction in incidence units must first be multiplied by six.

For arbitrary omitted subregions there is also a bound that needs no downward closure. Designate the first possible mark of each originally hit quintuple in the full family. On the omitted set with sorted triple $(a,b,c)$, write $S=1-a-b-c$, $J(y)=\int_y^{S/2}dt/(t(S-t))$. Lost forced capacity is bounded above by the integral against $da\,db\,dc/(abc)$ of
\[
 13.8J(c)+9.2[J(b)-J(g-a-b)]_+ .
\]
Indeed the $\mathcal F$ mark is the first three coordinates. For $\mathcal G$ the mark uses positions 1,2,4 and the omitted third coordinate ranges from $b$ to $g-a-b$. Dropping the row cap only enlarges the possible gain. Since $g-a-b<c$, this integrand is bounded by $4.6J(c)+9.2J(b)$ (including the empty-interval case). For fixed $a,b$, the original displayed integrand decreases in $c$. Indeed differentiation of $J(c)$ costs at least $6/S^2$ from both endpoints, and the derivatives of the integrands in both terms together add at most $2/S$ times the current value, which is at most $13.8J(b)<13.8/S$. Here $S\le .5$, $b\ge\nu$ give $\log((S-b)/b)<1$. At $c=b$ with $a+2b>\theta$ the second term vanishes and the first decreases as $b$ grows with $a$ fixed by the same differentiation. Thus maximize at $s=\theta$, $S=g$. At that endpoint $4.6J(c)+9.2J(b)$ is maximized for $a=\min(A,b)$ and then $b=\nu$, since $1/(t(g-t))$ decreases up to $g/2$ and $c\ge b$. The bound is $4.6J(\theta-2\nu)+9.2J(\nu)<19.351$ per unit harmonic mass. This last decimal follows by the first eight terms of the positive atanh series with its geometric tail.

For the restricted domain at $h=.520$, the following entries are integer floors of the computed cumulative $T$ times $10^{10}$. Allow $10^{-11}$ absolute quadrature error in addition to truncation. A sufficient stepwise test is $6\sum_j t_j(T_j-T_{j-1})<.0051415317$, starting at $T_0=0$ for $A=\nu$.

| $A$ | units | $A$ | units | $A$ | units |
|---|---:|---|---:|---|---:|
|.1490|406059|.1515|3411493|.1540|6030134|
|.1495|1032047|.1520|3969682|.1545|6501215|
|.1500|1646701|.1525|4511031|.1550|6954507|
|.1505|2248901|.1530|5034956|.1555|7389921|
|.1510|2837533|.1535|5541352|.1560|7807365|

Full-domain thresholds with strictly positive one-mark slack follow.

| $A$ | $h$ | $t_*$ |
|---:|---:|---:|
|.151|.524|0, exact avoidance|
|.152|.524|$(.415817,.415819)$|
|.153|.524|$(.780525,.780526)$|
|.154|.524|$(1.008823,1.008824)$|
|.155|.524|$(1.165781,1.165782)$|
|.156|.524|$(1.280853,1.280854)$|
|.154|.520|$(.796645,.796646)$|
|.1545|.520|$(.900272,.900273)$|
|.154|.522|$(.917342,.917343)$|
|.1545|.522|$(1.010756,1.010757)$|
|.156|.512|$(.399916,.399917)$|
|.156|.514|$(.667336,.667338)$|
|.156|.516|$(.863532,.863533)$|
|.156|.518|$(1.012652,1.012653)$|
|.156|.522|$(1.215834,1.215835)$|

## 5. Quadrature enclosure

Both scripts ran with exit code zero. Their SHA-256 values are 137cca1c25e23d47adb82d57eae7d8628d4cbab7b74f303e8a05c6623e8cd084 and 4ff8a8356d4b7f54eb6d0665c8c1c58eeb06e16e3aa801616f67edb478461894. The second imports the first by hash. All decisions about cells are rational. Approximate $\zeta=1/(1+\exp(10/23))$ by truncating the exponential after degree 29. The script checks an error below $10^{-30}$. Split at the linear changes of $l,u$, the support edges and $D$, and at each transition $y=\zeta S$ in $R(y)$. The change from using approximate $\zeta$ is below $10^{-25}$ in the integrals by the bounded log derivative at the switch. Divide at all crossings of the lines in the $s,c$ plane. Each remaining cell has an interval of $s$ and affine lower and upper limits of $c$. Substitute a unit square by linear interpolation first in $s$, then between those limits. The Jacobian is nonnegative and affine in the first variable.

The 32 rational nodes are only guessed from cosines. Exact rational Lagrange integration gives positive weights and the code verifies all moments through degree 31. The tensor rule integrates every polynomial in $s,c$ of total degree at most 30 exactly after multiplying by the Jacobian. To bound approximation error, write each positive affine argument $X$ of a logarithm or reciprocal as $X_0+\tau(X-X_0)$, where $X_0$ is the midpoint of one of the following containing intervals. For $c,l,u,p-l,p-u$ and the lower residual endpoints take $[.148,.228]$. For $p$ and the upper residual endpoints take $[.247,.352]$. For $S$ take $[.475,.555]$. All these inclusions follow from $3\nu\le s\le.525$, $s/3\le c\le s-2\nu$ and the chosen cases, using $S-c$ only on the $\mathcal F$ domain. For $|\tau|\le3.75$ relative displacements are below $.80$, log absolute values below $3.4$ and reciprocal bounds are $1/(.20X_0)$. With the active branches fixed, these give an absolute integrand bound $3\cdot10^6$, including the difference of two clipped terms. Cauchy's estimate at $\tau=1$ after degree 30 gives uniform error below $6.6\cdot10^{-12}$. Each coefficient is a polynomial in $s,c$ of degree at most its index. Positivity charges the uniform error twice times area, which is below $.01$ for each complete region.

The fixed-point scale is $P=10^{22}$. Flooring nodes, weights, endpoints and interpolations perturbs $s,c,p,l,u$ and residual endpoints by at most $25/P$ each. The log routine checks $|z|\le.42$ for $z=(X-Y)/(X+Y)$ at fixed inputs. The series through $z^{51}$ has omitted tail below $6/P$, and the Horner rounding, including flooring $z,z^2$, costs below $30/P$ by geometric contraction. Including argument perturbations each log ratio costs below $2000/P$ by summing errors on at most four positive factors each above $.14$. The first weighted Jacobian has magnitude below $.005$ and error below $25/P$. Since $cp>.04$, the intermediate weighted term has magnitude below $.2$ and error below $3000/P$. Multiplying by the remaining bounded log or clipped difference and dividing by $S>.47$ costs less than $40000/P$ total error per node. At most ten lines and one additional vertical cut give at most $47\cdot9\cdot32^2$ node evaluations per integral. Even summing these absolute errors leaves the per-integral $10^{-11}$ allowance in the scripts. The full-domain $G_{\rm loss}$ is a difference of two integrations and receives twice this allowance.

The result separates the stated template only upon a compatible genuine-prime upper bound. It does not exclude a different allocation model or prove Goldbach.
