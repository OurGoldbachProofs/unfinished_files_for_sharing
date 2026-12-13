RIGOROUS_PARTIAL_RESULT

# Audit 68. The cofactor test on two specified allocations

12 December 2026. Independent review by synthesis_audit. All seven SHA-256 bindings in audit 68 matched before review. The manifest itself hashes to `b081e71dfbdc282abf81386e724e74ca09a3206e02bbea87692f77097c0161c5`. The [synthesis](rough-separation.md) hashes to `73e18477dc285948bdc5a0ac0da9aa26a407fdaee5fcad99bb217f288ee98fb9`.

**PASS for the stated paper implication.** With [Karalis–Cleveland, Proposition 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) as an external preprint input, the limsup on the genuine data is below $1.00304$. Without the corner exclusions, the weaker upper bound $1.00908$ still suffices. The liminfs on the two prescribed dense models exceed $1.01025$ and $1.01431$ respectively. These tests are uniform in sufficiently large even $N$, with the cell limits stipulated for each model. The model bounds need no K5 input. Neither side uses GRH. This review checks the application of the preprint, taking its proposition as given. It confers no Lean, publication, priority, or parent-proof status.

## 1. Common quantity and singular factors

Use $N=2x$, $L=\log x$, $I=(x/2,x]$, $J=[x,3x/2)$, $S=S(N)$ and $\Pi=x/(2L)$. The reflection $n\mapsto v=N-n$ matches these endpoints exactly. The three disjoint prime bands of the synthesis give unique labels within $q=rst$ and $x^{.50020}\le q\le x^{.50023}$. Distinct $q$ dividing the same $n$ count separately on both sides. Their harmonic sum $T$ tends to $\prod_{[a,b]}\log(b/a)>0$ by Mertens. Only boundedly many primes $\ge x^{.149}$ divide $N$, so the omitted harmonic mass is $O(x^{-.149})$ uniformly.

Let $z=x^{.003}$, $P(z)=\prod_{p<z}(1-1/p)$ over primes and $V_N$ be the product in the synthesis. The ratio $V_N/P(z)$ has local factors
\[
 2\quad(p=2),\qquad p/(p-1)\quad(2<p\mid N),\qquad
 1-1/(p-1)^2\quad(p\nmid N).
\]
These are exactly the binary singular factors below $z$, including the factor at 2. The missing logarithmic tail is $O((1+\log N)/z)$ by the sum of reciprocal squares and the count of prime divisors of $N$. Thus
\[
 D=xTV_N/2=(1+o(1))\,S\Pi T/(.003e^\gamma),\qquad
 \frac{S\Pi T}{D}=\frac{S}{LV_N}\longrightarrow .003e^\gamma .
\]
In particular $D\gg x/L$ since $S\ge1$ by comparison with $2\prod_{j\ge2}(1-1/j^2)$. This calculation permits variable $S$. On genuine data $S a_n$ is exactly the reflected prime log weight, with no prime powers.

## 2. Where independence matters on genuine data

I checked the preprint's p. 18 against the pinned extraction. The retrieved PDF has SHA-256 `c4c9d7d25e9a7af9dda4399cdb4d043853a1e1954848bb485d623aa358f66d55` and the extraction has `cd2a94615bd8ed1779b2bbb10b208291aaae93fc66cc0641f1f3881cec2bded4`. See also the separate [§7 review](audit-k5-section7.md). K5 bounds a **signed** sum with three independent modulus arrays. It does not bound a sum of absolute discrepancies over moduli.

For [the two weights](two-weights.md) I checked [Iwaniec, printed p. 313, Lemma 3 (12)](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37127.pdf#page=4) on the original local scan, SHA-256 `a6a962b15345953fe522160e0323df2bee9b29a93102c9fba2ad2c9b047d70e9`. The upper weight test is on every odd prefix and survives restriction to any subfamily of $\mathcal U$. The dimension-one product condition is uniform by comparison to all odd primes, with the extra convergent factor $1+1/(p(p-2))$ over Mertens. Here $s=.020/.003=20/3$. Recomputing the trapezoid recursion gives $b_{17}=673$, hence $F(s)-1<.00004038$. There is slack for the asymptotic error below $K=1.00005$.

The same array $\lambda_e$ with $|\lambda_e|\le1$, $e<x^{.020}$, $(e,N)=1$ works in both main terms. Since $(q,e)=1$, the divisor sum on $(N-v)/q$ equals that on $N-v$ when $q\mid N-v$. Pointwise majorization gives $D\mathscr R(a)\le P_P$, $A_\lambda\ge0$ and $T V_N\le M_\lambda\le K T V_N$. For the joint main term, condition on the second set of marks. The surviving first marks have probabilities $1/(p-1)$ on the surviving subset. The signed expansion must be multiplied by a nonnegative square before averaging this upper bound. Tilting gives second-mark probabilities $1/(p-1)$ on $\mathcal U$ and $1/p$ elsewhere, including $1/2$ at 2. The normalization $\prod_{p\in\mathcal U}(p-1)^2/[p(p-2)]$ cancels against the leading factor of the Selberg denominator $G$ in [§§5–6](two-weights.md). The Euler convolution there has both nontrivial local error coefficients $O(p^{-2})$ independently of $N$. Therefore
\[
 0\le\Phi_N=\sum_{(e,f)=1}\lambda_e\rho_f/(ef)
       \le K V_N/(.084L)
\]
eventually. This uses one $K$, with $\rho_f$ depending only on $f,x,N$. The local divisibility events at a shared prime are incompatible. Independence of the **arrays** does not assert independence of those events.

For [the four-pattern identity](four-small.md), the local center before the [extended stopped presieve](../scout/audit-stopped-presieve.md) is $1_{(v,qe)=1}/\varphi(qe)$. At the final roughness $x^{.09}$ the $e$ restriction is automatic, while replacing the $q$ part by $1/q$ costs $O(x^{1-.149}L^2 T)$ against bounded multipliers before log weighting. This yields $M_\lambda$ with $\varphi(e)$, not $e$. The frozen polynomial has support exponent at most $.602$, and even $.604+.0005<.6051$ pays for unstopped prefixes. The [factored divisor estimate](audit-divisor-with-factor.md) applies with the marked prime $r$ and $qe\le x^{.52023}$.

For K5 take $X=PM\asymp x$, $a=N\le X\log^2 X$ and $\epsilon=10^{-7}$. Folding the smooth part into the complement in the stopped branch preserves $X$. The two preliminary groupings $(1,t,rse)$ and $(e,t,rs)$ split at $.03$ and have minimum first-slot margin $.00001$. The other three left exponents are bounded by $.97925,1.93284,1.90190$ respectively, including the moving-shift cost $7/32$. For the four later groupings in [§2](four-small.md), the minimum margins by column are $.00002,.00119,.06118,.08614$, sufficient after the $\epsilon,8\epsilon,15\epsilon,15\epsilon$ losses. The label $e$ is uniquely recoverable in each slot by size, and coprimality with $N$ is imposed separately on each factor. The Selberg coefficients never enter these calls.

On the grouped prime side one fixes all but one prime, transforming the reduced residue by a unit or obtaining zero on both sides. The free prime has fixed positive exponent. In the stopped branch the largest prime instead has logarithm at least $2L/(\log L)^3$, with $\sum 1/h\ll L$ for the other factors. Increasing the saving in prime Siegel–Walfisz absorbs both losses. Full rectangles, rough support, bounded tuple multiplicity on the fixed bands, and the moment truncations in the presieve allow unit normalization and a fixed power of $L$ in partition costs. On the subsequent prime boxes the exceptional sets cost $O((x|\mathcal E|)^{1/2}L^2)$ before log weighting by $|A_\lambda|\le\tau(N-v)$. This accounts also for repeated primes and the moving square-root boundary. Uniform intervals permit the final logarithm by partial summation.

I ran [four-small.py](four-small.py) successfully. For two large factors only $(i,j)=(0,0),(1,0)$ survive, with $h=1,0$. For one large factor and composite $v$, only $(1,1),(3,0)$ have $h=1$ and the polynomial vanishes in every surviving case. Without a large factor the four values in order $13,32,51,70$ are $6,-6,-30,-90$. The prime value is 1. Transposition gives precisely the signed identity. Only now may one discard $-6P_{13}$ and the three negative center terms. This gives
\[
 D\mathscr R(a)\le M_\lambda(W_P+6W_{13})
       +6P_{32}+30P_{51}+90P_{70}+O(xL^{-3}).
\]
The last error is $o(D)$. No cancellation is claimed on a single prime row.

## 3. Independent integration and fallback

Write $g=.42490$, $b=.14903$, $s_0=(3g-1)/2$. PNT gives $W_P\sim x/2$. The projected simplex for the $13$ row has $s_0\le s\le b$, $m_i\ge g-s$, $\sum m_i=1-s$. At fixed $s$ its area is $(1-3g+2s)^2/2$. Its denominator satisfies
\[
 s\prod_i m_i\ge s(g-s)^2(1+s-2g)\ge s_0(g-s_0)^3 .
\]
The log derivative of the middle expression exceeds $1/b-2/(g-b)+1/(1+b-2g)>2.8$ in the interior. Counting the last prime by PNT, using harmonic measures on the others and dividing by $3!$ for the medium factors gives
\[
 \frac{6W_{13}}{x/2}\le U_{13}+o(1),\qquad
 U_{13}=\frac{(1-3g+2b)^3}{12s_0(g-s_0)^3}<.000325288335127 .
\]
All coordinates stay away from zero. Displacements of the cuts by $O(1/L)$ have vanishing limiting mass.

For [the three-row cover](three-S-cover.md), $6\binom i3$ is at least the desired coefficient in each disjoint row. The other primes exceed the Selberg cutoff $x^{.084}$. Mark an unordered triple $d$ of small factors with exponent sum $t$ and minimum $m$. Pair the remaining small factors and keep the medium ones singly. There are exactly two blocks, each of exponent at least $g-m$ by admission. Thus $t\ge g$ and $t+2(g-m)\le1+\log(3/2)/L$. The latter inequality is optional.

The enlargement is pointwise before expanding either signed weight. The grouped indices $df,qe$ are bounded by $x^{.61509},x^{.52023}$, with separate coefficients of size $x^{o(1)}$. Only coprime pairs are compatible since $(qe,N)=1$. The conditions $(d,q)=1$ and $(f,e)=1$ both remain in the main term, since the other cross pairs are coprime by size. The marked prime $r\mid qe$ is unchanged. Substitution into [the divisor comparison, §§2–4](audit-divisor-with-factor.md) gives margins $.01368,.00983$. The aggregate error $O(Lx^{.9987})$ is $o(D)$. The $\Phi_N$ upper bound now permits dropping $(d,q)=1$ from the remaining positive harmonic sum. Its unordered factor $1/6$ cancels the covering factor 6. Consequently the ratio of the three positive counts together to $D$ is bounded by $K I/.084+o(1)$ with $I$ the clipped integral of the cover. Applying $K$ twice or adding three copies of that integral would change this calculation.

I recomputed $I$ by a different slice. Use $z_i=(b-a_i)/b$ for the marked exponents, $r_0=2219/14903$, $\delta=117/14903$, $h=(r_0-\delta)/2$. In the simplex $\sum z_i\le r_0$ the three discarded corners $z_i>\delta+z_j+z_k$ are disjoint. On the first one put $w=z_2+z_3$, so $0<w<h$ and $\delta+w<z_1<r_0-w$. For a monomial with powers $j,l,i$ set $m=l+i$, $n=j+m$. Its full integral is $r_0^{n+3}j!l!i!/(n+3)!$. Its first-corner integral equals
\[
 \frac{l!i!}{(m+1)!(j+1)}
 \sum_{k=0}^{j+1}\binom{j+1}k
 \left((-1)^k r_0^{j+1-k}-\delta^{j+1-k}\right)
 \frac{h^{m+k+2}}{m+k+2}.
\]
This follows by integrating $z_2$ from 0 to $w$ and then $z_1$. Sum full minus three corner integrals over all triples with $n\le16$. For $\prod_i(1-z_i)^{-1}$ the omitted nonnegative terms are bounded pointwise by $t^{17}/(1-r_0)$ with $t=\sum z_i$. Integrating over the full simplex gives a single error bound $r_0^{20}/(40(1-r_0))$.

The exact rational sums gave these outward endpoints in units $10^{-15}$.

| Quantity | Lower | Upper |
|---|---:|---:|
| Full integral | 617614956788 | 617614956789 |
| One corner | 131569164566 | 131569164567 |
| $I$ | 222907463088 | 222907463089 |
| $K I/.084$ | 2653792957871 | 2653792957872 |
| $K(1+U_{13}+I/.084)$ | 1003029097557414 | 1003029097557415 |

This verifies the rounded arithmetic in the synthesis. In particular $1.00005(1+.000325289)+.002653792957872=1.003029098222322$. For a separate check dispense with the block restriction, bound $\prod(1-z_i)\ge1-r_0$, and use the weaker floor $.274$ on each medium factor. Then
\[
 1.001\left(1+\frac{(1-3g+2b)^3}{12s_0(.274)^3}
                  +\frac{r_0^3}{6(1-r_0)(.084)}\right)
 <1.009079560510035 .
\]
This fallback still needs the signed identity, the joint weight estimate and the divisor comparison.

## 4. Adversarial checks on the models

For $y=\exp(L^{1/10})$ the common baseline is $S b_n=P(y)^{-1}1_{(N-n,\prod_{p<y}p)=1}$. On $n=qm$ every prime below $z$ is a unit against $q$. Below $y$, the forbidden classes for $m$ are $N\bar q$ and, only for $p\nmid N$, zero. This includes exactly one forbidden class at 2. From $y$ to $z$ only the latter restriction remains. After multiplying by $P(y)^{-1}$ their joint density divided by $V_N$ is
\[
 \prod_{y\le p<z,\ p\nmid N}\left(1+\frac1{p(p-2)}\right)=1+O(1/y).
\]
Removing the primes of $N$ from the baseline condition would spoil this equality.

The [baseline proof](rough-model-floor.md) uses upper Bonferroni brackets and a telescoping lower correction. On the first block the relative error is smaller than every fixed inverse power of $L$ by the degree $2\lceil(\log L)^2\rceil$. For the rest, the sum of relative errors is at most $9\cdot462/(461\cdot20!)+o(1)<3.71\cdot10^{-18}+o(1)$. The complete residue product factorizes across blocks, and the correction costs at most this sum times its exponential relative to the full density. Thus no extra inverse power of the density is lost. The expanded support is at most $x^{.003(40+4)+o(1)}$, so even $x^{.50023}$ moduli with $x^{o(1)}$ classes per divisor cost $x^{.63223+o(1)}=o(D)$ in endpoint errors. This gives $|\mathscr R(b)-1|\le10^{-16}+o(1)$. It does not require an exact limit of one.

For [allocation 1](switched-wall.md) and [allocation 2, §5](variable-cap-wall.md), write $\nu=.14868$, $g_0=.499999$ and $\theta=1-g_0$. No tested multiple can be an erased prime. An erased triple would equal $q<x/2$. Every compensator is $dP$ with $P>x^\theta$ prime and $d<x^{g_0}/2$. None of the three labels can be $P$, and $q>d$. Thus only upward quintuple changes occur, and both remaining factors exceed $x^\nu>z$. All changed incidences survive, even when a residual prime divides $N$.

I checked the endpoint and reduced-residue maxima of [Sedunova, Theorem 1.1](https://archive.numdam.org/item/10.5802/jtnb.1098.pdf#page=3). For a fixed product of the other rough factors $d'$, the final-prime scale $X=x/d'$ is at least $x^\nu$ when nonempty. Each Bonferroni modulus $y^{O_A(\log L)}=x^{o(1)}$ is within the theorem, and each subset gives one reduced class after primes dividing $N$ are omitted at this step. The summed prime-power and partial-summation costs permit any fixed inverse log saving. The product for the final prime is $V_N(y)/(P(y)S)=1+O(L/y)$. This differs from the integer baseline calculation. Summing over the other rough factors costs bounded harmonic mass. This works uniformly in the cells at each fixed partition power and then along the prescribed slow diagonal. After taking uniform cell multipliers one can count the unscaled completions over all of $I$.

For the exponents $a,b',c$ of $q$, put $\sigma=1-a-b'-c$. The residual pair has exponent below $g_0$ with fixed slack. Both cross pairs with $c$ must be small in $\mathcal F$, giving the interval $(\theta-a-b',g_0-c)$ for a residual coordinate with multiplicity two. In $\mathcal G$ only $c$ and the larger residual coordinate can be the unique large pair. Its complement is small and the next cross pair must also be small, giving $(\theta-c,g_0-b')$ with multiplicity one. The other residual coordinate is at least $.149781+O(1/L)>\nu$ in the latter range. Endpoint displacements of size $O(1/L)$ have vanishing mass. Repetitions cost at most $L^{O(1)}(\sqrt{x/q}+(x/q)x^{-.149})=o(\Pi/q)$ per $q$. Thus the coefficients per $\Pi/q$ are
\[
 J_F=\sigma^{-1}\log\frac{g_0-c}{\theta-a-b'},\qquad
 J_G=\sigma^{-1}\log\frac{(g_0-b')(g_0-a-b')}{(\theta-c)(\theta-a-c)}.
\]
Taking the smallest numerators, largest denominators and $\sigma\le .4998$, the lower logarithm polynomial $2(w+w^3/3+w^5/5)$ at $w=(r-1)/(r+1)$ for a ratio $r>1$ gives $J_F>.79316$ and $J_G>.90437$.

I reran [the shifted numerical certificate, §4](audit-switched-numeric.md) at $\nu=.14868$, $g_0=.499999$, $m=500000$ with its pinned star routines. This reproduced $B'\ge.056052483052$, $U'\le.003850423594$. The second allocation has $V_G\le .694(g_0-3\nu)^3/(36\nu^3(1-g_0))<.00184298$ from the row bound $W_1<\log 2$. The limits of the increment multipliers on $\mathcal F$ are
\[
 t_1=B'/(6U')>2.42624,\qquad
 t_2=B'/(6U'+(160/69)V_G)>2.04532 .
\]
The $\mathcal G$ multipliers are 0 and $(40/69)t_2$ because the second cell scaling is common to $2.30$ and $4/3$. The uniform inequalities give $t_1J_F>1.92$ and $t_2(J_F+(40/69)J_G)>2.68$. Averaging with $1/q$ preserves these bounds. The increments on the scale of $D\mathscr R$ therefore carry the factor $S\Pi T$. I obtain $e^\gamma>1.780405$ by the degree-12 sum in [the model proof, §4](rough-model-floor.md). Already the weaker $1.78$ gives lower gains $.0102528$ and $.0143112$ before the possible $10^{-16}$ baseline loss.

## 5. Boundary of the conclusion

The [avoidance construction, §2](audit-avoid-triples.md) protects all the tested moduli because $[.50020,.50023]\subset[.500001,.502]$. Its statistic equals the baseline, while prime indices may be erased. Every tested index is composite. The result separates the two specified **dense** allocations from genuine data at a fixed target. It does not separate all feasible allocations, extend automatically to thinning or arbitrary cell scales, supply an effective threshold, or show that a failure of Goldbach forces either such allocation. The parent implication remains open.

~~~json
{
  "verdict": "PASS",
  "critical_errors": [],
  "gaps": [],
  "repair_hints": "",
  "covered_scope": "Seven bound inputs, genuine upper bound with and without clipping, two fixed dense lower bounds, applicable arrays, singular factors and asymptotic quantifiers.",
  "residual_risk": "K5 Proposition 7.1 taken as an external preprint input. No independent reconstruction of that proposition here. No formalization, effective threshold, universal allocation or parent-proof claim."
}
~~~
