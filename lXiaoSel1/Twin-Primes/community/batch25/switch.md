# From true prime counts in neighboring residue classes to the exact integer shift

**Project paper deduction.** No unproved twin estimate as an input. The unrestricted mean below needs the usual Siegel–Walfisz theorem; the prime-indexed refinement in [prime-index.md](prime-index.md) uses an averaged two-prime estimate. Neither supplies the required sign. We use true primes weighted by their logs, not prime powers.

## 1. A uniform first moment with the secondary term

For a large integer X write \(L=\log X,\ I=(X,2X]\),
\[
 D(X)=\sum_{p,p+2\in I}\log p\log(p+2),\qquad
 \mathfrak S=2\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
\]
with p, p+2 and ℓ prime. On the units modulo q put
\[
 E_q(a)=\sum_{p\in I,\ p\equiv a(q)}\log p-X/\phi(q),\qquad
 C(q)=\sum_{a\bmod q:(a(a+2),q)=1} E_q(a)E_q(a+2).
\]
For a fixed \(A>0\), uniformly for \(1\ll K\le L^A,\ K\to\infty,\ Q=X/K,\ 1\le W\le L^A\) integral W, one has
\[
 \frac WQ\sum_{Q<q\le2Q,\ W\mid q} C(q)
       =D(X)-\mathfrak S X+O_A(X/\sqrt K).                            \tag{1}
\]
No condition that W be even or squarefree. The implicit constants can be ineffective. This near-full-scale choice of Q is essential to this proof.

Write \(U(n)=\#\{a\bmod n:(a(a+2),n)=1\}\), \(B(n)=nU(n)/\phi(n)^2\), \(\tau_2(n)=U(n)/\phi(n)\). By CRT \(B(n)=\prod_{\ell|n} b_\ell\) with \(b_2=2,\ b_\ell=1-1/(\ell-1)^2\) for odd primes. In particular \(B\le 2\). Put \(g(d)=\mu^2(d)\prod_{\ell|d}(b_\ell-1)\), so \(\sum |g(d)|\sqrt d<\infty\), and
\[
 B(Wn)=B(W)\sum_{d|n,(d,W)=1}g(d),\qquad
 b(W)=B(W)\sum_{(d,W)=1}g(d)/d.
\]
Here b(W) averages the function B(Wn) and need not equal the infinite singular product.

## 2. Both cross terms

Every prime considered exceeds q eventually. For either sign and every fixed M, let
\(T_\pm(q)=\sum_{p\in I,(p\pm2,q)=1}\log p\). Then
\[
 \frac WQ\sum_{q} |T_\pm(q)-\tau_2(q)X|\ll_{A,M} X L^{-M},           \tag{2}
\]
where q here and below runs over the progression in (1). To see this, expand by odd divisors \(d|q\) with coefficient \(\mu(d)\); 2 has no effect. Up to \(d\le L^J\), apply Siegel–Walfisz to the single unit class \(\mp2\bmod d\) with arbitrarily large fixed accuracy (for instance use the log-power progression input in [batch21](../batch21/quantitative-shifts.md), or the small-modulus part of ordinary Bombieri–Vinogradov on genuine primes). The full model is \(\prod_{\ell\mid q,\ell>2}(1-1/(\ell-1))X=\tau_2(q)X\). A larger divisor costs at most \(O(XL/d)\) for either actual or model since \(d\le q<X\) and \(d/\phi(d)\ll\log(2d)\). Averaging even over all q without the W restriction costs \(O(W X L^{1-J})\), since there are at most \(2Q/d\) multiples. Choose J large.

The two mixed terms and the constant in C thus have aggregate
\(-X^2\sum_q B(q)/q+O_{A,M}(XQ L^{-M}/W)\), increasing the auxiliary accuracies since \(X/\phi(q)\ll K L\). Moreover
\[
 \sum_q B(q)/q=\frac{\log 2}W b(W)+O(1/Q).
\]
Indeed the inner harmonic sum over n divisible by d in \((Q/W,2Q/W]\) differs from \((\log 2)/d\) by \(O(W/Q)\), also when that progression is empty.

## 3. Divisor switching, without averaging the target gap away

The uncentered term counts \(p,p'\) with \(p'-p=2+tq\). The t=0 term is exactly D(X) per q. Group the remaining t first; \(0<|t|\le K+2\). For a fixed t use \(q=Wn\): at fixed p the other prime \(p'\) runs through the class \(p+2\bmod W|t|\) over \(I\cap(p+2+t(Q,2Q])\), with endpoints taken in the appropriate order. A nonunit class cannot contribute. By Siegel–Walfisz the main term uses this interval length divided by \(\phi(W|t|)\). Summing over p in the \(U(W|t|)\) permitted classes and using the same theorem by partial summation gives
\[
 \frac1W\int_Q^{2Q} B(W|t|)(X-|2+tq|)_+\,dq .
\]
Indeed the factor \(|t|\) comes from changing the continuous second coordinate to q. The intersection length is piecewise linear of total variation \(O(X)\); all moduli, numbers of classes and numbers of t are bounded by fixed powers of L. The total error is \(O_{A,M}(X^2L^{-M})\) for every fixed M. Replacing \(2+tq\) by tq inside the absolute values costs \(O(KQ/W)\) in all.

For real \(Y\ge1\) use the signed expansion above to evaluate
\[
 2\sum_{t\ge1} B(Wt)(1-t/Y)_+
   =Y b(W)-\mathfrak S + O(Y^{-1/2}).                                \tag{3}
\]
For a divisor d, the doubled triangular sum over \(t=dj,\ j\ge1\) equals
\(Y/d-1+O(\min(1,d/Y))\); sum the error against \(|g|\) using its square-root moment. The **negative constant** comes from both half-endpoints and equals \(-B(W)\sum_{(d,W)=1}g(d)=-\mathfrak S\), with the factor 2 at the prime 2 included even for odd W.

Use (3) at \(Y=X/q\), integrate with \(X/W\), and subtract §2. This leaves exactly the main terms of (1); replacing the count of q by \(Q/W\) is harmless by \(D(X)\ll XL\). In particular throwing away t=0 and retaining only the first-order integral would lose a term exactly the size of the predicted twin main term.

## 4. Limitation

The signed inequality \(\limsup (W/XQ)\sum_q C(q)>-\mathfrak S\) is **equivalent** to positive normalized upper density for weighted twin pairs on some dyads. Merely proving (1) has not removed a single arithmetic obstacle. In particular \(D\ge0\) already supplies the non-strict direction. For a meaningful next test we need a source of information on class fluctuations not obtained by inserting the same unknown D.
