# R97-L31 · A signed sharp-cut estimate in H units, keeping the full small part and occupation cells

**Paper result subject to the stated [Hughes v1, Theorem 12, second display](https://arxiv.org/html/2612.15815v1#S1) and standard maximal BV/PNT.** No kernel assertion. The new step is smoothness of **interior** signed model rows after integrating the unmarked coordinates. It permits high-order differencing by the occupied labels. Unlike [L26](incidence-law.md), the saving below is absolute on H, without dividing by an exponential of the order. Unlike the unsigned and square results it requires a *single signed* sharp kernel. It does not remove rows missing the marks.

## 1. Statement

Fix \(h=\pm2,\ L=\log X,\ \ell=\log L,\ H=\mathfrak S_2X/L^2,\
\mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2)\), and \([F]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)F(n)\). Fix
\[
 0<\vartheta<1/2,\quad 0<\kappa<\min(\vartheta,(1-2\vartheta)/3),
 \qquad Y=\exp(L^\kappa),\quad c=(\log Y)/L .
\]
Use exactly the standard [Hughes §2](https://arxiv.org/html/2612.15815v1#S2) bands with his ratio 2:
\(w_i=16^{i-1} L^\kappa,\ w_i<\log p\le2w_i,\ 2w_i\le L^\vartheta\).
Let \(b=b(n)=\prod_{p\le Y}p^{v_p(n)}\), \(u=n/b\), \(j=\Omega(u)\) with multiplicity. A cell \(C=(b,j,\mathbf m)\) keeps this integer b **exactly**, j, and the full vector \(m_i\) of numbers of distinct primes of n in the bands. Write \(K(C)=\#\{i:m_i>0\}\). For \(v=u\) or n denote
\[
    D(v;\alpha,\rho)=\sum_{d\mid v}\mu(d)\,
           1_{\log d<\alpha\log v+\rho L}.
\]
Fix \(0<\delta<1/5,\ A>0,\ B,R\ge1\). There exists a fixed integer K depending only on these parameters and the band parameters such that
\[
 \boxed{\displaystyle
 \sum_{C:K(C)\ge K}\tau(b)^B R^j
 \sup_{\substack{\delta\le\alpha\le1-\delta\\|\rho|\le\delta/4}}
       \left|[1_C D(v;\alpha,\rho)]\right|
       \ll L^{-A},\qquad v=u,\ n .}                               \tag{1}
\]
The shifts *and slopes* inside the supremum are allowed to differ by cell. Equality at the cut can be included. Either choice may restrict n to squarefree values. The total order \(\Omega(n)=j+\Omega(b)\) is already recorded. The proof allows \(K(C)\ge K_0\) and \(\sum m_i\ge D_0\) instead of \(K(C)\ge K=\max(K_0,D_0)\), with the two constants chosen below. It does not permit arbitrary tests of the actual band primes or of the individual witnesses making up the sharp sum.

It suffices to prove the u assertion with \(|\rho|\le\delta/2\), truncating \(b\le X^{\delta/8}\). Indeed factor \(d=d_b d_u\) with \(d_b\mid b\); the shifts change by \((\alpha\log b-\log d_b)/L\), and \(\tau(b)\) is absorbed by increasing B once. We give the details for this slightly enlarged range.

## 2. From the genuine shifted prime to the model

In absolute cost first discard
\[
        j>C_0\ell,\qquad \tau(b)>L^{C_0},\qquad b>X^{\delta/8} .
\]
Here \(C_0\) can be chosen before K. In fact \(|D(n)|\le\tau(b)2^j\) and
\[
 \sum_{n\le2X}\frac{\tau(b)^{B+2}(4R)^j b^{1/\log Y}}n\ll L^{O_{B,R}(1)} .
\]
This follows by Euler products: for \(p\le Y\), \(p^{1/\log Y}\le e\) and higher powers are summable uniformly once \(1/\log Y\le1/4\); for \(p>Y\) the geometric ratio is \(\le4R/Y\). The three Rankin factors are \(L^{-C_0\log2}, L^{-C_0},\exp(-\delta L^{1-\kappa}/8)\), absorbing \(O(L^2)\) from normalization. After truncation rough repetitions have integer cost \(O(X/Y)\) times a fixed log power. The same discards work for the model below. We may now require b odd and u squarefree; restricting b to be squarefree is optional.

For each cell take one cut and one phase of absolute value \(\le1\) to realize the absolute sum in (1), incurring no factor for the number of b. All retained weights, prime-model suprema and numbers of divisor assignments per n are bounded by fixed powers of L (for the model take \(z=L^{B_0}\), fixed \(B_0\), so \(\Lambda_z\ll_{B_0}\ell\)). For each b the number of possible \(j,\mathbf m\) is also \(L^{O_{C_0}(1)}\) by stars and bars since there are \(O(\ell)\) bands.

Smooth each step in \(\log d-\alpha\log u-\rho L\) at width \(\eta=L^{-D_1}\), and first round the slopes to multiples of \(\eta/L^2\). Here \(D_1\) is fixed sufficiently large depending only on the preceding powers and A. For fixed b and one choice of slope and shift, the number of integer pairs \(u=dv\asymp X/b\) within \(3\eta\) of the cut is
\[
    \ll_\delta(X/b)(L\eta+X^{-\delta/3}) .
\]
Indeed \(d,v\ge X^{\delta/3}\) as both \(\alpha\log_X u+\rho\) and \((1-\alpha)\log_X u-\rho\) exceed \(\delta/3\); each d leaves an interval of relative width \(O_\delta(\eta)\) for v. Sum by the actual number of cells per b and \(\sum 1/b\ll L\), *not* by all the rounded slopes as well. Thus the endpoint errors cost \(O(L^{-A})\) even by integer counting. A tent smoothing of the step truncated below at \(-3L\) has Fourier \(L^1\)-cost \(O((1+D_1)\ell)\) by integrating \(\min(L,1/|\xi|)\min(1,1/(\eta\xi)^2)\) up to an absolute constant.

Replace \(1_{\mathbb P}(n+h)\) by \(\Lambda(n+h)\lambda_X(\log n-L)/L\), where on this dyad \(\lambda_X(\log n-L)=L/\log(n+h)\). It has a compactly supported extension in the log variable with uniformly bounded \(C^2\)-norm and Fourier \(L^1\)-cost. Prime powers cost \(O(X^{1/2}L^{O(1)})\) before normalization. Shifting the dyad endpoints by h costs \(O(L^{O(1)})\); here and below use \(\lambda_X\) equal to this formula on a slightly larger interval.

Apply Hughes, with \(\nu=-h\), to replace \(\Lambda(n+h)\) by \(\Lambda_z(n+h)\), keeping both \(1/L\) and \(\lambda_X\). Choose its saving exponent larger than all preceding fixed powers together, including \(O(L^{D_1+2})\) rounded slope classes, the factor \(XL^{-1}/H\), and A plus 4; then fix the resulting \(B_0,K_0\), increasing \(B_0\) if necessary. Use **exactly** \(K_0\) marks, the first occupied bands T, regardless of \(D_0\). In \(n=ag\), with one prime from each marked band in a, average all selections using
\[
 \prod_{i\in T}(1+\omega_i(g))^{-1}\prod_{i<\max T,\ i\notin T}1_{\omega_i(g)=0}.
\]
For squarefree u this gives total weight 1; when enforcing only squarefreeness of the rough part of g, the omitted gcd test \((a,g)=1\) costs \(O(X/Y)\) times a log power by the repeated-prime bound and \((j+1)^{K_0}\). The cell of n is readable from g and T, adding one per marked band. Fix which marked primes divide d. At log frequencies \(\xi,\tau\) for the step and \(\lambda_X\), the selected prime in band i has factor
\[
      p^{\,\sqrt{-1}\{\xi(1_{i\text{ selected into }d}-\alpha)+\tau\}} .
\]
This is one admissible multiplicative band weight for each common rounded slope. All other factors, including the shift phase, cut choice, remaining divisor assignments, and b, are external weights on g. The number of choices of T and assignments is \(O_{K_0}((2+2\ell)^{K_0})=O_{K_0}(L)\). Thus no circular cost depending on \(K_0\) was assumed. Undo the smoothing and rounding on the model side. This step takes the cited preprint as an input, not as an independently reverified proof.

## 3. Model with all occupied counts fixed

Here are details to retain arbitrary log accuracy, rather than replacing any relative \(O(1/L)\) correction by an error. Put \(s=\log_X(N/b),\ a=\alpha s+\rho,\ x_i=\log_X p_i\), and use simplex density \(d\mu_j^s=\prod_{i<j}dx_i/(j!\prod_{i\le j}x_i)\), \(\sum x_i=s\). For each cell, up to errors whose **total weighted charge** is \(O(L^{-A})\), the desired model is
\[
 \frac{\mathfrak S_z(b)}{b\mathfrak S_2}\int_X^{2X}\!\!
       \lambda_X(\log N-L)\frac{dN}{X}
 \int_{\substack{x_i>c,\ \sum x_i=s\\\text{counts } \mathbf m}}
       D_{\mathbf x}(a)\,d\mu_j^s,\quad
 D_{\mathbf x}(a)=\sum_{S\subseteq[j]}(-1)^{|S|}1_{x_S<a},\ \ x_S=\sum_{i\in S}x_i, \tag{2}
\]
where the band tests are on \(Lx_i\), and for odd b
\[
 \mathfrak S_z(b)=2\!\!\!\prod_{\substack{2<p\le z\\p\nmid b}}\!\!
          (1-1/(p-1)^2)
          \prod_{\substack{2<p\le z\\p\mid b}}(1-1/p)^{-1}
         \ll\log z .
\]
Indeed grid the **unscaled** log prime coordinates at mesh \(\eta'=L^{-D_2}\), including complete boundary boxes, with ordered lists divided by \(j!\). Repetition cost is negligible as before, even for lists with equal primes as each integer gets multiplicity at most 1 after division. For the last prime of size P, with all others fixed, each odd prime \(\le z\) not dividing b forbids one reduced class, the others none; at 2 the integer \(n+h\) is odd. Bonferroni to the two orders adjacent to \(\ell^2\) has all moduli \(z^{O(\ell^2)}=P^{o(1)}\), and model tail smaller than any fixed log power by the exponential-series remainder with mean \(O(\log\log z)\). Maximal BV at both endpoints saves any prescribed relative log power on the length \(\asymp P\eta'\) by increasing its exponent, since \(\log P\gg L^\kappa\); this gives the displayed local product. Apply PNT in the other cells to the same precision. This is the argument of [L27 §4](moving-kernel.md) with the b factors retained.

For clarity, the total unsigned grid integral at fixed b,j with the unit kernel is \(O((X/b)L^{O(1)})\): bound \(e^{\sum \log p_i}\ll X/b\) and sum harmonic lengths \((\ell+O(1))^j/j!\). Each boundary plane has one coefficient bounded away from zero (for a divisor cut, \(1_{i\in S}-\alpha\)); integrating that coordinate first gains \(O_\delta(j\eta')\). Planes for the b-dependent dyad, lower cutoff, occupancies and the cell-dependent divisor cuts number \(L^{O_{C_0}(1)}\) per b. The variation of \(\lambda_X\) on each box is \(O(j\eta')\). The above bounds, \(2^j\), retained weights and \(\sum1/b\ll L\) leave an arbitrary power saving by choosing \(D_2\) and then BV/PNT exponents. Finally \(N=b\exp(\sum \log p_i)\) gives \(dN/(bL)\,d\mu_j^s\), yielding (2).

## 4. Interior derivatives and mandatory differences

Write \(F_r(s,a;c)=\int_{x_i>c}D_{\mathbf x}(a)d\mu_r^s\) without occupancy tests. For \(|w|=1\), define
\[
 J_w(v)=1+\sum_{\ell'\ge1}\frac{w^{\ell'}}{\ell'!}
       \int_{t_i>1,\ \sum t_i\le v}\prod_i\frac{dt_i}{t_i}\quad(v\ge0),
 \qquad J_w(v)=0\quad(v<0).
\]
The measure \(dJ_w(x/c)\) has an atom 1 at zero and density \(f_{w,c}(x)=(w/x)J_w(x/c-1)\) for \(x>c\), zero on \(0<x<c\): on each positive slice insert \(\sum t_i/v=1\) and integrate out the selected axis. For \(x\in[\delta/5,2]\), any fixed number D of derivatives of f are \(O_{D,\delta}(c^{-1})\) uniformly. Indeed \(|J_w(v)|\le\max(1,v)\) by dropping the sum restriction and integrating each \(t_i\le v\); differentiating \(J_w((x-c)/c)\) gives **exactly** \(f_{w,c}(x-c)\). The finitely many shifts stay above \(\delta/6\) for small c. This also justifies smoothness there to that order.

For \(0<a<s\) the series \(\sum_{r\ge1}w^r F_r(s,a;c)\) is the convolution of \(dJ_{-w}(x/c)\) restricted to \(x<a\) with \(dJ_w\) at complementary mass \(s-x\), evaluated as a density in s. Indeed the signs choose two complementary lists with factorials \(1/(l!(r-l)!)\). Hence in the interior
\[
  \partial_a\sum_{r\ge1}w^r F_r(s,a;c)=f_{-w,c}(a)f_{w,c}(s-a),\qquad
  \left|\partial_a^{D}F_r(s,a;c)\right|\ll_{\delta,D}c^{-2}
        \quad(D\ge1,\ a,s-a\ge\delta/5,\ s\le2).                    \tag{3}
\]
The second claim follows by coefficient extraction on the unit circle; the series at fixed c,s is finite. The \(x=0\) atom is independent of a on this range, and \(x=s\) never enters.

Expand the exact occupancy indicator using
\[
 1_{m_i=\#_i}=\sum_{\nu_i\ge m_i}(-1)^{\nu_i-m_i}
            \binom{\nu_i}{m_i}\binom{\#_i}{\nu_i}.
\]
For fixed \(\nu\), mark the resulting \(|\nu|=\sum\nu_i\) coordinates y in prescribed bands. Their integration weight, apart from the sign, is
\(\prod_i\binom{\nu_i}{m_i}/\nu_i!\) times \(\prod dy/y\), and their total \(T=\sum y\le C_0\ell L^{\vartheta-1}=o(1)\). The case \(r=j-|\nu|=0\) is impossible since \(T<s\). The remaining integral is
\[
              \prod_{y}(1-\tau_y)\ F_r(s-T,a;c),
              \qquad (\tau_y f)(a)=f(a-y).                        \tag{4}
\]
In particular, the first argument **does not change** across the choices in the alternating difference. All cut arguments and complements exceed \(\delta/5\). Choose any fixed \(D_0\le\sum m_i\). Apply (3) to \(D_0\) of the differences, using \(|y|\le L^{\vartheta-1}\), and bound the remaining differences absolutely. This gives \(O_{\delta,D_0}(2^{|\nu|}c^{-2} L^{-D_0(1-\vartheta)})\). The sum of the absolute remaining weights over \(\mathbf m,\nu\), including \(2^{|\nu|}\), is at most
\[
            \exp(4(\log2)\#\mathrm{bands})=L^{O(1)} .
\]
Here we first bounded at each cell's own argument and only then summed the binomial coefficients. All other weights and sums in (2) are fixed powers of L independent of \(D_0\). Take \(D_0\) sufficiently large and (1) follows.

**What remains.** With \(D(n;1/2,0)=A\), the entire signed discrepancy on any selection of the stated cells is negligible on H. The other cells can carry all prime inputs, with \(b=1,j=1,\mathbf m=0\) for those rows; their contribution is exactly the twin atom. No estimate of that complementary signed total is implied. The proof fails for \(D^2\): one occupied coordinate now shifts two cuts jointly and (3) does not give uniform derivatives at coincident cuts.

**Finite test.** [occupied97.py](occupied97.py) replays marking, gcd and strict-cut conventions on both true shifts, the complete count inversion and (4) on a rational mesh, and one-dimensional exact density derivatives. It is not a test of the asymptotic input.
