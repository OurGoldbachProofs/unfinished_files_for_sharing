## Verdict

The marked estimate is derivable from the frozen inputs, with no full short-row \(\tau_3\) moment. The pasted proof has one repairable order gap: it first truncates the whole rough \(B_\kappa G_\theta\)-sum, but later treats the direct \(\Lambda\)-row as untruncated. The clean order is:

1. extend the squarefree surrogate to all rough \(h\);
2. apply Vaughan exactly to the rough sum;
3. estimate the rough direct \(\Lambda G_\theta\)-row;
4. truncate only the two short convolution rows.

If the original order is retained, the missing equality is
\[
\mathcal S_k(p^r)=\sum_{j=0}^{\min(k,r)}\mu(p^j)
=\mathbf 1_{p>z}
\]
for \(k\ge1\), so the truncated and rough direct prime-power rows coincide. No numerical estimate fails.

## 1. Parameter ledger

Fix the requested endpoint exponent \(A\). Take the absolute \(\eta\) supplied by (S), shrinking it so that
\[
0<\eta\le \frac1{10}
\]
and so that \(\varepsilon=\eta/10\) is below the small threshold in (J). Put
\[
\kappa=\frac{\eta}{10},\qquad
\theta=\frac{\eta}{5},\qquad
\varepsilon=\frac{\eta}{10}.
\]
Then
\[
\theta>\kappa,\quad
\theta+2\kappa+\varepsilon=\frac{\eta}{2}<\eta,
\]
\[
2\theta+2\kappa+\varepsilon=\frac{7\eta}{10}<.49,\quad
3\theta=\frac{3\eta}{5}<1,\quad
\kappa<\frac{\eta}{2}.
\]

Set
\[
E=A+3,\qquad D_I=\max(5,E+3),\qquad C_0=5.
\]
Choose \(L\) sufficiently large simultaneously for:

- (I) with exponent \(D_I\);
- (S) with exponent \(E+3\) and \(C_0=5\);
- the marked estimate in (J) with exponent \(E+3\);
- the unmarked identity in (J) with \(R=A\).

Only then fix
\[
Q=W^L.
\]
Choose \(K>1\) so large that
\[
K\log K>L+20+16K+E.
\]
Finally choose \(c>0\), after \(A,L,K\), sufficiently small for (J), and satisfying
\[
c\le \min\!\left(1,\frac{\varepsilon}{2K}\right).
\]
Set
\[
z=x^{c/\log W},\qquad k=\lceil K\log W\rceil.
\]
For large \(x\), \(k/\log W\le2K\), hence
\[
z^k=x^{ck/\log W}\le x^\varepsilon.
\]
There is no dependence of \(L\) on \(k\) or \(c\), and \(Q\) is never changed.

## 2. Exact inclusion-exclusion and the all-rough surrogate

For arbitrary \(h\), define
\[
\mathcal A_y(h)=\sum_{\substack{a\mid h\\a\le y}}\tau(h/a),
\qquad
\mathcal P_y(h)=\sum_{\substack{a,b\le y\\ab\mid h}}1,
\qquad
\mathcal R_y(h)=\sum_{\substack{a,b,c\le y\\abc=h}}1.
\]
Full inclusion-exclusion over the three ordered slots gives
\[
T_\theta=3\mathcal A_y-3\mathcal P_y+\mathcal R_y.
\]
Since \(3\theta<1\),
\[
y^3=x^{3\theta}<x/2<h
\]
for large \(x\), so
\[
\mathcal R_y(h)=0\qquad(h\in I).
\]

For squarefree \(h\),
\[
\mathcal A_y(h)=\tau(h)\sum_{\substack{a\mid h\\a\le y}}\frac1{\tau(a)}.
\]
Define, for every \(h\),
\[
D_y(h)=\sum_{\substack{a\mid h\\a\le y}}\frac1{\tau(a)},\qquad
P_y(h)=\mathcal P_y(h),
\]
and
\[
\widetilde T_\theta=3\tau D_y-3P_y.
\]
Then \(\widetilde T_\theta=T_\theta\) on squarefree \(h\), while
\[
D_y(h)\le\tau(h),\qquad P_y(h)\le\tau(h)^2,
\]
so
\[
|\widetilde T_\theta(h)|\ll\tau(h)^2,\qquad
|T_\theta(h)-\widetilde T_\theta(h)|\ll\tau(h)^2.
\]

Put
\[
m(h)=\frac{\tau(h)-2}{2},\qquad
G_\theta(h)=1-\frac{\widetilde T_\theta(h)}3
=1-\tau(h)D_y(h)+P_y(h).
\]
Then
\[
\widetilde M_\theta=1+3m-\frac{\widetilde T_\theta}{3}
=3m+G_\theta.
\]
At an actual prime \(p\in I\), necessarily \(p>y\), and
\[
D_y(p)=P_y(p)=1,\qquad G_\theta(p)=1-2+1=0.
\]

The pointwise bound
\[
|B_\kappa(h)|\le \frac1W\sum_{abc=h}|\Lambda(b)|
\le \tau_3(h)\le\tau(h)^2
\]
gives
\[
|B_\kappa(h)|\bigl(|M_\theta(h)|+|\widetilde M_\theta(h)|\bigr)
\ll\tau(h)^4.
\]
If a rough \(h\) is not squarefree, choose \(p>z\) with \(p^2\mid h\), write \(h=p^2t\), and use
\[
\tau(p^2t)\le3\tau(t).
\]
Thus
\[
\sum_{\substack{h\le x\\P^-(h)>z\\h\ \mathrm{not\ squarefree}}}\tau(h)^4
\ll \sum_{p>z}\sum_{t\le x/p^2}\tau(t)^4
\ll \frac{xW^{15}}z.
\]
Consequently,
\[
\sum_{\substack{h\in I,\ P^-(h)>z\\h\ \mathrm{not\ squarefree}}}
|w_hB_\kappa(h)(M_\theta-\widetilde M_\theta)|
\ll \frac{xW^{L+17}}z.
\]
This is a genuine \(x\log^{L+17}x/z\) bound, hence \(O(x/W^E)\).

## 3. Exact Vaughan expansion

On \(I\), \(\Lambda_{\le v}(h)=0\), and
\[
B_\kappa=\frac1W\left(\Lambda-V_1+V_2\right),
\]
where
\[
V_1(h)=\sum_{\substack{d\mid h\\d\le v}}\mu(d)\log(h/d)
\]
and
\[
V_2(h)=\sum_{\substack{d,e\le v\\de\mid h}}\mu(d)\Lambda(e).
\]
For the second row set
\[
q=de,\qquad
\alpha(q)=\sum_{\substack{de=q\\d,e\le v}}\mu(d)\Lambda(e),
\]
so
\[
V_2(h)=\sum_{\substack{q\mid h\\q\le v^2}}\alpha(q).
\]
This retains the orientation \(q=de\), with \(\mu\) on \(d\) and \(\Lambda\) on \(e\).

### Direct row

The rough direct row is
\[
\sum_{\substack{h\in I\\P^-(h)>z}}w_h\frac{\Lambda(h)}W G_\theta(h).
\]
Its prime terms vanish because \(G_\theta(p)=0\). Every remaining \(\Lambda\)-support point is a nonsquarefree prime power. Since \(|G_\theta|\ll\tau^2\),
\[
\sum_{\substack{h\in I,\ P^-(h)>z\\h\ \mathrm{not\ squarefree}}}
\left|w_h\frac{\Lambda(h)}W G_\theta(h)\right|
\ll \frac{xW^{L+5}}z\ll\frac{x}{W^E}.
\]

### Truncation of only the short rows

Define
\[
U_1=\frac{V_1}{W},\qquad U_2=\frac{V_2}{W}.
\]
The restrictions only reduce the absolute sums, and
\[
|U_1(h)|\ll\tau(h),
\]
while
\[
|V_2(h)|
\le\sum_{e\mid h}\Lambda(e)\tau(h/e)
\le\tau(h)\log h,
\]
so \(|U_2(h)|\ll\tau(h)\).

Let
\[
\mathcal S_k(h)=
\sum_{\substack{s\mid h\\s\ \mathrm{squarefree}\\p\mid s\Rightarrow p\le z\\\omega(s)\le k}}\mu(s).
\]
Then
\[
1_{P^-(h)>z}=\mathcal S_k(h)+\mathcal E_k(h).
\]
Because \(|G_\theta|\ll\tau^2\), the supplied \(j=4\) estimate gives
\[
\sum_{h\le x}|w_hU_i(h)G_\theta(h)\mathcal E_k(h)|
\ll xW^{L+17}K^{-k}(\log z)^{16K}.
\]
Now
\[
K^{-k}\le W^{-K\log K},\qquad \log z\le W,
\]
and the choice of \(K\) makes this \(O(x/W^E)\).

## 4. The short lcm rows

After replacing the rough indicator by \(\mathcal S_k\), the three pieces of
\[
G_\theta=1-\tau D_y+P_y
\]
produce the following actual row divisors:

\[
\begin{array}{c|c|c}
\text{term}&U_1\text{-row}&U_2\text{-row}\\ \hline
1&\operatorname{lcm}(d,s)&\operatorname{lcm}(q,s)\\
-\tau D_y&\operatorname{lcm}(A,d,s)&\operatorname{lcm}(A,q,s)\\
P_y&\operatorname{lcm}(AB,d,s)&\operatorname{lcm}(AB,q,s)
\end{array}
\]
where \(A\le y\), \(A,B\le y\), \(d\le v\), \(q\le v^2\), and in the last line the physical condition is \(AB\mid h\). No coprimality is imposed.

For fixed \(r\), the numbers of preimages are bounded respectively by
\[
\tau(r)^2,\qquad \tau(r)^3,\qquad \tau(r)^4.
\]
Indeed \(s\mid r\), \(d\mid r\), \(A\mid r\), and \(AB\mid r\); ordered pairs with \(AB\mid r\) are at most \(\tau(r)^2\). The factor \(1/\tau(A)\) is retained and harmlessly bounded by \(1\).

For the normalized log factor, partial summation gives, uniformly for intervals \(H\subset I\),
\[
\left|\sum_{\substack{h\in H\\r\mid h}}
w_hf(h)\frac{\log(h/d)}W\right|
\ll \sup_{t\in I}
\left|\sum_{\substack{h\in H,\ h\le t\\r\mid h}}w_hf(h)\right|,
\]
with \(f=1\) or \(\tau\). For the second convolution,
\[
\frac1W\sum_{q\mid r}|\alpha(q)|
\le \frac{\tau(r)\log r}{W}\le\tau(r),
\]
because
\[
\sum_{q\mid r}|\alpha(q)|
\le\sum_{e\mid r}\Lambda(e)\tau(r/e)
\le\tau(r)\log r.
\]

The one-slot rows use (S), since they retain \(\tau(h)\). The constant and two-slot rows use (I). Their maximal ranges are
\[
\begin{aligned}
U_1,\ \tau D_y &: r\le x^{\theta+\kappa+\varepsilon},\\
U_2,\ \tau D_y &: r\le x^{\theta+2\kappa+\varepsilon}<x^\eta,\\
U_1,\ P_y &: r\le x^{2\theta+\kappa+\varepsilon},\\
U_2,\ P_y &: r\le x^{2\theta+2\kappa+\varepsilon}<x^{.49}.
\end{aligned}
\]
Thus all short rows are \(O(x/W^E)\). The highest fixed divisor preimage moment is \(4\); \(C_0=D_I=5\) leaves the stated margin.

Combining the direct row, short rows, truncation error, squareful mismatch, and the supplied marked estimate for \(m\) proves
\[
\boxed{\;
\sum_{\substack{h\in I\\P^-(h)>z}}
w_hB_\kappa(h)M_\theta(h)
\ll_A\frac{x}{W^A}.
\;}
\]

## 5. Same-\(Q\) compensated identity

Since
\[
C_\theta=1-M_\theta
=3-\frac32\tau+\frac{T_\theta}{3}
=\frac{T_\theta}{3}-3\frac{\tau-2}{2},
\]
the unmarked identity in (J) gives
\[
\boxed{\;
\sum_{h\in I}w_h\Lambda(h)
=
W\sum_{\substack{h\in I\\P^-(h)>z}}
w_hB_\kappa(h)C_\theta(h)
+O_A\!\left(\frac{x}{W^A}\right).
\;}
\]
Here the marker estimate was proved with \(E=A+3\), reserving the final factor \(W\). The unmarked (J) error is already at the \(\Lambda\)-scale and is not multiplied by \(W\). The short-row estimates above were normalized by \(1/W\), so their \(\log\) and \(\Lambda\) weights do not leave an additional \(W\)-loss. All internal marker errors, including the marked \(m\)-error, are multiplied once at the endpoint.

The separate squarefree marked form of (J) has
\[
D(h)=2-\frac{\tau(h)}2=1-\frac{\tau(h)-2}{2}
\]
and support \(P^-(h)>z\), squarefree, \(\omega(h)\ge3\). The new residual coefficient is
\[
C_\theta=\frac{T_\theta}{3}-3\frac{\tau-2}{2}.
\]
No change of \(N,x,b^*,\) or \(Q=W^L\) occurs.

There is no function denoted \(B'\) in the frozen inputs or pasted proof. Hence no assertion “\(B'=0\)” is available. In particular, the compensated identity above has full rough support; squareful terms are removed only in the proof by a small error, not from the final residual. The squarefree-\(\omega\ge3\) support belongs specifically to the separately supplied marked form of (J).

## 6. Exact local coefficients

For squarefree \(h\) with \(r=\omega(h)\),
\[
C_\theta(h)
=
3-3\cdot2^{r-1}
+\sum_{\substack{a\mid h\\a\le y}}2^{r-\omega(a)}
-\sum_{\substack{a,b\le y\\ab\mid h}}1,
\]
and
\[
M_\theta(h)
=
-2+3\cdot2^{r-1}
-\sum_{\substack{a\mid h\\a\le y}}2^{r-\omega(a)}
+\sum_{\substack{a,b\le y\\ab\mid h}}1.
\]

- Prime \(h=p\): \(T_\theta=3\), so \(M_\theta=0,\ C_\theta=1\).
- Distinct semiprime \(h=pq\): every ordered factorization has an empty slot, so \(T_\theta=9\), \(M_\theta=1,\ C_\theta=0\).
- Distinct \(h=pqr\):
  - if all three primes exceed \(y\), exactly the six surjections have no factor \(1\), hence
    \[
    T_\theta=27-6=21,\quad M_\theta=3,\quad C_\theta=-2;
    \]
  - if at least one prime is at most \(y\), every empty-slot assignment is counted, and every surjective assignment has a small singleton, so
    \[
    T_\theta=27,\quad M_\theta=1,\quad C_\theta=0.
    \]

Thus among rough physical three-prime products, the coefficient removes exactly
\[
\{pqr:\ p,q,r\text{ distinct},\ p,q,r>z,\ \min(p,q,r)\le y\},
\]
and leaves the all-large sector with coefficient \(-2\). The regime
\[
\kappa<\log_xp<\theta,\qquad
\log_xq,\log_xr>\theta
\]
is nonempty: choose \(\alpha\in(\kappa,\theta)\) and the other two exponents near \((1-\alpha)/2>\theta\). Also \(c/\log W<\kappa\) eventually, so \(p>z\).

The author’s “exactly one small prime” claim is correct for every squarefree \(h\), not only \(\omega=3\). If exactly one prime is \(\le y\), then
\[
D_y=1+\frac12=\frac32,\qquad P_y=3,
\]
so
\[
C_\theta
=3-3\cdot2^{r-1}+3\cdot2^{r-1}-3=0.
\]

For four primes with \(p,q\le y<r,s\):

- if \(pq>y\), only the six assignments grouping \(p,q\) in one slot and putting \(r,s\) singly in the other two have all factors \(>y\). Hence
  \[
  T_\theta=81-6=75,\quad M_\theta=-3,\quad C_\theta=4;
  \]
- if \(pq\le y\), every assignment has a factor at most \(y\), so
  \[
  T_\theta=81,\quad M_\theta=-5,\quad C_\theta=6.
  \]

For a prime power \(h=p^r\), put
\[
m_0=\left\lfloor\frac{\log y}{\log p}\right\rfloor.
\]
Then
\[
T_\theta(p^r)
=\binom{r+2}{2}-\binom{r-3m_0-1}{2}_+,
\]
and
\[
M_\theta(p^r)
=-2+\frac32(r+1)-\frac13T_\theta(p^r).
\]
For the direct row, the relevant surrogate is \(G_\theta\), not \(M_\theta\). Since \(3m_0<r\),
\[
D_y(p^r)=H_{m_0+1},\qquad P_y(p^r)=(m_0+1)^2,
\]
hence
\[
G_\theta(p^r)=1-(r+1)H_{m_0+1}+(m_0+1)^2.
\]
In particular, if \(p>y\), then \(m_0=0\) and \(G_\theta(p^r)=1-r\), which vanishes at \(r=1\) but not generally at genuine prime powers.

No value above implies cancellation of the corresponding unmarked subfamily. The proof establishes only the combined marked estimate and the displayed compensated identity, under exactly the inherited hypotheses of (I), (S), and (J).
