# R2 / lead — independent review of the product-shell reduction

Paper only. This checks the [repository derivation](../../round01/repository/two-shell.md) against the [negative-weight sieve](../sieve/r2-bfi.md), with independent integration and an alternate mod-3 criterion. All sufficient conditions below remain **open**. They are stated separately, not multiplied together.

## 1. Alignment and desk review

For \(X<m\le 2X\), define \(E_j(a)=\{m:P^-(m)>X^a,\ \Omega(m)=j\}\), \(H_j=N(E_j(a))\) with the exact test \(A(m)=1_{\mathbb P}(m+2)\). Let \(T=\sum H_j,\ B=H_1,\ H=\mathfrak S_2 X/\log^2 X,\ t=\mathfrak S_2/\log X,\ M_0=X/\log X\). The repository note uses \([X,2X-2]\); the symmetric difference is at most three integers. Hence one may transfer its asymptotic bounds with an \(O(1)\) change, not transplant its exact finite identities unchanged. No shift sign is reversed: one sieves \(m=p-2\) at residue \(2\) to lower-bound \(T\), and \(m+2\) at residue \(-2\) to upper-bound composite hits.

**Lower.** I checked [Lichtman v2, Def. 2.1, Thm. 2.2 (p. 5), Thm. 2.10 (p. 8)](https://arxiv.org/pdf/2109.02851#page=5). The lower-sign remainder is a sum of finitely many well-factorable sequences for each *fixed* auxiliary precision. This is not an absolute-value BV theorem at level \(4/7\). At depth \(D=X^\theta,\ \theta=.5714<4/7\), apply each signed estimate at both prime endpoints with the same residue and a fixed positive exponent margin. A completely multiplicative restriction preserves every convolution factorization. To project each piece to squarefree \(d\mid P(z)\), the argument in [the sieve note](../sieve/r2-bfi.md) uses \(1_{\mathrm{sqfree}}(d)=\sum_{h^2\mid d}\mu(h)\); the tail \(h>\log^8X\) is \(O(X/\log^6X)\) by the pointwise progression bound, and the finite Fourier factors for each \(h\) cost at most \(3^{\omega(h)}\le h^2\). Their total \(\log^{24}X\) loss is absorbed by exponent 30 in the signed theorem. The factorability is at the unreduced level \(D\), as required. The singular product, sign and order of limits are consistent: first \(X\to\infty\) for fixed sieve tolerance, then tolerance tending to zero. This verifies
\[
 \liminf T/H\ \ge (2/\theta)\log(\theta/a-1),\qquad 2<\theta/a<4.
\]

**Upper.** The [product-box proof](../../round01/repository/two-shell.md) never grants the prime BFI exponent to an arbitrary convolution. For a \(k\)-tuple of primes the first prime \(u\) and the product \(v\) of the others have sizes \(U,V\gg X^a\), \(UV\asymp X\); bounded coefficients count labelled tuples, not a falsely squarefree set. I checked each of these steps:

1. Repetitions are \(O_k(X^{1-a})\) by summing \(X/r^2\); distinct products have multiplicity \(k!\). Thin boundary strips at \(\sum u_j=1-a\) cost \(o(M_0)\) by enclosing them in a fixed-width strip and then shrinking. Geometric boxes are disjoint in tuple space, and their total overcover has the same leading mass by the enlarged window PNT. Use the sieve at tuple level before dividing by \(k!\).
2. The principal character in modulus \(d\) loses the tuples sharing a prime \(r>X^a\) with \(d\); after summing \(1/\varphi(d)\) this costs \(O_k(X^{1-a}\log X)\). For the nonprincipal part \(d=fh\) by conductor, the factor \(1_{(uv,h)=1}\) is required in both coefficients. The small-conductor Siegel–Walfisz bound is needed only for the prime variable; removing the primes dividing \(h\) costs \(O(\log X)\).
3. At fixed \(h\), \(f\asymp F\), Cauchy and the multiplicative large sieve with \(1/\varphi(f)\ll (f/\varphi(f))/F\) give
\[
 \ll_k X/F+X/\sqrt U+X/\sqrt V+\sqrt X F .
\]
Summing over dyads and \(h\) with reciprocal totients costs at most \(O(\log^2 X)\). The fixed polynomial logarithmic loss from the boxes is absorbed by selecting the large-conductor cutoff \(\log^J X\) and depth \(X^{1/2}/\log^{B'}X\) after the required error exponent. No pointwise progression theorem over the product is needed.
4. Sieve \(uv+2\) with this latter depth \(D'\), threshold \(\sqrt{D'}\), \(s=2\). The local density on odd primes is \(1/(\ell-1)\); parity is already fixed. The upper factor is \(F(2)=e^\gamma\), giving \(H_k\le(4c_k+o(1))H\), not a lower or an asymptotic. The same argument for the shrinking balanced semiprime endpoint bounds its cost by \(O(\delta H)+o_\delta(H)\) as in [the root's independent proof](../root/balanced-endpoint.md).

This checks the standard-input argument, not a new absolute-value distribution claim at exponent \(>.5\).

## 2. Independent arithmetic certificate

The companion [two-shell-independent.py](two-shell-independent.py) and [output](two-shell-independent.json) use exact rational arithmetic. This method does not use the repository grid or its coefficient packing. Symmetry and \(\sum u_i=1\) turn the \(1/k!\)-normalized integral over \(u_i\ge a,\sum u_i=1\) with density \(1/\prod u_i\) into
\[
 c_k=\frac1{d!}\int_{\sum x_i\le1,\ x_i\ge0}
 \prod_{i=1}^d\frac{v\,dx_i}{a+v x_i},\qquad d=k-1,\quad v=1-ka .
\]
The cancellation is just the sum over the \(k\) choices of the omitted denominator. Put \(q=v/(a+v)\). Each factor is \(q/(1-q(1-x))\). Truncating the geometric expansion through degree \(m=86\) gives a polynomial between \(1-q^{m+1}\) times the factor and the factor itself on \([0,1]\). Expand the product and integrate monomials by \(\int_{\Delta_d}\prod x_i^{j_i}dx=\prod j_i!/(d+\sum j_i)!\). This bounds the true integral between the computed polynomial integral and its quotient by \((1-q^{m+1})^d\). Use the positive arctanh series and a geometric tail for logarithms.

The following inequalities have strict slack, so hold simultaneously for every sufficiently large \(X\):

| \(a\) | strata charged | \(T/H\) lower | \(|E_2\cup E_3|/M_0\) upper | tail hit upper in \(H\) units | sufficient open test \(p_{23}/t\le\) | resulting \(B/H\) lower |
|---|---|---:|---:|---:|---:|---:|
| .156 | 4,5,6 | 3.428 | 2.485162 | .455751 | 1.19 | .01490 |
| .175 | 4,5 | 2.8618 | 2.155 | .2139 | 1.22 | .0188 |

Here \(p_{23}=N(E_2\cup E_3)/|E_2\cup E_3|\). For .156, \(7a>1\); for .175, \(6a>1\). No extra squarefull or boundary shell is omitted. In each row, **all** of \(E_2\cup E_3\) is in the unpaid estimate; no skew or central piece is separately charged. The more conservative .156 bound in the sieve note remains valid. A bound at .156 does not pass to .175 merely because of set inclusion: the denominators differ.

## 3. A different test — one cubic phase, no generalized RCI

Take \(a=.24=6/25\). This uses only classical BV, not BFI. Then \(\Omega\le4\), and \(T/H\ge4\log(13/12)+o(1)>.320\) eventually. Let \(\zeta=e^{2\pi i/3}\) and
\[
 \Gamma(m)=\frac{1+2\Re(\zeta^{\Omega(m)-1})}{3}.
\]
On the rough set \(\Gamma=1\) exactly at \(\Omega=1,4\). The product-shell upper bound gives \(H_4/H\le 4c_4(.24)+o(1)<.000456\) eventually. To reproduce the number, use the companion method with \(d=3,\ v=1/25,\ q=1/7\): \(0.0004559718<4c_4<0.0004559719\). A shorter independent inequality follows by convexity from \(1/(1+x/6)\le1-x/7\) on \([0,1]\); integrating the product of three secants gives
\[
 4c_4\le \frac1{1944}\left(1-\frac3{7\cdot4}+\frac3{7^2\cdot20}-\frac1{7^3\cdot120}\right)<.000461 .
\]
Thus if at least .0015 of the **rough hits** are in this residue class, on an unbounded sequence of scales, then
\[
 B=\sum_{m\in R_a}A(m)\Gamma(m)-H_4>.0015\cdot .320H-.000456H=.000024H .
\]
Equivalently that conditional frequency asks for \(\Re\sum_{R_a}A(m)\zeta^{\Omega(m)-1}\ge-.49775T\); this is a single specified multiplicative phase times a constant, not a mean-zero hypothesis. In a \(\Lambda(m+2)\)-weighted replacement, \(O(H/\log X)\) on deweighting plus negligible prime powers is harmless. A vanishing additive error on the weighted sum must be \(o(X/\log X)\), or else a rigorous signed budget below the available slack is needed. Corrections of mere size \(o(X)\) are insufficient. The weight \(1_{P^->X^{.24}}\) must remain. Since the residue class contains no other factor counts besides 1 and the narrow four-factor edge, a tiny threshold does **not** imply a weak parity problem. This criterion does not prove that the class is populated.

## 4. Scope

An upper bound on the \(\Omega\ge4\) remainder and a lower bound on all rough hits are genuine inputs. The unresolved test on the remaining strata is where one must gain new arithmetic information. None of these reductions is a twinning theorem. The optional stronger tail calculations using special-factor estimates are excluded from these numbers pending separate checks.
