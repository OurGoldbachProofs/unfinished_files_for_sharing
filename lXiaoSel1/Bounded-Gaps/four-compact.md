# Four-level compact representative and the sparse-frequency fourth moment

**Internal argument to review.** This supersedes [smooth-residual.md](smooth-residual.md) for the prime-factor support and reduces the expansion from 18 levels to four. The inputs are energy.md §1, energy-sharp.md §1 and kl2-hb.md §§2–5. No incomplete fourth moment of Kloosterman sums or new prime-distribution assumption is used. We do not bound the discrepancies at the end of this reduction.

## 1. A dual use of the same elementary rational energy

Use the notation of [energy.md](energy.md) (1), but suppose the coefficients factor as $A_Q(m)B_Q(n,h)$, and $NZ=o(R)$. Then
\[
  \sum_{Q\in\mathcal Q}|S_Q|
   \ll X^{o(1)} RMNZ\left(\frac{1+R/M^2}{NZ}\right)^{1/4}.                       \tag{1}
\]
Indeed let $F_Q(y)=\sum_{m\asymp M,(m,Q)=1}A_Q(m)e_Q(y\bar m)$. Orthogonality and energy.md §1 with all four numerators one give
\[
 \sum_{Q,y}|F_Q(y)|^4\ll X^{o(1)} R(M^4+R M^2).
\]
The fourth power counts quadruples after taking absolute values of their coefficients; each modulus may use its own coefficients. For fixed $Q$, the multiplicity $r_Q(y)$ of $y\equiv a_Q h\bar n\bmod Q$ for $n\asymp N$, $(n,Q)=1$, $1\le h\le Z$ has $\sum_y r_Q(y)^2\ll NZ X^{o(1)}$. In fact a collision gives $h n'=h' n$ as integers since the determinant is $o(R)$, and there are $O(NZ)$ possible common products with at most a divisor power preimages each. Use Hölder:
\[
 \sum_{Q,y}r_Q(y)|F_Q(y)|
 \le (\sum r_Q)^{1/2}(\sum r_Q^2)^{1/4}(\sum |F_Q|^4)^{1/4}.
\]
This proves (1), including nonunit $h$. The coefficient separation is essential. A frequency weight $c_Q(h)$ times independent factors of $m,n$ works both here and in energy-sharp.md (2).

## 2. One large smooth argument and many small factors

Set
\[
 L=X^{.4635},\quad z=X^{.251},\quad Y=X^{.235}.
\]
Consider any of the first four uncut Heath–Brown terms in smooth-residual.md §2 with this $z$ (that is, $d_i\le z$, and at this stage **no** pair tests or smooth upper cutoffs). Multiply by a smooth cutoff $\chi(\ell/L)$ on one of the free arguments $\ell$, where $\chi$ vanishes up to 1 and equals one above 2. We claim the weighted modulus discrepancy of each such term has arbitrary log saving on the actual mixed support.

As in kl2-hb.md §5, smooth the outer $t$ interval, restore the endpoints by divisor counting, and separate that outer variable by low-frequency Mellin inversion. Use smooth dyadic partitions on each free argument and ordinary dyadic blocks on the Möbius variables. Retain only blocks intersecting the original smooth supports. The product of the remaining arguments has scale $X^D$, $D\le.5365+o(1)$, and the free variable $\ell$ has scale $T\asymp X^{1-D}$. Any logarithm may remain in its original factor. All scale comparisons below admit vanishing dyadic errors.

If $D\le.459$ use the floor estimate of kl1-mobius.md §2, by partial summation on the smooth free weight, with total exponent at most $.99892$. Otherwise put $\nu=.15$ for $D\le.48$ and $\nu=.16$ for $D>.48$. Partition the remaining dyadic arguments into two groups with both log scales at least $\nu$, whenever possible. This is a **block selection**, not a restriction depending jointly on the integer values.

If such a partition is impossible then one argument has exponent $>D-\nu$. Indeed a single one in $[\nu,D-\nu]$ would suffice. If all are below $\nu$, first crossing $\nu$ gives a group below $2\nu\le D-\nu$ since $D\ge3\nu$. A giant argument must be free because $D-\nu>.251$. In this case we have two free arguments, with complementary multiplier at most $X^{.16+o(1)}$, so the proof of kl2-hb.md §§2–5 applies. Its smooth weights are permitted here and the multiplier is divisor bounded. Dyadic blocks whose scales just touch an endpoint can equally be assigned with $o(1)$ slack or treated by the same strict exponent margins.

For the other blocks write $v\le D-v$ for the group exponents. The coefficients of each grouped product are bounded by fixed divisor and log powers; the groups are independent. Poisson summation on $\ell$ gives exactly the oscillatory term and the Ramanujan mean of kl1-mobius.md (3), with the multiplier replaced by this factored coefficient. The mean is negligible by the same divisor sum. Write $Q\asymp R=X^s$, $H=Q/T$, $\delta=s+D-1$ and take the common upper limit $Z\asymp X^{\delta+\varepsilon}$ in each nonempty dyadic block as in energy-sharp.md. Negative frequencies are separate. The phase coefficients factor into three independent pieces indexed by the two groups and by $h$; $H^{-1}$ costs $O(X^{-\delta})$ in the modulus sum.

* If $\nu\le v\le.2295$, take $M=X^v$, $N=X^{D-v}$ and apply energy-sharp.md (2). Its conditions $N\ll R$ and $Z^3\le M^2$ follow from $D-\nu<.4999$ and $3\delta<2\nu$. The powers are
\[
  s+3D/4+v/4,\qquad (3s+D+2-v)/4 .
\]
Across both ranges of $D$ they are at most $.99967$ and $.999065$.
* If $.2295\le v\le D/2$, **swap** the group labels, taking $M=X^{D-v}$, $N=X^v$, and apply (1). Now $NZ=o(R)$ since $v+\delta\le.34467<.4999$. The powers are
\[
 s+D-\frac{v+\delta}{4},\qquad \frac{4s+D+1+v}{4} .
\]
They are at most $.99994$ and $.9911075$, respectively.

The usual $O(\varepsilon)+o(1)$ losses are absorbed by sufficiently small fixed $\varepsilon$. The number of dyadic blocks grows by a fixed log power only. This proves the claim for each selected $\ell$.

## 3. New representative

Define $F_4$ by (1) of smooth-residual.md, now with **$k=4$, $z=X^{.251}$, $L=X^{.4635}$** and the same $Y=X^{.235}$. The uncut identity holds through $2X$ because $z^4=X^{1.004}>2X$. Each single high cutoff is paid by §2. Two simultaneous high cutoffs have complementary product $\le 2X^{.073}<Y$ and follow from kl2-hb.md; three are impossible. After restoring the four terms with upper cutoffs, the same pair test as in smooth-residual.md applies: two distinct failed pairs would force either four factors of product $>X^{1.53}$ or three of product $>X^{1.0665}/2$. The coefficient at a failed pair is unchanged on the other variables and is bounded by a divisor power times a logarithm. We conclude
\[
 \sum_Q\tau(Q)^C\max_{(a,Q)=1}|\Delta_Q(\Lambda-F_4;a)|
  \ll_{J,C,w} X(\log X)^{-J}.                                                    \tag{2}
\]
Every surviving integer has
\[
        P_1(t)<2X^{.4635},\qquad P_1(t)P_2(t)<2X^{.765}.                           \tag{3}
\]
For the pair condition use $.251+.4635<.765$, and otherwise argue as in smooth-residual.md §3. These are support conditions for **$F_4$**, not for the primes, and no pointwise ordering of $F_4$ and $\Lambda$ is claimed. In particular the coprime mean in $\Delta$ must use the matching sequence. The final test is trial37.md (9) with $\Delta_Q(F_4;a)$; its strict signed inequality is still open.

Run **py -3 -B four_compact_check.py** for rational bounds, greedy and frequency checks; energy_sharp_check.py and energy_check.py provide the denominator tests. No numerical calculation certifies the analytic inputs.
