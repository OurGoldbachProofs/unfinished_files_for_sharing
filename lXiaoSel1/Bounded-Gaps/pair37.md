# Two signed radial profiles: the remaining five-layer test for 168

**Status: an internal paper reduction and exact arithmetic, not a proof of
the final inequality.** This changes the weights in [strip37.md](strip37.md);
it does not assume the earlier terminal estimate. The new feature is a
sum of two separable profiles with signed radial coefficients. The
ordinary sieve weight is the **square of the sum**, not a signed linear
combination of squares. Dropping a deletion gate inside the square of
an erased profile could reverse an inequality; §3 charges this effect.

Keep the tuple, wheel, $K,M,R=Y=.2885,T=.24999$, four tests, all seven
rows $(e,f,B)$, and the definition of $\mathcal S_{r,e}$ of strip37 §1.
Change $N$ to 16384, $h=R/N$, $n=N-36=16348$,
$m=\lfloor T/h\rfloor-35=14162$. Take $G_0,G_1$ indexed by
$0\le j<n$, with $D=10^9$ and
\[
 G_{a,j}=\left\lfloor D\left(b_a+
  \frac{1-b_a}{1+c_a(j+1/2)/N}\right)\right\rfloor,\qquad
 (c_0,b_0)=(175,.02),\quad(c_1,b_1)=(180,.05).
\]
Write $g_{a,j}=G_{a,j}/D$. The signed integer rows $F_{0,s},F_{1,s}$
are in [pair37.txt](pair37.txt), extended by zero outside $[0,n)$.
With $s=\sum_j j_j$ and $l=\sum_{j\ne i}j_j$ the sums of all and retained
cell indices, respectively, put
\[
 U=\sum_{a=0,1} F_{a,s}\prod_{v=1}^{37}g_{a,j_v},\quad
 C_{a,l}=\sum_{j=0}^{n-1}G_{a,j}F_{a,l+j},\qquad
 V_i=1_{l<m}\frac hD\sum_{a=0,1} C_{a,l}\prod_{v\ne i}g_{a,j_v}.
\]
Both functions vanish off their coordinate cells. Thus $V_i$ is exactly
$1_{l<m} E_iU$ under the uncut cell law $dt$. The gates are imposed
on the two sums as in strip37. Let $I=\int U^2$ and form
$H_{i,e}^+,J_{i,e}^+,\mathcal D_{r,e}$ as there with the **new** data.

The new sufficient condition for $H_1\le168$ is
\[
 \boxed{\displaystyle
  \liminf_{w\to\infty}\limsup_{X\to\infty}
  \sum_{r\in\{3,5,7,9,11\}}\sum_e\mathcal D_{r,e}>-.0005562 .}                \tag{1}
\]
This is still an unproved arithmetic inequality. The five values are
the number of prime factors in five infinite product families, not
individual primes or an exhaustive finite verification.

## 1. Signed arithmetic in the harmonic model

For $a,b\in\{0,1\}$ let
\[
 Z_{ab}=\sum_j G_{a,j}G_{b,j},\qquad
 P_{ab}(z)=Z_{ab}^{-1}\sum_jG_{a,j}G_{b,j}z^j .
\]
Define two quantities, the second indexed by a set of retained sums:
\[
 \begin{split}
 \mathcal A&=\sum_{a,b} Z_{ab}^{37}
            \sum_{s<n}[z^s]P_{ab}^{37} F_{a,s}F_{b,s},\\
 \mathcal B(S)&=\sum_{a,b}Z_{ab}^{36}
            \sum_{l\in S,\ l<n}[z^l]P_{ab}^{36} C_{a,l}C_{b,l}.
 \end{split}
\]
Direct integration over the cells yields
\[
 I=(h/D^2)^{37}\mathcal A,\qquad
 37\int V_1^2/I=37h\,\mathcal B([0,m))/\mathcal A
               >1.003105222457 .                                             \tag{2}
\]
For each row let $b_e=B-.000001$. The same ratio with
$S=\{l:(l+36)h>b_e-T\}$ is denoted $X_e$, and with
$S=\{l<m:(l+36)h>b_e-R\}$ denoted $Y_e$. They are the **uncut**
high-strip erasure and companion norms, summed over the 37 detections.

In pair37.py, the arrays $P_{ab}^{36},P_{ab}^{37}$ are
nonnegative. Compute both endpoints by monotone truncated product as
in strip37, at scale $10^{30}$. For every signed multiplier choose
the appropriate endpoint by its sign **before** summation; restore
$Z_{ab}^{36}$ or $Z_{ab}^{37}$ before adding the signed profiles.
For exact $C_{a,l}$ split $F_a$ into positive and negative parts and
subtract two nonnegative reversed convolutions. These operations
give a positive lower bound on $\mathcal A$, the lower bound (2)
and upper bounds for $X_e,Y_e$. No assumption about the signs of the
radial rows is made. In particular (2) is not a convex combination of
two old scores.

## 2. Why the prime minorant still works

The pointwise inequality $A_g^2\ge 2K A_g B_{g,i}-K^2B_{g,i}^2$
requires no sign assumption. Ordinary mass uses the same CRT argument;
the first-order term $\int U_g^2$ is at most $I+o_w(1)$ in the
normalized finite law because the physical label gate multiplies the
whole profile by zero or one. On every retained label passing the four
gates, every insertion of a coordinate preserves them. Hence the
finite-measure erasure there is $E_{i,X} U_g=E_{i,X}U=V_i+o_w(1)$
on $l<m$ by convergence on the fixed cells. This is an equality to
within a uniform vanishing error, not a comparison whose direction
would require $V_i$ positive. Outside these retained labels the gated
companion vanishes. Thus the main prime credit is at least (2) less
the lost companion squares and $O(1/w)+o_w(1)$.

All linear discrepancy bounds and small-prime deletions in strip37
§§2–4 continue to apply: the new profiles have bounded absolute
suprema independent of $X,w$, the same total exponents, and the
identical divisibility tests. In particular $b_e-T>T$ still prevents
a retained first-order match, independently of signs. The only
points needing new numerical estimates are the two lost squares
described next.

## 3. Paying for failed gates even after erasure

At gate $(\gamma,\theta)$ use the indicated $j_*$, Laplace parameter
$\kappa$ and tilt $\tau_a$:

|$\gamma$|$\theta$|$\kappa$|$j_*$|$\tau_0$|$\tau_1$|
|---:|---:|---:|---:|---:|---:|
|.01|.032|560|430|0|30|
|.002|.016|1200|896|20|40|
|.0006|.0055|3600|896|20|40|
|.00015|.0015|12000|896|20|40|

For a single coordinate let $u$ be the $\gamma$-small mass as in
strip37 (1). For $g_a^*$ the zero-extended cell function define
\[
 M_a=\limsup_X\int (g_a^*(t))^2e^{-\kappa u-\tau_a t}\,d\mu_X(t,u).
\]
The same upper calculation as gated37 §3 uses $c_a/R$ in place of the
old slope, $b_a$ in place of the previous profile floor, and replaces
every $L_\kappa(s)$ by $L_\kappa(s+\tau_a)$, including at zero.
Use nodes through $(j_*/256)^2$ and a single remaining interval.
The axis law uses $Y=R$, and the common rounding factor is
$(1+c_a/(2N))^2$. The code checks the series argument range in every
call.

For any nonnegative array $Z_l$ on a set $\mathcal L$ of retained
cell sums, put
\[
 \mathcal C_a(\mathcal L,Z)=
 \frac{2\cdot37(h/D)^2}{I}e^{\kappa\theta} M_a^{36}
       \max_{l\in\mathcal L} Z_l^2
               \exp\left(\frac{\lceil16\tau_a(l+36)h\rceil}{16}\right).
\]
This bounds the normalized square contribution of the $a$th
component on the failure of this gate, including a factor two to
allow $(x+y)^2\le2x^2+2y^2$. In fact insert
$\exp(\kappa(\theta-\sum u_j))\ge1$ and extract
$\exp(\tau_a\sum t_j)$ by the cell upper bound
$\sum t_j\le(l+36)h$. The remaining product factors into the 36
tilted axis integrals after dropping the cell-sum constraint.
The exponential in the maximum is rounded up, not down.

* For the **companion debit** take $\mathcal L=[0,m)$,
  $Z_l=|C_{a,l}|$. Summing $\mathcal C_a$ over components and gates
  bounds the union of failures, giving a charge at most
  $.000031452237887$ on the score (2).
* For the **high root erasure norm**, split retained labels by whether
  they already pass all gates. On passing labels the erasure is
  uncut, so their squared contribution is bounded by the full
  uncut high norm. For failures, the erased coordinate might reinstate
  the gate on only *some* of its possible labels. This can spoil sign
  cancellation. For each component the erasure amplitude is bounded
  by the expression with
  $\widetilde C_{a,l}=\sum_jG_{a,j}|F_{a,l+j}|$
  instead of $C_{a,l}$, up to uniform $o_w(1)$, by the absolute
  coordinate integral and convergence on fixed cells. Take
  $\mathcal L=\{l<n:(l+36)h>b_e-T\}$,
  $Z_l=\widetilde C_{a,l}$. Summing $\mathcal C_a$ over the two
  components and four gates gives an extra cost $Z_e$.
  This is charged to the long-square upper bound, not the prime
  minorant itself.
* For the short companion square one can still use $Y_e$ unchanged:
  the whole component sum is simply multiplied by the common gate
  on its own retained labels.

All estimates here are applied to the first-order primitive
contractions, allowing independent axes and charging higher-order
coincidences $O(1/w)$ exactly as in trial37 §3. The actual integer
weighted upper bound then uses the tilted Selberg comparison in
shell-debit §4, whose difference estimate takes absolute values
of bounded profiles and is unaffected by sign changes.

## 4. Final charge and reproducible scope

Use strip37 (5)–(8), extending its lattice moment to $r=13$ with
initial $z=5$ and the same row increments; $q=12$ satisfies its
rounding condition. The new absolute charge per row and layer is
\[
 \limsup_w\limsup_X|\mathcal D_{r,e}|
 \ \le\ \sqrt{(X_e+Z_e)Y_eP_{r,e}Q_{r,e}} .
\]
The script reproduces the following ceilings, **with two different
units**:

| $e$ | $10^{15}Z_e$ | $10^{12}$ times charge at $r=13$ | $10^{12}$ times charge at $r\ge15$ |
|---:|---:|---:|---:|
|.014|52657024|40569307|11979865|
|.016|330530762|197369547|43610226|
|.020|687125690|208436036|30646601|
|.024|1390382283|287152880|29921989|
|.034|2026290353|78816484|3158894|
|.044|2581751820|13323567|161254|
|.050|7799996877|35259473|177706|

The total before rounding the table is at most $.000980583821$.
With twice this charge, (2) less the gates and one therefore leaves
a surplus exceeding $.001112580120$ (using the exact directed sum
and the weaker score $1.0031052$). Under (1), twice the remaining
signed contribution would leave a positive comparison and force
two prime hits for arbitrarily large scales.

Replay in this directory with assertions enabled:

~~~powershell
py -3 -B pair37.py
~~~

The check needs only the standard library, the local scripts
strip37.py, gated_check.py, trial37.py, and pair37.txt with SHA256
12ab60bce97670ee10b9c28e6c07eada58c61267544c33da89d2f14d586d5756.
The optional separate floating design uses a two-by-two local Gram
inverse square root and a radial power iteration; it is not used
by verification. The proof still requires a **real, signed** bound
on the five low layers. No claims of formal verification, a new
unconditional prime gap or priority are made.
