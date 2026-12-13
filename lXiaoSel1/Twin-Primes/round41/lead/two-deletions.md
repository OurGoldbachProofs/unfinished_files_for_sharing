# R41 · Keep the same large prime, erase two small coordinates

This is a deduction from [Hughes v1, Theorems 12 and 36, second estimates](https://arxiv.org/html/2612.15815v1#S10) as stated. Other analytic inputs are ordinary prime Bombieri–Vinogradov (BV), PNT and an upper sieve. We do not certify the preprint itself. Unlike [one deletion](../repository/one-deletion.md) we keep the large prime fixed when testing both signs. The extra deletion pays for the second moment.

## 1. Product sample

Write \(L=\log X,\ \ell=\log L,\ S=2\prod_{p>2}(1-(p-1)^{-2})\).
Let \(M=\lfloor\log\ell\rfloor,\ w_i=\ell^3 16^{i-1},\ P_i=\exp w_i\), for \(1\le i\le M\), and \(Q=X/\prod_i P_i=X^{1-o(1)}\).
Take uniform independent primes from the sets
\[
 p_i\in\mathcal P_i=\mathbb P\cap(P_i,(1+.1/M)P_i],\qquad
 q\in\mathcal Q=\mathbb P\cap(Q,1.5Q].
\]
Write \(E_i\) for averaging only \(p_i\), \(E_T=\prod_{i\in T}E_i\).
For \(h=2,-2\) put \(m=q\prod_i p_i,\ f_h=L\,1_{\mathbb P}(m+h)/S\). Then
\[
 \binom M2^{-1}\sum_{i<j}\|E_iE_j f_h-1\|_2^2\ll 1/M.                 \tag{1}
\]
In particular, choosing \(i<j\) uniformly and all other coordinates as above, with probability \(1-O(M^{-1/2})\), **the very same** \(q,d=\prod_{k\notin\{i,j\}}p_k\) support both asymptotics
\[
 \#\{(u,v)\in\mathcal P_i\times\mathcal P_j:dquv+h\ {\rm prime}\}
   =(1+O(M^{-1/4}))\,S|\mathcal P_i||\mathcal P_j|/L.                 \tag{2}
\]
All products are in \((X,2X]\). The successful pairs for the two signs can be chosen disjoint in both coordinates: deleting one row and one column costs at most \(|\mathcal P_i|+|\mathcal P_j|\), negligible here. Equal pairs are impossible by reduction modulo 3. There is no claim with a common u or v, nor that d can be prescribed.

## 2. Full K-coordinate cancellation

Use Hughes with \(c=2,\vartheta=1/3,\kappa=1/20,A=50,\nu=-h\); let \(K=K_0,B,C_\flat\) be the resulting fixed constants. The start \(w_1\) lies between \(C_\flat\log L\) and \(L^\kappa\); all M bands are present because \(w_M=O(\ell^{3+\log16})\). Put \(w\asymp L^{|B|+4}\) nonintegral. For any K-set T restrict the multiplicative weights on its bands to the indicated short intervals; the outer variable \(t=q\prod_{i\notin T}p_i\) recovers the tuple uniquely. The absolute outer sum permits restriction to precisely these t. The endpoint difference between m and \(m+h\) costs \(O(L)\) in the whole sum by unique factorization. PNT with its usual error gives grid size
\[
 N=|\mathcal Q|\prod_i|\mathcal P_i|=X/L^{1+o(1)}
\]
since \(\sum_i\log(Mw_i)=O((\log\ell)^2)=o(\ell)\). Thus
\(\|E_T(\Lambda-\Lambda_w)(m+h)\|_1\ll X L^{-50}/N\), where \(\Lambda_w(n)=1_{P^-(n)>w}/V(w)\), \(V(w)=\prod_{p\le w}(1-1/p)\). The integrand after averaging is \(O(L)\), so the squared norm in \(L^2\) is \(O(L^{-47})\).

Uniformly in the other coordinates, averaging the model over just one of the K primes gives \(S+O_A(\ell^{-A})\) for each fixed A. Indeed their product apart from this prime is a unit modulo all primes up to w. There is no forbidden reduced class at 2 and exactly one at every odd prime up to w. Bonferroni truncate at adjacent parities near \(100\ell\); the moduli are \(\le\exp(O(\ell^2))<P_i^{1/3}\). The factorial main-term tail with parameter \(\sum_{2<p\le w}1/(p-1)=O(\log\ell)\) is negligible. Prime BV with maximum residue, applied to the two endpoints, pays any powers of \(\ell\) after dividing by \(|\mathcal P_i|\asymp P_i/(Mw_i)\) and \(V(w)\gg1/\ell\). The main product is \(\prod_{2<p\le w}(1-1/(p-1))/V(w)=S+O(1/w)\).
Proper powers have grid count \(O(X^{1/2+o(1)})\), so are also negligible in squared norm after averaging. On primes \(\log(m+h)=L+O(1)\), giving a relative \(O(1/L)\) error on the nonnegative averaged prime contribution, already bounded in \(L^2\). We conclude
\[
                  \|E_T(f_h-1)\|_2^2\ll_A\ell^{-A}.                \tag{3}
\]

## 3. Uniform cost of a single average

For each i, \(\|E_i f_h\|_2^2\ll1\). Expand with two choices p and p' in its band. The diagonal costs \(O(L^2/|\mathcal P_i|)=o(1)\). Fix \(a=\prod_{k\ne i}p_k\), and take distinct p and p'. For an integer variable y in the q interval the three prime tests are
\[
                      y,\quad apy+h,\quad ap'y+h .
\]
Their joint upper bound is \(\ll Q D(2app'(p-p'))^3/L^3\), \(D(e)=\exp(\sum_{r\mid e,\ r\ {\rm prime}}1/r)\). Indeed there are exactly three forbidden classes off the displayed exceptional primes and at least one everywhere. This uses only the upper sieve, not the progression conclusion of [R40 §1](../../round40/repository/common-progression.md). For instance use the upper fundamental lemma in dimension three to \(Q^{1/s}\), fixed sufficiently large s, level \(Q^{1/2}\); the CRT remainder is \(\ll\sum_{d\le Q^{1/2}}3^{\omega(d)}\ll Q^{1/2+o(1)}\) with divisor bounds equally harmless. If all classes are covered at a small prime there are no hits. Comparing local products by Mertens gives the bound even for subpower p and p'.

Here \(D(2app')\ll1\). Also \(\mathbb E_{p'\ne p}D(p-p')^3\ll1\) uniformly. Expand over squarefree \(n\mid p-p'\) with coefficient \(\prod_{r\mid n}(e^{3/r}-1)\le C^{\omega(n)}/n\). The terms \(n>P_i^{1/4}\) cost \(P_i^{-1/4+o(1)}\) pointwise by divisor bounds. For smaller n use prime BV at the two endpoints in the reduced class p modulo n. The coefficients are absolutely bounded, the interval length exceeds \(P_i/\log P_i\), and \(\sum C^{\omega(n)}/(n\varphi(n))<\infty\). Dividing the three-form count by \(|\mathcal Q|\asymp Q/L\) now proves the assertion with the normalization in §1.

## 4. Projection

Set \(g=f_h-1\). Orthogonally decompose
\[
   g=\sum_{U\subseteq[M]}g_U,\qquad
   g_U=\prod_{i\in U}(I-E_i)\prod_{i\notin U}E_i g .
\]
The coordinate q is a parameter throughout, included in the final norm. Write \(j_U=M-|U|\). By (3), the sum of squared norms for \(j_U\ge K\) is at most
\(\sum_{|T|=K}\|E_Tg\|_2^2\ll_A\binom MK\ell^{-A}=o(1/M)\).
For all other terms, \(\binom{j_U}{2}\le Kj_U/2\), and
\[
         \sum_U j_U\|g_U\|_2^2=\sum_i\|E_i g\|_2^2\ll M
\]
by §3. Since a component survives exactly \(\binom{j_U}{2}\) pair averages, (1) follows. Chebyshev and a union bound prove (2). This argument does not make the untreated norm of g bounded; the same estimate cannot simply be repeated with only one deleted coordinate.
