# Independent review of the simultaneous long-graph replacements

12 December 2026. Reviewer Astra (lean_check), non-author, audit 25. Frozen [long-prime-graphs](long-prime-graphs.md), SHA-256 ec5707d40e5b001b0d1eb60c34cfaeedb1a4134f6559f6ee278c01a63b0094f0. This paper review concerns the stated coefficient boxes only. I did not consult a supplementary argument.

**Decision.** The estimates (2)–(3) hold with the maximal interval and the stated dependence of the short divisor coefficients on $q,N$. The admissibility argument and the counting lower bound (4) hold. Section 5 below clarifies the earlier $\Lambda$ convention and the normalization of $\beta_{qd}$. Section 6 gives an independent refinement of the unweighted count. The signed replacement has the full weighted product of two sieve models as its main term. The positive Euler product of (10) applies to the special unweighted calculation. Neither gives the required upper bound on the original C4 marked statistic.

## 1. Geometry and the two norms

With $N^a\le Q$ and $2Q\le N^{1/2-a}$ the coefficient intervals have integer cardinalities $\asymp N/Q^2$ and $\asymp N/Q$, both tending to infinity by fixed powers of $N$. Indeed $N/Q^2\ge4N^{2a}$. For $Q\le q<2Q$ either argument $q(Aq+B)$ or $q(Cq+D)$ lies between $(1/40+1/4)N$ and $(4/32+6/10)N$, namely $.275N$ and $.725N$. Thus both reflected values lie in $I$. For the auxiliary prime $N/Q<p<2N/Q$, all slopes with $N-qk\in I$ lie strictly between 0 and $p$, and all labels are distinct modulo $p$.

The sequences are deterministic before the relevant graph is drawn. In particular, (3) can be applied conditionally given independent outside data, with its right side evaluated at those data. There is no supremum over the coefficients or over $b_q$ inside the expectation. For $k\ge1$, $|W_q(k)|\le\tau(k)^{c+1}$. Since $|P|,|P^\sharp|\ll L$ and $\sum_{k\le p}\tau(k)^v\ll_v p L^{O_v(1)}$ for fixed $v$, the normalized mean square in (6) is $O_c(L^{O_c(1)})$. This applies separately to each half of the discrepancy. The slot $k=0$ is given value zero.

## 2. Major frequencies, including nonunits

For $H=L^R$ and fixed $r\le H$, a major frequency has $rh-bp$ an integer of absolute value at most $2H$. Its value fixes $h\bmod p$ because $r<p$. There are $O(H^2)$ major frequencies in total, including zero. Fix one representation and split $k$ into residues modulo $r$. Partial summation of the residual phase costs at most $1+2\pi p|h/p-b/r|\ll1+H$ over any permitted interval. Once $d\mid k$ is imposed, the compatible $k$ form a single class $v$ modulo $[d,r]$. The reflected variable runs in a class $s=N-qv$ modulo $m=q[d,r]$, with
\[
 m\le2QZH\le N^{1/2-\eta/2}
\]
for large $N$. This conversion uses the least common multiple even if $d,r,q$ have common factors.

For reduced classes use [Sedunova, Theorem 1.1, printed p. 636](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3). Its center is the endpoint divided by $\varphi(m)$. Both endpoint and reduced-class maxima are inside the sum over moduli. Taking differences of endpoints, using one-sided limits if necessary, gives the interval discrepancy. Removing proper prime powers costs $O(\sqrt N L^2)$ per modulus, with aggregate $O(N^{1-\eta/2}L^2)$. The unweighted saving can therefore be any fixed log power. To include $\tau(m)^v$, use Cauchy with $\sum_m\tau(m)^{2v}E_m\ll_v NL^{O_v(1)}$ from $E_m\ll NL\tau(m)/m$. For fixed $r$, both $q$ and $d$ divide $m$, so their multiplicity is at most $\tau(m)^2$ and their short coefficient has modulus at most $\tau(m)^c$. This is why the estimate handles arbitrary signs and $q$-dependence with the given bound.

For the model on a reduced class, omit primes dividing $m$. Each remaining prime $\ell<y$ excludes one residue among the progression indices. Use two consecutive Bonferroni truncations of degrees $j-1,j$, $j$ even and chosen sufficiently large on the scale $\log L$. The difference of the independent brackets is at most $(e\sum_{\ell<y}\ell^{-1}/j)^j$. Each squarefree modulus enters once and the endpoint errors, including $C_y$, cost $O(C_y y^j)=N^{o(1)}$. The surviving density times $C_y$ is $(m/\varphi(m))(1+O(L/y))$ since the omitted primes of $m$ above the cutoff contribute $O(L/y)$ to its logarithm. This yields an error $O_V((N/m)L^{-V})$ for any prescribed $V$, uniformly even for a short partial interval. The scale is the **full** progression length $N/m$. Summation in $q,d$ with absolute coefficients and the $r(1+H)$ losses only consumes fixed powers of $L$.

For nonreduced classes no prime in $I$ can share a divisor with $m<N/4$. A common prime below $y$ kills the model too. Otherwise a common prime $\ell\ge y$ cannot be $q$ because $q\nmid N$, and cannot divide $r<y$. Hence $\ell\mid d$, and $\ell\mid N$ follows from $d\mid v$. Using $N/m+1\ll N/(qd)$ and $\tau(\ell n)\le2\tau(n)$, the cost for each residue is
\[
 \ll NL^{O_c(1)}\sum_{\substack{\ell\mid N\\\ell\ge y}}\ell^{-1}
 \ll NL^{O_c(1)}/y.
\]
The indicator includes all primes below $y$ even when $y$ is nonintegral. The result is negligible for every fixed power of $L$ after the residue and variation losses. Dividing by $p\asymp N/Q$ proves (5).

## 3. Remaining frequencies and the maximal interval

For a fixed label interval absorb it in $b_q$. The intercept sum of the nonnegative square can be enlarged to the whole field with cost $p/\#\{B\}=O(1)$. On the original box no slope wraps. After enlargement the field functions are used periodically. Intercept orthogonality with the $p^{-1}$ normalization gives (8). For each major frequency the squared sum is at most
\[
  \left(\sum_q|b_q|^2\right)
  \max_q|\widehat f_q(h)|\sum_q|\widehat f_q(h)|.
\]
The maximum is bounded using (6), and (5) pays for all $O(H^2)$ frequencies by increasing its prescribed saving.

For a minor frequency put $\theta=h/p$ and $D_0=\lfloor p/H\rfloor$. Dirichlet approximation followed by reduction gives a coprime fraction $b/r$ satisfying $r\le D_0$, $|\theta-b/r|\le1/(rD_0)\le2H/(rp)$. Hence $r>H$ and the error is at most $1/r^2$. The available $A$ form consecutive integers of cardinality $s\asymp p/Q$. The geometric sum for the Gram entry at difference $n$ is bounded by $\min(1,1/(s\|n\theta\|))$, using 1 at zero distance. Partition $|n|\le2Q$ into blocks of length $\lfloor r/2\rfloor$. Within each block, separation is at least $1/r-(r/2)/r^2=1/(2r)$. Counting the closest points trivially and the rest harmonically gives
\[
 \ll (1+Q/r)(1+(r/s)\log(2r))
 \ll_a QL/H.
\]
Here $Q/r\le Q/H$, $r/s\ll Q/H$, $Q/s\ll Q^2/p\ll QN^{-2a}$ and $1\ll Q/H$ eventually. By the row-sum bound on the Hermitian matrix and Parseval, the minor cost is at most $Q L^{O_c(1)}H^{-1}\sum_q |b_q|^2$.

For the supremum pad the integer range by zeros to a dyadic interval of size $O(Q)$. Any subinterval is the union of at most two dyadic intervals per scale. Cauchy bounds the squared maximum by $O(\log Q)$ times the sum of squared sums over **all** dyadic intervals. At each scale the right sides of the fixed-interval estimates add to the original squared coefficient norm times the common bound. The extra cost is $O((\log Q)^2)$. Choose $R$ first to absorb the desired saving and this loss, then choose the exponent in (5) to pay the major frequencies. This proves (3) without uniformity over graph-dependent outside weights.

## 4. Inserting both discrepancies and counting true triples

Writing $\Delta=P-P^\sharp$, the signed product difference equals
\[
 \Delta(F)P(G)+P^\sharp(F)\Delta(G).
\]
In the first term condition on $(C,D)$, so $b_q=\alpha_q W'_q(j_q)P(G(q))$ is fixed for the first graph. In the second term condition on $(A,B)$, so $b_q=\alpha_q W_q(k_q)P^\sharp(F(q))$ is fixed for the second graph. In each case the expected squared norm of $b$ is $O_c(QL^{O_c(1)})$ by the separate estimates in §1 and the bounded intercept enlargement. The squared interval supremum of the sum is at most twice the sum of the two squared suprema. This proves (2) after increasing the log saving in (3). Markov with threshold $Q L^{-T}$ and $M=3T$ gives the claimed exceptional proportion.

For unit divisor weights and $\alpha_q=\log q$ one may take $\eta=a$ and $c=1$. On admissible tuples neither polynomial is the zero polynomial modulo any prime. Thus $\nu_\ell\le4$ and each density $\nu_\ell/(\ell-1)$ is below one. The bracketing argument is now on prime labels, with at most $\prod_{\ell\mid d}\nu_\ell\le\tau(d)^2$ reduced residues by CRT. The moduli are bounded by $y^j=N^{o(1)}<Q^{1/3}$. Apply the same maximal theorem at $2Q$ to both endpoints of $[Q,2Q)$, using its full endpoint range up to $2Q$. The total discrepancy is $O_{a,V}(Q L^{-V})$ after all fixed-power losses. Removing $q\mid N$ costs $O(L^3)$. This proves (10).

Put $\mathcal D_y=C_y^2\prod_{\ell<y}(1-\nu_\ell/(\ell-1))$. At $2,3,5$ the local factors have fixed positive lower bounds by admissibility. For $\ell\ge7$, $(1-4/(\ell-1))(1-1/\ell)^{-4}=1+O(\ell^{-2})$ is positive. Hence $\mathcal D_y\gg(\log y)^{-2}=L^{-1/5}$. The model mass is $Q\mathcal D_y$, and each hit contributes at most $L^3$ to the true weighted sum. This gives (4) with $3+1/5=16/5$. More precisely, outside the stated exceptional proportion, on admissible tuples
\[
 \#\{\text{hits}\}=\frac{Q\mathcal D_y}{(\log Q)L^2}(1+O_a(1/L)).
\]
Indeed on every hit $\log q=\log Q+O(1)$ and $\log F,\log G=L+O(1)$. Use a replacement error below $Q L^{-2}$ and increase the exponent for any required exceptional proportion.

The four congruences modulo 30 have probability $30^{-4}+o_a(1)$ and protect the label 1 at $2,3,5$. For $\ell\ge7$ a local obstruction requires one polynomial to vanish identically, hence $\ell\mid N$ and one coefficient pair is divisible by $\ell$. The conditional probability of this for the first pair is at most $(1/\ell+O(Q^2/N))(1/\ell+O(Q/N))$, since $\ell$ is coprime to 30. The second pair has the same bound. Summing over $O(L)$ prime divisors of $N$ gives at most $2\sum_{n\ge7}n^{-2}+o_a(1)<1$. The probability of identical lines is $O(Q^3/N^2)\ll N^{-1/2-3a}$, and distinct lines have at most one crossing. Removing it cannot change the lower bound.

## 5. Scope of the C4 application

For [joint C4](../slopes/joint.md) the squarefree support of $\beta$ makes the split into indices prime to $q$ and indices $qd$ exact even when $q\mid k$. The second sum has $QZ=R_0^2\le N^{1/2-2a}$, or is empty. To match the numerical coefficient constraint in (1) literally one may use $\beta_{qd}/16$, since $\tau(qd)^4\le16\tau(d)^4$, and move the factor 16 into the outside weight. The first sum has the stated restriction $QZ\le N^{1/2-\eta}$. On partial boundary blocks one may decrease the positive scale parameter $a$ in the graph estimate, retaining the original sieve cutoff. Use zero coefficients for ineligible labels.

One convention deserves clarification. The [earlier marked entry](marked-prime-errors.md) uses $\Lambda-P^\sharp$, while this paper uses $P-P^\sharp$. As an outside weight independent of the replaced graph, either has the needed squared-norm bound. For a replacement on the short-divisor axis itself, fixing $q,A$ and varying $B$ gives distinct reflected integers, of which at most $O(\sqrt N L)$ can be proper prime powers. Their probability is $O(\sqrt N L/p)\ll N^{-a}L$. Since the divisor weights are $N^{o(1)}$ pointwise, Cauchy in the labels absorbs this change even for (3), with error $O(QN^{-a+o(1)}\sum_q|b_q|^2)$ in mean square. This supplies more than any fixed log saving. It gives no license to impose an unrestricted least-factor mask on the same axis.

The full signed main term in (2) keeps $\alpha_q W_q(k_q)W'_q(j_q)$ multiplying $P^\sharp(F(q))P^\sharp(G(q))$. It may have either sign. A normalized outside factor $O_a(L^3/Q)$ in (3) with squared outside norm $O_a(QL^{O(1)})$ before normalization costs only fixed powers of $L$. This observation does not transfer the unweighted positivity to C4, supply both original marked masks, or identify the present box distribution with the earlier affine sampling law.

## 6. Independent additional count from the same boxes

The following strengthens the unweighted lower bound in the review. It uses only the joint distribution of finitely many residues of the **coefficients**, with the number allowed to grow slowly. All probabilities are over the full coefficient box before conditioning on admissibility.

Fix $T>0$, let $m=\lceil(T+1)\log L\rceil$ and $U=256m$. For $U\le\ell<y$ put $\nu_\ell^*=\min(\nu_\ell,4)$. Let $\mu_\ell$ be its expectation with all four coefficients uniform modulo $\ell$. For each invertible label $t$, $F(t)$ and $G(t)$ are then independent and uniform modulo $\ell$ by varying $B,D$. Hence $\mu_\ell\le(\ell-1)(2/\ell-1/\ell^2)\le2$. The clipping avoids an unbounded variable when a polynomial vanishes identically. On admissible tuples it changes nothing.

Define $X=\sum_{U\le\ell<y}(\nu_\ell^*-\mu_\ell)/\ell$. Compare its $2m$-th moment with the one in the product model of independent coefficient residues for different primes. Every monomial involves a product $d$ of at most $2m$ distinct primes, so $d\le y^{2m}=N^{o(1)}$. On an interval of $H$ consecutive integers the residue distribution modulo $d$ has total variation distance at most $d/H$ from uniform. For the four independent intervals the sum of these bounds is $O(dQ^2/N)$. CRT identifies the uniform distribution with the product model for this monomial. Summing absolute discrepancies in the expanded moment therefore gives
\[
 \ll (Q^2/N)y^{2m}\left(4\sum_{\ell<y}\ell^{-1}\right)^{2m}
 \ll N^{-2a+o(1)}.
\]
Here $m=O_T(\log L)$ and $2m\log y=o(L)$. No independence of all primes up to $y$ in the actual boxes is asserted.

In the independent model each centered variable divided by $\ell$ has exponential moment at parameter $t$ bounded by $\exp(8t^2/\ell^2)$. Indeed subtract an independent copy using Jensen, then use symmetry, the difference bound $4/\ell$ and $\cosh x\le e^{x^2/2}$. With $S_U=\sum_{U\le\ell<y}\ell^{-2}\le1/(U-1)$, exponential Markov gives tail $2\exp(-x^2/(32S_U))$ at $|X|>x$. Integrating gives moment at most $2m!(32S_U)^m\le2(1/4)^m$. The moment comparison and Markov thus yield $\Pr(X>1)\ll_{a,T}L^{-T}$.

On admissible tuples with $X\le1$, the logarithm of the part of $\mathcal D_y$ at $\ell\ge U$ is
\[
 \sum_{U\le\ell<y}(2-\nu_\ell)/\ell+O(S_U)\ge-X-O(S_U).
\]
This part is bounded below by a positive constant. The small-prime product costs only $(\log U)^{-2}$ by the earlier elementary argument. Consequently, outside a proportion $O_{a,T}(L^{-T})$ of the whole box, every admissible tuple has
\[
 \boxed{\displaystyle\#\{\text{hits}\}\gg_{a,T}
        \frac{Q}{L^3(\log\log L)^2}.}
\]
For a positive proportion with a fixed lower constant, one can instead fix $m$ large enough that $2(1/4)^m$ is below half the positive admissibility proportion and keep $U=256m$ fixed. This gives $\gg_a Q/L^3$ on a positive proportion. Both refinements concern unweighted counts and preserve the limitation in §5.

Signed by Astra, independent reviewer. No Lean execution or external submission.
