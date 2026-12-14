# R97-L44 · Releasing one divisor log on the integer prime axis

## 1. Transfer scope and gate

For **each** \(h=\pm2\), \(L=\log X,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\),
\(P=1_{\mathbb P}, H=\mathfrak S X/L^2\), and
\([F]=H^{-1}\sum_{X<n\le2X} P(n+h) F(n),\ B_X=[P(n)]\).
Set \(0<\delta<5\cdot10^{-5}\), **fixed before** \(X\to\infty\).
Let \(s(x)\) equal 0 at \(x\le0\), 1 at \(x\ge1\) and
\(e^{-1/x}/(e^{-1/x}+e^{-1/(1-x)})\) in between. Use Du's
\[
 \psi(u)=-u\,s(2-|u|),\quad h_\delta(t)=\delta\psi((t-1/2)/\delta),\quad
 w(t)=1_{t\le1/2}\{1/2-t-h_\delta(t)\}.
\]
Here \(x_d=\log_n d\) in the next three sums (including at the endpoints):
\[
 M_\delta(n)=\sum_{d\mid n}\mu(d)w(x_d),\quad
 \Gamma_\delta(n)=\sum_{d\mid n}\mu(n/d)w(x_d),\quad
 \mathcal H_\delta(n)=\sum_{d\mid n}\mu(d)h_\delta(x_d).
\]
These are **not** \(M_X\) of [R97y](../lead/deconvolve.md). Keep
\(R_f(n)=\sum_{d\mid n}\mu(d) f(\log_X d)\) on **base X** throughout, for a fixed
real smooth f with smooth compact extension, \(f(0)=1\), zero on \([.48,\infty)\);
in particular [R97r](../lead/smooth.md)'s f. Put \(D=\log(1/\delta)\) and
\(\delta_F=1-(1+\log\log 2)/\log 2=.0860713\ldots\). Then
\[
 \boxed{\limsup_X [|\mathcal H_\delta|]\ll \delta^{\delta_F}/\sqrt D,\qquad
 \limsup_X [|\mathcal H_\delta|R_f^2]\ll_f\delta^2.}                       \tag{1}
\]
This is an integer **one true shifted prime** bound. There is no invocation
of a two-polynomial estimate, or of independence of the two axes. It controls
the collar only. In particular, one may send \(\delta\downarrow0\) *after* the
limsup; (1) does not give a moving width on the X scale.

Exactly for \(n>1\), \(w(t)-w(1-t)+h_\delta(t)=1/2-t\) implies
\[
 \Lambda(n)/\log n=M_\delta(n)-\Gamma_\delta(n)+\mathcal H_\delta(n).
                                                                    \tag{2}
\]
On squarefree n, \(\Gamma_\delta=\mu(n)M_\delta\), so \(\mathcal H_\delta=0\)
on the even layers. No squarefree hypothesis is required for (2).
For fixed \(\delta\), \([M_\delta]=1+o(1)\): integrate the short ramps
\(\sum_{d\mid n}\mu(d)(a-x_d)_+\) against \(w''(a)\,da\).
Their bracket tends to 1 for fixed \(a\le1/2\) by
[LD14 §5](../../round90/long-divisors/linear.md); only
\(1/2-2\delta\le a\le1/2-\delta\) is used, with total signed weight 1
and domination by LD14 (1). Equivalently apply BV on odd
\(d\le(2X)^{1/2-\delta}\) with the varying endpoint by partial summation,
using the odd \(\mu/\varphi\) moments. Prime powers with exponent ≥2 in
\(\Lambda/\log\) cost \(o(1)\), also after \(R_f^2\). Thus
\[
 \begin{split}
 \limsup_X|B_X-1+[\Gamma_\delta]| &\ll \delta^{\delta_F}/\sqrt D,\\
 \limsup_X|B_X-2(1-[1_{n\ {\rm composite}}\Gamma_\delta])|
      &\ll\delta^{\delta_F}/\sqrt D,\\
 \limsup_X|B_X-[(M_\delta-\Gamma_\delta)R_f^2]|&\ll_f\delta^2 .
 \end{split}                                                        \tag{3}
\]
In the **first** equation the full \([\Gamma_\delta]\) already includes
\(-B_X/2\); on primes \(M_\delta=1/2,\ \mathcal H_\delta=0,\ R_f=1\).
In the original notation \(U_X=[\lambda R_f^2]\), \(\lambda=(-1)^\Omega\).
Only if taking the prior [R97y (1)](../lead/deconvolve.md) as input,
for any fixed real c we obtain
\[
 \limsup_X\left|M_X+cB_X-\mathcal K_f(1/2)
       -[(\lambda+c(M_\delta-\Gamma_\delta))R_f^2]\right|\ll_{f,c}\delta^2.
                                                                    \tag{4}
\]
At c=1 primes cancel exactly. The original sign on the even squarefree
composites is unchanged; on odd squarefree composites the change is
\(-c\mathcal H_\delta\). Thus (4) is a tested rewrite, **not** a decrease
of the [LD67](../long-divisors/two-ramps.md) upper 4.780472016 at c=1.36067
and not the sufficient \(\liminf M_X\le2.17586184757\).
The price of the compact signed term is unpaid.

## 2. True-prime domination by continuous divisor differences

Write \(\Delta_y F(x)=F(x)-F(x+y)\), composing for a vector of shifts.
We detail the domination since using a finite-field orthogonality on integers
would not supply it. For each fixed \(z>1,\delta\),
\([z^{\omega(n)}|\mathcal H_\delta|]\ll_{z,\delta}1\), where \(\omega\) counts
distinct factors. Indeed \(|\mathcal H_\delta|\ll2^\omega\).
Discard \(\omega>A_z\log L\) by \(2^{-A_z\log L}\sum_{n\le2X}(4z)^{\omega(n)}
\ll_z 2^{-A_z\log L}XL^{4z-1}\) for large fixed \(A_z\); the moment bound
follows by the squarefree divisor expansion. Discard
\(n/\operatorname{rad}n>X^{1/10}\) by a square divisor of square root
\(>X^{1/20}\) and Cauchy with one more fixed moment. There exists a prime of
multiplicity one of size \(>X^{1/(2\omega)}\) (the product of all repeated
prime powers is at most \((n/\operatorname{rad}n)^2\)). Use the largest such
prime q and write \(n=mq\). For each m the two-root upper sieve for
q and \(mq+h\) prime in \(X/m<q\le2X/m\) costs
\[
 \ll\frac{X/m}{\log^2(X/m)}\prod_{\substack{p\mid m\\p>2}}
                    \frac{p-1}{p-2}\ll \omega^3 X/(mL^2)
\]
as in [LD14 §2](../../round90/long-divisors/linear.md). This is the only
prime upper sieve input in (1); m even is vacuous. By Fourier inversion
with phase \(2\pi i t x\), each factor p of m costs at most
\(u_t(p)=\min(2,2\pi|t|\log_X p)\); q costs 2. Absorbing \(\omega^3\)
by increasing z, the remaining harmonic Euler product is bounded by a
fixed polynomial in \(2+|t|\), since
\(\sum_{p\le2X}u_t(p)/(p-1)\ll1+\log(2+|t|)\) by weighted Mertens and
splitting at \(\log_X p=1/(2+|t|)\). The Fourier transform is Schwartz.
This proves the truncation, including after the bound \(R_f^2\ll_f4^\omega\).

Fix order \(j+1=\omega\) temporarily. By pairing the least prime in
\(\mathcal H_\delta\), the price on \(P^-(n)\le X^\epsilon\) is
\(O_{j,\delta,f}(\epsilon(1+|\log\epsilon|^{j-1}))+o(1)\), \(j\ge1\).
Indeed first take \(\epsilon<1/(3(j+1))\), keep the large q above, and
sum \((\log_X p)/(p-1)\) on the least p with the other \(j-1\) harmonic
sums bounded by \(O(1+\log(L/\log p))\) each (split \(\log_X p\)
dyadically). Order one needs only prime powers and primes; the latter
cost zero. After the cut any repetition costs \(o(1)\) by counting square
divisors. Thus we may pass to the squarefree, fixed-order interior, then
remove the cut after the X limit and sum in order; all resulting caps
will be nonnegative.

Write \(s_0=1-\sum y_i\) for the largest prime exponent and \(y_i\)
for the others. For each fixed cut and order the preceding q-sieve, harmonic
Mertens and Riemann approximation give an upper price with **absolute**
constant C times
\[
 \frac1{j!}\int_{0<y_i\le s_0}
   |\Delta_{\mathbf y,s_0}h_\delta(0)|\,\mathcal W(\mathbf y,s_0)
    \frac1{s_0^2}\prod_i\frac{dy_i}{y_i}.                              \tag{5}
\]
Here \(\mathcal W=1\) or \(|\Delta_{\mathbf y,s_0} f(0)|^2\). Indeed q is
unique, \(1/j!\) removes only the other permutations, the local correction
is \(1+o_{\epsilon,j}(1)\), and \(\log_X q=s_0+O(1/L)\), \(x_p=\log_X p+O(1/L)\).
Uniform continuity on the truncated compact suffices, and equality faces
are null for \(j>0\). No order-dependent constant survives into (5).
Reflection gives \(\Delta_{\mathbf y,s_0}h_\delta(0)
=(1+(-1)^j)\Delta_{\mathbf y}h_\delta(0)\).
Group \(b/2<s_0\le b,\ b=1,1/2,\ldots\); the tilt
\[
 d\nu_b(y)= e^{y/b}1_{0<y\le b}\frac{dy}{y}
\]
costs outside at most \(4e\,b^{-2} e^{-1/b}\), summable, since
\(\sum y\ge1-b\). Keep \(\sum y\le1\).
For the mixed case Fourier Cauchy gives
\(\mathcal W\ll_f\int|\widehat f(t)|\prod_i\min(2,2\pi |t|y_i)^2dt\)
after paying the terminal factor at most 4.

## 3. Linear release, and mixed-square charge

Put \(F(t)=h_\delta(t)/t\), extended by zero at the origin. Then
\[
 \Delta_{\mathbf y}h_\delta(0)
      =-\sum_i y_i\Delta_{\mathbf y\setminus i}F(y_i).                  \tag{6}
\]
This is Du's log release (expand each nonempty subset and assign its total
to its members). Against \(\prod d\nu_b(y_i)/j!\) the displayed factor
cancels the selected \(1/y_i\); completing its Lebesgue integral to
\(\mathbb R\) costs at most e. In the mixed case pay its Fourier multiplier
by 4 as well. The L1 norm in this variable is at most
\(2^{j-1}\|F\|_1\ll 2^{j-1}\delta^2\).
Summing all orders now costs at most a constant times
\[
 \delta^2\int |\widehat f(t)|
     \exp\left(2\int \min(2,2\pi|t|y)^2d\nu_b(y)\right)\,dt
        \ll_f\delta^2 ,
\]
since the inner integral is \(O(1+\log(2+|t|))\). This proves the mixed
part of (1), uniformly in b before summing the tilts.

## 4. Unweighted collar: clipping two bounds at a common order

We have
\[
 |\widehat F(t)|\ll\delta^2\exp(-c\sqrt{\delta|t|}) .                  \tag{7}
\]
Indeed \(e^{-1/x}\) on \(x>0\), extended by zero, has derivatives bounded
by \(C^{m+1}(m!)^2\) by Cauchy on radius \(x/2\) and maximizing
\(x^{-m}e^{-c/x}\). Products and bounded-away-from-zero reciprocals
preserve this bound (Leibniz, respectively differentiating \(g/g=1\)
and induction with enlarged C). Apply on the fixed support to
\(\psi(u)/(.5+\delta u)\); near 0 the absolute value in the definition
of \(\psi\) is inactive. Optimize m integrations by parts.

Let \(V_k\) be the absolute integral of \(\Delta_{\mathbf y}h_\delta(0)\)
against the tilted factorial measures, summed over all m micro coordinates
\(y<\delta\), with exactly k macro coordinates \(y\ge\delta\);
\(\sum y\le1\). Thus use \(1/(k!m!)\).
For \(D'=D+C_0\) and \(A_j=(2D')^j/j!\) (\(A_{-1}=0\)) we claim
\[
 V_k\ll\delta^2(A_k+A_{k-1}),\qquad
 V_k\ll\delta^{3/2}\left(\frac{(D')^k}{k!}(A_k+A_{k-1})\right)^{1/2}.    \tag{8}
\]
Here and below \(C_0\) is a sufficiently large absolute constant. Uniformly
in b,
\[
 \int_{y\ge\delta}d\nu_b\le D',\qquad
 \int_{y\ge\delta}|1-e^{2\pi i t y}|^2d\nu_b\le 2D'.
\]
The tilt beyond 1 contributes \(O(1)\); the unweighted cosine integral
over any positive log interval is bounded below by \(-O(1)\), by positivity
near zero and integration by parts elsewhere.

For the first bound release i by (6). The remaining l macros, \(l=k\)
or \(k-1\), cost \(2^l\) by triangle, the translations not changing L1.
For r surviving micro shifts \(z_i\), the support after differencing F
has length \(\le(4+r)\delta\), and its sup norm by (7) is
\[
 \ll\delta\int e^{-c\sqrt{|u|}}\prod_{i\le r}
               \min(2,2\pi|u|z_i/\delta)\,du.
\]
The single micro integral of the minimum is \(O(1+\log(2+|u|))\), even
when \(b<\delta\). Exponentiating it and allowing the prefactor \(4+r\)
is integrable against the subexponential Fourier weight. Choosing i
removes exactly one factorial factor from its own class. This proves
the first inequality.

For the second, use \(w_i=\min(1,(y_i/\delta)^{1/4})\),
\(W_m=(1+m\delta)\prod_i w_i\). The integral of \(W_m\) summed over m
is \(O((D')^k/k!)\). Since \(\sum y_i/w_i\le1+m\delta\), Cauchy in (6)
yields
\[
 \frac{|\Delta_{\mathbf y}h_\delta(0)|^2}{W_m}
 \le\sum_i\frac{y_i|\Delta_{\mathbf y\setminus i} F(y_i)|^2}
                 {\prod_{j\ne i}w_j}.
\]
Release i as before, now using Plancherel in its real variable.
Each remaining macro costs \(2D'\), not \(4D'\), and the micro integral
\(\int_{y<\delta}|1-e^{2\pi i t y}|^2\,d\nu_b(y)/w(y)
\ll(1+\delta|t|)^{1/4}\), by splitting at \(1/|t|\).
Exponentiate the micro integral; (7) squared and integrated pays this
with total \(O(\delta^3)\). The reciprocal-weight second moment is thus
\(\ll\delta^3(A_k+A_{k-1})\). Cauchy against the moment of \(W_m\)
gives (8).

Use the first bound through \(K=\lfloor D/\log2\rfloor\) and the second
above K. Both sums are geometrically bounded by their facing end terms
since \(\sqrt2<1/\log2<2\); the factor \(1+k/(2D')\) or its square root
does not affect the conclusion. The end terms are comparable because
\(2^K\asymp1/\delta\), and Stirling gives the first bound of (1).
The factorial clipping, not the mere \(L^2\) rate, produces the exponent
\(\delta_F\) and the square-root log denominator.

## 5. Source ledger (transfer, not a second audit of characteristic two)

* [Du, fixed revision e1ea58c8](https://github.com/429349613/fq-char2-superpoly-chowla/tree/e1ea58c8ea399930b83ffe621da50eb170a8d50d):
  relative to 1001a2b647b5ed77fc84e1a47939901d02ed6ded, fourteen added
  paper, QA, note or script files, **no new Lean file**.
  [Claim ledger](https://github.com/429349613/fq-char2-superpoly-chowla/blob/e1ea58c8ea399930b83ffe621da50eb170a8d50d/paper/even-char-twin-primes/qa/claim_ledger.md#L16-L26)
  and [main L126–156](https://github.com/429349613/fq-char2-superpoly-chowla/blob/e1ea58c8ea399930b83ffe621da50eb170a8d50d/paper/even-char-twin-primes/main.tex#L126-L156):
  arbitrary fixed q has a compact signed two-axis residual; the final closure
  there uses characteristic two. That closure is not an integer input.
* The affine reflection alone was already used in the campaign.
  The portable operations here are the
  [exact odd collar, L648–704](https://github.com/429349613/fq-char2-superpoly-chowla/blob/e1ea58c8ea399930b83ffe621da50eb170a8d50d/paper/even-char-twin-primes/main.tex#L648-L704),
  [linear release, Lemma 4.2](https://github.com/429349613/fq-char2-superpoly-chowla/blob/e1ea58c8ea399930b83ffe621da50eb170a8d50d/paper/even-char-twin-primes/main.tex#L1091-L1112)
  and [stratified second moments](https://github.com/429349613/fq-char2-superpoly-chowla/blob/e1ea58c8ea399930b83ffe621da50eb170a8d50d/paper/even-char-twin-primes/main.tex#L1188-L1310).
  The finite-field all-q loss there is of order
  \(\delta^{3/2-\sqrt2}\log(1/\delta)+e^{-.03/\delta}\). Different axes,
  different statistic: (1) is **not** a claim to improve that theorem.
  The integer terminal prime sieve, tilt, weighted micro Cauchy,
  factorial clipping and \(R_f^2\) charge above are the actual bridge.
* [S101](https://github.com/429349613/fq-char2-superpoly-chowla/blob/e1ea58c8ea399930b83ffe621da50eb170a8d50d/docs/strong-goldbach-20261214/S101_char2_strong_goldbach.md#L51-L67)
  concerns degrees n and n−1 with a depth-one Hayes condition (see also
  L129–162 and L200–234, even-degree Berlekamp–Stickelberger and closure).
  [S103](https://github.com/429349613/fq-char2-superpoly-chowla/blob/e1ea58c8ea399930b83ffe621da50eb170a8d50d/docs/strong-goldbach-20261214/S103_strong_goldbach_smooth_collar.md#L13-L22)
  retains a compact Goldbach residual at arbitrary fixed q. Neither yields
  the missing integer signed upper estimate in (4).

Reproduction: du-collar97.py checks finite identities, sign, prime powers,
the weighted Cauchy inequality and endpoint arithmetic, not asymptotic estimates.
