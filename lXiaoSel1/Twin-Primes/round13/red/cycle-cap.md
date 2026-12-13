# R13 addendum | A uniform .55 barrier with an exact rational certificate

**Strengthens [cycle-witness](cycle-witness.md).** Only an obstruction
on the continuous log-partition model, not a claim about the actual
integers, not a counterexample to a named conjecture. This proof uses
the elementary signed-cycle construction in §§1–2 there, **not** its
two-level correction or its other numerical calculations.

## 1. Statement

Take \(0<\sigma\le1/500000\), and the finite measure P on partitions of
mass 1 into parts \(\ge\sigma\) of [cycle-witness (1)](cycle-witness.md).
Let \(\mathfrak p=(1)\) be its unit atom. There is a signed measure
\(D_*\) with the following properties.

1. It annihilates every bounded selection kernel of level .55, i.e. every
   sum over subsets of parts having total mass \(\le .55\), with arbitrary
   bounded weights depending on the **selected parts only**.
2. \(D_*(\{\mathfrak p\})=-1\). Its density relative to P has modulus
   at most .9996 away from that atom.

Consequently, for every \(-1\le t\le1\),
\[
             \nu_t=P\otimes P+t\,D_*\otimes D_*                       \tag{1}
\]
is nonnegative with identical marginals. It gives the product-law
integral to every test with **one whole configuration available**
and the other seen through any selection kernel at level .55 (either
orientation, and the kernel can depend jointly on both inputs). Indeed
fix the whole configuration and use property 1 before integrating it.
This includes any sum of such tests and the prime-by-selected mixed
statistics. Yet the twin atom in (1) has mass \(1+t\), ranging over
the entire interval \([0,2]\).

A selection projection is a **linear** statistic of the subset process,
not its whole distribution: multiplying two selections on one side
can see their union, and may violate the .55 cap. This is not a
barrier for an argument which retains additional arithmetic labels,
uses the unselected complement, tests a larger selected total, or
proves an appropriate signed estimate by different means.

## 2. Mixture and exact cancellation

In the signed-cycle construction extend the same definition to N=6.
For \(N\in\{12,6,3\}\) the elementary N-atom vector is uniform on the
simplex, independent of a uniform permutation. Its atoms must all be
in \([\sigma,h)\), \(h=9/20\), and they are merged by permutation
cycles. The weight is \(N(-1)^k\) for k cycles, with rejected vectors
weighted zero. Denote the signed measure by \(D_N\), the vector's
acceptance probability by \(z_N\), and its conditional success function
in [cycle-witness (3)](cycle-witness.md) by \(a_N(U)\). Thus
\(dD_N/dP=(-1)^ka_N(U)\). Define
\[
 (c_{12},c_6,c_3)=(1,-1/8,7/200),\qquad
 Z=\sum_N c_N z_N,\qquad D_*=Z^{-1}\sum_N c_ND_N.                   \tag{2}
\]
For any selected cycles of mass \(\le .55\) there remain at least
two atoms, since one alone has mass strictly less than .45.
A transposition on the remaining atoms cancels the signs exactly.
This applies to every summand in (2), including the empty selection,
and the single-cycle mass of each is \(-z_N\). This proves property 1
and the atom assertion once \(Z>0\).

## 3. Reducing the density bound to nine polynomial comparisons

Use a superscript 0 when the lower cutoff is ignored. By elementary
simplex inclusion-exclusion
\[
 z_N^0=1-N(1-h)^{N-1}+\binom N2(1-2h)^{N-1}
\]
since three atoms cannot all reach h. In particular
\[
 Z^0=\frac{46095237021959}{51200000000000}\in(.900,.901).
\]
Both \(0\le z_N^0-z_N\le N(N-1)\sigma\) and
\(0\le a_N^0(U)-a_N(U)\le N(N-1)\sigma\) hold at every U in our
support by the factorial-moment argument in [cycle-witness §2](cycle-witness.md).
Therefore \(Z>.899\), \(Z<1\); moreover, writing
\(A(U)=\sum_N c_Na_N(U)\), the loss in the difference \(Z-A\)
is **at most**
\[
 \sigma\sum_N |c_N|N(N-1)\le .00027192.                             \tag{3}
\]
There is no factor two in (3): the differences of the two losses
for each N have absolute value bounded by the same bound as either one.

Always \(A(U)\ge-1/8\). At \(k\ge4\) we have \(a_3=0\) and
\(A(U)\le a_{12}(U)\), which is at most the probability all four
groups are hit in twelve multinomial trials with equal probabilities
after decreasing the number of groups to four. Indeed merging only
increases the occupancy probability, and pairwise balancing maximizes
it as in cycle-witness §3. Thus
\[
 A(U)\le1-4(3/4)^{12}+6(1/2)^{12}-4(1/4)^{12}<.88.
\]
For k=2,3 we certify \(Z^0-A^0(U)>.0007\) by the exact comparisons
below. With (3) this gives \(Z-A>.0004\), hence
\(|A|/Z\le .9996\). This proves property 2.

## 4. Polynomial certificate and reproduction

For a group of positive mass x containing j atoms define
\[
 V_j(x)=x^j-\mathbf1_{x\ge h}\,j x(x-h)^{j-1}
       +\mathbf1_{x\ge2h}\binom j2 x(x-2h)^{j-1},\qquad j\ge1.
\]
Here \(0^0=1\). This is \(x^j\) times the probability that j
uniform simplex atoms of total x are all \(<h\), by the same
inclusion-exclusion. The exact unconditional success function in §3
is therefore
\[
 a_N^0(U)=\sum_{\substack{j_1+\cdots+j_k=N\\j_i\ge1}}
            \frac{N!}{j_1!\cdots j_k!}\prod_i V_{j_i}(u_i).       \tag{4}
\]
On each cell where the two indicators per part are constant this is a
polynomial of degree at most N. The strict-cut convention at the
boundaries matters only on P-null sets for \(k\ge2\).

At k=2 use \(U=(u,1-u),\ u\le1/2\), with endpoints
\(0,.10,.45,.50\). At k=3 use
\(U=(u,v,1-u-v),\ u\le v\le1-u-v\), and let
\[
 A=(0,0),\ B=(0,.10),\ C=(0,.45),\ D=(0,.50),\
 E=(.10,.45),\ F=(1/3,1/3),\ G=(11/40,11/40),\ H=(1/20,1/20).
\]
The six triangles are EFG, BCE, BEG, BGH, ABH, CDE. They are the
sorted triangle cut by the coordinate thresholds and triangulated.
On each of the three intervals or six triangles express U as a
convex combination of its vertices with barycentric weights \(s_i\).
Substitute \(1=\sum_i s_i\) for homogenization, in particular
\(x-h\) becomes \(x-h\sum s_i\). Multiply the N-term in (4) by
\((\sum_i s_i)^{12-N}\). In the resulting homogeneous degree-12
polynomial for \(Z^0-A^0\), divide each coefficient by the
corresponding coefficient of \((\sum_i s_i)^{12}\).
The smallest such ratio is a lower bound throughout the simplex,
because all monomials are nonnegative and the normalized basis sums to
one. This is a coefficient comparison, **not** sampling.

The minimum ratios over all cells are:

| k | cells | minimum coefficient ratio |
|---|---:|---:|
| 2 | 3 | 1439343482297 / 2048000000000000 |
| 3 | 6 | 8292742303218997 / 1007769600000000000 |

The former exceeds \(7/10000\) and the latter \(8/1000\).
[cycle_bernstein.py](cycle_bernstein.py), SHA-256
F5B88FA7EA2C0857EC6930123B8AFB0B8A7AAB855B6083A6CF0E0C97E50FB116,
uses Python standard-library integers and rational numbers to generate
the pieces and reproduce the comparisons. It was run locally with
Python 3.12.10. From this directory use
`py -3 cycle_bernstein.py` (or `python3 cycle_bernstein.py`).
The only computation supplements nine elementary polynomial inequalities.
This is an exact arithmetic paper certificate, **not** a kernel replay.
