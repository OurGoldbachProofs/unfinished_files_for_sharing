# A one-sided conditional angular estimate with an unconditional gross lower bound

Keep the actual eventual count \(D_b\) and \(H_N\) of [the reviewed physical result](../../state/paper-endpoint-167.md). Before charging any excluded semiprime, its signed proof pays the higher-rank positive part and the finite fees, leaving \(P=2.366517873167848\ldots\) in units of \(H_N\) (exact 'stock' field in the rational certificate). A prime or semiprime contributes at most 18 before normalization by 18, and remainders of rank three and higher contribute at most zero after the positive-part deduction. The exceptional low products can be discarded as in the review. Thus \(D_{1,2}(N)>P_0 H_N\), \(P_0=2.36650\), for each sufficiently large even \(N\), and \(D_b\ge D_{1,2}-B_b\), where \(B_b\) counts actual bad semiprime complements. This corollary is a starting lower bound, without an assumption about the signed Chen parity sum.

For fixed \(b\in(1/2,1)\), let \(\mathcal A\) consist of the actual unordered products \(rq\) with \(q^b<r\le q\), \(r,q\) prime and \(N/(1+\log N)^4<rq<N\). Write \(X_N=|\mathcal A|\). If \(c\) is any sufficiently small positive constant depending on \(b\), both factors on this range exceed \(N^c\). An elementary PNT integral in the smaller prime coordinate gives \(\limsup X_N/(N/\log N)\le\log(1/b)\). Sets of prime squares, and the omitted low products when returned to the reflected-prime count, are \(o(H_N)\).

Put \(D=N^\theta,\ z=D^{1/2}\). With the classical one-dimensional upper linear sieve coefficients \(\lambda_d^+\) (ratio \(s=2\)) on \(d\mid\prod_{\ell<z,\ \ell\nmid N}\ell\), write the one signed discrepancy
\[
 E_\theta(b,N)=\sum_{d\le D}\lambda_d^+
 \left[\#\{m\in\mathcal A:m\equiv N\bmod d\}
 -\frac{\#\{m\in\mathcal A:(m,d)=1\}}{\varphi(d)}\right].
\]
The sieve counts all \(N-m\) prime except \(N-m<z\), which cost \(O(z)\). In its main term the coprime count may be replaced by \(X_N\): each factor \(\ell\mid m\) has \(\ell>N^c\), and the absolute total correction is \(\ll X_N N^{-c}\log N=o(H_N)\). Using \(g(\ell)=1/(\ell-1)\), \(F(2)=e^\gamma\) and the same local product as in [the classical collar proof](astra-unconditional-collar-151.md), we obtain
\[
 \liminf D_b/H_N\ \ge P_0-\frac4\theta\log(1/b)
                 -\limsup E_\theta(b,N)/H_N .
\]
At level \(1\), this notation can equivalently be read as availability for every fixed \(\theta<1\) sufficiently close to 1. There is no assumption here on a different ordinary-prime sequence or on the absolute remainder over every residue; the displayed one-sided signed discrepancy for this sector is the missing input.

* At \(b=.5999,\theta=.9\), the remaining budget exceeds \(.09542H_N\); a uniform upper of \(.09H_N\) implies \(G(1.5999)\).
* At \(b=.5999,\theta=.864\), the remaining budget exceeds \(.000794H_N\). An \(o(H_N)\) estimate already at that level suffices. The critical level for this conservative \(P_0\) lies between .86370 and .86372.
* With a uniform \(o(H_N)\) upper, level .9 gives \(G(1.58716)\), and levels arbitrarily close to 1 give \(G(1.55343)\). Neither is an unconditional endpoint.
* Full angular coverage by the enhanced input is not necessary. Apply only the level .97 estimate to \(r>q^{.64}\). On the one added collar \(q^{.5999}<r\le q^{.64}\) the [unconditional coefficient 8](astra-unconditional-collar-151.md) applies, since both sector boundaries lie strictly between \(1/3\) and 1 in the \(b\) variable. The remaining budget is \(P_0-(4/.97)\log(1/.64)-8\log(.64/.5999)>.00849\). A one-sided upper of \(.008H_N\) for the core sector suffices. These are alternative pricing policies for disjoint physical angular regions.

Exact underlying stock · [Original sieve inputs](https://arxiv.org/html/2612.04463v1#S3.SS4) · [Unconditional baseline distribution of prime products](https://doi.org/10.1007/s40993-017-0089-3).
