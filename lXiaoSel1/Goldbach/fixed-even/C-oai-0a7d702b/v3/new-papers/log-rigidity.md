# Exact versus quantitative rigidity in the common-prime matrix

Local paper argument. Input [C4, section 1](../slopes/common-prime.md) with its [review](../audit-common-prime.md) and, separately, the indicated OpenAI statements at 0a7d702ba75db81ba09de7600adeefcd637588c1. These are implications from the stated transcendence inputs, not independent certifications of the 2026 manuscripts. No compilation.

## 1. A finite reduction with no transcendence input

Use the C4 setup with $N$ large, $L=\log N$, $\eta=10^{-6}$, $\sigma=10^{-5}$, $N^a\le K\le N^{1-a}$, $Q=N/K$, rows $k\in\mathcal J\subset[K,(1+\eta)K)$, prime columns $q\in\mathcal Q_b\subset[\sigma Q/(1+\eta),(1-\sigma)Q]$. Write $h=|\mathcal J|$, $m=|\mathcal Q_b|$. Both exceed $N^{a-o(1)}$ in the sense of lower bounds. A hit means $p=N-kq$ is prime. In particular $p\ge(\sigma-\eta)N$. Suppose every row has at least $cm/L$ hits, as it does in C4 if $N$ has no two-prime representation.

For a fixed row $k$, at most $C_a=\lceil2/a\rceil$ candidate columns divide $k$ since $q\ge N^{a/2}$ and $k<N$. Ignore these at a cost of at most $C_a h$ hits. Select each column independently with probability $1/2$ and retain exactly those rows divisible by no selected column. Each remaining hit survives with probability at least $2^{-C_a-1}$. Hence some submatrix contains $E\gg_a hm/L$ hits (with dependence on $c$ understood). Its products $kq$ are pairwise distinct. Indeed, $kq=k'q'$ with $q\ne q'$ would imply $q\mid k'$. Thus all primes on the surviving hits are distinct. No independence of prime events has been used.

## 2. A rigidity bound for arbitrary algebraic perturbations

Set $X_{kq}=1_{\{p\ \mathrm{prime}\}}\log p$ over the reals. By unique factorization, the logarithms of distinct primes are rationally linearly independent. Their complex exponentials are rational. The [Schanuel declaration](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Schanuel.lean#L11-L15) would thus make all $E$ logarithms algebraically independent over $\overline{\mathbb Q}$.

Add any matrix of algebraic entries and alter up to $s$ entries arbitrarily. If the resulting full $h$ by $m$ matrix has rank $d$, then
\[
                 E-s\le d(h+m-d).                                    \tag{1}
\]
Indeed the field generated over $\overline{\mathbb Q}$ by its entries still contains at least $E-s$ of the original logarithms. A rank $d$ matrix is determined rationally by the union of $d$ basis rows and $d$ basis columns with invertible common block $U$, since it equals $C U^{-1} R$. This uses only $d(h+m-d)$ entries. Rank zero is immediate. In particular, $s\le E/2$ forces $d\gg_a\min(h,m)/L\ge N^{a-o(1)}$. The perturbation can include arbitrary dyadic or integral entries with no height limit.

For a fixed rational prime $\ell$, the same proof works over $\mathbb C_\ell$ using $\log_\ell p$. All hit primes are different from $\ell$ for large $N$. An integral relation among their logarithms would give a positive rational $\ell$-adic unit in the kernel, hence a root of unity, so all exponents vanish by factorization. Alternatively, in [logarithmRelationIdeal](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/PadicLogarithms/AlgebraicIndependence.lean#L16-L37) all the displayed generators vanish by valuations at the hit primes. The attached measure uses constants depending on the tuple and degree. It supplies no uniform real separation for these growing matrices.

## 3. A test where exact rigidity coexists with excellent low-rank approximation

Take the growing rectangle of C4, $r=\lfloor\gamma L/\log L\rfloor$ rows with $0<\gamma<a$ and at least $N^{a-\gamma-o(1)}$ common hits. Discard at most $C_a r$ columns dividing any selected row. There remain $m'\ge N^{a-\gamma-o(1)}$ columns. Every entry is a hit with a distinct prime. Formula (1) on this rectangle now gives $s\ge(r-d)(m'-d)$ for any rank $d\le r$. This exact result is sharp: keep any $d$ basis rows and columns with invertible intersection and complete the remaining block by the corresponding rank $d$ product. Such a block exists by algebraic independence, including after an algebraic translation.

Yet the unperturbed real matrix admits, for any integer $j\ge0$, the entrywise expansion
\[
 \log(N-kq)=\log(N-Kq)-
 \sum_{i=1}^j \frac{(k-K)^i}{i}
                  \left(\frac q{N-Kq}\right)^i+e_{kq},
 \qquad |e_{kq}|\le\frac{10^{-j-1}}{0.9(j+1)}.                         \tag{2}
\]
Indeed $0\le(k-K)q/(N-Kq)\le\eta/\sigma=0.1$. The displayed main matrix has rank at most $j+1$, and its relative Frobenius error is at most $10^{-j-1}/(0.9(j+1)\log((\sigma-\eta)N))$. Thus even rank one gives relative error $O(1/L)$, and $j=\lfloor\sqrt r\rfloor$ gives a vanishing rank fraction with exponentially small error in $\sqrt r$.

This example is confined to the common-hit rectangle. It gives no such approximation to the sparse full matrix, nor to the signed residual in the tensor test. Algebraic independence controls exact identities. A transfer to the two-error tensor theorem would require quantitative control in the real error norm after allowing the grid error, and a route from that control to the arithmetic sign. Neither follows from (1). A proof of (1) alone cannot exclude a missed $N$, and the same calculation applies to other prime-rich matrices.
