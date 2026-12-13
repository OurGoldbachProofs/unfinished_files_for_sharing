# R3b. Whole divisor strips by adapting both Vaughan thresholds to the least factor

Paper derivation for audit. This extends the R2 identity to a region where the cutoff product \(UV\) is strictly above the ordinary BV exponent, without requiring any factorization of d. The estimate is for the *actual* shifted von Mangoldt weight against the actual rough composite shells. It is not an estimate for the leftover signed sum, and is not a lower bound for twins.

## 1. Statement

Use the [R2 notation](../../round02/correlation/vaughan-reduction.md). Let b be the actual \(\Omega=2,3\) shell, either multiplicity separately or their union, \(I=(X,2X]\) and \(q=P^-(m)\in(X^{u_0},X^{u_1}]\), \(0<u_0<u_1<1/2\). Let
\[
 0<k_1<u_0,\qquad 0<k_2<\min(1-2u_1,(2-2u_1)/5).
\]
Take \((\kappa,v)\) equal to \((k_1,k_2)\) or \((k_2,k_1)\), \(U=X^\kappa,V=X^v\). Then
\[
 \sum_m b(m)\Lambda(m+2)
 =\mathfrak S M_b+\sum_{d>U,e>V}\mu(d)c_V(e)b(de-2)+O_A(X/L^A),
 \quad c_V(e)=\sum_{\ell\mid e,\ \ell>V}\Lambda(\ell).\tag{1}
\]
All parameters are fixed as X grows. Thus, in a sufficiently fine but fixed partition of each closed subinterval of \(1/6<u<1/2\), we may take
\[
 \kappa+v \ \text{arbitrarily close from below to}\ 
 \min(1-u,\ .4+.6u)>1/2.
\]
There is no uniform positive excess right up to either endpoint of this open interval.

## 2. Proof, including the small-prime factors of d and e

Vaughan's identity in R2 §3 is exact for every individual \(n=m+2>V\). Its first term has \(d\le X^\kappa<X^{1/2-\epsilon}\) for a fixed \(\epsilon>0\), so R2 §2 and partial summation supply \(\mathfrak S M_b+O_A(X/L^A)\). For the second term it suffices to show
\[
 \sum_{\substack{d\le U,\ell\le V\\d\ell\ \rm odd}}\mu(d)\Lambda(\ell)
 \left(\sum_{m:\ d\ell\mid m+2}b(m)-\frac{M_b}{\varphi(d\ell)}\right)
 \ll_A X/L^A. \tag{2}
\]
Even moduli give no hits since m is odd. As in [R3a §2](type-ii-paid-blocks.md), split \(m=qh\) with q prime, \(P^-(h)\ge q,\ \Omega(h)\in\{1,2\}\) into fine rectangles inside dyads \(N,M\), \(NM\asymp X\); this counts even \(q^2\) just once in the exact labels. The total effect of boundary rectangles is \(O_A(X/L^A)\): use ratios \(1+L^{-K}\), the absolute coefficient at k at most \(\sum_{\ell\mid k}\Lambda(\ell)=\log k\), and the Cauchy estimate there with \(a=u_0\). The same bound applies to the principal boundary. The replacement of the coprime principal mass by \(M_b\) costs \(O(X^{1-u_0}L^2)\), since every prime common to m and k is \(\gg X^{u_0}\). Neither d nor \(\ell\) is assumed rough.

Use [Pascadi, v2, Definition 4.3 and Proposition 4.4](https://arxiv.org/html/2505.00653v2#S4) with \(x=X,a=-2\), q in the N axis (prime on an interval, satisfying SW and the rough support as in R3a) and the h axis arbitrary 1-bounded with its actual shell restriction. Split d and \(\ell\) dyadically; assign \(Q_1\) to the variable with cap \(X^{k_1}\), \(Q_2\) to that with cap \(X^{k_2}\); \(Q_3\) carries only the value 1 in a bounded scale. The independent odd coefficients are \(\mu(d)\), \(\Lambda(\ell)/L\) and \(1_{\{1\}}\) respectively, permuting the first two as appropriate. Since \(N\gg X^{u_0},N\ll X^{u_1}\), the required exponents obey
\[
 Q_1/N\ll X^{k_1-u_0},\quad N^2 Q_2 Q_3^2\ll X^{2u_1+k_2},\quad
 N^2Q_2^5Q_3^2\ll X^{2u_1+5k_2}.
\]
All three have fixed slack from exponents \(0,1,2\); choose Pascadi's \(\varepsilon>0\) sufficiently small for factors \(1,15,40\). Absorb the O(polylog) splits and the L multiplier by increasing the log precision. This proves (2) without an absolute value *inside* the d and \(\ell\) sums.

The exact centered main is \(M_b\sum_{d,\ell\ \rm odd}\mu(d)\Lambda(\ell)/\varphi(d\ell)\) over the thresholds. For \(\ell=p^j\) the numerator correction \(1-1_{p\mid d}/p\) after separating totients must be retained. Both the full and p-coprime Möbius/totient d sums are uniformly log-power small at \(U=X^\kappa\) by R2 §3; summing \(\Lambda(\ell)/\varphi(\ell)\) costs \(O(L)\). Thus the whole second term is negligible. This proves (1). In particular **all** \(\ell>V\), including short \(e/\ell\), are retained by the exact identity, not by an unproved partial summation on a short interval.

## 3. Concrete full d deletions and the .175 window

For \(v=.20\) fixed, take both \(\kappa=.20\) and \(\kappa=.31\) in (1) on each of these q ranges:

| \(u_0,u_1\) | assignment at \(\kappa=.31\) | \(2u_1+k_2\) | \(2u_1+5k_2\) |
|---|---|---:|---:|
| .205, .22 | \(Q_1=\ell,\ Q_2=d\) | .75 | 1.99 |
| .315, .39 | \(Q_1=d,\ Q_2=\ell\) | .98 | 1.78 |

At \(\kappa=.20\) ordinary R2 alone suffices. Subtract (1) at those two \(\kappa\), **keeping v fixed**. For either q interval, the full \(X^{.20}<d\le X^{.31}\) strip contributes \(O_A(X/L^A)\); in particular the entire strip \(X^{.30}<d\le X^{.31}\) does so by comparing \(\kappa=.30,.31\) with the same assignments. There is no prime-factor selection on d. In the second q range the \(\Omega=3\) portion ends naturally at \(q\le(2X)^{1/3}\).

For \(X^{.175}<q\le X^{.20}\), split into five exponent intervals \((u_0,u_1]\) of width .005. Set
\[
 v=u_0-.0005,\qquad \kappa=.4-.4u_1-.0005.
\]
Then \(\kappa+v\) ranges from .502 to .514. This is an **adapted** residual with this v; it does not alone assert a whole-d deletion at the old \(v=.20\). At this new v one may remove an additional disjoint subfamily
\[
 d=rp,\quad X^{.155}<r\le X^{.165},\quad X^{.18}<p\le X^{.19}\ \text{prime}.
\]
Indeed \(d>X^{.335}>X^\kappa\); the proof of family 2 in R3a applies with the smaller ranges of r and p and with all \(\ell\le X^v\) (the worst exponent bounds only decrease). The log-complement proof there controls the full \(c_V(e)\) irrespective of \(e/\ell\).

## 4. Global bookkeeping

Use a *disjoint* q partition of the full .175 shell. On \(.175<u\le .20\) take the five cells above; on fixed compact portions of \(.20<u<.50\) use (1) with slack or the explicit strips just proved; on an endpoint tail use R2 unchanged. Write \({\cal T}_{\rm ad}\) for the sum of the resulting residuals, taking each q cell only once and, if desired, omitting the disjoint subfamily just paid. Then
\[
 L N(E_2\cup E_3)=\mathfrak S M_{23}+{\cal T}_{\rm ad}+o(X/L).
\]
The count is unweighted; the loss from logarithm variation and proper prime powers is as in R2 §4. With the .175 sieve pack the sufficient input remains \({\cal T}_{\rm ad}\le(.24-\epsilon)\mathfrak S M_{23}\). No numerical fraction of this target is proved by altering the thresholds. The useful change is a restriction on *which terms* an eventual estimate must cover, not a numerical upper bound on their net sign.
