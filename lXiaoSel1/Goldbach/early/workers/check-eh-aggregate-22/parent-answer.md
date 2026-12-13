## Independent audit: scope and supplied local interface

I treat Author20’s text as untrusted and do not reprove the local Selberg-\(J\) theorem or the downstream numerical consumer.

Let
\[
\mathcal R_N=
\left\{r\ \text{prime}:N^\alpha<r\le N^\beta,\ r\nmid N\right\},
\qquad
R_r=\left\lfloor\sqrt{\frac Qr}\right\rfloor .
\]
The following is used as a **separately supplied local interface**, pending the other fresh checker:

> For \(r\in\mathcal R_N\), let “allowed” mean odd primes not dividing \(N\). The number of primes \(p\le N\), \(p\equiv N\pmod r\), for which
> \[
> q=\frac{N-p}{r}
> \]
> has no allowed prime divisor at most \(R_r\), is at most
> \[
> \frac{X_r}{J_r}
> +
> \sum_{\substack{k\le R_r^2\\
> k\ \mathrm{squarefree}\\
> \operatorname{supp}(k)\subseteq
> \{s\le R_r:s\text{ odd prime},s\nmid N\}}}
> \tau_3(k)|e_{r,k}|,
> \]
> where
> \[
> X_r=\frac{\operatorname{Li}(N)}{r-1},
> \qquad
> e_{r,k}=\pi(N;rk,N)-\frac{\operatorname{Li}(N)}{\varphi(rk)}.
> \]
> Moreover, uniformly in \(r\), the local main term satisfies
> \[
> \frac{X_r}{J_r}
> \le
> (4+\varepsilon)H_N
> \frac{r-1}
> {r(r-2)\left(\theta-\frac{\log r}{\log N}\right)}.
> \tag{LI}
> \]

No proof of this interface is supplied here.

---

## 1. Corrected aggregate-error proof

Write the actual double error as
\[
\mathcal E_N=
\sum_{r\in\mathcal R_N}
\sum_{\substack{k\le R_r^2\\
k\ \mathrm{squarefree}\\
\operatorname{supp}(k)\subseteq
\{s\le R_r:s\text{ odd prime},s\nmid N\}}}
\tau_3(k)|e_{r,k}|.
\]

### 1.1 Reduction to \(E_m\)

For every term, put \(m=rk\). Then
\[
m=rk\le rR_r^2\le Q.
\tag{1}
\]
This remains valid when \(r\mid k\), in which case \(r^2\mid m\).

Also \(r\nmid N\), and every prime divisor of \(k\) is explicitly required not to divide \(N\). Hence
\[
(rk,N)=1.
\]
Thus \(N\bmod rk\) is a reduced residue class, and with
\[
E_m=
\max_{\substack{v\bmod m\\(v,m)=1}}
\left|\pi(N;m,v)-\frac{\operatorname{Li}(N)}{\varphi(m)}\right|,
\]
one has
\[
|e_{r,k}|\le E_{rk}.
\]

### 1.2 Correct multiplicity bound

For fixed \(m\), every representation \(m=rk\) has \(r\) equal to a prime divisor of \(m\), and then \(k=m/r\) is uniquely determined. Therefore its coefficient multiplicity is at most
\[
\sum_{\substack{r\mid m\\r\ \mathrm{prime}}}\tau_3(m/r).
\tag{2}
\]
There is no loss in the \(r\mid k\) case: then \(m/r\) still contains \(r\), exactly as required.

Author20’s assertion
\[
\frac{\tau_3(p^{a-1})}{\tau_3(p^a)}
=\frac{a}{a+2}\le\frac13
\]
is false at \(a=2\), where the ratio is \(1/2\). Nevertheless, the desired bound is true directly:
\[
\begin{aligned}
\sum_{\substack{r\mid m\\r\ \mathrm{prime}}}\tau_3(m/r)
&\le
\sum_{d\mid m}\tau_3(m/d)\\
&=(1*\tau_3)(m)\\
&=(1*1*1*1)(m)\\
&=\tau_4(m).
\end{aligned}
\tag{3}
\]
Equivalently, at a prime power,
\[
\sum_{j=0}^{a}\tau_3(p^{a-j})
=
\sum_{u=0}^{a}\binom{u+2}{2}
=
\binom{a+3}{3}
=
\tau_4(p^a).
\]
Thus
\[
\mathcal E_N\le\sum_{m\le Q}\tau_4(m)E_m.
\tag{4}
\]

### 1.3 Trivial estimate for \(E_m\)

For every residue class,
\[
\pi(N;m,v)\le \frac Nm+1.
\]
Moreover,
\[
\frac m{\varphi(m)}
=\prod_{p\mid m}\frac p{p-1}
\le 2^{\omega(m)}
\le \tau(m),
\]
and \(\operatorname{Li}(N)\ll N/\log N\). Hence
\[
\frac{\operatorname{Li}(N)}{\varphi(m)}
\ll \frac{N\tau(m)}{m}.
\]
Since \(Q<N\) for large \(N\), the \(+1\) is also absorbed:
\[
1\le \frac{N\tau(m)}m.
\]
Therefore
\[
E_m\ll \frac{N\tau(m)}m.
\tag{5}
\]

Cauchy–Schwarz gives
\[
\begin{aligned}
\mathcal E_N^2
&\le
\left(\sum_{m\le Q}\frac{\tau_4(m)^2\tau(m)}m\right)
\left(\sum_{m\le Q}\frac m{\tau(m)}E_m^2\right)\\
&\ll
\left(\sum_{m\le Q}\frac{\tau_4(m)^2\tau(m)}m\right)
N\sum_{m\le Q}E_m.
\end{aligned}
\tag{6}
\]

### 1.4 The divisor moment, including all higher prime powers

Let
\[
f(n)=\tau_4(n)^2\tau(n).
\]
This is multiplicative, and
\[
f(p^a)
=(a+1)\binom{a+3}{3}^2.
\]
In particular,
\[
f(p)=2\cdot 4^2=32.
\tag{7}
\]
The higher prime powers are not discarded. Since \(f(p^a)\) is a polynomial in \(a\) of degree \(7\),
\[
f(p^a)\ll (a+3)^7.
\]
Consequently, uniformly for \(p\ge2\),
\[
\sum_{a\ge2}\frac{f(p^a)}{p^a}
\ll
\frac1{p^2}
\sum_{a\ge2}\frac{(a+3)^7}{p^{a-2}}
\ll \frac1{p^2}.
\tag{8}
\]
Thus the local Euler factor is
\[
L_p
=
1+\frac{32}{p}
+\sum_{a\ge2}\frac{f(p^a)}{p^a}
=
\left(1+\frac{32}{p}\right)(1+\delta_p),
\]
where \(\delta_p\ge0\) and
\[
\delta_p\ll p^{-2}.
\]
Therefore
\[
\begin{aligned}
\sum_{n\le Q}\frac{f(n)}n
&\le
\prod_{p\le Q}L_p\\
&\ll
\prod_{p\le Q}\left(1+\frac{32}{p}\right),
\end{aligned}
\tag{9}
\]
because \(\prod_p(1+O(p^{-2}))\) converges.

Now
\[
1+\frac{32}{p}
\le \left(1+\frac1p\right)^{32}
\le \left(1-\frac1p\right)^{-32}.
\]
Hence
\[
\prod_{p\le Q}\left(1+\frac{32}{p}\right)
\le
\left(\prod_{p\le Q}\left(1-\frac1p\right)^{-1}\right)^{32}.
\tag{10}
\]
For completeness, with \(\sigma=1+1/\log Q\),
\[
\prod_{p\le Q}\left(1-\frac1p\right)^{-1}
\le
\prod_{p\le Q}\left(1-p^{-\sigma}\right)^{-1}
\le \zeta(\sigma)
\le 1+\log Q.
\]
Thus
\[
\boxed{\;
\sum_{m\le Q}\frac{\tau_4(m)^2\tau(m)}m
\ll (\log Q)^{32}.
\;}
\tag{11}
\]
This explicitly includes every higher-prime-power contribution.

### 1.5 Applying the exact hypothesis \(E\)

Fix once and for all
\[
A=40.
\]
Hypothesis \(E\) supplies a fixed \(B=B(40)>0\). Only then define
\[
Q=\frac{N^\theta}{\log^B N}.
\]
At the endpoint \(x=N\), hypothesis \(E\) gives
\[
\sum_{m\le Q}E_m\ll_{40}\frac{N}{\log^{40}N}.
\tag{12}
\]
Combining (6), (11), and (12), and using \(Q<N\),
\[
\begin{aligned}
\mathcal E_N^2
&\ll
(\log Q)^{32}
N\frac{N}{\log^{40}N}\\
&\ll
\frac{N^2}{\log^8N}.
\end{aligned}
\]
Therefore
\[
\mathcal E_N\ll \frac{N}{\log^4N}.
\tag{13}
\]
Since \(C_N\ge C_2>0\),
\[
H_N=C_N\frac{N}{\log^2N}\gg \frac{N}{\log^2N},
\]
so
\[
\boxed{\mathcal E_N=o(H_N).}
\tag{14}
\]
No rowwise EH estimate, no \(N^\varepsilon\), and no circular choice of \(B\) is used.

---

## 2. Normalization and local-exception consistency

The support in the supplied local interface is essential:

- \(2\) is omitted because \(2\mid N\).
- Odd primes \(s\mid N\) are omitted.
- An allowed sieve prime \(s\ne r\) changes the expected reduced-class density by \(1/(s-1)\), giving the local factor \((s-2)/(s-1)\).
- Omitting the odd prime divisors of \(N\) therefore gives the normalization
  \[
  C_N=C_2\prod_{\substack{s\mid N\\s>2}}\frac{s-1}{s-2},
  \]
  exactly as supplied.
- If the sieve prime is \(s=r\), then the modulus is \(r^2\), and
  \[
  \frac{1}{\varphi(r^2)}=\frac1{r(r-1)}
  \]
  rather than the generic factor involving \(1/(r-1)\). This accounts for the factor
  \[
  \frac{(r-1)^2}{r(r-2)}
  \]
  in the local main expression. Thus the \(r\mid k\), \(r^2\mid rk\) case is normalized consistently.

For the omitted primes \(s\mid N\), if \(s\mid q\), then
\[
p=N-rq
\]
is divisible by \(s\), so a prime \(p\) can only be the exception \(p=s\). The supplied local interface already uses this allowed-prime convention; it is not replaced here by a different normalization.

---

## 3. Uniform main-term interface

For \(r\le N^\beta\),
\[
\sqrt{\frac Qr}
=
N^{(\theta-\log r/\log N)/2}\log^{-B/2}N
\ge
N^{(\theta-\beta)/2}\log^{-B/2}N\longrightarrow\infty.
\]
Thus the floor is harmless uniformly:
\[
R_r=\sqrt{\frac Qr}+O(1),
\]
and
\[
2\log R_r
=
\left(\theta-\frac{\log r}{\log N}\right)\log N
-B\log\log N+O(1).
\tag{15}
\]
Since \(\theta-\beta>0\),
\[
\frac1{\log R_r}
=
\frac{2}
{\left(\theta-\frac{\log r}{\log N}\right)\log N}
\left(1+O\!\left(\frac{\log\log N}{\log N}\right)\right)
\tag{16}
\]
uniformly. Together with
\[
\operatorname{Li}(N)=\frac N{\log N}
\left(1+O\!\left(\frac1{\log N}\right)\right),
\]
this is consistent with the supplied \(4+\varepsilon\) main bound.

The rowwise term \(o_r(H_N)\) appearing in Author20’s intermediate display is not needed and should not be summed without a quantified rate. Instead, use the supplied uniform interface directly:
\[
\frac{X_r}{J_r}
\le
(4+\varepsilon/2)H_N
\frac{r-1}
{r(r-2)\left(\theta-\frac{\log r}{\log N}\right)}.
\tag{17}
\]

---

## 4. Completion of the full-row consumer interface \(U\)

For \(r\in\mathcal R_N\), let
\[
S_r=\#\{(p,q):p,q\text{ prime},\ p+rq=N\}.
\]

For every sufficiently large even \(N\), \(N>2\) is composite. Thus a prime \(p\le N\) cannot equal \(N\). If \(p\equiv N\pmod r\), then
\[
q=\frac{N-p}{r}
\]
is a positive integer. For fixed \(r\), the map
\[
q\longmapsto p=N-rq
\]
is unique and injective.

If \(q>R_r\) is prime, it has no prime divisor at most \(R_r\), hence in particular no allowed prime divisor at most \(R_r\). Therefore every representation with \(q>R_r\) is counted by the supplied local survivor bound.

If \(q\le R_r\), the number of possible prime \(q\)'s is at most \(R_r\). This also covers every disallowed-prime exception, such as \(q=2\) or \(q\mid N\). If such a prime is already a local survivor, it is merely counted twice in the upper bound. Hence
\[
S_r\le L_r+R_r,
\tag{18}
\]
where \(L_r\) is the local survivor count.

Summing the small-\(q\) losses over the rows,
\[
\begin{aligned}
\sum_{r\in\mathcal R_N}R_r
&\le
\sqrt Q\sum_{1\le n\le N^\beta}n^{-1/2}\\
&\ll
\sqrt{QN^\beta}\\
&=
N^{(\theta+\beta)/2}\log^{-B/2}N.
\end{aligned}
\tag{19}
\]
Here
\[
\frac{\theta+\beta}{2}
=
\frac{\frac{999}{1000}+\frac27}{2}
=
\frac{8993}{14000}<1.
\]
Therefore
\[
\sum_{r\in\mathcal R_N}R_r
=o\!\left(\frac N{\log^2N}\right)
=o(H_N).
\tag{20}
\]
The restriction \(r\nmid N\) only decreases this sum.

Combining the supplied local interface, the aggregate error (14), and (20), for every fixed \(\varepsilon>0\),
\[
\begin{aligned}
\sum_{r\in\mathcal R_N}S_r
&\le
\sum_{r\in\mathcal R_N}\frac{X_r}{J_r}
+\mathcal E_N
+\sum_{r\in\mathcal R_N}R_r\\
&\le
(4+\varepsilon/2)H_N
\sum_{r\in\mathcal R_N}
\frac{r-1}
{r(r-2)\left(\theta-\frac{\log r}{\log N}\right)}
+o_\varepsilon(H_N).
\end{aligned}
\tag{21}
\]
For sufficiently large \(N\), all primes in the stated range satisfy \(r>2\), and
\[
\theta-\frac{\log r}{\log N}\ge\theta-\beta>0.
\]
Thus every right-hand weight is positive. Extending the sum to primes \(r\mid N\) only enlarges it, giving
\[
\boxed{
\begin{aligned}
\sum_{\substack{N^\alpha<r\le N^\beta\\r\ {\rm prime}\\r\nmid N}}
\#\{p,q\text{ prime}:p+rq=N\}
&\le
(4+\varepsilon)H_N
\sum_{\substack{N^\alpha<r\le N^\beta\\r\ {\rm prime}}}
\frac{r-1}
{r(r-2)\left(\theta-\frac{\log r}{\log N}\right)}
+o_\varepsilon(H_N).
\end{aligned}}
\tag{U}
\]

This holds for every sufficiently large even \(N\), conditional on the premises below.

## Premises and verdict

1. The exact hypothesis \(E\) is assumed at \(\theta=999/1000\), with \(A=40\) fixed first and \(B(40)\) chosen afterward.
2. The local Selberg-\(J\) interface (LI), including its allowed-prime convention, prime-exception handling, \(C_N\) normalization, and uniform main-term estimate, is separately supplied and remains pending the other fresh checker.
3. The aggregate proof and the full-row joining argument above are corrected and do not depend on the downstream numerical consumer.
4. No parent Goldbach claim is made here.

**Scoped aggregate and joining audit: PASS after correction. Overall status: CONDITIONAL.**
