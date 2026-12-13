# R9 / An integer replacement for the short half, with a super-logarithmic transition

**Paper deduction from BFI, not the uniform progression theorem in the polynomial paper.** Put \(I=(X,2X]\), \(L=\log X\), \(S=2\prod_{p>2}(1-(p-1)^{-2})\). For \(1\le T\le\sqrt L\) put \(K=\sqrt X\,e^T\) and \(b(d)=\log(\sqrt X/d)\). This center is **not** K. For odd integers d write
\[
 E_x(d)=\pi(x;d,2)-\pi(x)/\varphi(d).
\]
Then, uniformly in \(X+2\le x\le 2X+2\), for an absolute fixed C,
\[
 \boxed{\displaystyle
 \sum_{\substack{d\le K\\(d,2)=1}} |b(d)|\,|E_x(d)|
 \ll \frac XL\left(
   \frac{(\log L)^C}{L}+
   \frac{(1+T)^4+(1+T)^2(\log L)^C}{L^2}\right).}                \tag{1}
\]
In particular this is \(o(X/L)\) whenever \(T=o(\sqrt L)\). One may choose \(T=\sqrt L/\log\log L\) for large X. The absolute sum permits every additional coefficient bounded by 1, including \(\mu(d)\), and any subcollection of these moduli. It does not say that the center of an arbitrary subcollection vanishes. No estimate with \(T=.005L\) is inferred.

## 1. Source and quantifier ledger

* [Bombieri–Friedlander–Iwaniec I, Acta Math. 156 (1986), p. 250, added-in-proof theorem](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6385-11511_2006_Article_BF02399204.pdf#page=48) [DOI](https://doi.org/10.1007/BF02399204). Directly checked the printed formula, not the OCR: fixed \(a\ne0,A>0,\ x\ge3\); over \((q,a)=1,\ q<\sqrt x(\log x)^A\), the sum of **absolute** differences from \(\operatorname{li}(x)/\varphi(q)\) is \(\ll_{a,A}x(\log\log x)^B/(\log x)^3\) with B absolute. We use \(a=2,A=1\).
* [Maynard, *Primes in arithmetic progressions to large moduli I*, p. 4, Theorem A](https://arxiv.org/pdf/2006.06572#page=4), combining [BFI II](https://doi.org/10.1007/BF01458321) and [BFI III](https://doi.org/10.1090/S0894-0347-1989-0976723-6). The formula on the printed page has \(Q=x^{1/2+\delta}\), \(\delta>0\), and bounds the **sum of absolute discrepancies** against \(\pi(x)/\varphi(q)\) on \([Q,2Q]\), \((q,a)=1\), by
  \[
    \ll_a \delta^2 x/\log x+
           x(\log\log x)^{O(1)}/(\log x)^3.
  \]
  The implied-constant subscript is a alone, not \((a,\delta)\). We use this explicit statement, with fixed \(a=2\) and variable \(\delta\). This is not the well-factorable Theorem B or a conjectural \(\delta^4\) improvement. For this second input the formula checked directly is Maynard's statement; the AMS copy of BFI III itself did not open. No independent reconstruction of BFI's dispersion estimate is claimed.

## 2. Proof of (1) and transfer to a genuine prime sum

Up to \(2\sqrt X\) use the first theorem, replace \(\operatorname{li}(x)\) by \(\pi(x)\) with arbitrary log savings by the prime number theorem and \(\sum_{d\le K}1/\varphi(d)\ll L\), and bound \(|b|\le L\). This gives the first term in (1). The reciprocal sum follows for example by \(d/\varphi(d)=\sum_{e\mid d}\mu^2(e)/\varphi(e)\) and convergence of \(\sum_e\mu^2(e)/(e\varphi(e))\).

Above \(2\sqrt X\) cover by dyads starting at \(Q_j=2^{j+1}\sqrt X\le K\) for \(j\ge0\). The final partial interval is allowed by absolute values. At each x in the stated range,
\[
 0<\delta_j(x)=\frac{\log(Q_j/\sqrt x)}{\log x}\ll(1+j)/L,\qquad
 \sup_{d\in[Q_j,2Q_j]}|b(d)|\ll 1+j.
\]
This strict lower bound on \(\delta_j(x)\) is why the split was not made at \(\sqrt X\). The dyadic theorem above and the sums of \((1+j)^3\) and \(1+j\) up to \(O(1+T)\) give (1). Thus no arbitrary modulus weight was inserted into a theorem requiring a specific factorization.

Let
\[
 A_d=\sum_{\substack{m\in I\\d\mid m}}\theta(m+2),\qquad
 \theta(n)=1_{\mathbb P}(n)\log n,\qquad A=A_1.
\]
Partial summation at the two endpoints and integration against \(dx/x\) on the interval bound
\(\sum_{d\le K,\ d\ {\rm odd}}|b(d)|\,|A_d-A/\varphi(d)|\) by the right side of (1) times \(O(L)\). In particular it is \(o(X)\) for \(T=o(\sqrt L)\). Prime powers in the shifted argument, if desired instead of prime weight, cost \(X^{1/2+o(1)}\): there are \(O(\sqrt X L)\) of them and the divisor sum at \(n-2\) is bounded by \(L\tau(n-2)=X^{o(1)}\). One may restrict to odd m before expanding, since all prime outputs are odd.

## 3. What has actually moved in the integer split

For every \(m>1\), \(\Lambda(m)=\sum_{d\mid m}\mu(d)b(d)\), by the cancellation of \(\sum_{d\mid m}\mu(d)\). By [R2 §1](../../round02/red/mobius-tail.md), using its Euler product at \(K\) (log comparable with L) and the Möbius prime number theorem,
\[
 \sum_{\substack{d\le K\\d\ {\rm odd}}}
 \frac{\mu(d)b(d)}{\varphi(d)}=S+O_N(L^{-N}) .
\]
Indeed the constant \(\log\sqrt X\) multiplies a sum smaller than every fixed negative log power; the negative logarithm of d pairs with the derivative giving \(+S\). For \(T=o(\sqrt L)\) we have rigorously reduced to
\[
 \boxed{
 \sum_{m\in I}\Lambda(m)\theta(m+2)
 = SX+
   \sum_{\substack{m\in I\\m\ {\rm odd}}}\theta(m+2)
       \sum_{\substack{d\mid m\\d>K}}\mu(d)b(d)+o(X).}          \tag{2}
\]
The even factors do not occur. A lower bound strictly above \(-SX\) with fixed linear slack on the long sum would suffice on unbounded scales; it has **not** been proved. The analogous identity with prime counts rather than theta has main term \(SX/L\), error \(o(X/L)\).

In opening the shifted \(\Lambda\) on the long side one may replace theta by it at the stated negligible cost. Write \(m=Bd,\ m+2=QZ\) with Q the smaller of a divisor of \(m+2\) and its complement, resolving ties once. Then \(B<2\sqrt X\,e^{-T}\), \(Q\le\sqrt{2X+2}\), and \((B,Q)=1\) on odd m. Thus \(Bd+2=QZ\) gives a translated lattice of step Q in d, or step \(BQ\) in m. Its natural length parameter is
\[
       X/(BQ)\gg e^T.
\]
The odd restriction may thin this by a factor two. Additional interval or tie cuts can shorten individual sums; the assertion concerns the natural scale, not a lower bound on every truncated interval length. This is the role of the super-logarithmic cap. It does **not** give the fixed-power free variable of the finite-field proof, nor uniform Möbius cancellation on the resulting two forms.

**Scope check.** One can take any \(T\to\infty\) with \(T=o(\sqrt L)\); this condition makes the displayed error negligible. For \(T=c\sqrt L\) the first high-band term in (1) is only \(O(c^4 X/L)\), with unspecified constant. It cannot be charged as little-o at fixed c. We make no priority claim; the argument is an application of stated bounds after the recentering.
