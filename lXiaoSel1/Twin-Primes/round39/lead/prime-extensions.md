# R39 · Exact semiprime quotients at d or at a family of prime multiples of d

This result uses [the R37 multiplier lower bound with its fourth replacement](../../round37/repository/folded-rows.md) only, not a heuristic for factor parity, primes in arbitrary residue classes at full level, or the window-transfer machinery. It gives a disjunction, not a lower bound on prime pairs.

## 1. Statement

Use \(L,H,G,W_d\) of [R37](../../round37/lead/chen-rows.md), \(Y_d=X/d\), and normalize row d by
\(M_d=H G(d)/(d W_d)\).
For either sign \(h=\pm2\), let

* \(B_d(h;t)\) be the count divided by \(M_d\) of \(X<dpq\le2X,\ dpq+h\) prime, with p,q primes and \(Y_d^{.18}<p\le Y_d^t\).
* \(A_e(h;s)\) be the count divided by \(M_e\) of \(X<eqr\le2X,\ eqr+h\) prime, with \(Y_e^s<q<r\) primes. Thus the quotient at e has **exactly two** prime factors, which are distinct.

For every fixed \(J>0\), all odd \(D<d\le2D,\ d\le X^{.04}\), \(D\ge1/2\), with at most \(O_J(D/L^J)\) exceptions, have the following properties simultaneously. In each row of the table, for **each** sign, either \(B_d(h;t)\ge b\) or
\[
 \sum_{\substack{Y_d^{.18}<p\le Y_d^t\\p\ {\rm prime},\ A_{dp}(h;s)\ge a}}\frac1p>f .
\]

| t | s | b | a | f |
|---:|---:|---:|---:|---:|
| .21 | .18 | .03 | .05 | .066 |
| .181 | .22 | .00006 | .01 | .0028 |

In the second row every displayed prime p,q,r exceeds \(Y_d^{.18}\) since \(.22(1-.181)=.18018\). If neither sign reaches b there, the **same** p work for both signs on a set with reciprocal sum \(>.0001\). The two signs can and generally do use different cofactor pairs. For the first row one obtains common p of reciprocal sum \(>.066\) if \(B_d(+2;.21)+B_d(-2;.21)<.03\). In particular d=1 is covered for all sufficiently large X, and then every daughter multiplier \(dp=p\) is itself a prime.

## 2. Proof

Set \(e=dp\). Always \(p>X^{.1728}>d\), so p is the unique largest prime factor of e; the map from these pairs \((d,p)\) is injective. Moreover \(e\le X^{.04+.96\cdot.21}<X^{.25}\), and
\[
 \frac{M_e}{M_d}=\frac{G(p)}{p(1-\log_{Y_d}p)}\ge\frac1{.82p}.
\]
Use the simultaneous R37 bounds at e with \(c=.3310\) for \(s=.18\) and \(c=.0281\) for \(s=.22\). The exceptional e have total reciprocal mass \(O_K(L^{1-K})\) for every fixed K by summing dyads. Thus on each parent dyad
\[
 \sum_{D<d\le2D}\ \sum_{p:\,dp\ {\rm exceptional}}\frac1p
 \ \ll_K D L^{1-K}
\]
where the prime sum is restricted to the wider displayed band and d to our allowed odd integers. With \(K>J+2\), all but \(O_J(D/L^J)\) parents lose at most \(1/L\) reciprocal mass. This argument does not assert that an exceptional family is uniformly spread across parents.

Fix one other parent. At each good e with \(A_e(h;s)<a\), the prime quotients contribute at least \((c-a-o(1))M_e\); squares contribute at most \(O(\sqrt{Y_e})=o(M_e)\) uniformly. Each prime quotient is a q for \(B_d\), necessarily larger than p. Distinct such choices are not counted twice since \(q>Y_d^{1-t}\). Thus the reciprocal mass of all these p is at most
\[
                   \frac{.82\, B_d(h;t)}{c-a-o(1)} .
\]
The full band has reciprocal mass \(\log(t/.18)+o(1)\) by Mertens, uniformly. Subtract the preceding two losses. For common p, take the union of failed sign tests, charging the exceptional e just once. In particular
\[
 \log(7/6)-\frac{.82\cdot.03}{.281}>.06660,\qquad
 \log(181/180)-\frac{.82\cdot.00006}{.0181}>.002821,\qquad
 \log(181/180)-\frac{.82\cdot.00012}{.0181}>.000103 .
\]
These strict inequalities follow already from \(\log z\ge2(z-1)/(z+1)\) with the extra cubic term \(2((z-1)/(z+1))^3/3\) for \(7/6\). This proves all assertions.

No value of \(B_d\) or \(A_{dp}\) forces the quotient itself to be a prime. For d=1, the two alternatives exhibit a prime at distance 2 from a genuine two-factor or a genuine three-factor product respectively, not from a certified prime. In particular the alternatives do not imply each other.
