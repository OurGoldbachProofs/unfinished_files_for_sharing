# One fixed-even test separates the whole specified capped family

12 December 2026. Batches 37 and 39. Paper implication using [Karalis–Cleveland, Proposition 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) as a preprint input and [Assing–Blomer–Li, Theorem 2.3](https://arxiv.org/pdf/2005.13915v1#page=4). No GRH assumption. The proof only uses the prime-label version of the ABL transfer. This comparison concerns a restricted class of artificial sequences. It is not sufficient to rule out a genuine Goldbach exception.

## 1. One statistic with the same normalization

Let $N=2x$ run through the sufficiently large even integers, $L=\log x$, $\Pi=x/(2L)$ and $S=S(N)$ the binary singular series. On $I=(x/2,x]$ take
\[
 a_n=1_{\mathbb P}(N-n)\log(N-n)/S,\qquad
 b_n=C_y1_{(N-n,\prod_{p<y}p)=1}/S,
 \quad y=\exp(L^{1/10}),\quad C_y=\prod_{p<y}(1-1/p)^{-1}.
\]
Use the precise dense class $a^*$ of [the variable-cap construction](variable-cap-wall.md) and [the subsequent capacity theorem](audit-critical-cap.md). In particular the floor is $.14868$, the two complementary cutoffs are $x^{.499999}/2$ and $x^{.500001}$, the removals on primes and the prescribed triples are complete, the only increases on the indicated quintuples are nonnegative and capped at $2.30 b_n$, and the compensators and unit and row constraints are those of that construction. Allow all adaptive choices there. We do not impose the two originally proposed scalings.

Let $q$ run over squarefree products of three primes coprime to $N$ with ordered logarithms $a'\le b'\le c'$ to base $x$. For brevity write $(a',b',c')=(u,v,w)$ and $s=u+v+w$. The test is
\[
 \mathcal Q:\quad .14868<u\le .156,\quad .500001<s<.520,\quad
                   u+v<.3333,\quad w<.2155 .
\]
Use the polynomial $\Lambda$ of [the centered cofactor lemma](variable-rosser.md) at level $E=.027$, an upper Rosser weight with sifting cutoff $x^{.0135}$. Test
\[
    \mathcal D(f)=\frac6\Pi\sum_{q\in\mathcal Q}\sum_{qm\in I}
                                      \Lambda(m)(f_{qm}-b_{qm}).
\]
Then
\[
  \boxed{\quad\limsup\mathcal D(a)<.004222384,\qquad
          \liminf\mathcal D(a^*)>.0051415317.\quad}                    \tag{1}
\]
In particular the difference is eventually greater than $.000919$ in these units. The quantifier on the right concerns sequences of permitted allocations with the stated asymptotic constraints. No estimate against arbitrary data vanishing at the prime indices has been proved.

## 2. Prime bound on a cell

Partition the interval for $u$ into 732 cells with $m_0=14869,\ldots,15600$ and $\alpha=m_0/10^5$, $\alpha-10^{-5}<u\le\alpha$. Put
\[
 b=\alpha+10^{-5},\quad g=.5-\alpha/2-10^{-5},\quad
 s_0=(3g-1)/2,\quad r=3b-g,\quad \delta=1-2g-b .
\]
Here $b$ without subscript denotes an exponent, not the model. In the cell write $T=\sum 1/q$, $A_\lambda(p)=\sum_{q,e:qe\mid N-p}\lambda_e$, $M_\lambda=T Z$ with $Z=\sum_e\lambda_e/\varphi(e)$. Let $D_P=\sum_{p\in [x,3x/2)}(\log p)(A_\lambda(p)-M_\lambda)$ with $p$ prime. By (2) of the cofactor lemma and the ordinary PNT,
\[
   S\sum_{q\text{ in cell}}\sum_{qm\in I}\Lambda(m)(a_{qm}-b_{qm})
                 =D_P+O_A(xL^{-A}).
\]
This is why there is no loss of $F(2)-1$ at the prime main term. No hard cofactor cutoff is substituted on either side.

Apply [the asymmetric four-row identity (2)](asym-four.md). On the negatively signed row $13$ discard the actual nonnegative incidence, on the other three discard the nonpositive contribution from subtracting their centers. This gives
\[
  D_P\le6 M_\lambda W_{13}+6P_{32}+30P_{51}+90P_{70}+O_A(xL^{-A}),
\]
where $W$ is the ordinary log mass and $P$ includes $A_\lambda$.

In row $13$ the small exponent $t$ is at least $s_0$ in the limiting simplex, and the three middle coordinates are each at least $g-t$. At fixed $t$ the projection triangle has area at most $(1-3g+2t)^2/2$. The product of the four coordinates is bounded below by $t(g-t)^2(1+t-2g)$ since the three excesses are nonnegative. This expression is increasing on $[s_0,b]$: its logarithmic derivative is $1/t-2/(g-t)+1/(1+t-2g)$, bounded below by $1/.15601-2/(.42199-.15601)+1/(1+.15601-2(.42199))>0$. Thus
\[
  \frac{6W_{13}}{x/2}\le
    B_{13}(\alpha)+o(1),\qquad
  B_{13}(\alpha)=\frac{(1-3g+2b)^3}{12s_0(g-s_0)^3}.
\]
The factor six cancels the unordered middle-coordinate factorial. Ordinary prime integration applies on a fixed positive floor, with the last prime treated by PNT and each other coordinate by Mertens. Changing total exponent from $1+O(1/L)$ to 1 changes the limiting volume by $o(1)$.

For the three positive rows apply §6 of the asymmetric identity with the **joint** estimate (1) of the cofactor lemma, $R=.065$. Its arithmetic calculation through divisor exponent $.5981$ gives
\[
 \frac{6P_{32}+30P_{51}+90P_{70}}{S\Pi}
 \le \frac{2}{E}\, T\,\frac6R\sum_{d\ {\rm marked}}\frac1d+o(1).
\]
Here $d$ is a marked unordered triple of small primes with logarithms $t_i\le b$, $\sum t_i\ge g$, $\sum t_i+2(g-\min t_i)\le1+O(1/L)$. Put $z_i=b-t_i$. In the limiting region $z_i\ge0$, $\sum z_i\le r$ and $z_i\le z_j+z_k+\delta$ for each permutation. The three deleted corners are disjoint as $\delta>0$. Each has volume $(r-\delta)^3/24$ by the substitution $z_i=\delta+z_j+z_k+h$ and $h+2z_j+2z_k\le r-\delta$. Moreover $\prod t_i\ge b^2(b-r)$ by successively concentrating the deficits. Harmonic summation cancels the multiplicity six and yields
\[
 \frac6R\sum_d 1/d\le
 B_3(\alpha)+o(1),\qquad
 B_3(\alpha)=\frac{r^3/6-(r-\delta)^3/8}{R b^2(g-2b)}.
\]
The two remaining blocks of factors in this estimate give the minimum-coordinate constraint. Omitting that constraint would lose the three corner savings.

## 3. Summation and check

Since $Z\le(2/E+o(1))S/L$, the cell price in the statistic is at most
\[
              \frac{12}{E}\big(B_{13}(\alpha)+B_3(\alpha)\big)T+o(1).
\]
The constants can depend on the fixed cell. For $u_0=\alpha-10^{-5}$, drop the two extra cuts when bounding $T$. At fixed $s,u$, the length in $v$ is $(s-3u)/2$, and $uvw\ge u_0^2(s-2u_0)$ by concentration of the coordinates above $u_0$. The ratio $(s-3u_0)/(s-2u_0)$ is increasing. Hence
\[
 T\le 10^{-5}(.520-.500001)\frac{.520-3u_0}{2u_0^2(.520-2u_0)}+o(1).
\]
Ordering requires no further factorial. The end planes, ties and primes dividing $N$ contribute $o(1)$ in the harmonic integrals. The exact rational [price certificate](asym-price.py) sums these bounds. The ceiling of the result multiplied by $10^{12}$ is $4222383592$, proving the first strict inequality of (1).

## 4. Model comparison and remaining issue

On every changed incidence the cofactor polynomial equals one by §3 of the cofactor lemma. The second inequality of (1) is [the restricted capacity loss](asym-cap.md), §§1–4. To see the direction, delete every increment on a marked quintuple. The remaining contribution to the unit equation is at most $C_0\Pi+o(\Pi)$. A deleted increment could supply at most six times its weight, while the statistic charges it at least once with factor six. The required contribution is $B'\Pi+o(\Pi)$, so the statistic is bounded below by $B'-C_0+o(1)$. The restricted calculation gives $B'-C_0>.0051415317$. Open or closed endpoints only change a vanishing boundary contribution.

The specific assumptions on support, signs, caps and row compensation were used on this side. An actual missed even integer does not imply them. In particular the real sequence may have a deficit on four-factor multiples or on multiples with very small primes. A deduction for Goldbach needs to control those possibilities rather than assume them away.
