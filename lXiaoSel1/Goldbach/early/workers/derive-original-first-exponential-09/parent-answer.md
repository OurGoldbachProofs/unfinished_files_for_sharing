Let \(\mathcal Q_d=\{dq:q\in\operatorname{supp}\psi\}\), so \(q'\asymp Q'=dQ\) but \(\#\mathcal Q_d\asymp Q=Q'/d\). Write \(H=H_1\).

## 1. Cauchy reduction

For fixed \(d\), put
\[
F_{q',r}=\sum_{\substack{n\sim U\\(n,q'r)=1}}\alpha_n
 \sum_{0<|h|\le H}\widehat\psi\!\left(\frac{hV}{q'r}\right)
 e\!\left(\frac{ah\bar n}{q'r}\right),\qquad
A_{q'}=\sum_{r\sim R}\frac{\eta_r}{r}F_{q',r}.
\]
Then
\[
E_1(d)=\sum_{q'\in\mathcal Q_d}\psi(q'/dQ)
 \sum_s\frac{\overline{\eta_s}\,\overline{B_s}}{q'\phi(q's)}A_{q'}.
\]
Cauchy over \((q',s)\) gives
\[
|E_1(d)|^2\le
 \left(\sum_{q',s}\frac{|\eta_sB_s|^2}{q'^2\phi(q's)^2}\right)
 \left(\sum_{q',s}|A_{q'}|^2\right).
\]
Since \(|B_s|\le U\), \(|\eta_s|\le\tau(ds)\), and
\(\phi(q's)\gg x^{-\varepsilon}q's\),
\[
\sum_{q',s}\frac{|\eta_sB_s|^2}{q'^2\phi(q's)^2}
 \ll x^\varepsilon U^2\sum_{q'\in\mathcal Q_d}q'^{-4}\sum_{s\sim R}s^{-2}
 \ll x^\varepsilon\frac{U^2}{Q'^3R}.
\]
Indeed,
\[
\sum_{q'\in\mathcal Q_d}q'^{-4}\asymp d^{-4}Q^{-3}=Q'^{-3}.
\]
The \(s\)-sum in the second factor costs only \(O(R)\).

Apply Cauchy over \(n\) inside \(A_{q'}\). Choose a fixed smooth \(w\ge1\) on the \(n\)-interval. Then
\[
|A_{q'}|^2\ll U\sum_n w(n/U)
 \left|\sum_r\frac{\eta_r}{r}{\bf1}_{(n,q'r)=1}
 \sum_h\widehat\psi\!\left(\frac{hV}{q'r}\right)
 e\!\left(\frac{ah\bar n}{q'r}\right)\right|^2.
\]
After expanding \(r,r',h,h'\), the two coprimality indicators give
\((n,q'rr')=1\). If \(L=q'rr'\), then
\[
e\!\left(\frac{ah\bar n_{q'r}}{q'r}\right)
=e\!\left(\frac{ahr'\bar n_L}{L}\right),
\quad
e\!\left(\frac{ah'\bar n_{q'r'}}{q'r'}\right)
=e\!\left(\frac{ah'r\bar n_L}{L}\right).
\]
Thus the phase is \(e(aj\bar n/L)\), \(j=hr'-h'r\). The factors
\(\eta_r\eta_{r'}/(rr')\) cost \(x^\varepsilon R^{-2}\); both
\(\widehat\psi\)-factors are uniformly bounded. Consequently
\[
\sum_{q'\in\mathcal Q_d}|A_{q'}|^2
 \ll x^\varepsilon\frac{U}{R^2}T,
\]
and hence
\[
\boxed{|E_1(d)|^2\ll x^\varepsilon
 \frac{U^3}{Q'^3R^2}T.}
\]
This accounts for every \(s,n_2,r,r',n\) index. In particular, the \(n_2\)-sum is used only through \(|B_s|\le U\); no positivity of \(B_s\) is assumed. The divisor weights are absorbed into \(x^\varepsilon\), and \(\alpha\) disappears through the first \(n\)-Cauchy factor.

## 2. Smooth incomplete inverse bound

For
\[
I(A;l)=\sum_{(n,l)=1}w(n/U)e(A\bar n/l),
\]
Poisson summation in residue classes gives
\[
I(A;l)=\frac{U}{l}\sum_{k\in\mathbb Z}
 \widehat w(kU/l)S(k,A;l).
\]
Let \(\lambda=U/l\). For \(k\ne0\), the permitted Weil bound yields
\[
|I_{\ne0}|\ll \tau(l)\sqrt l\,
 \lambda\sum_{k\ne0}(1+\lambda|k|)^{-N}\sqrt{(k,A,l)}.
\]
Writing the gcd factor as a divisor sum, and using
\[
\lambda\sum_{m\ne0}(1+\lambda d|m|)^{-N}\ll d^{-1},
\]
uniformly in \(\lambda\), gives a further factor \(\tau(l)\). Therefore
\[
I_{\ne0}\ll\tau(l)^2\sqrt l.
\]
For \(k=0\),
\[
\frac{U}{l}|S(0,A;l)|\le \frac{U(A,l)}l.
\]
Hence, without any hypothesis on \(U/l\),
\[
\boxed{|I(A;l)|\ll \tau(l)^2\sqrt l+\frac{U(A,l)}l.}
\]

## 3. The \(T\)-sum

Here \(l=q'rr'\) and \(A=aj\). The original support supplies
\((a,q'r)=1\) for each \(r\), hence \((a,q'rr')=1\). Thus
\((aj,l)=(j,l)\); removing \(a\) is justified.

For \(j\ne0\),
\[
(j,rr')\le (r,r')^2(h,r)(h',r').
\]
To check shared prime powers, let
\[
\alpha=v_p(r),\ \beta=v_p(r'),\ \gamma=v_p(h),\ \delta=v_p(h').
\]
Assume \(\alpha\le\beta\). If \(\gamma+\beta=\delta+\alpha\), possible cancellation gives only
\[
v_p(j)\ge\gamma+\beta,
\]
but the right-hand exponent is at least
\[
2\alpha+\min(\gamma,\alpha)+\min(\delta,\beta)\ge\alpha+\beta,
\]
which bounds \(\min(v_p(j),\alpha+\beta)\). If the two valuations are unequal, \(v_p(j)\) is their minimum; splitting according as \(\gamma\ge\alpha\) or \(\gamma<\alpha\) gives the same inequality. The case \(\beta<\alpha\) is symmetric. Thus shared factors cause no loss.

Also,
\[
\sum_{q'\asymp Q'}\frac{(j,q')}{q'}\ll x^\varepsilon,
\]
and
\[
\sum_{r,r'\sim R}\frac{(r,r')^2}{rr'}\ll R(\log R)^2.
\]
Therefore the nonzero-\(j\) Ramanujan contribution is
\[
\ll x^\varepsilon UH^2R.
\]

For \(j=0\), write \(r=ga,r'=gb\), \((a,b)=1\). Then
\(h=ak,h'=bk\), so the number of signed solutions is at most
\(2\lfloor H/\max(a,b)\rfloor\). Summing over \(g,a,b\) gives \(O(HR)\). Hence this contribution is \(O(UQ'HR)\) if \(d\mid q'\) is discarded, and \(O(UQ'HR/d)\) if it is retained.

The Weil contribution is respectively
\[
O\!\left(H^2Q'^{3/2}R^3\right),\qquad
O\!\left(H^2Q'^{3/2}R^3/d\right).
\]
All these extensions are legitimate only after taking absolute values. Keeping \(d\mid q'\) therefore gives the slightly stronger
\[
T\ll x^\varepsilon\left(
 \frac{UQ'HR}{d}
 +\frac{H^2Q'^{3/2}R^3}{d}
 +UH^2R\right).
\]
Since
\[
H\asymp \frac{Q'R}{V}(\log x)^5
 \asymp \frac{UQ'R}{x}(\log x)^5,
\]
the claimed, slightly weaker estimate follows:
\[
T\ll x^\varepsilon\left(
 \frac{U^2Q'^2R^2}{x}
 +\frac{U^2Q'^{7/2}R^5}{x^2}
 +\frac{U^3Q'^2R^3}{x^2}\right).
\]
Inserting this in the Cauchy estimate proves
\[
\boxed{|E_1(d)|^2\ll x^\varepsilon\frac{U^4}{Q'^2}
 \left(\frac{UQ'}x+\frac{UQ'^{5/2}R^3}{x^2}
 +\frac{U^2Q'R}{x^2}\right).}
\]

## 4. Power savings and the \(d\)-sum

Since \(Q'\ll Q_1D\) and \(DR\asymp Q_2Q_3\),
\[
\frac{UQ'}x\ll\frac{UQ_1Q_2Q_3}{x}\ll x^{-9\sigma}.
\]
Likewise,
\[
\frac{U^2Q'R}{x^2}\ll\frac{U^2Q_1Q_2Q_3}{x^2}
 \ll x^{-1/2-9\sigma}.
\]
For the middle monomial,
\[
Q'^{5/2}R^3\ll Q_1^{5/2}Q_2^3Q_3^3.
\]
Using the supplied identity and
\[
q-n<-\sigma,\quad
2n+u+2v<1-8\sigma,\quad
n+q+5u+2v<\frac{57}{32}-15\sigma,
\]
gives
\[
n+\frac52q+3u+3v
 <\frac{1021}{512}-\frac{147}{8}\sigma,
\]
so the middle monomial is
\[
\ll x^{-3/512-(147/8)\sigma}.
\]
The fourth displayed hypothesis is not needed for this first block; the lower bound \(|a|\ge c_0x\) is used in the third inequality above.

Taking square roots and summing \(d\asymp D\), the factor \(Q'^{-2}\) gives
\[
\sum_{d\asymp D}\frac1d\ll1.
\]
Choosing the implicit \(x^\varepsilon\) with \(\varepsilon=\sigma/2\), the weakest saving is still \(x^{-17\sigma/4}\). Finally
\[
D\le y^2=x^{2/\log\log x}\le x^{15\sigma/4}
\]
for sufficiently large \(x\), so this fixed-power slack buys the external factor \(D^{-1}\):
\[
E_1\ll \frac{U^2}{DQ}x^{-\sigma/2}.
\]

There is an even more immediate observation. From \(DR\asymp Q_2Q_3\),
\[
H_1\asymp \frac{Q_1Q_2Q_3}{V}(\log x)^5
 <x^{-9\sigma}Q_3^{-1}(\log x)^5<1
\]
for sufficiently large \(x\). Then no nonzero integer \(h\) satisfies \(|h|\le H_1\), so the actual \(E_1\) is empty. At \(H_1=1\), the signed choices are exactly \(h=\pm1\); for \(H_1<1\), there are none.

The reciprocal \(1/q'=1/(qd)\) is already inside \(\ell=qd\); no external \(1/d\) was inserted. Uniform constants depend only on the fixed functions, \(c_0,\sigma,\kappa\), and the support constants. The summed variables are \(d,q',r,r',s,n,n_2,h,h'\); all other parameters are fixed.
