# SV stress test: binary labels on the actual output positions

**Scope.** This is a non-implication for explicitly specified tests, not a construction of primes or a counterexample to [SV](same-pool.md). Even after passing several first-order estimates, the sign can be determined entirely by the small-prime product. The extra information needed is not a square of the tested means.

## 1. Tests that can be satisfied together

Use the four cells, scales and notation of [SV §1](same-pool.md). In particular \(L=\log X,\ R=10^4,\ W=\prod_{\ell\le R}\ell\) over primes, \(Z=L\varphi(W)/W\). Fix any \(B>0\); then take any fixed integer \(m>\max(B+2,110)\). Set
\[
 w=L^B,\quad V(w)=\prod_{\ell\le w}(1-1/\ell),\qquad
 T(N)=1_{P^-(N)>w}/V(w).
\]
Here and below letters \(\ell\) in products denote primes. For each sufficiently large X there is **one** binary label \(\xi_N\) on each sampled integer output \(N=epq-2rs\) with the following properties.

* No output having a prime factor \(\le w\) is labelled 1.
* Fix any two distinct small slots \(i,j\), the values of **all** other slots including p and q, and any complex functions \(u(t_i),v(t_j)\) of modulus at most 1. Then
\[
 \left|\mathbb E_{t_i,t_j}
        u(t_i)v(t_j)\big(\xi_N\log N-T(N)\big)\right|\le L^{-50}.       \tag{1}
\]
The expectation uses the two original uniform prime cells. Additional small slots may be averaged with separate bounded weights by conditioning. This tests separated weights; it does not permit a joint arbitrary weight on the pair. It is not a restatement of all the tests of any external theorem.
* For the counts D defined with the labels in place of primality, uniformly in each e, r, s, and arbitrary subsets of the power cells of respective proportions \(u,v\),
\[
 D_{rs}(e;U,V)\le 2c_W(uv+1/(R-2))+o(1).                              \tag{2}
\]
This is stronger than the corresponding \(10/3\) cap in SV. Degrees in either direction, in the normalization there, are uniformly \(O(1)\). Each of the four \(\mathbb E_e D_{rs}=c_W+o(1)\).
* Yet at each e only one of the shift signs has any hits, and
\[
              \mathbb E_e[(A-B)^2]=4c_W^2+o(1)>3.99 .                 \tag{3}
\]

The labels are constructed separately for each X and fixed parameters. No agreement between different samples or with actual primality outside the tested small-prime restrictions is claimed.

## 2. A common binary assignment

All prime axes are disjoint for sufficiently large X. Since \(N\equiv-rs\bmod W\), a sampled output determines its shift; then unique factorization recovers every input. Thus the following randomization assigns an unambiguous bit even if one indexes by output rather than by tuple.

For each possible e choose independently one of the two shifts by a fair coin. Conditional on all these coins, put \(\xi_N=0\) for outputs with the other shift; for each eligible output use an independent Bernoulli variable of parameter \(2T(N)/\log N\). This is at most 1 for large X since \(1/V(w)=O_B(\log L)\) by Mertens and \(\log N=L+O_m(\log L)\).

For (1), on a single slice through slots i and j all products e are distinct. The centered summands before applying weights are therefore independent **unconditionally**, of size \(O(L)\). If \(n_i,n_j\) are the cell sizes, Hoeffding for each pair of real sign vectors at threshold \(L^{-50}/4\) has exceptional probability at most
\[
             2\exp(-c n_i n_j/L^{102}).
\]
There are \(2^{n_i+n_j}\) sign choices, and for fixed i,j at most \(\exp(O_m(L))\) ways to specify the other slots. Since each \(n_i\gg_{m,W}L^m/\log L\), a union bound over these choices and all ordered i,j gives probability \(1-o(1)\) of success. Convexity in each vector extends this to real entries in \([-1,1]\), and the four real products give (1) for complex weights.

For fixed e and power cells with \(n_p,n_q\) primes, write \(I=1\) for the chosen shift and 0 otherwise. Conditional on the coins, Hoeffding now gives
\[
 D_{rs}(e;U,V)=2I\,\frac{\varphi(W)}W
          \mathbb E_{p,q}1_U(p)1_V(q)T(N)+o(1).                       \tag{4}
\]
Indeed error \(1/L\) around the conditional mean costs at most \(2\exp(-c n_p n_q/L^4)\) per rectangle; \(2^{n_p+n_q}\) choices and the polynomial-in-L many fixed e cause no problem. Replacing \(L/\log N\) by 1 costs \(O_{m,B}((\log L)^2/L)\). This concentration argument also applies to **each individual vertex** with the full opposite cell, using \(n_p\) or \(n_q\) samples and no subset union there. Its exceptional probability still absorbs every possible vertex. Finally the fraction of e assigned each sign is \(1/2+o(1)\) with probability tending to one, e.g. by Chebyshev with tolerance the inverse fourth root of the number of e. All these events may be imposed simultaneously.

## 3. The truncated local model on arbitrary rectangles

For clarity we verify the following deterministic estimate for (4):
\[
 \frac{\varphi(W)}W\mathbb E_{p,q}1_U1_V T(epq-2rs)
      \ \le\ c_W(uv+1/(R-2))+o(1),                                    \tag{5}
\]
with value \(c_W+o(1)\) on the full rectangle. All prime factors of epq exceed w and those through R are automatically avoided on output. Let d run over squarefree numbers supported on \(R<\ell\le w\), including 1. Truncate inclusion-exclusion at \(J=\lceil100\log L\rceil\) prime factors. Every modulus needed, including the first omitted order, is at most \(w^{J+1}=X^{o(1)}\). The error after division by V(w) is smaller than every negative power of L, even with the subsets inserted. In fact the Bonferroni error is bounded by the positive sum at order \(J+1\). For fixed p, the density of q in any one class modulo d is \(O_W(L/d)\) by interval length and PNT in the fixed class modulo W. Thus the error is
\[
 \ll_{B,W} L\log L\,
        (O_B(\log\log L))^{J+1}/(J+1)!,
\]
using \(\sum_{\ell\le w}1/\ell=O_B(\log\log L)\). The same bound works with the roles of p and q exchanged.

For a single vertex with full partner class, prime Bombieri–Vinogradov in the partner variable replaces each indicated density by \(1/\varphi(d)\) with aggregate normalized error smaller than every negative power of L: the moduli \(Wd\) are distinct, far below half level, and all combined classes are reduced. The replacement tail is negligible by the same factorial argument with \(1/(\ell-1)\). After normalization the Euler product is
\[
 \frac{\varphi(W)}{W V(w)}
       \prod_{R<\ell\le w}(1-1/(\ell-1))
       =c_{W,w}:=\prod_{R<\ell\le w}(1-(\ell-1)^{-2})=c_W+o(1).
\]
This proves the full-rectangle value and the required uniform vertex control.

For arbitrary rectangles expand \(epq\equiv2rs\bmod d\) by characters and collect each primitive character of conductor f. Its coefficient, apart from a unit phase independent of d, is
\[
 b_f=\frac{\varphi(W)}{W V(w)}
       \sum_{\substack{f\mid d\\\omega(d)\le J}}\frac{\mu(d)}{\varphi(d)} .
\]
The factors multiplied by it are the normalized averages of \(1_U\chi(p)\) and \(1_V\chi(q)\) on the original cells. There is no imprimitive correction because all inputs are units. For \(f\le T_0=L^{10}\) the discarded tail of the coefficient is smaller than every negative power of L uniformly, by summing the absolute factorial tail over all d without requiring \(f\mid d\). Thus even summing over \(O(T_0^2)\) characters we can use
\[
             b_f^{\infty}=c_{W,w}\frac{\mu(f)}{\prod_{\ell\mid f}(\ell-2)} .
\]
In particular f=1 gives \(c_{W,w}uv\). On each power cell the normalized Gram matrix of the low primitive characters is the identity up to an operator norm \(o(1)\): distinct primitives give a nonprincipal product at a modulus prime to W, and prime Siegel–Walfisz for moduli \(\le WT_0^2\) gives arbitrary log savings after summing reduced classes and dividing by the prime-cell size. Hence Bessel and Cauchy bound the low nonprincipal contribution in absolute value by \(c_{W,w}\sqrt{uv}/(R-2)+o(1)\).

Finally for \(f>T_0\) use
\[
 |b_f|\ll_B(\log L)^2/\varphi(f)\ll_B(\log L)^2 f^{-1/2}.
\]
Indeed majorize the sum over multiples by the product of \(1+1/(\ell-1)\) and use the elementary lower bound on \(\varphi\). By the multiplicative large sieve over primitive characters through \(w^J=X^{o(1)}\), the sum of squared normalized averages on each cell is \(O_W(L)\): the length of the integer interval divided by the prime cell size is \(O_W(L)\), and the squared conductor cutoff is negligible against either interval length. Cauchy therefore bounds all high modes by \(O_{B,W}(L(\log L)^2 L^{-5})=o(1)\). This proves (5) since \(\sqrt{uv}\le1\).

## 4. Consequence and limitation

By (4)–(5) the full D values are \(2Ic_W+o(1)\), all errors uniform. Whichever sign was chosen, one of A and B is zero and the other is \(2c_W+o(1)\). Together with the balanced coins this proves all assertions, including (3). This example defeats a deduction from (1), (2), the four means and vertex bounds alone. Tests genuinely involving two outputs at **the same** e are not covered. Nor does it model a prime-power weight, all possible factorings outside the disjoint cells, or a single prime set across scales. The actual SV question is still open.
