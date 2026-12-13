# R23 · Fixed projection levels admit more than twice the two-prime mass

**Model theorem, not a sieve theorem on integers.** We use the exact two-way projection model of [R17](../../round17/correlation/two-sided-cycles.md). The earlier witness allowed the limiting value $Q=2c$, where $c=\log(147/53)$. We show:

1. At **each fixed selection level** $\theta<1$ the model permits strictly **more** than $2c$ even with no twin atom and vanishing triple–prime and double–double masses. A penalty of any fixed multiple of either vanishing mass cannot restore $2c$ as an upper bound.
2. As the allowed selection level tends to one, $2c$ is nevertheless the sharp limiting upper. We include a weighted double–double penalty in this latter upper. Passing from fixed levels to the limit does not force a pair of primes.

The first assertion is the distinction relevant to [R22](../../round22/lead/combined.md). It is not an assertion that the real prime sum is larger than $2c$. In particular the obstruction does **not** include tests exposing the two genuinely unselected complements.

## 1. Setting and precise claims

At cutoff $\sigma>0$ take the measure $P_\sigma$ on unordered partitions $U=(u_1,\ldots,u_k)$ of one with each part $\ge\sigma$, with mass on symmetric functions given by
$$
 \frac1{k!}\int_{\sum u_i=1}\frac{du_1\cdots du_{k-1}}{\prod_i u_i}.
$$
Write $\lambda(U)=(-1)^k$. We allow any nonnegative measure $\nu_\sigma$ on two partitions whose integral agrees with $P_\sigma\otimes P_\sigma$ on
$$
 \sum_{S\subseteq U,\ \sum_{i\in S} u_i\le\theta} f(U_S,V)                  \tag{1}
$$
for every bounded measurable kernel, and with U and V exchanged. Subsets are by index, and f may depend on the cutoff. In particular the marginals and total are fixed. The other partition may be used in full. Products of selected tests on one axis are covered only if their **union** is within the budget.

Let $a=.265$, $P$ the atom $(1)$, and $F,G$ the two- and three-part events with minimum part greater than a. Set $c=P_\sigma(F)=\int_a^{1/2} dx/(x(1-x))=\log(147/53)$ for $\sigma<a$. Put
$$
 [A,B]=\int A(U)B(V)\,d\nu_\sigma,\quad
 \langle A,B\rangle=([A,B]+[B,A])/2,\quad b=[P,P],\quad Q=\langle P,F\rangle,\quad Z=\langle P,G\rangle.
$$
For every fixed $0\le\theta<1$ there are symmetric admissible $\nu_\sigma$, for all sufficiently small $\sigma$, with
$$
 b=0,\qquad Z+[F,F]\to0,\qquad
 \liminf Q\ \ge\ 2c+.23\,c\exp(-5/(2h)),\qquad
 h=\min\{1/8,(1-\theta)/3\}.                                          \tag{2}
$$
At $\theta=5/8$ the strict excess is small, at least $.23c e^{-20}$; the point is strictness at any fixed level, not the size. In particular $(Q-b-Z)/(Q+b+Z)\to1$ for these measures.

## 2. Three proportional signed-cycle kernels

The following amplitude notation separates the cycle sign from its density. If $w$ is a bounded signed function supported in $[\tau,1-\theta)$ with $\tau>0$ fixed, set
$$
 a_w(s)=s\sum_{n\ge1}\frac{w^{*n}(s)}{n},\qquad
 C_w(U)=\prod_i a_w(u_i).
$$
Here $*$ is additive convolution and all series are locally finite. For $\sigma<\tau$, the signed measure $\lambda C_w\,dP_\sigma$ annihilates every one-axis selection sum in (1), as in [R17 §3](../../round17/correlation/two-sided-cycles.md). To see this, sum over n atoms of total one with signed density $\prod_i w(x_i)\,dx_1\cdots dx_{n-1}$, with no extra factorial, and take the cycles of a uniform permutation with sign $(-1)^{\#\mathrm{cycles}}$. A selected list of cycles leaves at least $1-\theta$ mass, hence at least two unselected atoms. A transposition there cancels. The ordered cycle-size factor $1/(k!\prod n_i)$ and integration of each cycle give the displayed amplitude after division by the partition measure.

Take $w_1=h^{-1}1_{[\tau,h)}$, with $\tau<h$ sufficiently small, and define **three finite convolution polynomials**
$$
 \delta_0-w_j=(\delta_0-w_1)^{*j},\qquad j=1,2,3 .
$$
Densities on the right are identified with their measures. In particular $w_2=2w_1-w_1*w_1$ and $w_3=3w_1-3w_1*w_1+w_1*w_1*w_1$. Each is supported in $[\tau,3h)$ in the sense needed for cancellation, since the density at the upper endpoint is zero. The formal negative convolution logarithm is locally a finite series because of $\tau$. Consequently
$$
                    a_{w_j}=j\,a_{w_1},\qquad C_{w_j}(U)=j^k C(U),\quad C=C_{w_1}\ge0.            \tag{3}
$$
This is an exact identity, not a limiting shape. The three individual signed densities with the common sign $\lambda$ all annul the tests.

Define
$$
 D(U)=(2^k-2)C(U),\qquad A(U)=(4\cdot2^k-3^k-5)C(U),
$$
$$
 R(U,V)=D(U)D(V)-A(U)C(V)-C(U)A(V).
$$
Then $\lambda(U)\lambda(V)R(U,V)$ is a linear combination of products of annihilators, so adding it as density preserves all projections of either orientation. For the scalar polynomial $r(k,l)$ multiplying $C(U)C(V)$ in R one has
$$
 r(1,1)=r(1,3)=r(2,2)=0,\qquad r(1,2)=-2,
$$
and $r(k,l)\ge0$ whenever k and l have the same parity. Indeed $4\cdot2^k-3^k-5$ is $0,2,0$ for $k=1,2,3$, and negative thereafter. If both counts are at least 2 the product $(2^k-2)(2^l-2)$ is at least 4. If one count is 1 and the other odd the claim follows at once. This proves the needed signs even when C vanishes.

## 3. A quantitative nonnegative perturbation

For clarity we give bounds avoiding any dependence on how many parts occur as $\sigma\to0$. Let $A_0(s)$ temporarily denote $a_w(s)$ for the uncut density $w=h^{-1}1_{(0,h)}$. Symmetry within each convolution gives $A_0=sw+w*A_0$ by absolute convergence, and the corresponding relation holds for $a_{w_1}$ too. With $v=s/h$,
$$
 A_0(hv)=e^v-1\quad(0<v<1),\qquad A_0(hv)=\int_{v-1}^{v} A_0(ht)\,dt\quad(v\ge1).
$$
Hence $A_0(hv)\le e-1$ for $v\ge1$. Also $A_0(hv)\ge1/2$ there: on $[1,2]$ compare with $t$ below one and $1/2$ above one, since for $z=v-1\in[0,1]$ the comparison integral is $(1-z^2+z)/2\ge1/2$. The bounds then persist by averaging. These comparisons follow, for example, by the integral inequality for the positive part of the difference on each successive interval. Moreover $0\le a_{w_1}\le A_0$ and $a_{w_1}\to A_0$ uniformly on $[h,1]$ as $\tau\downarrow0$: the $n=1$ terms there agree, and for $n\ge2$ the telescoping convolution difference has sup norm $\le n\tau/h^2$ since both kernels have mass at most one. Tails are uniformly summable there by the simplex bound $(s/h)^n/n!$ after weighting. Fix $\tau$ with $a_{w_1}\ge .49$ on $[h,1]$.

For $s>0$ we have
$$
 a_{w_1}(s)\le e^{.55s/h},\quad
 2a_{w_1}(s)\le e^{1.25s/h},\quad
 3a_{w_1}(s)\le e^{5s/(3h)}.
$$
For the first two use the increasing ratio $(e^v-1)e^{-\alpha v}$ up to $v=1$ when $\alpha\le1.25$, and the endpoint inequalities $e-1<e^{.55}$, $2(e-1)<e^{1.25}$. For the third use $3(e^v-1)e^{-5v/3}\le(2916/3125)^{1/3}<1$. Above one use the bound $e-1$. Thus whenever $R>0$,
$$
 R\le (2^{k+l}+3^k+3^l+14)C(U)C(V)
 \le e^{2.5/h}+2e^{(5/3+.55)/h}+14 e^{1.1/h}<1.25e^{2.5/h}
$$
by $h\le1/8$.

Use the exact base $d\nu^0=(1-g_\sigma(U)g_\sigma(V))\,dP_\sigma(U)dP_\sigma(V)$ of [R17 §4](../../round17/correlation/two-sided-cycles.md). For these fixed parameters $g_\sigma(P)=-1$, $|g_\sigma|\le1$, and $g_\sigma=\lambda+o(1)$ uniformly wherever all parts exceed $\tau/2$. Define
$$
 d\nu_\sigma=d\nu^0+ e^{-2.5/h}\lambda(U)\lambda(V)R(U,V)\,dP_\sigma(U)dP_\sigma(V).
$$
The perturbation is supported on partitions with all parts at least $\tau$. At equal parities it is nonnegative. At opposite parities the original density there is $2+o(1)$ uniformly; the negative perturbation never exceeds 1.25 in magnitude. This proves positivity, and (3) proves all projection identities. The perturbation vanishes on $P\times P,P\times G,F\times F$ and their transposes. On $P\times F$ the **signed** perturbation is at least $2\cdot.49^3 e^{-2.5/h}>.23e^{-2.5/h}$. This proves (2).

## 4. Approaching level one

For comparison, the sharp limiting supremum of Q as fixed $\theta\uparrow1$, taking $\sigma\downarrow0$ first, is $2c$. More precisely, for any $0<r<1/2$ with $2r\le\theta$,
$$
 Q+\left\langle F,\;1_F\,\min(1,\min_i u_i/r)^2\right\rangle
           \ \le\ c/r+o_{\sigma\to0}(1).                                  \tag{4}
$$
Indeed let $S_r(U)=\sum_{A\subset U}(-1)^{|A|}(r-\sum_{i\in A}u_i)_+$. Its square is a test of union size at most $2r$. On P the value is r before squaring; on F it is $\min(r,\min_i u_i)$. Test the square times the unrestricted opposite F indicator in (1). It suffices to prove $\int S_r^2\,dP_\sigma=r+o(1)$.

Here are the details of this normalization. Set $\ell_\sigma=1_{t\ge\sigma}\,dt/t$, $N=\exp_*(\ell_\sigma)$ and $M=\exp_*(-\ell_\sigma)$, with unit atoms at zero. On the positive half-line $N$ has density $n(t)=\omega(t/\sigma)/\sigma$ for $t\ge\sigma$; $M([0,t])=\mathcal D(t/\sigma)$, where $\omega$ is Buchstab and $\mathcal D$ is Dickman. Both statements follow by weighting each convolution power by its sum of coordinates: $tn(t)=N([0,t-\sigma])$ and $t M'(t)=-M([0,t-\sigma])$ off the endpoints. In particular $\omega(x)=1/x$ on $[1,2]$, $(x\omega(x))'=\omega(x-1)$ above 2; $\mathcal D=1$ through 1, $x\mathcal D'(x)=-\mathcal D(x-1)$ above 1.

For a self-contained estimate, $\omega$ stays between $1/2$ and 1 and converges to some d with error decaying faster than any inverse power: on $[j,j+1]$, $j\ge2$, write $x\omega(x)=j\omega(j)+\int_j^x\omega(t-1)dt$. Its oscillation is at most $2/j$ times the preceding unit oscillation; the ranges are nested. Also $x\mathcal D(x)=\int_{x-1}^x\mathcal D(t)dt$ for $x\ge1$, giving positivity, decrease and $\mathcal D(j)\le1/j!$. The identity $N*M=\delta_0$ implies $d\int_0^\infty\mathcal D(t)dt=1$ by taking its cumulative integral to 1 and writing $t=(1-s)/\sigma$ in the term $\int_\sigma^1 \mathcal D((1-s)/\sigma)n(s)\,ds$.

Expand the square by grouping indices as present only in its first subset, only in its second, in both, or in neither. The first two have measure M each, the common group N, and the unselected group density $n(1-x-y-z)$, where $x,y,z$ are the group totals in that order. Because $x+y+z\le2r<1$, the last group is nonempty and its density may be replaced by $d/\sigma$ with absolute integrated error $o(1)$: even after removing signs the three other convolution exponentials have total mass $O(\sigma^{-3})$ on the unit interval. Integrating each exclusive group gives
$$
 \int_{[0,v]}(v-t)\,dM(t)=\int_0^v\mathcal D(t/\sigma)dt=:A(v).
$$
Consequently
$$
 \int S_r^2\,dP_\sigma=\frac d\sigma\int_{[0,r]} A(r-z)^2\,dN(z)+o(1)=r+o(1).
$$
The atom at zero costs $O(\sigma)$. On the remaining interval use $A(v)/\sigma\to 1/d$ for fixed $v>0$, the uniform upper $1/d$ for this ratio, and $\sigma n(z)\to d$ for fixed $z>0$. This proves (4); (2) and (4) give the asserted sharp double limit. The same bound applies in the limit when levels tend to one jointly, by first using arbitrary fixed r and then letting r tend to $1/2$.

The selected-square statistic in (4) is a nonlinear expression but still within the linear span of the allowed tests. The witness shows why sharpening estimates within this information alone cannot force $b>0$, $Z>0$ or $[F,F]>0$ at positive limiting scale. A genuine additional input must see some information beyond these projections.
