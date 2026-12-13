# R4b. Positive-width improvement on the actual prime-product upper coefficient

Paper result for audit. This is a numerical improvement **over the 10/3 product-sieve bound used in this project on specified bands only**. Neither a priority claim nor a proof of the 1.24 gate. All displayed terminal decimals for constants are exact rationals. The arithmetic check is [check_refund.py](check_refund.py).

## 1. Weighted statement, including the middle-prime version

Use \(X<m\le2X,\ n=m+2,\ L=\log X,\ \mathfrak S=\mathfrak S_2,\ t=\mathfrak S/L,\ H=tX/L\). Work on the actual \(E_2\) or \(E_3\) at \(P^-(m)>X^{.175}\). Designate one prime factor r by its **rank** in the sorted factorization; in \(E_2\) this can be the least factor, in \(E_3\) the least or the middle. Let \(u=\log_X r\). For \(E_3\) with r the middle write \(m=qrp,\ q\le r\le p\).

Let \(0\le w\le1\) be any weight on the **complementary integer \(m/r\)** (allowed to vary with X). Thus on middle-r rows it can be any such weight on q. For any fixed subinterval \(J\subset[.175,.225]\), let sums below be over the selected shell(s) with \(u\in J\), using one rank only per shell. Then, uniformly in w,
\[
 \sum w(m/r)1_{\mathbb P}(m+2)
 \le t\sum w(m/r)\left(\frac{10}{3}-\delta(u)\right)+o(H),\tag{1}
\]
where one choice is
\[
 \delta(u)=
 \begin{cases}
 \max\{.00158,\ .018789-31.25(.20-u)^2\}, & .175\le u<.20,\\
 42(.225-u)^2+.0040995\,1_{.205<u\le.207}, & .20\le u\le.225.
 \end{cases}
\]
In particular on \(.205<u\le.207\) the upper coefficient is **less than 3.31563**. For a fixed unweighted positive-mass interval this is a relative limiting bound; for arbitrary sparse or varying weights the error is **additive**, not a claim of uniform relative error per q. A common rescaling by W costs \(o(WH)\); polynomially large row weights must not be inserted without tracking this cost. The method gives no arbitrary weight on the SW prime r.

### Placement of the nonnegative weight

On middle-r input, \(h=m/r=qp\) has one sorted two-prime factorization. The h coefficient is \(1_{\Omega(h)=2}w(h)\) with the rank cut \(q\le r\le p\) imposed by separated log-mesh rectangles. If \(w=w_0(q)\), this is still a function of h. On least-r input use \(r\le P^-(h)\) as in [R3a](../../round03/correlation/type-ii-paid-blocks.md). In either case, a differing rank at a boundary requires a prime factor of h in the r cell, costing \(O(XL^{-K}+X^{1-.175})\) labels for a mesh of ratio \(1+L^{-K}\), by the reciprocal sum in [R2 §2](../../round02/correlation/vaughan-reduction.md). Products have bounded labeling multiplicity, and the product endpoint strips obey the same estimate. Prime ties are included by the exact rank definition; ignoring all repeated factors also costs \(O(X^{1-.175})\), before log weights. For signed discrepancies one uses the Cauchy divisor estimate of R3a on boundaries. Thus on each rectangle the N axis is still r prime on an interval, rough and SW, and the M axis is 1-bounded. One can also use inner rectangles for lower bounds and outer rectangles for upper bounds, since w is nonnegative. Bounding \(w\) but not its variation suffices here.

## 2. Upper main, exactly what is subtracted, and the two placements

In a small, fixed interval about u take \(z=u-.025\) and first count \(P^-(n)>X^z\). The notation for u-dependent choices denotes the limit of **finite** partitions as explained below. Put \(G(D,s)=2\log(D/s-1)/D\) for \(2\le D/s\le4\). Relative to \(t\sum w\), the upper coefficient, with uniform additive \(o(H)\), is
\[
 \frac{e^{-\gamma}}z F(.6/z)
 =\frac{10}{3}+\int_z^{.20}G(.6-s,s)\frac{ds}{s}.\tag{2}
\]
Here \(.15\le z\le.20\). Use the [R2 upper construction §§2–4](../../round02/repository/pascadi-upper.md) with final odd prime cutoff \(\lfloor X^z\rfloor+1\) in place of \(D_{\rm upper}^{1/2}\). Its support is only reduced. The exact separation of order and prefix constraints, the small-prime preliminary upper sieve and the coprime correction apply unchanged. For clarity about the mean: in the independent finite divisor model with \(g(p)=1/(p-1)\) on odd primes, the initial cutoff is \(w_*=\exp(\log D_{\rm upper}/(\log\log D_{\rm upper})^2)\). The estimate for \(K_\nu\) just before [Motohashi, Theorem 9, printed p. 78](https://www.math.utoledo.edu/~codenth/Spring_13/3200/NT-books/Lectures_on_Sieve_Methods_and_Prime_Number_Theory-Motohashi.pdf#page=90), with (3.1.10),(3.3.5), is uniform for **bounded sieve arguments at least 2**. The upper sum is nonnegative, so conditioning away primes from \(w_*\) to a small fixed power \(X^\eta\) gives the upper main \(F((.6-50\epsilon)/z)\) times the product ratio as in R2, not an assumption about independent arithmetic integers. Take X to infinity, then \(\eta\downarrow0\), then \(\epsilon\downarrow0\). The identity in (2) follows by differentiating \(e^{-\gamma}F(.6/z)/z\) using \((sF(s))'=f(s-1)\), \(sf(s)=2e^\gamma\log(s-1)\) on \(2\le s\le4\), and evaluating at \(z=.20\). See [Lichtman (2.5), PDF p. 8](https://arxiv.org/pdf/2109.02851#page=8). The base 10/3 is valid on all these r bands by [Pascadi Prop. 5.2](https://arxiv.org/html/2505.00653v2#S5.SS1).

The [exact identity and refund proof (1)–(5)](signed-rough-refund.md) apply with \(U=V=X^z\). For each disjoint cell \(\alpha<s=\log_X\ell\le\beta\) between z and .20 require \(\ell\mid n\) prime and \(P^-(n/\ell)>X^\beta\). Each charged n is a nonprime and has one least-prime cell. Such n contribute the full \(\log n\) to the negative term, not just \(\log\ell\). In count units the lower amount in this cell is \(t\sum w\cdot\log(\beta/\alpha)G(D,\beta)\) up to additive \(o(H)\), with the following two limiting choices for the level exponent D:
\[
 D(u,s)=
 \begin{cases}
 .625-u,&s<u,\\
 (1-s)/2,&u<s\le.20 .
 \end{cases}\tag{3}
\]
For the first use \(Q_1=\ell,\ Q_2\le X^{.25},Q_3\le X^{D-.25}\) as in the refund proof. For the second use the well-factorable split \(Q_1\le X^{u-\varepsilon_1},Q_3\le X^{D-u+\varepsilon_1}\), with \(Q_2=\ell\), \(\varepsilon_1>0\) small. The limiting exponents for the other two constraints of [Pascadi (4.15)](https://arxiv.org/html/2505.00653v2#S4) are \(2D+s,\ 2D+5s\); the latter is \(\le1.8\) at the limit. For both placements work strictly below the displayed limiting D and recover it only after taking X to infinity. Here \(2\le D/s\le3\) on the contributing intervals. The same odd-prime singular factor, label harmonic mass, squarefree restriction on the signed lower weight, repeated labels and \(1_{\ell\mid d}\) local correction are accounted for in the refund proof.

More precisely, first use finitely many subintervals of r exponents, and a constant z per row interval, separated at .20, .205 and .207 when necessary. Take finitely many disjoint s cells, entirely in \(s<u\) or \(s>u\) for that r interval; omit any cell crossing a dividing line. Use the upper endpoint for each sieve cutoff on \(n/\ell\). Use the worst r and s exponents in each inequality, with positive slack; if \(D/\beta\le2\), omit the lower charge. Every signed estimate is then at fixed parameters. In this finite partition the signed errors are \(o(H)\) **uniformly in w** by the bounded complementary axis. Pass to the limsup in X before refining the partitions and letting margins tend to zero. All integrands are bounded, all omitted s lengths tend uniformly to zero, and the unweighted total mass is \(O(X/L)\). This proves that the available saving from the baseline, apart from the extra interval of R4a, is
\[
 \Delta(u)=\int_z^{.20}\left[G(D(u,s),s)-G(.6-s,s)\right]\frac{ds}s . \tag{4}
\]
One cannot use a positive main for every s without tracking the **negative** differential on \(s>u\). The special extra interval of R4a has least prime exponent \(>.20\), disjoint from every cell in (4). It supplies a further .0040995 on \(.205<u\le.207\), not an additional copy of (2).

## 3. Rational lower bounds for (4)

For \(2\le x=D/s\le3\) set
\[
 J(D,s)=\partial_D(G(D,s)/s)=\frac{2}{D^3}\Phi(x),\qquad
 \Phi(x)=x\left(\frac{x}{x-1}-\log(x-1)\right).
\]
Then \(\Phi>0,\ \Phi'=-x/(x-1)^2-\log(x-1)<0\), so J decreases with D and increases with s. For \(.20\le u\le.225\), \(D\le.425,\ s\ge.175\), so \(J\ge J(.425,.175)>84\). The width between the two D arguments is \(s-z\); hence \(\Delta(u)\ge42(.225-u)^2\).

For \(.175\le u<.20\), the favorable s interval is \([z,u]\) of length .025. Write \(h=s-z\); there \(D\le.45,\ s\ge.15+h\). For the unfavorable interval \([u,.20]\) write \(h=.20-s\). The D width is \(h/2\), and \(D\ge(1-s)/2\). In successive h intervals of width \(1/160\), the following rounded bounds hold:
| h-cell index, starting at 0 | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Lower J on favorable intervals | 53 | 56 | 60 | 63 |
| Upper J on unfavorable intervals | 125 | 118 | 111 | 104 |

Evaluate both at the left endpoint in h, using \(J(.45,.15+h)\) and \(J((.8+h)/2,.20-h)\). [The exact rational check](check_refund.py) uses seven terms of the \(\operatorname{atanh}\) series and its geometric tail. Integrating the lower table against h gives \(481/25600=.0187890625\). Integrating the upper table against \(h/2\) over the full .025 loses at most .01720703125; the verified difference is \(81/51200=.00158203125\). Alternatively bound the actual interval by \(125(.20-u)^2/4\). This proves (1), with the claimed strict margin on the designated cells.

## 4. Paying the improvement only once

The aggregate reduction from any prior charge of \(10/3\) on these inputs is \(t\sum w\delta(u)\). For the least-r E2 line with \(w=1\) this is in H units
\[
 \int_{.175}^{.225}\frac{\delta(u)}{u(1-u)}\,du.
\]
For E3 write \(v_1\le v_2\le v_3,\ v_i\ge.175,\ \sum v_i=1\). Its unweighted refund in H units is the integral of \(\delta(v_j)/(v_1v_2v_3)\) over this **ordered** simplex in \(dv_1dv_2\), choosing a single rank j with support in the stated interval and taking zero outside. One may choose the larger available improvement via disjoint sorted boxes, not sum the two improvements when both ranks qualify. This follows from the prime tuple mass calculation in R2 via fixed partitions. With arbitrary rough row weights keep the actual weighted mass in (1). The normalization and the original \(M_b\) have not been changed by removing nonprime outputs. The remaining bulk and the gap to 1.24 remain substantial.
