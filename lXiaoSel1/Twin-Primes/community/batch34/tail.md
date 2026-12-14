# Removing the two uncapped limits in the signed comparison

**B34, same actual \(h=+2\), same high semiprime input G and H as [quarter §1](quarter.md).** The purpose is a numerical tail estimate, not a main-term conjecture. In particular, the constants do not refer to a required threshold for X. We give the full simplex argument since the big-O constants in [B33 (2)](../batch33/center.md) cannot be used for this computation.

## 1. From a compact-box switch to a uniform limiting measure

Let \(x_i=\log_m r_i\) for the prime factors of squarefree \(m=n+2\), \(k=\omega(m)\). Use only even \(k\ge4\). On the labelled simplex \(\sum x_i=1,\ x_i>0\), write
\[
  Z_k(x)=\sum_{J\subseteq[k]}(-1)^{|J|}(1-2x_J)_+,\quad
  x_J=\sum_{i\in J}x_i,\qquad
  d\nu_k=\frac{d^{k-1}x}{k!\prod x_i} .
\]
For a symmetric region E across these layers put
\[
 T_X(E)=\frac1H\sum_{X<n\le2X}G_X(n)Z_k(x)\,1_E(x),\qquad
 J(E)=\sum_{k}\int_E Z_k\,d\nu_k .
\]
The m-condition above is implicit in this sum. \(Z_k=0\) for \(\max x_i\ge1/2\). Use superscript abs to denote replacing Z by \(|Z|\) *inside* the sums. Our regions have boundary of zero simplex measure on every layer.

With \(C=3.57326\), one has
\[
 \limsup_X T_X^{\rm abs}(E)\le C J^{\rm abs}(E),\qquad
 \limsup_X|T_X(E)-W_0J(E)|\le (C-W_0)J^{\rm abs}(E).                 \tag{1}
\]
First restrict to finitely many fixed k and \(\min x_i\ge e>0\). Apply [quarter (3)–(4)](quarter.md) to each nonnegative sign part, using k prime axes instead of four. The genuine least SW axis has exponent between \(e/2\) and .26 for large X. Take all auxiliary slacks sufficiently small compared to e. The remaining coefficient has at most \((k-1)!\) representations and nonunit correction per product is \(O_k(L^{C_k}X^{-e/2})\). In the exceptional p-strip the two-root cutoff for q and \(pq+2\) may be **reduced** to \(\min((X/p)^{1/1024},X^{e/4})\); its cost is \(O_e(X/(pL^2))\) and still \(o(H)\) after summing. These constants depend on the compact set; the limiting C does not. Thus each true sign mass is asymptotically between 0 and C times its own ordinary mass. Upon subtracting \(W_0\) times that mass the larger error coefficient is \(C-W_0>W_0\), not \(C+W_0\). This proves (1) on the truncated region.

Now remove e at **fixed** finite maximum k, then remove that maximum. The absolute small-minimum and high-k tails vanish on the true side by [B33 §1](../batch33/center.md), and on the ordinary side by §§2–3 below (also LD14). This is an exhaustion of the limsup statement. There is no assertion that the distribution theorem is uniform as the number of input axes increases with X. No explicit size of any B33 big-O constant is used to set the *numerical* cuts below.

## 2. An exponential scaling identity for the central ramp

For even \(k\ge4\) define the two ordinary moments
\[
 A_k=\int Z_k(x)^2\sum_i x_i^{-3/2}\,d\nu_k,\qquad
 B_k(b)=\int(\min_i x_i)^b\,d\nu_k,\quad b=3/2,\ 11/8 .
\]
Let \(d\rho(u)=e^{-\sum_i u_i}\prod_i(du_i/u_i)/k!\) on the positive orthant. By \(u=sx,\ \sum x=1\), the integral of a nonnegative homogeneous function of degree d under \(\rho\) is \(\Gamma(d)\) times its simplex integral for \(d>0\).

Extend Z homogeneously by \(Z^*(u)=\sum_J(-1)^{|J|}(s-2u_J)_+\). Its linear terms cancel. The absolute-value integral and the parity of k give
\[
 Z^*(u)=\frac{(-1)^{k/2+1}}{\pi}
          \int_0^\infty\prod_i 2\sin(tu_i)\frac{dt}{t^2}.
\]
For a squared integral first truncate \(t\in[1/N,N]\). All interchanges are then absolute: at zero each coordinate contributes two sine factors, still integrable against \(v^{-5/2}dv\). Put
\[
 H_b(t,r)=4\int_0^\infty e^{-v}\sin(tv)\sin(rv)\frac{dv}{v^{1+b}},
 \qquad w=t+r,\quad y=|t-r|,\quad z=\log\frac{1+w^2}{1+y^2}.
\]
Here \(H_0=z\) by integrating the difference of cosines. If \(f(t)=\Re(1-it)^{3/2}\) on the principal branch, then
\[
 H_{3/2}(t,r)=\frac{8\sqrt\pi}{3}\,[f(y)-f(w)]
 \le\frac{8\sqrt\pi}{3\sqrt2}
       \big((1+w^2)^{3/4}-(1+y^2)^{3/4}\big).
\]
Indeed the integral of \((1-\cos(tv))e^{-v}v^{-5/2}\) is \(4\sqrt\pi(1-f(t))/3\) by two derivatives and the initial values. The ratio of \(-f'(t)\) to the derivative of \((1+t^2)^{3/4}\) for \(t>0\) is \(1/(2\cos(\arctan(t)/2))\le1/\sqrt2\). Both H kernels are nonnegative. Thus **Fatou** for the truncated squares, with the scaling degree \(2-3/2=1/2\) applied to the untruncated integrand, yields
\[
 A_k\le\frac1{\pi^2\sqrt\pi(k-1)!}
      \iint_{t,r>0} H_{3/2}(t,r)\,z^{k-1}\,\frac{dt\,dr}{(tr)^2}.
\]
There is no absolute-value bound on a single untruncated oscillatory integral being summed over k.

The two orderings together have \(dt\,dr=dw\,dy\), \(tr=(w^2-y^2)/4\); then \(dw=e^z(1+y^2)dz/(2w)\). Use \(w^2\ge(e^z-1)(1+y^2)\), \(\int_0^\infty(1+y^2)^{-3/4}dy\le1+2=3\), and
\[
  \frac{e^z(e^{3z/4}-1)}{(e^z-1)^{5/2}}
       \le e^{-3z/4}(1-e^{-z})^{-3/2}
\]
to obtain
\[
 A_k\le\frac{64}{\sqrt2\,\pi^2}\,D_k(3/4),\qquad
 D_k(b)=\frac1{(k-1)!}\int_0^\infty
           z^{k-1} e^{-bz}(1-e^{-z})^{-2}dz
       =\sum_{j\ge0}\frac{j+1}{(b+j)^k}.                            \tag{2}
\]
Here we enlarged the power \(3/2\) to 2.

For B the same scaling, now in degree b, gives
\[
 \Gamma(b) B_k(b)=\frac b{k!}\int_0^\infty
    r^{b-1}\left(\int_r^\infty e^{-v}\frac{dv}{v}\right)^k dr
    \le D_k(b).                                                     \tag{3}
\]
In fact \(e^{-v}\le1/(1+v)\), so the inner integral is at most \(\log(1+1/r)\). Writing its k-th power as \(\int_0^{\log(1+1/r)}kz^{k-1}dz\) and integrating r first gives the power b rather than 2 in the denominator of (2), which is smaller.

## 3. Explicit stopping rules for the actual discrepancy

For either b the summands after \(j=0\) in (2) are decreasing. The first plus the integral from 1 gives
\[
 b^kD_k(b)\le
 1+\left(\frac{b}{b+1}\right)^k
 \left(2+\frac{(b+1)^2}{k-2}+\frac{|1-b|(b+1)}{k-1}\right).
\]
The right side decreases with k. Use \(\Gamma(3/2)=\sqrt\pi/2\); also
\(\Gamma(11/8)\ge\int_0^1 x^{1/2}(1-x)dx+\int_1^\infty e^{-x}dx
=4/15+1/e>5/8\).

By Cauchy, \(\int|Z_k|\,d\nu_k\le\sqrt{A_k B_k(3/2)}\) since the inverse of the sum in A is at most \((\min x_i)^{3/2}\). On \(\min x_i\le\epsilon\), improve this inverse to \(\epsilon^{1/8}(\min x_i)^{11/8}\). Therefore [tail_check.py](tail_check.py) with (2)–(3) gives
\[
 \begin{array}{ll}
 C\int|Z_k|\,d\nu_k <(66/8)(8/9)^{k/2}, & k\ge10,\\
 C\int_{\min x_i\le\epsilon}|Z_k|\,d\nu_k
   <(413/32)\epsilon^{1/16}(32/33)^{k/2},& k\ge4.
 \end{array}
\]
For **any** subset E as in §1 contained in \(k>K\) or \(\min x_i\le\epsilon\), with \(K\ge8\) even, summing geometric series over even k proves
\[
 \limsup_X T_X^{\rm abs}(E)
 \ \le\ C J^{\rm abs}(E)
 \ <\ 66(8/9)^{K/2}+413\epsilon^{1/16}.                             \tag{4}
\]
For signed discrepancy the right side may be multiplied by \((C-W_0)/C<.643\).

For example \(K=320,\ \epsilon=2^{-512}\) give absolute tail \(<.000000528\) and centered tail \(<.000000340\). Put
\[
 D=\{4\le k\le320,\ k\ {\rm even},\ 2^{-512}<\min x_i\le7/32\}.
\]
The single remaining finite-layer requirement for the T test **sufficient under these prices** is
\[
 \liminf_X(T_X(D)-W_0J(D))\ \ge\ -.00001810.                        \tag{5}
\]
Indeed \(.00698156+.000000340+.00001810=.007\) using [quarter (2)](quarter.md) once. Tighter high-layer pricing can of course reallocate this allowance. The small positive exponent is fixed, not a practical finite-X cutoff. Condition (5) is **open**; the switch does not evaluate the signed main comparison on D, and the other B33 conditions are independent work.
