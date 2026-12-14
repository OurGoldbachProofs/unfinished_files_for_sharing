# R95-L3. A second quadratic price on the remaining quotient

Paper calculation, keeping the signed and the positive prices separate. **Replacing** [L1](strong-quotient.md) on a subinterval (not adding a saving to [L2](marker-tv.md)), we get for either sign of h:
\[
\begin{array}{c|rrrrr}
 e&.00003&1/21&.163&.169&.182\\ \hline
 \limsup U((0,e])\ <&.000484591&.773979&2.614588&2.708574&2.911969
\end{array}                                                           \tag{1}
\]
Here \(H=\mathfrak S X/\log^2X,\ \mathfrak S=2\prod_{\ell>2}(1-1/(\ell-1)^2)\) over primes, brackets sum over \(X<n\le2X,\ n+h\) prime and divide by H, h fixed 2 or −2. \(F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2\), U is the bracket of F on squarefree pairs and triples with least factor in the indicated \(\log_X\) interval. The old respective last two ceilings were 2.777106 and 2.980501. The ordinary value for .182 is still only 1.570262… . No twin-prime lower bound follows.

## 1. True shifted quadratic marked law

For fixed \(0<l<b\le1/21\), odd prime p, \(x=x_p=\log_X p\), we have
\[
 \sum_{X^l<p\le X^b}
 \left|[1_{p\mid n}F(n/p)]-\frac{4}{(p-1)(1-x)}\right|=o(1).             \tag{2}
\]
This is **all** quotients, with signs, and p is not initially required to be least. For \(m=n/p,\ r=1/2-\delta,\ 0<\delta<1/10\) fixed, first take \(4(r-\log_m d)_+^2\) in place of the kernel defining F(m). Use [Maynard I v2, Theorem 1.1, p.3](https://arxiv.org/pdf/2006.06572v2#page=3) exactly as in [L2 §3](marker-tv.md): on a sufficiently fine fixed power cell \([u,v]\) the respective limits \(X^v,(2X^{1-u})^r\) for p and d meet (1.3)–(1.5) strictly after a choice of margin depending on \(\delta\). The derivative with respect to a common endpoint y is \(O(1/y)\), splitting \(p\mid d\) in the model costs \(O(X\log^{O(1)}X\sum_{p>X^l}p^{-2})\), and the odd Möbius moments used in [LD12 §1](../../round89/long-divisors/riesz.md) give
\[
 \sum_{d\ {\rm odd}}\frac{\mu(d)}{\phi(d)}
      4(r-\log_{y/p}d)_+^2
   =\frac{8r\mathfrak S}{\log(y/p)}+O(L^{-2}),\qquad L=\log X.
\]
Thus the coefficient in (2) is first \(8r\). To restore r to 1/2 the exact difference on each quotient is \(8\int_r^{1/2}R_v(m)\,dv\), for L2's linear ramps. Use L2 (4) with D=p and v constant under each such sum: the full expense is \(O(\delta\sum 1/p)=O_l(\delta)\). Take \(X\to\infty\) before \(\delta\downarrow0\).

## 2. Charging the negative part, with its extra mark

Use \(d\xi=dx/(x(1-x))\) and \(K=3.243310\). Put \(D_j=\sum_S(-1)^{|S|}(1-2\sum_{i\in S} y_i)_+^2\) on \(\sum_{i=1}^j y_i=1,\ y_i>0\), and \(d\nu_j=dy_1\ldots dy_{j-1}/(j!\prod_i y_i)\). The total **ordinary** negative mass is bounded explicitly:
\[
 \begin{split}
 N:=\sum_j\int(-D_j)_+d\nu_j
 &= I_3-1+\sum_{j\ge7,\ j\ {\rm odd}}\int (D_j)_+d\nu_j,\\
 I_3&=4\log2-\pi^2/6,\qquad
 C:=4+KN<4.563423663 .
 \end{split}                                                         \tag{3}
\]
Indeed by [LD12 (8),(9) and §4](../../round89/long-divisors/riesz.md) the total signed mass is 4, the first three masses are \(1,2,I_3\) with positive sign, even j above two vanish and \(D_5\le0\). [LD31 §5](../long-divisors/phase.md) puts the **ordinary integral** on the right times K below .149400042, by the same positive part calculation as [LD13 §2](../../round90/long-divisors/prices.md). No estimate on \([F(n)]\) is silently used for a different prime test.

Here is the transfer needed:
\[
 \limsup_X\sum_{X^l<p\le X^b}[1_{p\mid n}(-F(n/p))_+]
 \le KN\int_l^b d\xi.                                                \tag{4}
\]
* For \(Y=X/p,\ m=n/p\), [LD12 §2](../../round89/long-divisors/riesz.md)'s estimates (1) for the absolute tail and (5) for a small quotient factor hold with normalization \((\log Y)^2/Y\) and true condition \(pm+h\in\mathbb P\), uniformly in these p. Indeed the only such entry of its proof is (3), counting a last prime s in \(m=Ms\): \(s,pMs+h\) has at most the additional factor \((p-1)/(p-2)\le2\) in that upper sieve, including the case \(p\mid M\). The square and repeated-factor arguments are unchanged. Returning to H costs \(O(1/p)\), summable on the fixed band. Thus high quotient layers can be dropped uniformly as their cutoff grows, then treated on compact simplices one fixed layer at a time. Rows \(p^2\mid n\) cost \(o(1)\) here by \(p>X^l\) and the divisor bound.
* For a compact j-layer of m multiply the [LD12 (6)](../../round89/long-divisors/riesz.md) product-box argument by **one further genuine prime variable** p, not by an untested sign. Equivalently partition the full \(j+1\) prime simplex by which prime is marked and by the other ordered normalized exponents. The least prime of the full box is a genuine SW axis bounded below by a fixed positive power, at most \(X^{1/(j+1)+o(1)}\); the remaining product has bounded multiplicity. The input [batch30 §2](../../community/batch30/least-band.md), [R76c](../../round76/correlation/cap.md) used in LD12 therefore gives K times the ordinary price on each box where \(j\ge5\); smaller squarefree layers have no negative charge. In the ordinary measure, marking sums over all \(j+1\) choices. With exponents \(x,(1-x)y_1,\ldots,(1-x)y_j\), the Jacobian \((1-x)^{j-1}\) and the choices give exactly \(d\xi\,d\nu_j\). Approximate continuous positive parts by boxes before removing compact cuts. This proves (4).

Consequently (2) gives at most \(C\int_l^b d\xi\) for the total positive marked quotient. Keeping just occurrences when p is least and n is a pair or triple only decreases that price. In a pair the quotient has value 1. For a triple with exponents \(x\le y\le z,\ t=\log(z/y),\ u=y/(y+z)=1/(1+e^t)\), it has value \(4u(1-u)\). Thus, using the unweighted pair and triple hit densities \(u_2(x),u_3(x,t)\) against \(d\xi,d\xi\,dt\) on compact bands as in [R94d](../../round94/literature/least-low.md), every limiting measure obeys a.e.
\[
 u_2(x)+\int_0^{T(x)}4u(1-u)u_3(x,t)\,dt\le C,
 \quad T(x)=\log((1-2x)/x).                                         \tag{5}
\]
The interval bound implies this by differentiation; it suffices to impose rational endpoints first. Changing x from \(\log_Xp\) to \(\log_np\) in continuous box weights has vanishing cost. The K pointwise bounds and absence of atoms at cutoff curves follow from the same box upper inputs, not from signing the initial restriction in (2).

## 3. Dual intersection, before taking absolute prices

Write \(A(t)=u_2+\int_0^t u_3\), with its pair atom at 0. Extend by constants after T. On \(x\le1/21\), let
\[
 c=(.6-x)/(1-x),\quad t_s=\log(s/c-1),\quad
 G(s)=\int_3^s\frac{\log(v-2)}{v-1}dv .
\]
By [L1 (3)](strong-quotient.md), \(A(t_s)\le2(1+G(s))/c\) throughout \(3\le s\le4\), and after \(t_4\) the slope costs at most K. Use the elementary dual \(\lambda=11/20\). The target U is \(4\int\) of the price with pair weight 1 and triple weight \(\rho_x(t)\le2u\) ([R94d §3](../../round94/literature/least-low.md)). Subtract \(\lambda\) times (5) on the coefficient side. The residual is dominated by the decreasing
\[
   g(t)=(2u-4\lambda u(1-u))_+,\qquad
   g(0)=1-\lambda,\qquad g(t)=0\ \text{if } u\le1/11 .
\]
Give A the majorant \(2/c\) up to \(t_3\), the moving price above to \(t_4\), then slope K. Its integral against g majorizes the target residual by integration by parts, **not** by differentiating an inequality. On the moving part \(u=c/s\), with \(c\le.6\). Beyond \(t_4\) use \(du/dt=-u(1-u)\) and \(u\le3/20\). We get the explicit price
\[
 \limsup U((0,e])\le4\int_0^e \left\{\lambda C+
     (1-\lambda)\frac2c+
     4\int_3^4\frac{\log(s-2)}{s(s-1)}
       \left(1-2\lambda(1-.6/s)\right)ds
    +\frac{2K\lambda}{1-3/20}(3/20-1/11)^2\right\}dx,
 \qquad e\le1/21 .                                                     \tag{6}
\]
The inside s factor is positive up to 4. This is first on compact x bands, removing the lower cutoff by LD12 (5) on the target U only. It is not necessary to sum (4) over an unbounded harmonic range. For comparison, the double-even profile \(u_2=2,u_3=0\) meets both (5) and the moving constraints. Neither determines the true matching.

## 4. Reproduction and limits

[conditional.py](conditional.py) reuses the directed arithmetic of [L1](strong_quotient.py). It uses Machin's formula, the directed logarithm and the unrounded bound in (3). The last two fixed terms of (6) are below .013701723 and .014655599 respectively; \(\int_0^e dx/c=e+.4\log(.6/(.6-e))\). For the s integral take the log at right endpoints and every decreasing factor at left endpoints of a 40000 mesh per unit. For \(e>1/21\) use L1 (4) **only** on the rest, cutting \(1/21\) from each Fubini width; all widths used here end by \(1/7\). For .182 the respective costs of (6), the remaining central, moving, and terminal pieces are below .773978992, 1.983074731, .051962840, .102951897. As a separate arithmetic check the script tests the two positive layer weights at \(X=2^{19}\) and a deliberately enlarged .16 marker cutoff, not the limiting distribution theorem. It also counts 927 and 957 actual negative quotient weights on the two shifts: (2) alone must not be used as a positive upper bound.

This is an explicit price for the actual U; it should not be combined additively with the **different**, signed deletion (L2 (2)). The scale obstruction is still genuine: it would be invalid to transfer the true signed total to the least-marker subset without (4) or another control of the omitted negative terms.
