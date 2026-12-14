# R97ℓ · Finite incidence and marked-square receipt

Run **py -3 -B annulus97.py** with [bulk97.py](bulk97.py) present and Python assertions enabled. SHA-256 of [annulus97.py](annulus97.py): 62C1D7D9490FA6EDCFB46AED5466F395CEF209B1E7389A579A710CCEBFFBC422.

1. The rational tests for [annulus.md](annulus.md) §§3–5 give kernel caps \(3889/4000,175/192\), each strictly below one. The least exponential margin, prior to absorbing fixed polynomial factors, exceeds \(1/80\). Logarithms use ten positive atanh terms with the geometric tail.
2. On the discrete partition measure of [bulk-card.md](bulk-card.md), a marked part \(1\le r\le d<\min(n,U/4)\) incurs the factor \(b_r(\lambda)/z_\lambda=1/(r z_{\lambda\setminus r})\). For \(f(l)=(1-4l/U)_+\), its total marked mass after summing \(r\le d\) is exactly
\[
 \sum_{r=1}^d \frac1r \sum_{l=0}^{n-r-1}
     \left|\nabla f(l)-\nabla f(l+r)\right|^2\le 16d/U^2.
\]
The inequality follows by monotonicity of \(\nabla f\in[0,4/U]\): replace one factor by \(4/U\), then telescope. All 700 triples \(n,U,d\) in the script pass.
3. For the labelled slots of every partition of 14, 20 and 24, divide each part by the total. The squarefree shape identity (2) gives 2,337 exact comparisons, of which 1,975 have nonzero \(F-A\). Equal part sizes represent **different slots**, not powers of a shared prime.
4. Enumerate actual squarefree composites n at \(X=2^{18}\) with \(n+h\) prime. For exact checks on those factor lists only, replace the exponents by rational surrogates: a prime p receives part \(2\lfloor8\log_2p\rfloor\), divided by the sum of all parts. Use the strict half cut and separately a toy window \(3/50<x_S\le49/100\). Both signs at orders at least five occur in this toy window. Counts below are not evaluations of the asymptotic bound, its true logarithms, or its limiting k-dependent cutoff.

|h|all composite rows|order three|negative A there|order at least five|positive, negative window sum there|
|--:|--:|--:|--:|--:|--:|
|−2|13165|5305|1252|254|48, 205|
|+2|13154|5215|1215|258|43, 214|

Combined digest: 54403fb94639996dbb4cc1cc7644f83e60eb3a95a7ca19f21dc511fd0e2bd581.
The positive and negative signs refer to \({\cal P}\), before its minus sign in \(Q_k\). The genuine signed inequality for \(Q_k\) remains open.
