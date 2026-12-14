# R97-L3 · Spend the reverse quotient where the support was enlarged

Paper argument conditional on the same inputs as [L2](hinge.md) and [LD40](../long-divisors/adaptive.md). Use either fixed \(h=+2\) or fixed \(h=-2\) separately, \(X<n\le 2X\), \(n+h\) a **true prime**. Normalize by
\[
 H=\mathfrak S_2 X/\log^2 X,\quad \mathfrak S_2=2\prod_{\ell>2\ {\rm prime}}(1-1/(\ell-1)^2).
\]
Write \(F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2\), \(F_+=\max(F,0)\), \(U\) for the normalized sum of F over squarefree n having exactly two or three prime factors with \(1/V<\log_X P^-(n)\le1/7\). We keep the two nonnegative **pair-only** additions \(E_X,Q_X\) of [B32 (6)](../../community/batch32/descent.md). The bound for \(\limsup (U+E_X+Q_X)\) replaces the L2 net bounds, in units \(10^{-10}\). M comes first without the Li preprint; I and II separately use its respective inputs.

|V|M|I|II|
|--:|--:|--:|--:|
|75|19269768442|19255095017|19211628332|
|60|18748235804|18733908721|18690865417|
|55|18514225529|18500180060|18457567225|
|50|18228555554|18214935925|18173104318|
|45|17883938024|17870936700|17830378343|
|40|17450641603|17438546896|17399933763|

## 1. Two paid supports

At a marked prime q, let \(y=\log_X q,\ i=\lfloor1000y\rfloor,\ r_i=\lceil1000/i\rceil-1\). On \(.025\le y<.132\), the L2 quotient prices in fact pay for **all**
\[
  1_{P^-(n/q)>(X/q)^{1/r_i}}F_+(n/q) \qquad(q\mid n).
  \tag{1}
\]
This is a reading of the proofs, not an inference from an upper bound on a smaller set. [LD40 §1](../long-divisors/adaptive.md) enlarges to this support before using the signed cost plus the negative part. [LD39 §2](../../round96/long-divisors/labels.md) uses \(\max(14,r_i)\) instead of \(r_i\), and [R96-L5 §2](../../round96/literature/directional.md) uses integers \(V'\) satisfying \(i(V'+1)\ge1000\). Both therefore cover (1). [R96-L4 §2](../../round96/literature/right-min.md) uses relative cutoff \(.001\min(i,63)\le1/r_i\); the uncut fallback in [R96-L2 §2](../../round96/literature/integer-tv.md) pays the whole quotient. All comparisons are on the **positive part**, with the selector retained on q. At a grid boundary the limiting convention can be fixed arbitrarily.

Consider primes \(p<q\) with \(x=\log_X p\), in the domain
\[
 .025<x<y<.132,\qquad x>(1-y)/r_i,\qquad \beta=x+y<.263 .
 \tag{2}
\]
Write \(n=pqk\), \(W=X/(pq)\), \(\sigma_{pq}=1/((1-\beta)\phi(pq))\). Use the [L1 (1)](forced.md) forced rows, namely \(k\) squarefree and coprime to pq, \(P^-(k)>W^a,\ 1\le\Omega(k)\le2\). They have lower mass \(c(\beta)\sigma_{pq}\) up to **summable deficits**. Below \(\beta=.25\) use exactly [L1b §1](return.md)'s price pieces, with the same a. Above extend the table as follows:
\[
 .25<\beta<.263,\quad \theta=1-3\beta/2,\quad D=1-5\beta/2,\quad t=D/(1-\beta),\quad a=.18.
\]
Here \(D>.3425>1/3,\ 2(1-\beta)a<D,\ 2D+\beta\le1,\ 2D+5\beta=2\). Thus L1 §2 case D still holds: keep pq intact in modulus slot 2, split the lower suffix with all square-prefix tests between the two remaining bins of capacities \(u,D-u\). Use precisely the margin convention there, including the unscaled design \(u=v-\delta\); the no-medium total \(\theta\) is strictly below \(5/8\) in the interior. The same upper deletion of \(\Omega(k)\ge3\) from L1 §3 uses the least k prime as the SW axis. On each added millistrip \((L,R)\) use the downward \(10^{-6}\) rounding of
\[
 \frac{2}{t(R)}\log(t(R)/.18-1)
 -3.24331\left(\frac{.562}{.18}-1-\log(1/.18-1)\right),
\]
where \(2<t/a<4\), and the unrounded expression is \(>.00842\) even at \(R=.263\).

On (2), \(q<W^a\) since \(.132<\min(.17(1-.17),.18(1-.263))\). The two least primes of n are therefore precisely p and q. In the p row \(P^-(n/p)>p\); in the q row \(P^-(n/q)=p<q\) but (1) still pays. A given n has only one such assignment: p is first and q is second. In particular a third prime dividing n cannot be assigned the same reverse receipt. All six V options include p and q.

## 2. The minimum is taken *after* combining the two payments

Set \(u=y/(1-x),\ v=x/(1-y)\), both below .153. Use the actual L2 multipliers \(\lambda_x,\lambda_y\) selected on the 1/42000 cells. For the branches in this paper both belong to \([.564,.598]\) on (2), by the replay below. The positive-quotient payments in the two rows are
\[
   4x(1-x)\lambda_x F_+(qk),\qquad 4y(1-y)\lambda_y F_+(pk).
\]
The second is entirely unused by the original target in the q row, which counts only n with least prime q. In units \(4xy\), the following **excesses** can be claimed before the cumulative cap in B32:

* For k prime the true triple in the p row costs \(2u\) in the \(4x(1-x)\) units. After retaining the B32 excess function \(g=(2u-4\lambda_xu(1-u))_+\), the two payments leave
  \[
    B+4\lambda_y(1-v),\qquad B=(4\lambda_x(1-u)-2)_+ .
  \]
* For k a forced semiprime the four-prime n does not enter the target. If \(u,z,1-u-z\) are the exponents in \(qk\) then \(a(1-u)\le z\le(1-u)/2\). Here
  \[
  F(qk)=8uz-2(2u+2z-1)_+^2\ \ge\ 8ua(1-u).
  \]
  Indeed the derivatives in z are \(8u\) and \(8(1-u-2z)\), and \(u+a(1-u)<1/2\). Applying this also to v gives total excess at least \(8a(\lambda_x(1-u)+\lambda_y(1-v))\).

As in L1, replacing n by X in the logarithmic bases incurs total \(o(1)\) by the bounded compact prime-product caps. No part of either B32 pair refund has been used and no upper bound is subtracted from a different upper bound.

The L2 net column already reserved at most \(4xy\,B\,c(\beta)\sigma_{pq}\) on these rows, only on inner boxes with \(u\le.14,\ \beta<.25\). Reserve that entire amount everywhere on (2), even where it was not taken. The lower price for the **combined** additional return is the smaller of the two excesses above, less B, multiplied by \(4xy\,c(\beta)\sigma_{pq}\), summed on (2) up to \(o(1)\). The summable deficits suffice, and no distinction between prime and semiprime k is needed. This is not valid in addition to an observed shortfall receipt on the same marks. Mertens sends \(4xy\,\sigma_{pq}\) to \(4\,dx\,dy/(1-\beta)\), so the additional payment equals at least
\[
 \iint_{(2)}4c(\beta)\min\left\{
   \frac{4\lambda_y}{1-y},\
   \frac{8a\lambda_y}{1-y}+
   \min\left(\frac{8a\lambda_x}{1-x},
             \frac{2}{1-\beta}-\frac{(4-8a)\lambda_x}{1-x}\right)
 \right\}\,dx\,dy .
 \tag{3}
\]
This is a deterministic improvement on the **same** L2 selections.

## 3. Reproduction

Run `py -3 -B reverse.py --full` here to replay all old multipliers and bill arithmetic; the default only checks the added rational calculation with the pasted L2 prices. [reverse.py](reverse.py) fixes the old script hashes and runs the L2 price comparison at every cell. It checks all three 4494-cell ranges with \(25\le\lfloor1000x\rfloor<132\), i.e. 107 millistrips of 42 cells. Multiplier min/max thousandths are M 568/598, I 568/598, II 570/598. All six old net rows must match exactly.

For a price piece \((L,R)\) and millistrip \(z=i/1000<y<w=(i+1)/1000\), let \(x_0=\max(.025,(1-w)/r_i,L-w)\). Bound a below by its value at L in that piece, and all positive multiplier terms in (3) below using .564 and \(x_0,z\). Use \(\max(L,x_0+z)\) for the reciprocal with \(\beta\); in the negative term take .598 and \(x=w\). The forward minimum is checked positive. The area is exactly
\[
  \int_z^w(\min(y,R-y)-\max((1-y)/r_i,L-y,.025))_+\,dy ;
\]
split at all pair intersections of those five lines and use rational trapezoids. The floors in units \(10^{-12}\) for \(4c\) times area, the reverse term alone, (3), and the part of (3) above \(\beta=.25\) are respectively 677500880, 617426378, 1133613062, 34791459. Only (3) is used, rounded **down** to .0011336130 and subtracted once. The L2 rule for a partially covered bottom cell is unchanged. A future replacement of some quotient prices must either preserve (1) and the multiplier bounds or redo this check. In particular this does not stack with a separate erasure of the same low marks and implies no positive twin-prime lower bound by itself.
