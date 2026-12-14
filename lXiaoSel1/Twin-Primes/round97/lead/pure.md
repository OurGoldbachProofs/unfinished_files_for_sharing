# R97e · The prime and the entire semiprime layer removed on fixed rough support

**Status.** A sufficient test on genuine integers with **at least three** prime factors and \(P^-(n)>X^{.01}\), the other axis being the genuine prime \(n+h\). In particular it reads no prime or semiprime input n, even indirectly through the new statistic's definition. It is not a proof of the required upper estimate. This is a different statistic, not an additive improvement to R97c or R97d.

## 1. Two centred incidence tests

Use [R97a](signed.md)'s dyads, one fixed \(h=2\) or \(-2\), \(c=.01,\ Y=X^c,\ x=\log_X P^-(n)\), \(H,[\,],B_X,G_c,F,\lambda,\Sigma_W\). In particular \([f]=H^{-1}\sum_{X<n\le2X} f(n)1_{\mathbb P}(n+h)\). On \(x>c\) put
\[
 u_1(n)=
 \begin{cases}
 1&x\le.182,\\
 -2&.182<x\le.206,\\
 (3\lambda(n)-1)/2&x>.206,
 \end{cases}
 \qquad b_1(v)=1-3\,1_{.182<v\le.206}.
\]
Also take the bare alternative \(u_0=b_0=1\). For a pair \((\alpha,t)=(2,.470)\) or \((1.1,.475)\), define
\[
 \mathcal R_p=\{r\ {\rm prime}:Y<r\le Y^\alpha,\ r\ne p\},\quad
 A_p=\sum_{r\in\mathcal R_p}(r-1)^{-1},\quad
 \nu_p(m)=\sum_{r\in\mathcal R_p}1_{r\mid m}.
\]
These are distinct prime **labels**, not a count with repetition. Uniformly \(A_p=\log\alpha+o(1)>0\). Put
\[
 M_i(n)=\sum_{\substack{p\mid n,\ p\ {\rm prime}\\ c<v_p=\log_Xp\le t}}
  b_i(v_p)\,D_2(\log_n p)\,(1-\nu_p(n/p)/A_p),\qquad D_2(z)=4z(1-z),
\quad
 T_i=[1_{\{x>c,\ \Omega(n)\ge3\}}\{u_i(n)F(n)-M_i(n)\}].
\]
The new summand uses **all** eligible incidences, not just the least, even for composite cofactors. For each sign separately the following paper bounds hold with the indicated prior inputs:
\[
\begin{array}{c|cc}
 (\alpha,t)&\liminf(B_X+T_1)>&\liminf(B_X+T_0)>\\\hline
 (2,.470)&.30041424&3.42345058\\
 (1.1,.475)&.43154772&3.55458406
\end{array}                                                         \tag{1}
\]
Neither mark list is contained in the other test with the same coefficients. In particular the second row uses much larger \(1/A_p\); even the two \(T_1\)'s are different observables. The numerical upper targets cannot be compared without their tests.

## 2. Per-row signed error at fixed powers

For each prime p in the above interval write
\[
 Z_p=[1_{\{p\mid n,\ x>c\}}\,(1-\nu_p(n/p)/A_p)],\qquad
 s(v)=\min\{16,100-200v,(100-175v)/3,50-95v\}-\alpha.
\]
Write \(\rho\) for Dickman. On either interval \(s(v)\ge3.35\). We claim
\[
 \sum_p\left(|Z_p|-\frac{1}{c(p-1)}
               \frac{2\rho(s(v_p)-1)}{s(v_p)}\right)_+=o(1).
                                                                      \tag{2}
\]
Thus for a prescribed p the sieve is **not** claimed exact. In particular the right endpoint is priced, not discarded.

For the unmarked positive count, sieve \(m=n/p\) through Y. For a marked count fix \(r\in\mathcal R_p\), write \(m=rk\), and sieve k through Y. These remove precisely the same forbidden small primes in the two cases, with model density \(1/(\ell-1)\) at each odd sieve prime \(\ell\le Y\); parity is automatic. There is no exclusion of \(p^2\) or \(r^2\): in the latter case k is allowed to contain r again, and the mark r is still counted only once. The deliberate omission \(r=p\) matches both \(A_p\) and \(\nu_p\). For each sieve divisor j the two moduli are \(pj,prj\), all odd and coprime to h.

Use [Maynard I v2, Thm 1.1, (1.3)–(1.5), p.3](https://arxiv.org/pdf/2006.06572v2#page=3) as in [R97c §2](quotient.md), **reversing which factor is small**. On a fixed v cell ending at w take first modulus j or rj, second modulus p. With sieve level \(X^{c(s(w)-\eta)}\), \(\eta>0\) small and fixed, the exponent of the first modulus is
\(z\le c(\alpha+s(w)-\eta)\). The three strict inequalities
\[
                   z+2w<1,\qquad12z+7w<4,\qquad20z+19w<10
\]
follow directly from the displayed minimum. For each ordered pair of moduli one recovers p, j and, if present, r: j uses primes only through Y, r lies above Y. Even if p is in the r-band, the **ordered** choice is covered in Maynard's sum. Equivalently after collapsing to the integer modulus there are at most two representations. This permits total absolute remainder at both endpoints and arbitrary subsets of p. Use a fixed finite v mesh at fixed margin; no maximum over adaptively moved distribution levels is needed.

The odd-root product is \((1+o(1))\mathfrak S_2 e^{-\gamma}/(c\log X)\). By the same linear-sieve upper/lower transfer as [R97d §1](marks.md) or [R96-L3 §3](../../round96/literature/staircase.md), for ratio \(s(w)-\eta\) the model unit in H normalization is \(1/(c(p-1))\), with the marked version divided by \(r-1\). The upper and lower multipliers are \(e^{-\gamma}\mathcal F\), \(e^{-\gamma}f\). Sum in r **before** subtracting: the marked model after division by \(A_p\) has exactly the unmarked unit. The price width is \(e^{-\gamma}(\mathcal F-f)=2\rho(s-1)/s\). Apply opposite endpoints to the two positive sums, selecting p separately on the two disjoint sets of positive excess of either sign. This does not double the price. First take X large, then remove the sieve tolerance, mesh and level margins using continuity and \(\sum_p1/(p-1)=O(1)\). This proves (2).

The same positive bounds give bounded total masses, so that \(D_2(\log_n p)=D_2(v_p)+O(1/\log X)\) may be used **in estimation only**. Therefore
\[
 \limsup |[1_{x>c}M_i]|\le
 E_i:=\frac8c\int_c^t |b_i(v)|(1-v)
                  \frac{\rho(s(v)-1)}{s(v)}\,dv.                       \tag{3}
\]
Indeed the prime reciprocal density is \(dv/v\), and \(D_2(v)/v=4(1-v)\). In this formula there is no factor \(1/(1-v)\): the sieve cutoff is to base X.

## 3. Algebra, the upper end, and what remains

Set \(A_i=[1_{x>c}M_i]\), \(U_t=[1_{\Omega(n)=2,\ x>t}F]\) including possible squares. There is no p in the marked range on a prime n. On a semiprime \(n=pq,\ p\le q,\ c<\log_X p\le t\), exactly one incidence is used, since \(q\ge\sqrt n>X^t\). Its cofactor q has no r in the mark list. Thus \(M_i(n)=b_i(\log_Xp)D_2(\log_n p)=u_i(n)F(n)\) **exactly**. If \(x>t\), no such incidence is present, and the entire semiprime contribution is \(U_t\) for either i. Squares belong here and have \(F=1\). On every other input the new statistic is the actual difference with no additional support. Hence on the finite dyad
\[
 \Sigma_W=-2B_X+T_1+A_1+U_t,\qquad G_c=B_X+T_0+A_0+U_t.              \tag{4}
\]
The prime coefficient left in both inequalities (1) is therefore **one**, not three.

Use [R76c §1](../../round76/correlation/cap.md) on true semiprimes with both factors above \(X^t\). Its fixed-box cap \(K=3.243310\) applies at these balanced exponents by expanding both axes as there, not by treating a half-length prime as a short axis. Squares cost \(O(\sqrt X/H)\); endpoint strips can be enlarged by a fixed margin and then shrunk. The ordinary semiprime density is \(dv/(v(1-v))\), so by positive fixed subdivisions and continuity
\[
 \limsup U_t\le K\int_t^{1/2}\frac{4v(1-v)}{v(1-v)}\,dv=4K(1/2-t).
\]
This is the only extra semiprime payment. In particular the middle W charge in R97a does not include the present top slice. For i=1 use [R97a (4)](signed.md)'s floor .79392356427062 for \(3B_X+\Sigma_W\); for i=0 use [R97a (1)](signed.md)'s 3.916959907991 for \(G_c\). Subtract (3) and the preceding upper edge once each. No R97b, c or d price is added. The bare case is a separate use of \(G_c\), not the W lower floor with a positive amount added back.

On any one row in (1), an upper bound on \(\liminf T_i\) strictly below the displayed number suffices for a positive \(\limsup B_X\): take that same subsequence in (1). We have **not** obtained such an upper bound. The test reads only \(3\le\Omega(n)\le100\) for sufficiently large X; even a count of the \(n+h\) prime hits with prime or semiprime n is not an input to evaluating it. The factor \(1-\nu_p/A_p\) can be negative. One may not remove small r or impose that p be least. On the original R96e and [R97r-A wide](../repository/wide.md) proxy families the new \(T_i\) vanish identically eventually, since on \(x>c\) only semiprimes can occur on those tables. They thus **fail** (1), rather than proving the new target false. Extra true-composite pools have to be checked separately.

## 4. Integer replay

Run [pure97.py](pure97.py). For \(M=10^4\), recursively upper-bound \(\rho(j/M)\) by the sum of the M preceding upper bounds divided by j, using \(z\rho(z)=\int_{z-1}^z\rho(y)\,dy\), round up in units of \(10^{-20}\), and cap by the previous bound. On each v interval of length \(10^{-6}\) take \(1-v\) on the left and s on the right, rounding \(M(s-1)\) down for the Dickman lookup. The middle endpoints are grid points. Round each term up in units of \(10^{-16}\). The resulting \((E_0,E_1)\) upper numerators are
\((1043121202781890,1043121202805890)\) and \((380448410582582,380448410606582)\);
the independent upper-edge fees are .3891972 and .324331. The script also checks (4) pointwise on a finite true sample with toy size thresholds, including repeated marks, by replacing individual logarithms with positive integers extended additively. This last check is not evidence for a limiting prime estimate.
