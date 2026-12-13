# R6. A true cross-row levy for the capped leave-one-out and uncapped moments

**Paper derivation for independent audit.** This is a strict improvement over [the R5 common budget](../../round05/lead/adaptive-debit.md) using a family of *nonleast* prime divisors of actual $p-2$. It does not reach the sufficient twin-prime target. It does not assume conditional independence of two outputs, or a Liouville estimate. [Integer and rational certificate](stacked.py), [output](stacked.json); run **py -3 -B stacked.py**. Cutoffs are fixed powers, not mesoscopic conjectures.

## 1. Setup and claims

Use the notation in [R5](../../round05/lead/adaptive-debit.md): $a=.175,\ b=.20,\ c=.25,\ L=\log X,\ M_0=X/L,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=SM_0/L$. Write $R_a=\{X<m\le2X:P^-(m)>X^a\}$, $E_j=\{m\in R_a:\Omega(m)=j\}$. For an integer in the composite shells write **r** for its least prime factor and $v=\log_X r$. A **mark** q below is any distinct prime divisor of m with $a<u=\log_X q\le c$, not necessarily the least one. Every such m is composite. The prime outputs have $p=m+2$.

On rows $a<v\le c$ write $M_r$ for the number of inputs in $E_2\cup E_3$ with least prime r; $w_r=M_r/M_0$; $x_r,y_r$ for the $\Lambda(m+2)$ masses of the two-shell and all-rough row respectively, each divided by $SM_r$. Replacing $\Lambda$ by $L1_{\mathbb P}$ throughout these selected row calculations costs $o(1)$ after normalization and summation: the true-hit total is $O(H)$, and all proper powers cost $O(\sqrt X L^2)$ before normalization. We may therefore use the prime-indicator normalization for counting marks. With $g(v)=(1+\log((1-2v)/v))/(1-v)$, the row mass has limiting measure $g(v)\,dv/v$. The following inequalities hold up to $o(1)$ **in weighted aggregate positive part**, not for every prime:
$$
 0\le x_r\le y_r,\qquad x_r\le f(v):=\frac4{1+\log((1-2v)/v)}\quad(a<v\le c),
 \qquad y_r\ge\ell(v):=\frac{2\log(.6/v-2)}{(.6-v)g(v)}
 \quad(a<v\le b).
$$
These are [the positive marked routing](../../round05/repository/marked-upper-swap.md) and [the negative prefix insertion](../../round05/repository/prime-support-transfer.md). The $x_r$ are uniformly bounded on this band by [R3 §3](../../round03/repository/factorial-moment.md). Statements involving quadratics in x below tolerate excess over f by the Lipschitz bound on this compact range. The lower condition on y enters only linearly.

For $K=12/5$, let $\mathcal P_K$ be the true leave-one-out quantity of R5 §4; for $K=10/3$ we estimate the **raw**, not clipped, ordered-pair moment $\mathcal P$. Outside the marked interval retain all estimates of R5, including the high-end surcharge for the raw case only. On the marked interval $f(v)<12/5$, so both statistics have row cost $w_rx_r^2$ up to $o(1)$ summed error: replacement of the leave-one-out coefficient by the full row costs only the diagonal, and the positive part beyond $K$ is negligible on these rows. The new bounds are
$$
 \limsup\frac{\mathcal P_{12/5}}{S^2 M_0}<8.030409,\qquad
 \limsup\frac{\mathcal P}{S^2 M_0}<11.552639.\tag{1}
$$
Their sufficient gate in R5 was 3.25. Neither (1) implies a positive twin count.

## 2. Lower bounds for stacked actual marks

Fix a cutoff $\alpha\in[a,b]$. Count prime p once **per eligible marked q** with $X<p-2=qh\le2X,\ P^-(h)>X^\alpha$ and $q>X^\alpha$. On an exponent band inside $(\alpha,c]$ the guaranteed limiting mass in H units has density at least
$$
 \frac{du}{u}\, b_\alpha(u),\qquad
 t(u)=
 \begin{cases}
 .6-u,& a<u<b,\\
 (1-u)/2,& b<u\le c,
 \end{cases}
 \qquad
 b_\alpha(u)=\frac{2}{t(u)}\left[\log\frac{t(u)-\alpha}{\alpha}\right]_+ .
 \tag{2}
$$
Here and below integrals ignore isolated endpoints. These are actual divisibility events, not local mean values.

* For a compact low band $\alpha\le l<u\le u_+<b$, apply [the prime-support transfer §5](../../round05/repository/prime-support-transfer.md) with the unmarked divisor cutoff shortened to $X^\alpha$, unmarked level $X^{.6-50\delta}/(2X^{u_+})$. The marked q is larger than all the unmarked primes, $q^3<X^{.6-50\delta}$ for small enough fixed $\delta$, and insertion at position 1 converts every unmarked even test to the required odd test. The new product's denominator factors exactly. With positive slack the linear sieve argument tends to $(.6-u_+)/\alpha\in(2,4)$, giving (2) at $u_+$. No claim of uniqueness as a least factor is used here.
* For $b<u\le u_+\le c$, use [the detached negative mark](../../round05/sieve/r5-detached-mark.md) with unmarked cutoff $X^\alpha$ and unmarked exponent $\kappa<t(u_+)$ close to $t(u_+)$. To check the expanded parameter range: when $t(u_+)>2\alpha$ we can choose $\kappa>\max(2\alpha,1/3)$ since $t(u_+)\ge.375$. The first unmarked prime satisfies $p_1^2\le X^{2\alpha}<X^\kappa$; the even negative tests and preceding tests cover all other prefixes for the binary split. With q alone in modulus group 2 and $N=X^\rho$ on the medium axis, split unmarked d into groups 1 and 3 of capacities $N X^{-\delta},X^{\kappa+\delta}/N$. The two exponents in Pascadi (4.15) are at most $u_++2\kappa+2\delta$ and $5u_++2\kappa+2\delta$. These are strictly below 1 and 2 since $u_+\le c$, fixing the slack before $\delta$. The total modulus exponent before the small weight is $<5/8$. The Heath-Brown and no-medium branches of the cited paper apply unchanged. Also $2<\kappa/\alpha<4$. If $t(u_+)\le2\alpha$ use nonnegativity.
* Subdivide into compact bands first, refine after the large-X limit, and approach b from either side. Mertens' theorem gives $du/u$ as the prime-mark harmonic measure. The argument also works for nonnegative weights on q: the arithmetic discrepancies allow arbitrary bounded marked prime coefficients. No pointwise asymptotic in q is asserted.

Choose a nondecreasing step function $0\le W(v)\le P$ on $(a,c]$ equal to P above b, and a nonnegative step function $V(u)\le W(u)$. Assign to each incidence $(m,q)$ the price
$$
 \omega(v,u)=\min(W(v),V(u)).
$$
Let $\mathcal J$ be the sum of these prices on true prime hits divided by H. For fixed u, the price is nondecreasing in $v\le u$. Each jump at $\alpha<u$ is implemented by the lower test $P^-(h)>X^\alpha$: since $q>X^\alpha$, this is **equivalent** to $P^-(m)>X^\alpha$. Include the initial step at a. There are only finitely many bands and jumps. Apply (2) to the jumps and integrate by parts in $\alpha$ using $-\partial_\alpha b_\alpha(u)=2/(\alpha(t(u)-\alpha))$ for $\alpha<t(u)/2$, zero above that. This gives
$$
 \liminf \mathcal J \ge
 \int_a^b V(u)\ell(u)g(u)\frac{du}{u} + I_{\rm low}+I_{\rm high},
 \tag{3}
$$
where
$$
 I_{\rm low}=\int_{a<v<u<b}\frac{2\min(W(v),V(u))}{v u (.6-u-v)}\,dv\,du,\qquad
 I_{\rm high}=\int_{\substack{a<v<b<u<c\\4v+u<1}}
 \frac{2\min(W(v),V(u))}{v u ((1-u)/2-v)}\,dv\,du .
$$
Indeed $t(u)/2>u$ on the low band, giving the endpoint term $V(u)b_u(u)=V(u)\ell(u)g(u)$. On the high band $t(u)/2\le b$ and that endpoint term is zero. Formula (3) is a bound on the **total** price. In particular it does not subtract two unrelated lower bounds and infer a lower bound on nonleast marks alone.

## 3. Paying the mark on the **least-factor** row

Use $K=12/5,\ P=.17$ or $K=10/3,\ P=.57$. Our chosen $W,V$ satisfy
$$
 5P\le K,\quad W(v)+V(v)+f(v)+\ell(v)\le K\quad(a<v\le b),\qquad
 2V(v)+f(v)\le K\quad(b<v\le c)
 \tag{4}
$$
and V is nonincreasing on the high band. These are checked in the certificate. Let $j_r$ be the sum of prices at row r in its normalized units, so $\sum w_r j_r=\mathcal J$ using prime indicators. Let $z_r$ denote the normalized $E_5$ hit mass in that row. The whole population has at most five factors since $6a>1$.

**High rows.** When $v>b$ there are at most two marks on $E_2\cup E_3$: a product of three primes all $\le X^c$ cannot exceed X. Since each mark has exponent $\ge v$, it costs at most $V(v)$. Each remaining hit costs at most $5P$. Thus
$$
 j_r\le 2 V(v)x_r+5P(y_r-x_r)\le Ky_r-x_r^2
$$
up to the aggregate errors above.

**Low rows.** When $v\le b$, the least prime contributes its own price $V(v)$. On $E_2\cup E_3$ there is at most **one other mark**: $r q q'\le X^{b+2c}<X$ for two additional marks. On $E_4$ there are at most two additional marks since $b+3c<1$. On $E_5$ use at most four additional marks. Every additional mark costs at most $W(v)$, so
$$
 j_r\le(V+W)x_r+(V+2W)(y_r-x_r)+2Pz_r .
$$
Repeated primes can only reduce the number of distinct marks in these multiplicity bounds. At $0\le x\le f,\ y\ge\max(x,\ell)$ it follows that
$$
 \begin{aligned}
 Ky-x^2-j_r+2Pz_r
 &\ \ge\ (K-V-2W)y + Wx-x^2\\
 &\ \ge\ \ell(K-\ell)-V\ell-\ell\{W+(W-\ell)_+\}.
 \end{aligned}\tag{5}
$$
For the second line first minimize y at $\max(x,\ell)$ by $K\ge5P$. The remaining expression is concave on each of $[0,\ell]$ and $[\ell,f]$. At $x=0,\ell$ the minimum is exactly the right hand side; at $x=f$ its excess over the value at $x=\ell$ is $(f-\ell)(K-V-W-f-\ell)\ge0$ by (4). The certificate checks $\ell\le f$. Within each fixed cell these are inequalities with bounded slopes; projecting onto the admissible constraints changes the sum by $o(1)$ due to the positive-part bounds.

The self term $-V\ell$ in (5) cancels the endpoint term of (3) upon summing. The baseline cost $\ell(K-\ell)$ is exactly the compulsory allocation already debited in R5. The remaining **additional** saving is at least
$$
 G_K=I_{\rm low}+I_{\rm high}
  -\int_a^b\ell(v)\{W(v)+(W(v)-\ell(v))_+\}g(v)\frac{dv}{v}
  -2P\frac{10}3\frac{(5/7)^4}{576} .\tag{6}
$$
For the last term [R2](../../round02/repository/pascadi-upper.md) gives $\limsup N(E_5)/H\le(10/3)c_5(a)$. In the [R1 simplex](../../round01/repository/two-shell.md), bounding each of four reciprocal factors by $1/a$ and taking the translated simplex volume gives $c_5(a)\le(1/a-5)^4/(4!)^2=(5/7)^4/576$. This estimate only pays the last two extra marks on $E_5$, not the full price twice.

## 4. Replayable lower bounds and scope

Partition $(a,b]$ into $N=512$ cells and $(b,c]$ into $2N$ cells of equal length $1/(40N)$ throughout. Define $F_i$ as the upper cell envelope of f using its increasing endpoint, $L_i^-,L_i^+$ as bounds on $\ell$ by taking numerator and denominator bounds separately, as in the script. For each low cell $i$, round $A_i=K-F_i-L_i^+$ **down** on a $10^{-14}$ grid. Set
$$
 W_i=\min\{P,\min_{j\ge i,\ j\ {\rm low}}A_j\},
 \qquad V_i=\min(W_i,A_i-W_i).
$$
For each high cell use $W_i=P$ and $V_i$ the downward rounded $\min(P,(K-F_i)/2)$. These functions meet (4) on whole cells and have the monotonicity required above.

The replay uses positive atanh series for logarithms with an explicit geometric tail. Both double integrals take only cells lying entirely inside their triangular domains; for the lower sum use the upper endpoints of the first two denominator factors and the lower endpoints of v,u inside the last factor. The third term of (6) is bounded from above using $L_i^+(W_i+(W_i-L_i^-)_+)$ and an upper cell mass. Rounding is outwards.

| K | lower low | lower high | upper low cost | upper five-factor cost | net lower |
|---|---:|---:|---:|---:|---:|
| 12/5 | .00913274440659 | .02802202276295 | .01754127142982 | .00051218049579 | .01910131524393 |
| 10/3 | .04451580139857 | .12562934036439 | .08612630012483 | .00171731107409 | .08230153056404 |

Subtracting the net bounds from R5's respective 8.04951 and 11.63494 proves (1). A **separate** reduction d in the pooled rough cap can also be charged at Kd as in R5. A competing mark count on the same rows cannot be deducted a second time unless its costs and available slack are recomputed jointly.

**What is new relative to a row cap?** The lower statement applies to an independently selected divisor mark q, whereas the upper cost and the leave-one-out normalization use the least prime r. The significance of estimating an incidence with $r<q$ is that even saturated q-independent row caps cannot simultaneously spend the entire old budget without paying for this incidence. This is still a first-order sieve input plus a deterministic cross-row optimization; it is not an asymptotic for the true shifted-prime pair or for parity on a fixed-power rough shell.
