# A signed pivot under arbitrary erasure gates

**Internal conditional reduction**, retaining [section7 §1](section7.md),
[max-kernel](max-kernel.md), [prefix-band](prefix-band.md) and
[tail-envelope](tail-envelope.md) as inputs. The new calculation changes
no tuple, arithmetic profile, test for the primes, or activation condition.
It improves two comparison terms and leaves a true three-prime sum.

## 1. A quadratic envelope prior to signed expansion

Fix the retained cell tuple with index sum $l$ on the old long strip.
The sum at issue in [max-kernel §6](max-kernel.md) is an insertion
*after first-order harmonic contraction*, not the physical value of
a convolution at an integer. For this paragraph fix also the retained
arithmetic labels. Write $D_G$ for the denominator of $G$, $g=G/D_G$ and
\[
 a_*=\prod_{v\ne i} g_{0,j_v},\qquad
 x=\prod_{v\ne i}g_{1,j_v}/a_*.
\]
At $0\le j<n-l$ put
\[
 f_j=F_{0,l+j}G_{0,j},\qquad b_j=-F_{1,l+j}G_{1,j},\quad
 a_j=f_j-6b_j .
\]
Every $a_j,b_j$ is strictly positive on the larger strip
$(l+36)h>.2499$ (checked for every such $l,j$). This covers the
required high strips: the smallest $b_e-T$ is $.499995-.24999$.
Since the *same* indicator acts on both signed profiles, the inserted
sum is, with the fixed cells,
\[
 \frac{h}{D_G} a_* \sum_j\chi_j\{a_j-(x-6)b_j\}+o_w(1)+O(1/w)
                                                         \tag{1}
\]
in the mass comparison of that section, where $0\le\chi_j\le1$.
Indeed take the proportion of the (ungated) inserted harmonic mass
surviving in each cell, zero for an empty cell, and use the old uniform
cell mass approximation. Equivalently one can first adjoin all inserted
labels independently, charging collisions as in pair37 §3. The gate
may depend arbitrarily on the inserted arithmetic labels. There is
no independence hypothesis on the surviving proportions. The two
erased singles are independent for the leading contraction; no mask
depends on an erased coordinate except through the gate just treated.

Sort pairs $(a_j,b_j)$ by increasing $a_j/b_j$. Denote full sums by
$H,K$ respectively, and proper nonempty prefix sums by $u,v$.
Let $c$ be the ceiling of
\[
 \max_{u,v}\frac{(Hv-Ku)^2}{H^2-\max(u,H-u)^2}
\]
(or zero when no such prefix exists). Then, for every real $x$ and
every choice of the proportions,
\[
 \left|\sum_j\chi_j\{a_j-(x-6)b_j\}\right|^2
   \le (H-(x-6)K)^2+c(x-6)^2 .                           \tag{2}
\]
To see this, for fixed $x$ the largest absolute sum is attained by
keeping either all positive or all negative terms. These are a suffix
or a prefix, taking any zero ties consistently. Empty and full sums
are covered. With $z=x-6$, nonnegativity of
$(H-zK)^2+cz^2-(u-zv)^2$ follows by completing the square or checking
$c(H^2-u^2)\ge (Hv-Ku)^2$. The complementary suffix negates the
determinant and uses $H-u$ instead. This proves (2) also at $z=0$.

In the un-tilted X array of max-kernel replace its old long multiplier
$d_{ab,l}$ by the symmetric array
\[
  \begin{pmatrix}
     A^2+36c & -AK-6c\\
     -AK-6c & K^2+c
  \end{pmatrix},\qquad A=H+6K.                            \tag{3}
\]
These are exactly the coefficients in (2) after multiplying by
$a_*^2$ and restoring the two retained products. This is a positive
semidefinite comparison before the signed expansion, including the
negative off-diagonal. The power $Z_{ab}^{36}$, factor 37, cell
length $h$, the off-diagonal factor 2 and denominator $\mathcal A$
are the ones in pair37 §1, with the section7 vector. Apply the same
$150n$-unit outward corrections in max-kernel §7. No claim is made
that separate entrywise absolute values retain the gain. We keep the
older Cauchy multipliers for all tilted and giant accounts.

## 2. Sum the short profile before taking a maximum

In the two upper five-prime batches A and B only, use the respective
positive nondecreasing $\lambda$ arrays LA and LB of
pivot_price.py in every alarm. Keep $P_*$ and the
giant and tier constructions unchanged. In the radial alarm take a
common nondecreasing $r_l$ as in max-kernel §5, and take the two costs
in its (5) to be
\[
 \sum_l r_l X_l,\qquad
 \sum_i\Delta Q_i\max_{t\le i}
                 \left(\frac1{\lambda_t}\sum_l\frac{Y_{b_t-l}}{r_l}\right).
                                                               \tag{4}
\]
Indeed the short physical bin has **one** scalar mass multiplying
the entire short harmonic norm. Apply summation by parts to that
scalar mass after integrating the envelope, by max-kernel §3.
All terms with $l<\min b_i-m+1$ are inactive and may have $r_l=0$;
their reciprocals are never taken. On the remaining indices the
script constructs positive nondecreasing trial values by pooling
adjacent violations using the actual integer table
$A_l=X_l,\ B_l=\sum_i\Delta Q_i\lceil Y_{b_i-l}/\lambda_i\rceil$
in script units, and chooses
$r_l=(1+\lfloor10^{25}\sqrt{B/A}\rfloor)/10^{25}$ on each merged
block. This is only the choice of test vector; (4), **not**
the objective used to choose the vector, is then bounded
directly with outward-rounded divisions. The last square root
has the former upward guard. In the script the helper
"upper" calls the old price with radial costs zeroed in memory
only to extract giant plus tier prices; the omitted radial account
is supplied by (4). No optimality assertion is needed.

## 3. Reproduction and exact scope

Run the earlier inputs of max-kernel, then run in this directory:

~~~powershell
py -3 -B -u pivot_long.py
py -3 -B -u pivot_price.py
~~~

The former computes and checks pivot_long.json with SHA256
4fa1f99e66dc73c61cf90f9acefeea32c31880c2740f9251493663a6c1bae920.
The new 4235 active entries sum to at most .031411465817
(previous upper table .067439689507). They are no larger than the
old ones entry by entry. The latter driver prints, in $10^{-12}$ units,

|batch|radius|all alarms|
|---|---:|---:|
|7 above .100|5983610|6471552|
|A|379000544|431628607|
|B|81592071|98426392|

The twelve low rows have zero radial alarm as before. Rounding
**after** addition gives 573066252 units for five plus seven. With
the other two credits and tail input cited above,
\[
 \frac{.0019374-.000016559002338+.00021661511698}{2}
 -.000573066252-.000000146392>.000495515413 .
\]
Thus a sufficient **open** condition is
\[
 \boxed{\liminf_{w\to\infty}\limsup_{X\to\infty}
                     \sum_e \mathcal D_{3,e}>-.000495515413.}
\]
Using [triple-tube](triple-tube.md) instead, one may take **one** row
of the following table. The second column is the absolute charge of
the same staircase as there, by (3) in just the radial alarm. The
third is the remaining allowance, requiring the signed sum outside
that staircase to exceed its negative in the displayed limit.

| $a$ | charge | allowance outside |
|---:|---:|---:|
|.4005|.000046298034|.000449217379|
|.4010|.000132442188|.000363073225|
|.4015|.000246098318|.000249417095|
|.4020|.000383256085|.000112259328|

The savings do not provide the needed control on that complementary
arithmetic sum and do not establish a new prime gap.
