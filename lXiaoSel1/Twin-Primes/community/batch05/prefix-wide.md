# PC extension · Two wider bands with a reduced detached level

**Supplement to [the ordinary ordered debit](prefix-debit.md), not a new community question.** Use the same V, H, E, brackets, two shift orientations and order of limits. We claim
\[
\begin{array}{c|cc}
 (a,b)&(.140,.280)&(.144,.272)\\\hline
 \limsup [E,E]\le &.030719480310&.019955259905 .
\end{array}                                                               \tag{1}
\]
These are upper bounds on a true overlap. Neither supplies the first moment of any weighted sieve or a substitute for its support proof.

## 1. The new price

Keep [PC](prefix-cover.md) with the same \(B(i)=i(i-1)/12\), now up to seven entries. At seven the prices in twelfths are \(0,2,4,6,8,10,0\), since the cap 30 is already attained at six. For selected output marks of exponents \(a<x<y<u\le b\) below the specified true input mark u, **replace** the old t throughout (3) of [the calculation](prefix-debit.md) by
\[
 t(y)=\begin{cases}.6-y& y\le.2,\\
             \min((1-y)/2,1-5y/2)&y>.2.\end{cases}
\]
In particular this is *not* the former maximum with \(.6-y\) when \(y>4/15\): \(2(.6-y)+5y=1.2+3y>2\). At .280 the old maximum would give an unjustified overlap figure .030623431516. It is not used.

[The two-label argument](../../round25/repository/ordered-overlap.md#2-two-label-distribution-with-an-input-axis-above-both-labels) applies after these specific changes:

1. For \(y<.2\) the ordered tagged pair still prefixes the residual upper list since \(3y<.6\). The input axis \(u\le .280<1/3\) is admissible for the same positive support.
2. For \(y>.2\) put y in slot 2 and x directly in slot 1. The limiting remaining capacities are \(u-x,t(y)-u\), with the first reserved away from zero on interior cells. We have \(2t+y\le1,\ 2t+5y\le2\). Since u itself is a specified genuine mark at most b, the second capacity is bounded below by \(1-7b/2\), i.e. .020 and .048 respectively. There is no need for \(t>1/3\) in this **specific transfer**. It would be wrong to infer from this calculation that an arbitrary or a doubly long input has such an axis.
3. Thus \(.020\le D=t(y)-x\le.320\). Use the residual upper cutoff just below \(\min(a,D/2)\). The limiting ratio is in \([2,16/7]\) and the cost is \(2/D\). Both marked labels exceed every prime in the residual list. This is the square-prefix split in slots one and three as in the original argument, with the same strict fixed interior plus presieve reserve, Fourier separation and bounded multiplicities.
4. The thin costs \(u-x<\varepsilon\) or \(|y-.2|<\varepsilon\) require only one output mark y in an interval of length \(O(\varepsilon)\) for each fixed input cell (choose the input mesh finer than this width). Retain the mark in slot 2, put \(t'=\min(.4,(1-y)/2,1-5y/2)\) in the other slots combined, and upper-sieve its cofactor through a, with fixed slack. Then \(.300\le t'\le.400,\ t'-u\ge .020,\ 2<t'/a<3\). The cap .4 matters: the uncapped choice could reach .430 for \(a=.140\), outside this simple upper profile. This pays the discarded strips by \(O(\varepsilon)\) with bounded multiplicity, at most seven choices before the finite price sum. Ordered-cell boundaries may as before be covered from outside. Repeated factors are negligible since \(a>0\).

## 2. Directed arithmetic

The three-band recurrence (4) of [the original calculation](prefix-debit.md) now runs through length seven; \(8a>1,\ 3b<1,\ 3a+3b>1\) permit the same cap of two factors above b when at least three marks occur. Taking these predecessors suffices also for the intermediate densities. If \(k\le2\) the final price vanishes. Cells and powers of ten are unchanged. On each integration cell t is still nonincreasing, \(t-y\) is positive and decreases, and the same outward rule applies. Where the logarithm ratio exceeds two, repeated reduction by factors of two is used until the atanh argument is at most \(1/3\).

Run prefix-wide.py, SHA256 beginning B6AC3B9E, using Python 3 with NumPy and assertions. Output gives (1) in the first column, with maximum-only prices .039179372237 and .025170199092 for comparison on the same mesh. Nothing in the computation credits the invalid maximum level. The bounds in (1) are alternative inputs to the single adverse term, not additive credits.
