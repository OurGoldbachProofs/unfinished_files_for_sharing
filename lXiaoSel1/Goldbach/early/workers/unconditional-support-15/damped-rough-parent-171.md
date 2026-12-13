# One damped reflected moment sufficient for prime Goldbach

Let \(R=P+Q\) count rough prime or semiprime complements \(n=N-p\) with \(P^-(n)\ge n^{1/5}\), and \(T,U\) count the rough rank-three and rank-four complements respectively. With a weak endpoint, rank five requires \(n\) to be a perfect fifth power of a prime and gives \(O(N^{1/5})=o(H_N)\); one can instead choose the strict inequality throughout. Prime squares and all multiple factors use their true ranks. On this source define \(F_N(t)=\sum_{p,\ n\ {\rm rough},n\ge2}(-t)^{\Omega(n)}\). Exactly up to that endpoint error,
\[
 F_N(t)=t^2 R-t(1+t)P-t^3 T+t^4 U .
\]
The current rough Chen certificate gives \(R>1.03H_N\) and the classical rank-three upper price \(T\le(8\cdot .406264+o(1))H_N\). The quantitative upper is for the moving threshold as well: on \(n>N/(1+\log N)^{12}\) replace the fixed cutoff by \(N^{.2-\epsilon}\), then let \(\epsilon\) decrease to zero. Complete product angular bounds are continuous at the fixed cutoff; the small products contribute \(o(H_N)\).

At \(t=1/5\) these bounds yield
\[
 \liminf P/H_N \ \ge\
  \bigl(.0412-.008\,(8\cdot .406264)-\limsup F_N(1/5)/H_N\bigr)/.24 .
\]
Thus a one-sided \(F_N(1/5)\le .015H_N\) for all sufficiently large even \(N\) would imply \(P>.00082 H_N\) eventually. In particular it suffices to show the rough moment is nonpositive. The signed input is open. These constants are derived from the [rough Chen certificate](astra-rough-chen-170.md); its status is tracked in [the independent review](astra-independent-rough-172.md).

The Goldbach mother theorem does include the exact damping function \((-t)^{\Omega(m)}\) at all \(t\in[0,1]\). Its unit sample uses intervals, small congruence classes and the divisibility condition \(d^2\mid N-p\), with one bound of scale \(\pi(N)/\log\log(N+16)\). Our required signed half-line bound uses the actual least-prime-factor screen on \(N-p\) and the much sharper \(H_N\) scale. At \(N=2^k\) the ratio of the published scale to \(H_N\) already grows on the order of \(\log N/\log\log N\). Using the unit theorem at \(t=1/5\) does not discharge this additional arithmetic estimate. [Exact pinned theorem](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/e6b4efa34a9ef792fc51b7735a47019b8856c593/lean/Conjectures/Goldbach/LiouvilleReflectedMoments.lean#L35331).
