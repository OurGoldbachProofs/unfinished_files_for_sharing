# R15 | An absolute upper estimate at .265 from the overshoot of three or more marks

[Notation, inputs and lower estimate](two-mark-gate.md). Take \(\alpha=.154,\ b=.260,\ a=.265\); here b denotes the upper marked endpoint, not the lower BFI cutoff used in the other note. Put
\(k(m)=\#\{q\mid m:q\text{ prime},\ X^\alpha<q\le X^b\}\)
on \(T_\alpha\). Repetitions of the same prime count once. On that population take \(M=H^{-1}\sum k\) and \(E=H^{-1}\sum(k-2)_+\). Pointwise \(1_{k>0}\ge(k-(k-2)_+)/2\), so
\[
  D_a/H\le T_a/H\le T_\alpha/H-M/2+E/2.                     \tag{1}
\]
There is no cancellation assumption. Every label lies below \(X^a\).

## Total and marked populations

[R5 prime transfer §§2–4](../../round05/repository/prime-support-transfer.md), now with \(3<.6/\alpha<4\), gives
\[
 \limsup T_\alpha/H\le U=\frac{10}{3}\left(1+
        \int_0^{.6/\alpha-3}\frac{\log(1+s)}{2+s}\,ds\right).
\]
For a marked prime of exponent v define
\[
 t(v)=
 \begin{cases}.6-v & v\le.2,\\
 \min((1-v)/2,1-5v/2) & .2<v\le b.
 \end{cases}
\]
The weighted count has
\[
 \liminf M\ge \int_\alpha^b \frac{2}{v\,t(v)}
                       \log\frac{t(v)-\alpha}{\alpha}\,dv .
\]
For \(v<.2\) this is [R5 §5](../../round05/repository/prime-support-transfer.md) with h sieved only through \(X^\alpha\), not through q. All lower Rosser large primes are smaller than the tag q, and \(q^3<X^{.6-O(\delta)}\) after a tiny endpoint trim. Inserting q first shifts the even cubic tests to the required odd tests. For \(.2<v\le b\) use the [detached lower variant](../../round05/sieve/r5-detached-mark.md): the negative large tuple is binary-greedy since \(2\alpha<t(v)\); give q to the second slot, as \(t(v)\ge.35>1/3\). The other two constraints are \(2t+v\le1\) and \(2t+5v\le2\). The output is a genuine prime, with fixed shift \(+2\) in the distribution input. The same small-prime lower combination as before applies. Throughout \(2<t(v)/\alpha<4\), so the lower term has the displayed form. Use compact subcells first, then take the omitted widths to zero. The mark need **not** be least, which is why the overcount in (1) has to be bounded.

## Charging the multiple counts in E

The number of inputs with a repeated factor is \(O(X^{1-\alpha})\), negligible since the multiplicities here are bounded. For \(k\ge3\) select an unordered triple of marks and charge it \((k-2)/\binom{k}3=6/(k(k-1))\). It cannot exhaust m since \(3b<1\). At most three further prime factors occur since \(7\alpha>1\). Use [R2 §2–5 product upper sieve](../../round02/repository/pascadi-upper.md) on each resulting ordered box, with coefficient \(10/3\). This extension from .156 to .154 makes no difference to the proof: all axes have a fixed positive exponent, there are at most six factors, the least axis is a true prime of exponent at most \(1/4+o(1)\), admissible for the three-group placement, and the other axes, ordered in disjoint cells, have a 1-bounded product coefficient. Boxes meeting collisions of two equal-sized axes are negligible by the fine prime partition in that argument. Encode a selected triple by its positions among the sorted factors; different choices are counted with precisely the stated charge. Mertens on all but the last prime and the PNT on the last give the ordinary reciprocal-exponent simplex density, with no extra log of X in the exponent measure; the product upper sieve supplies the other inverse log. Refine fixed integration cells only after taking the distribution limits.

Write \(s=1-u-v-w\) for the sum of the remaining exponents after three selected labels \(u,v,w\). It ranges over \([.22,.538]\). The result is
\[
 \limsup E\le \frac{10}{18}\int_{[\alpha,b]^3}
 \frac{F_1(s)+F_2(s)+F_3(s)}{uvw}\,du\,dv\,dw .             \tag{2}
\]
The divisor 6 is for the unordered **chosen** triple. The density factors for the leftover axes include their own sorting:
* \(F_1(s)=s^{-1}(1_{s>b}+\tfrac12 1_{s\le b})\), according as 3 or 4 labels occur.
* Set \(J_s(c,d)=0\) for \(d\le c\) and otherwise \(s^{-1}\log(d(s-c)/(c(s-d)))\). The smaller of two remaining axes is integrated up to \(s/2\). Their charge is .3 if both are marks, .5 if just one, 1 otherwise. Thus \(F_2=0\) below \(2\alpha\), and elsewhere
\[
 F_2=.3J_s(\alpha,s/2)+.2J_s(\alpha,\min(s-b,s/2))
                        +.5J_s(b,s/2).
\]
* For three remaining axes at least two are marked, since \(s<\alpha+2b\); all three must be marked when \(s\le2\alpha+b\). Use \(F_3=0\) below \(3\alpha\) and otherwise the upper bound
\[
 F_3=\left(.2+.1\,1_{s>2\alpha+b}\right)
               \frac{(s-3\alpha)^2}{12\alpha^2(s-2\alpha)}.
\]
Indeed the product of three positive exponents with sum s and lower bound \(\alpha\) is minimized at the vertex \((\alpha,\alpha,s-2\alpha)\); the triangle has area \((s-3\alpha)^2/2\) in free coordinates and its ordered portion is 1/6.

## Directed computation and limitation

Run [parity_budget.py](parity_budget.py) with assertions enabled. The U integral uses the upper logarithm at each right endpoint and the left denominator. In M use the lower logarithm at the minimal t and the maximum v and t in the denominator. For (2) a convolution of the three lists of upper harmonic cell masses enumerates exactly the equal sums of their indices, with each rounding upward. For \(s\in[l,h]\), use h in end limits or positive numerator factors, l in positive denominators, except \(s-2\alpha\) in the last branch uses \(\max(l,3\alpha)-2\alpha\). All logarithms have directed atanh bounds as in the companion note. Outputs, rounded out:
\[
 U<3.745996,\quad \liminf M>1.233344,\quad
 \limsup E<.235212,\quad
 \limsup T_a/H<3.24693.
\]
The last comparison uses unrounded integers. This improves the direct \(10/3\) upper on the same rough cutoff: one can always enlarge to \(T_{.2}\) and take the limiting upper level .6 there. It **does not** justify \(D_a\le.20T_a\) or an upper \(D_a/H<.162\). If only the derived absolute bound is used, the numerical distance to the latter sufficient threshold is still about 3.085 H. Neither this difference nor the relative reduction is a prediction for actual twin counts.
