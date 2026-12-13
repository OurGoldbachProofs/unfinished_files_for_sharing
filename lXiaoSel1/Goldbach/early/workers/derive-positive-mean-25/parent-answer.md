## Decision abstract

**Conditional affirmative.** Using the stated coefficientwise bound \(\sup_q|\rho_N(q)|\le1\), the positive-product implication holds for the same \(\rho_N\), including \(J=0\). The exact coprime mean creates a signed correction, but physical prime labels make it \(O(N^{-a_*}\log N\,X_W)=o(N/\log^2N)\); it is not discarded. For fixed \(b\), a power trim and one symmetric Euler-smooth two-prime majorant cover the remaining tube. Half its labelled mass counts off-diagonal ordered factorizations once; the equal-prime diagonal is retained separately. PNT gives mass \(\log(1/b)\), and the small-\(y\) tube contributes \(O(\eta)\). No distribution proof or new numerical \(G(a)\) is claimed.

---

# 1. Conditional positive-product transference

Put
\[
\theta=\frac{599}{1000},\qquad Q=N^\theta,\qquad z=N^{19/96}.
\]

Throughout, sums such as \(X_W\) and congruence sums are over labelled prime tuples, exactly as in the hypothesis.

## 1.1 Two elementary bounds

### Ordered prime-factor labels

If
\[
m=\prod_j\ell_j^{e_j},\qquad \sum_j e_j=k,
\]
then the number of ordered \(k\)-tuples of primes with product \(m\) is
\[
\frac{k!}{\prod_j e_j!}\le k!.
\]
Thus an integer has at most \(k!\) ordered labelled representations by exactly \(k\) primes. For \(k\le k_*\), this is bounded by a constant depending only on \(k_*\). The unit \(1\) is not a prime label; it occurs only as the empty product.

Consequently, if \(0\le W_N\le C\) and all tuple products are \(O(N)\), then
\[
X_W\ll_{C,k_*}N. \tag{1}
\]

### Local absolute mass of the physical coefficient

For every prime \(\ell\),
\[
\begin{aligned}
V_N(\ell)
&:=\sum_{\substack{q<Q\\ \ell\mid q}} \frac{|\rho_N(q)|}{\varphi(q)}\\
&\le
\frac1{\ell-1}
\sum_{d<Q/\ell}\frac1{\varphi(d)}. \tag{2}
\end{aligned}
\]
Here squarefreeness gives \(q=\ell d\), \((\ell,d)=1\), and
\[
\varphi(q)=(\ell-1)\varphi(d).
\]
The restrictions \((q,N)=1\) and squarefreeness were only dropped to enlarge the sum.

The elementary estimate
\[
\sum_{d\le x}\frac1{\varphi(d)}\ll \log(2x)
\]
follows from
\[
\frac n{\varphi(n)}
 =\sum_{d\mid n}\frac{\mu^2(d)}{\varphi(d)}.
\]
Indeed,
\[
\sum_{n\le x}\frac1{\varphi(n)}
=
\sum_{d\le x}\frac{\mu^2(d)}{d\varphi(d)}
 H_{\lfloor x/d\rfloor},
\]
and
\[
\sum_{d\ge1}\frac{\mu^2(d)}{d\varphi(d)}
=\prod_p\left(1+\frac1{p(p-1)}\right)<\infty.
\]
Therefore
\[
V_N(\ell)\ll\frac{\log N}{\ell-1}. \tag{3}
\]
In particular, uniformly over physical primes \(\ell\ge cN^{a_*}\),
\[
V_N(\ell)\ll_{c,a_*}\frac{\log N}{N^{a_*}}. \tag{4}
\]
This is only a local absolute bound; no global absolute variation of \(\rho_N\) is assumed.

## 1.2 Exact coprime correction

Let
\[
D_q:=X_W-X_W^{(q)}
=\sum_{\substack{\mathbf p\\(\prod_i p_i,q)>1}}W_N(\mathbf p)\ge0.
\]
Then the exact principal term is
\[
\sum_q\frac{\rho_N(q)}{\varphi(q)}X_W^{(q)}
=
X_WS_N-
\sum_q\frac{\rho_N(q)}{\varphi(q)}D_q. \tag{5}
\]

The second term cannot simply be discarded. For example, take
\[
\rho(1)=1,\qquad \rho(\ell)=-1,
\]
and all other coefficients zero. Then
\[
R(n)=
\begin{cases}
0,&\ell\mid n,\\
1,&\ell\nmid n,
\end{cases}
\]
so \(R\ge0\). If \(D_\ell>0\), then
\[
\sum_q\frac{\rho(q)}{\varphi(q)}X_W^{(q)}
=
X_W\left(1-\frac1{\ell-1}\right)
+\frac{D_\ell}{\ell-1},
\]
which is strictly larger than \(X_WS_N\). The deficit has the wrong sign for negative coefficients.

Instead, use positivity of \(W_N\):
\[
D_q
\le
\sum_{\ell\mid q}
\sum_{\substack{\mathbf p\\ \ell\mid\prod_i p_i}}W_N(\mathbf p).
\]
Hence
\[
\left|
\sum_q\frac{\rho_N(q)}{\varphi(q)}D_q
\right|
\le
\sum_\ell V_N(\ell)X_{W,\ell}, \tag{6}
\]
where \(X_{W,\ell}\) denotes the weighted sum over tuples whose product is divisible by \(\ell\).

A tuple with at most \(k_*\) prime labels has at most \(k_*\) distinct prime divisors. Therefore
\[
\sum_\ell X_{W,\ell}\le k_*X_W. \tag{7}
\]
Moreover, a prime dividing a tuple product is one of its physical labels, so it is at least \(cN^{a_*}\). From (4),
\[
\left|
\sum_q\frac{\rho_N(q)}{\varphi(q)}D_q
\right|
\ll_{c,a_*,k_*}
N^{-a_*}\log N\,X_W. \tag{8}
\]
By (1), this is
\[
O(N^{1-a_*}\log N)=o\!\left(\frac{N}{\log^2N}\right). \tag{9}
\]

## 1.3 Sieve transfer and exceptional complements

Let
\[
T_W:=\sum_{\mathbf p}W_N(\mathbf p)\,
R_N\!\left(N-\prod_i p_i\right),
\]
where the sum includes every tuple in the support of \(W_N\), including products \(m=N\) or \(m>N\), if present.

For a prime \(p=N-m\ge z\) with \(p\nmid N\), the prime \(p\) avoids every sieve prime \(<z\) not dividing \(N\). Thus
\[
R_N(p)\ge1.
\]
There are two exceptional classes:

1. \(p<z\). For each such \(p\), the integer \(m=N-p\) has at most \(k_*!\) ordered labelled prime representations. Hence
   \[
   E_z\ll_{C,k_*} \pi(z)\ll N^{19/96}
   =o\!\left(\frac N{\log^2N}\right). \tag{10}
   \]

2. \(p\mid N\). The number of distinct prime divisors of \(N\) is at most
   \[
   \frac{\log N}{\log2}.
   \]
   Again using the bounded representation count,
   \[
   E_N\ll_{C,k_*}\log N
   =o\!\left(\frac N{\log^2N}\right). \tag{11}
   \]

Because \(R_N\ge0\) also at \(0\) and at negative integers, every outer-approximation tuple with \(m=N\) or \(m>N\) contributes nonnegatively to \(T_W\). Therefore
\[
\sum_{\substack{\mathbf p\\m<N\\N-m\ {\rm prime}}}W_N(\mathbf p)
\le T_W+E_z+E_N. \tag{12}
\]

Interchanging the finite sums gives
\[
T_W
=
\sum_q\rho_N(q)
\sum_{m\equiv N\pmod q}W_N.
\]
The additional distribution hypothesis therefore yields, for any fixed \(A\),
\[
T_W
=
\sum_q\frac{\rho_N(q)}{\varphi(q)}X_W^{(q)}
+O_{A,W}\!\left(\frac N{\log^A N}\right). \tag{13}
\]
Using (5), (8), and choosing, say, \(A=3\),
\[
T_W
\le
X_WS_N+
O\!\left(N^{-a_*}\log N\,X_W\right)
+O_W\!\left(\frac N{\log^3N}\right). \tag{14}
\]

Now
\[
S_N\le (K+o(1))\frac{C_N}{\log N},
\]
and
\[
H_N=C_N\frac N{\log^2N}\ge C_2\frac N{\log^2N}.
\]
Thus all error terms in (14), together with (10)–(11), are \(o(H_N)\). For the main term,
\[
\frac{X_WC_N/\log N}{H_N}
=\frac{X_W\log N}{N}.
\]
Consequently,
\[
\boxed{
\limsup_{N\to\infty}
\frac1{H_N}
\sum_{\substack{m<N\\N-m\ {\rm prime}}}W_N(m)
\le
K\limsup_{N\to\infty}\frac{X_W\log N}{N}.
} \tag{15}
\]
If the right-hand limsup is at most \(J\), this gives \(KJ\).

For \(J=0\), nonnegativity of \(W_N\) implies
\[
\frac{X_W\log N}{N}\longrightarrow0,
\]
so the same proof gives a zero limsup without any multiplication-by-zero subtlety.

### Precision and order

Fix the approximation precision first, thereby fixing one coefficient \(\rho_N\). The constants in the distribution estimate may depend on that precision and on the fixed weight family. Then let \(N\to\infty\) through all even integers. If precision \(P\) gives \(K+\varepsilon_P\) in place of \(K\), first obtain
\[
(K+\varepsilon_P)J
\]
after the \(N\)-limsup, and only then send \(P\to\infty\). One may not choose a precision depending on \(N\) unless uniform licenses are separately supplied.

---

# 2. The ordered bad-semiprime consumer

Fix
\[
\frac12<b<1,\qquad
\beta=\frac b{1+b}.
\]
In this section write the larger semiprime factor as \(u\) to avoid confusing it with a sieve divisor \(q\). Thus \(N-p=ru\), with primes \(r\le u\).

## 2.1 Power trim and physical-medium coverage

Fix \(0<\kappa_0<1\). If
\[
ru<2N^{1-\kappa_0},
\]
then, ignoring primality and the prime complement,
\[
\#\{r\le u:ru\le X\}
\le
\sum_{r\le\sqrt X}\frac Xr
\ll X\log X.
\]
With \(X=2N^{1-\kappa_0}\), this is
\[
O\!\left(N^{1-\kappa_0}\log N\right)
=o\!\left(\frac N{\log^2N}\right)
=o(H_N). \tag{16}
\]

It remains to consider
\[
ru\ge2N^{1-\kappa_0}.
\]
Set
\[
L=\log N,\qquad
t=\frac{\log r}{L},\qquad
s=\frac{\log u}{L},\qquad
y=\frac{ru}{N},\qquad
v=t+s-1=\frac{\log y}{L}.
\]
The ordering and imbalance conditions give
\[
t\le \frac{1+v}{2},
\qquad
t>\beta(1+v). \tag{17}
\]
Indeed, \(r\le u\) gives \(r^2\le ru=Ny\), while
\[
r>u^b
\iff t>b(1+v-t)
\iff t>\beta(1+v).
\]

Since \(y\ge2N^{-\kappa_0}\),
\[
t>\beta(1-\kappa_0)+O(1/L).
\]
Also \(u\ge r\). Hence both semiprime factors have a fixed positive power of \(N\) as their lower bound. This is the required physical-medium coverage.

## 2.2 One admissible symmetric smooth majorant

Let
\[
\mathcal W_b
=
\{(t,s):\min(t,s)>b\max(t,s)\}.
\]
Choose a symmetric smooth compactly supported function
\[
0\le\Gamma_\varepsilon(t,s)\le1
\]
which equals \(1\) on \(\mathcal W_b\), and whose support lies in a slightly enlarged symmetric wedge
\[
\min(t,s)\ge (b-\varepsilon)\max(t,s).
\]
Choose also:

- a smooth \(\psi_\tau(v)\) with
  \[
  \psi_\tau(v)=1\quad(v\ge-\kappa_0),\qquad
  \psi_\tau(v)=0\quad(v\le-\kappa_0-\tau);
  \]
- a smooth fixed-\(y\) cutoff \(\chi_\tau(y)\) with
  \[
  \chi_\tau(y)=1\quad(0<y\le1),\qquad
  \chi_\tau(y)=0\quad(y\ge1+\tau).
  \]

Define the labelled two-prime weight
\[
F_N(r,u)
=
\psi_\tau(t+s-1)\,
\Gamma_\varepsilon(t,s)\,
\chi_\tau\!\left(N^{t+s-1}\right). \tag{18}
\]
It is positive and symmetric.

This is admissible:

1. Its product support satisfies
   \[
   ru\le(1+\tau)N=O(N).
   \]

2. On its support, choose \(\tau<1-\kappa_0\). If
   \(\alpha=b-\varepsilon>0\), then the enlarged wedge and
   \(t+s\ge1-\kappa_0-\tau\) imply
   \[
   \min(t,s)
   \ge
   \frac{\alpha}{1+\alpha}(1-\kappa_0-\tau)>0.
   \]
   Thus both labels are physical primes.

3. In Euler variables, \(\psi_\tau\) and \(\Gamma_\varepsilon\) have fixed derivatives. For the last factor,
   \[
   \frac{d^j}{dv^j}\chi_\tau(N^v)
   =
   (\log N)^jN^{jv}\chi_\tau^{(j)}(N^v),
   \]
   and the derivative is nonzero only in the fixed multiplicative strip \(1\le y\le1+\tau\). Hence all mixed Euler derivatives are bounded by fixed powers of \(\log N\).

Thus (18) is one member of the permitted finite smooth family, including the part where \(y\to0\) polynomially.

For every ordered off-diagonal pair satisfying the problem’s conditions, both labels \((r,u)\) and \((u,r)\) have \(F_N=1\). Therefore
\[
W_N:=\frac12F_N \tag{19}
\]
counts an off-diagonal ordered factorization exactly once after summing over the two labels.

The equal-prime diagonal is not discarded. If \(r=u\), then \(r^2<N\), so its total contribution is at most
\[
\pi(\sqrt N)\le\sqrt N=o(H_N). \tag{20}
\]
No dummy unit factor is introduced: the weight is on exactly two actual prime labels.

## 2.3 PNT mass and the small-\(y\) tube

On a fixed strip
\[
\eta\le y\le C,
\]
two-dimensional partial summation from the PNT gives
\[
\begin{aligned}
\sum_{r,u\ {\rm prime}}
F_N(r,u)\mathbf 1_{\eta\le ru/N\le C}
&=
\frac N{L}
\int_\eta^C\int
F_N\!\left(
t,1+\frac{\log y}{L}-t,y
\right)\\
&\qquad\qquad\times
\frac{dt\,dy}
{t\left(1+\frac{\log y}{L}-t\right)}
+o\!\left(\frac N{L}\right). \tag{21}
\end{aligned}
\]
This follows by using
\[
\frac{dr\,du}{\log r\,\log u}
\]
and changing variables
\[
r=N^t,\qquad u=N^s,\qquad
y=N^{t+s-1}.
\]
For fixed \(y\), the denominator tends to \(t(1-t)\), giving the stated labelled limiting density
\[
\frac{dt\,dy}{t(1-t)}. \tag{22}
\]

The part \(y<\eta\) must not simply be counted and then inserted into the prime-complement count, since
\[
\frac{\eta N/\log N}{N/\log^2N}
=\eta\log N.
\]
Instead, the smooth weight itself is passed through the sieve.

On the support of \(F_N\), both prime factors are at least \(N^a\) for some fixed \(a>0\). Splitting ordered labels according to \(r\le u\), the number of possible labels with \(ru<\eta N\) is at most
\[
2\sum_{\substack{N^a\le r\le\sqrt{\eta N}\\r\ {\rm prime}}}
\pi\!\left(\frac{\eta N}{r}\right).
\]
Using \(\pi(x)\ll x/\log x\) and partial summation over prime \(r\), this is
\[
\ll
\eta N
\int_{aL}^{L/2+O(1)}
\frac{du}{u(L-u)}
\ll_{a,\kappa_0,b}
\frac{\eta N}{L}. \tag{23}
\]
Thus the small-\(y\) weighted mass satisfies
\[
\sum_{ru<\eta N}F_N(r,u)
\ll_{b,\kappa_0,\varepsilon,\tau}
\eta\frac N{\log N}. \tag{24}
\]
Applying the positive-product implication to this same weight pays the tail with no extra logarithm.

Taking \(N\to\infty\) in (21), using \(\psi_\tau=1\) for every fixed positive \(y\), gives
\[
\begin{aligned}
\limsup\frac{\log N}{N}X_{F_N/2}
&\le
O(\eta)
+\frac12
\left(\int_0^\infty\chi_\tau(y)\,dy\right)
\int_0^1
\frac{\Gamma_\varepsilon(t,1-t)}{t(1-t)}\,dt. \tag{25}
\end{aligned}
\]
Since \(\chi_\tau=1\) on \((0,1]\) and vanishes after \(1+\tau\),
\[
\int_0^\infty\chi_\tau(y)\,dy\le1+\tau. \tag{26}
\]
By symmetry, the limiting integral of \(\Gamma_\varepsilon\) is twice the ordered integral. As \(\varepsilon\downarrow0\),
\[
\begin{aligned}
\frac12\int_0^1
\frac{\Gamma_\varepsilon(t,1-t)}{t(1-t)}\,dt
&\longrightarrow
\int_\beta^{1/2}\frac{dt}{t(1-t)}\\
&=
\left[\log\frac{t}{1-t}\right]_\beta^{1/2}\\
&=
\log\frac{1-\beta}{\beta}
=\log\frac1b. \tag{27}
\end{aligned}
\]
Therefore one may choose the fixed smoothing parameters so that
\[
\limsup_{N\to\infty}
\frac{X_{F_N/2}\log N}{N}
\le
\log\frac1b+\varepsilon_0. \tag{28}
\]

## 2.4 Consumption

After the power trim, every off-diagonal ordered representation is majorized by the weighted labelled prime-complement sum for \(F_N/2\). The diagonal is bounded by (20). Hence, by (15),
\[
\limsup_{N\to\infty}\frac{B_b(N)}{H_N}
\le
K\left(\log\frac1b+\varepsilon_0\right).
\]
Letting the smoothing parameter \(\varepsilon_0\downarrow0\) gives
\[
\boxed{
\limsup_{\substack{N\to\infty\\N\ {\rm even}}}
\frac{B_b(N)}{H_N}
\le
K\log\frac1b.
} \tag{29}
\]

This uses only the conditional positive-product implication, unconditional PNT, and elementary prime upper bounds. It assumes neither the asserted ordered semiprime bound nor any lower Chen count.

---

# 3. Logical status and self-audit

- **Signs:** The coprime deficit is not dropped. Equation (5) exposes its sign, and (8) controls it absolutely using only local coefficient mass. Positivity of \(R_N\) at negative arguments makes outer products \(m>N\) harmless.

- **\(1/\varphi(q)\):** The local estimate uses the exact squarefree factorization
  \[
  \varphi(\ell d)=(\ell-1)\varphi(d).
  \]
  No replacement by \(1/q\) occurs.

- **\(C_N\):** It appears only in the principal sieve mean. The normalization cancels it exactly. The lower bound \(C_N\ge C_2\) is used only to show that absolute errors are \(o(H_N)\).

- **Labels:** All means and congruence sums are over labelled tuples. The representation count is at most \(k!\). The semiprime weight is on two actual prime labels; \(1\) is not inserted as a factor.

- **Ordering:** A symmetric labelled weight is divided by two, so off-diagonal factorizations are counted once. The equal-prime diagonal is explicitly retained and separately bounded. There is no factor-two loss.

- **Tail:** Products below \(2N^{1-\kappa_0}\) are removed by a power count. Above it, both factors have fixed positive exponent. The remaining \(y\to0\) tube is covered by the Euler-smooth cutoff \(\psi_\tau\), and its weighted mass is \(O(\eta N/\log N)\). It is then paid through the same sieve/distribution implication.

- **Order of limits:** Fix \(b,\kappa_0\), smoothing parameters, \(\eta\), and approximation precision; then send \(N\to\infty\) through all even integers. Afterwards send \(\eta\) and the smoothing parameters to zero, and finally release the approximation precision. No \(N\)-dependent precision choice is made.

- **Conditional status:** This proves the positive transference conditionally on the added smooth-weight distribution hypothesis. It does not prove that open hypothesis.

- **Physical coverage versus numerical constants:** The power trim verifies that the semiprime labels lie in the physical medium. The limiting mass is evaluated exactly as \(\log(1/b)\); no new numerical \(G(a)\) is used. Any separately asserted numerical \(G(a)\) in the source would require its own finite certificate and does not follow merely from PP.
