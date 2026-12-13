# R8 / High nonleast marks: exact support, outside cutter, and a dependence warning

**Paper audit and componentwise lower bounds.** These use the [lead's positive marker](../lead/positive-marker.md) with \(a=1/8,b=.47\); stronger numerical sub-bounds additionally use the R2 Pascadi transfers. No claim to have met the lower bound for the full Q.

## 1. Independent checks on the marker

I independently checked §§2–4 of the lead note (snapshot SHA-256 083edb0994e399697268f6d71220dfe3c154fdc882bc14a6b7b764af233097f1) and replayed [its exact rational bounds](../lead/positive-check.py).

* The minimum in \(r(u)=\min(u,(.5-u)/2)\) is indispensable for \(u<1/6\). The largest possible Selberg prime is \(z_q=X^{r(u)}e^{-\sqrt L}<q\), hence the least-prime term is 1 even if \(q^2\mid m\). A nonleast q implies at least three prime factors: in a two-factor integer \(m\) a nonleast q would give \(m<q^2<X\).
* Pairing divisors gives \( |\lambda_{q,d}|\le1\). The inverse sum over multiples of k gives \(\mu(k)/(\varphi(k)G)\) because for fixed \(w=dr\) the inner sum is \(\sum_{k\mid d\mid w}\mu(d)\), which is zero unless \(w=k\). The Euler-polynomial convolution for G and the \(3^{\omega(l)}\) comparison for the lcm correction in (3) have the correct local factors. Removing *all* primes through \(y=L^8\) is important when replacing \(1/\varphi(l)\) by \(1/l\).
* The modulus \(qle\) determines q as largest prime and e as its small-prime part. For \(\omega\)-weighted BV the unweighted sum and \(\sum 9^{\omega(n)}XL^2/n\ll X L^{11}\) suffice by Cauchy. The choices \(J=O(\log L)\), \(e\le\exp(O((\log L)^2))\) fit the \(e^{-2\sqrt L}\) margin. The shifted-prime class is \(+2\); its even omission and the model's inclusion of 2 give precisely \(S_y\).
* The two W measures have the common limit \(\mathcal U=2+4\log(94/3)\). The script gives model interval \([12.39887428,12.41887429]\), unshifted-rough-based lower constant for \(N(Q)/H\) exceeding 11.18804428, and sufficient threshold constant below 11.86485807. Its published looser margins are valid. The ratio is not a fraction of twin-prime progress.

## 2. The entire high-q component

For \(t\in[1/3,b)\) append subscript \(>t\) to W or Q to restrict the marked prime to \(X^t<q\le X^b\). Keep every such mark and its full weight, including multiple different possible q in one m. Write \(m=qh\), \(L=\log X\), \(M_0=X/L\), \(H=SX/L^2\), and M,N for integer and shifted-prime weighted counts as in the lead note. Put
\[
 U(t)=4\log\frac{b(1-2t)}{t(1-2b)},\quad
 C(t)=\log\frac{b(1-t)}{t(1-b)},\qquad
 Z(t)=\int_t^b\frac{2\,du}{u(1-u)\min(1-u,.4+.6u)}.
\]
The proof of the lead's (4), restricted to this fixed band, gives \(M(W_{>t})/M_0=N(W_{>t})/H+o(1)=U(t)+o(1)\).

If h is prime, it is larger than q, and its weight is 1. Conversely if q is least and h is composite, \(m\ge q^3>X\); for \(t>1/3\) this is impossible for large X since \(q^3>2X\). At \(t=1/3\) the remaining triple has all three factors in \((X^{1/3},2X^{1/3}]\). There are \(O(X/L^3)=o(H)\) such tuples, and the least-prime weight is 1. Therefore
\[
 \begin{split}
 M(Q_{>t})/M_0&=U(t)-C(t)+o(1),\\
 N(Q_{>t})/H&=U(t)-N(\text{prime }q,\text{prime }h,\ t<\log_Xq\le b)/H+o(1)\\
 &\ge U(t)-Z(t)+o(1).                                                   \tag{1}
 \end{split}
\]
Here and below tabulated N values enforce \(qh+2\) prime. C is the prime-pair **input** mass by PNT, and Z is [the R2 large-factor upper bound](../../round02/correlation/high-semiprime-band.md). With only [ordinary product BV](../../round01/repository/two-shell.md) one may replace Z by \(4C\). Thus on the entire high band, \(M(Q_{>1/3})/M_0\to7.66054966\ldots\) and
\[
 \liminf N(Q_{>1/3})/H>6.28307 .
\]

## 3. The outside component is a different difference

On this band \(z_q\le X^{1/12}<X^a\), so if \(P^-(h)>X^a\) then \(U_q(h)=1\) **even when q is not least**. Every mark with \(P^-(h)\le X^a\) is nonleast. Let \(O_{>t}\) be precisely the Q terms with \(u>t,\ P^-(h)\le X^a\), retaining the actual nonnegative squares. Let \(R_{>t}\) count all marked pairs with \(u>t,\ P^-(h)>X^a\), unit weight, regardless of whether q is least. Then, exactly,
\[
 O_{>t}=W_{>t}-R_{>t},\qquad
 Q_{>t}=O_{>t}+\sum_{\substack{q\mid m,\ t<u\le b\\P^-(m/q)>X^a,\ q>P^-(m)}}1.
\]
In particular the outside component subtracts **all** the rough h, not just prime h. Its lower bound may not be added to (1).

Here is an explicit bound for the outside part alone. Use cuts \(t=.365,.370,\ldots,.470=b\). For adjacent cuts l,v put \(s_v=\min(5,(1-v)/a)\) and
\[
 G_v=\frac{16}{s_v}\left(1+\int_0^{s_v-3}\frac{\log(1+y)}{2+y}\,dy\right),\quad
 J(t)=\sum_{t\le l<v\le b\text{ adjacent}}G_v\log(v/l).
\]
For fixed q on this cell, sieve the **integer** h interval of length \(T=X/q\) up to \(X^a\) using level \(X^{as_v}/L^{10}\), whose rounding cost is \(O(T/L^{10})\). The bound is \((G_v+o(1))T/L\) uniformly. Indeed the limiting sieve parameter is \(s_v\in[4.24,5]\), and the upper function \(F(s_v)/(a e^{\gamma_E})\) is precisely \(G_v\) by the delay equation (the integrand in y uses the elementary f up to 4). Prime harmonic measure then gives
\[
 M(R_{>t})/M_0\le J(t)+o(1).
\]
Its h-prime part costs at most \(Z(t)\) in shifted units. For the remaining composite h the least prime factor is at most \(\sqrt{2X/q}\ll X^{.3175}\); every prime factor exceeds \(X^{1/8}\). Hence [R2's small-axis upper transfer](../../round02/repository/pascadi-upper.md) gives
\[
 N(R_{>t})/H\le Z(t)+(10/3)(J(t)-C(t))+o(1).
\]
For clarity on the transfer, work with prime-tuple boxes for \(m=q p_1\cdots p_j\), \(h=p_1\cdots p_j\), \(2\le j\le5\), with h factors sorted and q a distinguished coordinate. The first h-prime interval serves as the SW axis in Pascadi 4.4 and 5.2; the other coordinate has bounded multiplicity. R2 needs only a fixed positive lower exponent, here \(1/8\), and an SW axis at most \(X^{1/3}\). The loss of non-units in the principal term is still \(O(X^{1-1/8}L^{O(1)})\) by the prime-factor reciprocal-square bound. Outer boxes of relative width \(L^{-5}\) cost a negligible input mass in the product edge. Equal cells between sorted h factors are negligible: for each first prime p the number of possible second primes is at most \(O(p L^{-5}+1)\), and the total integer tuple mass for this pair is \(O(X/p^2)\) times a bounded harmonic cost for the remaining prime factors. This gives \(O(XL^{-5}+X^{1-1/8})=o(H)\). Thus the transfer counts every marked q, without imposing a uniqueness condition on that coordinate.

Consequently
\[
 \liminf N(O_{>.365})/H
 \ \ge U(.365)-Z(.365)-(10/3)(J(.365)-C(.365))>3.1745.             \tag{2}
\]
The [outward check](high-check.py) uses rising right rectangles in \(0\le y\le2\) and elementary antiderivatives for Z, with a split at \(3/8\).

## 4. No double debit and an obstruction to optimizing a ratio

On **any** fixed \(a\le t<b\), \(W_{>t}-Q_{>t}=1_{R_t}-1_{R_b}\) identically. Thus a true all-row rough upper bound already purchases a large piece of Q, and adding (1) or (2) to the global estimate without disjoint excision would duplicate that payment. For the same reason, a family of larger and larger fixed \(b\uparrow1/2\) makes the Q-to-model lower ratio tend to 1 via the common divergent \(\mathcal U\) alone. It changes the required threshold at the same time. It is the **additive signed error in fixed H units**, not a high percentage by itself, that can close the prime gap.
