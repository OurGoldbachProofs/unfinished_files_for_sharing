# A sharp four-prime obstruction to recombining the smooth switches

**A coefficient theorem, not a negative result on prime gaps.** We work
with identities of logarithmic profiles on squarefree integers. This
diagnoses what [three-switch.md](three-switch.md) buys and what it cannot
buy, even after enlarging the currently paid families. It does not
model the signs of the two shifted weights. In particular it is not an
obstruction to a new estimate on the *total* character sum.

## 1. Free slots in a profile

Write $x=(x_1,\ldots,x_r)$ for the unordered prime logarithms
$\log_t p$, on the positive sum-one simplex. A slot is **free** if a
coefficient may see its total exponent but cannot see the prime
factorization inside it. In a $k$-slot switch sum over **all** assignments
of the $r$ distinct primes to $k$ labelled nonempty free slots and
a possibly empty multiplier. The weight is an arbitrary function of
the $k$ slot totals and the full multiset of exponents assigned to the
multiplier. This allows arbitrary signs and joint, non-product cutoffs.
It includes the squarefree logarithmic profiles of a smooth free
variable times a prime-product coefficient and of (7) in three-switch.
A slot allowed to contain 1 should instead be deleted in each case
where it is empty; the corresponding bound must hold for the resulting
number of nonempty free slots.

For numerical definiteness put
\[
 a=.448,\qquad L_1=.3795,\qquad M_2=.235,\qquad M_3=.0799 .
\]
Give an exponent-profile argument the following **generous formal
class**, regardless of whether every member is analytically paid:
one slot of size $\ge L_1$; two slots with multiplier size $\le M_2$;
three slots with multiplier size $\le M_3$ (sizes in logarithms);
and *any* correction on profiles with a subset sum in $[a,1-a]$.
Fixed parameters shared by all evaluations are harmless. These cutoffs
are not an assertion of available uniform equidistribution: e.g. the
near-half incidence calculation in joint-incidence.md needs a modulus
factorization, and .448 is the limiting endpoint there at $s=.537$.
The class is for the **shape of the identity**, not the theorem about
residues. A coefficient inspecting an actual free argument's prime
factorization, oscillations not admitting a common profile or a different
arithmetic argument is not ruled out.

For a partition $\pi$ of $[r]$, merge each block to a single formal
prime having that block's total exponent; denote the resulting vector
by $x_\pi$. Define
\[
 C_x(F)=\sum_{\pi} \prod_{B\in\pi}
       (-1)^{|B|-1}(|B|-1)!\ F(x_\pi).                                      \tag{1}
\]
Here $F(x_\pi)$ is outside the product. For $P=1_{\{r=1\}}$,
$C_x(P)=(-1)^{r-1}(r-1)!$.

**Annihilation lemma.** Suppose no subset sum of $x$ is in the
near-half band. Suppose for each enabled $k$ there is **no** way
to designate $k$ distinct original atoms as the free slots, one
per slot, leaving the others to the multiplier, and meet that rule.
Then $C_x$ annihilates every switch and every near-half correction.

*Proof.* Coarsening does not create new subset sums. In a $k$-slot
term of (1) assign the **blocks** of $\pi$ to slots and multiplier.
Group first by the original atom sets sent to the slots and by the
full remaining partition on the multiplier. The coefficient is now
fixed and all internal refinements on each free slot are summed.
For a slot containing $b$ original atoms its internal sum is
$\sum_{\sigma\in S_b}\operatorname{sgn}(\sigma)$: a block of size
$j$ is a cycle in $(j-1)!$ ways. It vanishes for $b\ge2$. The only
possibility left would have one atom per slot, contrary to the
hypothesis. This is a finite identity with no analytic premise. $\square$

In particular for $F=P+$ any linear combination of enabled terms,
$C_x(F)=(-1)^{r-1}(r-1)!$. It is fine to add any terms living
strictly above layer $r$. The odd residual on these profiles is
$P-\sum_{s(J)<1/2}(-1)^{|J|}$, with $s(J)=\sum_{i\in J} x_i$;
this is in the class because the complementary free slot exceeds
$1/2$. The convention $P=1$ on primes is important. The restriction
to the unbalanced set in the previous notes does not alter (1)
at our witnesses: an atom $>1-a$ makes both this residual and
the three-slot expression zero (in the residual sum its complementary
subsets cancel, or $r=1$). We do not add a prime indicator in the
actual evaluation on $r\ge2$.

## 2. Exact local completeness of the obstruction

At a fixed atom vector whose subset sums are distinct, consider
**all** its coarsenings, ordered by refinement. The local span of
the permitted corrections is exactly the space of tables $T(\pi)$
with $C_{x_\pi}(T)=0$ for each uncovered $\pi$, where uncovered
means the two hypotheses in the lemma and $T$ on a further
coarsening is read from the same table.

Indeed partition-lattice inversion gives
$T(\rho)=\sum_{\pi\ge\rho} C_{x_\pi}(T)$, by the same signed-cycle
calculation on each block of an interval in the lattice. For a covered
$\pi$, its principal indicator $1_{\rho\le\pi}$ is in the local span.
In the near-half case all $\rho\le\pi$ still have that subset.
Otherwise select the eligible **blocks** of $\pi$ for the free slots.
Require those precise slot totals and require that every remaining
observed prime come from inside one of the remaining blocks.
Distinct subset sums identify all subsets, so the latter is a test
on the multiplier alone. The unique compatible assignment exists
exactly when $\rho\le\pi$. Totals can be selected by disjoint smooth
bumps on the finite list when cutoffs are strict. This local converse
does **not** give simultaneous uniform estimates or a global collection
of switches for all $x$.

## 3. A positive-volume obstruction already at four factors

Sort $x_1\le x_2\le x_3\le x_4$ and ignore equality faces. Consider
either of the following regions:
\[
\begin{array}{ll}
 S: & x_1>M_3,\quad x_1+x_4<a,\\
 T: & x_4<L_1,\quad x_2+x_3<a .
\end{array}                                                                 \tag{2}
\]
They are disjoint. In $S$, $x_4<a-M_3<L_1$ and
$x_1+x_2>1-2a+2M_3>M_2$. In $T$, $x_1>1-L_1-a>M_3$ and
$x_1+x_2>2(1-L_1-a)>M_2$. Exactly three pairs have sum below
$a$, namely the star through $1$ in $S$, the triangle among
$1,2,3$ in $T$; the others exceed $1-a$. These are all the
uncovered four-factor profiles up to faces: either $x_1+x_4<a$
or its complement $x_2+x_3<a$, and all the singleton bounds are
necessary. Interior examples are $(.100,.285,.302,.313)$ and
$(.221,.222,.223,.334)$.

Let the residual $F=P+$ corrections be zero on primes and
semiprimes. Then on both regions (1) **forces**
\[
                 F_4(x)-\sum_{i<j} F_3(x_{ij})=-6,                            \tag{3}
\]
where $x_{ij}$ merges precisely $i,j$. In particular, removing the
three-prime term forces the weight **$-6$**, not zero, on the
entire two open regions. Conversely the three-free switch really
attains $-6$: there $m=1$, there are three eligible pairs, and
each gives two after the six orders and the factor $1/3$.
If triples with a prime exponent $>1-a$ vanish, just three terms
of the sum in (3) can be nonzero; the minimum possible maximum
absolute size on these triples and quadruples is exactly $3/2$.
Indeed (3) gives the lower bound; the odd residual minus $Z/4$
gives $3/2$ on each eligible triple, $-3/2$ on the four-prime region.
This minimax statement is deliberately restricted to these strata.


## 4. A quantitative burden, before the shifted factors

Let $d\nu_j=dx_1\cdots dx_{j-1}/\prod_{i=1}^j x_i$ on the ordered
sum-one simplex, and $B_j=\int |F_j|\,d\nu_j$.
The ordinary ordered coordinate volume of $S\cup T$ is
\[
 V_4=\frac{(3a-1-2M_3)^3+(3a-2+2L_1)^3}{72}
      =\frac{229455209}{2250000000000}.
\]
For $S$ fix $x_1=u$. The other three have deficits from $a-u$
summing to $3a-1-2u$; each is automatically larger than $u$ in
the original variables since $1-2a>0$. The ordered area is
$(3a-1-2u)^2/12$. For $T$ fix $x_4=w$ and take the excesses of
the others above $1-w-a$. They sum to $3a-2+2w$ and in the original
variables are automatically below $w$. Integrate the analogous
area over the positive range. These coordinates have unit absolute
Jacobian. By AM–GM,
\[
 6\,\nu_4(S\cup T) \ge 6\cdot4^4 V_4 > .15664 .
\]

There is also a tradeoff without requiring exact removal of the
triples:
\[
                  B_4+3.47 B_3>.15664 .                                     \tag{4}
\]
To see this, integrate (3) in absolute value. In the sum over the
six possible merged pairs, change variables to the sorted triple,
choose which of its three entries $w$ to split, and split it as
$v,w-v$ with $M_3<v<w/2$. Sorting after splitting is piecewise
a permutation, and each original marked pair is counted once up to
null sets. Relative to $d\nu_3$ the split integral costs at most
\[
  \int_{M_3}^{w/2}\frac{w\,dv}{v(w-v)}
         =\log\frac{w-M_3}{M_3}\qquad (w>2M_3)
\]
and zero otherwise. With $k$ eligible entries the sum is at most
$k\log((1/k-M_3)/M_3)<3.47$ for $1\le k\le3$, by concavity.
All integrals may be restricted on the right to triples with
entries $>M_3$, and on the left to the four-prime regions.

This has a concrete counting interpretation for fixed, bounded,
piecewise continuous profiles on the indicated compact sets (null
boundaries). The mass $B_j$ there is the limit of
\[
 \frac{1}{X}\sum_{\substack{X<t\le 2X,\ \mu^2(t)=1\\
        \Omega(t)=j,\ x(t)\ {\rm in\ the\ region}}}
                (\log t)|F_j(x(t))|.
\]
Indeed for any compact interior box with the last exponent bounded
away from zero, fix the first $j-1$ prime factors, apply the prime
number theorem on the last dyadic interval, and use the reciprocal
prime sums on the first $j-1$ factors. The dyadic intervals contribute
$X$ divided by their product; the last logarithm divided by $\log X$
tends uniformly to $1-\sum_{i<j}\log_X p_i$. Inner and outer boxes
give the claimed formula, since all exponent changes from using
$\log t$ are $O(1/\log X)$. Ordering faces and repeats have negligible
mass. This also explains why testing formal mergers is not just
testing isolated coincidence points: each merger map is piecewise
linear of full target dimension, so identities a.e. in each simplex
give (3) a.e.

But (4) is **not a lower bound** for an error, for the absolute
mixed physical product, or for its square factors. The wheel, the
shifted CRT tests and the signed product $H_i^\star J_i^\star$
have *not* been inserted here. In particular .15664 and the
.00012738 budget in three-switch are not in comparable units.

## 5. The next forced tradeoff

Even granting four free slots with multiplier exponent $\le.0799$,
the region $x_4+x_5<a$ on ordered five-prime profiles remains
uncovered. Each singleton is $>1-2a=.104$; the largest is
$<(4a-1)/3<L_1$. The smallest pair is at least $1-3a/2>M_2$
because the largest three sum to at most $3a/2$. All pairs have
sum $<a$ and all triples $>1-a$. When primes, semiprimes and
profiles containing an entry $>1-a$ have vanished,
\[
 F_5-\sum_{\text{10 single mergers}}F_4
        +\sum_{\text{15 pair, pair, singleton mergers}} F_3=24 .             \tag{5}
\]
The other triple coarsenings have a block of size three and hence
a giant entry. On this region the odd residual has
$(F_3,F_4,F_5)=(2,0,-6)$ for the displayed mergers. Subtracting
$Z$ makes this $(0,-6,-36)$: the new three-slot term at five is
$15\cdot 2=30$. Thus even a switch attaining the sharp answer on
the four-prime witness can be significantly more expensive one
layer up. It is wrong to import a price for the old fifth layer.

If every lower layer were killed by the enlarged class then (5)
would force $F_5=24$ on this region. Its ordered volume equals
$V_5=(5a/2-1)^4/1080$. Indeed fix $x_5=w$, so that all other
variables are bounded by $\min(w,a-w)$ and their deficits from
this bound sum to $D=5w-1$ for $w\le a/2$, $D=4a-1-3w$ otherwise.
Whenever $D>0$ the lower bound on each coordinate is automatic.
Integrate $D^3/(3!\,4!)$. The resulting lower absolute coefficient
mass is at least $24\cdot 5^5 V_5=.0144$, again before shifted
weights.

More generally if $r=5,7,9$ there is an open set near the equal
profile on which no near-half test fires, since
$\lfloor r/2\rfloor/r<a$. Even allowing each additional number
$4\le k<r$ of free slots with multiplier cap .0799, all these
profiles are uncovered. The values forced after zeroing every
lower layer would be $24,720,40320$, respectively. They do **not**
assert large errors for the existing residual, whose lower layers
are nonzero.

## 6. Scope and reproducibility

Run **py -3 -B profile_dual.py**. It checks all 15 or 52 partitions
on each representative witness and groups the actual slot assignments
by their multiplier partition and slot atom sets to verify the
coefficient cancellation, not just a single test function. It also
checks the exact volumes and the total absolute cycle coefficients
through 21,147 partitions at order nine. The code is a finite
cross-check; the continuum assertions use the proofs above.

The next analytic directions are to control signed sums on these
regions, prove new estimates allowing more than this profile class,
or use an inequality rather than a pointwise identity. In particular
the obstruction does not rule out any of those directions or a
change of the underlying 37-dimensional vector.
