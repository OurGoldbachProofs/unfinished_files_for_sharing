## Decision summary

The finite Ramanujan benchmark has an unconditional, uniformly positive local correlation with \(\Lambda(n)\). However, the proposed comparison sequence
\[
w_n=\Lambda(N-n)-H_Q(N-n)
\]
does **not** satisfy the stated Type I or Type II axioms uniformly in even \(N\).

The obstruction is explicit and unconditional: take
\[
N=2p^3,\qquad x=p^3
\]
for a large odd prime \(p\), and use the common divisor \(p\mid N\) as a Type I modulus and as the support of a Type II weight. Since \(p>Q=(\log x)^L\), the truncated \(H_Q\) cannot see the local factor at \(p\). This produces errors of order \(p^2=x^{2/3}\), much larger than \(x/\log^B x\).

Thus the positive benchmark calculation is valid partial work, but it does not prove \(G(1)\). No positivity of \(H_Q\), no Theorem 2.2 comparison input, and no abstract parity example is being used.

---

# 1. Local main term for \(\sum \Lambda(n)H_Q(N-n)\)

Put
\[
I=(x/2,x]\cap\mathbb Z,\qquad x=N/2,
\]
and
\[
S_Q(N)=\sum_{n\in I}\Lambda(n)H_Q(N-n).
\]
Expanding the finite sum gives
\[
S_Q(N)
=\sum_{d\le Q}\frac{\mu(d)}{\phi(d)}
 \sum_{n\in I}\Lambda(n)c_d(N-n).
\]

## 1.1 The short-modulus main term

For \(y\asymp x\), write
\[
A_d(y)=\sum_{n\le y}\Lambda(n)c_d(N-n).
\]
By residues,
\[
A_d(y)=\sum_{r\bmod d}c_d(N-r)\psi(y;d,r).
\]
For \((r,d)=1\), Siegel–Walfisz gives, uniformly for \(d\le(\log y)^A\),
\[
\psi(y;d,r)=\frac{y}{\phi(d)}
+O_A\!\left(y e^{-c_A\sqrt{\log y}}\right).
\]
The required Ramanujan identity is
\[
\sum_{\substack{r\bmod d\\(r,d)=1}}c_d(N-r)
=\mu(d)c_d(N).
\]
Indeed,
\[
\begin{aligned}
\sum_{r\bmod d}^{*}c_d(N-r)
&=\sum_{u\bmod d}^{*}e(uN/d)
  \sum_{r\bmod d}^{*}e(-ur/d) \\
&=\sum_{u\bmod d}^{*}e(uN/d)\mu(d)
=\mu(d)c_d(N).
\end{aligned}
\]

For non-coprime residues, a nonzero \(\Lambda(n)\) requires \(n=q^k\) with \(q\mid d\). Globally these terms are at most \(O(\sqrt y\log y)\), and in the present short-modulus setting one can do even better. Using \(|c_d|\le\phi(d)\), one obtains
\[
A_d(y)
=\frac{y\mu(d)c_d(N)}{\phi(d)}
+O_A\!\left(\phi(d)^2y e^{-c_A\sqrt{\log y}}\right)
+O\!\left(\phi(d)\sqrt y\log y\right).
\]
Taking the difference at the endpoints \(x\) and \(x/2\), then summing over \(d\le Q\), gives
\[
\boxed{
S_Q(N)
=\frac{x}{2}\sum_{d\le Q}
 \frac{\mu(d)^2c_d(N)}{\phi(d)^2}
+O_A\!\left(
xQ^2e^{-c_A\sqrt{\log x}}
+Q\sqrt x\log x
\right).
}
\]
Here \(A\) is chosen large enough that \(Q=(\log x)^L\le(\log x)^A\). The error is \(o(x)\), indeed \(o(x/\log^C x)\) for every fixed \(C\).

## 1.2 Exact local factors and signs

Only squarefree \(d\) contribute. For such \(d\),
\[
c_d(N)=\prod_{p\mid d}c_p(N),\qquad
c_p(N)=
\begin{cases}
p-1,&p\mid N,\\
-1,&p\nmid N.
\end{cases}
\]
Consequently
\[
\frac{\mu(d)^2c_d(N)}{\phi(d)^2}
=\prod_{p\mid d}
\begin{cases}
\dfrac1{p-1},&p\mid N,\\[1ex]
-\dfrac1{(p-1)^2},&p\nmid N.
\end{cases}
\]
Thus the finite local factor is
\[
C_Q(N):=\sum_{d\le Q}\frac{\mu(d)^2c_d(N)}{\phi(d)^2}.
\]

The corresponding infinite Euler product is
\[
\begin{aligned}
C_\infty(N)
&=\prod_{p\mid N}\left(1+\frac1{p-1}\right)
  \prod_{p\nmid N}\left(1-\frac1{(p-1)^2}\right)\\
&=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
  \prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}.
\end{aligned}
\]
This is the usual even-shift singular series. In particular,
\[
C_\infty(N)\ge
2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)>0
\]
for every even \(N\).

## 1.3 Uniform truncation

The series defining \(C_\infty(N)\) is absolutely convergent, but uniformity in \(N\) should be checked because the factors at primes dividing \(N\) are larger.

For squarefree \(d=rs\), where every prime of \(r\) divides \(N\) and \((s,N)=1\),
\[
\left|\frac{\mu(d)^2c_d(N)}{\phi(d)^2}\right|
=\frac1{\phi(r)\phi(s)^2}.
\]
Also
\[
\frac1{\phi(s)^2}\le \frac{\tau(s)^2}{s^2},
\]
and
\[
\sum_{s>Y}\frac{\tau(s)^2}{s^2}
\ll \frac{(\log(2Y))^3}{Y}.
\]
Therefore
\[
|C_Q(N)-C_\infty(N)|
\ll
\frac{(\log(2Q))^3}{Q}
\sum_{r\mid\operatorname{rad}(N)}\tau(r).
\]
But
\[
\sum_{r\mid\operatorname{rad}(N)}\tau(r)
=\prod_{p\mid N}\left(1+\frac2p\right)
\le \left(\frac N{\phi(N)}\right)^2
\ll(\log\log(3N))^2.
\]
Hence
\[
\boxed{
C_Q(N)=C_\infty(N)
+O\!\left(
\frac{(\log(2Q))^3(\log\log(3N))^2}{Q}
\right).
}
\]
For \(Q=(\log x)^L\), \(L>0\), this is \(o(1)\) uniformly in even \(N\). Thus, for sufficiently large \(x\),
\[
C_Q(N)\ge \prod_{p>2}\left(1-\frac1{(p-1)^2}\right)>0
\]
with an absolute implied threshold.

It follows that
\[
\boxed{
\sum_{x/2<n\le x}\Lambda(n)H_Q(N-n)\gg x
}
\]
with an absolute positive constant, uniformly for even \(N\).

This is an absolute lower bound; no uniform relative error against \(C_\infty(N)\) is needed or asserted.

For primorial-like \(N\), the primes dividing \(N\) only increase \(C_\infty(N)\). Their potentially larger absolute coefficients are already absorbed by the \(N/\phi(N)\ll\log\log N\) estimate. Thus primorial-like \(N\) creates no sign or truncation problem in this local calculation.

## 1.4 Prime powers in the physical correlation

In
\[
\sum_{x/2<n\le x}\Lambda(n)\Lambda(N-n),
\]
the contribution when either \(n\) or \(N-n\) is a proper prime power is
\[
\ll \sqrt N\,(\log N)^C
\]
for a small fixed \(C\), for instance \(C=2\). Indeed,
\[
\sum_{\substack{q^k\le X\\k\ge2}}\log q\ll \sqrt X,
\]
and the other von Mangoldt factor is at most \(\log N\).

Also,
\[
|H_Q(k)|\le \sum_{d\le Q}\frac{\mu^2(d)}{\phi(d)}
\ll\log Q,
\]
so the analogous prime-power replacement in the benchmark correlation costs at most another harmless \(\log Q\).

Conditionally, if the Ford–Maynard difference implication applied, then
\[
\sum_{x/2<n\le x}\Lambda(n)\Lambda(N-n)
=
\sum_{x/2<n\le x}\Lambda(n)H_Q(N-n)
+\sum_{x/2<n\le x}\Lambda(n)w_n
\]
would have a positive main term. The problem is that the axioms fail, as shown below.

---

# 2. Type I

## 2.1 Exact progression mean of \(H_Q\)

For arbitrary integers \(A,M\) and an interval \(J\), the sequence \(c_d(A-Mn)\) is periodic in \(n\) with period dividing \(d\). Its complete-period mean is
\[
\begin{aligned}
\frac1d\sum_{n\bmod d}c_d(A-Mn)
&=\sum_{u\bmod d}^{*}e(uA/d)
  \frac1d\sum_{n\bmod d}e(-uMn/d)\\
&=
\begin{cases}
c_d(A),&d\mid M,\\
0,&d\nmid M.
\end{cases}
\end{aligned}
\]
Therefore
\[
\boxed{
\sum_{n\in J}H_Q(A-Mn)
=
|J|\,h_Q(A,M)+O(Q^2),
}
\]
where
\[
h_Q(A,M)
=
\sum_{\substack{d\le Q\\d\mid M}}
\frac{\mu(d)c_d(A)}{\phi(d)}.
\]
The \(O(Q^2)\) is uniform in \(A,M,J\): for each \(d\), the incomplete-period error is \(O(d\phi(d))\), which becomes \(O(d)\) after division by \(\phi(d)\).

Without the cutoff, multiplicativity gives
\[
\begin{aligned}
h_\infty(A,M)
&=\prod_{p\mid M}
\left(1+\frac{\mu(p)c_p(A)}{\phi(p)}\right)\\
&=
\begin{cases}
\dfrac{M}{\phi(M)},&(A,M)=1,\\[1ex]
0,&(A,M)>1.
\end{cases}
\end{aligned}
\]
Indeed, the local factor is \(1+1/(p-1)=p/(p-1)\) if \(p\nmid A\), and \(1-1=0\) if \(p\mid A\).

This is precisely the local main term needed to match the prime progression.

## 2.2 The \(\Lambda(N-mn)\) progression

For fixed \(m\), the numbers
\[
N-mn
\]
form the residue class \(N\bmod m\), with spacing \(m\).

### Coprime case

If \((N,m)=1\), the Bombieri–Vinogradov theorem, in its maximum-over-moduli and maximum-over-endpoints form, gives
\[
\sum_{n\in J}\Lambda(N-mn)
=
\frac{m|J|}{\phi(m)}+\text{BV error}.
\]
There is no smoothness or well-factorability restriction on \(m\). The relevant modulus is \(m\le x^{49/100}\), strictly below half-powers. The standard divisor-weighted form gives, for every fixed \(A,B\),
\[
\sum_{\substack{m\le x^{49/100}\\(m,N)=1}}
\tau(m)^B
\max_J
\left|
\sum_{n\in J}\Lambda(N-mn)
-\frac{m|J|}{\phi(m)}
\right|
\ll_{A,B}\frac{x}{(\log x)^A}.
\]

### Common-divisor case

Let \(g=(N,m)>1\). If
\[
\Lambda(N-mn)\ne0,
\]
then
\[
N-mn=q^k
\]
for some prime \(q\mid g\). Thus there is no linear progression main term. For each \(q\mid g\), the weighted sum over powers \(q^k\) in the relevant interval is \(O(\log N)\), so
\[
\sum_{n\in J}\Lambda(N-mn)
\ll \omega(g)\log N\ll(\log N)^2.
\]
Summing this over \(m\le x^{49/100}\) with \(\tau(m)^B\) is \(O(x^{49/100}\log^C x)\), hence acceptable.

This is the correct common-divisor treatment: one does not insert a fake \(m/\phi(m)\) main term when \((N,m)>1\).

## 2.3 Coprime Type I is controllable

For \((N,m)=1\),
\[
h_Q(N,m)
=\sum_{\substack{d\mid m\\d\le Q}}\frac{\mu^2(d)}{\phi(d)}
=\frac m{\phi(m)}
-\sum_{\substack{d\mid m\\d>Q}}\frac{\mu^2(d)}{\phi(d)}.
\]
The main-term mismatch, multiplied by the maximum interval length \(O(x/m)\), contributes at most
\[
x\sum_{m\le x^{49/100}}
\frac{\tau(m)^B}{m}
\sum_{\substack{d\mid m\\d>Q}}\frac{\mu^2(d)}{\phi(d)}.
\]
Writing \(m=dr\) and using
\[
\tau(dr)^B\le\tau(d)^B\tau(r)^B,
\qquad
\sum_{r\le Y}\frac{\tau(r)^B}{r}\ll_B(\log(2Y))^{C_B},
\]
gives
\[
\begin{aligned}
&\ll_B
x(\log x)^{C_B}
\sum_{d>Q}\frac{\tau(d)^B}{d\phi(d)}\\
&\ll_B
x(\log x)^{C_B}
\sum_{d>Q}\frac{\tau(d)^{B+1}}{d^2}
\ll_B
\frac{x(\log x)^{C'_B}}{Q}.
\end{aligned}
\]
Thus choosing \(L\) larger than the required logarithmic exponent controls the cutoff tail.

The periodic \(H_Q\)-errors contribute
\[
\sum_{m\le x^{49/100}}\tau(m)^B O(Q^2)
\ll x^{49/100}Q^2(\log x)^{C_B}
\ll \frac{x}{(\log x)^A}.
\]

Therefore the coprime part of Type I is proved using standard weighted Bombieri–Vinogradov, with the cutoff loss absorbed by choosing \(L\) sufficiently large.

## 2.4 Common-divisor truncation and an explicit Type I failure

If \(p\mid(A,M)\), the local factor at \(p\) is \(-1\). Pairing squarefree divisors \(d\) not containing \(p\) with \(pd\) gives the exact identity
\[
\boxed{
h_Q(A,M)
=
\sum_{\substack{Q/p<d\le Q\\d\mid M\\p\nmid d}}
\frac{\mu(d)c_d(A)}{\phi(d)}.
}
\]
Thus a common prime \(p>Q\) is invisible to \(H_Q\), and the divisor \(d=1\) remains unpaired.

Take
\[
N=2p^3,\qquad x=p^3,
\]
where \(p\) is a large odd prime. Then
\[
Q=(\log p^3)^L<p
\]
for sufficiently large \(p\). Set \(m=p\). Since
\[
p\le x^{49/100}=p^{147/100},
\]
this is an allowed Type I modulus.

The allowed interval is
\[
\frac{x}{2p}<n\le\frac{x}{p},
\qquad\text{i.e.}\qquad
\frac{p^2}{2}<n\le p^2.
\]
For these \(n\),
\[
N-pn=p(2p^2-n)\in[p^3,3p^3/2).
\]
If this is a prime power, its base prime must be \(p\). The only power of \(p\) in this interval is \(p^3\), occurring at \(n=p^2\). Hence
\[
\sum_{p^2/2<n\le p^2}\Lambda(2p^3-pn)=\log p.
\]

On the other hand, the only divisor of \(m=p\) not exceeding \(Q\) is \(1\), so
\[
h_Q(2p^3,p)=1.
\]
The progression lemma gives
\[
\sum_{p^2/2<n\le p^2}H_Q(2p^3-pn)
=
\frac{p^2}{2}+O(Q^2).
\]
Consequently,
\[
\sum_{p^2/2<n\le p^2}w_{pn}
=
-\frac{p^2}{2}+O(Q^2+\log p).
\]
Thus the Type I left-hand side is at least
\[
2^B\left(\frac{p^2}{2}-O(Q^2+\log p)\right)\gg p^2,
\]
whereas
\[
\frac{x}{(\log x)^B}=\frac{p^3}{(\log p^3)^B}=o(p^2).
\]
Therefore:

\[
\boxed{\text{The proposed }w_n\text{ fails Type I uniformly in even }N.}
\]

This failure is unconditional and uses no prime-distribution theorem beyond the elementary prime-power support of \(\Lambda\).

## 2.5 Why \(b_n=1\) or a fixed \(W\)-trick does not fix the issue

A comparator \(b_n=1\) already fails for a small coprime modulus. For example, if \(3\nmid N\), then along \(N-3n\) the prime progression has mean \(3/2\), while the constant sequence has mean \(1\). If \(3\mid N\), the prime progression has no linear main term while the constant sequence still has mean \(1\).

A fixed \(W\)-trick can repair a finite set of local factors, but uniformity requires handling every modulus \(m\le x^\gamma\), including moduli having a prime factor not in \(W\), and common prime factors of \(N\) larger than the truncation. The \(N=2p^3\) example is exactly such a failure.

---

# 3. Type II

## 3.1 Exact factorization of \(H_Q\)

For squarefree \(d\), let \(g=(d,k)\) and write \(d=ge\). Then
\[
c_d(k)=\mu(e)\phi(g),
\]
and hence
\[
\frac{\mu(d)c_d(k)}{\phi(d)}
=
\frac{\mu(g)}{\phi(e)}.
\]
Therefore
\[
\boxed{
H_Q(k)
=
\sum_{\substack{g\mid k\\g\text{ squarefree}\\g\le Q}}
\mu(g)
\sum_{\substack{e\le Q/g\\(e,k)=1}}
\frac{\mu^2(e)}{\phi(e)}.
}
\]
This is exact. It also makes clear that \(H_Q\) is not being assumed nonnegative: the outer \(\mu(g)\) terms have signs.

Equivalently, the Fourier form is
\[
H_Q(k)
=
\sum_{d\le Q}\frac{\mu(d)}{\phi(d)}
\sum_{u\bmod d}^{*}e(uk/d).
\]
For \(k=N-mn\), this introduces
\[
e(uN/d)e(-umn/d).
\]
The phase \(e(-umn/d)\) is not separable into independent functions of \(m\) and \(n\). Likewise, in the divisor factorization, the condition \((e,N-mn)=1\) couples \(m\) and \(n\). Thus there is no exact reduction to two independent one-variable estimates.

## 3.2 The exact residual operator norm

Define
\[
\mathcal R_{N,Q}(\xi,\kappa)
=
\sum_{(x/2)^\theta<m\le x^{\theta+\nu}}
\sum_{\substack{x/2<mn\le x}}
\xi_m\kappa_n
\bigl(\Lambda(N-mn)-H_Q(N-mn)\bigr).
\]
The weighted norms relevant to the axiom are
\[
\|\xi\|_{\tau,B}
=
\sup_m\frac{|\xi_m|}{\tau(m)^B},
\qquad
\|\kappa\|_{\tau,B}
=
\sup_n\frac{|\kappa_n|}{\tau(n)^B}.
\]
The exact all-quantifier Type II assertion is
\[
\boxed{
\|\mathcal R_{N,Q}\|_{\tau,B}
:=
\sup_{\substack{\|\xi\|_{\tau,B}\le1\\
\|\kappa\|_{\tau,B}\le1}}
|\mathcal R_{N,Q}(\xi,\kappa)|
\le \frac{x}{(\log x)^B}.
}
\]
Equivalently, after expanding \(H_Q\),
\[
\begin{aligned}
\mathcal R_{N,Q}(\xi,\kappa)
&=
\sum_{m,n}\xi_m\kappa_n\Lambda(N-mn)\\
&\quad-
\sum_{d\le Q}\frac{\mu(d)}{\phi(d)}
\sum_{u\bmod d}^{*}e(uN/d)
\sum_{m,n}\xi_m\kappa_n e(-umn/d),
\end{aligned}
\]
with the same Type II ranges. This is the residual two-variable operator that would have to be bounded; an exponent of distribution alone is not a substitute for this weighted operator norm.

## 3.3 Why the cited dispersion results do not apply directly

The cited results have substantially different hypotheses:

- Lichtman’s exponent
  \[
  \frac{5-7/32}{8}=\frac{153}{256}\approx0.597656
  \]
  is stated for triply well-factorable modulus weights and the other conditions of that theorem.
- Pascadi’s \(5/8\) result is for triply well-factorable weights, and the \(3/5\) result is tied to a specific upper linear sieve, with constants depending on the fixed shift parameter.

The present Type II axiom allows arbitrary two-variable complex weights
\[
|\xi_m|\le\tau(m)^B,\qquad |\kappa_n|\le\tau(n)^B.
\]
They need not be well-factorable or arise from a sieve. Moreover:

- For fixed \(m\), \(N-mn\) is a progression modulo \(m\), with residue \(N\bmod m\).
- As \(m\) varies, this is not a single fixed-modulus problem.
- The shift \(N\) is fixed, but it is not a freely chosen residue parameter attached to a fixed modulus.
- The signs of \(\xi_m\kappa_n\) must be preserved. The Fourier expansion above cannot be replaced by termwise absolute values.

Thus neither cited theorem supplies the stated all-sequence Type II estimate. For this particular benchmark, however, no optimization of a dispersion exponent is necessary: Type II is directly false.

## 3.4 An unconditional Type II falsifier

Again take
\[
N=2p^3,\qquad x=p^3.
\]
Choose
\[
\xi_m=\mathbf 1_{\{m=p\}},\qquad \kappa_n=1.
\]
These are allowed weights, with
\[
\|\xi\|_{\tau,B}\le1,\qquad \|\kappa\|_{\tau,B}\le1.
\]

The Type II modulus range is
\[
(x/2)^{24/100}<m\le x^{76/100},
\]
or
\[
p^{72/100}2^{-24/100}<m\le p^{228/100}.
\]
Thus \(m=p\) lies strictly inside the range. The product condition gives exactly
\[
\frac{p^2}{2}<n\le p^2.
\]
As above,
\[
\sum_{p^2/2<n\le p^2}\Lambda(2p^3-pn)=\log p
\]
and
\[
\sum_{p^2/2<n\le p^2}H_Q(2p^3-pn)
=
\frac{p^2}{2}+O(Q^2).
\]
Therefore
\[
\boxed{
\mathcal R_{2p^3,Q}(\mathbf 1_{\{m=p\}},1)
=
-\frac{p^2}{2}
+O\!\left(Q^2+\log p\right).
}
\]
Since
\[
p^2\asymp x^{2/3}\gg \frac{x}{(\log x)^B},
\]
this violates Type II.

This is a direct common-factor/local-mask obstruction. It uses positive real weights, so there is no issue of taking absolute values or losing signs. It is stronger and cheaper than a primitive-character test.

---

# Quantitative decision card

| Component | Status | Quantitative statement |
|---|---|---|
| Local benchmark correlation | **Proved** | \(\displaystyle \sum_{x/2<n\le x}\Lambda(n)H_Q(N-n)=\frac x2 C_Q(N)+o(x)\) |
| Uniform positivity | **Proved** | \(C_Q(N)\ge c_0>0\) uniformly for even \(N\), for fixed \(L>0\) |
| Singular-series truncation | **Proved** | \(\displaystyle |C_Q-C_\infty|\ll \frac{(\log Q)^3(\log\log N)^2}{Q}\) |
| Prime-power removal in \(\Lambda(n)\Lambda(N-n)\) | **Proved** | \(O(\sqrt N(\log N)^C)\) |
| Type I, coprime moduli | **Proved modulo standard weighted BV** | cutoff loss \(O(x(\log x)^C/Q)\), periodic error \(O(x^{.49}Q^2\log^C x)\) |
| Type I, common divisors | **Fails for the benchmark** | \(N=2p^3,\ m=p\) gives \(\asymp p^2=x^{2/3}\) |
| Type II | **Fails for the benchmark** | \(\xi=\mathbf1_{m=p},\ \kappa=1\) gives \(-\frac12p^2+O(Q^2)\) |
| Literature dispersion input | **Not applicable** | arbitrary two-factor weights are outside the stated hypotheses |
| \(G(1)\) | **Not proved** | the required Type I/II interface is false for this \(H_Q\) |

## Proof dependencies

1. **Siegel–Walfisz** for moduli \(d\le(\log x)^L\), used only in the local benchmark calculation.
2. **Standard divisor-weighted Bombieri–Vinogradov** for the coprime Type I part. The strict exponent \(49/100<1/2\) avoids any boundary issue.
3. Elementary divisor-sum estimates and Mertens-type bounds.
4. No use of Lichtman or Pascadi in the final decision, because the concrete benchmark is directly falsified.
5. No use of Ford–Maynard Theorem 2.1 or Theorem 2.2, and no use of positive-sequence comparison axioms.
6. The Ford–Maynard Vaughan implication is only a conditional interface; it cannot be invoked here because the axioms fail.

The integers \(N=2p^3\) are not being presented as exceptional Goldbach or shifted-prime integers. They are ordinary even integers on which this particular truncated comparison sequence fails. The abstract parity counterexample and this concrete benchmark failure are logically separate.
