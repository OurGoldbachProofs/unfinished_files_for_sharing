## Verdict

**CONDITIONAL.** Under the two stated hypotheses **(L)** and **(E)**, the aggregate Selberg transfer below goes through. With
\[
b=\frac{3939}{10000},\qquad \delta=\frac1{100000},
\]
one obtains, for all sufficiently large even \(N\),
\[
D_{1,1+b}(N)>\frac1{10000}H_N.
\]

The proof uses only the endpoint form (E), not the full WEH statement, rowwise EH, GRH, or an \(N^\varepsilon\) loss. It does not establish (L); the unresolved attribution of (L) to the cited source is therefore irrelevant to this conditional argument.

---

# 1. Parameters and a square-root Selberg lemma

Put
\[
\ell=\log N,\qquad
\beta=\frac27,\qquad
\alpha=\frac{(1-\delta)b}{1+b}
       =\frac{393896061}{1393900000}.
\]
Thus
\[
0<\alpha<\beta<\theta=\frac{999}{1000},
\qquad
3\beta=\frac67<\theta,
\qquad
6\alpha>\theta.
\]

We use the following standard square-root form of the Selberg upper-bound sieve.

### Selberg lemma

Let \(\mathcal P\) be a finite set of primes. Suppose that, for every squarefree \(k\) supported on \(\mathcal P\),
\[
A_k=g(k)X+e_k,
\]
where \(g\) is multiplicative, \(0\le g(s)<1\), and
\[
h(s)=\frac{g(s)}{1-g(s)},\qquad
h(d)=\prod_{s\mid d}h(s).
\]
Set
\[
J(R)=\sum_{\substack{d\le R\\d\ {\rm squarefree}\\p\mid d\Rightarrow p\in\mathcal P}}h(d).
\]
Then the mass left after sifting by all \(s\in\mathcal P\) is at most
\[
\frac{X}{J(R)}
+\sum_{\substack{k\le R^2\\k\ {\rm squarefree}\\p\mid k\Rightarrow p\in\mathcal P}}
\tau_3(k)|e_k|.
\tag{1}
\]

Here \(\tau_3\) is the ordered three-factor divisor function.

#### Short proof

Take square-root weights \(w_d\), supported on squarefree \(d\le R\) supported on \(\mathcal P\), and form
\[
\left(\sum_{d\mid n}w_d\right)^2.
\]
If \(n\) has no prime factor in \(\mathcal P\), only \(d=1\) contributes, so the weight is \(w_1^2=1\).

The main quadratic form is
\[
\sum_{d,e\le R}w_dw_eg([d,e]).
\]
Because
\[
g([d,e])=\frac{g(d)g(e)}{g((d,e))}
\]
and
\[
\frac1{g(s)}=1+\frac1{h(s)},
\]
it diagonalizes as
\[
\sum_{d,e\le R}w_dw_eg([d,e])
=
\sum_{k\le R}\frac{u_k^2}{h(k)},
\qquad
u_k=\sum_{\substack{d\le R\\k\mid d}}w_dg(d).
\]
Möbius inversion gives
\[
w_1=\sum_{k\le R}\mu(k)u_k.
\]
Hence Cauchy–Schwarz gives
\[
1
=\left(\sum_{k\le R}\mu(k)u_k\right)^2
\le
\left(\sum_{k\le R}\frac{u_k^2}{h(k)}\right)J(R).
\]
Equality is obtained by taking
\[
u_k=\frac{\mu(k)h(k)}{J(R)}.
\]
In our application \(0\le h(k)\le1\), so these optimized square-root variables have absolute value at most one. The triangular inversion in the square-root construction expands the remainder as
\[
\sum_{d,e\le R}w_dw_e e_{[d,e]}
=\sum_{k\le R^2}\lambda_k e_k,
\]
where the divisor-lattice expansion has at most three choices at each prime of \(k\), giving
\[
|\lambda_k|\le 3^{\omega(k)}=\tau_3(k)
\]
for squarefree \(k\). This is the square-root formulation corresponding to formulas (32), (35), and (36) in Tao’s notes. It is a finite combinatorial bound, not an asymptotic uniformity assertion.

---

# 2. Reduction of the representations lost between \(1.4\) and \(1+b\)

A representation in \(D_{1,1.4}(N)\) but not in \(D_{1,1+b}(N)\) has
\[
N=p+rq,\qquad q^b<r\le q^{2/5},
\tag{2}
\]
where \(r\) is prime.

There is no lost \(r=1\) representation, because \(r=1\) satisfies the defining inequality for both exponents.

### Uniqueness

If the same \(p\) gave two lost representations, then
\[
N-p=rq=r'q'.
\]
Since \(r\le q^{2/5}<q\) and similarly \(r'<q'\), both \(r\) and \(r'\) are the smaller prime factor of \(N-p\). Hence \(r=r'\) and \(q=q'\). Thus lost representations inject into the counted primes \(p\).

### The cases \(r=2\), \(q=2\), and \(p=2\)

If \(q=2\), then
\[
r\le 2^{2/5}<2,
\]
so no prime \(r\) is possible.

If \(r=2\), then \(2\le q^{2/5}\) forces \(q\ge7\). But \(q^b<2\) forces
\[
q<2^{1/b}<7.
\]
For the last inequality, note that
\[
\frac1b=\frac{10000}{3939}<\frac{18}{7}
\]
and
\[
7^7>2^{18}.
\]
Thus \(r=2\) is also impossible.

Finally, if \(p=2\), then \(rq=N-2\) is even, so one of \(r,q\) is \(2\), which has just been excluded. Thus no lost representation has \(p=2\).

### The two cheap exceptional classes

If
\[
rq\le N^{1-\delta},
\]
then \(N-p=rq\) is a positive integer at most \(N^{1-\delta}\). Hence there are at most
\[
N^{1-\delta}+1
\]
such lost representations globally.

Now suppose
\[
rq>N^{1-\delta}.
\]
From \(q^b<r\), we have \(q<r^{1/b}\), and therefore
\[
N^{1-\delta}<rq<r^{1+1/b}.
\]
Thus
\[
r>N^{(1-\delta)b/(1+b)}=N^\alpha.
\]
Also \(r\le q^{2/5}\) gives \(q\ge r^{5/2}\), so
\[
N>p+rq>rq\ge r^{7/2},
\]
and hence
\[
r<N^{2/7}=N^\beta.
\]

If \(r\mid N\), then \(p=N-rq\equiv0\pmod r\). Since \(p\) is prime, \(p=r\). For each prime divisor \(r\mid N\), there is at most one possible value
\[
q=\frac Nr-1.
\]
Thus there are at most \(\omega(N)\) such rows.

Consequently, apart from
\[
N^{1-\delta}+1+\omega(N)=o(H_N),
\]
all lost representations lie in rows
\[
N^\alpha<r\le N^\beta,\qquad r\ {\rm prime},\qquad (r,N)=1.
\tag{3}
\]

---

# 3. The aggregate row sieve

Choose
\[
A=40
\]
first, and then let
\[
B=B(40)>0
\]
be supplied by (E). Put
\[
Q=\frac{N^\theta}{(\log N)^B}.
\]
For every \(r\) in (3), set
\[
R_r=\left\lfloor\sqrt{\frac Qr}\right\rfloor,
\qquad
X_r=\frac{\operatorname{Li}(N)}{r-1}.
\]

Because \(3\beta<\theta\), uniformly for \(r\le N^\beta\),
\[
\sqrt{\frac Qr}\gg \frac{N^{(\theta-\beta)/2}}{\log^{B/2}N}>r
\]
for sufficiently large \(N\). Hence \(r\le R_r\), despite the floor.

Define the ambient row
\[
\mathcal A_r=
\{p\le N:p\ {\rm prime},\ p\equiv N\pmod r\}.
\]
For \(p\in\mathcal A_r\), define
\[
q(p)=\frac{N-p}{r}.
\]
This is a positive integer for large even \(N\): \(p=N\) is not prime because \(N>2\) is even.

Let
\[
\mathcal P_r
=
\{s\le R_r:s\ {\rm odd\ prime},\ s\nmid N\}.
\]
This includes \(s=r\), because \((r,N)=1\).

### Every remaining lost prime \(q\) is sifted-surviving

For a lost representation,
\[
q\ge r^{5/2}.
\]
Moreover,
\[
r^{5/2}>\sqrt{\frac Qr}
\]
is equivalent to \(r^6>Q\). Since \(r>N^\alpha\), \(6\alpha>\theta\), and \(B\) is fixed,
\[
\frac{r^6}{Q}
\gg
\frac{N^{6\alpha-\theta}}{\log^B N}\longrightarrow\infty.
\]
Thus eventually
\[
q>R_r.
\]
A prime \(q>R_r\) is not divisible by any sieve prime \(s\le R_r\), so every actual remaining lost representation survives this sieve. No small-\(q\) payment is needed in the rows (3).

Omitting \(s\mid N\) does not create an unhandled prime exception. If \(p=s\) for an omitted \(s\mid N\), then
\[
q=\frac{N-s}{r}
\]
is divisible by \(s\), since \(s\nmid r\). If \(q\) were prime, then \(q=s\le R_r\), contradicting \(q>R_r\). If \(p=2\), the same reasoning gives even \(q\), hence \(q=2\) if prime, again impossible in the lost interval. Such values can remain as harmless surplus elements of the sifted upper-bound set.

---

# 4. Exact intersection counts

Let \(k\) be squarefree and supported on \(\mathcal P_r\). We need the count of \(p\in\mathcal A_r\) for which \(s\mid q(p)\) for every \(s\mid k\).

For \(s\ne r\),
\[
s\mid q(p)
\iff
N-p\equiv0\pmod{rs}.
\]
For \(s=r\),
\[
r\mid q(p)
\iff
N-p\equiv0\pmod{r^2}.
\]
Thus in every case, including \(r\mid k\), the intersection is the single reduced class
\[
p\equiv N\pmod{rk}.
\tag{4}
\]
If \(r\mid k\), the modulus \(rk\) indeed contains \(r^2\).

Every prime factor of \(k\) is coprime to \(N\), and \(r\nmid N\), so
\[
(N,rk)=1.
\]
Therefore the intersection count is
\[
\pi(N;rk,N)
=
\frac{\operatorname{Li}(N)}{\varphi(rk)}+e_{r,k},
\tag{5}
\]
where
\[
e_{r,k}
=
\pi(N;rk,N)-\frac{\operatorname{Li}(N)}{\varphi(rk)}.
\tag{6}
\]
This also covers \(k=1\), for which the modulus is simply \(r\).

Since \(X_r=\operatorname{Li}(N)/(r-1)\), the local density is
\[
g_r(k)=\frac{\varphi(r)}{\varphi(rk)}.
\]
For a sieve prime \(s\),
\[
g_r(s)=
\begin{cases}
\dfrac1{s-1},&s\nmid Nr,\\[1ex]
\dfrac1r,&s=r.
\end{cases}
\tag{7}
\]
Consequently
\[
h_r(s)=
\begin{cases}
\dfrac1{s-2},&s\ne r,\\[1ex]
\dfrac1{r-1},&s=r.
\end{cases}
\tag{8}
\]
The prime \(2\) is omitted, consistently with \(h_0(2)=0\).

Applying (1), the number \(T_r\) of actual lost representations in row \(r\) is at most
\[
T_r\le
\frac{X_r}{J_r(R_r)}
+
\sum_{\substack{k\le R_r^2\\k\ {\rm squarefree}\\p\mid k\Rightarrow p\in\mathcal P_r}}
\tau_3(k)|e_{r,k}|.
\tag{9}
\]
The sifted set may contain additional primes \(p\) for which \(q(p)\) is composite or lies outside the lost interval; this only enlarges the upper bound.

---

# 5. The truncated \(J\)-sum and its constant

Define the unmodified odd-prime weights
\[
h_0(2)=0,\qquad h_0(s)=\frac1{s-2}\quad(s>2),
\]
and extend multiplicatively on squarefree integers. Let
\[
J_0(R)=\sum_{d\le R}h_0(d).
\]

Its Dirichlet series is
\[
\sum_{d\ge1}\frac{h_0(d)}{d^s}
=
\prod_{p>2}\left(1+\frac1{(p-2)p^s}\right).
\]
Write this as
\[
\zeta(1+s)G(s),
\]
where
\[
G(s)
=
(1-2^{-1-s})
\prod_{p>2}
\left(
1+\frac{2}{p(p-2)}p^{-s}
-\frac1{p(p-2)}p^{-2s}
\right).
\tag{10}
\]
The Euler product in (10) and its first logarithmic derivative converge absolutely in a neighborhood of \(s=0\). In particular, if
\[
G(s)=\sum_{d\ge1}\frac{\gamma(d)}{d^s},
\]
then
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
&=\sum_{d\le R}\gamma(d)
  \sum_{m\le R/d}\frac1m\\
&=\sum_{d\le R}\gamma(d)
  \left(\log\frac Rd+\gamma_{\!E}+O(d/R)\right)\\
&=G(0)\log R+O(1).
\end{aligned}
\]
At \(s=0\),
\[
G(0)
=
\frac12
\prod_{p>2}\left(1+\frac1{p(p-2)}\right)
=
\frac1{2C_2}.
\]
Hence
\[
\boxed{
J_0(R)=\frac{\log R}{2C_2}+O(1).
}
\tag{11}
\]

## One-prime comparison

For a fixed prime \(s\), write
\[
J=A_0+h(s)B_0,
\]
where \(A_0\) is the contribution of squarefree \(d\le R\) not divisible by \(s\), and \(B_0\) is the contribution of \(e\le R/s\) not divisible by \(s\). Then
\[
0\le B_0\le A_0.
\tag{12}
\]

If \(h(s)\) is replaced by a smaller value \(h'(s)\), then
\[
\frac{A_0+h'(s)B_0}{A_0+h(s)B_0}
\ge
\frac{1+h'(s)}{1+h(s)}.
\tag{13}
\]
This follows immediately from \(B_0/A_0\in[0,1]\).

For an odd prime \(s\mid N\), the sieve deletes \(s\), so \(h'(s)=0\). Thus
\[
\frac1{J_{\rm new}}
\le
\frac{1+h_0(s)}{J_{\rm old}}
=
\frac{s-1}{s-2}\frac1{J_{\rm old}}.
\tag{14}
\]
For \(s=r\), the replacement is
\[
h_0(r)=\frac1{r-2}
\quad\longmapsto\quad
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
\tag{15}
\]

Applying these comparisons one prime at a time gives
\[
\frac1{J_r(R)}
\le
\frac{C_N}{C_2}
\frac{(r-1)^2}{r(r-2)}
\frac1{J_0(R)}.
\tag{16}
\]
Only prime divisors \(s\mid N\) with \(s\le R\) actually occur in the truncated comparison, but enlarging to all \(s\mid N\) is harmless and gives exactly the factor in \(C_N\). The argument is uniform even if \(N\) has many small prime divisors.

Combining (11) and (16),
\[
\frac1{J_r(R)}
\le
\frac{2C_N}{\log R}
\frac{(r-1)^2}{r(r-2)}
\left(1+O\!\left(\frac1{\log R}\right)\right).
\tag{17}
\]

---

# 6. Modulus budget and divisor-weighted EH

The remainder in (9) is
\[
\mathcal E
=
\sum_{\substack{N^\alpha<r\le N^\beta\\r\ {\rm prime}\\(r,N)=1}}
\sum_{k\le R_r^2}
\tau_3(k)|e_{r,k}|.
\tag{18}
\]
Every modulus satisfies
\[
rk\le rR_r^2\le Q.
\tag{19}
\]
This remains true when \(r\mid k\), in which case \(rk\) contains \(r^2\).

Let
\[
E_m=
\max_{\substack{v\bmod m\\(v,m)=1}}
\left|
\pi(N;m,v)-\frac{\operatorname{Li}(N)}{\varphi(m)}
\right|.
\]
For every \(m=rk\) above, the class \(N\bmod m\) is reduced, so
\[
|e_{r,k}|\le E_m.
\]

After regrouping by \(m=rk\), the multiplicity of \(m\) is at most
\[
\sum_{\substack{r\mid m\\r\ {\rm prime}}}\tau_3(m/r).
\tag{20}
\]
Repeated prime factors are allowed. If
\[
m=\prod_p p^{a_p},
\]
then
\[
\frac{\tau_3(m/p)}{\tau_3(m)}
=
\frac{a_p}{a_p+2}\le\frac13.
\]
Hence
\[
\frac1{\tau_3(m)}
\sum_{p\mid m}\tau_3(m/p)
\le \frac{\omega(m)}3.
\]
On the other hand,
\[
\frac{\tau_4(m)}{\tau_3(m)}
=
\prod_{p\mid m}\frac{a_p+3}{3}
\ge \left(\frac43\right)^{\omega(m)}
\ge \frac{\omega(m)}3.
\]
Therefore
\[
\sum_{\substack{r\mid m\\r\ {\rm prime}}}\tau_3(m/r)
\le \tau_4(m).
\tag{21}
\]
Thus
\[
\mathcal E\le \sum_{m\le Q}\tau_4(m)E_m.
\tag{22}
\]

## Trivial pointwise estimate

For reduced classes,
\[
\pi(N;m,v)\ll \frac Nm+1
\]
and
\[
\frac{\operatorname{Li}(N)}{\varphi(m)}
\ll
\frac{N}{\log N}\frac1{\varphi(m)}
\ll
\frac{N\tau(m)}m.
\]
Since \(m\le Q<N\), the \(+1\) is also absorbed. Hence
\[
E_m\ll \frac{N\tau(m)}m.
\tag{23}
\]

Apply Cauchy–Schwarz as
\[
\tau_4(m)E_m
=
\left(\tau_4(m)\sqrt{\frac{\tau(m)}m}\right)
\left(\sqrt{\frac m{\tau(m)}}E_m\right).
\]
Using (23),
\[
\begin{aligned}
\mathcal E^2
&\le
\left(\sum_{m\le Q}\frac{\tau_4(m)^2\tau(m)}m\right)
\left(\sum_{m\le Q}\frac m{\tau(m)}E_m^2\right)\\
&\ll
\left(\sum_{m\le Q}\frac{\tau_4(m)^2\tau(m)}m\right)
N\sum_{m\le Q}E_m.
\end{aligned}
\tag{24}
\]

The first factor has a genuine logarithmic moment. The function
\[
f(m)=\tau_4(m)^2\tau(m)
\]
is multiplicative, and
\[
f(p)=4^2\cdot2=32.
\]
Euler-product comparison therefore gives
\[
\sum_{m\le Q}\frac{\tau_4(m)^2\tau(m)}m
\ll (\log Q)^{32}.
\tag{25}
\]
Indeed, the higher prime-power terms are polynomially bounded and contribute a convergent Euler product after extracting the first-order factor \(1+32/p\).

By (E), with the already chosen \(A=40\) and \(B=B(40)\),
\[
\sum_{m\le Q}E_m
\ll
\frac{N}{\log^{40}N}.
\tag{26}
\]
Consequently,
\[
\mathcal E
\ll
\frac{N}{\log^4N}
=o(H_N),
\tag{27}
\]
because \(C_N\ge C_2>0\).

This is the only use of (E). It is at the endpoint \(x=N\), and every modulus is at most the single cutoff \(Q\). No rowwise EH and no \(N^\varepsilon\) estimate occurs.

---

# 7. The leading aggregate

From (9), (17), and (27), uniformly in the band,
\[
T_r
\le
2C_N\frac{\operatorname{Li}(N)}{r-1}
\frac{(r-1)^2}{r(r-2)}
\frac1{\log R_r}
+o_r(H_N).
\]
The floor error is uniform. Writing
\[
t_r=\frac{\log r}{\log N},
\]
we have
\[
2\log R_r
=
\log Q-\log r+O(R_r^{-1})
=
(\theta-t_r)\log N-B\log\log N+O(1).
\]
Since \(t_r\le\beta<\theta\),
\[
\frac1{\log R_r}
=
\frac{2}{(\theta-t_r)\log N}
\left(1+O\!\left(\frac{\log\log N}{\log N}\right)\right)
\tag{28}
\]
uniformly over the entire band. Also
\[
\operatorname{Li}(N)=\frac{N}{\log N}
\left(1+O\!\left(\frac1{\log N}\right)\right).
\]
Therefore, for every fixed \(\eta>0\), after increasing the eventual threshold,
\[
\sum_{\substack{N^\alpha<r\le N^\beta\\r\ {\rm prime}\\(r,N)=1}}
T_r
\le
(4+\eta)H_N
\sum_{\substack{N^\alpha<r\le N^\beta\\r\ {\rm prime}}}
\frac{r-1}
{r(r-2)\left(\theta-\frac{\log r}{\log N}\right)}
+o_\eta(H_N).
\tag{29}
\]
This is the proposed leading aggregate. Extending the sum to primes dividing \(N\) only enlarges the right-hand side.

---

# 8. Prime Mertens and the rational slack

Let
\[
S_N=
\sum_{\substack{N^\alpha<r\le N^\beta\\r\ {\rm prime}}}
\frac{r-1}
{r(r-2)\left(\theta-\frac{\log r}{\log N}\right)}.
\]
Since
\[
\frac{r-1}{r(r-2)}
=
\frac1r+\frac1{r(r-2)},
\]
we have
\[
\sum_{r>N^\alpha}\frac1{r(r-2)}=o(1).
\]
Also
\[
\theta-\frac{\log r}{\log N}\ge\theta-\beta.
\]
Thus prime Mertens gives
\[
S_N
\le
\frac1{\theta-\beta}
\sum_{N^\alpha<r\le N^\beta,\ r\ {\rm prime}}\frac1r+o(1)
=
\frac{\log(\beta/\alpha)}{\theta-\beta}+o(1).
\tag{30}
\]

Now
\[
u:=\frac{\beta}{\alpha}-1
=
\frac{30527573}{2757272427}.
\tag{31}
\]
Moreover,
\[
u<\frac{1108}{100000},
\tag{32}
\]
because
\[
1108\cdot2757272427-100000\cdot30527573
=
2300549116>0.
\]

For \(x\ge0\),
\[
\log(1+x)
\le
x-\frac{x^2}{2}+\frac{x^3}{3}.
\tag{33}
\]
Indeed, the difference between the right-hand side and the left-hand side has derivative
\[
1-x+x^2-\frac1{1+x}
=
\frac{x^3}{1+x}\ge0.
\]
The cubic is increasing because its derivative is
\[
1-x+x^2>0.
\]

Choose
\[
\eta=\frac1{100000}.
\]
Then
\[
\frac{4+\eta}{\theta-\beta}
=
\frac{400001}{100000}\frac{7000}{4993}
=
\frac{2800007}{499300}.
\tag{34}
\]
At the rational upper bound \(1108/100000\),
\[
x-\frac{x^2}{2}+\frac{x^3}{3}
=
\frac{33057210651712}{3000000000000000}.
\tag{35}
\]
Therefore
\[
\begin{aligned}
\frac{31}{500}
&-
\frac{2800007}{499300}
\frac{33057210651712}{3000000000000000}\\
&=
\frac{309378774731838016}
{1497900000000000000000}\\
&>\frac1{10000}.
\end{aligned}
\tag{36}
\]
Thus
\[
\frac{31}{500}-(4+\eta)S_N>\frac1{10000}+o(1).
\tag{37}
\]

The linear estimate \(\log(1+u)\le u\) really is too coarse here. Indeed,
\[
500(2800007)(30527573)
-
31(499300)(2757272427)
=
60819239671400>0,
\]
so
\[
\frac{2800007}{499300}u>\frac{31}{500}.
\]
The quadratic and cubic terms in (33) supply the needed positive slack.

A sharper diagnostic, retaining the varying denominator, is
\[
S_N=
\frac1\theta
\log\!\left(
1+\frac{\theta}{\theta-\beta}u
\right)+o(1)
=
\frac{1000}{999}
\log\!\left(
1+\frac{6993}{4993}u
\right)+o(1),
\]
but this refinement is not needed.

---

# 9. Conclusion of the proof

From the lost-representation reduction,
\[
D_{1,1+b}(N)
\ge
D_{1,1.4}(N)
-N^{1-\delta}-1-\omega(N)
-\sum_r T_r.
\]
Using (L), (29), (30), and (36),
\[
D_{1,1+b}(N)
\ge
\left(
\frac{31}{500}
-(4+\eta)S_N
\right)H_N
-o(H_N).
\]
The rational margin in (36) is larger than \(1/10000\). Taking \(N\) sufficiently large makes all \(o(H_N)\) terms smaller than the remaining positive margin. Hence
\[
\boxed{
D_{1,1+b}(N)>\frac1{10000}H_N
}
\]
for all sufficiently large even \(N\), conditional on (L) and (E).

---

# 10. Separate falsification audit

## A. Leading constant

The factor \(4\) is not a normalization error:

- \(J_0(R)\sim \log R/(2C_2)\), so \(1/J_0\) contributes \(2C_2/\log R\).
- Deleting odd prime divisors of \(N\) contributes
  \[
  \prod_{s\mid N,\ s>2}\frac{s-1}{s-2}=\frac{C_N}{C_2}.
  \]
- The exceptional local factor at \(r\) contributes
  \[
  \frac{(r-1)^2}{r(r-2)}.
  \]
- The prime-AP main term is
  \[
  X_r=\frac{\operatorname{Li}(N)}{\varphi(r)}
      =\frac{\operatorname{Li}(N)}{r-1}.
  \]
- Finally,
  \[
  \log R_r\sim \frac12(\theta-\log r/\log N)\log N,
  \]
  producing another factor \(2\).

Thus \(2\cdot2=4\) is correct. The truncated one-prime comparison is an upper bound and does not assume a fixed exceptional set or a full Euler product.

## B. Modulus budget

The largest expanded sieve index is \(k\le R_r^2\), so
\[
rk\le rR_r^2\le Q.
\]
If \(r\mid k\), the modulus is \(r^2k'\), but it is still exactly \(rk\) and still at most \(Q\). Multiple rows can produce the same modulus, but the total multiplicity is bounded by \(\tau_4(m)\), including repeated prime factors.

The Cauchy argument loses only a fixed logarithmic power:
\[
\sum_{m\le Q}\frac{\tau_4(m)^2\tau(m)}m
\ll \log^{32}Q.
\]
Choosing \(A=40\) first gives an error \(O(N/\log^4N)\). The associated \(B=B(40)\) only lowers \(Q\) and is sufficient for every row. No second EH cutoff is needed.

## C. Numerical slack

The linear coarse bound fails, but the alternating cubic bound succeeds. The exact rational lower margin is
\[
\frac{309378774731838016}
{1497900000000000000000}
>\frac1{10000}.
\]
Thus the positive conclusion is not based on a failing enlarged upper bound.

## D. Finite and edge cases

The proof explicitly handles:

- \(r=1\): no lost representation.
- \(q=2\): impossible in the lost interval.
- \(r=2\): incompatible upper and lower bounds.
- \(p=2\): forces \(r=2\) or \(q=2\), hence impossible in the lost interval.
- \(r\mid N\): forces \(p=r\), at most \(\omega(N)\) rows.
- \(k=1\): the modulus is \(r\).
- \(r\mid k\): the modulus contains \(r^2\).
- omitted \(s\mid N\), including \(s=2\): possible \(p=s\) values remain only as harmless surplus unless \(q=s\), which is excluded in the remaining rows.
- floors in \(R_r\): uniform because the smallest \(R_r\) still tends to infinity polynomially.
- repeated moduli across rows: bounded by \(\tau_4\).
- prime \(r\) itself as a moving exceptional sieve prime: handled directly by \(A_0+h(r)B_0\).

The eventual threshold is the maximum of the thresholds for (L), (E), \(R_r>r\), \(q>R_r\), the uniform \(J_0\) and logarithm estimates, the divisor-weighted EH error, prime Mertens, and the rational \(o(1)\) margin. All are eventual because \(B\) is fixed and every relevant exponent inequality is strict. A numerical threshold cannot be extracted from the hypotheses as stated because the constants in (E), \(B(40)\), and (L) are not quantified.

## E. Scope of (E) versus (L)

- (E) is used only to prove the aggregate sieve remainder estimate at the endpoint \(N\).
- The proof does not use the full WEH maximum over \(y\), any \(j>1\), or any source theorem deriving (L).
- If the quoted WEH specialization is accepted, taking the \(j=1\) endpoint gives an input at least as strong as (E), but that source-review issue is separate.
- (L) is treated purely as an explicit hypothesis.
- No GRH claim is made.

**Final status: CONDITIONAL.**
