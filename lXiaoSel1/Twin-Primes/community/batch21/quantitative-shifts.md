# A shorter range for the two-list law and a free anchor

**Paper deduction, not an independent verification of the source theorems.** In [moving-prime, (1)](moving-prime.md) one may replace the range of H by
\[
                         X^{5/8+\xi}\le H\le X                         \tag{a}
\]
for every fixed \(0<\xi<3/8\). This includes every fixed mixed moment in the indicated conditional norm. The estimate in §1 also admits a completely arbitrary bounded function of one additional label **held intact**, not two independent prime tests on that label. For second moments of a single list, [short-pairs](short-pairs.md) reaches a lower exponent.

## 1. A weighted replacement

Use the same \(q,X,L,P,M_z,b,u\), and in this section take r uniform on **all** integers in \((H,2H]\). Let \(p_1,\ldots,p_t\) be distinct prime labels in \((P,2P]\), \(t\ge1\) fixed; write \(n_j=p_jq+2r+2i_j,\ i_j\in\{0,1\}\). Optionally take another distinct label \(p_0\) and put \(n_0=p_0q+2r\). For all complex functions of absolute value at most one, and every fixed \(A>0\),
\[
 \left|\mathbb E_{q,r} a(r)b_0(q)c(n_0)
       \left(\prod_{j=1}^t\Lambda(n_j)-\prod_{j=1}^t W(n_j)\right)\right|
       \ll_{A,t,u,\xi,z} L^{-A},                                    \tag{b}
\]
where c is 1 if absent, \(w=L^D\) for any sufficiently large fixed D (implicit constants may depend on D),
\(W(n)=\prod_{\ell\le w}\frac{\ell}{\ell-1}1_{\ell\nmid n}\).
At each \(n_j\) we can also insert an arbitrary common bounded factor on **both** products provided its total variation on \((PX,6PX]\) is at most one: the same proof permits an independent interval cutoff there (see below), then use partial summation. A bound of two in place of one changes only constants.

The input is [Teräväinen, arXiv:2610.03707v2, pp.1–2, Theorem 1.1 (1.3)–(1.5)](https://arxiv.org/pdf/2610.03707v2#page=2). For fixed \(k\ge2\), \(x\asymp PX\), \(J=\lfloor X^{5/8+\xi/2}\rfloor\), it gives, with \(I=(x,x+5J]\),
\[
    \|\Lambda-W\|_{U^k(I)}\ll_{B,k,\xi,D}L^{-B}
\]
for every fixed B if D is sufficiently large. Indeed \(5J\ge x^{5/8+\xi/3}\) eventually and \(w\le\exp((\log x)^{1/10})\); the source gives a positive fixed power of \(w^{-1}\) plus a stretched exponential, relative to its possible exceptional model. For a level-w real zero \(\beta\) of conductor \(f\le w\), Siegel's bound \(L(1,\chi)\gg_\epsilon f^{-\epsilon}\) (e.g. [Tao–Teräväinen, p.7](https://arxiv.org/pdf/2107.02158#page=7)) and \(|L'(\sigma,\chi)|\ll \log^2(2f)\) on \([\beta,1]\) give \(1-\beta\gg_D L^{-1/2}\) by taking \(\epsilon=1/(4D)\). The derivative bound follows by summing to f then Abel summing with partial sums at most f, since \(f^{1-\beta}=O(1)\). Thus the extra model term is bounded by \(O_D((\log L)e^{-c_D\sqrt L})\) pointwise, which also bounds its normalized interval norm. This use of Siegel is ineffective.

To see (b), take intervals of q and r of lengths \(\lfloor J/(2P)\rfloor,J\) respectively, including shorter end pieces. Each output on a rectangle lies in some I as above. Embed each input and output by its residue modulo a prime \(N\in(100(t+2)J,200(t+2)J]\). Extend all the weights by zero outside the corresponding intervals, including the congruence restriction on q. There are no aliases: all input and output intervals have length less than N and all outputs of points in the rectangle lie in their specified intervals.

Telescope one output at a time. With normalized averages on the cyclic group, each term is bounded by the target \(U^k\) norm of the embedded difference times the supremum norms of the other factors. Here \(k=t+1\) without the anchor or \(t+2\) with it. Indeed the other directions are q, r, the \(t-1\) other outputs and optionally the anchor. For each use a shift vector in its kernel, scaled to have target increment one; this is possible by nonparallelism since \(N>2P\). Average along that vector and apply Cauchy–Schwarz eliminating this direction, including all its previous translates. Repeating leaves precisely the target cube with independent steps. The embedded group norm is at most the normalized interval norm: each nonzero cube lifts uniquely to an integer cube by the base vertex and its k neighbours, since its alternating face sums of length four vanish as integers whenever they vanish modulo N. The integer cube count for \(1_I\) is at most \(N^{k+1}\). Optional cutoffs on the target itself cost \(O(\log N)\) by Fourier expansion of the embedded interval (geometric series), since a linear phase leaves \(U^k\) unchanged for \(k\ge2\).

The box-counting loss after restoring unnormalized sums is
\(O_{t,z}(N^2 P/J^2)=O_{t,z}(P)\), since \(H\ge J\). The other primes and model weights each cost \(O_D(L)\). Taking \(B>A+t+5\) proves (b). Imposing primality of r by its own weight and normalizing costs only \(O(L)\). In particular the \(L^1_r\) norm of the conditional q error is controlled by duality; this step requires arbitrary a, not just a constant. For true primes one may telescope \(\Lambda(n)/\log n\) and \(W(n)/\log n\) with the indicated variation allowance. Prime powers of exponent at least two contribute negligibly, uniformly even for fixed r: there are \(O((PX)^{1/2}\log(PX))\) such output values and q is unique for each.

## 2. Identification of the q model

Now take r prime, no anchor, and \(b_0=1\). With \(Q_\ell\) as in moving-prime and the labels still distinct, define
\[
  \beta_\ell=\mathbb E_{Q_\ell}\prod_{j=1}^t
                \frac{\ell}{\ell-1}1_{\ell\nmid p_jQ_\ell+2(r+i_j)}.
\]
Uniformly in r and labels,
\[
       \mathbb E_q\prod_j W(n_j)=\prod_\ell\beta_\ell+O(L^{-A})        \tag{c}
\]
if D is sufficiently large. Through z the conditions are fixed. For \(z<\ell\le w\) there are at most t forbidden classes since at \(\ell=p_j\) the slope vanishes; if the constant vanishes too, both sides are zero. Use adjacent Bonferroni orders near \(s=\lceil\log L\rceil\) and CRT. The model gap is bounded by
\[
       O((\log w)^t)\,(t\textstyle\sum_{\ell\le w}1/\ell)^s/s!
                      \ll_{A,t,D} L^{-A},
\]
and counting errors in the truncated sums cost \(O_{t,D,z}((\log w)^t (2tw)^{s+1}/X)\). Beyond w each local factor is \(1+O_t(\ell^{-2})\) except at divisors of
\(\Delta_{jk}=p_j(r+i_k)-p_k(r+i_j)\), where it is \(1+O_t(1/\ell)\). These determinants are nonzero since \(r>2P\). Thus the relative tail costs \(O_t(L/w+1/w)\) and the earlier factors cost \(O((\log w)^t)\). This proves (c).

We need convergence of the full product after label averaging, not just (c). For \(Y>\max(z,2t+2)\), the tail upper errors beyond Y can be bounded via the exponentials of constant multiples of
\[
 \sum_{\ell>Y}\ell^{-2}
   +\sum_{v}\sum_{\substack{\ell>Y\\\ell\mid v}}\ell^{-1},
 \qquad v=p_j\ \text{or}\ \Delta_{jk}.
\]
For lower errors a zero from a constant divisible at \(\ell=p_j\) is possible even though \(1/p_j\) is small. This event disappears in every finite moment after averaging r and the labels: \(p_j\mid r\) is impossible, and \(p_j\mid r+1\) has probability \(O(1/P)\) by Brun–Titchmarsh. All other lower errors satisfy the same reciprocal-prime bound using first-order inclusion-exclusion.

Average over prime r and uniformly random distinct p labels. For equal types the determinant factors as \((p_j-p_k)(r+i_j)\); for these factors and individual labels use [moving-prime §3](moving-prime.md). For differing types it is \(dr+c\) with \(d=p_j-p_k,\ c=\pm p_j\) or \(\pm p_k\), and \((d,c)=1\). A squarefree \(m\le H^{1/3}\) dividing this integer must be coprime to d and to c since r is prime above H. Hence its probability over r is \(O(1/\varphi(m))\) by Brun–Titchmarsh, uniformly in the fixed labels. Expanding the exponential as in that §3, the complementary divisor tail is \(H^{-1/3}(1+C)^{\omega(|dr+c|)}=H^{-1/3+o(1)}\) since \(\log H\gg L\). Thus all these upper products have bounded moments of every fixed order; Hölder also pays the zero event. The full product differs from the product through Y by a quantity tending to zero in every fixed finite norm as X, then Y, tend to infinity.

## 3. From individual tuples to the distribution

Apply (b) with any desired saving and (c) to the separated part of a factorial moment of total order t. The first error is negligible even in \(L^2_r\), by its \(L^1_r\) estimate and a trivial polylogarithmic supremum. Replace \(1/\log n_j\) in the nonnegative model by \(1/L\): the relative error \(O_t(\log L/L)\) costs \(o(1)\) in \(L^2_r\) by §2. There are \((uL)^t(1+o(1))\) ordered tuples. For fixed Y the labels in the corresponding finite product are asymptotically independent uniform units at every prime through Y by the prime number theorem for fixed progressions; this convergence is uniform in all r residues. Thus the separated conditional moment equals \(m_k(r)+o_{L^2_r}(1)\), by §2 and the model-tail argument of moving-prime §3. For \(t=0\) the assertion is exact.

Single-type ordinary moments of every fixed order are now bounded on average. By [diagonal §1](diagonal.md) the probability of a repeated label is \(O(1/L)\), unchanged in order after the fixed q restriction. Applying Jensen and Cauchy–Schwarz as in moving-prime §4 pays all omitted terms. The same Bonferroni sandwich and tightness argument there completes both statements of (1) in range (a).

A second use of (b) is to keep \(c(n_0)=1_{\mathbb P}(n_0)1_{\mathbb P}(n_0+2)\) untouched. It does **not** permit estimating the mean of this factor itself: all the other labels must be different from the anchor label.
