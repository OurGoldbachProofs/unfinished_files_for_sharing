# Audit 62, signed lower polynomial and surviving prime counts

12 December 2026. nt_scout, second assignment in audit 62. All four fixed hashes matched. The [frozen draft](direct-minorant.md) has SHA-256 c84d40df66f3717314de93cd89cec81e71e5ce432c73524bc7df44d612cac087.

**Verdict.** Sections 2–3 pass assuming the separately reviewed aggregate comparison (2) and [the direct box estimate (3)](direct-box.md). The claimed $.817$ is safe. Sections 4–5 below give two supplementary bounds, $.84861$ with the original polynomial and $.8509$ with two extra divisor terms. These use the same analytic inputs and have no second review here. The incidence requires a composite divisor in the reflected variable. It cannot itself be a Goldbach representation.

## 1. Presieve with signed coefficients

Retain the sets $S,M,G$ and the counts $i,j,k,h$ of the draft. The coefficient
\[
 B(v)=1-i-j-h+\binom i2-\binom i3+ij/3
\]
is a linear combination $\sum_{d\mid v}a_d$ on squarefree $d$ built from the indicated singleton, pair and triple selections. The largest small products have powers $.302,.453,.452$ respectively for two $S$, three $S$, and an $S,M$ pair. The $G$ test is a singleton through $\sqrt{3x/2}$. Consequently the coefficients are bounded, all their nontrivial prime factors exceed $x^{.09}$, and $\sum |a_d|/d=O(1)$ by Mertens.

Apply [the explicit block weights §2](audit-direct-sieve.md) with $z=x^\eta$ and $m=\lfloor .001/(8\eta)\rfloor$. Their upper and lower polynomials have coefficients of modulus at most one, squarefree support with primes strictly below $z$, and exponents at most $\eta(4m+6)\le.0005+6\eta<.001$ for small fixed $\eta$. Their Bernoulli main terms bracket $V(z)=\prod_{p<z}(1-1/p)$ with relative gap $\rho(\eta)=o(\eta)$. Only a vanishing relative error after division by $\eta$ is needed in this argument.

For the upper bracket on $B(v)1_{P^-(v)\ge z}$, use the upper polynomial on $a_d\ge0$ and the lower polynomial on $a_d<0$. Exchange them for the lower bracket. The support product $de$ uniquely recovers $e$ as its part below $z$. The resulting coefficients are bounded globally and the support is at most $\sqrt{3x/2}\,x^{.001}<x^{.5011}$ eventually. Since $A(v)\ge0$ one can use each of these two aggregate arrays in (2), with $b_q=1$. No absolute sum of individual $d,q$ remainders is needed.

For $(de,q)>1$ the incidence is impossible since $(N,q)=1$, and any common factor must already divide $d$. A fixed prime divisor in one of the prescribed bands costs $O(x^{-.149})$ in the harmonic mass of the affected $q$. There are at most three choices from $d$. Summing over $d,e$ with absolute harmonic weights costs at most an additional logarithm, giving $O(x^{1-.149}L)$ after multiplying by $|J|$. The constant sequence $T$ costs $O(Tx^{.5011})$ in endpoint errors. Both aggregated bracket values therefore have the common main term
\[
 |J|TV(z)\sum_d a_d/d
\]
up to $O(xTV(z)\rho(\eta))$ and the preceding power-saving errors including (2). The same bracketing is applied separately to both nonnegative sequences. As $T$ tends to a positive constant and $LV(z)\ll1/\eta$, the normalized difference vanishes by first taking the limsup over targets and then $\eta\downarrow0$.

## 2. Deletion and sign

Keep the bad-band endpoints in the indicated closed bands and partition the good ranges disjointly. At fixed $\eta$ the nonsquarefree rough support costs $O_\eta(x^{1-\eta})$ even if counted once per good divisor. The factors $A(v)$ and $B(v)$ are bounded by the fixed exponent floors, and the good-prime multiplicity is $O_\eta(1)$. For squarefree $v=pb$ and good $p$, $B(v)=B(b)$, with $h$ still computed at the common external cutoff $\sqrt{3x/2}$. Every good factor retains the same cofactor formula. The factor $1/(1+r(b))$, where $r$ counts all good divisors, divides by precisely the number of choices of $p$. Restoring repeated products in the bilinear estimate is harmless. Thus (3) deletes the entire good-factor support at $o_\eta(\Pi T)$ cost. The remaining squarefree support no longer depends on $\eta$. Its signed sum is therefore $o(\Pi T)$ along all sufficiently large even targets.

On the remaining support $B=1$ for primes. For a composite with $i=0$, either $j\ge1$ or both factors lie in $G$ and the smaller is at most $\sqrt{3x/2}$. Consequently $B\le0$. For $i\ge1$,
\[
 B=-\binom{i-1}3+(i/3-1)j-h.
\]
For $i\le3$ this is nonpositive. For $i\ge4$ one has $j\le2$ by the floors, and $\binom{i-1}3\ge2(i/3-1)$ follows already at four and persists by taking first differences. The signed cancellation and $A\ge0$ give, summing composites on this support only,
\[
 \sum_{v\in J,\ v\ {\rm prime}}A(v)
 \ge T\left(\#\{p\in J:p\ {\rm prime}\}-\sum_{v\ {\rm composite}}(-B(v))\right)
         +o(\Pi T).
\]
The prime count is $(1+o(1))\Pi$. Negative actual composite contributions can only strengthen this lower bound.

## 3. Original integral and reproduction

At most ten factors occur. For each pattern the ordinary prime harmonic measure on the unit-sum simplex has factorial divisor $i!j!k!$ as in [the previous count §5](audit-direct-sieve.md). The plane at exponent $1/2$ for $h$ shifts by $O(1/L)$, which has vanishing limiting effect. With $k=0$ use the identity $\sum t_a=1$ to eliminate a coordinate after canceling its reciprocal. With $k=1$ eliminate the $G$ factor, bounding its exponent from below by $\max(.424,1-.151i-.301j)$. If $.151i+.301j+.5k<1$ and $k>0$, necessarily $h\le k-1$ eventually. Always $h\ge\max(0,k-1)$ because two primes above the cutoff would already exceed $3x/2$ in product.

With two $G$ alone there is no loss outside the null central strip. The only other case with $k=2$ is $(i,j)=(1,0)$. Both large factors have exponent at most $.478+o(1)$ so $h=2$ and the loss coefficient is two. For fixed $S$ coordinate $t$, eliminating the last factor gives
\[
 \frac1{2t}\int_{.424}^{.576-t}\frac{dv}{v(1-t-v)}
   =\frac1{t(1-t)}\log\frac{.576-t}{.424}.
\]
The two orderings have already been accounted for. On each cell the left endpoint maximizes the log and $1/t$, while the right maximizes $1/(1-t)$. For $r\ge1$ and $z=(r-1)/(r+1)$, $\log r\le 2(z+z^3/(3(1-z^2)))$ by the positive odd series. This includes the exact tail bound used in the original.

[Original program](direct-minorant.py), SHA-256 86a7fcbfcd5dff7a63f95d72131ad06c2dd4209c70ece50366e041aec67f5e35, and [independent calculation](audit-minorant-sieve-counts.py), SHA-256 bf88a2c772bb2a02d712304c2d897f709f505063707768fc8cf2980cc77c61b8, both ran with Python 3, exit code zero. The independent calculation enumerates by total factor count, uses the factored polynomial, and checks the logarithms with the positive series. Upper bounds are shown in $10^{-12}$ units, rounding the total only after exact addition.

| method | $k=0$ | $k=1$ | $k=2$ | total upper | lower $1-$total |
|---|---:|---:|---:|---:|---:|
| original | 5569329286 | 110769568117 | 66364364339 | 182703261740 | 817296738260 |
| refined, 1000 | 2037352637 | 86682150651 | 66364320912 | 155083824199 | 844916175801 |
| refined, 5000 | 1845073183 | 84723571568 | 65231072969 | 151799717720 | 848200282280 |
| refined, 10000 | 1820851483 | 84475013890 | 65089821544 | 151385686916 | 848614313084 |


## 4. Refined positive convolution, same polynomial

Let $M_0$ be the grid denominator in the table and $K=10^{12}$. On bin $[a/M_0,(a+1)/M_0]$ the full harmonic integral is at most $1/a$, so assign the integer upper weight $\lceil K/a\rceil$. Convolving the two positive arrays for $S,M$ gives, at index $r$, the sum of product weights over all ordered labelings with sum of left endpoints $r/M_0$. Divide by $K^n$ for $n$ retained coordinates. The count in each band is fixed, so the factorial normalization remains unchanged.

For $k=0$, after canceling each possible coordinate and eliminating it as in §3, the other $n=i+j-1$ coordinates have sum between $r/M_0$ and $(r+n)/M_0$. If the omitted coordinate lies in $[a/M_0,b/M_0]$, necessarily $r\le M_0-a$ and $r+n\ge M_0-b$. Including the complete mass of every such bin tuple gives an upper bound. For $k=1$ the remaining $G$ exponent lies above $u=\max(.424,1-(r+i+j)/M_0)$ and at most $1-r/M_0$. Skip $r>.576M_0$. Otherwise use $\lceil K/u\rceil/K$ for the reciprocal, and $h\le1_{u\le1/2}$ in the limiting integral. All weights multiply nonnegative losses. For $k=2$ use the preceding one-dimensional integral on the new mesh with five retained odd log terms and the geometric upper tail. This proves each refined row directly without estimating a quadrature error by differences of successive grids.

## 5. Supplementary two-term improvement

Consider the new polynomial
\[
 B_+(v)=B(v)+\tfrac16\#\{S,M\text{ prime pairs of product }<x^{.397}\}
 -\#\{4\text{ distinct }S\text{ primes of product }\le1.5x^{.452}\},
\]
where each selected prime divides $v$ and the four-set is unordered. These additional terms use bounded coefficients, bounded harmonic mass and the same presieve range. The nonunit correction in §1 now counts at most four possible primes. Both selections are unchanged under good-factor deletion.

For $i=1,2$ the total extra positive charge is at most $ij/6$, absorbed by $(1-i/3)j$. For $i=3,j=1$ a surviving product has one $G$ factor and it is below the square-root cutoff, since the other factors have exponent at least $.568$. Thus $h=1$ pays at most $1/2$. For $i=3,j=2$ every $S,M$ pair must have product at least $x^{.397}$ since the other two $S$ and one $M$ contribute at most $.603$. There is no larger $j$ at $i=3$. For $i=4,j=2$ the four $S$ primes have product at most $1.5x^{1-2(.274)}$, hence the subtraction applies and $-1/3+8/6-1=0$. For $i=4,j\le1$ and $i\ge5$ (then $j\le1$), the bound $-\binom{i-1}3+(i/2-1)j\le0$ suffices. Rows with $i=0$ or no mixed pair cannot worsen. This proves $B_+\le0$ on the same composites and $B_+=1$ on primes.

For a lower bound on the gain from the positive term retain just patterns $(1,1,1)$ and $(2,1,1)$. Distinguish the selected $S,M$ coordinates $a,b$ with $a+b<.397$. Their triangle has area $.025^2/2$, $a\le.123$, $b\le.299$. The residual $G$ coordinate for the first pattern is between $.603$ and $.628$. For the second, every additional $S$ coordinate is admissible since the remaining $G$ lies between $.452$ and $.530$. The two choices of marked $S$ cancel the $2!$ in the density. The harmonic mass of the extra $S$ exceeds $.43$ by the first two positive odd terms at $z=53/249$. Thus the normalized gain is at least
\[
 \frac{.025^2}{12(.123)(.299)}
       \left(\frac1{.628}+\frac{.43}{.530}\right)
 =\frac{4166875}{1224085668}>.00340407 .
\]
For the cost, mark four $S$ primes with limiting sum at most $.452$. Their projected measure before the residual density is at most $.06^4/[(4!)^2(.098)^4]$, using the four-dimensional simplex volume and the factorial for marking an unordered subset. The residual sum $s$ lies in $[.548,.608]$. For a residual configuration of $r\ge1$ primes from $S\cup M\cup G$, multiply by $s$ and cancel one reciprocal factor. Its ordered integral divided by $r!$ is at most $H_0^{r-1}/[s(r-1)!]$, where $H_0$ is the harmonic mass of the allowed bands cut off at $.608$. Summing over $r$ bounds the residual density by $e^{H_0}/.548$. Therefore the normalized cost is at most
\[
 \frac{.06^4}{(4!)^2(.098)^4}
 \frac{(151/98)(301/274)(608/424)}{.548}
 =\frac{86742421875}{80284066076998}<.00108045 .
\]
The cutoffs have only fixed faces in the limit, and the factor $1.5$ shifts one of them by $O(1/L)$. The table and these two estimates yield
\[
 \liminf\frac{\sum_{v\in J,\ v\ {\rm prime}} A(v)}{\Pi T}
 \ge .848614313084+.00340407-.00108045>.8509.
\]
This last deduction uses the modified polynomial solely for the proof of the same incidence test. It does not use a signed estimate at a fixed Goldbach miss.
