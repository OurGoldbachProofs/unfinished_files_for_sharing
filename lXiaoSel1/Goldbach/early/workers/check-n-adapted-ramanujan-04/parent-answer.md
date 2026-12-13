# Decision card

| Item | Independent decision |
|---|---|
| Coprime normalization | **Correct.** The Ramanujan restriction \((d,N)=1\) and the mask density \(\phi(N)/N\) cancel exactly. |
| Target (I) | **Proved for all sufficiently large even \(N\)**, using a standard divisor-weighted Bombieri–Vinogradov input at level \(x^{.49}\). The coefficient-tail argument in the supplied proof needs a missing factor \(1/m\), but the corrected argument works. |
| Target (P) | **Proved asymptotically and uniformly in even \(N\)** by Siegel–Walfisz. It is a \(\Lambda\)-weighted prime/prime-power benchmark, not positivity of the total mass of \(b_n^*\). Literal finite certification for every even \(N\) is not supplied. |
| Corrected old comparator | **Valid.** The reciprocal-prime estimate is \(\asymp1/\log x\), uniformly over the varying dyadic intervals. The construction gives the claimed old obstruction. |
| Effect on the new comparator | The old construction is killed exactly: both \(b_{mn}^*\) and \(\Lambda(N-mn)\) vanish. |
| Target (II) | **Open.** Neither the \(\Lambda\)-bilinear estimate nor the \(T_{N,Q}\)-bilinear estimate is supplied. Type I does not imply either one. |
| Sufficient-region appeal | **Not established.** The arithmetic \(.49+.52>1\) is compatible with the claimed region, but no Vaughan identity, norm estimates, signed-sequence theorem, or verified growth hypothesis is supplied. |
| Overall | **(I) + asymptotic (P), with (II) and the sufficient-region interface open. No \(G(1)\), \(G(a)\), or new Goldbach exponent follows.** |

No execution or source retrieval was performed.

---

## 1. Source premises and status labels

### SP1: divisor-weighted Bombieri–Vinogradov

I use the following standard weighted corollary as an external input:

> For fixed \(C,A,\eta>0\),
> \[
> \sum_{q\le X^{1/2-\eta}}\tau(q)^C
> \max_{(a,q)=1}\max_{1\le y\le X}
> \left|\psi(y;q,a)-\frac{y}{\varphi(q)}\right|
> \ll_{C,A,\eta}\frac{X}{(\log X)^A}.
> \tag{SP1}
> \]

This is the usual divisor-weighted BV consequence, not a claim about individual moduli. It is used only with \(q\le x^{.49}\), \(X=2x\), and, for example, \(\eta=.005\).

### SP2: Siegel–Walfisz

For every fixed \(L>0\), there are constants \(c_L,C_L>0\) such that, uniformly for
\[
q\le(\log X)^L,\qquad (a,q)=1,\qquad X^{1/2}\le y\le X,
\]
one has
\[
\psi(y;q,a)=\frac{y}{\varphi(q)}
+O_L\!\left(y e^{-c_L\sqrt{\log y}}\right).
\tag{SP2}
\]
The constants are not evaluated here; the standard formulation has the usual ineffective dependence associated with Siegel–Walfisz.

### SP3: PNT consequences

For fixed \(0<\alpha<1\),
\[
\pi(z)-\pi(\alpha z)\sim \frac{(1-\alpha)z}{\log z},
\qquad
\sum_{u<p\le 2u}\frac1p
=\frac{\log 2}{\log u}+o\!\left(\frac1{\log u}\right).
\tag{SP3}
\]
The second estimate is uniform for all \(u\ge u_0\), because it is a consequence of the global PNT asymptotic. This is the uniformity needed below.

Everything in the next sections is either an elementary deduction or an application of SP1–SP3. The Type II and sufficient-region statements remain unproved interfaces.

---

## 2. Ramanujan sums and the pointwise envelope

For
\[
c_d(k)=\sum_{\substack{a\bmod d\\(a,d)=1}}e(ak/d),
\]
one has
\[
c_d(k)=\sum_{e\mid(d,k)}e\,\mu(d/e),
\qquad
|c_d(k)|\le \varphi(d).
\tag{2.1}
\]

### 2.1 Incomplete sums

Let \(K\) be an interval of \(\ell\) consecutive integers. Put \(g=(B,d)\) and \(q=d/g\). Expanding the Ramanujan sum gives
\[
\sum_{n\in K}c_d(A-Bn)
=
\ell\begin{cases}
c_d(A),&d\mid B,\\
0,&d\nmid B,
\end{cases}
+O\!\left(d\log(2d)\right).
\tag{2.2}
\]

Indeed, reduction of units modulo \(q\) is surjective, multiplication by \(B/g\) permutes the reduced residues modulo \(q\), and the geometric sums are bounded by
\[
\frac{\varphi(d)}{\varphi(q)}
\sum_{(u,q)=1}\min\!\left(\ell,\frac1{\|u/q\|}\right)
\ll
\frac{\varphi(d)}{\varphi(q)}q\log(2q)
\le d\log(2d).
\]
Thus the supplied \(O(Q^2\log Q)\) estimates are valid but unnecessarily crude.

### 2.2 Exact expansion of \(T_{N,Q}\)

Only squarefree \(d\) contribute. Writing \(d=ef\), one obtains
\[
T_{N,Q}(k)
=
\sum_{\substack{e\mid k,\ e\le Q\\e\ {\rm squarefree},\ (e,N)=1}}
\mu(e)\frac{e}{\varphi(e)}
\sum_{\substack{f\le Q/e\\(f,eN)=1}}
\frac{\mu^2(f)}{\varphi(f)}.
\tag{2.3}
\]
Since
\[
\sum_{f\le y}\frac{\mu^2(f)}{\varphi(f)}\ll\log(2y),
\qquad
\frac{e}{\varphi(e)}\le 2^{\omega(e)}\le\tau(e)\le\tau(k),
\]
it follows that
\[
|T_{N,Q}(k)|\ll \tau(k)^2\log(2Q).
\tag{2.4}
\]
There is also the immediate uniform bound
\[
|T_{N,Q}(k)|\le Q.
\tag{2.5}
\]

Consequently,
\[
|b_n^*|
\le
\frac{N}{\varphi(N)}
\min\!\left\{
Q,\ \tau(N-n)^2\log(2Q)
\right\}.
\tag{2.6}
\]
Using \(N/\varphi(N)\ll\log\log(3N)\) and \(Q=(\log x)^L\),
\[
|b_n^*|
\ll_L
\min\!\left\{
(\log x)^L\log\log x,\ 
\tau(N-n)^2(\log\log x)^2
\right\}.
\tag{2.7}
\]

The divisor factor is \(\tau(N-n)\), not \(\tau(n)\). There is no supplied or elementary relation allowing these to be interchanged.

---

## 3. Target (I)

Put
\[
M=x^{.49}.
\]

### 3.1 Coprime moduli

Suppose \((m,N)=1\). Then
\[
1_{(n,N)=1}
=
\sum_{\substack{r\mid\operatorname{rad}(N)\\r\mid n}}\mu(r).
\tag{3.1}
\]
Because every admissible \(d\) satisfies \((d,N)=1\), every \(r\mid\operatorname{rad}(N)\) is coprime to \(d\). If \(d\nmid m\), then also \(d\nmid mr\), and (2.2) gives zero full-period mean. If \(d\mid m\), then
\[
c_d(N-mn)=c_d(N)=\mu(d),
\]
because \((d,N)=1\). The number of multiples of \(r\) in an interval \(K\) is \(|K|/r+O(1)\), and
\[
\sum_{r\mid\operatorname{rad}(N)}\frac{\mu(r)}r
=\prod_{p\mid N}\left(1-\frac1p\right)
=\frac{\varphi(N)}N.
\tag{3.2}
\]

Therefore, uniformly for every interval \(K\),
\[
\sum_{n\in K}b_{mn}^*
=
|K|A_Q(m)+O(E_m),
\tag{3.3}
\]
where
\[
A_Q(m)
=
\sum_{\substack{d\le Q\\d\mid m}}\frac{\mu^2(d)}{\varphi(d)}
\tag{3.4}
\]
and
\[
\begin{aligned}
E_m
&\ll
\frac{N}{\varphi(N)}2^{\omega(N)}
\sum_{d\le Q}\frac{d\log(2d)}{\varphi(d)}\\
&\ll
\frac{N}{\varphi(N)}2^{\omega(N)}
Q\log^2(2Q).
\end{aligned}
\tag{3.5}
\]
Here \(d/\varphi(d)\le 2^{\omega(d)}\le\tau(d)\) was used. Also,
\[
\frac{N}{\varphi(N)}2^{\omega(N)}=N^{o(1)}=x^{o(1)}
\tag{3.6}
\]
uniformly in \(N\).

### 3.2 Principal coefficient and its tail

For \((m,N)=1\),
\[
\frac{m}{\varphi(m)}
=
\sum_{d\mid m}\frac{\mu^2(d)}{\varphi(d)}.
\tag{3.7}
\]
Thus
\[
R_Q(m):=\frac{m}{\varphi(m)}-A_Q(m)
=
\sum_{\substack{d\mid m\\d>Q}}\frac{\mu^2(d)}{\varphi(d)}
\ge0.
\tag{3.8}
\]

The coefficient-only sum displayed in the supplied proof omits the factor \(1/m\) needed after multiplying by the interval length. The correct weighted tail is
\[
\begin{aligned}
\sum_{m\le M}\frac{\tau(m)^B}{m}R_Q(m)
&=
\sum_{d>Q}\frac{\mu^2(d)}{\varphi(d)}
\sum_{e\le M/d}\frac{\tau(de)^B}{de}\\
&\le
\sum_{d>Q}\frac{\tau(d)^B}{d\varphi(d)}
\sum_{e\le M/d}\frac{\tau(e)^B}{e}.
\end{aligned}
\tag{3.9}
\]
Since \(d/\varphi(d)\le\tau(d)\),
\[
\sum_{d>Q}\frac{\tau(d)^B}{d\varphi(d)}
\ll_B
\frac{(\log 2Q)^{C_B}}Q.
\tag{3.10}
\]
One may use the deliberately crude explicit choice
\[
K=\max(1,\lceil B\rceil),\qquad
C_B=2^{K+1}+3.
\tag{3.11}
\]
This follows, for example, from \(\tau(n)^K\le\tau_{2^K}(n)\) and the standard summatory estimate for \(\tau_r\).

The interval has at most \(x/m+1\) terms. The \(x/m\) part contributes
\[
\ll_B \frac{x(\log x)^{C_B}}Q.
\tag{3.12}
\]
The extra \(+1\) contributes
\[
\begin{aligned}
\sum_{m\le M}\tau(m)^B R_Q(m)
&\le
\sum_{d>Q}\frac{\tau(d)^B}{\varphi(d)}
\sum_{e\le M/d}\tau(e)^B\\
&\ll_B
\frac{M(\log x)^{C_B}}Q.
\end{aligned}
\tag{3.13}
\]

### 3.3 The \(\Lambda\)-sum

For fixed \((m,N)=1\), the substitution
\[
t=N-mn
\]
maps the product interval to
\[
x\le t<\frac{3x}{2}
\]
and the congruence is
\[
t\equiv N\pmod m.
\]
Because \((m,N)=1\), this is a reduced residue class.

An interval in \(n\) becomes an interval in \(t\). Applying SP1 with \(X=2x\), \(C=B\), and \(\eta=.005\), and taking differences of endpoint estimates, gives
\[
\sum_{\substack{m\le M\\(m,N)=1}}\tau(m)^B
\max_J
\left|
\sum_{\substack{x/2<mn\le x\\n\in J}}\Lambda(N-mn)
-\frac{m}{\varphi(m)}\#\{n\in J:x/2<mn\le x\}
\right|
\ll_B\frac{x}{(\log x)^A}.
\tag{3.14}
\]
Indeed,
\[
x^{.49}\le(2x)^{.495}.
\]

The interval length in \(t\) is \(m\#\{n\}+O(m)\), so the endpoint conversion contributes
\[
\sum_{m\le M}\tau(m)^B\frac{m}{\varphi(m)}
\ll_B M(\log x)^{O_B(1)}.
\tag{3.15}
\]

### 3.4 Non-coprime \(m\)

If \((m,N)>1\), then
\[
b_{mn}^*=0.
\]
If additionally \(\Lambda(N-mn)\ne0\), write
\[
N-mn=q^a.
\]
Every prime dividing \((m,N)\) divides both \(N\) and \(mn\), hence divides \(q^a\). Therefore \((m,N)\) can have only the prime divisor \(q\). For fixed \(m\), there is at most one possible \(q^a\), since
\[
x\le q^a<\frac{3x}{2}
\]
has multiplicative width \(3/2<2\). Hence there is at most one contributing \(n\) for each \(m\), and
\[
\sum_{\substack{m\le M\\(m,N)>1}}\tau(m)^B
\max_J\left|
\sum_{\substack{x/2<mn\le x\\n\in J}}\Lambda(N-mn)
\right|
\ll_B M(\log x)^{O_B(1)}.
\tag{3.16}
\]

### 3.5 Conclusion for (I)

Combining (3.3)–(3.16),
\[
\begin{aligned}
\mathrm{LHS(I)}
\ll{}&
x^{.49+o(1)}Q\log^{O_B(1)}x
+\frac{x(\log x)^{C_B}}Q\\
&+\frac{M(\log x)^{C_B}}Q
+M(\log x)^{O_B(1)}
+\frac{x}{(\log x)^A}.
\end{aligned}
\tag{3.17}
\]
Choose
\[
A=B+2,\qquad L>C_B.
\tag{3.18}
\]
Then every term is \(o(x/\log^B x)\). Thus:

\[
\boxed{\text{Target (I) holds for all sufficiently large even }N.}
\tag{3.19}
\]

The implied constant and eventual threshold depend on \(B,L\) and the constants in SP1, but not on \(N\) once \(N\) is beyond the threshold.

---

## 4. Target (P)

Let
\[
U=\sum_{n\in I}\Lambda(n)T_{N,Q}(N-n).
\]
Expanding \(T_{N,Q}\),
\[
U=
\sum_{\substack{d\le Q\\(d,N)=1}}
\frac{\mu(d)}{\varphi(d)}
\sum_{n\in I}\Lambda(n)c_d(N-n).
\tag{4.1}
\]

For each \(e\mid d\), the residue class \(n\equiv N\pmod e\) is reduced because \((d,N)=1\). SP2 gives
\[
\sum_{n\in I}\Lambda(n)c_d(N-n)
=
\frac{x}{2}\sum_{e\mid d}\frac{e\mu(d/e)}{\varphi(e)}
+
O_L\!\left(\sigma(d)x e^{-c_L\sqrt{\log x}}\right).
\tag{4.2}
\]
For squarefree \(d\),
\[
\sum_{e\mid d}\frac{e\mu(d/e)}{\varphi(e)}
=\frac1{\varphi(d)}.
\tag{4.3}
\]
This is multiplicative, with local factor
\[
-1+\frac{p}{p-1}=\frac1{p-1}.
\]

Averaging the error over \(d\) gives
\[
\sum_{d\le Q}\frac{\sigma(d)}{\varphi(d)}
\le
\sum_{d\le Q}\tau(d)^2
\ll Q\log^3(2Q).
\tag{4.4}
\]
Therefore
\[
U=\frac{x}{2}S_{N,Q}
+
O_L\!\left(
xQ\log^3(2Q)e^{-c_L\sqrt{\log x}}
\right),
\tag{4.5}
\]
where
\[
S_{N,Q}
=
\sum_{\substack{d\le Q\\(d,N)=1}}
\frac{\mu(d)}{\varphi(d)^2}.
\tag{4.6}
\]

### 4.1 Uniform positivity of \(S_{N,Q}\)

Because \(N\) is even, every admissible \(d\) is odd. For every negative term indexed by squarefree \(s\), let \(p=P^+(s)\) and write
\[
s=tp.
\]
Then \(t\) is a positive squarefree admissible integer, \(t\le Q\), and
\[
\frac1{\varphi(s)^2}
=
\frac1{\varphi(t)^2}\frac1{(p-1)^2}.
\]
For a fixed positive \(t\), the total charge from all possible negative extensions is at most
\[
\sum_{\substack{p\ {\rm odd}\\p>P^+(t)}}\frac1{(p-1)^2}
\le
\sum_{\substack{m\ge3\\m\ {\rm odd}}}\frac1{(m-1)^2}
=
\sum_{k\ge1}\frac1{(2k)^2}
=
\frac{\pi^2}{24}.
\tag{4.7}
\]
Consequently,
\[
S_{N,Q}
\ge
\left(1-\frac{\pi^2}{24}\right)
\sum_{\substack{d\le Q\\(d,N)=1\\\mu(d)=1}}
\frac1{\varphi(d)^2}
\ge
1-\frac{\pi^2}{24}.
\tag{4.8}
\]
No infinite-series tail is being assumed.

Set
\[
\delta=1-\frac{\pi^2}{24}>0.
\tag{4.9}
\]

### 4.2 Removing the \(N\)-coprimality mask

If \(\Lambda(n)\ne0\) and \((n,N)>1\), then \(n=p^a\) for some \(p\mid N\). Since \(I=(x/2,x]\) has multiplicative width \(2\), each prime \(p\) contributes at most one exponent. Hence
\[
\sum_{\substack{n\in I\\\Lambda(n)\ne0\\(n,N)>1}}\Lambda(n)
\le
\sum_{p\mid N}\log p
=
\log\operatorname{rad}(N)
\le\log N.
\tag{4.10}
\]
Using \(|T_{N,Q}|\le Q\),
\[
\left|
\sum_{\substack{n\in I\\\Lambda(n)\ne0\\(n,N)>1}}
\Lambda(n)T_{N,Q}(N-n)
\right|
\le Q\log N.
\tag{4.11}
\]

Thus
\[
\sum_{n\in I}\Lambda(n)b_n^*
=
\frac{N}{\varphi(N)}
\left[
\frac{x}{2}S_{N,Q}
+
O_L\!\left(
xQ\log^3(2Q)e^{-c_L\sqrt{\log x}}
+Q\log N
\right)
\right].
\tag{4.12}
\]
Since \(N/\varphi(N)\ge1\) and \(N/\varphi(N)=x^{o(1)}\), the normalized errors are \(o(x)\) uniformly in even \(N\). Therefore, for all sufficiently large even \(N\),
\[
\sum_{n\in I}\Lambda(n)b_n^*
\ge \frac{\delta}{4}x.
\tag{4.13}
\]
One may take the absolute constant
\[
c=\frac14\left(1-\frac{\pi^2}{24}\right).
\tag{4.14}
\]

This proves an eventual, uniform-in-\(N\) statement. It does not certify every finite even \(N\).

### 4.3 What kind of positivity is this?

The proved benchmark is
\[
\sum_{n\in I}\Lambda(n)b_n^*,
\]
not
\[
\sum_{n\in I}b_n^*
\quad\text{or}\quad
\sum_{p\in I}b_p^*.
\]
It does imply the corresponding weighted prime benchmark
\[
\sum_{p\in I}\log p\,b_p^*
\ge \frac{\delta}{5}x
\]
for sufficiently large \(N\), because the contribution of proper prime powers is bounded by
\[
\frac{N}{\varphi(N)}Q
\sum_{\substack{q^a\in I\\a\ge2}}\log q
\ll
\frac{N}{\varphi(N)}Q\,\sqrt{x}\log^2x
=o(x).
\]
No unweighted prime positivity or total-mass positivity follows.

---

## 5. Corrected old-polynomial obstruction

Let
\[
H_Q(k)=\sum_{d\le Q}\frac{\mu(d)c_d(k)}{\varphi(d)}.
\]

Fix \(L>0\), choose an integer
\[
k>\max(L,1),
\]
and set
\[
N=\prod_{p\le y}p,\qquad x=N/2,\qquad
Q=(\log x)^L,\qquad z=Q^{1/k}.
\tag{5.1}
\]
Then \(\log x\sim y\), while \(z=o(y)\).

Choose a fixed \(\alpha\in(0,1)\) with
\[
\alpha^k>\frac12.
\]
For sufficiently large \(x\), SP3 supplies many primes in \((\alpha z,z]\). Every product \(r\) of \(k\) distinct such primes satisfies
\[
\frac Q2<r<Q,
\tag{5.2}
\]
and every prime factor of \(r\) divides \(N\). Unique factorization prevents multiplicity. Moreover,
\[
\#\{r\}\gg_k \frac{Q}{(\log z)^k},
\qquad
\sum_r\frac1r\gg_{L,k}\frac1{(\log\log x)^k}.
\tag{5.3}
\]

For each \(r\), put
\[
u_r=\frac{x^{.24}}{2r}.
\]
Then
\[
u_r\asymp \frac{x^{.24}}{Q},
\qquad
\log u_r=.24\log x+O(\log\log x),
\]
uniformly in \(r\). Therefore SP3 is uniform over all the intervals
\[
\ell\in(u_r,2u_r]
=
\left(\frac{x^{.24}}{2r},\frac{x^{.24}}r\right],
\]
and gives
\[
\sum_{\ell\in(u_r,2u_r]}\frac1\ell
=
\frac{\log2+o(1)}{\log u_r}
\gg\frac1{\log x}
\tag{5.4}
\]
uniformly in \(r\). These primes also satisfy \(\ell>Q\) and \(\ell>y\) eventually.

Set
\[
m=2r\ell.
\]
Then
\[
x^{.24}<m\le2x^{.24},
\]
so \(m\le x^{.49}\) and \(m\) lies in the stated Type II range. The representations are unique because \(\ell>Q>r\).

For \(d\mid m\), \(d\le Q\), the prime \(\ell\) cannot divide \(d\), so \(d\mid2r\). Every such \(d\) divides \(N\), and hence
\[
c_d(N)=\varphi(d).
\]
Since \(r<Q<2r\), every divisor of \(2r\) except \(2r\) itself is at most \(r<Q\). Thus the full-period mean is
\[
\begin{aligned}
h_Q(N,m)
&=
\sum_{\substack{d\le Q\\d\mid m}}
\frac{\mu(d)c_d(N)}{\varphi(d)}\\
&=
\sum_{\substack{d\mid2r\\d<Q}}\mu(d)\\
&=-\mu(2r)=\mu(r).
\end{aligned}
\tag{5.5}
\]

Also \(2r\mid(N,m)\), so every \(N-mn\) is divisible by \(2r\), which has at least three distinct prime factors because \(k>1\). Therefore
\[
\Lambda(N-mn)=0.
\tag{5.6}
\]

The incomplete-sum error per \(m\) is
\[
\ll Q\log^2(2Q).
\tag{5.7}
\]
For Type II take
\[
\kappa_n=1,\qquad \xi_{2r\ell}=\mu(r),
\]
and zero otherwise. These are admissible. For Type I, \(\tau(m)^B=2^{(k+2)B}\) is bounded independently of \(x\) on this family.

The main term is
\[
\begin{aligned}
\sum_{r,\ell}
\#\left\{n:\frac{x}{2m}<n\le\frac{x}{m}\right\}
&\gg
x\sum_r\frac1r\sum_\ell\frac1\ell\\
&\gg
\frac{x}{\log x(\log\log x)^k}.
\end{aligned}
\tag{5.8}
\]
The number of pairs is
\[
\ll
\frac{x^{.24}}{\log x(\log\log x)^k},
\tag{5.9}
\]
so the total incomplete-sum error is polylogarithmic times this and is negligible. Hence the old comparator has an obstruction
\[
\gg \frac{x}{\log x(\log\log x)^k},
\tag{5.10}
\]
which exceeds \(x/\log^B x\) for every fixed \(B>1\).

For the new comparator, the same \(m\) has \(2\mid(m,N)\), so
\[
b_{mn}^*=0,
\]
while (5.6) gives \(\Lambda(N-mn)=0\). Thus
\[
w_{mn}^*=0
\]
exactly on this family.

---

## 6. Exact remaining Type II and growth interface

Define
\[
\mathcal R_x
=
\left\{(m,n):
(x/2)^{.24}<m\le x^{.76},\quad x/2<mn\le x\right\}.
\]
The exact unresolved estimate is
\[
\left|
\sum_{(m,n)\in\mathcal R_x}
\xi_m\kappa_n w_{mn}^*
\right|
\ll_B\frac{x}{(\log x)^B}
\tag{6.1}
\]
for all
\[
|\xi_m|\le\tau(m)^B,\qquad
|\kappa_n|\le\tau(n)^B.
\]

A sufficient split is to prove both
\[
\mathcal B_\Lambda(\xi,\kappa)
:=
\sum_{(m,n)\in\mathcal R_x}
\xi_m\kappa_n\Lambda(N-mn)
\ll_B\frac{x}{(\log x)^B}
\tag{6.2}
\]
and
\[
\mathcal B_T(\xi,\kappa)
:=
\frac{N}{\varphi(N)}
\sum_{(m,n)\in\mathcal R_x}
\xi_m\kappa_n
1_{(mn,N)=1}T_{N,Q}(N-mn)
\ll_B\frac{x}{(\log x)^B}.
\tag{6.3}
\]
Then (6.1) follows by the triangle inequality. A direct estimate of their difference would also suffice. Neither (6.2) nor (6.3) is supplied by Target (I), BV at level \(x^{.49}\), or the positivity argument.

### 6.1 Sufficient-region arithmetic

The numerical relation
\[
.49+.52=1.01>1
\tag{6.4}
\]
is only arithmetic. No theorem is quoted that simultaneously:

1. permits the signed comparison sequence \(b_n^*\);
2. accommodates its actual pointwise envelope;
3. supplies the necessary Type II bounds through an explicit Vaughan decomposition;
4. has constants and an eventual threshold uniform in even \(N\).

No Vaughan identity with explicit coefficient norms appears in the input, so the sufficient-region appeal must remain conditional.

### 6.2 Actual growth information

The available bounds are
\[
|b_n^*|
\le
\frac{N}{\varphi(N)}Q
\ll_L
(\log x)^L\log\log x
\tag{6.5}
\]
and
\[
|b_n^*|
\ll_L
\tau(N-n)^2(\log\log x)^2.
\tag{6.6}
\]

Thus:

- If an external theorem allows a fixed polylogarithmic envelope, (6.5) verifies that part.
- If it allows a reflected divisor envelope of the form \(\tau(N-n)^C(\log\log x)^{O(1)}\), (6.6) is relevant.
- If it requires a strict bound \(|b_n^*|\ll\tau(n)^C\), the hypotheses are not verified.
- In no case may \(\tau(N-n)\) be silently replaced by \(\tau(n)\).
- Positivity of the \(\Lambda\)-weighted benchmark does not make \(b_n^*\) nonnegative.

Accordingly, the exact remaining interface is:

\[
\boxed{
\text{Prove (6.2) and (6.3), or directly (6.1), and quote a sufficient-region theorem
whose signed-sequence and growth hypotheses are actually satisfied.}
}
\]

No Type II estimate is being called standard or assumed available.

---

## 7. Self-audit of repaired points

1. **Incomplete Ramanujan sums:** rederived with the correct dependence \(O(d\log d)\), including the reduction to the reduced residue system modulo \(d/\gcd(B,d)\).
2. **Mask density:** the main term has exactly \(\sum_{r\mid\operatorname{rad}N}\mu(r)/r=\phi(N)/N\); all \(2^{\omega(N)}\) boundary terms are retained in the error.
3. **Principal tail:** the supplied coefficient-only inequality omitted the required \(1/m\) weighting. Equations (3.9)–(3.13) repair it and also treat the \(+1\) endpoint term.
4. **BV applicability:** the transformed congruence is reduced only for \((m,N)=1\); the non-coprime moduli are treated separately and exactly.
5. **Non-coprime contribution:** it is bounded by at most one prime power per fixed \(m\), not by an unjustified average.
6. **P averaging:** the Siegel–Walfisz errors are summed over all \(e\mid d\) and then over all \(d\le Q\), giving the explicit modulus factor in (4.4).
7. **P mask error:** the sharper bound is \(\sum_{p\mid N}\log p\le\log N\), rather than \(\omega(N)\log N\).
8. **Old construction:** product multiplicity, dyadic uniformity in the \(\ell\)-sum, endpoint rounding, divisor weights, and incomplete-sum errors are all accounted for.
9. **Divisor arguments:** \(\tau(N-n)\) and \(\tau(n)\) are kept distinct throughout.
10. **Benchmark interpretation:** (P) is a \(\Lambda\)-weighted prime/prime-power correlation, not total-mass positivity.
11. **Finite range:** no computation was performed, so no literal “all even \(N\)” finite certification is claimed.

---

## 8. Small exact-arithmetic checker — unexecuted

The following dependency-free Python fixture checks finite algebraic identities, the uniform positivity mechanism, and the toy old-construction identities. It is not an asymptotic verification and was not executed.

```python
from fractions import Fraction
from math import gcd, isqrt

def factor(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def mu(n):
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1

def phi(n):
    ans = n
    for p in factor(n):
        ans -= ans // p
    return ans

def divisors(n):
    ds = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            ds.append(d)
            if d * d != n:
                ds.append(n // d)
    return ds

def c_d(d, k):
    return sum(e * mu(d // e) for e in divisors(gcd(d, k)))

def T(N, Q, k):
    return sum(
        Fraction(mu(d) * c_d(d, k), phi(d))
        for d in range(1, Q + 1)
        if gcd(d, N) == 1
    )

def bstar(N, Q, n):
    if gcd(n, N) != 1:
        return Fraction(0)
    return Fraction(N, phi(N)) * T(N, Q, N - n)

def S(N, Q):
    return sum(
        Fraction(mu(d), phi(d) ** 2)
        for d in range(1, Q + 1)
        if gcd(d, N) == 1
    )

def is_prime_power(n):
    return n >= 2 and len(factor(n)) == 1

# Ramanujan bound and crude T bound.
for d in range(1, 31):
    for k in range(-20, 21):
        assert abs(c_d(d, k)) <= phi(d)

for N in (2, 6, 30, 210):
    for Q in (1, 5, 20):
        for n in range(1, 40):
            assert abs(T(N, Q, N - n)) <= Q

# Mask-density identity.
for N in (2, 6, 30, 210):
    radN = 1
    for p in factor(N):
        radN *= p
    lhs = sum(Fraction(mu(r), r) for r in divisors(radN))
    assert lhs == Fraction(phi(N), N)

# Principal-coefficient identity.
for m in range(1, 101):
    lhs = sum(Fraction(mu(d) ** 2, phi(d)) for d in divisors(m))
    assert lhs == Fraction(m, phi(m))

# Finite instances of the positivity mechanism; delta > 1/2.
for N in (2, 6, 30, 210):
    for Q in (1, 5, 20):
        assert S(N, Q) >= Fraction(1, 2)

# Toy old-polynomial identities.
N, Q, r, ell = 30030, 20, 15, 23
m = 2 * r * ell
x = N // 2

def old_mean(N, Q, m):
    return sum(
        Fraction(mu(d) * c_d(d, N), phi(d))
        for d in range(1, Q + 1)
        if m % d == 0
    )

assert old_mean(N, Q, m) == mu(r)

n = 15
assert x / 2 < m * n <= x
assert (N - m * n) % (2 * r) == 0
assert not is_prime_power(N - m * n)
assert bstar(N, Q, m * n) == 0

print("finite exact-arithmetic fixture passed")
```
