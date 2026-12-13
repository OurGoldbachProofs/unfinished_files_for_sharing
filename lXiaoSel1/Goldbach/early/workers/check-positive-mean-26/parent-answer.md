## Decision

**Literal verdict:** The submitted proof is not literally valid. Its compact \(\Gamma_\varepsilon\) cannot equal \(1\) on the unbounded wedge; its \(j\)-th chain-rule formula is false for \(j\ge2\); (21) lacks the required uniform two-variable PNT argument; and (23) suppresses \(\log(\eta N/r)\) and does not clearly separate mass estimation from PP.

**Corrected conditional verdict:** All four defects are repairable. On the compact post-trim window, choose a symmetric compact bump; use the correct Stirling-chain-rule bound; prove the PNT estimate with uniform bounded variation; and bound the unsifted small-\(y\) mass with the correct denominator. Applying PP once to the full smooth \(F/2\) then gives the claimed conditional bounds, including \(J=0\), without sign or factor-two loss. Full PP, a new \(G(a)\), GRH, or Lean acceptance is not proved.

## Exact normalization

Write
\[
L=\log N,\qquad \theta=\frac{599}{1000},\qquad Q=N^\theta,\qquad
z=N^{19/96},
\]
and
\[
H_N=C_N\frac{N}{L^2},\qquad C_N\ge C_2.
\]
For the semiprime consumer,
\[
\beta=\frac{b}{1+b},\qquad
t=\frac{\log r}{L},\qquad s=\frac{\log u}{L},\qquad
y=\frac{ru}{N}=N^{t+s-1}.
\]
The ordered labelled PNT density is
\[
\frac{N}{L}\frac{dt\,dy}{t(1-t)}.
\]

# Corrected conditional proof

## 1. Positive-product transference

Let \(m(\mathbf p)=\prod_i p_i\) for a labelled prime tuple. If
\[
m=\prod_j\ell_j^{e_j},\qquad \sum_j e_j=k,
\]
then the number of ordered \(k\)-prime representations is
\[
\frac{k!}{\prod_j e_j!}\le k!.
\]
Thus, for \(0\le W_N\le C\) and \(m(\mathbf p)\ll_WN\),
\[
X_W=\sum_{\mathbf p}W_N(\mathbf p)\ll_{C,k_*,W}N. \tag{1}
\]

### Local absolute \(\varphi\)-mass

For every prime \(\ell\),
\[
\begin{aligned}
V_N(\ell)
&:=\sum_{\substack{q<Q\\\ell\mid q}}\frac{|\rho_N(q)|}{\varphi(q)}\\
&\le \frac1{\ell-1}\sum_{d<Q/\ell}\frac1{\varphi(d)}.
\end{aligned}
\]
Indeed, squarefreeness gives \(q=\ell d\), \((\ell,d)=1\), and
\[
\varphi(q)=(\ell-1)\varphi(d).
\]
Dropping the coprimality and support restrictions only enlarges the sum.

The identity
\[
\frac1{\varphi(n)}
=\frac1n\sum_{d\mid n}\frac{\mu^2(d)}{\varphi(d)}
\]
gives
\[
\sum_{n\le x}\frac1{\varphi(n)}
=
\sum_{d\le x}\frac{\mu^2(d)}{d\varphi(d)}
H_{\lfloor x/d\rfloor}
\ll \log(2x),
\]
because
\[
\sum_{d\ge1}\frac{\mu^2(d)}{d\varphi(d)}
=\prod_p\left(1+\frac1{p(p-1)}\right)<\infty.
\]
Consequently,
\[
V_N(\ell)\ll \frac{L}{\ell-1}. \tag{2}
\]
In particular, for every physical label \(\ell\ge cN^{a_*}\),
\[
V_N(\ell)\ll_{c,a_*}N^{-a_*}L. \tag{3}
\]

### Exact coprime correction

Set
\[
D_q=X_W-X_W^{(q)}
=\sum_{\substack{\mathbf p\\(m(\mathbf p),q)>1}}W_N(\mathbf p)\ge0.
\]
Then exactly
\[
\sum_q\frac{\rho_N(q)}{\varphi(q)}X_W^{(q)}
=X_WS_N-\sum_q\frac{\rho_N(q)}{\varphi(q)}D_q. \tag{4}
\]
The correction cannot be discarded by sign: for example,
\(\rho(1)=1,\rho(\ell)=-1\) gives \(R(n)=1_{\ell\nmid n}\ge0\), but its coprime correction is positive.

Define
\[
X_{W,\ell}
=\sum_{\substack{\mathbf p\\\ell\mid m(\mathbf p)}}W_N(\mathbf p).
\]
Positivity of \(W_N\) gives
\[
D_q\le\sum_{\ell\mid q}X_{W,\ell}.
\]
Therefore
\[
\left|\sum_q\frac{\rho_N(q)}{\varphi(q)}D_q\right|
\le \sum_\ell V_N(\ell)X_{W,\ell}. \tag{5}
\]
Each tuple has at most \(k_*\) distinct prime divisors, so
\[
\sum_\ell X_{W,\ell}\le k_*X_W.
\]
Every such divisor is one of the physical labels, hence satisfies the lower bound in (3). Thus
\[
\left|\sum_q\frac{\rho_N(q)}{\varphi(q)}D_q\right|
\ll_{c,a_*,k_*}N^{-a_*}LX_W
=O(N^{1-a_*}L)=o(N/L^2). \tag{6}
\]

### Sieve transfer and exceptional complements

Put
\[
T_W=\sum_{\mathbf p}W_N(\mathbf p)
R_N\!\left(N-m(\mathbf p)\right).
\]
This includes every supported tuple, including \(m=N\) and \(m>N\).

If \(m<N\), \(p=N-m\) is prime, \(p\ge z\), and \(p\nmid N\), then \(p\) avoids every sieving prime below \(z\) not dividing \(N\); hence \(R_N(p)\ge1\).

The exceptional complements are:

1. \(p<z\). Each \(N-p\) has at most \(k_*!\) labelled representations, so
   \[
   E_z\ll_{C,k_*}\pi(z)\ll N^{19/96}=o(N/L^2).
   \]

2. \(p\mid N\). Since \(N\) has at most \(L/\log2\) distinct prime divisors,
   \[
   E_N\ll_{C,k_*}L=o(N/L^2).
   \]

Because \(R_N(n)\ge0\) also for \(n=0\) and negative \(n\), outer tuples with \(m=N\) or \(m>N\) only add nonnegative terms. Hence
\[
\sum_{\substack{\mathbf p\\m<N\\N-m\ {\rm prime}}}W_N(\mathbf p)
\le T_W+E_z+E_N. \tag{7}
\]

Interchanging finite sums and applying the stated PP hypothesis to this same weight and coefficient gives
\[
T_W
=\sum_q\frac{\rho_N(q)}{\varphi(q)}X_W^{(q)}
+O_{A,W}(N/L^A).
\]
Taking \(A=3\), and using (4)–(6),
\[
T_W
\le X_WS_N+O(N^{-a_*}LX_W)+O_W(N/L^3).
\]
Since
\[
S_N\le (K+o(1))\frac{C_N}{L},\qquad
H_N\ge C_2\frac{N}{L^2},
\]
all errors and exceptional terms are \(o(H_N)\), while
\[
\frac{X_WC_N/L}{H_N}=\frac{X_WL}{N}.
\]
Therefore
\[
\boxed{
\limsup_{N\to\infty}\frac1{H_N}
\sum_{\substack{\mathbf p\\m<N\\N-m\ {\rm prime}}}W_N(\mathbf p)
\le
K\limsup_{N\to\infty}\frac{X_WL}{N}.
} \tag{8}
\]
This includes \(J=0\): nonnegativity makes the normalized \(X_W\) tend to zero.

For precision \(P\), use one fixed \(\rho_N^{(P)}\) in the support, positivity, PP, correction, and density bound. If its constant is \(K+\varepsilon_P\), first take the \(N\)-limsup, then smoothing limits, and only then \(P\to\infty\). No precision may be chosen after \(N\).

## 2. Ordered bad-semiprime consumer

Fix \(1/2<b<1\) and \(0<\kappa<1\).

### Power trim

If
\[
ru<2N^{1-\kappa},
\]
then, ignoring primality and the prime complement,
\[
\#\{r\le u:ru\le X\}
\le\sum_{r\le\sqrt X}\frac Xr
\ll X\log X.
\]
With \(X=2N^{1-\kappa}\), this is
\[
O(N^{1-\kappa}L)=o(N/L^2)=o(H_N). \tag{9}
\]

For the remaining pairs,
\[
ru\ge2N^{1-\kappa}.
\]
Writing \(v=t+s-1=\log y/L\), ordering and imbalance give
\[
t\le\frac{1+v}{2},\qquad
t>\beta(1+v). \tag{10}
\]
Since \(v\ge-\kappa+\log2/L\), both factors have fixed positive logarithmic exponents.

### Compact smooth majorant

The relevant closure is
\[
K=
\left\{
(t,s):
1-\kappa\le t+s\le1,\quad
\min(t,s)\ge b\max(t,s)
\right\}.
\]
This is compact. Indeed,
\[
\min(t,s)\ge\beta(1-\kappa)>0,\qquad
\max(t,s)\le\frac1{1+b}<1.
\]

Choose \(\alpha=b-\varepsilon\in(0,b)\) and
\[
0<\delta<\beta(1-\kappa).
\]
The compact set \(K\) lies in the interior of
\[
U=
\left\{
\delta<t,s<1,\quad
\min(t,s)>\alpha\max(t,s)
\right\}.
\]
Therefore there is a symmetric smooth compactly supported function
\[
0\le\Gamma_\varepsilon(t,s)\le1
\]
such that
\[
\Gamma_\varepsilon=1\quad\text{on }K,\qquad
\operatorname{supp}\Gamma_\varepsilon\subset U. \tag{11}
\]
This replaces the impossible requirement that a compactly supported function equal \(1\) on the entire unbounded wedge.

Choose smooth functions:

- \(0\le\psi\le1\), with
  \[
  \psi(v)=1\quad(v\ge-\kappa),\qquad
  \psi(v)=0\quad(v\le-\kappa-\sigma);
  \]
- \(0\le\chi_\tau\le1\), with
  \[
  \chi_\tau(y)=1\quad(y\le1),\qquad
  \chi_\tau(y)=0\quad(y\ge1+\tau).
  \]

Define
\[
F_N(r,u)
=
\psi(t+s-1)\,
\Gamma_\varepsilon(t,s)\,
\chi_\tau\!\left(N^{t+s-1}\right). \tag{12}
\]
This is positive, symmetric, and compactly supported on the relevant logarithmic domain. Its support satisfies
\[
ru\le(1+\tau)N
\]
and, by (11), \(r,u\ge N^\delta\). Thus it is an admissible two-prime weight, choosing for example \(a_*=\delta/2\).

For the derivative issue, let \(y=N^v=e^{Lv}\). The correct identity is
\[
\frac{d^j}{dv^j}\chi_\tau(N^v)
=
L^j\sum_{k=1}^j {j\brace k}y^k\chi_\tau^{(k)}(y), \tag{13}
\]
where \({j\brace k}\) are Stirling numbers. Since \(\chi_\tau\) is constant outside \(1<y<1+\tau\),
\[
\frac{d^j}{dv^j}\chi_\tau(N^v)=O_{j,\tau}(L^j).
\]
Products of these derivatives with those of the fixed profiles \(\psi,\Gamma_\varepsilon\) therefore have the required fixed-polylog bounds. If “Euler derivative” means \(r\partial_r\), then \(r\partial_r=L^{-1}\partial_t\), so the bound only improves.

Every remaining original pair, in either label order, has \(F_N=1\).

### Uniform two-variable PNT mass

Let
\[
X_{F_N}=\sum_{r,u\ {\rm prime}}F_N(r,u).
\]
Fix \(0<\eta<1\). For \(y\ge\eta\), one has \(\psi(\log y/L)=1\) for all sufficiently large \(N\). Thus only
\[
\Gamma_\varepsilon(t,s)\chi_\tau(ru/N)
\]
must be estimated there.

Let
\[
E(x)=\pi(x)-\operatorname{Li}(x).
\]
PNT gives
\[
\sup_{x\ge N^\delta}\frac{|E(x)|\log x}{x}=o(1). \tag{14}
\]
For fixed prime \(r\), apply partial summation to
\[
h_{N,r}(u)
=
\Gamma_\varepsilon\!\left(\frac{\log r}{L},\frac{\log u}{L}\right)
\chi_\tau(ru/N)\mathbf1_{ru/N\ge\eta}.
\]
Its total variation is uniformly bounded: the \(\Gamma\)-variation is \(O(1)\) in logarithmic scale, \(\chi_\tau\) varies only on \(1<ru/N<1+\tau\), and the lower cutoff contributes one jump. Its support is between \(N^\delta\) and \(O(N/r)\). Hence (14) gives
\[
\sum_{u\ {\rm prime}}h_{N,r}(u)
=
\int h_{N,r}(u)\frac{du}{\log u}
+O\!\left(o(1)\frac{N}{rL}\right). \tag{15}
\]
Summing the errors over prime \(r\in[N^\delta,N]\) is harmless because
\[
\sum_{N^\delta\le r\le N,\ r\ {\rm prime}}\frac1r
\ll_\delta
\int_{N^\delta}^{N}\frac{dx}{x\log x}
=O_\delta(1). \tag{16}
\]

The remaining integral, as a function of \(r\), is
\[
g_N(r)
=
\frac Nr\int_\eta^{1+\tau}
\frac{
\Gamma_\varepsilon\!\left(t,1+\frac{\log y}{L}-t\right)\chi_\tau(y)
}{
L(1-t)+\log y
}\,dy.
\]
On the support of \(\Gamma_\varepsilon\),
\[
g_N(r)\ll\frac{N}{rL},\qquad
g_N'(r)\ll\frac{N}{r^2L}.
\]
A second partial summation using (14) therefore has total error \(o(N/L)\). Changing \(r=N^t\) gives
\[
\begin{aligned}
\sum_{r,u\ {\rm prime}}
F_N(r,u)\mathbf1_{ru/N\ge\eta}
&=
\frac NL
\int_\eta^{1+\tau}\int_{\mathbb R}
\frac{
\Gamma_\varepsilon\!\left(t,1+\frac{\log y}{L}-t\right)
\chi_\tau(y)
}{
t\left(1+\frac{\log y}{L}-t\right)
}\,dt\,dy\\
&\quad+o(N/L). \tag{17}
\end{aligned}
\]
This proves the required PNT estimate for the actual \(N\)-dependent smooth profile.

### Small-\(y\) unsifted mass

On the support of \(F_N\), both labels are at least \(N^\delta\). By symmetry,
\[
\sum_{ru<\eta N}F_N(r,u)
\le
2\sum_{\substack{N^\delta\le r\le\sqrt{\eta N}\\r\ {\rm prime}}}
\pi\!\left(\frac{\eta N}{r}\right). \tag{18}
\]
Set \(A=L+\log\eta\). For fixed \(\eta\) and sufficiently large \(N\), the arguments of \(\pi\) are at least \(\sqrt{\eta N}\), so
\[
\pi(\eta N/r)\ll\frac{\eta N/r}{\log(\eta N/r)}.
\]
Thus
\[
\sum_{ru<\eta N}F_N(r,u)
\ll
\eta N
\sum_{\substack{N^\delta\le r\le\sqrt{\eta N}\\r\ {\rm prime}}}
\frac1{r(A-\log r)}.
\]
Partial summation gives
\[
\sum_{\substack{N^\delta\le r\le\sqrt{\eta N}\\r\ {\rm prime}}}
\frac1{r(A-\log r)}
\ll
\int_{\delta L}^{A/2}\frac{du}{u(A-u)}
\ll_\delta\frac1L. \tag{19}
\]
Hence
\[
\sum_{ru<\eta N}F_N(r,u)
\ll_\delta \eta\frac NL. \tag{20}
\]
The implied constant is uniform for all fixed sufficiently small \(\eta\), after an \(\eta\)-dependent threshold \(N_0(\eta)\).

Importantly, (20) estimates only the **unsifted** prime-pair mass \(X_{F_N}\). The sharp cutoff \(ru<\eta N\) is not passed to PP. PP is applied once to the full smooth weight \(F_N/2\).

Combining (17), (20), and dominated convergence,
\[
\begin{aligned}
\limsup_{N\to\infty}\frac{L}{N}X_{F_N}
&\le
O_\delta(\eta)
+
\left(\int_0^\infty\chi_\tau(y)\,dy\right)
\int_{\mathbb R}
\frac{\Gamma_\varepsilon(t,1-t)}{t(1-t)}\,dt\\
&\le
O_\delta(\eta)
+(1+\tau)
\int_{\mathbb R}
\frac{\Gamma_\varepsilon(t,1-t)}{t(1-t)}\,dt. \tag{21}
\end{aligned}
\]
By symmetry and the support condition,
\[
\frac12\int_{\mathbb R}
\frac{\Gamma_\varepsilon(t,1-t)}{t(1-t)}\,dt
\le
\int_{\alpha/(1+\alpha)}^{1/2}\frac{dt}{t(1-t)}.
\]
As \(\varepsilon\downarrow0\), hence \(\alpha\uparrow b\),
\[
\frac12\int_{\mathbb R}
\frac{\Gamma_\varepsilon(t,1-t)}{t(1-t)}\,dt
\longrightarrow
\int_\beta^{1/2}\frac{dt}{t(1-t)}
=\log\frac{1-\beta}{\beta}
=\log\frac1b. \tag{22}
\]
Therefore the smoothing parameters and \(\eta\) may be fixed so that
\[
\limsup_{N\to\infty}
\frac{L}{N}X_{F_N/2}
\le \log\frac1b+\varepsilon_0. \tag{23}
\]

### Consumption and diagonal

For an off-diagonal representation \(N-p=ru\), the two ordered labels \((r,u)\) and \((u,r)\) both have \(F_N=1\); hence \(F_N/2\) counts their total as \(1\). Thus every trimmed off-diagonal representation is majorized by the positive-product sum for \(F_N/2\).

If \(r=u\), then \(r^2<N\), and the total diagonal contribution is at most
\[
\pi(\sqrt N)\le\sqrt N=o(H_N). \tag{24}
\]
There is no dummy unit label and no factor-two loss.

Applying (8) to the full smooth weight \(F_N/2\), then using (9), (23), and (24), gives
\[
\limsup_{\substack{N\to\infty\\N\ {\rm even}}}
\frac{B_b(N)}{H_N}
\le K\left(\log\frac1b+\varepsilon_0\right).
\]
Finally let the fixed smoothing parameters and \(\eta\) tend to their limits:
\[
\boxed{
\limsup_{\substack{N\to\infty\\N\ {\rm even}}}
\frac{B_b(N)}{H_N}
\le K\log\frac1b.
} \tag{25}
\]

## Author/checker self-audit

- **Author defects:** impossible global compact bump; incorrect higher chain rule; missing uniform PNT justification; incorrect/implicit small-\(\eta\) denominator and ambiguous use of a sharp cutoff.
- **Signs:** The exact coprime correction is bounded absolutely, not dropped.
- **\(1/\varphi(q)\):** The squarefree factorization is exact; no \(1/q\) replacement occurs.
- **\(C_N\):** It cancels exactly in the principal term; \(C_N\ge C_2\) controls absolute errors.
- **Labels and factor two:** All sums are labelled. Symmetry and division by two count off-diagonal unordered factorizations once; the diagonal is separate.
- **Outer arguments:** \(m=N\) and \(m>N\) are harmless because \(R_N(0)\) and \(R_N(n)\) for negative \(n\) are nonnegative.
- **Tail:** The power trim supplies polynomial lower bounds; the remaining small-\(y\) mass is \(O(\eta N/L)\), and PP is applied only to the full smooth weight.
- **Order:** Fix precision and all smoothing parameters before \(N\); then take \(N\to\infty\), smoothing limits, and precision.
- **Status:** This is only a conditional consumer of the explicitly assumed PP. It proves no full PP, no new numerical \(G(a)\), no GRH, and no Lean acceptance.
