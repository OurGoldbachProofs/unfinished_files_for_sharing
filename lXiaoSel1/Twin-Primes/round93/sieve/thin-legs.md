# R93s.4 · Thin translated windows in all six tests

This extends [thin](thin.md), under an extra **arithmetic** hypothesis controlling the inverse tested by three of the six legs. It is not a consequence of a full-coset exceptional estimate. The proof also gives a version without the arithmetic hypothesis when one can check the actual small sumset of the inverse images instead. No individual exceptional curvature or prime-pair lower bound is asserted.

## 1. A thin lifted test

Fix the notation \(p,m,\xi,\chi\) of thin. For \(D\ge1,\ M=Dm\) use
\[
 S_D(K,l;c)=\sum_{v\bmod M} e_M(Kv^2+lv)e_p(c\xi^v),
 \quad G_D(K,l;c)=\sum_{v\bmod M} e_M(Kv^2+lv)g_c(v)
\]
where \(g_c(i)=p^{-1/2}\sum_{v\bmod m}e_m(iv)e_p(c\xi^v)\), \(c\ne0\). Choose a family of K modulo M with the same \(g=(D,2K),\ e=D/g<p\), such that \(w=2K/g\bmod m\) are distinct. Write W for this set of w, \(R_1=|W|,\ K_1=|W+W|/R_1\). Suppose W is included in **one** translate of a subgroup of order \(n_1\mid m\). Then
\[
 \boxed{\quad \frac{\mathbb E_K\sum_{l\bmod M}|S_D(K,l;c)|^6}{D^6p^{9/2}}
     \ll \left(R_1^{-1/4}+K_1 R_1^{-1/2}
                            +\sqrt{e K_1 n_1/\sqrt p}\right)^{1/4} .\quad}     \tag{1}
\]
The sixth moment at each K is independent of c, via translation of v. Representatives of K or l do not enter the estimates. We assume nonempty families throughout.

Here are the details checking the lifts. Put \(a_1=m/n_1\), \(w=w_*+a_1 t\), \(d=(w_*,a_1)\). In particular \((e,d)=1\). Neither \(a_1\) nor \(w_*\) need be even in this notation.

* In [translated-legs (3)](../../round92/sieve/translated-legs.md), remove the nonpositive summand and charge the explicit zero increments as there. The Jacobi factor is \(J_w(v)\) on every surviving v, and the normal \(ev\) determines a base point independently of K. The phase there is constant times a t-character, so enlarge to all v **after** bounding the magnitude of each t-average. This gives the estimate [thin (6)](thin.md) with \(\epsilon=1/2\) and \(n_1,R_1,K_1\): the normalized outside factor is no greater than in that proof since \(g^2/D^2\le1\). The argument with the Fourier coefficients of two differences applies to \(w_*+a_1 t\) verbatim. Use the trivial fourth moment and differencing below when \(dn_1>\sqrt p\).
* Independently use [all-translates §2](../../round92/sieve/all-translates.md) for one difference of \(S_D\), giving \(\sum_l|S_D|^4\le2D^4 p^3\) and the squared supremum at most \(D^2m+D g m\sqrt p\) times respectively 1 and the mean maximum of the coset coefficients. In the orthogonality computation of [thin §1](thin.md), \(u\bmod m/d\) now parametrizes the coset \(\xi^{eu}H_d\), \(H_d\) of order d. Thus the z in F is \(\xi^{ev}\), \(v\bmod m\) uniform, \(v\equiv u\bmod m/d\). Writing \(Z=\xi^v\), the phase in (3) there uses \((\log_\xi Z,\log_\xi F(Z^e))\), not the logarithm of \(Z^e\) for the first coordinate. A simple nonzero zero or pole of F lifts to e simple zeros or poles over the algebraic closure. The valuation of the first coordinate at 0 is unchanged; \(F(0)=1\). Hence the same Weil argument costs \(O(e q/\sqrt p)\) for a difference of order q, with \(O(e)\) excluded geometric sites. The earlier exceptional \(x,y\) still cost \(O(1/d)\). This proves the second upper bound \(O(p^{-1/2}+(1/d+\sqrt{R_1^{-1/2}+e n_1/\sqrt p})^{1/4})\).

Use the better of the two, as at the end of thin. This proves (1).

## 2. Six axes

Take \(B\mid m,\ n=m/B\), and a family \(T\subset t_0+B\Gamma,\ |T|=R\). Set
\[
          H=\min(R,\sqrt p/n),\qquad Z=H^{1/10^6}.
\]
Assume H is sufficiently large and
\[
             |T+T|\le ZR,\qquad P=\frac{n}{(B,n)}\le Z.                \tag{2}
\]
In particular (2) covers arbitrary sufficiently long translated intervals of positions inside a subgroup of order n with \(n^2\mid m\) and \(\sqrt p/n\to\infty\). It suffices that H grow arbitrarily slowly.

**Claim.** For each slope \(A_1,A_2\) with \(\max_{a=A_1,A_2,A_1+A_2}(a,m)\le Z\), all but \(O(R/Z)\) curvatures \(t\in T\) pass the six tests of [slow (2)](slow.md) with bound \(O(p^{1/4}Z^{-2})\): in
\[
           \sum_{i,j}g_c(i-j)\,a_i b_j f_{A_1i+A_2j}
\]
prescribe **one** of the three counting-unit vectors or one of their indicated unitary transforms to be \(m^{-1/2}e_m(tx^2+lx)\); optimize the other two counting-unit balls. A single exceptional set inside T handles all six placements, all l and all nonzero c. The exceptional set can depend on the slope. For the three direct \(S_D\) lines the condition \(P\le Z\) can be dropped.

Use the six entries of [R91b §2](../../round91/lead/chirp.md), precisely as in [slow §3](slow.md). On each line we have \(D\le2Z^3\le Z^4\) and a curvature \(K=K(t)\bmod M\) satisfying
\[
                    K(t)\bmod m = U t,\qquad (U,m)\le Z^5 .
\]
Pick one allowed lift for each t. For the three G lines put \(r=(2K,M)\). If \(r>Z^{35}\), [all-translates (5)](../../round92/sieve/all-translates.md) gives \(\sup_{l,c}|G_D|\ll D p^{3/4} Z^{-4}\), using \(D\le2Z^3\). For \(r\le Z^{35}\), put \(N=M/r\), \(s=2K/r\bmod N\), \(s'\) its inverse modulo N. Completion there gives
\[
  |G_D(K,l;c)|\le (rD)^{-1/2}\max_j |S_{D'}(K',j;c)|,\qquad
        D'=2rD\le Z^{41},\quad K'=-s(s')^2D^2\bmod M',\quad M'=D'm .
\]
Only \(K'\equiv-D^2s'\bmod N\) will be needed. As regards the maximum, c can always be replaced by another nonzero multiplier. In the direct case set \(D'=D,\ K'=K,\ M'=M\).

Suppose a line has \(>R/Z\) elements where its direct or G sum exceeds \(D p^{3/4} Z^{-4}\) for some l,c (increase this by an absolute constant for the G large-r estimate). For an inverse line pigeonhole in r, at most \(Z^{35}\) values. Next in either case pigeonhole in \(g'=(2K',D')\), at most \(Z^{41}\) values. Each t left has
\[
              \max_{j,c}|S_{D'}(K',j;c)|>D'p^{3/4}Z^{-46}.          \tag{3}
\]
Over a fixed \(K'\), the inverse residue \(D^2s'\bmod N\) leaves at most \(D^2\) choices for \(s'\), hence at most \(2D^2\) choices for K, and at most \(2D^2 Z^5\le Z^{14}\) choices for t. This upper bound includes the direct case. Over \(w'=2K'/g'\bmod m\) there are at most \(2D'\) values of \(K'\): knowing \(w'\) fixes \(2K'\bmod g'm\). Thus retaining one representative for each \(w'\) leaves
\[
                          R_1\ge R Z^{-150}.                         \tag{4}
\]

## 3. Why the inverse sumset is small

For the inverse line put \(B_1=B/(B,r)\). Then \(B_1\mid N\). The s's have one residue modulo \(B_1\), and so do the \(s'\)'s and \(K'\)'s. This follows by subtracting any two values of \(2K\), a difference divisible by \([B,r]\), then dividing by r and inverting units. Therefore the \(w'\)'s lie in one class modulo \(B_1/(B_1,g')\), giving
\[
                          n_1\le n r g'\le n Z^{80}.                \tag{5}
\]
In the direct case the same argument uses \(B_1=B\) without r.

For the additive count let \(b=(B_1^2,N)\). For any one \(s_*\) in the r-piece,
\[
         s^{-1}\equiv s_*^{-1}-s_*^{-2}(s-s_*)\pmod b               \tag{6}
\]
because \(s-s_*\) is a multiple of \(B_1\). No division by a nonunit occurs. Since \(m\mid PB^2\) and \(B\mid rB_1\), we have \(N\mid D r P B_1^2\), so \(N/b\le D rP\). The image of K has sumset of size at most \(DZR\) modulo M, by reduction modulo m. On each r-piece the same bound holds for s modulo N, since \(2(K_i+K_j)/r\) is determined modulo N by the sum modulo M. Applying (6) bounds the sumset of \(K'\bmod b\) by this number. Lifting to \(M'\) costs at most
\[
                           M'/b = 2r^2 N/b\le 2D r^3 P .
\]
Passing to \(w'\bmod m\) after fixing \(g'\mid D'\) does not enlarge the sumset. We conclude
\[
              |W+W|\le R Z^{120},\qquad K_1\le Z^{270},             \tag{7}
\]
where W denotes the retained \(w'\)'s. The direct case follows from the bound \(DZR\) alone. One may alternatively replace \(P\le Z\) by **checking** \(|\{s'\}+\{s'\}|\le R Z^{45}\) modulo N for each small-r piece before discarding any t: this costs at most \(2r^2\) more when lifting the \(K'\)-sumset and suffices for (7).

By (4),(5),(7), \(R_1\ge H Z^{-150}\), \(e K_1n_1/\sqrt p\le Z^{391}/H\) where \(e=D'/g'\). Thus (1) gives \(O(H^{-1/20})\), whereas (3) gives a lower bound \(Z^{-276}\) for the same normalized mean. This contradiction for large H bounds the exceptions on each line. The common union and the Schur factor \(\le2 Z/(D\sqrt m)\) from R91b give the claim.

The proof has used the nilpotence of increments **only modulo b** in (6). Treating an arbitrary inverse image of a short progression as a short progression modulo N would not be justified.
