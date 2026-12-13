# Two hereditary gates, and an absolute debit for the high odd layers

**Paper candidate.** This improves the list of unproved terms in
[gated37.md](gated37.md), not the established prime-gap bound. It uses
the earlier analytic arguments stated there with the changes below.
The extra finite arithmetic is in shell_debit.py.
In particular we do not assume a result on 38 shifts.

## 1. Statement and new label gates

Keep all trial37 and gated37 notation including the *uncut* norm $I$.
For each root label or companion label separately, of product $d$, set
\[
 u_\gamma(d)=\sum_{p\mid d,\ p\le X^\gamma}\log_X p,\qquad
 G(d)=1_{u_{.003}(d)\ge .022}\,1_{u_{.00015}(d)\ge .0015}.
\]
Use this new gate on both sides. In particular $H_i,J_i$ **and**
$D_i=\mathbb E_i[H_iJ_i]$ now use this gate. Define
\[
 \begin{split}
 \mathcal S_r=\{X<t\le2X:\ &t\ {\rm squarefree},\ \Omega(t)=r,\
 P^-(t)>t^{.0078},\ P^+(t)<t^{.4961},\\
 &d\mid t\ \Rightarrow\ d\notin[t^{.4961},t^{.5039}]\},\\
 B_i(t)&=1_{t\equiv b+h_i\bmod W}H_i(t)J_i(t)-D_i/\varphi(W),\\
 \mathcal E_r&=\frac{K}{MI\log(2X+176)}\sum_i\sum_{t\in\mathcal S_r}
       (\log t)w_o(t) B_i(t),\qquad
 w_o(t)=-\sum_{m\mid t,\ m<\sqrt t}\mu(m).
 \end{split}                                                                  \tag{1}
\]
Here $B_i$ denotes the centred expression, not the unshifted companion
of trial37. The following *one-sided* bound would suffice for $H_1\le168$:
\[
 \boxed{\displaystyle
  \liminf_{w\to\infty}\limsup_{X\to\infty}
   \sum_{\substack{3\le r\le37\\r\ {\rm odd}}}\mathcal E_r
    >-.0001208 .}                                                              \tag{2}
\]
As before one may choose one admissible residue $b$ per wheel.
The 18 layers in (2) are **unpaid**, including the three-prime layer
with $w_o=2$. The new conclusion is that the other odd layers need
no signed estimate, not that their contributions vanish.

## 2. Cost and analytic aperture

Both gates are increasing under inserting a new coordinate. Extend
them with multiplicity to auxiliary overlapping labels as in gated37
§2. Its leading contraction and the inequality (5) remain applicable,
now using a union bound on the two failing companion-square events.
Using the constants $A>.00197,B<.013,D>.029$ of that computation,
the directed upper bounds are

| $\gamma$ | threshold | $\kappa$ | tilted moment | normalized debit |
|---:|---:|---:|---:|---:|
| .003 | .022 | 900 | .000734680350 | .000016482159 |
| .00015 | .0015 | 12000 | .000615806518 | .000000004740 |

These use gated37 §3 on the same $x_i=(i/256)^2$ nodes through
$i=896$, the last interval from $12.25$ to infinity. The nodes are
truncated earlier to keep $(175x_i/R+\kappa)\gamma\le25$; all
other directed rounding rules are the same. Thus the uncut score
$>1.000579398741$ costs at most $.000016486899$ here.

For each selected mixed modulus $l=Wq$ put $s=\log_X l$.
For sufficiently large $X$ at fixed $w$, $W\le X^{.00001}$, so
$s\le s_*:=.53991$. The selected products above the two respective
cut points have exponents at most $.5399-2(.022)=.4959$ and
$.5399-2(.0015)=.5369$. Indeed selected primes come from **at
least one** of the two labels, and overlap can only reduce products.
For $s\le.49999$ use the bilinear BV step of gated37 §4. Otherwise
let $\alpha\in[.4961,.5]$ denote the log exponent of the shorter
side in a balanced product, ignoring dyadic $o(1)$ throughout. Put
\[
 v_0=s-\alpha+.000035.
\]
The selected nonwheel factors of exponents at most $.003$ have total
exponent $\ge s-.49591\ge v_0>0$. Those at most $.00015$ alone
have total $u\ge s-.53691=.003-(s_*-s)$.
Take a shortest prefix of the medium primes with individual exponents
in $(.00015,.003]$ reaching $\max(0,v_0-u)$. If it already reaches
$v_0$, the overshoot is $\le .003-u\le s_*-s$; otherwise append
micro primes up to the first crossing of $v_0$. Thus the private
divisor exponent $v$ satisfies
\[
 v_0\le v\le v_0+.00015+(s_*-s).
\]
The shared modulus exponent $s-v$ is at most $\alpha-.000035$,
the Poisson frequency exponent $s+v+\alpha-1$ is at least $.000015$,
and
\[
 2.5s+3.5v+\alpha\le6s_*-2.5(.4961)+3.5(.000185)=1.9998575<2 .
\]
On $.49999<s<.5001$ the last expression on the left is below 1.91,
so the extra completion cost $O(X^{.00001+o(1)})$ is harmless as in
gated37 §4. Use the same arbitrarily small extra slack when moving
the log-small part of the private divisor in balanced.md §2.

This gives gated37 §5 with the forbidden interval in (1), the
same smooth step of width from $-.001$ through $.001$, and any
fixed small-prime deletion parameter $0<\eta_0<.0078$. The elementary
count of near-boundary products is now
$O_{\eta_0}(X L^{-B}+X^{.504})$. Off the forbidden interval, toggling
a prime at most $t^{.0078}$ cannot switch sides of the square root.
Hence the only remaining odd layers have $3\le r\le127$ since
$\lfloor1/.0078\rfloor=128$. There is no change to the order of
limits, centring argument or ordinary square in gated37 §5.

## 3. A normalized comparison for the genuine squares

Write $E_i U$ for uncut erasure on the limiting cell law $\nu$.
For all $i$ we have
\[
  \int V_i^2\le\int(E_i U)^2\le c I,\qquad c=1.1/37.                           \tag{3}
\]
Indeed the first inequality is pointwise before integration. The density
of the cell law is $1/Y$-Lipschitz on $[0,2Y]$, and the upward logarithm
rounding margin in trial37 §2 is below $208/10^{16}$. Thus
$0\le b_j-\eta_j\le h(h/Y+2\cdot10^{-9})$; the checked minimum
$\eta_j/h>.30$ implies $b_j\le1.001\eta_j$. Consequently
$b_jg_j^*=g_j\sqrt{\eta_j b_j}\le\sqrt{1.001}\eta_jg_j$.
Use (3) of trial37 with **all** retained index sums below $n_0$,
not just those below $m_0$, and multiply by $1.001$. The routine
norm() rounds coefficients of $P^{36}$ upward, those of $P^{37}$
downward, at scale $10^{30}$, giving
$\sum_i\int(E_iU)^2/I\le1.036726925<1.1$. Apply symmetry.

For $H=H_i$ or $J_i$ let $a=38$ or 36 respectively. Then
\[
  K^{-a}\mathbb E_i H^2
     \le cI+O(1/w)+o_w(1),\qquad
  K^{-37}|D_i|\le cI+O(1/w)+o_w(1).                                        \tag{4}
\]
For the first bound use the expansion of trial37 §3 and gated37 §2.
In the $H_i$ square at each prime the first-order terms are the 36
retained matches and the two possible singles of the erased colour,
each of weight $1/(p-1)$. In the $J_i$ square only the matches occur.
Dropping the gate **only on these nonnegative main terms** and allowing
overlaps of the independent axes gives the uncut integrals from (3),
up to the stated error; all other local terms cost $O(p^{-2})$ in
absolute value after subtraction of first orders. No pointwise
monotonicity of the physical sums is needed. Apply Cauchy for $D_i$.

## 4. Absolute debit for a marked product in the actual integers

Use
\[
   \eta=.0078,\qquad A_0=.405,\qquad \sigma=.0073,\qquad R_s=X^\sigma.
\]
For each squarefree $d\le X^{A_0}$ with $P^-(d)>X^\eta$ put
$\mathcal T_d=\{X<t\le2X:d\mid t,\ P^-(t)>X^\eta\}$.
We show, uniformly with errors summable as indicated, that
\[
 \frac{K}{MI}\sum_i\sum_{t\in\mathcal T_d}|B_i(t)|
 \le\frac{2.2+O(1/w)+o_w(1)}{\sigma d}+e_d,\qquad
            e_d\ge0,\quad\sum_d e_d=o_w(1).                                 \tag{5}
\]
The full constants from (3) matter; an unspecified absolute sieve
constant here would not give the final numerical comparison.

For the uncentred part first work with $H^2$ in (4) on
$t\equiv b+h_i\bmod W$. Majorize roughness by a Selberg square
$\mathcal L(t)^2=(\sum_{a'\mid t}\lambda_{a'})^2$, with real
$\lambda_1=1$ and other indices squarefree $a'\le R_s$, $(a',W)=1$.
All these indices have primes $\le X^\sigma<X^\eta$, hence are
coprime to $d$. Coefficients of size $X^{o(1)}$ suffice. Expanding
$H^2$ by CRT as in trial37 §4 gives total absolute coefficient at most
$X^{.58+o(1)}$. For a consistent test, including $d$ and both sieve
indices, the integer count differs from its product-model main term by
at most one, even on overlapping moduli. Inconsistent tests are zero.
The total rounding error over all $d$ is
\[
   \le X^{.58+A_0+2\sigma+o(1)}=X^{.9996+o(1)} .                              \tag{6}
\]
The main term to bound is $(X/(Wd))\mathbb E[H^2\mathcal L^2\mid d\mid t]$
for independent local residues, with the wheel fixed.

Let $I_p=1_{p\mid t}$ for $w<p\le X^Y$. In this model
\[
 \mathbb E[H^2\mid (I_p)]
 \le\mathbb E_i H^2+C_0 K^a(\mathcal P-1),\qquad
 \mathcal P=\prod_{w<p\le X^Y}(1+C_1/p)^{I_p}.                                \tag{7}
\]
Here $C_0,C_1$ are fixed positive constants, independent of $w,d,X$.
To see this, expand pairs of physical labels. At each prime use the
primitive contraction plus $I_p$ times its change when $p\mid t$.
In the latter case all local factors are $1/(p-1)$ since $p>w>176$.
The change on the empty pair is zero, and the sum of absolute changes
over all pairs of local choices is $O(1/p)$. Keep the all-primitive
term intact. On each nonempty subset of changes, bound the two
profiles by fixed suprema and drop their supports. At unchanged primes
the sum of the absolute primitive contractions is
$1+a/(p-1)+O(1/p^2)$; the product is $O(K^a)$ by Mertens, and each
local sum is at least one. Summing the resulting change-majorants
gives (7). Primes of $d$ above $X^Y$ do not affect the model.

It remains to retain the small error in (7) after sieving. At $d\mid t$
the normalization of the tilted weights $\mathcal P$ is
\[
 Z_d=\prod_{\substack{w<p\le X^Y\\p\mid d}}(1+C_1/p)
       \prod_{\substack{w<p\le X^Y\\p\nmid d}}(1+C_1/p^2)
     =1+O(1/w)+o_w(1),
\]
uniformly, since $d$ contains at most $A_0/\eta$ primes. The tilted
bits remain independent and have probabilities
$\beta_p=(1+C_1/p)/(p+C_1/p)\ge1/p$ at sieve primes.
For either these probabilities or the original $1/p$ write
$h_\beta(p)=\beta_p/(1-\beta_p)$, extending $h_\beta,\beta$ to
squarefree products multiplicatively, $G_\beta=\sum_{a'}h_\beta(a')$
on the indicated sieve support. The minimum quadratic form is
$1/G_\beta$. Indeed
\[
 \sum_{a',b'}\lambda_{a'}\lambda_{b'}\beta([a',b'])
  =\sum_l\frac{1}{h_\beta(l)}
       \left(\sum_{l\mid a'}\lambda_{a'}\beta(a')\right)^2.
\]
The inner sums paired with $\mu(l)$ add to $\lambda_1=1$.
Equality in Cauchy is attained by setting the inner sums to
$\mu(l)h_\beta(l)/G_\beta$, using divisibility inversion, and
$|\lambda_{a'}|\le h_\beta(a')/\beta(a')=X^{o(1)}$.

Choose the **tilted** minimizer. For this same choice, conditional
on $d\mid t$,
\[
 \mathbb E[\mathcal P\mathcal L^2]=Z_d/G_\beta,\qquad
 1/G_\beta\le1/G_0\le\mathbb E[\mathcal L^2]\le Z_d/G_\beta ,
\]
where $G_0=\sum_{a'\le R_s,(a',W)=1}\mu^2(a')/\varphi(a')
=\sigma K+O_w(1)$ by trial37 §3. The lower bound from the original
minimization therefore gives
$\mathbb E[(\mathcal P-1)\mathcal L^2]\le(Z_d-1)/G_\beta$.
This is the reason not to use (7) with a crude absolute product bound.
Combining (4), (6) and (7) gives
\[
 \sum_{t\in\mathcal T_d,\ t\equiv b+h_i\bmod W}H(t)^2
   \le\frac X{Wd}\frac{K^{a-1}}\sigma
        \big(cI+O(1/w)+o_w(1)\big)+E_d
\]
with nonnegative errors satisfying (6). Combine the two normalized
squares $K^{-37}H_i^2,K^{-35}J_i^2$ by arithmetic-geometric mean
and multiply by $K^{36}$. This pays the first $37c=1.1$ of (5).
The unweighted original sieve with $W=1$ gives
$\#\mathcal T_d\le X(1+o(1))/(d\sigma L)+E'_d$, again with summable
floor errors. Thus (4) and $KW/(\varphi(W)L)=1$ give the second 1.1
for the centre. All powers of $K,L$ in the floor costs are harmless.

## 5. Antichain bound and a factorial-moment charge

For $t\in\mathcal S_r$ pair the divisors toggling $p=P^-(t)$:
\[
 w_o(t)=-\sum_{\substack{m\mid t/p\\\sqrt t/p\le m<\sqrt t}}\mu(m),
 \qquad |w_o(t)|\le\binom{r-1}{(r-1)/2}.
\]
Indeed the contributing subsets of the other $r-1$ primes form an
antichain, since a proper enlargement multiplies by at least $p$.
Each has probability $1/\binom{r-1}{\omega(m)}$ to be an initial
segment of a uniform random order, and these events are disjoint.

Fix $1\le j<A_0r$. Every $t$ under consideration obeys
\[
 \sum_{\substack{d\mid t\\\omega(d)=j}}(A_0-\log_Xd)_+
   \ge\binom rj\big(A_0-j/r-O(1/L)\big)
\]
by summing the linear function (the mean subset exponent is
$j\log_X(t)/r$). Each positive summand has $t\in\mathcal T_d$.
Insert these marks into (1), bound $\log t/\log(2X+176)\le1$,
and apply (5) before summing over $d$. The errors are summable
since $r,j$ are fixed, and $\sum_d1/d$ is bounded for these marks.
For any $z>0$ use $y_+\le e^{zy-1}/z$; then drop the product cutoff
but keep prime factors $\le X^{A_0}$. The unordered squarefree
harmonic sum with exponential weight is at most
\[
 \frac1{j!}\left(\sum_{X^\eta<p\le X^{A_0}}
                  \frac{e^{-z\log_Xp}}p\right)^j
   =\frac{(V_z+o(1))^j}{j!},\qquad V_z=\int_\eta^{A_0}e^{-zv}\frac{dv}v
\]
by Mertens. We obtain the absolute bound
\[
 \limsup_w\limsup_X|\mathcal E_r|
 \le \frac{2.2}{\sigma}
 \frac{\binom{r-1}{(r-1)/2}}{\binom rj(A_0-j/r)}
 \frac{e^{zA_0-1}V_z^j}{z\,j!}.                                               \tag{8}
\]
This uses a genuine rough-integer majorant, not a heuristic replacing
shifted primes by independent random labels.

## 6. Numerical replay, limits and outstanding estimate

Choose $j=\lceil A_0r\rceil-1$ and minimize the upper bounds for
$z\in\{23,26,30,35,40,45,50,55,60\}$. The first charges are

| $r$ | $j$ | $z$ | bound from (8) |
|---:|---:|---:|---:|
|39|15|30|.000146191670|
|41|16|30|.000013161594|
|43|17|35|.000001127852|
|45|18|40|.000000108078|
|47|19|45|.000000031595|
|49|19|45|.000000001977|
|51|20|50|.000000000100|

For replay from this folder (ordinary assertion mode):

~~~powershell
py -3 -B trial37.py
py -3 -B gated_check.py
py -3 -B shell_debit.py
~~~

The last script uses
$V_z=\log(A_0/\eta)-\operatorname{Ein}(zA_0)+\operatorname{Ein}(z\eta)$.
For the logarithm take 600 terms of the positive odd series at
$u=(A_0-\eta)/(A_0+\eta)$ and add the upper tail
$2u^{1201}/(1201(1-u^2))$. Use the directed series from gated37 §3
for the Ein values and the exponential, squaring a reciprocal bound
at half argument for the positive exponential. It rounds each resulting
bound above at $10^{-17}$ resolution before adding over the finite list.
In particular
\[
 \limsup_w\limsup_X\sum_{\substack{39\le r\le127\\r\ {\rm odd}}}
                    |\mathcal E_r|\le .000160622869 .
\]
This bound is charged **twice**, just as the unknown signed term in the
minorant is doubled. The lower surplus from the uncut root, less both
gate losses and twice this tail, exceeds $.00024166610$ (the code
checks $>.000241666106$ using unrounded intermediate bounds).
Thus (2), with twice its threshold equal to $-.0002416$, would leave
a strictly positive surplus on arbitrarily large scales. The
order of limits is valid since the tail bound holds in iterated
limsup and the remaining signed term only needs a good sequence of
scales at each sufficiently large fixed $w$.

Nothing in the finite replay proves (2), or independently certifies
the analytic dependencies. In particular the principal obstruction
at three comparably sized primes remains.
