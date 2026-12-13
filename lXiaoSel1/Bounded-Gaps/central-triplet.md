# A paired Möbius switch that leaves no higher-factor bill on a subregion

**Paper candidate, not an unconditional 168.** This extends the actual
three-prime discrepancy removal, including three nearly equal primes.
It does **not** remove all the modulus/label pairs up to exponent .537.
There is no use of a level of distribution for unrestricted primes.

## 1. Precisely which part is removed

Keep the trial and the eight signed three-prime terms of
[section7.md](section7.md) §1; the ordinary correction of
[erase-null.md](erase-null.md) is compatible. Commonize their retained
high cuts at $b_*=.499995$, calling the resulting high factors
$H_i^\star,J_i^\star$. As in [three-switch.md](three-switch.md)
§§4,6, this costs $O(1/w)+o_w(1)$ in the normalized total. Indeed the
two telescoping differences use selected moduli within each old row's
ceiling, and the old row supplies bilinear distribution by section7
§2. All the high products have negligible primitive mean by disjoint
retained support: $b_*-T>T$. Write $\mathscr L_C(F)$ for the linear
form there, with a multiplier $C(H,J)$ on a pair of retained labels
before expanding their local tests. Thus we use the normalization
$K/(MI\log(2X+176))$, the same wheel classes, a factor $\log t$, and
the product $H_i^\star(t)J_i^\star(t)$ with this pair mask inserted.
In the next definition we make the coefficient restriction exact.

Use the **single** $f=.200$ alarm system of
[max-kernel.md](max-kernel.md) §2 (on these common retained high strips).
Call a pair good if it fires no alarms. In particular the radii satisfy
$h_H+h_J\le B-.000001$, where
\[
 a=.400,\quad B=.524164,\quad d_0=.00058,\quad
 G_B=.099086,\quad C_B=.099710.
\]
One may discard additional pairs to obtain any mask $C$ supported on
good pairs with a factorization
\[
        C(H,J)=\langle u_H,v_J\rangle,\qquad
        \sup_H\|u_H\|,\sup_J\|v_J\|=O(1).                                    \tag{1}
\]
The dimension is unrestricted. Dependence on the detection, $w,X$
is allowed, but not on $t$, the erased coordinate, or on the selected
part of a label. One explicit choice, taking values 0 and 1, is to
test goodness rounding **down** each $S_i(y)$ in the tiers to the
next lower multiple of $10^{-6}$. The radii have fixed finite bins;
the two giant tests can be recorded as flags. Thus there are only
finitely many types on each side, independent of $X,w$, and every
bounded type matrix has a factorization (1) by taking basis vectors
on one side. Another choice is $1-M$ for the max-envelope $M$ of
max-kernel §3, with fixed finite scales, using a direct sum. This is
why a sharp triangular cut with an uncontrolled rank is unnecessary.

Let $\mathcal T$ be the squarefree products of three primes in
$(X,2X]$ with each exponent $\log_t p<.4685$. For such products
$D(t)=1-2\max_{p\mid t}\log_t p>.063$, $w_o(t)=2$. Our claim is
\[
 \mathscr L_C(2\,1_{\mathcal T})=O_C(1/w)+o_{w,C}(1),\qquad
 \sum_e\mathcal D_{3,e}=\mathscr L_{1-C}(2\,1_{\mathcal T})
                                   +O_C(1/w)+o_{w,C}(1).                     \tag{2}
\]
The second equality uses the commonization above, **not** a change of
cuts on the old terms in isolation without paying for the difference.
In particular a still-unproved sufficient test after erase-null §5 is
\[
 \liminf_w\limsup_X \mathscr L_{1-C}(2\,1_{\mathcal T})>-.00019306 .
\]
The statement is not that all moduli below $X^B$ are good, nor that
the removed part has a prescribed sign or fraction of the weight.

## 2. The exact integer cancellation

Take fixed smooth cutoffs $0\le U,\chi\le1$, compactly supported,
\[
 U=1\text{ on }[.200,.400],\quad U=0\text{ off }(.198,.401),\qquad
 \chi=1\text{ on }[0,.100],\quad \chi=0\text{ on }[.1004,\infty).
\]
Extend $\chi$ to the negative axis as in three-switch §4. With
$x(b)=\log_t b$ define
\[
 Z_c(t)=\frac13
    \sum_{\prod_{i=1}^3 d_i a_i=t}
       \chi(x(d_1d_2d_3))\prod_{i=1}^3\mu(d_i)U(x(d_i a_i)).                  \tag{3}
\]
Crucially the cutoffs are on the **paired products** $Y_i=d_i a_i$,
not on the three free factors $a_i$. This differs from the earlier
switch and does not invoke its four-prime formula.

Suppose $t$ is squarefree and has no divisor of exponent in
$[.400,.600]$. We prove the pointwise identity
\[
                     Z_c(t)=2\,1_{\mathcal T}(t).                            \tag{4}
\]
Fix any ordered $Y_1Y_2Y_3=t$ used by (3). Their exponents $y_i$ all
satisfy $.200<y_i<.400$: the upper inequality uses the excluded
interval, and the lower one then follows by summation. For any
internal split of $Y_i$ with smaller exponent $v\le y_i/2$, and
either other index $j$, we have $v+y_j<.600$. Thus $v+y_j<.400$.
Consequently every smaller part in such a split has exponent
\[
 v<z_i=.400-\max_{j\ne i}y_j\le y_i/2-.100<.100 .
\]
Here $z_i>0$ and $3z_i<y_i$. Therefore $Y_i=p_i m_i$ with a single
prime of exponent $>y_i-z_i$ and $x(m_i)<z_i$. Indeed no prime
exponent can lie in $[z_i,y_i-z_i]$, and if all were $<z_i$ the first
prefix reaching $z_i$ would have exponent $<2z_i<y_i-z_i$, impossible.
In particular $x(p_i)>.200$.

Each $y_i+y_j>.600$. Subtract $x(m_i),x(m_j)$ in turn. Every
intermediate sum is still a divisor exponent, and neither subtraction
can jump the interval of width .200. Thus $x(p_i p_j)>.600$ for each
pair. Summation gives $\sum_i x(m_i)<.100$. For the fixed $Y_i$,
all $d_i\mid m_i$ have cutoff $\chi=1$ jointly, whereas including any
$p_i$ makes $\chi=0$. Hence the inner weight is precisely
$\prod_i\sum_{d_i\mid m_i}\mu(d_i)$: it vanishes unless all $m_i=1$.
Conversely for $t\in\mathcal T$ outside the forbidden band all three
prime exponents are in $(.200,.400)$. The six orders with all $d_i=1$
give $6/3=2$, proving (4). This applies to arbitrarily many tiny
factors; one must **not** merely bound the total of three separate
tails by $.300$.

## 3. Two distribution inputs on the same labels

* **Bilinear.** For any selected modulus from a good pair, and any
shorter exponent $\gamma\in[.400,.4685]$, apply exactly the proof
of max-kernel §2 at $f=.200$. It uses only the available mass,
alarms and short exponent; it does not require a five-factor
arithmetic sequence. In particular $C_B-G_B-d_0=.000044$,
$a-.000022-G_B-d_0-.000001=.300311>R$ and
$2B-a+.005+.000022<.66$. For $\gamma\in[.4685,.5]$ use section7
§2 on the whole selected support. As in those proofs the fixed
slacks allow vanishing bin widths.
* **Three smooth factors.** In three-switch §§1–3 set
$\rho=.1005$ instead of .0799 and use $s=\log_X l\le B$ instead
of .537. For $.49999\le s\le B$ take all selected root primes and
the wheel as $l_1$, all private companion primes as $l_2$.
This gives $s-.24999\le\log_X l_1\le.28701$. As there, at least
$s-.499$ of the exponent of $l_2$ is available through .013 by the
first gate on the original companion. In the required interval
\[
        4s-2+2\rho+.0003\le\beta\le2-3s-\rho-.0003                           \tag{5}
\]
the upper limit is at least .326708 and the width at least .028752.
The deficit from $l_1$, if positive, is at most
$3s-2+.24999+2\rho+.0003\le s-.499-.001382$. Thus greedy private
augmentation through .013 suffices. The three savings in
three-switch (6) are now at least $.000075,.113254,.00015$
respectively before retreats; its completion and coherence proof
is otherwise unchanged. For $s<.49999$ use the same sub-half BV.
No Kloosterman estimate is being extended to a new class of sums.

In (3) the product $m=d_1d_2d_3$ has exponent at most .1004 and
the free factors have exponents in $(.0976,.401)$ relative to $t$.
Select smooth dyadic blocks meeting this support first. Then separate
the smooth cutoff, with a compact cutoff in $\log_X t$ equal to
one near 1, by Fourier inversion in the six log variables as in
three-switch §4. The three restricted variables combine into one
coefficient on $m$ bounded by $\tau_3(m)$, with possible separate
twists on $d_i$; in particular the twist need not depend just on $m$.
All smooth factors remain within the ranges of that proof and the
$X^{o(1)}$ changes of support fit the margins. This gives its (2)
for $(\log t)Z_c(t)$ on the moduli in question. Summing the label
coefficients after applying the mask is valid: the same
$O(L^{O(1)}C_0^{\omega(l)})$ bound of trial37 §4 holds by
$|C(H,J)|\ll1$, and the bounded-colouring expectation argument of
three-switch §4 applies unchanged. In particular the classes are
still primitive and coherent.

## 4. Deleting tiny factors and recovering the primitive mean

Here use **unpartitioned** smooth Fourier inversion for (3), not
the separate dyadic restrictions on $d_i,a_i$ used for distribution.
In the local series at a prime $p$ this gives
\[
             \prod_{i=1}^3
   \frac{1-e^{i\tau_i\log_Xp}z}{1-e^{i\sigma_i\log_Xp}z}.
\]
Indeed the six variables enter a fixed compact smooth function
of their $\log_X$ exponents (insert a cutoff equal to one on all
the individual exponent ranges). For $k\ge1$ each single quotient
has $k$th coefficient bounded by $2\min(1,T_0\log_Xp)$ for
$T_0=1+\sum(|\tau_i|+|\sigma_i|)$. The product has bound
$8(k+1)^2\min(1,T_0\log_Xp)$. Thus the estimates of three-switch
§5 apply, including the harmonic Euler estimate with the additional
masked-prime product. No equality of the three numerator frequencies
is necessary.

For clarity, the actual small-prime bound there is applied **after**
(1), by Cauchy to the two vector-valued physical factors. In each
square, the expansion in rough-core §§4–5 is unchanged except for
inner products of two bounded vectors, which cost a constant in its
local absolute majorants and in the summed floor bound. This gives
cost $O_C(\sqrt\eta)+o_{w,\eta,C}(1)$ for $P^-(t)\le X^\eta$.
For the centre use the paired retained mask directly in its local
absolute expansion. The same bound holds for its small-prime part
with $1_{(t,W)=1}$ still present. After restriction to
$P^-(t)>X^\eta$ the primitive mean may be unmasked at
$O_{\eta,C}(X^{-\eta})$ cost by the telescoping argument of
three-switch §5. At an unmasked first-order contraction the retained
labels must coincide. That is impossible on our high cuts; hence
the centre is $O_C(1/w)+o_{w,C}(1)$. For a subset of the rough
products this last bound uses the same uniform $L^1$ majorant for
$Z_c$, or the elementary three-prime bound $O(X/L)$ on
$\mathcal T$ (all primes exceed $X^{.063}$). Repeated primes in
the rough part cost $o_{w,\eta,C}(1)$ by the subpower physical
bounds and $O(X^{1-\eta})$ offending integers. For the latter
physical bounds use the triangle inequality on the individual
bounded-vector expansions. These observations prove
$\mathscr L_C(Z_c)=O_C(1/w)+o_{w,C}(1)$ after taking $\eta$
to zero. They also justify the same small-prime deletions on
any subset in the next step.

## 5. Subtracting the near-half terms

At fixed $0<\eta<.063$ restrict to squarefree $P^-(t)>X^\eta$.
On the products possessing a divisor in the band $[.400,.600]$
of exponents, use the prime-product partitions of three-switch
§6 and strip37 §3. There are boundedly many primes. In each block
(3) is a sum over assignments to six positions, with sign
$(-1)^{\#\text{ assigned to }d_i\text{ slots}}$ and a smooth
bounded function of the exponents. The individual signs are
constant on a labelled block. The subset test and, where needed,
the test for $\mathcal T$ are made before the distribution argument;
one chooses a witnessing divisor or its complement as the shorter
SW side. Boundary blocks and variations of the smooth factors cost
arbitrarily many log powers by the fine mesh in those proofs.
Neither the mask nor the arithmetic sequence changes with the
chosen coherent residue assignment. Apply §3 bilinear distribution
and §4 for the mean to **both** $Z_c$ and $2\,1_{\mathcal T}$
on this band. Off it, (4) is an identity. Since $\eta$ can decrease
to zero with uniform small-prime costs, this proves (2). No
four-prime or higher-order residual is introduced here.

For a nonempty geometric example take mutually disjoint retained
prime sets, exponents individually below .00015, and retained total
exponents near .275 and .244. The cell radii exceed the respective
high cuts and add to less than $B-.000001$ even after the 72 cell
endpoints. The five lower gates and the companion cap hold, each
giant flag is zero, and all tiers pass since their subtracted mass
is the full exponent. Selecting everything reaches exponent near
.519. The example concerns the support test only: the limiting
ratio or sign of these coefficients is **not** inferred from it.

See [central_triplet.py](central_triplet.py) for exact arithmetic
and a finite combinatorial cross-check. The proof of (4), not an
enumeration of a fixed number of primes, supplies the unbounded
integer statement.
