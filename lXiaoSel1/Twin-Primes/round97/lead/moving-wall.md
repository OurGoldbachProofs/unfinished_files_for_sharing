# R97z.1 · A moving-width approximation with an explicitly dispersed error

**Claim (paper argument).** Use the original integer shift \(h=\pm2\)
separately, \(L=\log X,\ \ell=\log L,\ X<m\le2X,\ P=1_{\mathbb P}\).
Throughout, \(x,y,z,b,v\) on a prime list are log base X, and the sum of
the labels is \(1+O(1/L)>1\). Fix \(0<\tau<1\), set
\[
             \Delta=L^{\tau-1},\qquad D=X^{.5+\Delta}.
\]
There is a function \(F=P+E\), independent of the modulus, with
\[
 \sum_{\substack{d\le D\\(d,h)=1}}\tau_2(d)^B
 \left|\sum_{m\sim X}F(m)
     \left(1_{m=h\ (d)}-\frac1{\phi(d)}\right)\right|
       \ll_{A,B,\tau}X L^{-A}                                      \tag{1}
\]
for all fixed \(A,B>0\). Here \(\tau_2\) counts divisors. The use of
\(\tau\) for the exponent in this note is unrelated. We have
\(0\le E\le150\), supported on squarefree products of 4,5 or 6 primes
all \(>X^{.165}\); its masks are bounded sums of a fixed number of linear
inequalities in the labels. Moreover
\[
                    \sum_{m\sim X} E(m)\ll \frac{X}{L}\Delta^2.    \tag{2}
\]
For some absolute \(\xi>0\), any such mask (also with arbitrary
intersections by a fixed number of additional linear inequalities) satisfies
\[
 \sum_{r\le X^\xi,\ 2\nmid r}\tau_2(r)^B
 \sup_{I\subset[X^{.48},X^{.5+\xi}]}
 \left|\sum_{\substack{d\in I\\2\nmid d}}\sum_{m\sim X}
        E(m)\left(1_{m=h\ (rd)}-\frac1{\phi(rd)}\right)\right|
       \ll_{A,B,\tau} X L^{-A},                                   \tag{3}
\]
where \(I\) is **one interval** and we take no absolute values inside the
d sum. This is not (1) with P substituted for F.

Two details make the moving width possible. We use the logarithmic lower
inequality of BFI II rather than shrinking a fixed epsilon in Maynard I.
And we replace a *particular* difficult prime by a rough integer **before**
estimating the four-prime corrections. No uniform dependence on a changing
epsilon in Fouvry, Maynard or [LD56](../long-divisors/true-prime.md) is used.

## 1. Inputs and uniform margins

Use the distribution seminorm of LD56 §1 (unit average, no divisor
power at first). Write \(\Psi=1_{P^->X^{.165}}\). LD56 §2 (4) gives
arbitrary log savings for
\(\Psi(3\tau_1-3\tau_2/2+\tau_3/3)\) up to **fixed** exponent
\(.5+\Delta_0\) for some \(\Delta_0>0\). Restrict that conclusion to D;
in particular do **not** replace the small-product threshold in LD56's
proof by a moving one. Its coefficients on squarefree rough lists of
orders 1 through 6 are \(1,0,0,6,36,150\).

We recall the three-axis tests we will use. The convention of
[BFI II p.372, (4.1)](https://gdz.p.sub.uni-goettingen.de/iiif/image/gdz:PPN235181684_0277:00000378/full/1200,/0/default.jpg)
is \(K L' M=X'\asymp X\), with the three integer axes on dyadic
supports, all \(>(X')^\epsilon\), and a sum of absolute errors over
moduli of size Q for the same fixed h. For the following near-boundary
use \(Q\ge X^{.5}L^{-C},\ Q\le D\) with C any fixed constant. Let
\(s=\log_XK,\ t=\log_XL'\), with \(s\le t\). On prime products as
below, if
\[
     .164\le s,\quad .5+2\Delta<s+t\le .5101,                     \tag{4}
\]
then the following fixed-epsilon tests give any log saving:

* \(s\le.23\): [BFI II p.385 Theorem 4](https://gdz.p.sub.uni-goettingen.de/iiif/image/gdz:PPN235181684_0277:00000391/full/1200,/0/default.jpg).
  Besides \(Q(\log X')^{A_0}<KL'\), use
  \(KL'^2Q^2<(X')^2(\log X')^{-A_0}\) and \(K^2(X')^\epsilon<Q\).
  Indeed \(s+2t\le1.0202-.164\), \(2s\le.46\).
* \(s>.23\): [BFI II p.384 Theorem 3](https://gdz.p.sub.uni-goettingen.de/iiif/image/gdz:PPN235181684_0277:00000390/full/1200,/0/default.jpg).
  Besides the same first inequality use
  \(K^2L'^3<QX'(\log X')^{-A_0}\),
  \(K^4L'^2(K+L')<(X')^{2-\epsilon}\).
  Indeed \(2s+3t=3(s+t)-s<1.301\), \(4s+3t\le3.5(s+t)<1.79\).

All uses tolerate \(O(1/L)\) displacements of the exponents in these
tests: the log margin in the common first inequality is
\(L^\tau-O(1)\). Each axis is supported on rough integers of fixed
positive-power roughness and satisfies the divisor bound (BFI II
\(A_2,A_3\)); the \(L'\) axis has the SW property \(A_1\) of
[p.364](https://gdz.p.sub.uni-goettingen.de/iiif/image/gdz:PPN235181684_0277:00000370/full/1200,/0/default.jpg).
For clarity we use full disjoint multiplicative cells of ratio
\(1+L^{-J}\) for the constituent primes, for J sufficiently large
and fixed. Fix all but one prime in \(L'\); the true prime SW theorem,
the trivial bound for moduli beyond a sufficiently large log power, and
removing prime divisors of the extra coprimality integer as in LD56 §2
give absolute SW with any log saving. The norm normalization in \(A_1\)
costs at most a fixed log power: by PNT each such full cell contains
\(\gg p/L^{J+1}\) primes for magnitude p, hence the axis has
\(\ell^2\) norm \(\gg (L')^{1/2}L^{-O_J(1)}\). Small moduli below
\(X^{.5}L^{-C}\) use BFI II p.364 Lemma 1(b) or the SW and large
sieve argument of [P §2.2](../repository/first.md), with C sufficiently
large. If \(s+t>.51\) we may instead use the **fixed-margin**
[LD56 §3](../long-divisors/true-prime.md) placements (Maynard I v2
Prop.8.3 or Lemma 8.6), with parameters fixed once. In particular the
Prop.8.3 placement below has \(s+t\le.61+O(1/L),\ 4s+t\le1.27+O(1/L)\),
\(t\le.445+O(1/L)\).

As in LD56, discard rough repetitions, same-cell primes and cells cut by
a sorting, branch, or product boundary. For each linear comparison first
fix all but one axis with a nonzero coefficient; its multiplicative width
is \(O(L^{-J})\). Integer counting with the remaining harmonic sums
gives \(O(XL^{-J+O(1)})\) rows regardless of the location of the face.
Each row costs at most fixed divisor powers times
\(\tau_2(m-h)+O(L)\) in the seminorm. Cauchy and fixed divisor moments
suffice by choosing J before the savings in the inputs. All cell counts
are polylogarithmic. The same convention applies below to bounded
appointments of distinct primes to named roles. No normal-vector
constant varies with X.

## 2. Four primes and a free factor

Write the four labels \(x\le y\le z\le v\). Leave as \(W_4\) just
the following bounded linear mask:
\[
 x+y+z>.61,\qquad |x+v-.5|\le3\Delta,\qquad y+v\le.5+3\Delta .
\]
We want to subtract 6 on every rough four-prime row outside \(W_4\).
For the moment call a placement a **replacement** when its largest
prime is replaced by a \(\Psi\)-integer of the same magnitude.
Subsequent corrections in §3 are essential.

1. For \(v>.49\) make a replacement with \(K\) the x prime.
   For \(v\le.49,\ x+y+z\le.61\) use \(s=x,t=y+z\). The sum is
   \(\ge.51\), and \(4s+t\le2(s+t)\).
2. In the remaining region \(v<.39+O(1/L)\). If \(x+v>.5+3\Delta\)
   use \(s=x,t=v\) as in LD56 §3 or (4):
   \(x+v\le(1+2v)/3+O(1/L)\), \(4x+v\le(4-v)/3+O(1/L)\).
   If \(x+v<.5-3\Delta\) use \(s=y,t=z\), with sum
   \(>.5+3\Delta\) and \(\le2(1-x)/3+O(1/L)<.557\).
   For this latter placement, above .51 use LD56's Lemma 8.6
   (\(s\le t\le3(s+t)/4\)).
3. Now \(|x+v-.5|\le3\Delta,\ y+v>.5+3\Delta\) off the mask.
   Here \(v\le.335+3\Delta\), \(y\le.25+2\Delta\) eventually.
   With \(K,L'\) the y,v primes, \(y\le.24\) permits BFI II
   Theorem 4 directly: \(2y\le.48,\ y+2v\le.91+6\Delta\).
   If \(y>.24,\ v\le.30\) use BFI II Theorem 3 directly:
   \(2y+3v\le1.40+4\Delta,\ 4y+3v\le1.90+8\Delta\).
   For the final case \(y>.24,\ v>.30\) make a replacement with K
   the y prime.

Here is the proof **for the replaced list**, not for the sought prime
alone. On a fixed box let V denote the integer with label v. Expand
\(\Psi(V)=\sum_{d\mid V,\,P^+(d)\le X^{.165}}\mu(d)\).
Use [LD56 §2](../long-divisors/true-prime.md) with a fixed
\(R_0=X^{.001}\): put \(d=d_0d_1\) according as its primes lie below
or above \(\exp(L/\ell^3)\). As there, the support with \(d_0>R_0\)
is negligible by Rankin (\(\exp(-.001\ell^3+O(\ell))\) before
Cauchy). On \(d_1>R_0\) cut at the first descending prefix \(N'p>R_0\).
Its size is at most \(X^{.165}\) for a singleton, and \(R_0^2\)
otherwise. Group this prefix as the short SW axis and **all** remaining
factors, including the other three original primes, on the other axis.
This is precisely the large branch of LD56 §2 with \(s=1\) on V:
fix a cell for the crossing prime, use the opposite prime-size
restrictions on its two sides, and retain the cutoff \(N'\le R_0<N'p\)
on the first axis. The terminal prime is above \(\exp(L/\ell^3)\),
so the same prefix SW proof works. With \(.001-o(1)\le\nu\le.165+o(1)\)
the Fouvry exponent
\(\min(.5+\nu/2,.625-.75\nu)\) has fixed room (take margin .0001).
For this cut, the magnitude condition on V can either be tested directly
on the product of the two V-components by a finer grid, or, equivalently,
one may grid the components first and test all original linear
comparisons on their summed labels. In the latter convention no
additional fine comparison of V against **every** grid boundary is
made. The first-component cells are retained inside the SW sum, as
they only cut p by an interval for fixed \(N'\). Repetition at the
crossing cell has the same negligible support as in LD56.

For \(d_1\le R_0\), we have \(d\le X^{.002}\). Merge d with the
other two primes on the M axis, keep K as specified, and use
\(V/d\) as the **unrestricted integer interval** on the \(L'\) axis.
Indeed, take full cells for d (with its two internal restrictions),
\(V/d\), and the three primes, testing V by the sum of its two
labels. The free interval gets no primality, sieve or coprimality
constraint. A tiny d, including 1, causes no boundary cost: comparisons
involving d have \(V/d\) as a positive-power pivot. Use **Theorem 5**
of BFI II [p.385](https://gdz.p.sub.uni-goettingen.de/iiif/image/gdz:PPN235181684_0277:00000391/full/1200,/0/default.jpg),
[p.386](https://gdz.p.sub.uni-goettingen.de/iiif/image/gdz:PPN235181684_0277:00000392/full/1200,/0/default.jpg),
with divisor-bounded K and M axes and \(L'\) satisfying their \(A_4\).
For all the required Q its three conditions are
\[
 Q(\log X')^{A_0}<KL',\qquad MK^4 Q<(X')^{2-\epsilon},
 \qquad MK^2 Q^2<(X')^{2-\epsilon}.
\]
Writing \(s=\log_XK,\ t=\log_XL'\), the two placements respectively
have the following bounds for X sufficiently large:
\[
 .164\le s\le.171,\quad t\ge.487;\qquad
 .239\le s\le.251,\quad t\ge.297.
\]
Thus \(s+t>.535,\ 1.5+3s-t\le1.956,\ 2+s-t\le1.954\), with
\(o(1)\) allowed in the last two tests. There are no small-modulus
exceptions to these three inequalities. In particular in neither
replacement is a moving exponent required of Fouvry.

## 3. Corrections, signs and size of the residual

For five labels \(x\le y\le z\le b\le v\) use this disjoint decision tree.

* If \(x+y+z>.5+3\Delta\) take \(x,y+z\), sum \(\le.6+O(1/L)\).
* If \(x+y+z<.5-3\Delta\) take \(b,v\), sum in
  \((.5+3\Delta,.505+O(1/L)]\).
* Otherwise, if \(y+z+b>.5+3\Delta\) take \(y,z+b\).
  Here \(z\le.17+3\Delta,\ b\le.25+2\Delta,\ y\le z\).
  These give sum \(<.60,\ t<.43,\ 4s+t<1.12\) eventually.
* The residual \(W_5\) has \(b-x\le6\Delta\) and its first four
  labels are all \(1/6+O(\Delta)\).

Every successful placement is covered by (4) or the fixed Prop.8.3
conditions. For six labels in increasing order take the last three
(first of these as s) if their sum exceeds \(.5+3\Delta\). Their sum
is \(\le.505+O(1/L)\). Otherwise call this \(W_6\). Subtracting the
sum of the first three shows every label is \(1/6+O(\Delta)\).

A composite V in either replacement adds precisely one or two factors
to the four-prime list, since \(4(.165)>.506\) and \(v\le.505+O(1/L)\).
For \(j=5,6\) let \(a_j\) count the appointments on a j-list producing
such a replacement: choose \(j-3\) primes as V and assign the remaining
three in order, testing **all** original branch conditions. This is a
bounded sum of linear masks. Hence off \(W_j\) we may use the very same
j-list placements to distribute both the ordinary j-list and its
\(a_j\)-weighted version.

More explicitly, subtract 6 times the §2 distributed lists (including
replacements) from the initial coarse divisor combination, then subtract
\((36-6a_5)\) and \((150-6a_6)\) off the respective masks. On all
squarefree rows this gives \(F=P+E\), with
\[
             E=6W_4+(36-6a_5)W_5+(150-6a_6)W_6.                  \tag{5}
\]
Here masks include their exact order and the initial roughness. Repeated
coarse factors in the **final** list can be discarded at power cost
by ordinary counting and divisor moments; individual expansion terms
in §2 that lack the roughness cannot be treated that way. On \(W_5\)
only the first replacement can occur (there cannot be two ungrouped primes
of label \(>.24\)); it must place the largest prime in V. Thus \(a_5\le4\)
there. Always \(a_6\le20\). This proves the asserted pointwise bounds.

Finally \(W_4\) implies \((y-x)+(v-z)\le6\Delta\).
For \(W_4\) the first three labels have \(y=x+O(\Delta)\) and
\(z=.5-x+O(\Delta)\); the other two masks constrain at least three
of their first \(j-1\) labels to intervals of width \(O(\Delta)\).
By the last-prime PNT upper bound and harmonic Mertens on the others
(the \(O(1/L)\) loss is smaller than \(\Delta\)), (2) follows.
We have proved the unit-average version of (1). The change to the
unconditional main term costs \(X^{1-.165+o(1)}\) from shared large
primes. Arbitrary fixed divisor powers follow from Cauchy using the
single-modulus trivial bound and divisor moments, as in LD56 §4.
For (3) apply [LD61 §2](../long-divisors/dispersion.md), (2) there,
to each of the finitely many masks in (5). Its proof uses only fixed
bounds \(X^{.164}\le N\le X^{.251}\) on the smallest prime axis,
fixed many linear faces with fixed normals, and arbitrary log saving
on full internal cells. The moving intercepts make no change to its
boundary count or SW estimate. No estimate uniform in a shrinking
parameter is inferred merely from a fixed-parameter big O.
