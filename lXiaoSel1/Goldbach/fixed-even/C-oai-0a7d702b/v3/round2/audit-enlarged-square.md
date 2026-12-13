# Independent review of the enlarged complete-complement square

12 December 2026. Non-author reviewer Astra (lean_check), for audit 33. All four input digests matched. The reviewed [calculation](enlarged-square.md) has SHA-256 cb90de18a58f494defaed411c95ca54ff5b32c9ae57ee86592eccfd6eb6134e0.

**Verdict.** The support, the numerical lower bound (2), both identities (3) and the proposed lower bound for the modified off-diagonal form follow from the indicated distribution inputs. The conclusion on central misses is in the iterated limit, first $N\to\infty$ at fixed sufficiently small $a$, then $a\downarrow0$. The restriction $a<10^{-5}$ alone does not make the written lower bound on $\rho_*$ exceed $1/4$ for every admissible $a$. The second square $U$ on $x=N-qk$ stays at the old level in [joint](../slopes/joint.md). Neither an upper estimate excluding misses nor a change in the original off-diagonal form follows.

## 1. Factorization and the distribution input

I checked [Maynard III, Theorem 1.2, p. 3](https://arxiv.org/pdf/2006.08250v1#page=3) directly and compared the local text, lines 174–204 and the [prior quantifier check](../scout/audit-long-prime-graphs-maynard.md). I use the theorem as a published input. In particular the maximum over the base residue precedes summation over the third factor.

If a divisor of a marked $d$ loses a chosen prime, its size is at most $N^{.25016-.025}=N^{.22516}<N^{1/4-a}$. Otherwise the same marking works. The prime ranges are disjoint since $.0646\le w\le .0832$. This proves divisor closure, also for $d$ with several possible markings.

For $m=[d,d']$ or $m=\ell[d,d']$ with $\ell\le N^a$, two unmarked small inputs give $m\le N^{.5-a}$. This is eventually inside the classical BV range at every cutoff $X\in[N/4,3N/4]$ for any fixed log saving. In all remaining cases retain one marking on an enlarged input. Then $m=m_1p_2p_3\le N^{.50032+a}$. With $\delta=.00037$ and the prescribed rounding,
\[
 .000005\le v'-v,\ w'-w\le .000010,\qquad
 .025005\le v'\le .040010,\quad .10461\le v'+w'\le .10822.
\]
The open ranges require $.0148<v'<.04741$ and $.10444<v'+w'<.09852+.4v'$. The last right side is at least $.108522$. The margin in the first factor is at least
\[
 (.50037-v'-w')-(.50032+a-v-w)\ \ge\ .00003-a>.00002 .
\]
Thus all three factors fit even with $X=N/4$ for large $N$. The number of endpoint triples is independent of $N$. For $(m,N)=1$, $b=N\bmod m_1p_2$ is reduced and independent of $p_3$ at fixed $m_1,p_2$. The lift $N\bmod m$ is admissible. Choosing one triple per distinct modulus lets the absolute discrepancy sum be bounded by the theorem with the maxima in the required order.

Write $\Delta_m(X)=|\pi(X;m,N)-\pi(X)/\varphi(m)|$. For fixed $C\ge0$,
\[
 \left(\sum_m\tau(m)^C\Delta_m(X)\right)^2
 \le\left(\sum_m\Delta_m(X)\right)
       O\!\left(N\sum_{m\le N^{.50032+a}}\frac{\tau(m)^{2C+1}}m\right).
\]
Here $\Delta_m(X)\ll N\tau(m)/m$, and the harmonic sum costs a fixed power of $L=\log N$. This permits every requested saving. For logarithmic weights, partial summation uses the endpoint bound times $O(L)$ and the integral of the pointwise sum against $dX/X$. The ordinary PNT replaces the unrestricted weighted count by interval length, since $\sum_m\tau(m)^C/\varphi(m)\ll L^{O_C(1)}$. One can keep the same central interval for all moduli. At most $\tau(m)^2$ pairs of divisors have a given LCM, and one extra prime label costs at most another factor $\tau(m)$. Coefficient sizes are divisor-bounded. The argument needs no theorem for all moduli of exponent $.50032+a$.

## 2. Diagonalization and marker mass

On the support put $g(d)=1/\varphi(d)$ and $h(d)=\prod_{p\mid d}(p-2)^{-1}$. Since $D(d)g(d)=h(d)$, the proposed coefficient satisfies
\[
 \lambda_d^*g(d)=H_*^{-1}\sum_{d\mid t,\ t\in\mathcal A}\mu(t/d)\mu(t)h(t).
\]
For squarefree $t$ the product of the signs is $\mu(d)$. Summing over multiples of $r$ and using divisor closure gives $y_r=\mu(r)h(r)1_{\mathcal A}(r)/H_*$. Also $\lambda_1^*=1$ and $|\lambda_d^*|\le D(d)$ since $dm\in\mathcal A$ implies $m\in\mathcal A$. The identity $g([d,d'])=g(d)g(d')\sum_{r\mid(d,d')}1/h(r)$ now gives $\sum_r y_r^2/h(r)=1/H_*$. The actual and model main terms in [the complete-complement calculation](../../../C-complete-whole.zh.md) are $H/H_*=HS/(\rho_*L)$. For the model, summing its equation (4) up to $N^{.50032}$ with the LCM coefficients costs $O(N^{.75016+o(1)})$.

For $N^{.25}<d\le N^{.25016}$ keep exactly one prime in each of the two full marking ranges and none there in the remaining $m$. This avoids double counting. With $s=v+w$, the interval for $m$ is $(N^{.25-s},N^{.25016-s}]$. The lower endpoint exponent is at least $.1418$, still at least $.0586$ after division by any forbidden prime. By [the Euler estimate (6)](../../../C-complete.zh.md), the initial mass and every such divided-interval mass equal $.00016L/S+O(N^{-.0586/4+o(1)})$. The additive constants cancel at the endpoints. To remove multiples of a forbidden $p\nmid N$, factor $h(p)$ and drop the extra coprimality to $p$ for an upper bound. The summed cost relative to the initial mass is at most
\[
 \log(.040/.025)+\log(.0832/.0646)+o(1).
\]
This uses $h(p)=1/p+O(p^{-2})$. The omitted primes dividing $N$ have total weight $O(LN^{-.025})$. For each $v$ the allowed $p_3$ weight is
\[
 \log\!\left(\frac{.1082-v}{.1046-v}\right)+o(1)
 \ \ge\ .0036/.0832+o(1),
\]
uniformly by Mertens on the indicated fixed power range. The $p_2$ weight tends to $\log(1.6)$. For a numerical check, the six terms $2\sum_{j=0}^5 z^{2j+1}/(2j+1)$ with error bounded by $2z^{13}/(13(1-z^2))$ at $z=3/13,93/739$ give $.47000<\log(1.6)<.47001$ and $\log(.0832/.0646)<.2531$. The conservative product is exactly
\[
 .00016\cdot.47000\cdot\frac{.0036}{.0832}(1-.47001-.2531)
 =\frac{11712447}{13000000000000}
 >.00000090 .
\]
The strict margin is about $9.575\cdot10^{-10}$. The initial interval supplies $1/4-a+o(1)$ and the entire containing interval at most $.25016+o(1)$ after normalization. This proves (2).

## 3. Folding the small prime and retaining the ordered rows

Fix $\ell\le N^a$ prime with $\ell\nmid N$. On the lattice avoiding $\ell$, the diagonal variables of $\lambda_r^*+\lambda_{\ell r}^*$ are
\[
 y_r^{(\ell)}=y_r+(g(\ell)^{-1}-1)y_{\ell r}
 =\frac{\mu(r)h(r)}{H_*}\left(1_{\mathcal A}(r)-1_{\mathcal A}(\ell r)\right)
 \qquad (\ell\nmid r).
\]
Indeed the old multiples containing $\ell$ have to be removed before inserting their folded versions. For the first support bound $R_0=N^{1/4-a}$ and the second $R_1=N^{.25016}$, any remaining $r$ lies in at least one of $(R_i/\ell,R_i]$. The original marking survives multiplication by $\ell$. The Euler estimate bounds the combined mass by $2\log\ell/S+O(N^{-c})$ for some absolute $c>0$. Hence $Q_\ell=\sum_r(y_r^{(\ell)})^2/h(r)\ll S\log\ell/L^2$ uniformly as $a\downarrow0$.

The folded LCM $e$ avoids $\ell$ and is formed from divisors still in $\mathcal A$. The actual and model congestion at $\ell\mid n$ has main term $H Q_\ell/(\ell-1)$ because the modulus is $\ell e$. Section 1 applies at once to the merged coefficients. The model remainder in this folded application may be taken as $O(N^{.75016+a/2+o(1)})$. This still saves a fixed power. Summing the main terms uses $\sum_{\ell\le N^a}\log\ell/(\ell-1)\ll aL+1$. Positivity permits the union bound. Nonunit $n$ contribute zero in the model and at most $N^{o(1)}$ from primes dividing $N$ on the true side.

The larger square-divisor exception costs $N^{1-a+o(1)}$. If the least prime exceeds $N^{1/2-a}$ then a composite is a near-balanced semiprime, and $W_*=1$ there. The two-root upper sieve of [joint §2](../slopes/joint.md) costs $O(a)+o_a(1)$ in normalized units, since the smaller-prime harmonic sum runs from $N^{1/2-a}$ to $\sqrt N$. On the retained rough support $W_*\ll_a1$ and $D(qk)=D(k)(1+O_a(N^{-a}))$. The prime layer again has weight 1. Subtracting it gives $1/\rho_*-1$ in the model and $1/\rho_*-G$ in the actual sum, up to $o_*(1)$ after division by $T=H/L$ and removal of the factor $S$. The total regularizer is $O_a(T/L)$. This proves (3).

## 4. Product BV and the off-diagonal moment

For each pair of coordinate subsets defining the square, expand the two auxiliary sums and fix $m,m'$. Each auxiliary measure has total mass at most $H_N(N^{.25016})/H_*=O(1)$. The estimates below are uniform in these integers, which is necessary before summing. There are $O_a(1)$ prime coordinates and the total number of candidate markers in each auxiliary integer is bounded by $.25016/.025$. The signs of the subset products are fixed and the factors $D$ can be replaced by 1 at cost $O_a(N^{-a})$ per tuple. Products containing a prime factor of $mm'$ above $N^a$ give $O_a(N^{1-a})$ integers by summing $N/p$ over such factors.

After this deletion, all remaining moving decisions are finite Boolean combinations of subset-product inequalities. A marker furnished entirely by the auxiliary integer imposes no new moving test. A marker using one free prime gives a one-coordinate interval, while a pair of free primes adds a two-coordinate product interval. The full subset cutoff in $dm\in\mathcal A$ gives a further subset-product interval. At a crossing of a nonempty subset threshold $Z$ the product lies within relative $O_a(L^{-F})$ of $Z$ on the whole small box. It has $O_a(ZL^{-F}+1)$ possible values and the complementary integer has $O(N/Z)$ possibilities. Since $Z\gg_a N^a$ at such a crossing, the total collar cost is $O_a(NL^{-F}+N^{1-a})$ per threshold, with bounded ordered multiplicity. This counts the entire collar before summing boxes. Empty subset tests are decided exactly. The original ordering and endpoint collars are unchanged.

Each deleted set of $M$ integers costs at most $O((MN L^{O(1)})^{1/2})$ against $U(N-n)$ by $\sum_{x\le N}\tau(x)^8\ll NL^{O(1)}$. The comparison term is cheaper on the rough support. On retained boxes dualizing the $q$-absolute value leaves a bounded phase on the least prime. A different prime in $k$ remains free, even for two factors. Disjoint ordered coordinate intervals give unique factorization in the other variable. The small-conductor Siegel–Walfisz estimate and larger-conductor multiplicative large sieve in [joint §3](../slopes/joint.md) therefore apply. Their moduli are from the unchanged $U$, at most $N^{1/2-2a}$. Choose $F$ for the collar loss and then the desired log saving to pay for the box count. This proves the modified joint (7) with arbitrary log saving.

In the notation of joint, $A_q\ll_a K_q/L$, $B_q\ge K_q/L^2$, $|c_{qk}|\ll_a1$, and $B\asymp T$ for small fixed $a$ and large $N$. The unrestricted comparison and the polynomial upper bound needed for the $L^2$ upgrade still use $U$. The diagonal is $O_a(N^{1/2-a+o(1)}/T)$, so $J(Y)=J(X)+o_a(1)$. The unrestricted subtraction costs $\sum_q A_q+o_a(T)$ by joint (5). Hence
\[
 \frac1B\sum_{q,k}c_{qk}X(N-qk)
 =\frac{1-G}{1/\rho_*-1}+o_*(1).
\]
The prime count $G$ is bounded by positivity of the full actual total. Squaring and retaining nonnegative variance gives the claimed lower bound. Since $r\mapsto(r/(1-r))^2$ is increasing on $(0,1)$, the lower limit on central misses is at least
\[
 (2500009/7499991)^2=0.1111121777816\ldots,
\]
about $1.06667\cdot10^{-6}$ above $1/9$ in the iterated limit. The form still uses a signed row contrast and an average over common primes $q$ at each fixed even $N$.

Signed by Astra. Paper review only. No Lean execution or external submission.
