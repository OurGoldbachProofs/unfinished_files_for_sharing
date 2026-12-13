# Joint private-frequency incidence in a coherent Type II discrepancy

**Research manuscript for checking; not a complete bounded-gap result.**
The gain here is a range of genuine bilinear estimates for specific
factorable moduli. In particular both private factors may be shorter
than the Poisson frequency range. Do **not** assume that every selected
modulus in section9.md has the required factors. This note neither
deduces 168 nor asserts priority.

Sources: [balanced.md](balanced.md) §§1–4 for the first dispersion,
[Polymath8a](https://arxiv.org/pdf/1402.0811#page=9) Definition 2.5
and Theorem 2.9 for the sub-half convolution BV input, and the
[182 expository bundle](https://math.ucla.edu/~sharifi/AI/prime_gaps_182_expository_bundle.pdf),
companion pp.5–10 (combined PDF pp.57–62), Proposition 3.1,
Lemmas 4.1 and 5.1 for the operator method. Local source
source/prime_gaps_182_expository_bundle.pdf, SHA256
5362E977880AF92A73A79B411A9C66DAF0B93AF4EC0ED6BEC320090386F4B881.
We do **not** invoke that companion's Type II Theorem 2.1 outside its
range: it imposes $\gamma<1-s$ at level $s=1/2+2\omega$.
Here both variable private pieces enter one frequency; this changes
the fraction volume and the required factorization.

## 1. Statement

Use $D_l,u_m,v_n$ and the coherent primitive residues $a_l$ of
balanced.md §1, with $MN\asymp X$, $X^c\le N\le M$,
and $v$ satisfying the stated SW condition with coprimality insertions.
Complex coefficient bounds are fixed powers of $L=\log X$.
Consider any family of squarefree $l$ admitting
\[
 l=qr,\quad q\asymp Q,\quad r\asymp R,\quad
 d\mid q,\quad d\asymp D,\quad v\mid r,\quad v\asymp W_*.
\]
Here the factor $v$ is unrelated to the sequence $v_n$.
Let $V_*=W_*^2$, $H=QR^2/M$, $T_*=MHV_*/D$.
Require the following inequalities with some fixed $\delta>0$:
\[
\begin{aligned}
 &Q\le N X^{-\delta},\quad NX^\delta\le QR\le X^{.55},
 \quad QR^2\le X^{.64}, \quad H\ge X^\delta,\\
 &V_*\ge H (N/Q)X^\delta,\\
 &H V_*\left(D+\sqrt{T_*}+T_*^{3/2}/D\right)\le N X^{-\delta}.               \tag{1}
\end{aligned}
\]
Then for any fixed $A,F>0$,
\[
                \sum_l \tau(l)^F |D_l|\ll_A XL^{-A}.                         \tag{2}
\]
All factor scales are dyadic up to fixed factors. A log-power number
of choices with common slack is allowed. As in balanced.md §1, an
additional $X<mn\le2X$ cutoff is allowed if SW persists on intervals.
The signs and choice of witnesses need not be multiplicative. Neither
arithmetic sequence can depend on a particular $l$.

## 2. Dispersion through the first Poisson transform

Use balanced.md §§2–3 verbatim as regards the discrepancy and the
diagonal, **not** its final inequality (1). More explicitly, choose
one factorization of each modulus, attach an arbitrary coefficient
of modulus at most one, and initially set $F=0$. The bound
$|D_l|\ll XL^{C'}/l$ for $l\le X^{.55}$ inserts divisor weights by
Cauchy at the end. Transfer the full $L^B$-smooth part of $r$ to
$q$ after discarding smooth parts $>X^\xi$ by the harmonic Rankin
bound there. Here $\xi>0$ is sufficiently small relative to (1).
Re-dyadize. The old $d$ still divides the new $q$, and $v$ may lose at
most $X^\xi$ of size. The conditions survive with reduced slack;
for the numerical $.64$ bound the product $qr^2$ does not increase.
Fix $d$ canonically as a function of the new $q$ in its allowed range.
Choose a witness $v$ once per remaining $(q,r)$. Keep one copy of
each $l$. These choices precede Cauchy.

The $q$-only discrepancy costs arbitrarily many logs by bilinear BV.
Center the private progression by subtracting $1/r$ with the
$(n,r)=1$ condition. The other three errors cost $XL^{C'}/L^B$
by balanced.md §2. Apply Cauchy in $q,m$ with a nonnegative smooth
majorant $\Psi(m/M)$. The target for the remaining quadratic moment
is $MN^2 L^{-A}/Q$, without the initial Cauchy factor. The $k=0$
part in $n'=n+kq$ costs $XL^{C'}$ since the joint progression
modulus is at most $O(QR^2)$; use the short-divisor argument there
with $X^{.25}$. If $k\ne0$ and $g=(r_1,r_2)>1$ the constant and
mixed private terms cost $O((MN^2/Q)L^{C'-B})$. The actual joint
hit forces $g\mid k$ by coherence. Write in both cases
\[
 g\asymp G,\quad b=qg,\quad r_i=g s_i,\quad
 s_i\asymp S=R/G,\quad n'=n+bj,\quad
 0<|j|\ll N/(QG),\qquad H_G=H/G .
\]
Here $G\ll N/Q$ and $b,s_1,s_2$ are pairwise coprime. For $g>1$
the Poisson zero term costs $O(MN^2 L^{C'}/(QG))$ with $G\gg L^B$.
For $g=1$ the two centered private factors cancel this mode exactly.
The remaining inverse phase at $h\ne0$ is
\[
 Z_{s_1,s_2,h}(n)=
 e_b(ha_b\overline{s_1s_2 n})
 e_{s_1}(ha_{s_1}\overline{bs_2 n})
 e_{s_2}(ha_{s_2}\overline{bs_1(n+bj)}).                                   \tag{3}
\]
A missing inverse means value zero, even if its coefficient vanishes.
When $g=1$, impose $s_i\nmid h$ for each $i$; when $g>1$ there
is no such exclusion. Truncate $0<|h|\le H_G X^\epsilon$ by rapid
decay. Take $\epsilon$ arbitrarily small, after fixing the slack;
write $\preceq$ for losses $X^{O(\epsilon)+o(1)}$ with a fixed
number of applications. Empty blocks are ignored.

## 3. Expand pieces of both private moduli

Write $s_i=u_i v_i$ by removing the overlap with $g$ from the
chosen private witness, and split dyadically. Use
$u_i\asymp U_i,\ v_i\asymp V_i,\ V=V_1V_2$. Thus
\[
 W_*/O(G)\le V_i\ll W_*,\quad U_1U_2\asymp S^2/V,\quad
 V\gg H_G X^\delta,\qquad T=MH_GV/D\ll T_* .
\]
Here and below $\delta$ can be decreased by a fixed factor. Before
the next Cauchy, color each prime independently 1 or 2. Require all
primes in $s_i$ to have color $i$, multiplying by
$2^{\omega(s_1s_2)}=X^{o(1)}$; expectation restores the original sum
since $(s_1,s_2)=1$. Bound each coloring uniformly. This step prevents
a prime on the $n$ side of one term meeting the $n+bj$ side in
another term.

For fixed $q,g,j,u_1,u_2$ the remaining expression is of the form
\[
 H_G^{-1}\sum_n v_n\bar v_{n+bj}
        \sum_{\xi=(v_1,v_2,h)} c_\xi Z_{s_1,s_2,h}(n).
\]
Here $c_\xi$ contains only coefficients independent of $n$:
the modulus weights, selections, coloring, frequency exclusions,
and $H_G M/(bs_1s_2)\widehat\Psi(Mh/(bs_1s_2))$. There are
$O(N S^2/V)$ outer tuples. Apply Cauchy in these and $n$,
using a fixed smooth positive majorant $\Phi(n/N)$ on the support
**after removing the sequence coefficients**. Thus it suffices to save
a power on
\[
 \mathcal C:=\sum_{q,g,j,u_1,u_2}\sum_n\Phi(n/N)
           \left|\sum_\xi c_\xi Z_{s_1,s_2,h}(n)\right|^2
                       \quad\hbox{relative to }N^2 S^2 V.                    \tag{4}
\]
Indeed the prefactor is $\preceq NS/(\sqrt V H_G)$ outside the
square root. The resulting scale $N^2S^2/H_G=MN^2/(QG)$ suffices.

Expand (4), denote the primed term by primes, and put
\[
  P=v_1v_2,\quad P'=v'_1v'_2,\quad z=(P,P'),\quad
  P=zp,\quad P'=zp',\quad y=hp'-h'p .
\]
The pairs with $y=0$ cost $\preceq VH_G$ per outer tuple before the
$n$ sum, by grouping the common signed product $hP'=h'P$ and
the divisor bound. This saves a power in (4).

For $y\ne0$ write $b=d r_0$. Put
\[
  \mathfrak m=r_0 u_1u_2[P,P']\asymp T/z,\qquad
  A=a_{\mathfrak m},\qquad
  B_0\equiv\begin{cases}
       0\bmod r_0u_1[v_1,v'_1],\\
       r_0 j\bmod u_2[v_2,v'_2].
      \end{cases}
\]
Choose the least nonnegative $B_0$. The coloring, fixed $u_i$ and
squarefreeness imply the two component moduli are coprime. In
particular $\mathfrak m,A,B_0$ are independent of $d$ when
$r_0,j,u_i,v_i,v_i'$ are held fixed. The product of (3) with the
conjugate primed phase is exactly
\[
 e_d(a_d y\overline{\mathfrak m n})\,
 e_{\mathfrak m}(A y\overline{d(n+B_0d)}).                                 \tag{5}
\]
To check this, extend each original additive character to
$b u_1u_2[P,P']$ by multiplying the first numerator by $p'$ and the
second by $p$. At each represented prime the shift matches, including
at primes common to $P,P'$. A prime missing from a term has multiplier
zero there. The intersection of the pole masks is precisely that in
(5); none is discarded when $y$ has a common prime with a modulus.

## 4. A row average, not an entrywise completion

Fix $g,r_0,j,u_i,v_i,v_i'$. A choice of $d$ determines $q$.
All selection and coefficient factors are independent of $h,h'$
except the two smooth transforms and the possible private exclusions.
Separate $d$ in the smooth factors by a Fourier expansion in $d/D$
using a fixed smooth dyadic cutoff equal to one on the rows. The
second derivatives are bounded by $X^{O(\epsilon)}$ uniformly in
$h,h'$; the $k$th coefficient has bound
$O(X^{O(\epsilon)}(1+|k|)^{-2})$. Absorb the row phases and all
arbitrary row factors by absolute value **after** summing the
frequencies. The $h$ exclusions are independent of $d$.
It is enough, for each normalized Fourier coefficient, to prove
\[
 \sum_{\substack{d\asymp D\\ d\ \mathrm{squarefree}\\(d,\mathfrak m)=1}}
 \left|\sum_{y\ne0} c_y \sum_n \Phi(n/N)
  e_d(a_d y\overline{\mathfrak m n})
  e_{\mathfrak m}(A y\overline{d(n+B_0d)})\right|
             \ll DN\sqrt z\, X^{-c_1}                                       \tag{6}
\]
for some $c_1>0$. We use only
\[
            0<|y|\ll H_G V X^\epsilon/z,\qquad |c_y|\preceq z.
\]
Indeed $p,p'$ are coprime and the solutions for $(h,h')$ have
spacing $(p,p')$ along their line, giving $O(1+H_G X^\epsilon z/V)$.
The enlargement of row choices is only outside the absolute value.

For (4), summing (6) over pairs $P,P'$ costs at most a factor
$\preceq V^2$ since
$\sum_{P,P'\asymp V}\sqrt{(P,P')}\ll V^2$ and product multiplicities
are subpower. The remaining number of choices of $g,r_0,j,u_1,u_2$
is $O(NS^2/(VD))$: for fixed $g$, $r_0$ is $g$ times an integer
of size $Q/D$. This yields (4) with a power saving.

## 5. Reduction of the row average to a positive incidence moment

Let $w=(d,y)$, write $d=wa$, $y=w\lambda$, and for each $w$
put $\Lambda=H_G V/(wz)$, so $|\lambda|\ll \Lambda X^\epsilon$.
Use the triangle inequality over $w$ first. On
$(n,w)=(n,a)=(\lambda,a)=1$, group $n\equiv j_0\lambda\bmod a$.
The first character of (5) is then
$e_a(a_d\overline{\mathfrak m j_0})$, independent of $\lambda,n$.
Cauchy over $a\asymp D/w$ and the unit residues $0\le j_0<a$
bounds the $w$ part of (6) by a constant times $(D/w)\sqrt{\mathcal U_w}$,
where $\mathcal U_w$ is the sum over these rows of
\[
 \left|\sum_{\substack{\lambda\ne0\\(\lambda,a)=1}} c_{w\lambda}
 \sum_{\substack{n\equiv j_0\lambda\bmod a\\(n,w)=1}}
    \Phi(n/N)e_{\mathfrak m}(A\lambda\overline{a(n+B_0wa)})\right|^2 .
                                                                                \tag{7}
\]
Only squarefree $wa$ coprime to $\mathfrak m$ occurs. The pole mask
at $\mathfrak m$ is retained. It suffices to prove
$\mathcal U_w\ll N^2 z X^{-c_2}$ uniformly, since $\sum_{w\le O(D)}1/w\ll L$.

Expand $(n,w)=1$ by Möbius over $f\mid w$, applying Cauchy at
divisor cost. Write $n=f n_1$ and relabel $j_0$ by its multiple by
$\bar f\bmod a$ with representative in $[0,a)$, possible because
$(a,w)=1$. Then
\[
 n_1=j_0\lambda+a k,\quad B'=B_0 w/f,\quad
 |k|\ll K_0=Nw/(Df).
\]
Indeed $\Lambda X^\epsilon\ll K_0$ by $DH_GV<N X^{-\delta}$,
and $K_0\gg1$; there is no need for angular subdivision.

Extract $w_2$, the full positive $\mathfrak m$-supported part of
$|\lambda|$, writing $\lambda=w_2 a_0$ with $(a_0,\mathfrak m)=1$.
There are $X^{o(1)}$ possibilities for $w_2$: for each fixed
$\nu>0$ use Rankin at $\nu$ and
$\prod_{p\mid\mathfrak m}(1-p^{-\nu})^{-1}=X^{o(1)}$, then let
$\nu$ decrease. Split by $w_2$ with Cauchy. Put
$g'=(w_2,\mathfrak m)$ and $q'=\mathfrak m/g'$.
At primes in $g'$ the phase cancels but the pole mask requires
$(k+B',g')=1$. This is an input condition independent of the rows.

Since $a$ is coprime to $\mathfrak m$, $(\lambda,a)=1$ reduces
to $(a_0,a)=1$. Expand this last mask over $t\mid(a,a_0)$ by
Möbius. **Apply Cauchy at each row over $t\mid a$ before extending
any row range.** Now set $a=tE$, $a_0=t u$ with $(u,\mathfrak m)=1$.
On the surviving rows $(t,\mathfrak m)=1$. The residual phase is
\[
 e_{q'}\left(
     \frac{A\overline{f g't}}{E j_0+E^2(k+B')/(w_2u)}
        \right) .                                                            \tag{8}
\]
This follows by cancelling $g'$ from the additive modulus and
$\lambda/g'$ from the remaining numerator and denominator.
Both $g'$ and $w_2$ are units modulo $q'$ by squarefreeness of
$\mathfrak m$. The convention about nonunit denominators in (8)
is unchanged. At $q'=1$ take the constant character.

## 6. Cost of the incidence moment

For clarity the two operator bounds needed here are as follows,
with losses $X^{o(1)}$ for polynomial heights.

* For squarefree $q'$, unit $\theta$ and a vector $r$ on $\mathbb Z/q'$,
  the matrix $R_{E,j;b}=1_{(Ej+E^2 b,q')=1}
      e_{q'}(\theta/(Ej+E^2b))$, in a rectangular window of row scales
  $L_1,L_2\ge1$, satisfies
  \[
   \sum_{E,j\ {\rm in\ window}} |(Rr)_{E,j}|^2
   \preceq (L_1 L_2+\sqrt{q'}(L_1+L_2)+(q')^{3/2})\|r\|_2^2 .
  \]
  This is the zero-shear case of Lemma 4.1 of the cited bundle.
  One may use a smooth majorant since the row summands are nonnegative.
* For $u$ in a dyadic interval of one sign, $|u|\asymp U$ and
  $(u,q')=1$, group sums with coefficients $c_u\beta_{u,k}$,
  $|\beta_{u,k}|\le1$, $|k|\ll K_0$, by the residue
  $(k+B')/(w_2u)\bmod q'$. The squared norm of the resulting
  vector is $\preceq(1+U K_0/q')(K_0+U)\sum_u|c_u|^2$ by
  Lemma 5.1 there. Multiplication by $w_2$ permutes residues.
  Equivalently, count determinants $u'k-uk'$ in the prescribed
  residue modulo $q'$ and use the progression step
  $(u,u')/(u,u')_{\rm gcd}$, followed by Schur's test.

To apply these two bounds, the smooth weight in (7) becomes
$\Phi(f(j_0tw_2u+t E k)/N)$. Separate it on the two normalized
row coordinates $E/(D/(wt)),j_0/(D/w)$ by Fourier expansion with
fixed smooth cutoffs, keeping $k$ in the above fixed range.
Derivatives of any fixed order are bounded since
$|tw_2u|\ll\Lambda X^\epsilon\ll K_0$ and $|k|\ll K_0$.
The expansion has summable coefficient bounds uniform in $u,k$,
so Minkowski in the row norm allows bounded input multipliers and
unit row phases. The condition $(k+B',g')=1$ is a bounded input
multiplier too. Enlarge to $E\asymp D/(wt)$ and
$0\le j_0\ll D/w$ by positivity; all omitted masks now concern
only the rows. The dyadic lengths are at least constant on a
nonempty block. Split $u$ into dyadic intervals of one sign.

In each interval,
\[
 U\ll \Lambda X^\epsilon/(w_2t)\ll K_0,\qquad
 \frac{U K_0}{q'}\ll X^\epsilon
       \frac{N}{M}\frac{g'}{f w_2 t}\ll X^\epsilon.                            \tag{9}
\]
This is the important volume calculation: it uses
$\mathfrak m\asymp MH_G V/(Dz)$, not an estimate independent of
the second private variable. Thus the fraction input costs
$\preceq K_0 z^2\Lambda/(w_2 t)$. The row factor is at most
$\preceq (D/w)^2+\sqrt{\mathfrak m}D/w+\mathfrak m^{3/2}$.
Sum $t$ by $1/t$, and $f,w_2$ at subpower cost. We get
\[
 \mathcal U_w\preceq
   N H_G V z\left(D/w^2+\sqrt{\mathfrak m}/w+
                                  \mathfrak m^{3/2}/D\right).
\]
Since $\mathfrak m\ll T_*$, (1) saves a power as required in §5.
This proves (6), hence (4) and (2), choosing $B$ large enough for
the initial log savings. The use of the incidence bounds in this
proof is limited to the two displayed local inputs, not the source
paper's global routing theorem.

## 7. Explicit region, translation and limitations

Write $s=\log_X l$, $\gamma=\log_X N$. At $s\in[.52,.537]$,
$\gamma\in[.452,.489]$ the following target logarithms give
uniform slack, with $h_0=2s-1$:
\[
 \log_X Q=\gamma-.0008,\qquad
 \log_X W_*=h_0/2+.001,\qquad
 \log_X D=\gamma-2h_0-.0038.                                                 \tag{10}
\]
Here $\log_X H=h_0+.0008$, $\log_X V_*=h_0+.002$.
The slack in $V_*\ge H(N/Q)$ is $.0004$; the three slacks in
the last line of (1) are at least $.001,.1019,.0035$.
All these inequalities concern exponents, before subpower losses.
The final slack in (10) can be written
$5\gamma-1.5-10h_0-.0165$. In the limit of vanishing fixed retreats
the boundary from this calculation is
$\gamma>.3+2(2s-1)$; no passage to equality is asserted.

For instance it suffices to have **three disjoint groups** of the
prime factors of the modulus with exponent sums within $.00001$ of
\[
  h_0/2+.001,\qquad .5-\gamma-.0002,\qquad 2h_0+.003 .
\]
The first group gives $v$, the first two give $r$, the last is $q/d$.
The largest possible slack losses in the second and last lines of
(1) are respectively $.00006$ and $.000175$: $\log_X H$ varies
by at most $.00002$, $\log_X V_*$ by $.00002$, and $\log_X D$ by
$.00003$. This is stable under dyadic subdivision. A sufficient,
not necessary, special case is that $\log_X p\le.00001$ for all
prime factors: successively cross the three targets, using disjoint
prime prefixes. The total target is $s-\log_X D<s$ with ample slack.
In evaluating the actual centred discrepancy for a sieve expansion,
the choice of groups may be made separately on each modulus. For
a log-power partition of the prime factors of the **integer** being
tested, the product sequences still precede this choice; one cannot
use a different prime-product sequence at each modulus.

As a nonempty arithmetic instance, three distinct primes of exponent
near $(.478,.287,.235)$ give a genuine residual in section9.md:
the largest is below $.48915$, no subset is within $.01085$ of
one half, and $w_o=2$. Use the first prime as the SW side. The
exponents of a mixed modulus at $s=.5367$ can, for example, be
split as $.0377,.0218,.1498,.3274$ in the stated order (the fourth
group is $d$). At this point $R$ is **shorter** than $H$ in
power scale; the old balanced bound fails even in the no-retreat
limit since $6s-2.5\gamma=2.0252>2$. The single-private source
range $\gamma<1-s$ also fails. The new result estimates the
centred error only; it does not declare any particular collected
sieve coefficient nonzero.

**What is missing.** Neither the four current label gates nor
arbitrary divisor support has been shown to supply these three groups.
For example two large fragments and a lump of only $.071$ of small
fragments need not give the third target. Moreover for three equal
prime scales $\gamma$ cannot exceed $1/3$, outside (10). One must
bound the cost of bad factorizations and the unbalanced-arithmetic
cores, or find different tools there. Do not remove a whole signed
physical layer using (2) unless its associated primitive mean and
every selected modulus have also been accounted for.

Reproduce with **py -3 -B joint_incidence.py**. The script checks
the affine exponent inequalities at the four vertices and exercises
the CRT identity and the sector reparametrization with pole masks,
including $q'=1$. It does not prove the operator input or its
analytic transfer.

Project check: a nonauthor checked §§3–6 against the pinned companion
pp.57–62, including coloring, masks, the $y=0$ loss, the order of
the $t$ and $w_2$ splits, (8) and (9); no blocking issue was found
in that partial paper check. The author's script ran 2,528 CRT
and 2,126 sector examples. No global sieve theorem was audited here.
