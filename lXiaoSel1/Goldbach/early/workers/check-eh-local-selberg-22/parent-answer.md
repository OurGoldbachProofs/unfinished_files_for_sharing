## Verdict

The local argument is repairable. The substantive gap is the passage from the optimized diagonal variables
\[
u_k=\frac{\mu(k)h(k)}{J(R)}
\]
to the actual weights \(w_d\). The implication “\(|u_k|\le 1\), hence \(|w_d|\le 1\)” is not valid. However, the required bound is true and follows directly from the exact inversion formula
\[
w_d=\mu(d)\prod_{s\mid d}(1+h(s))\frac{J_d(R/d)}{J(R)}.
\]
This also gives the claimed \(\tau_3(k)\) remainder coefficient without any larger divisor-power loss.

Two minor points are also corrected below:

* the cutoff calculation gives \(r^6/Q>N^{6\alpha-\theta}(\log N)^B\), not naturally a negative power of \(\log N\);
* the omitted-prime discussion only concerns omitted primes \(s\le R_r\); primes \(s>R_r\) were never sieve candidates.

Here is the corrected local proof.

---

# 1. Finite square-root Selberg bound

Let \(\mathcal P\) be a finite set of primes. In the present application all relevant local densities are strictly positive, so assume
\[
0<g(s)<1\qquad(s\in\mathcal P),
\]
and put
\[
h(s)=\frac{g(s)}{1-g(s)},\qquad
h(d)=\prod_{s\mid d}h(s)
\]
for squarefree \(d\) supported on \(\mathcal P\). Define
\[
J(R)=
\sum_{\substack{d\le R\\d\ {\rm squarefree}\\p\mid d\Rightarrow p\in\mathcal P}}
h(d).
\]

Let \(w_d\) be supported on squarefree \(d\le R\) supported on \(\mathcal P\), with \(w_1=1\). For an unsifted integer \(n\),
\[
\sum_{\substack{d\mid n\\d\le R}}w_d=w_1=1,
\]
so the sifted mass is at most
\[
\sum_n\left(\sum_{d\mid n}w_d\right)^2.
\]

The main term is
\[
\sum_{d,e\le R}w_dw_e g([d,e]).
\]
For squarefree \(d,e\),
\[
g([d,e])=\frac{g(d)g(e)}{g((d,e))}
\]
and
\[
\frac1{g(m)}
=\prod_{s\mid m}\left(1+\frac1{h(s)}\right)
=\sum_{k\mid m}\frac1{h(k)}.
\]
Writing
\[
v_d=w_dg(d),\qquad
u_k=\sum_{\substack{d\le R\\k\mid d}}v_d,
\]
therefore gives
\[
\sum_{d,e\le R}w_dw_eg([d,e])
=
\sum_{k\le R}\frac{u_k^2}{h(k)}.
\]
Moreover,
\[
\sum_{k\le R}\mu(k)u_k
=
\sum_{d\le R}w_dg(d)\sum_{k\mid d}\mu(k)
=w_1=1.
\]
Hence Cauchy–Schwarz yields
\[
1\le
\left(\sum_{k\le R}\frac{u_k^2}{h(k)}\right)J(R).
\]
Equality is obtained for
\[
u_k=\frac{\mu(k)h(k)}{J(R)}.
\]

## Actual optimized weights

The inversion of
\[
u_k=\sum_{\substack{d\le R\\k\mid d}}w_dg(d)
\]
is
\[
w_dg(d)
=
\sum_{\substack{k\le R\\d\mid k}}
\mu(k/d)u_k.
\]
Substituting the optimized \(u_k\), write \(k=dm\). Squarefreeness forces \((d,m)=1\), and
\[
\mu(m)\mu(dm)=\mu(d).
\]
Thus
\[
w_dg(d)
=
\frac{\mu(d)h(d)}{J(R)}
\sum_{\substack{m\le R/d\\(m,d)=1}}h(m).
\]
If
\[
J_d(x)=
\sum_{\substack{m\le x\\m\ {\rm squarefree}\\p\mid m\Rightarrow p\in\mathcal P\\
(m,d)=1}}h(m),
\]
then, since \(h(d)/g(d)=\prod_{s\mid d}(1+h(s))\),
\[
\boxed{
w_d=
\mu(d)\prod_{s\mid d}(1+h(s))
\frac{J_d(R/d)}{J(R)}.}
\tag{1.1}
\]

This is the required actual-weight identity. In particular \(w_1=1\).

To bound it, expand
\[
\prod_{s\mid d}(1+h(s))
=\sum_{a\mid d}h(a).
\]
Then
\[
\prod_{s\mid d}(1+h(s))J_d(R/d)
=
\sum_{a\mid d}
\sum_{\substack{m\le R/d\\(m,d)=1}}h(a)h(m).
\]
Because \((a,m)=1\), the summand is \(h(am)\). The map
\[
(a,m)\longmapsto am
\]
is injective: necessarily \(a=(am,d)\), since \(a\mid d\) and \((m,d)=1\). Also
\[
am\le aR/d\le R.
\]
Thus these summands form a subcollection of the nonnegative terms defining \(J(R)\). Consequently
\[
\prod_{s\mid d}(1+h(s))J_d(R/d)\le J(R),
\]
and hence
\[
\boxed{|w_d|\le 1.}
\tag{1.2}
\]

This is the missing step; it does not follow merely from a bound on \(u_k\).

## Remainder coefficients

The remainder is
\[
\sum_{d,e\le R}w_dw_e e_{[d,e]}
=
\sum_{k\le R^2}\lambda_k e_k,
\]
where
\[
\lambda_k=
\sum_{\substack{d,e\le R\\[d,e]=k}}w_dw_e.
\]
For each prime dividing squarefree \(k\), there are exactly three possible memberships:

* it divides \(d\) only;
* it divides \(e\) only;
* it divides both.

Thus there are at most \(3^{\omega(k)}\) pairs. By (1.2),
\[
|\lambda_k|
\le 3^{\omega(k)}
=\tau_3(k)
\]
for squarefree \(k\). Therefore
\[
\boxed{
\text{sifted mass}\le
\frac{X}{J(R)}
+
\sum_{\substack{k\le R^2\\k\ {\rm squarefree}\\p\mid k\Rightarrow p\in\mathcal P}}
\tau_3(k)|e_k|.}
\tag{1.3}
\]

No source premise about the optimized coefficients is needed here.

---

# 2. The row sieve and the lost band

Put
\[
\ell=\log N,\qquad
Q=\frac{N^\theta}{\ell^B},
\qquad
R_r=\left\lfloor\sqrt{\frac Qr}\right\rfloor.
\]
The given parameters satisfy
\[
3\beta=\frac67<\theta,\qquad 6\alpha>\theta.
\]

Let
\[
y_r=\sqrt{\frac Qr}.
\]
Uniformly for \(r\le N^\beta\),
\[
\frac{y_r}{r}
\ge
N^{(\theta-3\beta)/2}\ell^{-B/2}\longrightarrow\infty.
\]
Thus, for all sufficiently large \(N\),
\[
y_r\ge r+1,
\]
and hence
\[
r\le R_r.
\tag{2.1}
\]

Define
\[
\mathcal A_r=\{p\le N:p\ \text{prime},\ p\equiv N\pmod r\},
\qquad
q(p)=\frac{N-p}{r}.
\]
Since \(N>2\) is even, \(p=N\) is not prime, so \(q(p)\) is a positive integer.

Because \(r\) is an odd prime, parity is as follows:

* if \(p\) is odd, then \(N-p\) is odd, so \(q(p)\) is odd;
* if \(p=2\), then \(N-2\) is even, so \(q(p)\) is even. If \(q(p)\) is prime, it must therefore equal \(2\).

For a lost representation, the preceding lost-band condition gives
\[
q\ge r^{5/2}.
\]
Moreover,
\[
\frac{r^6}{Q}
>
N^{6\alpha-\theta}\ell^B\longrightarrow\infty.
\]
Thus \(r^6>Q\), which is equivalent to
\[
r^{5/2}>\sqrt{\frac Qr}.
\]
Therefore
\[
q>R_r.
\tag{2.2}
\]

Set
\[
\mathcal P_r
=
\{s\le R_r:s\ \text{odd prime},\ s\nmid N\}.
\]
By (2.1), \(r\in\mathcal P_r\). A prime \(q>R_r\) has no prime divisor in \(\mathcal P_r\), so every lost representation survives this sieve.

The omitted-prime edge cases cause no loss:

* If \(p=2\), then \(q\) is even; if prime, \(q=2\le R_r\), contrary to (2.2).
* If \(p=s\) for an omitted odd prime \(s\mid N\) with \(s\le R_r\), then \((s,r)=1\) and
  \[
  s\mid N-s=rq,
  \]
  so \(s\mid q\). If \(q\) were prime, then \(q=s\le R_r\), again impossible.
* If \(s\mid N\) but \(s>R_r\), it was never a candidate sieve prime and is irrelevant.
* If \(p=s\) for a sieve prime \(s\in\mathcal P_r\), \(s\ne r\), then
  \[
  N-s\equiv N\not\equiv0\pmod s,
  \]
  so \(s\nmid q\). Thus such an allowed prime is simply not in the corresponding intersection. If \(p=r\), it cannot lie in \(\mathcal A_r\), since \(r\nmid N\).

Any non-lost or composite-\(q\) survivors are harmless surplus in the upper-bound set.

---

# 3. Exact local intersection counts

Let \(k\) be squarefree and supported on \(\mathcal P_r\). For \(s\mid k\):

* if \(s\ne r\), then
  \[
  s\mid q(p)
  \iff rs\mid N-p;
  \]
* if \(s=r\), then
  \[
  r\mid q(p)
  \iff r^2\mid N-p.
  \]

Since \(k\) is squarefree, the simultaneous conditions are exactly
\[
p\equiv N\pmod{rk}.
\tag{3.1}
\]
This includes \(r\mid k\), because then \(rk\) contains \(r^2\).

Every prime factor of \(k\) is coprime to \(N\), and \(r\nmid N\), so
\[
(N,rk)=1.
\]
Therefore
\[
\#\{p\in\mathcal A_r:s\mid q(p)\text{ for every }s\mid k\}
=
\pi(N;rk,N)
=
\frac{\operatorname{Li}(N)}{\varphi(rk)}+e_{r,k},
\tag{3.2}
\]
where
\[
e_{r,k}
=
\pi(N;rk,N)-\frac{\operatorname{Li}(N)}{\varphi(rk)}.
\tag{3.3}
\]
This includes \(k=1\):
\[
e_{r,1}
=
\pi(N;r,N)-\frac{\operatorname{Li}(N)}{\varphi(r)}.
\]

With
\[
X_r=\frac{\operatorname{Li}(N)}{r-1},
\]
the local density is
\[
g_r(k)=\frac{\varphi(r)}{\varphi(rk)}.
\]
Thus
\[
g_r(s)=
\begin{cases}
\dfrac1{s-1},&s\ne r,\\[1ex]
\dfrac1r,&s=r,
\end{cases}
\]
and consequently
\[
h_r(s)=
\begin{cases}
\dfrac1{s-2},&s\ne r,\\[1ex]
\dfrac1{r-1},&s=r.
\end{cases}
\tag{3.4}
\]

Applying (1.3), the number \(T_r\) of lost representations in row \(r\) satisfies
\[
\boxed{
T_r\le
\frac{X_r}{J_r(R_r)}
+
\sum_{\substack{k\le R_r^2\\k\ {\rm squarefree}\\p\mid k\Rightarrow p\in\mathcal P_r}}
\tau_3(k)|e_{r,k}|.}
\tag{3.5}
\]
The errors remain actual errors; no rowwise PNT-in-AP estimate is used.

---

# 4. The fixed odd-prime \(J\)-sum

Define
\[
h_0(2)=0,\qquad h_0(s)=\frac1{s-2}\quad(s>2)
\]
and extend multiplicatively on squarefree integers. Put
\[
J_0(R)=\sum_{d\le R}h_0(d).
\]

Its Dirichlet series is
\[
\sum_{d\ge1}\frac{h_0(d)}{d^\sigma}
=
\prod_{p>2}\left(1+\frac1{(p-2)p^\sigma}\right)
=
\zeta(1+\sigma)G(\sigma),
\]
where
\[
G(\sigma)
=
(1-2^{-1-\sigma})
\prod_{p>2}
\left(
1+\frac{2}{p(p-2)}p^{-\sigma}
-\frac1{p(p-2)}p^{-2\sigma}
\right).
\tag{4.1}
\]
For \(p>2\), the absolute sum of the two nonconstant local coefficients is
\[
\frac{3}{p(p-2)},
\]
whose sum and logarithmically weighted sum converge. Hence, writing
\[
G(\sigma)=\sum_{d\ge1}\frac{\gamma(d)}{d^\sigma},
\]
one has
\[
\sum_d|\gamma(d)|<\infty,
\qquad
\sum_d|\gamma(d)|\log d<\infty.
\]
Coefficient comparison gives
\[
h_0(n)=\sum_{d\mid n}\frac{\gamma(d)}{n/d}.
\]
Therefore
\[
\begin{aligned}
J_0(R)
&=\sum_{d\le R}\gamma(d)\sum_{m\le R/d}\frac1m\\
&=\sum_{d\le R}\gamma(d)
 \left(\log\frac Rd+\gamma_E+O(d/R)\right)\\
&=G(0)\log R+O(1).
\end{aligned}
\]
At \(\sigma=0\),
\[
G(0)
=
\frac12\prod_{p>2}\left(1+\frac1{p(p-2)}\right).
\]
Since
\[
1+\frac1{p(p-2)}
=
\left(1-\frac1{(p-1)^2}\right)^{-1},
\]
we obtain
\[
G(0)=\frac1{2C_2},
\qquad
C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right).
\]
Thus
\[
\boxed{
J_0(R)=\frac{\log R}{2C_2}+O(1).}
\tag{4.2}
\]

## One-prime modifications

At any stage, for a fixed prime \(s\), write
\[
J=A+h(s)B,
\]
where \(A\) is the contribution from squarefree \(d\le R\) not divisible by \(s\), and \(B\) is the contribution from \(e\le R/s\) not divisible by \(s\). Since all weights are nonnegative,
\[
0\le B\le A.
\]
If \(0\le h'(s)\le h(s)\), then
\[
\frac{A+h'(s)B}{A+h(s)B}
=
\frac{1+h'(s)t}{1+h(s)t},
\qquad t=B/A\in[0,1].
\]
This ratio is decreasing in \(t\), so
\[
\frac{A+h'(s)B}{A+h(s)B}
\ge
\frac{1+h'(s)}{1+h(s)}.
\tag{4.3}
\]

For an odd prime \(s\mid N\), deleting \(s\) replaces
\[
h_0(s)=\frac1{s-2}
\quad\text{by}\quad 0.
\]
Therefore
\[
\frac1{J_{\rm new}}
\le
\frac{1+h_0(s)}{J_{\rm old}}
=
\frac{s-1}{s-2}\frac1{J_{\rm old}}.
\tag{4.4}
\]

The exceptional sieve prime \(r\) remains present, but its weight changes from
\[
h_0(r)=\frac1{r-2}
\quad\text{to}\quad
h_r(r)=\frac1{r-1}.
\]
Thus
\[
\frac1{J_{\rm new}}
\le
\frac{1+h_0(r)}{1+h_r(r)}
\frac1{J_{\rm old}}
=
\frac{(r-1)^2}{r(r-2)}
\frac1{J_{\rm old}}.
\tag{4.5}
\]

Applying (4.4) one prime divisor of \(N\) at a time, and then (4.5), gives
\[
\boxed{
\frac1{J_r(R)}
\le
\frac{C_N}{C_2}
\frac{(r-1)^2}{r(r-2)}
\frac1{J_0(R)},}
\tag{4.6}
\]
where
\[
C_N
=
C_2\prod_{\substack{s\mid N\\s>2}}
\frac{s-1}{s-2}.
\tag{4.7}
\]
Only primes \(s\le R\) can affect the finite sum, but enlarging to all odd prime divisors of \(N\) is harmless. Every one-prime comparison remains valid regardless of how many earlier primes have been deleted, so (4.6) is uniform even when \(N\) has many small prime factors. The factor \(C_N\) is retained exactly.

Combining (4.2) and (4.6),
\[
\boxed{
\frac1{J_r(R)}
\le
\frac{2C_N}{\log R}
\frac{(r-1)^2}{r(r-2)}
\left(1+O\!\left(\frac1{\log R}\right)\right).}
\tag{4.8}
\]
The \(O(1)\) in (4.2), and hence the \(O(1/\log R)\) here, is absolute.

---

# 5. The local main term, including floor and cutoff

Let
\[
t_r=\frac{\log r}{\log N},
\qquad
D_r=(\theta-t_r)\log N.
\]
Then
\[
\sqrt{\frac Qr}
=
N^{(\theta-t_r)/2}\ell^{-B/2}.
\]
For sufficiently large \(N\), the argument is at least \(2\), so
\[
R_r\ge \frac12\sqrt{\frac Qr}.
\]
Consequently
\[
\log R_r
\ge
\frac12D_r-\frac B2\log\ell-\log2
=
\frac12D_r(1-\eta_r),
\]
where
\[
0\le\eta_r
\le
\frac{B\log\ell+2\log2}{(\theta-\beta)\ell}
\longrightarrow0
\]
uniformly in \(r\le N^\beta\). Therefore
\[
\frac1{\log R_r}
\le
\frac{2}{D_r(1-\eta_r)}.
\tag{5.1}
\]

Using (4.8),
\[
\begin{aligned}
\frac{X_r}{J_r(R_r)}
&\le
\frac{\operatorname{Li}(N)}{r-1}
\frac{2C_N}{\log R_r}
\frac{(r-1)^2}{r(r-2)}
\left(1+O\!\left(\frac1{\log R_r}\right)\right)\\
&=
2C_N\operatorname{Li}(N)
\frac{r-1}{r(r-2)\log R_r}
\left(1+O\!\left(\frac1{\ell}\right)\right).
\end{aligned}
\]
Since
\[
\operatorname{Li}(N)
=
\frac{N}{\ell}\left(1+O\!\left(\frac1\ell\right)\right)
\]
and (5.1) holds uniformly,
\[
\frac{X_r}{J_r(R_r)}
\le
\frac{4C_NN}{\ell^2}
\frac{r-1}
{r(r-2)(\theta-t_r)}
\bigl(1+o(1)\bigr),
\]
uniformly for \(N^\alpha<r\le N^\beta\). Hence, for every fixed \(\varepsilon>0\), all sufficiently large even \(N\) satisfy
\[
\boxed{
\frac{X_r}{J_r(R_r)}
\le
(4+\varepsilon)
H_N
\frac{r-1}
{r(r-2)\left(\theta-\frac{\log r}{\log N}\right)},}
\tag{5.2}
\]
where
\[
H_N=C_N\frac{N}{(\log N)^2}.
\]
The leading constant \(4\) is preserved: the factor \(2\) comes from \(J_0\), and the other factor \(2\) comes from \(\log R_r\sim \frac12(\theta-t_r)\log N\). The fixed \((\log N)^{-B}\) cutoff and the floor contribute only the displayed \(o(1)\), uniformly in the band.

---

## Precise scope and independent self-audit

Verified here:

* the actual optimized Selberg weights satisfy \(|w_d|\le1\);
* the remainder coefficients satisfy \(|\lambda_k|\le3^{\omega(k)}=\tau_3(k)\) for squarefree \(k\);
* \(r\le R_r\) uniformly;
* every lost-band prime \(q\) has \(q>R_r\);
* the \(p=2\), omitted-\(s\mid N\), allowed-\(p=s\), \(k=1\), and \(r\mid k\) cases are covered;
* the exact density is \(g_r(k)=\varphi(r)/\varphi(rk)\);
* the exceptional \(r\)-weight is exactly \(1/(r-1)\);
* the fixed \(J_0\)-constant and the factors \(C_N/C_2\) and \((r-1)^2/[r(r-2)]\) are correct;
* the local main-term constant \(4\) survives floors and the fixed log cutoff.

Not checked or claimed here:

* no estimate is made for
  \[
  \sum_{k\le R_r^2}\tau_3(k)|e_{r,k}|;
  \]
* no rowwise Elliott–Halberstam input is invoked;
* no summation over \(r\) is performed;
* no payment is made for prime \(q\le R_r\);
* the later numerical consumer is outside this audit.

The finite Selberg theorem was proved directly rather than accepted as an unverified source premise, and no new \(G(a)\) assumption is introduced.
