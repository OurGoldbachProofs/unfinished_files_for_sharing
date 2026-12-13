# Positive counts and centered Liouville tests for prime Goldbach

The unrestricted raw Liouville sum on the Chen row has a positive leading mean of order \(H_N\log\log N\), as shown by [the independent mean audit](astra-independent-parity-170.md). The following weights have vanishing first mean on the appropriate \(H_N\) scale. They give quantitative one-sided conditions for the actual prime representation count. Neither condition has a fixed-even-\(N\) proof here.

## A logarithmic factor weight

On the prime and semiprime complements \(n=N-p\ge2\) give a prime weight one and give a semiprime \(n=rq\) the weight \(2\log r\log q/\log^2 n\), with \(r\le q\). This agrees on squarefree inputs with \(\Lambda_2(n)/\log^2 n\), where \(\Lambda_2=\mu*\log^2=\Lambda\log+\Lambda*\Lambda\). The explicitly defined weight at prime squares is \(1/2\). Distinguish \(A\), the gross weighted count, and \(S\), the same weight multiplied by \(\lambda(n)\). Exactly \(2P=A-S\), where \(P\) counts prime complements.

On each accepted large-product semiprime pattern the older signed sieve permits a pointwise upper weight \(W\) before dividing by 18. If the smaller factor is in band \(j\) with lower endpoint \(e_j\), then \(u=\log r/\log n\ge e_j\) and \(2u(1-u)\ge2e_j(1-e_j)\). The larger factor is in band 24 on the retained large-product range. The finite bound in the row comparison gives \(w(n)\ge0.4155395[W]_+/18\), including every \(j\) (the minimum occurs at \(j=16\)). Deductions on individual marked segments only lower the signed proof's semiprime weight. Primes have full weight and the old support ignores complements below the roughness threshold. Since the verified net stock before any excluded semiprime charge exceeds \(2.36650H_N\), the actual \(A>0.98337422675H_N\) eventually. A one-sided upper \(S\le.98H_N\) would give \(P>.00168H_N\).

The mean is calibrated because the semiprime angular coefficient is \(\int_0^{1/2}2u(1-u)\,du/[u(1-u)]=1\), equal to the prime coefficient. For an unconditional justification even at the lower endpoint zero, sum the ordered prime-pair numerator \(\log p\log q\) over \(pq\le Y\). Split at \(\sqrt Y\), use the prime number theorem on the long variable and \(\sum_{p\le\sqrt Y}\log p/p=\frac12\log Y+O(1)\). Subtracting the overlapping square region costs \(O(Y)\). This yields \(Y\log Y+O(Y)\) for the ordered numerator, with no prime-square effect at leading order. Partial summation by \(1/\log^2 n\) gives \(Y/\log Y+O(Y/\log^2Y)\), also on odd inputs (terms containing the prime 2 have only \(O(Y/\log^2Y)\) weighted mass). Ordinary primes have the same first term. Convolving with the odd prime summand shows \(\sum_{N\le X,\ 2\mid N}S(N)=O(X^2/\log^3X)\). A fixed positive tolerated upper bound in units of \(H_N\) is compatible with this mean.

## A weight taken directly from the physical sieve

For \(n>N/(1+\log N)^{12}\), let \(P_h\) count the true prime complements on this retained range. For a semiprime \(n=rq\), \(r\le q\), put \(u=\log r/\log N\), give factors below the original rough cutoff zero, and let \(g(u)=[W(j,24)]_+/18\) at the original 25 bands, with \(j\) the band of \(u\). Use the fixed witness in joint-row-153-6 and ignore individual subsegment deductions to get this complete pointwise upper envelope. Let \(Q_g\) sum \(g(u)\) over actual semiprime complements in the retained range. Discarded small products and repeated prime squares are covered by the same reserve as the original proof. Then \(P_h+Q_g>2.36650 H_N\) eventually.

The angular mass \(I=\int g(u)\,du/[u(1-u)]\) is strictly between \(1.49678992538\) and \(1.49678992540\). Each band integral is an elementary logarithm bounded by a positive atanh series. With \(S_g=Q_g/I-P_h\) the gross comparison gives
\[
 P_h>\frac{2.36650H_N-I S_g}{1+I}.
\]
Consequently \(S_g\le1.57H_N\) uniformly for all sufficiently large even \(N\) would imply \(P_h>.00662H_N\), and hence \(G(1)\). The associated positive weighted sum has the unconditional lower bound \(P_h+Q_g/I>1.58105H_N\). These implications concern the same admissible large-product prime row.

The leading dyadic mean of \(S_g\) is zero. For a fixed band bounded away from zero, ordinary prime-product counting gives limiting coefficient \(\int du/[u(1-u)]\). One can first sum over \(r q\le Y\) with limiting angle \(\log r/\log(rq)\), then convolve with the odd prime summand. The change to \(\log r/\log N\) on \(n>N/(1+\log N)^{12}\) moves any of the finitely many band edges by \(O(\log\log N/\log N)\). Enclose the shifts between two fixed wider and narrower bands, then let the width go to zero. The small-product removal has negligible averaged mass. The division by \(I\) makes the semiprime coefficient match the prime coefficient. This mean calculation gives no signed upper at a specified even integer.

[Independent source result](../../state/paper-endpoint-167.md) · Physical band comparison · Directed angular normalization.
