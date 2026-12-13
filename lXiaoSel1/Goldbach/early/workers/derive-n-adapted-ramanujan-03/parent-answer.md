# Decision card

| Item | Decision |
|---|---|
| New comparator \(b_n^*\) | The mask and the restriction \((d,N)=1\) do normalize the coprime mean correctly. |
| Target (I) | **Proved for sufficiently large \(x\)**, using the standard divisor-weighted Bombieri–Vinogradov corollary at level \(x^{.49}<x^{1/2-\eta}\). |
| Target (P) | **Proved asymptotically and uniformly in even \(N\)**. The literal finite range of “all even \(N\)” is not certified here; no arithmetic was executed. |
| Target (II) | **Open.** Type I does not imply it. The exact missing statement is the arbitrary-coefficient bilinear estimate below. |
| Old unmasked polynomial | The corrected common-divisor construction is valid and gives the stated \(x/(\log x(\log\log x)^k)\) obstruction. |
| Effect on the new comparator | The old construction is killed exactly: \((mn,N)>1\), hence \(b_{mn}^*=0\), and also \(\Lambda(N-mn)=0\). It is not a falsifier for the new candidate. |
| Sufficient-region arithmetic | \(.49+.52=1.01>1\). This is compatible with the stated elementary implication, but signedness and the comparison-sequence envelope must be checked. |
| Growth caveat | One has \(|b_n^*|\ll \tau(N-n)^2(\log\log x)^2\), not a pure \(\tau^C\) bound. The implication must allow this fixed polyloglog loss, or it needs an additional argument. |
| Overall | A valid partial result is **(I)+(asymptotic P), with II open**. No \(G(1)\), \(G(a)\), or whole-paper acceptance follows. |

No execution or source fetch was performed.

---

## 1. Two Ramanujan-sum facts

For
\[
c_d(k)=\sum_{\substack{a\bmod d\\(a,d)=1}}e(ak/d),
\]
one has
\[
c_d(k)=\sum_{e\mid(d,k)}e\,\mu(d/e),\qquad |c_d(k)|\le \varphi(d).
\]

### Incomplete sums

For any interval \(K\), integers \(A,B\), and modulus \(d\),
\[
\sum_{n\in K}c_d(A-Bn)
=
|K|\begin{cases}
c_d(A),&d\mid B,\\
0,&d\nmid B,
\end{cases}
+O(d\log(2d)).
\tag{1}
\]

Indeed, after expanding \(c_d\), each incomplete geometric sum has denominator
\(d/\gcd(B,d)\). Reduction of units modulo a divisor is surjective, and
\[
\frac{d/\gcd(B,d)}{\varphi(d/\gcd(B,d))}\varphi(d)\le d,
\]
while the sum of reciprocal distances is \(O(\log d)\). The logarithmic factor is harmless here; a literal \(O(Q^2)\) claim should be read as \(O(Q^2\log Q)\) unless a sharper incomplete-sum lemma is supplied.

### Pointwise size of the new polynomial

For squarefree \(d=ef\), the divisor formula gives
\[
\mu(d)c_d(k)
=
\mu(e)\mu(f)^2e
\]
when \(e\mid k\), \((e,f)=1\). Consequently
\[
T_{N,Q}(k)
=
\sum_{\substack{e\mid k,\ e\le Q\\e\ {\rm squarefree},\ (e,N)=1}}
\mu(e)\frac e{\varphi(e)}
\sum_{\substack{f\le Q/e\\(f,eN)=1}}\frac{\mu^2(f)}{\varphi(f)}.
\tag{2}
\]
Since
\[
\sum_{f\le y}\frac{\mu^2(f)}{\varphi(f)}\ll\log(2y),
\qquad
\frac e{\varphi(e)}\le 2^{\omega(e)}\le \tau(k),
\]
we obtain
\[
|T_{N,Q}(k)|\ll \tau(k)^2\log(2Q).
\tag{3}
\]
The crude estimate
\[
|T_{N,Q}(k)|\le Q
\tag{4}
\]
also follows immediately from \(|c_d(k)|\le\varphi(d)\).

---

# 2. Proof of Target (I)

Let
\[
M=x^{.49}.
\]

We use the standard divisor-weighted Bombieri–Vinogradov consequence: for fixed \(C,A,\eta>0\),
\[
\sum_{q\le X^{1/2-\eta}}\tau(q)^C
\max_{(a,q)=1}\max_{y\le X}
\left|\psi(y;q,a)-\frac y{\varphi(q)}\right|
\ll_{C,A,\eta}\frac X{\log^A X}.
\tag{5}
\]
This is the divisor-weighted form of BV, obtained by the usual dyadic and divisor decomposition in its proof; it is not an assertion about individual moduli above the Siegel–Walfisz range. We use it only with \(q\le x^{.49}\).

## 2.1 Coprime \(m\): mean of \(b_{mn}^*\)

Suppose \((m,N)=1\). Then
\[
1_{(mn,N)=1}=1_{(n,N)=1}
=\sum_{\substack{r\mid\operatorname{rad}(N)\\r\mid n}}\mu(r).
\tag{6}
\]
There are exactly \(2^{\omega(N)}\) choices of \(r\). Since \((d,N)=1\), every such \(r\) is coprime to \(d\). Put \(n=rj\). The full-period mean in \(j\) is zero unless \(d\mid m\). If \(d\mid m\), then
\[
c_d(N-mrj)=c_d(N)=\mu(d),
\]
because \((d,N)=1\). Thus the outer \(\mu(d)\) gives \(\mu^2(d)\).

For an interval \(K\) of \(\ell\) integers, (1) therefore gives
\[
\sum_{n\in K}b_{mn}^*
=
\ell\sum_{\substack{d\le Q\\d\mid m}}\frac{\mu^2(d)}{\varphi(d)}
+
O\!\left(
\frac N{\varphi(N)}
2^{\omega(N)}
Q^2\log Q
\right).
\tag{7}
\]
The normalization is exact because
\[
\sum_{r\mid\operatorname{rad}(N)}\frac{\mu(r)}r
=
\prod_{p\mid N}\left(1-\frac1p\right)
=\frac{\varphi(N)}N.
\tag{8}
\]

Moreover,
\[
\frac N{\varphi(N)}2^{\omega(N)}=N^{o(1)}
\tag{9}
\]
uniformly in \(N\).

## 2.2 The divisor tail

For \((m,N)=1\),
\[
\frac m{\varphi(m)}
=
\sum_{d\mid m}\frac{\mu^2(d)}{\varphi(d)}.
\tag{10}
\]
Hence the omitted tail is nonnegative. Using
\[
\tau(de)^B\le \tau(d)^B\tau(e)^B
\]
and
\[
\sum_{e\le Y}\frac{\tau(e)^B}{e}\ll_B(\log 2Y)^{C_B},
\]
we get
\[
\begin{aligned}
&\sum_{m\le M}\tau(m)^B
\left|\sum_{\substack{d\mid m\\d>Q}}\frac{\mu^2(d)}{\varphi(d)}\right|\\
&\qquad\ll
\sum_{d>Q}\frac{\tau(d)^B}{d\varphi(d)}
\sum_{e\le M/d}\frac{\tau(e)^B}{e}
\ll_B
\frac{(\log x)^{C_B'}}Q.
\end{aligned}
\tag{11}
\]
Since the interval in \(n\) has at most \(x/m+1\) integers, the total tail contribution is
\[
\ll_B \frac{x(\log x)^{C_B'}}Q+x^{.49+o(1)}.
\tag{12}
\]

## 2.3 The \(\Lambda\)-sum

For \((m,N)=1\), the integers
\[
t=N-mn
\]
lie in
\[
x\le t<\frac{3x}{2}
\]
and satisfy \(t\equiv N\pmod m\), a reduced residue class. An interval in \(n\) becomes an interval in \(t\). Applying (5), with \(X=2x\), and taking differences of two endpoint estimates, gives
\[
\sum_{\substack{m\le M\\(m,N)=1}}\tau(m)^B
\max_J\left|
\sum_{\substack{x/2<mn\le x\\n\in J}}
\Lambda(N-mn)
-\frac m{\varphi(m)}\#\{n\in J:x/2<mn\le x\}
\right|
\ll \frac x{\log^A x}.
\tag{13}
\]
Endpoint conversion from the length in \(t\) to \(m\) times the number of \(n\)'s costs at most \(O(m/\varphi(m))\) per modulus. Its weighted total is
\[
\ll_B M^2(\log x)^{O_B(1)}
=x^{.98}(\log x)^{O_B(1)}
=o\!\left(\frac x{\log^B x}\right).
\tag{14}
\]

## 2.4 Non-coprime \(m\)

If \((m,N)>1\), then \(b_{mn}^*=0\). If
\[
\Lambda(N-mn)\ne0,
\]
write \(N-mn=q^a\). Every prime dividing \((m,N)\) must equal \(q\). Since
\[
N-mn\in[x,3x/2)
\]
has multiplicative width \(3/2<2\), there is at most one power \(q^a\) in this interval. Thus, for each \(m\), there is at most one contributing \(n\), and
\[
\sum_{\substack{m\le M\\(m,N)>1}}\tau(m)^B
\max_J\left|\sum_{\substack{x/2<mn\le x\\n\in J}}\Lambda(N-mn)\right|
\ll_B x^{.49}(\log x)^{O_B(1)}.
\tag{15}
\]

## 2.5 Conclusion for (I)

Combining (7), (12), (13), (14), and (15),
\[
\text{LHS(I)}
\ll
x^{.49+o(1)}Q^2\log^{O_B(1)}x
+\frac{x\log^{C_B'}x}{Q}
+\frac x{\log^A x}.
\tag{16}
\]
Choose \(A>B+10\), then choose the fixed \(L\) in \(Q=(\log x)^L\) larger than the divisor-tail constant \(C_B'\). This proves (I).

---

# 3. Proof of Target (P), asymptotically

Set
\[
U=\sum_{n\in I}\Lambda(n)T_{N,Q}(N-n).
\]
Expanding \(T\),
\[
U=
\sum_{\substack{d\le Q\\(d,N)=1}}\frac{\mu(d)}{\varphi(d)}
\sum_{n\in I}\Lambda(n)c_d(N-n).
\tag{17}
\]

Only squarefree \(d\) occur. Using
\[
c_d(N-n)=\sum_{e\mid d,\ e\mid N-n}e\,\mu(d/e),
\]
and \((d,N)=1\), each relevant residue class \(n\equiv N\pmod e\) is reduced. Siegel–Walfisz applies uniformly for \(e\le d\le Q=(\log x)^L\), giving
\[
\sum_{n\in I}\Lambda(n)c_d(N-n)
=
\frac{x}{2}
\sum_{e\mid d}\frac{e\,\mu(d/e)}{\varphi(e)}
+
O\!\left(d\tau(d)x e^{-c_L\sqrt{\log x}}\right).
\tag{18}
\]
For squarefree \(d\),
\[
\sum_{e\mid d}\frac{e\,\mu(d/e)}{\varphi(e)}
=\frac1{\varphi(d)}.
\tag{19}
\]
This follows multiplicatively from
\[
-1+\frac p{p-1}=\frac1{p-1}.
\]
Therefore
\[
U=\frac x2S_{N,Q}
+
O\!\left(xQ^2e^{-c_L\sqrt{\log x}}\right),
\tag{20}
\]
where
\[
S_{N,Q}
=
\sum_{\substack{d\le Q\\(d,N)=1}}\frac{\mu(d)}{\varphi(d)^2}.
\tag{21}
\]

## 3.1 Uniform positivity of \(S_{N,Q}\)

Because \(N\) is even, every prime dividing an admissible \(d\) is odd. For every negative squarefree term \(s\), remove its largest prime factor:
\[
s=tp,\qquad p>P^+(t).
\]
Then \(t\) is a positive squarefree term and
\[
\frac1{\varphi(s)^2}
=
\frac1{\varphi(t)^2}\frac1{(p-1)^2}.
\]
The total charge to a fixed positive \(t\) is at most
\[
\sum_{\substack{p\ {\rm odd}\\p>P^+(t)}}\frac1{(p-1)^2}
\le
\sum_{\substack{m\ge3\\m\ {\rm odd}}}\frac1{(m-1)^2}
=
\sum_{k\ge1}\frac1{(2k)^2}
=
\frac{\pi^2}{24}<1.
\tag{22}
\]
Hence
\[
S_{N,Q}
\ge
\left(1-\frac{\pi^2}{24}\right)
\sum_{\substack{d\le Q\\(d,N)=1\\\mu(d)=1}}\frac1{\varphi(d)^2}
\ge
1-\frac{\pi^2}{24}.
\tag{23}
\]
No infinite-series tail is used.

## 3.2 Removing the mask

If \(\Lambda(n)\ne0\) and \((n,N)>1\), then \(n=p^a\) for some \(p\mid N\). Since \(I=(N/4,N/2]\) has multiplicative width \(2\), each \(p\mid N\) contributes at most one exponent. Thus
\[
\sum_{\substack{n\in I\\\Lambda(n)\ne0\\(n,N)>1}}\Lambda(n)
\le \omega(N)\log N.
\tag{24}
\]
Using the crude bound \(|T_{N,Q}|\le Q\),
\[
\left|
\sum_{\substack{n\in I\\\Lambda(n)\ne0\\(n,N)>1}}
\Lambda(n)T_{N,Q}(N-n)
\right|
\ll Q\,\omega(N)\log N.
\tag{25}
\]

Therefore
\[
\sum_{n\in I}\Lambda(n)b_n^*
=
\frac N{\varphi(N)}
\left[
\frac x2S_{N,Q}
+
O\!\left(
xQ^2e^{-c_L\sqrt{\log x}}
+Q\omega(N)\log N
\right)
\right].
\tag{26}
\]
Since \(N/\varphi(N)\ge1\), (23) and (26) imply, for all sufficiently large even \(N\),
\[
\sum_{n\in I}\Lambda(n)b_n^*\ge c x
\]
for an absolute positive \(c\), for example any fixed
\[
c<\frac12\left(1-\frac{\pi^2}{24}\right)
\]
after increasing the threshold.

The asymptotic proof is uniform in \(N\). A literal certification for every even \(N\) would require checking the finite range below the ineffective Siegel–Walfisz threshold; that check was not executed.

---

# 4. Corrected old-polynomial construction

Let
\[
H_Q(k)=\sum_{d\le Q}\frac{\mu(d)c_d(k)}{\varphi(d)}
\]
denote the old unmasked polynomial. The following construction is valid for every fixed \(L>0\).

Choose
\[
N=\prod_{p\le y}p,\qquad x=N/2.
\]
Then \(\log x\sim y\). Choose an integer
\[
k>\max(L,1)
\]
and put \(z=Q^{1/k}\). Since \(L/k<1\), \(z=o(y)\). PNT supplies \(k\) distinct odd primes in a fixed multiplicative interval around \(z\), chosen so that their product satisfies
\[
\frac Q2<r<Q.
\]
Every prime factor of \(r\) is eventually \(\le y\), and every proper divisor of \(r\) is \(o(Q)\). There are
\[
\gg \frac{Q}{(\log y)^k}
\tag{27}
\]
such products, with unique factorization preventing multiplicity, and hence
\[
\sum_r\frac1r\gg\frac1{(\log y)^k}.
\tag{28}
\]

For each \(r\), choose primes
\[
\ell\in\left(\frac{x^{.24}}{2r},\frac{x^{.24}}r\right].
\]
Then
\[
m=2r\ell\in(x^{.24},2x^{.24}],
\]
which lies in the allowed Type II range and also below \(x^{.49}\). The factorizations are unique because \(\ell>Q>r\). PNT gives
\[
\sum_{\ell\in(u,2u]}\frac1\ell
=
\frac{\log2+o(1)}{\log u}
\gg\frac1{\log x},
\qquad
u=\frac{x^{.24}}{2r}.
\tag{29}
\]
Thus the correct reciprocal-prime estimate contains the \(1/\log Y\) factor.

Since \(\ell>Q\), any divisor \(d\le Q\) of \(m=2r\ell\) divides \(2r\). Also \(2r\mid N\). The full-period mean is therefore
\[
\begin{aligned}
h_Q(N,m)
&=
\sum_{\substack{d\le Q\\d\mid m}}
\frac{\mu(d)c_d(N)}{\varphi(d)}\\
&=
\sum_{\substack{d\mid 2r\\d\le Q}}\mu(d).
\end{aligned}
\tag{30}
\]
All divisors of \(2r\) except \(2r\) are eventually below \(Q\), while \(r<Q<2r\). Hence
\[
h_Q(N,m)
=
-\mu(2r)=\mu(r).
\tag{31}
\]
The incomplete-sum error is \(O(Q^2\log Q)\) per \(m\).

Moreover, \(2r\mid(m,N)\), so \(N-mn\) is divisible by at least two distinct primes and
\[
\Lambda(N-mn)=0.
\tag{32}
\]

For Type II, take
\[
\kappa_n=1,\qquad
\xi_{2r\ell}=\mu(r).
\]
These satisfy the allowed divisor bounds. The main term is
\[
\sum_{r,\ell}\#\left(\frac{x}{2m}<n\le\frac xm\right)
\gg
x\sum_r\frac1r\sum_\ell\frac1\ell
\gg
\frac{x}{\log x(\log y)^k}.
\tag{33}
\]
Endpoint rounding loses at most the number of pairs, and
\[
\#\{(r,\ell)\}
\ll
\frac{x^{.24}}{\log x(\log y)^k}.
\tag{34}
\]
The total polynomial error is
\[
O\!\left(
Q^2\log Q\,
\frac{x^{.24}}{\log x(\log y)^k}
\right),
\]
which is negligible. Thus the old polynomial has an obstruction
\[
\gg \frac{x}{\log x(\log\log x)^k},
\tag{35}
\]
and this exceeds \(x/\log^B x\) for every fixed \(B>1\). The same construction works for the old Type I target by taking the absolute value on the product interval.

For the new comparator, these same \(m\)'s satisfy
\[
b_{mn}^*=0
\]
because \(2\mid(m,N)\), while (32) gives \(\Lambda(N-mn)=0\). Hence
\[
w_{mn}^*=0
\]
exactly. The old obstruction does not transfer.

The other prior audit correction is also important: the bound
\[
|H_Q(k)|\le\sum_{d\le Q}\frac{\mu^2(d)}{\varphi(d)}
\]
does not follow from taking absolute values. The immediate valid bound is \(|H_Q(k)|\le Q\).

---

# 5. The exact remaining Type II estimate

The unresolved operator is
\[
\mathcal T_{N,Q}(\xi,\kappa)
:=
\frac N{\varphi(N)}
\sum_{\substack{(x/2)^{.24}<m\le x^{.76}\\x/2<mn\le x}}
\xi_m\kappa_n
1_{(mn,N)=1}T_{N,Q}(N-mn),
\tag{36}
\]
together with the corresponding standard bilinear estimate for
\(\Lambda(N-mn)\). One must prove, for every fixed requested log saving,
\[
\left|
\sum_{\substack{(x/2)^{.24}<m\le x^{.76}\\x/2<mn\le x}}
\xi_m\kappa_n w_{mn}^*
\right|
\ll \frac x{\log^B x}
\tag{37}
\]
for all
\[
|\xi_m|\le\tau(m)^B,\qquad
|\kappa_n|\le\tau(n)^B.
\]

Neither (I) nor Bombieri–Vinogradov at level \(x^{.49}\) supplies (37): the modulus range extends to \(x^{.76}\), and the coefficients are arbitrary factorized weights rather than an \(\ell^1\)-sum over small moduli.

---

# 6. Sufficient-region and growth audit

The numerical condition in the stated elementary Ford–Maynard/Vaughan implication is satisfied:
\[
\gamma+\nu=.49+.52=1.01>1.
\]
No optimal constants for nonnegative comparison sequences are needed. Since the implication is linear in the comparison sequence, the fact that \(b^*\) is signed is not by itself an obstruction; positivity is supplied by (P), not pointwise positivity.

The available pointwise envelope is, from (3),
\[
|b_n^*|
\ll
\frac N{\varphi(N)}
\tau(N-n)^2\log(2Q)
\ll_L
\tau(N-n)^2(\log\log x)^2.
\tag{38}
\]
Thus:

- if the elementary implication permits a fixed polylog or \(x^{o(1)}\) loss in the comparison envelope, this is acceptable;
- if it requires a strict bound \(|b_n^*|\ll\tau(n)^C\) with no logarithmic factor, (38) does not verify that hypothesis, and an additional argument is needed.

Accordingly, the correct conclusion is:

\[
\boxed{\text{(I) and asymptotic (P) hold; (II) remains open; no }G(1)\text{ claim follows.}}
\]
