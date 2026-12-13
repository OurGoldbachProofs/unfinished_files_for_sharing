Let \(\Lambda=\log\log x\). The conclusions below are conditional on the stated primitive Shiu theorem, Mertens’ bound, and the permitted fixed-power divisor mean.

### 1. Shiu corollary and the translated estimate

Since \(f\ge1\), the hypothesis \(f\le Lx^{-\delta}\) implies \(L\ge x^\delta\). Split \(I\) at zero. Reflect negative parts by \(v\mapsto-v\), which changes \(r\) to \(-r\). Pad each positive or reflected component to a same-sign interval of length \(H=2L\); if a component touches zero, use an initial interval \((0,H]\). The padded endpoints remain \(O(x^K)\), because \(L\le2x^K\). Thus tiny components and intervals through zero cause no difficulty.

Put
\[
g=(r,f),\qquad k=f/g,\qquad r=g r_0.
\]
Every solution satisfies \(v=gn\), with
\[
n\equiv r_0\pmod k,\qquad (r_0,k)=1.
\]
The padded \(n\)-interval has length \(h=H/g\), and
\[
k\le h x^{-\delta},\qquad h\ge 2x^\delta,
\]
because \(g\le f\). Choose
\[
\eta=\min\!\left(\frac{\delta}{8K},\frac14\right)
\]
and take both Shiu margins equal to \(\eta\), shrinking them if necessary. If \(X\ll x^K\) is the upper endpoint, then
\[
X^\eta\ll x^{\delta/8}<h,
\]
while
\[
\frac{k}{h^{1-\eta}}
 \le x^{-\delta}h^\eta
 \ll x^{-7\delta/8}<1.
\]
Thus Shiu’s two fixed-margin hypotheses hold uniformly.

For \(F(n)=\tau(n)^J\), take \(A_1=2^J\); the usual bound \(\tau(n)^J\ll_{J,e}n^e\) supplies the second function hypothesis. Shiu gives
\[
\sum_{\substack{X-h<n\le X\\n\equiv r_0\;(k)}}\tau(n)^J
 \ll \frac{h}{\phi(k)\log X}
 \exp\!\left(2^J\sum_{p\le X}\frac1p\right)
 \ll \frac{h}{\phi(k)}(\log x)^{O_J(1)}.
\]

The omitted modulus \(k=1\) follows by writing \(n=2^e u\), \(u\) odd. Choose \(E\) so that
\[
2^E\asymp h x^{-\delta/2}.
\]
For \(e\le E\), the \(u\)-interval has length \(h/2^e\ge x^{\delta/2}\), so the primitive modulus \(2\) case applies; the factor
\[
\tau(2^e u)^J=(e+1)^J\tau(u)^J
\]
is summable over \(e\). For \(e>E\), the number of possible \(n\) is at most
\[
h/2^{E+1}+1\ll x^{\delta/2}+1.
\]
Using the fixed-power divisor bound with exponent \(\delta/(16K)\),
\[
\tau(n)^J\ll x^{\delta/16},
\]
so this tail is \(O(x^{9\delta/16})\ll h\). This is the actual spare power; no \(x^\varepsilon\) remains.

Now \(g\mid f\) and \(v=gn\) imply, prime by prime,
\[
\tau(gn)\le \tau(f)\tau(n).
\]
Moreover, for fixed \(J>0\),
\[
\frac{k}{\phi(k)}
 =\prod_{p\mid k}\left(1-\frac1p\right)^{-1}
 \ll_J 2^{J\omega(k)}
 \le \tau(f)^J.
\]
Indeed, all sufficiently large prime factors satisfy \((1-1/p)^{-1}\le2^J\), and the finitely many remaining factors are absorbed. Consequently,
\[
\sum_{\substack{v\in I\\v\equiv r\;(f)\\v\ne0}}\tau(|v|)^J
 \ll \frac{L}{f}\tau(f)^J(\log x)^{O_{J,K,\delta}(1)}.
\]
This proves the stated \(\tau(f)^J\) exponent. If \(r\equiv0\pmod f\), then \(g=f\) and \(k=1\); in particular \(f=1\) is covered by the preceding \(k=1\) argument. Endpoint conventions add at most two terms, absorbed by \(L/f\ge x^\delta\) and the same fixed-power bound.

For the mixed estimate, apply the corollary first to \(v\), exponent \(2J\), and then to \(v-a\), exponent \(2J'\), with residue \(r-a\). Choose the height parameter \(K_1\) so that
\[
I-a\subset[-x^{K_1},x^{K_1}]
\]
uniformly for \(|a|\le x^{1+\kappa}\) (for example enlarge \(K\) by \(2\)). Cauchy gives
\[
\sum_{\substack{v\in I,\ v\equiv r\;(f)\\v\ne0,a}}
 \tau(|v|)^J\tau(|v-a|)^{J'}
 \ll
 \frac{L}{f}\tau(f)^{J+J'}(\log x)^{O_{J,J',K,\delta}(1)}.
\]
No lower-endpoint condition on \(a\) is used.

### 2. Smooth-tail Rankin estimate

Let \(X=x^{4/5}\), \(\rho=1/\log z\), and \(s(l)=\operatorname{sm}(l;z)\). Rankin’s inequality gives
\[
\sum_{\substack{l\le X\\s(l)\ge y}}\frac{\tau(l)^J}{l}
\le y^{-\rho}
\prod_{p\le X}\sum_{e\ge0}(e+1)^Jp^{-e}
 p^{\rho e\mathbf1_{p\le z}}.
\]
Restricting the unrestricted Euler product to primes \(p\le X\) is legitimate because every \(l\le X\) has no larger prime factor. All prime powers are retained. For \(p\le z\),
\[
p^\rho\le e,\qquad
\log\!\left(\sum_{e\ge0}(e+1)^Jp^{-(1-\rho)e}\right)
 \ll_J p^{-1+\rho}\ll_J\frac1p.
\]
For \(z<p\le X\), the corresponding bound is \(O_J(1/p)\). Hence the product is
\[
\exp(O_J(\log\log x)).
\]
Since
\[
\frac{\log y}{\log z}
=\frac{\log x/\Lambda}{\log x/\Lambda^3}
=\Lambda^2,
\]
we obtain
\[
\sum_{\substack{l\le x^{4/5}\\s(l)\ge y}}\frac{\tau(l)^J}{l}
\ll \exp\!\left(-\Lambda^2+O_J(\Lambda)\right).
\]
This is \(O_A((\log x)^{-A})\) for every fixed \(A\).

For a triple \(l=q_1q_2q_3\), the number of ordered factorizations is at most
\[
\tau_3(l)\le\tau(l)^2.
\]
Also,
\[
s(l)=s(q_1)s(q_2)s(q_3),
\]
even when the \(q_i\) share primes. Thus \(s(q_2)>y\) or \(s(q_3)>y\) implies \(s(l)>y\); the converse is unnecessary.

Collapse ordered pairs \(n,m\) at product \(v=nm\). Before the later normalization,
\[
|w(v)|\le\sum_{m\mid v}\tau(m)^B\ll_B\tau(v)^{B+1}.
\]
ed products lie in an interval of length \(O(x)\). For each actual \(l\le x^{4/5}\), the Shiu corollary with, say, margin parameter \(1/10\), applies to \(v\equiv a\pmod l\), giving
\[
\sum_{\substack{v\equiv a\;(l)\\v\ne a}}|w(v)|
 \ll \frac{x}{l}\tau(l)^{B+1}(\log x)^{O_B(1)}.
\]
The bad factorized progression is therefore bounded by \(x\) times the Rankin tail with a fixed enlarged exponent. For the mean term, use its actual coefficient:
\[
\frac1{\phi(l)}
=\frac{l/\phi(l)}l\le\frac{\tau(l)}l.
\]
Hence
\[
\sum_{\text{bad triples}}\frac1{\phi(l)}
\le
\sum_{\substack{l\le x^{4/5}\\s(l)\ge y}}
\frac{\tau(l)^3}{l},
\]
again a Rankin tail. The ordered-pair count is \(O(UV)=O(x)\). No \(x^\varepsilon\) factor is introduced, so the logarithmic saving survives.

### 3. Truncating \(\tau(m)\)

Set \(T=(\log x)^C\), and split
\[
\beta_m=\beta_m^{\,>}+\beta_m^{\,\le},
\qquad
\beta_m^{\,>}=\beta_m\mathbf1_{\tau(m)>T}.
\]
For the exceptional progression weight,
\[
\begin{aligned}
|w_{>}(v)|
&\le \sum_{\substack{m\mid v\\\tau(m)>T}}\tau(m)^B\\
&\le T^{-1}\sum_{m\mid v}\tau(m)^{B+1}
 \ll_B T^{-1}\tau(v)^{B+2}.
\end{aligned}
\]
Thus the same Shiu summation over all \(l\le x^{4/5}\) gives
\[
O\!\left(xT^{-1}(\log x)^{D_1}\right),
\]
where \(D_1\) depends only on \(B\) and the fixed divisor exponents, not on \(C\).

For the exceptional mean term, the true \(1/\phi(l)\) gives a fixed logarithmic reciprocal sum, while
\[
\sum_{\substack{m\le2V\\\tau(m)>T}}\tau(m)^B
\le T^{-1}\sum_{m\le2V}\tau(m)^{B+1}
\ll_B \frac{V}{T}(\log x)^{O_B(1)}.
\]
Multiplication by the \(O(U)\) choices of \(n\) yields another
\[
O\!\left(xT^{-1}(\log x)^{D_2}\right).
\]

At \(v=a\), every factorized modulus contributes to the progression indicator rather than dividing \(v-a\). The number of factorizations is
\[
\sum_{l\le x^{4/5}}\tau_3(l)\ll x^{4/5}(\log x)^{O(1)},
\]
and the number of ordered factorizations of \(a\) is \(\tau(a)=x^{o(1)}\), uniformly for \(|a|\le x^{1+\kappa}\). Thus the separate cost is \(x^{4/5+o(1)}\). It is empty when \(a<0\), or when \(a\notin[UV,4UV]\), the actual possible product range.

Define
\[
\widetilde\beta_m=
\frac{\beta_m\mathbf1_{\tau(m)\le T}}{T^B}.
\]
Then \(|\widetilde\beta_m|\le1\), and the retained collapsed weight satisfies
\[
\left|\sum_{nm=v}\alpha_n\widetilde\beta_m\right|\le\tau(v).
\]
For \(N=|v-a|\ne0\),
\[
\sum_{l\mid N}\tau_3(l)\le\tau(N)^3,
\]
prime by prime. All exponents here are fixed and independent of \(C\).

For a requested final accuracy \(A\), choose \(C\ge A+\max(D_1,D_2)\). The later one-bounded estimate must then be proved with accuracy
\[
A_0=A+BC,
\]
so multiplication back by \(T^B\) is paid. The remaining signed coefficient is
\[
\alpha_n\widetilde\beta_m,
\]
with the original \(\gamma_i\) still present.

Finally, write uniquely
\[
q_2=s r,\qquad q_3=t u,\qquad
s=\operatorname{sm}(q_2;z),\quad t=\operatorname{sm}(q_3;z).
\]
After the bad smooth triples are removed, sum all admissible \((s,t)\) jointly by the original dyadic block \(D\le st<2D\), retaining their correlations with \(r,u\) and the \(q_i\)-ranges. No \(1/d\) factor is introduced by either truncation.

Self-audit: at \(f\asymp Lx^{-\delta}\), the chosen Shiu modulus margin is \(x^{-7\delta/8+o(1)}\); either sign of \(a\) is covered by the enlarged height and splitting at zero; \(r\equiv0\pmod f\) reduces to \(k=1\); and repeated prime factors are included both in the divisor inequalities and in every Euler factor. Therefore the audited entries **PASS FROM SHIU**, conditional on the later one-bounded estimate being supplied at the stated accuracy.
