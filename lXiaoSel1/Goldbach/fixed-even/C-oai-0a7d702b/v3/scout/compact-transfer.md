# Power-accurate truncation for a fixed compact window

V3 batch 01, 12 December 2026. These are source-level transfers and paper arguments. They concern a different weight from the [V1 alias obstruction](v1-alias-obstruction.md).

## Claim

Let $N$ be a sufficiently large even integer, $L=\log N$, and use Dirichlet GRH for inducing primitive characters of level dividing $N$, including RH at level one. Put $E(u)=e^{-1/u}$ for $u>0$ and $E(u)=0$ otherwise. Define
\[
 S(u)=\frac{E(u)}{E(u)+E(1-u)},\qquad
 W(u)=S(16(u-3/8))S(16(5/8-u)),\qquad
 f(t)=\int_0^\infty W(u)u^{-1/2+it}\,du.
\]
This fixed nonnegative symmetric bump has support $[3/8,5/8]$ and equals one on $[7/16,9/16]$. With $c=\int W^2$ and $M=\int W(u)^2\log u\,du$, set
\[
 K_{\rm cut}(N)=\frac{2}{\varphi(N)}
 \sum_{\substack{d\mid N\\d>\sqrt N}}\ 
 \sum_{\substack{\chi\bmod d\ {\rm primitive}\\\chi(-1)=-1}}
 \left|\sum_{\substack{\rho=1/2+i\gamma\\|\gamma|\le4096L^2}}
          N^{i\gamma} f(\gamma)\right|^2 .
\]
Count zeros of $L(s,\chi)$ with multiplicity, **including $\gamma=0$**. Then
\[
 cL+M-K_{\rm cut}(N)
  =\frac1N\sum_{\substack{p+q=N\\p,q\ \mathrm{prime}}}
    (\log p)(\log q)W(p/N)W(q/N)+O(N^{-1/2+o(1)}).
\]
An eventual upper bound $K_{\rm cut}(N)\le cL+M-N^{-0.49}$ would give $\gg N^{0.51}/L^2$ ordered pairs. No such upper bound is proved here.

## Source transfer

The [main repository's transfer file, lines 69–97](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/AlpogeLiLiuFixedSmoothPrimeZeroTransfer.lean#L69-L97) uses exactly this window. Let $Z_\chi$ be the complete zero sum and $P_\chi=N^{-1/2}\sum_{1\le n\le N}\Lambda(n)\chi(n)W(n/N)$ at level $N$. For $N\ge625001627654$, before the final weakening to $1/32$, analytic_verified at 586, stability_verified at 622 and projection_verified at 688 give
\[
 |Z_\chi+P_\chi|\le 2L/\sqrt N,\qquad
 \left|\mathbb E_-|Z|^2-\mathbb E_-|P|^2\right|
 \le 4L^2/\sqrt N+4L^2/N.
\]
Here $\mathbb E_-$ is the normalized odd character average. The high-tail statement at 1263–1292 omits central zeros from **both** pieces and bounds the change by $1/32$. The central formula at 286–316 gives a real-part identity for the **full** sum even if a central zero occurs. It supplies no small central multiplicity bound.

The full-moment arithmetic comparison follows from [Travor Liu, Proposition 2.3, p. 11](https://hexagonmath.org/pdf/2612.01049v1#page=11), or from the displayed estimates and the finite odd projection. In the second derivation the diagonal is $N^{-1}\sum_{(n,N)=1}\Lambda(n)^2W(n/N)^2$. Replacing $\Lambda(n)^2$ by $\Lambda(n)\log n$ costs $O(N^{-1/2}L^3)$ by prime-power counting. Restoring nonunits costs $O(N^{-1}L^3)$. Partial summation with $\psi(x)=x+O(\sqrt{x}\log^2(2x))$ under RH gives $cL+M+O(N^{-1/2}L^3)$. Removing proper prime powers in the reflected product costs $O(N^{-1/2}L^3)$ as well. A nonunit prime pair can only be $p=q=N/2$.

## All-order decay

The formulas for $E,S$ are [Mathlib SmoothTransition, lines 40–46 and 147–169](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/Analysis/SpecialFunctions/SmoothTransition.lean#L147-L169). The main repository checks eight derivatives. We need orders growing with the height.

For $x>0$ the circle $|z-x|=x/2$ satisfies $\Re(1/z)\ge2/(3x)$. Cauchy's estimate and $t^n e^{-t}\le n!$ give
\[
 |E^{(n)}(x)|\le n!(2/x)^n e^{-2/(3x)}\le 3^n(n!)^2 .
\]
Flatness covers nonpositive points. Write $D=E(x)+E(1-x)\ge e^{-2}>1/9$. If $r_n=\|(1/D)^{(n)}\|_\infty/(n!)^2$, Leibniz's rule gives $r_0\le9$ and $r_n\le18\sum_{j=1}^n3^j r_{n-j}$. Thus $r_n\le9\cdot57^n$ since $18\sum_{j\ge1}(3/57)^j=1$. Products multiply prefactors and add exponential bases in bounds of the form $AB^n(n!)^2$. Hence $S$ has constants $(9,60)$ and $W$ has $(81,1920)$.

On the support of $W(e^y)$, $e^y\le1$. The identity $(x\partial_x)^n=\sum_{k=0}^n S_2(n,k)x^k\partial_x^k$ and the Stirling number bound $S_2(n,k)\le\binom nk k^{n-k}$ give constants $(81,1921)$ after composition with the exponential. Indeed, choose one representative per block, then allocate the remaining elements, and use $k^{n-k}k!\le n!$. Multiplication by $e^{y/2}$ gives constants $(81,1922)$ on the support. Thus $H(y)=e^{y/2}W(e^y)$ has support length $\log(5/3)<1$, and integration by parts $n=\lfloor\sqrt{|t|/1922}/2\rfloor$ times gives
\[
 |f(t)|\le324\exp(-\kappa\sqrt{|t|}),\qquad
 \kappa=\log(2)/\sqrt{1922}.
\]
For $n>0$ use $(1922 n^2/|t|)^n\le4^{-n}$. The trivial bound covers $n=0$.

## Zero heights and conductors

[ZFT4.count_le, lines 50–53](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/AlpogeLiLiuFixedSmoothZeroFourthTail.lean#L50-L53) bounds the multiplicity count up to $H\ge12$ for a primitive character of conductor $d$ by $H\log(dH)$. The same file lines 35–48 gives equality of zero orders at positive real part away from 1 under change of level, using the [Mathlib finite Euler factor formula](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L149-L160). All deleted Euler factors are nonzero on the critical line.

On the dyadic bands $2^jT<|\gamma|\le 2^{j+1}T$ for $T\ge12$ the sum of absolute values on the full tail is
\[
 \ll T\log(2NT)e^{-\kappa\sqrt T}.
\]
After factoring out this expression the remainder is bounded by a constant times $\sum_{j\ge0}2^j(1+j)\exp(-\kappa\sqrt{12}(2^{j/2}-1))$. The full sum is $O(L)$ uniformly. At $T=4096L^2$ the exponential is $N^{-64\kappa}$ and $64\kappa>1$. The mixed square-error is $O(L^4N^{-64\kappa})$.

Every primitive character of conductor $d\mid N$ induces one character modulo $N$, preserving parity. See [Mathlib Basic, lines 309–378](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/NumberTheory/DirichletCharacter/Basic.lean#L309-L378) and the fixed odd-fiber count. The omitted lower conductors cost at most $O(L^2\sqrt N\,\tau(N)/\varphi(N))=N^{-1/2+o(1)}$. The preceding errors give the claim. The [OAI formulation for primitive zeros](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L179-L208) matches the strip condition directly. No cross-toolchain Lean import is asserted.
