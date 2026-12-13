# A single positive pair count with a free integer variable

Batch 22. Paper implication from the [compact least-prime test](ford-compact.md) with [its scope corrections](audit-ford-compact.md). No GRH. No mixed prime–model input remains in the test. The needed upper bound on the prime pairs is **open**.

## 1. Statement

Use the notation $x=N/2$, $L=\log x$, $\Pi=x/(2L)$, $P(n)=1_{n\ {\rm prime}}\log n$, singular series $S$, and $a_n=P(N-n)/S$, $b_n$, $w_n=a_n-b_n$ of the [signed window](../scout/ford-window.md). Keep the fixed parameters $\zeta=.1663-2\varepsilon$, $0<\eta<\zeta/2$ and the finite partition from compact (2). Shrink $\eta$ before fixing the partition if needed. Put
\[
 \kappa=\eta/2,\quad R=x^\kappa,\quad
 G(u)=\sum_{d\le u}\frac{\mu^2(d)}{\varphi(d)},\quad
 W(r)=\left(\frac1{G(R)}\sum_{q\le R}\frac{\mu(q)c_q(r)}{\varphi(q)}\right)^2,
 \qquad c_q(r)=\sum_{d\mid(q,r)}d\mu(q/d).
\]
Use all integers $r$ in $\mathscr R=[x^{1-\zeta},x^{1-\eta}/2]$ and the entire prime interval $\mathscr P_r=(x/(2r),x/r]$ (prime entries only), $m_r=\#\mathscr P_r$. Write
\[
 F_r=\sum_{p\in\mathscr P_r} a_{pr},\quad
 V=\sum_{r\in\mathscr R}W(r)m_r,\qquad
 Q=\sum_{r\in\mathscr R}\frac{W(r)}{m_r}
       \sum_{\substack{p,q\in\mathscr P_r\\p\ne q}} a_{pr}a_{qr}.
\]
The pairs are ordered. The two linear forms are $N-pr$ and $N-qr$. Put $K=\lfloor1/\eta\rfloor$, $V_0=\log(\zeta/\eta)/\kappa$. Then
\[
 V=(V_0+o(1))\Pi,\qquad
 \boxed{\displaystyle\liminf_{\text{even misses }N\to\infty}
                (Q-V)/\Pi\ \ge\ \frac{10^{-6}}{4^K V_0}.}               \tag{1}
\]
The lower bound is meant on any unbounded sequence of misses. Thus an upper bound
$Q\le V+10^{-7}\Pi/(4^K V_0)$ for every sufficiently large even $N$ would suffice. The parameters are fixed in the limiting argument. The tolerance may be extraordinarily small. The statistic has no signed divisor coefficients outside the square, no prescribed factorization or roughness condition on $r$, and no least-prime condition on $p,q$. A comparison with a generic constant-times-sieve bound does not settle (1).

## 2. Mass and loss at small primes

The unsquared weight is $\sum_{d\mid r,d\le R}\gamma_d$ with
\[
 \gamma_d=\frac{\mu(d)d}{\varphi(d)G(R)}
      \sum_{\substack{j\le R/d\\(j,d)=1}}\frac{\mu^2(j)}{\varphi(j)}.
\]
Hence $\gamma_1=1$ and $|\gamma_d|\le1$ by adjoining all divisors of a squarefree $d$ to each $j$ in the numerator. In particular $W=1$ if $P^-(r)>R$. Its mean on an interval of length $H$ is given in sum form by
\[
 \sum_{r\in I}W(r)=H/G(R)+O(R^2).
\]
Indeed the main coefficient is the complete residue mean. The functions $c_q$ for squarefree $q$ are orthogonal by CRT, with mean square $\varphi(q)$, since $c_\ell(r)=\ell 1_{\ell\mid r}-1$. The remainder follows by expanding in divisor indicators. Also $G(u)=\log u+O(1)$ for $u\ge1$: convolve $1/n$ with the multiplicative function with prime values $1/(\ell(\ell-1))$, prime-square values $-1/(\ell(\ell-1))$ and higher prime powers zero. Its sum is one and it has absolutely summable logarithmic moment.

For a prime $\ell<y=\exp(L^{1/10})$, conditioning on $\ell\mid r$ cancels the terms indexed by $j,\ell j$ for $\ell\nmid j$, $j\le R/\ell$. Orthogonality on the remaining primes gives
\[
 \sum_{\substack{r\in I\\\ell\mid r}}W(r)\le
 \frac{H}{\ell}\frac{G(R)-G(R/\ell)}{G(R)^2}+O(R^2).
\]
The sum of these main bounds over $\ell<y$ is $O_\eta(H\log y/L^2)=o_\eta(H/L)$.

Exchange $p,r$ in $V$. For $x^\eta<p<x^\zeta$ the admissible interval for $r$ has length at most $x/(2p)$ and has this full length away from a factor two at either endpoint. For $p$ outside the stated range there are only possible endpoints. Mertens gives total length $(\log(\zeta/\eta)+o(1))x/2$. The total rounding error even for the small-prime calculation is $O(x^\zeta y R^2)=o(\Pi)$. This proves the assertion about $V$, and
\[
                    \sum_{r\in\mathscr R,\ P^-(r)<y}W(r)m_r=o(\Pi).
                                                                    \tag{2}
\]

## 3. Mean with one prime and no mixed hypothesis

Uniformly for $r\in\mathscr R$ with $P^-(r)\ge y$,
\[
                    \sum_{p\in\mathscr P_r} b_{pr}=(1+o(1))m_r.       \tag{3}
\]
Use the argument of [window (6)](../scout/ford-window.md) with $r$ now fixed, and prime variable at scale $x/r\ge 2x^\eta$. For each $\ell<y$ not dividing $N$ exactly one reduced class is forbidden. Primes dividing $N$ impose no condition since $p>y$ and $\ell\nmid r$. The inclusion-exclusion brackets of order $C\log L$ cost only moduli $x^{o(1)}$. Maximal Bombieri–Vinogradov for prime counts gives an error smaller than any fixed inverse log power relative to $m_r$ with the order chosen sufficiently high. The normalized multiplier is
$C_y\prod_{\ell<y,\ell\nmid N}(1-1/(\ell-1))/S=1+o(1)$ uniformly, including the Euler factors at $\ell\ge y$ dividing $N$.

The [window distribution bound (4)](../scout/ford-window.md) holds with the maximum over subintervals of $x/2<n\le x$, by the same maximal theorem and interval endpoint estimates. On expanding $W(r)$ and fixing $p,d,e$, the variable $n=pr$ lies in a subinterval and is a multiple of $p[d,e]$. All moduli are $\le x^\zeta R^2\le x^{.34}$, and the multiplicity is $\le\tau(m)^3$ for modulus $m$. These divisor losses are harmless. For the maximal discrepancy $E_m$ we have $E_m\ll x L/m$ there, so $\sum_{m\le x^{.34}}\tau(m)^6 E_m\ll xL^{65}$, using $\tau^6\le\tau_{64}$, and Cauchy with the unweighted distribution bound gives any prescribed log saving. Consequently
\[
 \sum_{r\in\mathscr R} W(r)F_r
 =\sum_{r\in\mathscr R}W(r)\sum_{p\in\mathscr P_r} b_{pr}
       +o(\Pi)\ \ge\ V-o(\Pi).                                      \tag{4}
\]
Only nonnegativity is needed where (3) is not applicable. The discarded diagonal in $Q$ costs at most $O(L^2)\sum W(r)$, which is $o(\Pi)$ by $m_r\gg_\eta x^\eta/L$ and the estimate for $V$. Thus
\[
 0\le \sum_{r\in\mathscr R}\frac{W(r)}{m_r}(F_r-m_r)^2
                    \le Q-V+o(\Pi).                                \tag{5}
\]

## 4. Matching the signed criterion

Remove from compact (2) all $r$ for which $(x/(2r),x/r]$ is not contained in a single band $[x^{u_j},x^{u_{j+1}})$, including endpoint coincidences. Only primes in $[x^{u_i}/2,2x^{u_i}]$ for some endpoint occur in the removal. For each such prime in the original sum $r$ has no factor below $x^\eta$. Apply [compact (5)](ford-compact.md) at $e=p$ with $U=x^{\min(\eta/2,.01)}$ and all local omission probabilities zero (that is, each additional sieve constraint is imposed). It gives $\sum_r(a_{pr}+b_{pr})\ll_\eta x/(pL)$ on this support, since $p>U$. The CRT error is still absorbed for $p<x^{.1663}$. The sum of $1/p$ over the finitely many boundary ranges is $O_{\eta,\Delta}(1/L)$. The entire loss, even after multiplication by $2^K$, is $o(\Pi)$.

The remaining $r$ are in $\mathscr R$. Set $A(r)=A_j(r)$ on each retained squarefree right support from compact (2) and zero elsewhere. Then $|A|\le2^K$ and $W=1$ there. By (3) and $V=O_\eta(\Pi)$, a miss forces
\[
                    \sum_{r\in\mathscr R}A(r)(F_r-m_r)
                              \ge(.001-o(1))\Pi .
\]
Cauchy bounds the square of the left side by $4^K V$ times the left side of (5). This proves (1). The same argument transfers any positive compact-test margin $c$ in place of $.001$, with $c^2$ in place of $10^{-6}$, provided the other support and coefficient hypotheses hold. A saving in an averaged statement over $N$ alone is insufficient.
