# R38 · A dichotomy between twins and genuine rectangular arrays of primes

**Scope.** This paper argument uses the analytic inputs of [rough-302](../lead/rough-302.md) and [R28 triple](../../round28/lead/triple.md), with no assumed sign estimate, no Hughes input and no model for the two shifts. Neither branch is excluded. The arrays concern actual primes of the form \(pq+h\), not \(pq\) prime and not a twin-prime theorem.

## 1. Statement, including the quantifiers

Write \(L=\log X,\ \ell=\log L,\ H=2\prod_{p>2}(1-(p-1)^{-2})X/L^2\), and let \(B\) be the number of pairs \(n,n+2\) both prime with \(X<n\le2X\). For **every sufficiently large X**, either

* \(B>.01 H\); or
* for **each** \(h=2,-2\) and **each** of the first two rows of the table below the graph and rectangle conclusions hold.

The last row is a further dichotomy with the smaller first-branch threshold \(B>.0001H\). The alternatives need not be exclusive. A different graph and different rectangles may be obtained for each sign and each row.

| \(\alpha\) | threshold \(b=B_{\rm cut}/H\) | minimum degree factor \(\tau\) | retained edges / H \(>\) | mass per side \(>\) | dyad price u | number of good dyads / L \(>\) |
|---:|---:|---:|---:|---:|---:|---:|
| .265 | .01 | .2 | .168 | .042 | .1 | .009 |
| .300 | .01 | .005 | .0129 | .0032 | .01 | .00074 |
| .302 | .0001 | .00005 | .00011 | .000028 | .0001 | .000006 |

Take the bipartite graph with prime vertices
\[
 X^\alpha<p\le\sqrt X,\qquad \sqrt X<q\le 2X^{1-\alpha},
\]
and edges \(X<pq\le2X,\ pq+h\) prime. The graph conclusion is that an induced subgraph retains the stated number of edges and has, **at every retained vertex on either side**, degree at least \(\tau H\,w(t)\), where
\[
 w(t)=\frac1{t(1-\log_X t)}.
\]
The mass on a side is the sum of \(w(t)\) there. A good dyad is a distinct interval \(P<p\le2P\), \(P=2^j\), with at least \(uH/L\) retained edges, restricting p throughout to the displayed allowed range.

**In every good dyad** there are
\[
 r=\left\lfloor .49\,L/\ell\right\rfloor
\]
distinct p and at least \(\lceil X^{.005}\rceil\) distinct q such that **every** \(p_iq_j+h\) is prime, with \(X<p_iq_j\le2X\). The output primes in this array are all distinct. In particular these are full rectangular arrays, not a list of pairs in which both coordinates vary arbitrarily. If there were only finitely many twins, the arrays in *all three rows* would be forced on every sufficiently large scale. The proof does not imply their impossibility.

## 2. A bound uniform on either selected side

For an arbitrary, possibly data-dependent subset U of the vertices on just **one** side, the number of edges incident to U, in units of H, is at most
\[
                   4\sum_{t\in U}w(t)+o(1),                      \tag{1}
\]
uniformly in U. Only one side is selected here. In particular, (1) is applicable to a set defined by a long iterative pruning algorithm.

To verify (1), use the ordinary product BV argument in [R17 §2](../../round17/lead/polylog-dilations.md). One input axis is a prime with the arbitrary selection, the other is an unselected prime in an interval. Either assignment works. Both variables have scales at least \(X^{\alpha}/2\) up to a harmless absolute factor. On rectangles with \(MN\asymp X\), for a modulus fk and nonprincipal primitive conductor \(f\asymp F>L^J\), impose coprimality with k on both axes. Orthogonality, Cauchy and the multiplicative large sieve bound the absolute discrepancy over this conductor dyad by
\[
 \ll \frac{\sqrt{MN(M+F^2)(N+F^2)}}{F\varphi(k)}.
\]
Indeed \(\varphi(fk)\ge\varphi(f)\varphi(k)\); the reduced residue is \(-h\) on odd moduli. Up to moduli \(X^{1/2-\epsilon}\) this saves arbitrary log powers after summing k and dyads, for J large enough. At \(1<f\le L^J\) use prime Siegel–Walfisz on the unselected axis, removing the bounded number of primes dividing k. Discretize the product interval by relative width \(L^{-J'}\); boundary products lie in two strips of combined length \(O(XL^{-J'}+1)\). The representation count is bounded, and Cauchy with the divisor moments of \(pq+h\) and the principal bound \(\sum_{d\le X}1/\varphi(d)\ll L\) covers their remainders. All log powers are chosen after the required savings. This proves the product BV estimate with only the nonprincipal characters retained on the discrepancy side.

Sieve \(pq+h\) through \(X^{.2}\) at level \(X^{1/2-\epsilon}\). All input primes exceed this cutoff. The local density is \(1/(t'-1)\) at odd sieve primes \(t'\), and 2 is automatic. Thus the dimension-one upper price per unit of ordinary input mass is \(2/(1/2-\epsilon)\) by the linear sieve at ratio \((1/2-\epsilon)/.2\in(2,3)\). For a fixed selected t, the other prime lies in \((X/t,2X/t]\) with possibly additional restrictions. The ordinary prime number theorem bounds the unshifted tuple count by \((1+o(1))(X/L)\sum_{t\in U}w(t)\), uniformly. Send \(\epsilon\) to zero after X; the total mass on either side stays bounded. This proves (1). The same estimate holds for both primes above \(\sqrt X\) in their possible range \((\sqrt X,2\sqrt X]\), even counting ordered pairs: the selected side has mass \(O(1/L)\). Thus this range costs \(o(H)\), not the bare product count \(O(H)\). Squares can also be discarded directly for \(O(\sqrt X)\).

## 3. Two-sided pruning and occupied scales

Both signs have twin counts \(B+O(1)\) by translation of the interval. Let \(A_\alpha\) be the following lower bounds for the normalized count of a prime opposite either a prime or a product of two primes with all factors \(>X^\alpha\):
\[
  A_{.265}=.886308685031935-.316948,\quad
  A_{.300}=.0313654369758,\qquad
  A_{.302}=.0002975034173 .
\]
For the first, [R38 §2](../lead/rough-302.md) counts all rough inputs and [R28 (1)](../../round28/lead/triple.md) removes the entire three-prime class. Four factors cannot fit. For the others use the directed values of [rough_302.py](../lead/rough_302.py), slightly rounded down here. By §2, when \(B\le bH\) the initial graph has at least \((A_\alpha-b-o(1))H\) edges.

Each side has total mass \(M+o(1)\), \(M=\log((1-\alpha)/\alpha)\), by the PNT and integration of \(dv/(v(1-v))\) on the two reflected intervals. Iteratively remove a vertex of degree below \(\tau H w(t)\) until none remains. Write e for the residual edge count divided by H and \(\mu_1,\mu_2\) for the remaining side masses. A removed edge was charged only at the removal of its **first** endpoint. Charging all vertices actually deleted on **both** sides gives
\[
 e\ge A_\alpha-b-\tau(2M-\mu_1-\mu_2)-o(1).
\]
By (1), \(e\le4\mu_i+o(1)\) for each i. Hence
\[
 e\ \ge\ e_0-o(1),\qquad
 e_0=\frac{A_\alpha-b-2\tau M}{1-\tau/2},
 \qquad \mu_i\ge e_0/4-o(1).                                   \tag{2}
\]
This rebate for the vertices not removed is important for the recorded constants.

There are at most \(((.5-\alpha)/\log 2)L+O(1)\) possible left dyads. The non-good dyads retain at most \(u((.5-\alpha)/\log2)+o(1)\) normalized edges altogether. By the uniform prime number theorem a single left dyad has mass at most \((\log 2+o(1))/(\alpha(1-\alpha)L)\), since \(v(1-v)\) increases through .5. Apply (1) **once** to the union of the good left dyads, not separately with a repeated \(o(1)\) loss. Their number divided by L is at least
\[
 \left(e_0-u\,\frac{.5-\alpha}{\log2}\right)
 \frac{\alpha(1-\alpha)}{4\log2}-o(1).
\]
Run dense_core.py with Python 3 and assertions enabled for rational bounds, using the original unrounded directed quotes for the last two rows. The respective lower constants in (2) exceed .1681160, .0129247 and .000113727; the good-dyad constants exceed .00942, .000760 and .00000647. The script bounds logarithms by positive atanh terms with their geometric upper remainder.

## 4. From one occupied dyad to a rectangle

For a good dyad let m,n denote the numbers of retained left and right vertices incident to the edges in this dyad, and E its edge count. They obey
\[
 m\ll P/L,\quad n\ll X/(PL),\quad E\gg X/L^3.
\]
Indeed the incident right interval lies inside \((X/(2P),2X/P]\); both scales are at least a fixed power of X. Since \(E\le mn\), also \(m\gg P/L^2,\ n\gg X/(P L^2)\gg X^{1/2}/L^2\). In particular the edge density is at least \(c/L\) with a fixed positive c, and \(E/n\gg P/L^2\gg r\).

Count the common neighbors of a uniformly chosen r-subset of the m left vertices. Discrete convexity of \(t\mapsto{t\choose r}\) on the nonnegative integers, with zero values for \(t<r\), gives the mean at least
\[
 \frac{n{\lfloor E/n\rfloor\choose r}}{{m\choose r}}
 \ \ge\ n\left(\frac{c}{2L}\right)^r
 \ \ge\ X^{.01-o(1)}.
\]
The middle inequality follows by bounding the smallest numerator in the falling factorial below by half the average right degree. In the last step \(r\log L\le.49L\); all constants are fixed independently of the dyad. This exceeds \(X^{.005}\) eventually. Distinctness of all output primes follows by unique factorization, since the left and right prime intervals are disjoint. The arrays for different left dyads of a given row and sign also have disjoint output primes.

The complement left open by this result is explicit: many complete arrays are arithmetically possible; a sparse-twin sequence would force them, but the pruning and counting estimates supply no contradiction.
