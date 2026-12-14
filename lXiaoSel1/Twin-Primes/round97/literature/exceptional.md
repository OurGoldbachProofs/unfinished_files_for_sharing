# R97-L32 · The genuine tiny-minimum sharp term is confined to the central order

This is a paper deduction using [Hughes v1, Theorem 36](https://arxiv.org/html/2612.15815v1#S10) in the strength printed there (not just Theorem 12), [L31](occupied.md) and the elementary two-root upper sieve of [L25 §6](true-centre.md). In particular the full range of starts, not a conjectural uniformity in a fixed multiplier, is used. There is no assumption on which parity the actual shifted prime favours.

## 1. A true record estimate

Use \(h=\pm2,\ [F],H,L=\log X,\ell=\log L,\ Y=\exp(L^\kappa),\ b=b(n),\ j=\Omega(n/b)\), and \(D(n;\alpha,\rho)\) as in L31. Fix \(0<\delta<1/5\), \(0<\vartheta<1/2\), \(0<\kappa<\min\{\vartheta,(1-2\vartheta)/3\}\). Replace the spaced bands by **all** consecutive octaves
\[
   2^i L^\kappa<\log p\le2^{i+1}L^\kappa,\qquad i=0,1,\ldots,\quad
   2^{i+1} L^\kappa\le L^\vartheta .
\]
A cell \(C=(b,j,\mathbf m)\) records b exactly including powers, j, and the complete vector of numbers of distinct prime factors in the individual octaves. Write \(k(C)=\Omega(n)=\Omega(b)+j\). In particular \(b>1\) means \(P^-(n)\le Y\). Put
\[
 \mathcal A_C=\sup_{\delta\le\alpha\le1-\delta,\ |\rho|\le\delta/4}
              \left|[1_C D(n;\alpha,\rho)]\right|.
\]
Then for every fixed \(0<z<3\),
\[
 \boxed{\displaystyle
   \sum_{C:\, b>1} z^{k(C)}\mathcal A_C
      \ll L^{-1+\kappa+2z(1-\vartheta+\kappa)+o(1)}.}              \tag{1}
\]
No squarefree restriction is needed; one may impose it or separate the two cases. The real log exponent uses the full \(L=\log X\), not \(\ell\). The supremum permits the actual cut to vary between cells. The absolute value is **outside the signed sum in each cell**. No estimate this small is asserted for the sum with the absolute value taken at every n.

In particular, given \(0<\epsilon<1\), choose \(\vartheta\) sufficiently close to \(1/2\) from below, then \(\kappa>0\) sufficiently small. For
\[
 I(t)=1-t+t\log t,\qquad \gamma=\tfrac12\min\{I(1-\epsilon),I(1+\epsilon)\}>0
\]
we have
\[
 \boxed{\displaystyle
   \sum_{\substack{C:\, b>1\\|k(C)-\ell|\ge\epsilon\ell}}\mathcal A_C
                 \ll_{\epsilon,\delta} L^{-\gamma}.}                \tag{2}
\]
Indeed use (1) with \(z=1-\epsilon\) for the low tail and \(1+\epsilon\) for the high tail. Each exponent after removing the weights is
\(-I(z)+(1+2z)\kappa+z(1-2\vartheta)+o(1)\). Thus even for the exact sharp-cut \(A=D(n;1/2,0)\), the specified rows cost \(o(H)\) before normalization, **not** \(o(2^k H)\). Also (1) gives an \(L^{-1+z+\eta}\) bound for any fixed \(0<z<1\), \(\eta>0\), with suitably chosen fixed parameters. For \(z=1\) the corresponding \(L^\eta\) is not a saving.

## 2. Four starts and exceptional patterns

First discard \(k(C)>C_0\ell\) at cost \(O(L^{-10})\), with \(C_0\) sufficiently large depending on z. Indeed on odd n the local series for \(\tau(n)(z')^{\Omega(n)}/n\) at any fixed \(z<z'<3\) gives an Euler product \(\ll_{z'} L^{2z'}\) through \(2X\). Apply the factor \((z/z')^{C_0\ell}\) and pay \(O(L^2)\) for normalization. This also controls contributions of non-squarefree n on the discarded tail.

Apply [Hughes §10, Theorem 36](https://arxiv.org/html/2612.15815v1#S10) with its ratio 2 and the four starts
\[
                   w_1=L^\kappa/2^v,\qquad v=0,1,2,3.
\]
These exceed \(C_{\flat}\log L\) eventually and are at most \(L^\kappa\). Ignoring intervals below \(L^\kappa\), each start gives exactly one congruence class of octave indices modulo 4. For one such class, if it has at least K occupied octaves, the L31 estimate applies with *all* octave counts kept. To verify the refinement:
* For the transfer use the first \(K_0\) occupied octaves of this class above the lower cutoff. The other octaves and every remaining count are readable from the cofactor. No selected prime belongs to another octave. The assignment and not-earlier tests need not test any band below \(L^\kappa\); Theorem 36 is uniform in the specified subset. Use the same common mesh of slopes and the same Fourier factors as L31.
* All rough axes are still above Y in the model. Invert the full count vector across disjoint octaves; the model derivative bound L31 (3) is unchanged and the total expansion cost \(\exp(4\log2\cdot\#\mathrm{octaves})\) is a fixed power of L.

Take the saving in L31 large enough to absorb \(\max(1,z)^{C_0\ell}\); choose K afterwards. Thus outside \(O(L^{-10})\) only the cells meeting at most \(4(K-1)\) octaves remain. The class may be chosen separately for each cell, charging the four upper bounds once.

## 3. Two free primes on the exceptional cells

Fix one exceptional pattern of occupied octaves, meaning **only the indices**, not the counts. There are \(O((1+\ell)^{4K})\) patterns. Call an odd prime allowed if it is in the chosen octaves, below or equal to Y, or above the last full octave. For the set of allowed primes up to \(2X\), Mertens gives
\[
     \sum_{p\ {\rm allowed}}\frac1p
       \le (\kappa+1-\vartheta)\ell+O_K(1),                        \tag{3}
\]
since the last full endpoint is at least \(L^\vartheta/2\) in the log variable.

Select the cut in each retained cell once. Let \(p=P^-(n)\le Y,\ U=n^\alpha X^\rho\). Pair squarefree divisors with or without p. The exact surviving terms have
\[
     n=p d e,\qquad \mu^2(d)=1,\quad p\nmid d,\qquad U/p\le d<U .
\]
Here \(p\mid e\) is permitted. In particular \(d,e\ge X^{\delta/2}\) for X large. On \(k(C)\le C_0\ell\) the largest prime q of d and r of e both exceed \(M=X^{\delta/(3C_0\ell)}\). Discard n divisible by any prime square above M: their normalized charge is \(O(L^{O_{C_0,z}(1)}/M)\) by summing the multiples and using \(\tau(n)\le 2^{k(C)}\). Thus \(q\ne r\) and both are outside all recorded octaves. Write \(d=qD,\ e=rE\). For fixed \(p,D,E\) the cell, hence its actual cut, is already prescribed: b and all octave counts come from \(pDE\), and the two unrecorded primes add two to the order. This is why the separate suprema in (1) do not cost one copy of the estimate per b.

The q range implied by the cut has log width \(\le\log p+\log2\) once d is replaced by qD and \(X<n\le2X\) is used. Even when p is fixed the prime reciprocal mass of this interval with \(q\ge M\) is \(\ll_{\delta,C_0}\ell\log p/L\), by the prime upper bound on dyads. For each q the interval for r is \((W,2W]\), \(W=X/(pDEq)\); we need r and \(pDEqr+h\) prime. Whenever a solution is possible, \(2W\ge M\). Thus L25 §6 gives
\[
       \ll_{\delta,C_0}\frac{\ell^2 X}{pDEq L^2}
          \mathcal S(pDEq),\qquad
       \mathcal S(m)=\prod_{l\mid m,\ l>2}\frac{l-1}{l-2}
\]
for the count. The factors at p,q are bounded absolutely. Restrictions on D,E can now be dropped except that their primes are allowed, counting even repeated factors and primes shared between the sides. The total over one pattern after normalization is at most
\[
   \ll_{\delta,z,C_0} \ell^3
       \sum_{p\le Y}\frac{\log p}{pL}
       \left(\prod_{l\ {\rm allowed}}
         \left[1+\frac{l-1}{l-2}\frac{z}{l-z}\right]\right)^2
   \ll L^{\kappa-1+2z(\kappa+1-\vartheta)+o(1)}.
\]
Indeed the exact order weight is \(z^{3+\Omega(D)+\Omega(E)}\), \(\mathcal S(DE)\le\mathcal S(D)\mathcal S(E)\), and each local log equals \(z/l+O_z(l^{-2})\). The geometric series is valid down to \(l=3\). The pattern factor is \(L^{o(1)}\), proving (1).

**Limit.** For (2) the two untouched regions are the genuinely rough rows \(P^-(n)>Y\), including every twin input, and the exceptional patterns near \(\Omega(n)=\ell\). One cannot delete the latter merely by continuity at \(z=1\). The analogous small part in [R97v](../lead/records.md) is cut at a fixed power of X, and there is no claim that one can interchange its fixed-cut limit with this one.

**Check.** [exceptional97.py](exceptional97.py) tests four-start coverage, marked-cell recovery from the three pivots, repeated small factors, the strict cut and the two numerical tail margins. Only combinatorial checks use miniature bands.
