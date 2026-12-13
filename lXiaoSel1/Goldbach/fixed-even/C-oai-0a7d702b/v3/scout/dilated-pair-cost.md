# A norm loss for direct dilations of the signed least-prime test

Paper note, 12 December 2026. This checks an approach suggested by [Wang, Theorem A and Definition 6.1](https://zenodo.org/records/23694711), local text. His question concerns twin primes and edges of difference $2d$. The argument below concerns reflected pairs and arbitrary polynomial dilations on both sides. The conclusion applies to a single global operator-norm bound on a specified lift. It places no restriction on first establishing cancellation within the reflected sum.

Use $x=N/2$, $L=\log x$, $I=(x/2,x]$, the singular series $S=S(N)$, prime weight $P$ and model $P^\sharp$ of [the signed window](ford-window.md) and the real weight $J$ of [full-layer (4)](../round2/full-layer.md). Let
\[
 \mathcal R=\{n\in I:\ \mu^2(n)=1,\ x^\eta\le P^-(n)<x^{\nu-2\varepsilon}\},
 \quad U(n)=1_{\mathcal R}J(n),\quad V(m)=P(m)-P^\sharp(m).
\]
Here $\nu\in[.14956,.14970]$, $\eta<.10$ is fixed and $\varepsilon$ sufficiently small and fixed. Normalization by $S$ can be applied at the end.

## 1. Separate and joint masses

Uniformly for even $N$,
\[
 \sum_{n\in\mathcal R}|U(n)|^2\gg x/L,\qquad
 \sum_{x\le m<3x/2,\ m\text{ prime}} |V(m)|^2\gg xL,\qquad
 \sum_{n\in\mathcal R}|U(n)V(N-n)|\ll_{\eta} Sx/L .                  \tag{1}
\]
For the first inequality take $n=pqr$ with $p,q$ in the narrow but fixed power ranges $(.104,.106)$ and $(.440,.442)$ on the logarithmic scale to base $x$. Then choose $x/(2pq)<r\le x/(pq)$ prime. In (4) the empty subset and the three singletons have cutoff one. Every pair exceeds the support of the cutoff, and there are only two large labels. Thus $J(n)=-2$. The PNT for the last prime and the two positive harmonic sums for $p,q$ give $\gg x/L$ distinct integers. The second bound follows from the PNT since $C_y\asymp L^{1/10}$.

For the last bound $|J|\ll_\eta1$. Apply the two-root upper sieve as in [the compact proof §2](../round2/ford-compact.md) at $V_0=x^{\min(.01,\eta/2)}$ to $n$. Sift $N-n$ at $V_0$ for the prime term and at $y$ for the model term. For the latter only primes below $y$ remove two residues, with one removed at primes dividing $N$. The resulting unweighted counts are
\[
 \ll_\eta Sx/L^2,\qquad \ll_\eta Sx/(L\log y)
\]
respectively, since the local cost of coincident residues is at most a constant times $S$. Multiplication by $\log(2x)$ and $C_y$ proves (1).

## 2. A compression bound

Let $A$ be any matrix between two finite Euclidean spaces with unit coordinate bases and let $F,G$ be vectors on its row and column indices. For $n\in\mathcal R$ let $F_n$ be a restriction of $F$ to a set of coordinates, extended by zero. Define $G_m$ similarly for $x\le m<3x/2$. Suppose
\[
 \|F_n\|\le C\sqrt{L/x}\,|U(n)|\|F\|,\qquad
 \|G_m\|\le C\,|V(m)|\|G\|/\sqrt{xL}.                               \tag{2}
\]
There is no condition on the signs, shapes or ranks of the blocks of $A$. Then
\[
 \sum_{n\in\mathcal R}|\langle F_n,A G_{N-n}\rangle|
       \ll_{\eta,C}\frac{S}{L}\|A\|\|F\|\|G\|.                        \tag{3}
\]
Indeed each term is bounded by $\|A\|\|F_n\|\|G_{N-n}\|$. Use (2) and the last bound of (1). Consequently an upper bound formed only as $\|A\|\|F\|\|G\|$ costs a factor $\gg_{\eta,C} L/S$ relative to the *entire absolute mass of the target blocks*. This factor tends to infinity since $S\ll\log\log x$. The assertion also holds after separately replacing $V$ by $P$. With $P^\sharp$ alone both the norm and the diffuseness condition must be rescaled.

## 3. Independent dilation families

For example use any nonempty families $d,e\le x^\kappa$, with fixed $\kappa>0$, and coordinate sets $\{dn\}$ and $\{em\}$ for the respective restrictions. Independent dilation coefficients of arbitrary magnitudes and phases, possibly including extra labels and phases depending on the original input, satisfy (2) whenever
\[
   \|F_n\|\asymp B_F |U(n)|,\qquad
   \|G_m\|\le B_G |V(m)|,\qquad
   \|G_m\|\gg B_G |V(m)|\quad(m\text{ prime})
\]
with positive constants $B_F,B_G$ independent of $n,m$ but allowed to depend on $x$. For separated labels this follows by summing squares and (1). Even for folded labels, one coordinate $k$ has at most $2^{(1+\kappa)/\eta+O(1)}$ possible squarefree $n$ since each is a subset product of primes $\ge x^\eta$ dividing $k$. For the lower bound on $\|G\|$ only prime $m\ge x$ are needed, with bounded multiplicity since $em\le 2x^{1+\kappa}$. Thus summing the squares of the indicated restrictions over $n$ and over prime $m$ counts each coordinate a bounded number of times. This proves (2).

The normalization in this example excludes lifts whose separate norms are substantially reduced by cancellation before applying the matrix, as well as filters already using information about the simultaneous pair. Those possibilities, and estimates for a particular signed projection rather than the full norm, need different tests. In particular (3) does not apply to the centered dispersion calculation simply because that calculation also uses Cauchy–Schwarz.
