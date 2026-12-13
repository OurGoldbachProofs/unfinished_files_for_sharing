# A signed sufficient condition for genuine primes using the asymmetric layer

12 December 2026. Batch 39, second assignment. The [earlier signed tests](paired-boxes.md), [the four-row estimate](asym-four.md), [the cofactor weights](variable-rosser.md) and [the arithmetic calculation in the separation §§2–3](asym-separation.md) enter the proof. They use [Karalis–Cleveland §§7–8](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) as a preprint input and the classical sieve and spectral results referenced there. No GRH assumption is used. No prime-free model assumption or numerical bound on the capacity of a model class is used here.

## 1. The new boundary

Let $N=2x$ be sufficiently large and even, $L=\log x$, $\Pi=x/(2L)$, $I=(x/2,x]$, and $w_n=a_n-b_n$ with the genuine reflected primes and singular normalization of [the comparison](asym-separation.md). Fix one of $\nu=.14970,.14964$, then fix sufficiently small $\varepsilon>0$. Use
\[
 z=x^{\nu-2\varepsilon},\qquad D=x^{1/2-\varepsilon},\qquad Y=x^{1/2-2\varepsilon},\qquad
 H(n)=\sum_{d\mid n,\ d\le D}\mu(d)1_{d_+\le Y}(1+1_{\Omega(d_+)=3}),
\]
where $d_+$ is the part of $d$ supported on primes at least $z$. Keep the same Rosser polynomial $\Lambda$ at level $E=.027$ and second radius $R_0=.065$ as in the cofactor lemma. The marked family $\mathcal Q_\nu$ in §4 is independent of the observed prime values. Its elements are coprime to $N$ and squarefree products of three primes, all at least $x^\nu$. Define
\[
 G(n)=\tfrac32\sum_{\substack{q\in\mathcal Q_\nu\\ q\mid n}}\Lambda(n/q),\qquad
 \mathcal M_{\rm new}=\sum_{\substack{n\in I\\ P^-(n)<z}}w_n(H(n)-G(n)).
\]
Then
\[
 \frac{\sum_{p\in I,\ p\ {\rm prime}}a_p+\mathcal M_{\rm new}}{\Pi}
             \ge C_\nu-O(\varepsilon)-o_\varepsilon(1).
\]

| $\nu$ | Old doubled functional, before new marks | Additional certified gain | Usable $C_\nu$ | An upper bound on $\mathcal M_{\rm new}/\Pi$ at every sufficiently large miss that would suffice |
|---|---:|---:|---:|---:|
| .14970 | .000171448024899 | .000518328977449 | .00068977 | .000680 |
| .14964 | −.000446334270411 | .000529300180212 | .00008296 | .000080 |

The upper bounds in the last column are **unproved**. The extra term has changed the boundary, so an increased allowance alone does not establish that the estimate is easier. For example, deficits on the small-factor part of the new marks work against the desired upper bound. The result applies to actual primes, with no restrictions of the artificial $3.30$ class.

## 2. Keeping the signs

Write $\mathcal B$ for a small fixed cell of triples with logarithmic exponents $a\le b\le c$ to base $x$ and $s=a+b+c$. These coordinates are unrelated to the sequence subscripts. Within the asymmetric region the prime estimate of [the separation §2](asym-separation.md) applies to any further fixed linear cuts, with upper endpoint $\alpha$ for $a$ (see [the grid audit](audit-asym-four.md)). It gives
\[
  \sum_{q\in\mathcal B}\sum_{qm\in I}\Lambda(m)w_{qm}
      \le\Pi\left(c_{\mathcal B}\int_{\mathcal B}\frac{da\,db\,ds}{abc}+o(1)\right),
 \quad c_{\mathcal B}=\frac2E(B_{13}(\alpha)+B_3(\alpha)).
\]
There is no factor six here. The cell is fixed before counting and the measure already orders the three labels. The loss on removing labels dividing $N$ is negligible since each is above $x^\nu$. On the arithmetic side the unit condition was kept throughout. The hypothesis on the level in the cofactor lemma is used with the same $E$ in every cell.

By the [old signed argument](audit-paired-boxes-paper.md) the total of $wH$ is $o_\varepsilon(\Pi)$, and the model mass on prime indices is $(1+o(1))\Pi$. On such indices $G=0$. Consequently the left numerator of §1 equals
\[
 \Pi-\sum_{n\in I} w_nG(n)
      -\sum_{\substack{n\in I\ {\rm composite}\\P^-(n)\ge z}}w_n(H(n)-G(n))
      +o_\varepsilon(\Pi).
\]
The **first** sum costs at most $3/2$ times the cell prices. On the **second** support every incident cofactor has $\Lambda(n/q)=1$. Count its incidences with multiplicity. Use $-w_n h\ge b_n h-a_n h_+$ on that support. Decreasing $h$ from $H$ to $H-G$ loses exactly the model mass times $G$ in this formula. It also decreases the charged upper envelope on the genuine side wherever $H$ was positive. The following calculation takes only the demonstrably available part of that saving.

As in the earlier argument, omitting repeated large factors costs $o(\Pi)$ and moving fixed boundary hyperplanes by $O(\varepsilon+1/L)$ costs $O(\varepsilon)\Pi+o_\varepsilon(\Pi)$ by the uniform fixed-polytope bounds. These estimates are only used on the rough part. There $G$ has bounded multiplicity and no rapidly varying coefficients. In the limiting integrals one may use prime logarithms divided by $\log n$ and total 1. The finitely many fixed grid faces are null for those integrals. A tuple containing a label dividing $N$ costs $o(\Pi)$ on this part even by the trivial count of multiples and logarithmic weights.

## 3. Prices per marked triple on the rough part

Use $r=1-s$, so $.48\le r<.5$. There are one, two or three residual factors, corresponding to tuples of four, five or six primes. No larger number is possible since $4\nu>.5$. Fixing the three marked primes leaves the ordered-label measure $da\,db\,ds/(abc)$ and an unordered measure on the remaining coordinates. Permutation counting gives no extra multiplicity besides the unordered factorial for the remainder, since each incidence is counted once. The total model cost per mark before the factor $3/2$ is bounded above by
\[
 J_{\rm all}=\frac{1+\log((r-\nu)/\nu)}{r}
                    +\frac{(r-3\nu)^2}{12\nu^2(r-2\nu)}.
\]
Indeed the singleton density is $1/r$. The pair density is the integral of $1/(y(r-y))$ over $\nu\le y\le r/2$. For three coordinates the projected area is $(r-3\nu)^2/2$ and their product is at least $\nu^2(r-2\nu)$. Divide by $3!$. These estimates cost the full decrement even on a row where the true positive-part cost was already zero.

For five primes let $R$ count the pairs above half. The old rough coefficient is $6-3R$. On $R=0$ the envelope used by the old proof is at least $3.34$ in units of the model density. Indeed the minimum of $2/\min(1-p,57/160+3p/5)$ is $512/153>3.34$, and the fallback is $3.443$. On $R=1$ the envelope used is $3.443$. This is a lower bound on **the price used in an upper bound**, not a lower bound on the actual prime mass. The older paired-box gain was an undercount of savings at $H_+=6$. One can first use the exact envelope on that region, bound the old gain by its certified lower bound, and then save at least $3.34$ per removed unit up to the allowed positive part.

For a marked triple write the two remaining coordinates as $y\le r-y$. If $y\ge\max(\nu,r-.5+b)$, only $c+(r-y)$ can be heavy. All internal pairs of the triple are below half, $y+c\le .25+.2155<.5$, and $b+(r-y)\le.5$. The remaining pair itself is light. This gives the potential saving density
\[
 J_{\rm good}=\int_{\max(\nu,r-.5+b)}^{r/2}\frac{dy}{y(r-y)}.
\]

A five-prime row with any mark has largest coordinate at least $.24$, so the largest is in no marked triple. Write its coordinates as $t_1\le\cdots\le t_5$. There are at most four marks. On $R=0$ their full coefficient $4(3/2)$ fits the positive part. On $R=1$ the pair $t_4+t_5$ is heavy, hence $123$ cannot be marked. There are at most three marks, only two of which can be charged. In the event all of $124,134,234$ are marked remove the charge at $124$. In that mark $a=t_1,b=t_2,c=t_4$, $y=t_3$. Since $234$ is marked, $b\le .154$ and $y\le .520-b-c=.520-s+a$. Also $y\le.5-a-b$ by the heavy pair. Thus it suffices to subtract
\[
 J_{\rm tr}=1_{b\le.154}\int_b^{\min(.5-a-b,\ .520-s+a)}
                    \frac{dy}{y(r-y)},
\]
interpreting reversed limits as zero. Subtracting even when one of the three marks is absent only weakens the bound. This deduction works for any subset of the permitted boxes. No presumption of independent incidences enters.

The certified lower gain density is therefore
\[
 \tfrac32\{3.34(J_{\rm good}-J_{\rm tr})-J_{\rm all}-c_{\mathcal B}\}.
\]

## 4. Reproducible cell rule

[bridge-price.py](bridge-price.py) defines $\mathcal Q_\nu$ by its accepted cells. All grid coordinates are in units $10^{-5}$. Use half-open intervals, with any consistent choices at the finitely many cell boundaries. A point belongs to the selected family only when inside a cell for which the integer variable net is positive. The cut $b=.154$ on a face has zero mass. Denote the lower and upper integers for a coordinate by the lower and upper case letters in the program. Use the upper endpoint $A/10^5$ as $\alpha$ for the entire cell, even if subdivided for the arithmetic estimate.

The code loops over the three independent axes $a,b,s$ with steps $10$ and takes only boxes on which the full sorting and layer conditions hold. The first total starts at $.50001$, which is strictly above $.500001$. The last $a$ ends at $.154$. In logarithmic units $t\le r\le T$ on a box. The model price uses the numerator at $T$ and denominator at $t$. For $J_{\rm good}$ use the upper bound $\max(\nu,T-.5+B)$ for the endpoint, the lower bound $t$ inside the log ratio, and divide by $T$. For $J_{\rm tr}$ lower the left endpoint and raise the right one, then integrate at $t$ as the integrand decreases with $r$. The harmonic mass of a retained box is at least its volume divided by the product of the three upper prime coordinates. No unselected boxes are counted.

All prices use integer bounds at scale $10^9$. For a positive log ratio use $z=(a-b)/(a+b)\in[0,1/2]$ in the routine lg. After degrees 1 through 15, the remaining tail is at most $8z^{17}/51$ by the geometric series. Rounding is outward at each step. The last summation rounds positive contributions down to units of $10^{-18}$.

| floor | selected boxes | gain times $10^{18}$ rounded down per cell |
|---:|---:|---:|
| .14970 | 2131173 | 518328977449777 |
| .14964 | 2178725 | 529300180212054 |

For the old functional use index 1 returned by baseline in [paired-baseline.py](paired-baseline.py) plus the last entry of boxes at step 75 in [paired-boxes.py](paired-boxes.py). The two pairs of lower numerators at scale $10^{15}$ are $(-1067948554952,1239396579851)$ and $(-1673072853214,1226738582803)$. The same floor hypotheses of [the numerical review](audit-paired-boxes-numeric.md) hold because the lower endpoint exceeds $.148$ and $1/7$ and we use the doubled rule without the optional local multiplier. This gives §1.

## 5. What is open

This changes the witness forced on a miss. It does not prove the small-factor estimate. On these indices the second term of $H-G$ still contains the actual signed prime discrepancy at fixed $N$. A lower bound on that part of the marked discrepancy would also be useful. Neither a lower bound from a dense allocation nor a count for almost all even integers suffices.
