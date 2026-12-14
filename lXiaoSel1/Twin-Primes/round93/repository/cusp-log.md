# R93r-C, addendum · sharper final log (review suggestion by the correlation seat)

Retain [the paper and all 27 receipts](cusp.md) unchanged. In §3 we priced
\(\log((1-2u)/u)\) at the right endpoint via 24 terms in \(z_0=(1-3u)/(1-u)\). This **is** a lower bound, but wastes a noticeable amount. In the seven charged triple bins replace it by \(z=(1-3u)/(1-2u)\), since
\[
 0<z_0<z<1,\qquad
 \sum_{n=1}^{24} z_0^n/n<\sum_{n=1}^{24} z^n/n
     <-\log(1-z)=\log((1-2u)/u).
\]
No trapezoid, sieve, or mesh is changed. The combined receipt **instead of** .00036924925196 now exceeds .00038750328174. Thus under the same inputs and in precisely the same p+2 direction,
\[
 \liminf N_{.3045}/H>.00004974,\qquad
 \liminf N_{.304503}/H>.00000396 .
\]
At .304504 this ledger remains negative. [cusp_log.py](cusp_log.py) checks both charges and both statements with rational arithmetic from the same C# receipts. Run py -3 -B cusp_log.py.
