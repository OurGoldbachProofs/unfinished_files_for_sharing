Let \(\mathcal M=\|\beta\|_2\). The three endpoint corrections are as follows.

### Lemma 1: Uniform large-frequency tail

Set \(q=D/C\) and \(T=x^\delta/q=x^\delta C/D\). For every \(L>1\),
\[
\sum_{|n|>T}(1+q|n|)^{-L}
 \ll_L (1+q^{-1})x^{-\delta(L-1)}.
\tag{1}
\]
Indeed, if \(T\ge1\), comparison with the integral gives
\[
\sum_{n>T}(1+qn)^{-L}
 \ll_L (1+q^{-1})(1+qT)^{1-L},
\]
and \(qT=x^\delta\). If \(T<1\), then \(q>x^\delta\), and
\[
\sum_{|n|\ge1}(1+q|n|)^{-L}
 \le 2q^{-L}\zeta(L)\ll_Lx^{-\delta L},
\]
which also implies (1). Thus the missing factor is \(1+C/D\), but it remains harmless.

On the support of \(\psi(c/C)\), \(c\asymp C\), so \(D/c\asymp D/C\). Moreover, the number of positive supported integers \(c\) is \(O(1+C)\), including the case of no such integer when \(C\) is tiny. Using Schwartz decay, \(|S|\le c\), and Cauchy–Schwarz on beta,
\[
\begin{aligned}
|\mathcal K_{|n|>T}|
&\ll_L D(1+C)\sqrt{YZ}\,\mathcal M
 \sum_{|n|>T}(1+|n|D/C)^{-L}\\
&\ll_L D(1+C)\sqrt{YZ}\,\mathcal M
 (1+C/D)x^{-\delta(L-1)}.
\end{aligned}
\]
All remaining factors have fixed polynomial bounds in \(x\). Choosing \(L\) after \(A\) therefore gives
\[
\mathcal K-\mathcal K_{|n|\le T}
 =O_A(x^{-A}\mathcal M).
\]
This remains valid when \(T<1\); then every nonzero frequency is discarded.

### Lemma 2: Zero frequency

Let \(n=\mathfrak au\ne0\). The pointwise assertion \((n,c)\le\tau(|n|)\) is false, but
\[
|S(0,n;c)|=|c_n(c)|\le(n,c).
\]
Using
\[
(n,c)=\sum_{d\mid(n,c)}\varphi(d),
\]
and ignoring the harmless restriction \((c,z)=1\), we obtain
\[
\begin{aligned}
\sum_{\substack{c\ge1\\c/C\in\operatorname{supp}\psi}}
 \frac{(n,c)}c
&\le
\sum_{d\mid |n|}\varphi(d)
\sum_{\substack{k\ge1\\dk/C\in\operatorname{supp}\psi}}
 \frac1{dk}\\
&\ll\sum_{d\mid |n|}\frac{\varphi(d)}d
\ll\tau(|n|).
\end{aligned}
\]
Here the inner harmonic sum is uniformly \(O(1)\), since its integers lie in an interval with endpoint ratio at most \(5\). If \(C\) is too small for any positive supported \(c\), the sum is zero.

Consequently, without using cancellation in beta,
\[
|\mathcal K_0|
\ll D\sum_{u,z}|\beta(u,z)|\tau(|\mathfrak au|)
\ll_\varepsilon x^\varepsilon D\sqrt{YZ}\,\mathcal M,
\]
because \(\mathfrak a,u\) are polynomially bounded. This is uniform for arbitrary complex beta and \(\mathfrak au\ne0\).

### Lemma 3: Clipped intervals by finite DFT

Let
\[
D_P=\{m\in\mathbb Z:P<m\le2P\},
\]
and let \(I\subseteq D_P\) be the clipped consecutive interval. Choose
\[
J_0=\lfloor4P\rfloor+1>4P
\]
and periodically extend \(1_I\) modulo \(J_0\). Its finite Fourier coefficients are
\[
a_r=\frac1{J_0}\sum_{n\bmod J_0}1_I(n)e(-rn/J_0),
\qquad
1_I(m)=\sum_{r\bmod J_0}a_r e(rm/J_0).
\]
For an interval, the geometric-sum formula gives
\[
|a_r|\ll\min\!\left(1,\frac1{J_0\|r/J_0\|}\right),
\]
and hence
\[
\sum_{r\bmod J_0}|a_r|\ll\log J_0\ll\log(2+P).
\tag{2}
\]
Therefore, for every existing common phase \(\omega\),
\[
\sum_{m\in I}e(m\omega)R_{j,\infty}(m)
 =
\sum_{r\bmod J_0}a_r
 \sum_{m\in D_P}
 e\!\left(m\left(\omega+\frac r{J_0}\right)\right)R_{j,\infty}(m).
\tag{3}
\]
The coefficients depend only on \(I,P,J_0\), not on \(z\) or spectral height, and all shifted phases are real. Minkowski in the positive Hilbert norm over \((z,j)\) therefore costs one factor \(\log(2+P)\), which may be recorded as the stipulated \(\log^2(2+P)\) endpoint loss.

For \(P=\tfrac12\), \(D_P=\{1\}\), so the singleton is handled directly; the same \(J_0=3\) DFT also works. No cardinality equality \(\#I=P\) is used.

**Endpoint-half verdict:** PASS after these corrections; the quoted author proof as written is not a valid PASS because its tail estimate omits \(1+C/D\), its zero-frequency pointwise bound is false, and its no-completion claim does not follow from the full-dyad theorem.
