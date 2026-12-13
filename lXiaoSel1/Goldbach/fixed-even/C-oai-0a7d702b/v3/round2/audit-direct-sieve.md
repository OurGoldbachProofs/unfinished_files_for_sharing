# Direct progression test, independent sieve and counting audit

12 December 2026. Reviewer nt_scout, second assignment of audit 57. I checked §§3–4 of [the frozen original](direct-box-audit57-original.md), SHA-256 5b29e04bab91395bd9650ddde8d32ae7d3b8b42b01d0386b9762ce911c8d5e25. This is the original hash requested by the audit manifest. The [working draft](direct-box.md) carries a subsequent withdrawal of equation (2) and its separation claim. All four other manifest hashes matched at their recorded locations.

**Verdict.** Taking the product estimate (3) from the separately assigned §2 as an input, §§3–4 imply (1) with $1.449$. I give explicit elementary presieve weights and an independent rational enumeration. Reducing the rounding losses on three logarithms alone gives the conditional bound $1.43538$ by the same argument. This calculation does not validate the withdrawn (2) or imply a Goldbach representation.

## 1. Bounds before sifting

Use $J=[x,3x/2)$, $\Pi=x/(2L)$, $L=\log x$, $N=2x$ and the original modulus family $\mathcal H$ and harmonic mass $T$. Distinct factor bands fix the labeling of a modulus. Excluding primes dividing $N$ removes $O(L x^{-.149})$ harmonic weight or less from any of the three bands. Mertens gives
\[
 T\longrightarrow \log(.14901/.149)\log(.15001/.150)
                      \log(.20121/.20120)>0 .
\]
The limit is small but fixed. For each integer $v\in J$, $0<N-v\le x$ has at most six distinct prime factors at least $x^{.149}$. Consequently $0\le A(v)\le\binom63$, including all boundary cases of $J$.

Write $i,j$ for the numbers of distinct prime factors in $S=[.098,.151]$ and $M=[.274,.301]$, using logs to base $x$. Expanding
\[
 H(v)=1-i-j/2+\binom i2+ij/2=(i-1)(i-2+j)/2
     =\sum_{d\mid v} h_d
\]
gives $h_1=1$, singleton coefficients $-1,-1/2$, coefficient one for distinct $S,S$ pairs and $1/2$ for $S,M$ pairs. All other coefficients vanish. Thus $|h_d|\le1$, $d\le x^{.151+.301}=x^{.452}$ and $\sum_d |h_d|/d=O(1)$ by Mertens on the two bands. In particular $H$ is bounded absolutely on $J$ since at most ten factors with exponent at least $.098$ occur eventually. We do not assume positivity before deletion.

## 2. Explicit fundamental-lemma weights

Here is a construction giving the needed uniformity in the small parameter without any convention about the order of sieve weights. Fix sufficiently small $\eta>0$ for (3), with $\eta<.001$, and let $z=x^\eta$, $m=\lfloor .02/(8\eta)\rfloor$. Split primes below $z$ among the nonempty blocks
\[
 \mathcal B_j=[z^{2^{-(j+1)}},z^{2^{-j}}),\qquad j=0,1,\dots .
\]
Include the lower endpoint of each block and omit the upper, so the presieve removes precisely primes strictly below $z$. There are only finitely many blocks containing primes. Write $r_j(v)$ for the number of distinct divisors of $v$ that are primes in the block and $I_j=1_{r_j=0}$. Put
\[
 U_j=\sum_{a=0}^{2(m+j)}(-1)^a\binom{r_j}{a},\qquad
 D_j=\binom{r_j}{2(m+j)+1}.
\]
The alternating binomial identities give $0\le I_j\le U_j$ and $0\le U_j-I_j\le D_j$. Hence by telescoping
\[
 L_*=\prod_j U_j-\sum_j D_j\prod_{h\ne j}U_h
 \ \le\ \prod_j I_j\ \le\ \prod_j U_j=U_* .
\]
Both endpoints are sums of squarefree divisor indicators $1_{e\mid v}$ with coefficients in $\{-1,0,1\}$. Indeed the prime set of $e$ determines its block counts uniquely. The product term requires all counts within the even cutoffs, whereas a subtraction term requires exactly one block at its next odd count and all others within cutoff. Distinct terms never reuse the same $e$. Every such divisor satisfies
\[
 \log_x e\le\eta\sum_{j\ge0}(2(m+j)+1)2^{-j}
          =\eta(4m+6)\le .01+6\eta<.02.
\]

For the main terms evaluate these polynomials under independent Bernoulli divisibility with probability $1/p$ for each sieving prime. A squarefree monomial of product $e$ then has expectation $1/e$. The reciprocal prime sum of any block is at most an absolute $C$ by Mertens, since each upper endpoint is the square of its lower endpoint. Small endpoints are covered by increasing $C$. Thus
\[
 V_j=\mathbb E I_j=\prod_{p\in\mathcal B_j}(1-1/p)\ge e^{-2C},
 \qquad
 \mathbb E D_j\le C^{2(m+j)+1}/(2(m+j)+1)! .
\]
With $R=\sum_j\mathbb E D_j/V_j$, the factorial tail gives $R=o(\eta)$ uniformly in $x$ as $\eta\downarrow0$. Independence across blocks yields
\[
 0\le\mathbb E U_*-\mathbb E L_*
   \le \left(\prod_j V_j\right)e^R R.
\]
Both main terms therefore bracket $V(z)=\prod_{p<z}(1-1/p)$ with relative error $\rho(\eta)=o(\eta)$. This is sufficient after normalization even though $LV(z)\asymp1/\eta$ at each fixed $\eta$.

## 3. CRT remainders and the two limits

For each $d$ with $h_d\ne0$, $(d,e)=1$ and $(e,q)=1$ for the preceding weights and every $q\in\mathcal H$. If $(d,q)>1$ then $de\mid v$ and $v\equiv N\bmod q$ are impossible since $(q,N)=1$. Otherwise CRT yields $|J|/(qde)+O(1)$. With $T_d=\sum_{q\in\mathcal H,\ (q,d)=1}1/q$ this proves the two density formulas
\[
 \sum_{v\in J,\ de\mid v}A(v)=\frac{|J|T_d}{de}+O(\#\mathcal H),\qquad
 \sum_{v\in J,\ de\mid v}T=\frac{|J|T}{de}+O(T).
\]
Each $d$ has at most two prime factors. Fixing a shared prime in a modulus and summing the two other reciprocal factors gives $0\le T-T_d\ll x^{-.149}$ uniformly. Since $\#\mathcal H\le x^{.50023}$, the complete absolute endpoint error is
\[
 O(x^{.452+.02+.50023})=O(x^{.97223}).
\]
This uses the unit-bounded divisor coefficients of both presieve brackets. Apply the brackets separately to the two nonnegative sequences on each $d$, **before** multiplying by the signed $h_d$. By summing absolute errors, the absolute value of the numerator in (4) is bounded by
\[
 O\bigl(xV(z)(T\rho(\eta)+x^{-.149})+x^{.97223}\bigr).
\]
Endpoint conventions for $J$ are absorbed by the CRT error. At fixed $\eta$, divide by $\Pi T$ and take the limsup in even $N$. The bound becomes $O(\rho(\eta)/\eta)$, which tends to zero. This settles the order of the two limits in (4).


## 4. Good-prime deletion and positivity

Assign the endpoints $.098,.151,.274,.301,.424$ to the bad bands, including $G=[.424,\infty)$. Split the adjacent good intervals at $.233$ and $.375$ disjointly, assigning each shared interior point to one side only. Include $\eta$ itself in the first good range. For $p\ge x^\eta$ the count of $v\in J$ divisible by some $p^2$ is
\[
 \le (3x/2)\sum_{m\ge x^\eta}m^{-2}=O(x^{1-\eta}).
\]
At fixed $\eta$ this remains negligible with bounded $H,A,T$ and even with the $O_\eta(1)$ choices of a good divisor. On squarefree $v$ write $r(v)$ for the count of good prime divisors over all the good bands together. If $p$ is one of these and $v=pb$, then $H(b)=H(v)$ and $1+r(b)=r(v)$. The coefficient
\[
 1_{P^-(b)\ge x^\eta}\,H(b)/(1+r(b))
\]
is independent of the chosen prime and bounded on the relevant $b$ range. It may be set to zero outside $1\le b\le3x/2$ and divided by an absolute constant to apply (3). The sum over all admissible ways of picking $p$ is exactly the rough indicator times $H(v)$ on squarefree $v$ with $r(v)>0$. Restoring the squareful terms within (3) costs the same negligible error at fixed $\eta$. This use requires a bound for each whole prime interval with arbitrary bounded cofactor sequence, precisely the stated input.

After deletion the surviving sum is independent of $\eta$ for every sufficiently small $\eta$, since its factors all lie in $S,M,G$. The small squareful discrepancy vanishes at each fixed $\eta$. Thus the two-limit estimate implies a genuine $o(\Pi T)$ estimate for the surviving sum of $H(A-T)$. The possible squareful products can also be discarded from the survivor counts at cost $O(x^{1-.098})$.

For $i\ge1$ the factorization of $H$ gives nonnegativity. When $i=0$, three $M$ factors alone have total exponent at most $.903$ and adding even one further allowed factor gives at least $4(.274)>1+o(1)$. Thus $j\le2$ and $H=1-j/2\ge0$. A prime in $J$ always has $H=1$ and survives. Since $A\ge0$,
\[
 \sum_{p\in J,\ p\ {\rm prime}}A(p)
 \le T\left(\#\{p\in J:p\ {\rm prime}\}+
         \sum_{\substack{v\ {\rm surviving}\\v\ {\rm composite}}} H(v)\right)+o(\Pi T).
\]
PNT gives the first count as $(1+o(1))\Pi$.

## 5. Composite count and rational check

At a fixed factor count use exponents $\log p/L$ on $J$. For a product $h$ of all but the last prime, that prime lies in $[x/h,3x/(2h))$. PNT on the admissible scale gives $(1+o(1))\Pi/[h(1-\log_x h)]$ for the full interval. The remaining primes sum harmonically by Mertens, giving the simplex density $1/\prod t_a$ on total exponent one. The discrepancy of size $O(1/L)$ between exact exponent sums and the limiting plane is harmless on each fixed band by a sandwich with fixed boundary strips, then shrinking those strips. All denominators on support are bounded away from zero. Divide by $i!j!k!$ for the distinct prime orders within $S,M,G$. There are at most ten factors in total and $k\le2$.

Use upper bounds $s_0,m_0$ for the harmonic log masses of $S,M$. If $k=2$, two $G$ factors leave at most $.152+o(1)$ in exponent, allowing only one further $S$ and no $M$. Such a single $S$ gives zero weight. The remaining two-factor contribution is
\[
 \frac12\int_{.424}^{.576}\frac{dt}{t(1-t)}
       =\log(.576/.424).
\]
If $k=1$, eliminating the $G$ factor leaves its reciprocal bounded above by $1/\max(.424,1-.151i-.301j)$. The rest of the mass is at most $s_0^i m_0^j/(i!j!)$. For $k=0$, multiply by the sum of all coordinates, which equals one. In each term one denominator cancels and its coordinate is eliminated. The resulting upper bound is
\[
 1_{i>0}\frac{s_0^{i-1}m_0^j}{(i-1)!j!}
  +1_{j>0}\frac{s_0^i m_0^{j-1}}{i!(j-1)!}
\]
with zero-index terms omitted as indicated. This derivation avoids using a reciprocal of an upper log bound in the wrong direction.

The [original script](direct-box-certificate.py), SHA-256 af0783899735e7ec7dd90089d8ad68d32aab19d021d87f44c324a4b7f7c0f78f, exited zero. Its explicit assert on the composite mass is the weaker $.449$ bound. The [independent rational enumeration](audit-direct-sieve-counts.py), SHA-256 b9bf6db8766a6128e1313fd1860e7aef14bac8a055f7d57b269e081ee730bc12, also exited zero. It enumerates by total factor count and separately checks the stronger $.44851$ comparison. The contributing $(i,j)$ types are

| $k$ | nonzero types admitted by endpoint bounds |
|---|---|
| 0 | $(3,2),(5,1),(4,2),(7,0),(6,1),(8,0),(7,1),(9,0),(10,0)$ |
| 1 | $(0,1),(3,0),(2,1),(4,0),(3,1),(5,0)$ |
| 2 | $(0,0)$ |

For the original log bounds $.44,.10,.31$ the exact sum is
\[
 \frac{3640490554189445445164}{8116891651153564453125}
     \le .448507964705<.44851.
\]
This proves (1) with the stated $1.449$ under (3).

**Optional rounding improvement.** For a ratio $a/b>1$, put $z=(a-b)/(a+b)$. The first ten odd terms of $2\operatorname{atanh}(z)$ and the upper tail $2z^{21}/(21(1-z^2))$ show that the three log bounds can instead be $.432312359,.093982159,.306374206$. The independent computation gives the following upper bounds rounded upwards in units of $10^{-12}$.

| $k$ | original logs | tighter logs |
|---|---:|---:|
| 0 | 9915773135 | 8748483383 |
| 1 | 128592191571 | 120248746454 |
| 2 | 310000000000 | 306374206000 |
| exact total rounded once | 448507964705 | 435371435837 |

Thus even $1.43538$ follows with no change to the bands or to (3). This optional sharpening is the reviewer's calculation. The error in the distinct model comparison identified in the working draft concerns normalization by $L\Pi T/S(N)$. No part of this audit removes that factor or restores the claimed separation.
