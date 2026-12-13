# Independent endpoint arithmetic: Song–Yue 168 v1 and the 36-coordinate obstruction

**Scope.** External preprint claim, not our theorem. I checked provenance, printed
terminal scalar arithmetic and the terminal tuple. I did **not** regenerate the
upstream optimization tables, reconstruct all arithmetic inputs, or verify the
300-page proof. No conclusion of unconditional validation or priority.

## Provenance

Zhao Song and Song Yue, [Bounded Gaps Between Primes: An Upper Bound of 168](https://hexagonmath.org/2612.01611v1),
Hexagon 2612.01611v1 (posted 13 December 2026, title page dated 11 December).
This is a **Hexagon** identifier, not arXiv with the same number.

* [PDF](https://hexagonmath.org/pdf/2612.01611v1#page=298) saved as
  source/hex2612.01611v1.pdf, SHA256
  3ef871ff838c3c91647db86d3b13a6111ee34c136e9f6713acf2084729a2f729.
* [Source](https://hexagonmath.org/src/2612.01611v1) saved as
  source/hex2612.01611v1.zip, SHA256
  e2e55313327e19b2e092f7c57fc8b3d168358e00695567aed147e492d5a63da2.
  All line references below are raw, one-based, in 40_proof.tex unless
  otherwise indicated. audit168.py checks these source bytes,
  reads only the TeX as data and uses rational arithmetic; run py -3 -B audit168.py.

## What the terminal claim uses

Lines 6099–6123 claim two hits in some translate by an integer in $[x,2x)$
for every fixed admissible 37-tuple and every sufficiently large $x$.
Lines 6124–6149 deduce $H_1\le168$ using the listed shifts. All 12 omitted
residues at primes through 37 and the diameter check; larger primes are
automatic. The first prime's immediate successor is no farther than the
second hit; this argument does not require that the hits be consecutive.
The only pair beyond 166 is $(0,168)$; beyond 162 there are two, also
$(2,168)$. Separately, diameters.py gives $D(37)=168$ and
$D(36)=162$. The latter alone supplies no two-hit theorem.

The actual threshold in the terminal proof uses profile A. The separate
statement at 6153–6199 uses $B'$. Write $m_*$ for initial mass, $S$ for short
credit, $C$ for debit and $R$ for recovery. The following are **alternative**
bounds $P>m_*+S-C+R$ (or a dilated comparison), not additive.

|profile|pre-recovery|five tests|all reported indices|
|---|---:|---:|---:|
|A, 5893–5954|.99839587014872031|1.00001798563341898|1.00028015252753465|
|$B'$, 6153–6199|.99839729210577647|1.00014608873881195|1.00043690624622275|

Using only the grouped displayed integers gives the scores
$1.00001798563341890,1.00028015252753456$ and
$1.00014608873881189,1.00043690624622268$, respectively. All four still
clear 1. The script also checks the stricter printed pre-grouping totals for
consistency with grouped floor/ceiling losses, the two ratio comparisons
and the A trials at $.92,.90$ (5976–6013). Consistency does not independently
verify the finer underlying totals. In particular the four respective
products of budget floors with quoted ratio ceilings exceed the loss
ceilings by the stated positive rational margins.

## What does *not* transfer to 36 shifts

By 10_preli.tex:7–20, 30_proof.tex:33–43 and the size support, each full
coordinate may be restricted to $|X|\le1$ with cap $\zeta=1$; it then has
mass 1 (the Dickman density is 1 there). Extend the symmetric root by zero
off its support. On this product let $P_i$ integrate coordinate $i$ and
extend the result constantly in that coordinate. These are commuting
orthogonal projections. With $\rho=.296$, $\mathcal T=\rho\sum_{i=1}^{37}P_i$,
$I=\|F\|^2$, the **full harmonic** score is
$G=\langle\mathcal T F,F\rangle/I$. All shifts have equal harmonic entries.

1. Keeping this root and deleting one detection gives exactly $36G/37$ in
   harmonic credit, below $.997913327$ for A (2408–2419) and $.998557628$
   for $B'$ (4356–4371), even with **no** comparison losses. Even scaling
   the printed $B'$ lower guarantee by $36/37$ leaves only $.973398071$
   rounded up; this latter calculation is a diagnostic, not a true score
   bound after deleting an arbitrary shift. A new root or comparison is
   needed, not simply a smaller tuple.
2. On the joint eigenspace with $j$ surviving projectors,
   $j(j-1)-6(j-2)=(j-3)(j-4)\ge0$. Symmetry then gives each $i\ne j$
   \[
    \frac{\rho^2\|P_iP_jF\|^2}{I}
     =\frac{\|\mathcal TF\|^2/I-\rho G}{37\cdot36}
     \ge\frac{6\rho(G-2\rho)}{37\cdot36}.
   \]
   The lower bounds are $.00057817752213386$ and $.00057906045190165$.
   A direct [triangle price](endpoint-price.md), equation (1), would cost
   at least $.00462542017707091$ or $.00463248361521324$ even for **one**
   long pair. This already exceeds the published guaranteed surplus,
   including $.00043690624622275$ for $B'$. No direct triangle substitution
   using just those credits works. This is a lower bound on a particular
   upper-bound functional, **not** on actual weighted prime-pair counts.

An asymmetric endpoint profile, a different price or a genuine reoptimization
in dimension 36 remains possible. Nothing here rules out such improvements.

## Comparison to the local work

Here $\rho=.296$, grid $8192$, caps $.0985,.1303,.1705$, whereas the
main local trial used $.287$. For groups $r+s\le6$ the external refined
prefix at 4030–4051 uses $T=.529906$, $a=.419664$, $c=.4196645$,
$\delta=.000011$, order three on the retained product and two on the
whole; its sixth-moment target is $.26174$, $0\le t\le.129497$.
At 5706–5713 the five rough tests use $N=19,36,54,64,75$,
$b_N=.155,.150,.145,.140,.135$, and
$T=C^*_{0s}+Nh$, $a=\max(.419664+4Nh,.413520+7Nh)$,
$h=.296/8192$, $I_0=.365$, with density order/gap depending on group.
At 5877–5890 the interval variables are projected onto nested
mean-zero spaces; their orthogonal differences justify recovering the
squares once. This is not an estimate for every signed three-prime
discrepancy in [pivot-long.md](pivot-long.md). The external scores cannot
be added to the local credits, nor do they prove the local open inequality.
