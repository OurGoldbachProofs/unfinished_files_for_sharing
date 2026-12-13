# Which statistic still knows about gap two?

**Diagnostic only.** This is why the common-label question is not being submitted as a new open problem. The calculation uses no asymptotic for distinct moving forms.

## 1. A true repeated label

Fix \(u>0\) and \(0<\epsilon<1\). Let \(X\to\infty\) through integers,
\(L=\log X,\ P=uL\log L,\ T=PX\), and
\(\exp(L^\epsilon)\le H\le X\). Choose independent uniform q among the odd integers in \((X,2X]\) and r among the primes in \((H,2H]\). Write
\[
 D(q,r)=\sum_{P<p\le2P,\ p\ {\rm prime}}
       1_{\mathbb P}(pq+2r)\,1_{\mathbb P}(pq+2r+2),
 \qquad N(x)=\#\{n\le x:n,n+2\in\mathbb P\}.
\]
Use the continuous tent \(J(t)=\max(0,\log(\min(2,t)/\max(1,t/2)))\)
for \(t>0\), supported on \([1,4]\). Set \(F(x)=\int_1^x N(y)\,dy/y\).
Uniformly for these H,
\[
 \begin{aligned}
 L\,\mathbb E D
 &=\frac{2u L^2}{T}\sum_{n,n+2\in\mathbb P}J(n/T)+o(1)\\
 &=\frac{2u L^2}{T}\{F(4T)-2F(2T)+F(T)\}+o(1).                       \tag{1}
 \end{aligned}
\]
The second equality follows by integrating the two linear pieces of J in the logarithmic variable. Their lengths in ordinary coordinates give \(\int_1^4 J(t)\,dt=1\).

To prove the first equality, fix a pair of genuine primes \(n,n+2\) with \(T<n\le5T\). For every p, a representation is equivalent to
\[
 r\equiv n/2\bmod p,\qquad
 H<r\le2H,\quad (n-2pX)/2\le r<(n-pX)/2.
\]
Here division is modular in the congruence. The class is nonzero since \(n>p\), and q is automatically odd. Replacing the last interval test by \(n/(2X)<p\le n/X\) independently of r affects only \(O(1+H/X)=O(1)\) primes p, each costing \(O(H/(P\log H))\) by Siegel–Walfisz. For all other p the count divided by the number of eligible r is \(1/(p-1)+O_{A,\epsilon}((\log H)^{-A})\) when the new test passes. This uses \(P\le(\log H)^{2/\epsilon}\) eventually; choose \(A>5/\epsilon\). See [Bienvenu, p.1, classical Siegel–Walfisz](https://arxiv.org/pdf/1607.06625#page=1). By the prime number theorem and partial summation on every subinterval of \((P,2P]\),
\[
 \sum_{\substack{P<p\le2P\\ n/(2X)<p\le n/X}}\frac1{p-1}
                  = \frac{J(n/T)+o(1)}{\log P}.
\]
The error is additive, including at the endpoints, uniformly in n. The familiar upper bound \(N(5T)\ll T/\log^2 T\) suffices to sum all the errors; e.g. [Pascadi v2, Corollary 1.4](https://arxiv.org/html/2505.00653v2#S1). Dividing by \(X/2+O(1)\), multiplying by L and using \(\log P\sim\log L\) proves (1). In particular \(\mathbb E D=O(1/L)\).

## 2. An equivalence, not a proof of a new case

For any one such H as a function of X, one fixed u and any finite \(c\ge0\),
\[
      L\,\mathbb E D\longrightarrow 2u c
      \quad\Longleftrightarrow\quad
      N(x)=(c+o(1))\,x/\log^2 x.                                    \tag{2}
\]
The forward direction can be proved without a Tauberian theorem. Let
\(\Delta F(t)=F(2t)-F(t)\). Formula (1) implies
\(\Delta^2F(t)=(c+o(1))t/\log^2 t\) first for \(t=T_X\), since \(\log T_X\sim L\), then on all large real t. Indeed successive samples have ratio \(1+o(1)\); the three increments across any omitted interval are \(o(t/\log^2t)\) by the upper bound on N.

Since F vanishes below 3 on its domain, extend it by zero to smaller positive arguments. Then
\[
             F(x)=\sum_{j\ge2}(j-1)\,\Delta^2 F(x/2^j).
\]
This telescopes exactly. For \(2^j\le\sqrt{x}\) use dominated convergence after normalization, with majorant \(O(j2^{-j})\) and \(\sum_{j\ge2}(j-1)2^{-j}=1\). Beyond that range \(\Delta^2 F(y)=O(y)\) suffices. Thus \(F(x)=(c+o(1))x/\log^2 x\). Now
\[
 \frac{F(x)-F(x/a)}{\log a}\le N(x)
           \le\frac{F(ax)-F(x)}{\log a}\qquad(a>1).
\]
Let x tend to infinity, then \(a\downarrow1\). Conversely the same asymptotic for N integrates to that for F, and the second difference preserves its main coefficient. This proves (2). A positive limsup on just one side likewise forces a positive limsup on the other by (2) with \(c=0\), boundedness and nonnegativity. Positive limsup is much stronger than mere infinitude.

In particular \(c=2\prod_{\ell>2}(1-(\ell-1)^{-2})\) would give exactly the usual leading-term twin-prime conjecture. Even an arbitrarily long second averaging axis r has not removed this barrier. The critical lists can have a nontrivial joint limiting law without detecting a single common label: deleting all such records changes their probabilities by at most \(\mathbb E D=O(1/L)\). This is about the information in the limit, not a claim that the integers can be altered. The discrete [DY](finite-interfaces.md) studies how the transform reacts to quantitative errors and missing samples.
