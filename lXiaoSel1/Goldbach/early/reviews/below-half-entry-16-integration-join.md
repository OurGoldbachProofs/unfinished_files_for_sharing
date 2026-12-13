# Below-half entry: exact summation and interval integration

This root integration note makes two orders explicit in workers/check-physical-below-half-entry-16/parent-answer.md. It uses that fresh check's original prime-scale SW, exact character decomposition and large-sieve estimate, without returning to the rejected Vaughan argument. No new estimate is claimed.

For k>=2, FIRST fix the cofactor k'. For each conductor dyad R<r<=2R with R>R0, restrict r<=D/k'. Extend this nonnegative character sum to the whole conductor dyad and apply the large sieve to the two sequences filtered by this fixed k'. The resulting bound T(R) is uniform in k'. Multiply by1/phi(k') and sum k'<=D/R. This costs at most O(log D)T(R). Only THEN sum conductor dyads. The filters vary with k', so applying the averaged large-sieve bound separately at each r would not be the justification. The resulting three terms and logarithmic budgets agree with the fresh proof.

For k=1 use a prescribed interval (u,v] inside [c x,C x]. Define

    Theta_q(t)=sum_{p<=t} log(p) [1_{p=N mod q}-1_{(p,q)=1}/phi(q)].

Center the supplied common-endpoint psi error across primitive classes as in the fresh proof, then remove prime powers with their SUM over q paid. Uniformly at every COMMON t in [u,v],

    sum_{q<=D,(q,N)=1}|Theta_q(t)|
       <<_K x/log^K x + D sqrt(x) log^2 x.

The support D<=x^(1/2-delta) makes the second term power-saving. Use Abel summation directly on (u,v]:

    sum_{u<p<=v} B_q(p)
      =Theta_q(v)/log(v)-Theta_q(u)/log(u)
       +integral_u^v Theta_q(t)/(t log^2 t) dt.

Every t in this integral is comparable to x, so the same BV level applies. Take the whole modulus sum before integrating. There is no claim of a cumulative prime-count estimate obtained by integrating down to2 while keeping the large D. The original geometric interval decomposition remains independent of q and pays only its stated mixed-derivative L1 cost.

The repaired branch therefore retains exactly the physical coefficient-size, smooth geometric chart, strict support, label and scale hypotheses of the fresh check. It does not establish these hypotheses for every marked or lower family. This is an integration note for the next assembled independent review, not a separate Astra acceptance or a numerical G(a) improvement.
