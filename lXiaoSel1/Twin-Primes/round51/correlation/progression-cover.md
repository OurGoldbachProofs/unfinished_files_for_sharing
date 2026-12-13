# R51c · Factor coverage after conditioning the multiplier on a progression

**Input and scope.** Use [R51a](factor-range.md), with \(0<\rho<1/2,\ \nu\to\infty,\ I\subset(D,2D]\) of length \(H\ge D L^{-b}\), and its definition of acceptable in (1). This is a counting lemma. It does not by itself give a prime estimate. Fix \(\tau\ge0\), and let
\[
          m\le L^\tau,\qquad d\equiv a\pmod m,\qquad d\ {\rm odd}
\]
be any compatible class (not necessarily reduced). Combine the two congruences into \(d\equiv A\bmod M\), where \(M=[m,2]\le2L^\tau\), A is odd. There are \(H/M+O(1)\) such integers in I. All claims below are uniform in these choices, without summing an exceptional fraction over the progressions.

For every \(\epsilon>0\), every fixed \(0<c\le .1\), and every prescribed starting exponent, there is a **single finite list of fixed cutoffs** \(F_i\) beyond that starting exponent, independent of \(m,a,I,D,Z\), for which
\[
     \#\{d\in I:\ d\equiv A\bmod M,\ d\text{ fails R51a (1) at every }F_i\}
              \le(\epsilon+o(1))H/M.                                 \tag{1}
\]
In particular the analytic estimate on acceptable rows can pay any fixed log power to convert its *global* exceptional count to a conditional fraction, while the covering loss in (1) is paid directly in the class, with no multiplication by M.

## 1. Conditional small factors

Let \(g=(A,M)\), \(M'=M/g,\ A'=A/g\). Fix \(F'>\tau+2\), \(y=L^{F'}\); all primes of M are \(\le y\). For an odd integer chosen uniformly from the given class in I, the joint law of the valuations at \(p\le y\) differs in total variation by \(o(1)\) from independent variables of the following law:
\[
        v_p(g)+1_{p\nmid M'}V_p,\qquad
        \Pr(V_p=j)=(1-1/p)p^{-j}\quad(j=0,1,\ldots).                 \tag{2}
\]
In particular the valuation is fixed at \(v_p(A)\) if \(v_p(A)<v_p(M)\); at primes fully dividing the class it is shifted by \(v_p(M)\) and otherwise geometric. At 2 the valuation is zero.

Indeed a proposed complete y-smooth part u must be of the form \(u=gv\) with \((v,M')=1\). Then \(d=un\) has that part and the required residue precisely when \(n\in I/u\), \(P^-(n)>y\), and \(n\equiv A'\overline v\bmod M'\). For \(u\le\sqrt D\) this count is uniformly
\[
        (1+o(1))\frac{H}{uM'}\prod_{\substack{p\le y\\p\nmid M'}}(1-1/p).
\]
To see this, apply [R51a §1 (3)](factor-range.md) to the blocks with the primes of \(M'\) omitted. The omitted primes are already avoided. Every remaining squarefree inclusion-exclusion modulus f is coprime to \(M'\), so that its count is \(H/(uM'f)+O(1)\) by CRT. The same factorial tails still apply since block means only decrease and survival products only increase. All boundary errors together are \(D^{o(1)}\) compared with \(H/(uM'\log y)\ge D^{1/2-o(1)}\). Division by \(H/M+O(1)\) gives \((1+o(1))v^{-1}\prod_{p\le y,p\nmid M'}(1-1/p)\), exactly (2) up to relative \(o(1)\). Impossible choices of u have zero mass in both laws. In the independent law the expected log of the complete part is at most \(\log g+\log y+O(1)=o(\log D)\). Thus the mass of \(u>\sqrt D\) is \(o(1)\) there, and summation up to \(\sqrt D\) and normalization imply the total variation assertion.

## 2. Trials and large factors

Use [R50c §2](../../round50/correlation/finite-cover.md) with \(c/2\) in place of c and starting exponent sufficiently large that each \(F_i>\tau+2\) and \(cF_i/2>\tau+1\). In (2) take \(F'=F_T\) the last cutoff. Couple to the independent variables at **all odd primes** \(\le y\), filling in even those suppressed by \(M'\). For every trial the log of the small part in (2) is bounded by
\[
              \log g+\sum_{2<p\le L^{F_i}}V_p\log p .
\]
The extra term \(\log g\le(\tau+1)\ell\) is paid by the remaining half of the budget. Thus the small-part condition holds at some trial with probability \(\ge1-\epsilon-o(1)\), uniformly over the class. This coupling avoids any independence assertion between the old factors and an earlier failure.

For a fixed trial, primes \(p>L^{F_i}\) are coprime to M. Squares among them exclude at most \(O(H/(M L^{F_i})+\sqrt{2D})=o(H/M)\) integers. For any product f of up to four distinct primes between that cutoff and \(D^{.05}\) the conditional divisibility probability is \(1/f+O(M/H)\), with relative error \(O(D^{.2} M/H)=D^{-.8+o(1)}\). All second and fourth moment comparisons of [R51a §2](factor-range.md) therefore still hold at the same precision, as do the deterministic large-prime and coloring bounds. A finite union of their exceptional sets proves (1).

**Use with additional tests.** If for each such fixed \(F_i\) a property independent of the cutoff fails for at most \(O_{F_i}(D L^{-B_i})\) acceptable rows in the *whole* dyad with \(B_i>b+\tau\), these errors are \(o(H/M)\), and the upper relative exceptional fraction in every class is at most \(\epsilon\) in the limit. One can include any simultaneous log-power family of prime-side progressions or endpoints in the property by budgeting its union cost in \(B_i\) first. Then let \(\epsilon\downarrow0\). There is no union over classes of the counting error in (1), and no quantitative rate for the final exceptional proportion.
