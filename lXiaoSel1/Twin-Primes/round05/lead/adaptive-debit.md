# R5 lead: a forced lower allocation, and a leave-one-out upper test

**Paper derivation.** This applies the [R5 marked-prime transfer](../repository/prime-support-transfer.md) and the [R4 true joint row estimate](../../round04/lead/handoff.md) on their common population. The calculation gives a smaller upper bound on the actual raw moment and a logically weaker sufficient condition on a separate capped moment. It does **not** prove either sufficient bound. Numerical checks use [cap-check.py](cap-check.py), no external modules.

## 1. Normalize once

Keep \(a=7/40,\ I=(X,2X],\ L=\log X,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ M_0=X/L,\ H=SM_0/L\). Let \(R_a=\{m\in I:P^-(m)>X^a\}\), \(E_j=R_a\cap\{\Omega(m)=j\}\), \(E=E_2\cup E_3\), \(N(F)=\#\{m\in F:m+2\text{ prime}\}\). We are seeking a positive lower bound for \(B=N(E_1)>2.6479H-N(E)\). The known input mass is \(M=|E|<2.155M_0\).

For \(q=P^-(m)\) prime, set
\[
 \mathcal H_q=\{h:qh\in E,\ P^-(qh)=q\},\quad M_q=|\mathcal H_q|,\quad A_q=\sum_{h\in\mathcal H_q}\Lambda(qh+2).
\]
For each nonempty row put \(u=\log_X q,\ w_q=M_q/M_0\) and
\[
 x_q=\frac{A_q}{S M_q},\qquad
 y_q=\frac{\displaystyle\sum_{m\in R_a,\ P^-(m)=q}\Lambda(m+2)}{S M_q}.
\]
In particular \(x_q\le y_q\): **do not subtract an upper bound on the four-/five-prime shell from a lower bound on y unless actually passing to an x-only lower bound.** Those additional true hits themselves spend the pooled resource. All y-rows used here are disjoint; the pooled bound also counts any prime input hits and any rows not used.

By the [denominator and thin-endpoint proof](../../round03/repository/factorial-moment.md), \(x_q\ll1\) on \(q\le\sqrt X\), \(M_q=(1+O(L^{-1}))M_0g(u)/q\) there, and rows \(q>\sqrt X\) make an \(o(1)\) contribution to the normalized true moment. Here
\[
 g(u)=\frac{1+[\log((1-2u)/u)]_+}{1-u},
\]
the positive part interpreted as zero for \(u\ge1/3\). The limiting weighted measure is \(g(u)\,du/u\). Therefore, if \(\mathcal P\) denotes the ordered distinct-output moment of R4,
\[
 \frac{\mathcal P}{S^2 M_0}=\sum w_q x_q^2+o(1),\qquad
 \sum w_q y_q\le U_{\theta}(a)+o(1),\tag{1}
\]
where
\[
 \theta=3/5,\quad \tau=\theta/3=.20,\qquad
 U_\theta(v)=\frac2\theta\left(1+\int_0^{\theta/v-3}\frac{\log(1+s)}{2+s}\,ds\right)\quad(a\le v\le\tau).
\]
The second relation is the R5 upper cap for prime hits: multiply by \(L+O(1)\), use \(N(R_a)=O(H)\), and bound proper prime powers by \(O(\sqrt X L^2)\). The upper cap is \(<3.451873\). If a separate proof improves the cap by d, only the right side of (1) changes. No such improvement is assumed in the main figures here.

## 2. Two uniform estimates on the same low rows

For \(a<u<\tau\) define
\[
 b(u)=\frac{2\log(\theta/u-2)}{\theta-u},\qquad
 \ell(u)=\frac{b(u)}{g(u)},\qquad
 f_B(u)=\frac{2}{(4/7-u)g(u)}.
\]
Then, with \(t_+=\max(t,0)\),
\[
 \sum_{a<u<\tau} w_q\big((\ell(u)-y_q)_+ +(x_q-f_B(u))_+\big)=o(1).\tag{2}
\]
These are aggregate positive-part bounds; **neither asserts an estimate on every prime q individually**.

* Lower side. For a fixed band \(l<u\le v<.2\), count only \(m=qh\) with \(P^-(h)>X^v\). This is a subset of the y-population, not necessarily of the x-population. The marked-prime lower estimate in [R5, §5](../repository/prime-support-transfer.md) gives, for every \(0\le\xi_q\le1\), \(\sum\xi_q w_qy_q\ge b(v)\sum\xi_q/\varphi(q)-o(1)\) on this band. The unweighted prime-hit lower bound lifts to \(\Lambda\) using \(\log n\ge L\). Take \(\xi_q=1_{y_q<\ell(u)}\) and use \(w_q=(g(u)+O(1/L))/q\) and \(1/\varphi(q)=1/q+O(q^{-2})\). First fix the partition, then let the mesh tend to zero, sending the top endpoint to .2 from below. The omitted boundary interval costs \(O(\text{width})\) by positivity and bounded \(\ell\).
* Upper side. For the same band, h from any true x-row is free of primes \(\le X^l\), as \(q>X^l\). Apply the Iwaniec positive linear sieve on \((p-2)/q\) for primes \(X+2<p\le2X+2,\ p\equiv2\bmod q\), using \(z=\lfloor X^l\rfloor+1\), level \(D'=X^{\sigma-v}\), \(\sigma<4/7\) arbitrarily close to \(4/7\). The density at an odd prime r below z is \(1/(r-1)\), the 2-factor zero. The slit \(p\equiv2\bmod q\) is already part of the base mass, not a divisor in the upper weight. Since \(q>X^l\), the active squarefree d and q are coprime. The ratio \((\sigma-v)/l\) is strictly between 1 and 3 for the stated range. Thus the linear upper function yields the factor \(2/(\sigma-v)\) in units \(H\sum\xi_q/\varphi(q)\), up to the adjustable approximation error.
* Why arbitrary q selection is allowed in that upper step. Use [Lichtman, Def. 2.1, Thms. 2.2 and 2.10](https://arxiv.org/pdf/2109.02851#page=5) as in [R2](../../round02/sieve/r2-bfi.md). For any split \(X^\sigma=D_1D_2\), put the distinguished prime weight \(\xi_q\) into the larger factor \(D_i\ge X^{\sigma/2}>X^v\). Split the original well-factorable d weight at \(D_i/X^v,D_{3-i}\). The new larger factor is the convolution of the old one with the prime labels q in the band. At most \(\lfloor\sigma/l\rfloor\) such distinct labelled primes divide any integer in that support, so division by a fixed constant makes it 1-bounded for **every** split, without changing the original convolution. The odd smooth and squarefree restrictions can be imposed on d before attaching q by the completely multiplicative and small-square Fourier procedure of R2; the large-square tail is \(O(XL^2/L^8)=o(H)\) since \(\sum 1/q=O(1)\). The resulting signed BFI discrepancy uses the same fixed residue \(+2\) at both endpoints. If one first centers at the exact row masses \(\pi(I+2;q,2)\), ordinary BV for q pays the change to \(\#\mathbb P(I+2)/\varphi(q)\) even with an extra factor \(\sum_{d\le D'}1/\varphi(d)=O(L)\). Equivalently, sieve each row with the *same* Iwaniec weights, and only then sum their signed errors. General nonnegative \(\xi_q\) follow by integrating indicator subsets. Prime powers and replacing prime logs by L again cost \(o(M_0)\). Take the selector \(1_{x_q>f_B(u)}\) and the same partition limits to prove the second part of (2).

No arbitrary BFI weight at level .6 is used. The .6 lower side uses a different support transfer, not this two-group argument.

## 3. The compulsory allocation is exactly the derivative of the upper cap

Differentiate the displayed integral for \(U_\theta\). It gives
\[
 -U_\theta'(u)=b(u)/u,\qquad
 \sum_{a<u<\tau} w_q\ell(u)=U_\theta(a)-10/3+o(1).\tag{3}
\]
This is why an unweighted lower debit and a moving rough cap cannot be counted twice. The extra input we can use is the **uniformity in selected rows** in (2), not another copy of the same integral.

In fact on this band \(f_B+\ell<2.4\). For any \(K\ge2.4\) the inequalities \(x\le y,\ x\le f_B,\ y\ge\ell\) imply the useful pointwise envelope
\[
 x^2\le \ell^2+K(y-\ell).
\]
For \(x\le\ell\) this is immediate, and for \(x>\ell\) use \(x^2-\ell^2=(x+\ell)(x-\ell)\). For the actual aggregate estimates allow an error \(K(\ell-y)_++C(x-f_B)_+\) with \(C\) a fixed bound for \(x\); then the sum of the errors is \(o(1)\) by (2). This observation neither requires support on \(E_2,E_3\) for the forced lower occupancy nor assumes that it occurs on a preselected set of high-output rows.

The total cost of the squares of these compulsory levels is
\[
 J=\int_a^\tau \frac{b(u)^2}{g(u)}\,\frac{du}{u}<.04951.\tag{4}
\]
With \(K=10/3\), on all higher rows use [the joint upper envelope of R4](../../round04/lead/handoff.md): the contribution above \(K\sum w_q y_q\) is at most \(D=14/9-(8/3)\log(3/2)\) from \(u>.4\). Combining (1)–(4) gives
\[
 \boxed{\limsup\frac{\mathcal P}{S^2M_0}\le 100/9+D+J<11.63494.}\tag{5}
\]
This is the same raw moment as R4's 12.31512. With only the change to \(U_\theta(a)\) the result would have been \(<11.98056\); the remaining reduction comes from the nonnegative low-row allocation. It does not cross the 3.25 gate.

## 4. A distinct, strictly less demanding sufficient test

For \(K=12/5\) define a true leave-one-out quantity
\[
 \mathcal P_K=\sum_{q,h\in\mathcal H_q}\Lambda(qh+2)\cdot
  \min\left(KS,\frac1{M_q}\sum_{\substack{h'\in\mathcal H_q\\h'\ne h}}\Lambda(qh'+2)\right).
\]
The outer sum runs over q and then h in that row. Only the other outputs enter the inner coefficient. It is bounded and nonnegative, and \(\mathcal P_K\le\mathcal P\). Adding the current hit into the inner sum changes the whole expression by at most the familiar diagonal \(O(\sqrt X L^2)\), by the 1-Lipschitz property of the minimum. Hence
\[
 \mathcal P_K/(S^2M_0)=\sum w_q x_q\min(x_q,K)+o(1).
\]
On low rows use the same compulsory allocation; elsewhere \(x\min(x,K)\le K y\) without the high-end surcharge. Thus
\[
 \boxed{\limsup\mathcal P_K/(S^2M_0)\le K(10/3)+J<8.04951.}\tag{6}
\]
This is a **different statistic**, not an improvement of (5) to 8.05. Its sufficient gate on unbounded scales can still be 3.25: for \(x\le K\), \((x-K/2)^2\ge0\), and for \(x>K\) use the cap itself, so that \(x\min(x,K)\ge Kx-K^2/4\). It follows that
\[
 \frac{B}{H}\ge2.6479-\frac{3.25}{K}-\frac K4\cdot 2.155+o(1)
 =\frac{11}{15000}+o(1)
\]
**if** \(\mathcal P_K\le(3.25+o(1))S^2M_0\). This condition permits unusually high rows to be charged only linearly above 2.4. To see it is arithmetically weaker at the level of abstract moment data, take mass \(0.4\) at \(x=3\), the rest at zero: its capped and raw values are respectively 2.88 and 3.6. This example is not a candidate prime distribution. Nothing here establishes the needed 3.25, nor does the exclusion of the current output make the remaining coefficient probabilistically independent of it.

## 5. Audit and replay

I compared the [R5 upper and marked lower argument](../repository/prime-support-transfer.md) with [Pascadi, Def. 4.3, Props. 4.4 and 5.2](https://arxiv.org/html/2505.00653v2#S4) and [Maynard II v1, Prop. 5.2, p.7](https://arxiv.org/pdf/2006.07088v1#page=7). In particular the grouped weights need not be pairwise coprime; the rough SW variable can be a clipped rough Möbius or free variable after the exact threefold Heath-Brown identity, with auxiliary coprimality factor paid by the forbidden-prime convolution and the Rankin tail. The two-long-variable branch uses absolute modulus sums only within Maynard's shorter support \((X/M)^{2/3-3\epsilon}\), with unmodified long rough variables and at most one logarithm; grouping the remaining dyads into M meets that range. The one-long-variable branch has subpower sieve overhead. The \(d_0\) cost is below the margin of the first slot. Sorted odd upper checks after inserting a distinguished q follow from the preceding even lower checks, whether q is earlier, tied, or later. The small and large signed lower factors are not multiplied: \(U_0 L_1+L_0-U_0\) has the required direction. Repeated q in the small-divisor calculation has the \(1-1/q\) correction. No blocking issue found in this paper audit.

For numerical replay run **py -3 -B cap-check.py** here. The 4096 rational cells bound \(b\) above by the left log and right denominator; \(g\) below by the right log and left denominator. Positive atanh series with geometric remainder and outward fixed-point rounding check the entire band, not just samples. They give \(f_B+\ell<2.399077,\ J<.049507\). The upper cap uses the product of two positive upper alternating truncations on \([0,3/7]\). The script checks only deterministic constants; the paper hypotheses and congruence estimates require the separate argument above.

An independently justified extra saving d on the pooled total alone can be applied once, by subtracting \((10/3)d\) in (5) or \(2.4d\) in (6). It cannot also be counted as additional compulsory occupancy without a separate proof on the relevant selected rows.
