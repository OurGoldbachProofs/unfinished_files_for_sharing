Let \(L=\log x\) and \(M=VU^{2}/Y\). I use only the stated supports. Thus \(r,s,n_1,n_2\) are \(z\)-rough; in particular every bad gcd has a prime witness \(p>z\), although no gcd is assumed squarefree.

### 1. Divisor collapse

For \(N\ne0\), put
\[
E_d(N)=\sum_{r\mid N}|\eta_d(r)|,\qquad
E_{d,p}(N)=\sum_{\substack{r\mid N\\p\mid r}}|\eta_d(r)|.
\]
Since \(|\eta_d(r)|\le \tau(dr)\le\tau(d)\tau(r)\),
\[
E_d(N)\le \tau(d)\tau_3(N),\qquad \tau_3(N):=\sum_{r\mid N}\tau(r)\le\tau(N)^2.
\]
If \(N=p^eN_0\), \((p,N_0)=1\), the exact local divisor sum is
\[
\sum_{\substack{r\mid N\\p\mid r}}\tau(r)
 =\frac{e(e+3)}2\,\tau_3(N_0)\le\tau_3(N).
\]
Consequently, after dropping the restrictions \(r,s\asymp R\) and their roughness,
\[
\begin{array}{c|c}
\text{class}&\text{collapsed }r,s\text{ weight}\\ \hline
p\mid(r,s)&E_{d,p}(t_1)E_{d,p}(t_2)\\
p\mid(s,\ell)&E_d(t_1)E_{d,p}(t_2)\\
p\mid(n_1,n_2)&E_d(t_1)E_d(t_2)
\end{array}
\]
and every entry is at most
\[
\tau(d)^2\tau_3(t_1)\tau_3(t_2)
 \le \tau(d)^2\tau(t_1)^2\tau(t_2)^2.
\]
Thus no \(r,s\)-dependent boundary is introduced.

### 2. The three invariants

| Class | Correct invariant | Status |
|---|---|---|
| \(p\mid(r,s)\) | \(p\mid t_1,t_2\), hence \(\ell p\mid v_1,v_2\), including \(p\mid\ell\). Since \(p\mid r\) and the support has \((a,dr)=1\), \(p\nmid a\). If \(p\mid m\), then \(p\mid v_1\) would imply \(p\mid a\), impossible. Hence \(p\nmid m\). | **PROVED FROM SPECIFIED INPUTS** |
| \(p\mid(s,\ell)\) | \(p\mid\ell\) and \(p\mid t_2\), so \(\ell p\mid v_2\). If \(v_p(\ell)=e\), this means \(p^{e+1}\mid v_2\). Since \(p>z\) and \(d\) is \(z\)-smooth, \(v_p(d)=0\), so \(p\mid q\). No exponent of \(q\) is assumed. The first variable remains only in the class \(n_1\equiv b\pmod\ell\). | **PROVED FROM SPECIFIED INPUTS** |
| \(p\mid(n_1,n_2)\) | Coprimality gives \(p\nmid\ell\). Both variables satisfy \(n_i\equiv0\pmod p\) and \(n_i\equiv b\pmod\ell\), hence lie in one CRT class modulo \(\ell p\). No condition \(p\nmid a\) or \((m,a)=1\) is used. | **PROVED FROM SPECIFIED INPUTS** |

When the moment estimate below is applied, I enlarge the smooth \(d\)-sum only while retaining \(p\nmid d\). Hence \(v_p(qd)=v_p(q)\) in the single-lift class; no branch with \(p\mid d\) is admitted. Writing \(q=pk\) handles every possible \(v_p(q)\ge1\).

### 3. Progression estimate

For a congruence \(n\equiv c\pmod f\), the map
\[
w=mn-a
\]
places \(w\) in a progression modulo \(mf\), in an interval of length \(mU\). Therefore the supplied estimate, with \(\delta'=\delta/2\), gives, for \(f\le Ux^{-\delta/2}\),
\[
\sum_{\substack{n\in I\\n\equiv c\;(f)}}\tau(|v|)^B
 \ll \frac{U}{f}\tau(mf)^B L^{O(1)}. \tag{1}
\]
The exclusion \(v=0\) is exactly the supplied exclusion. This works even when \((m,f)>1\); if the residue is inconsistent, the sum is empty.

The inherited constraints
\[
\begin{gathered}
Q_1<Ux^{-\sigma},\quad U^2Q_2Q_3^2<x^{1-8\sigma},\\
|a|^\theta UQ_1Q_2^5Q_3^2<x^{2-15\sigma},\\
U^{1+2\theta}Q_1Q_2^{5-2\theta}Q_3^{2+2\theta}<x^{2-15\sigma},
\quad DR\asymp Q_2Q_3
\end{gathered}
\]
are retained, but this local collapse does not need them. It uses
\[
\ell\asymp Y\le Ux^{-\delta},\qquad YR\le x^{1-\delta},
\]
polynomiality, and the divisor bounds. In particular, all \(p\le x^{\delta/4}\) satisfy
\[
\ell p\le Ux^{-3\delta/4}\le Ux^{-\delta/2},
\]
so (1) covers the entire requested small-prime range.

For the complementary range, split instead by
\[
f:=\ell p\le Ux^{-\delta/2}\quad\text{or}\quad f>Ux^{-\delta/2}.
\]
The second inequality implies \(p>x^{\delta/3}>x^{\delta/4}\). Only there do I use a pointwise divisor bound. Fix the exponent in advance as \(\varepsilon=\delta/16\); all relevant \(\tau(|v|)^B\) are \(O(x^\varepsilon)\).

In classes 1 and 3, both variables lie in the same class modulo \(f\). If that class contains \(N\) integers in the interval, the off-diagonal condition gives at most \(N(N-1)\) pairs, and
\[
N(N-1)\le \frac{U^2}{f^2}+\frac{U}{f}. \tag{2}
\]
Thus the constant term is removed by \(n_1\ne n_2\). In class 2 there is no common modulus-\(\ell p\) class, so the \(+1\) from the \(n_2\)-count is retained.

### 4. Actual weighted sums

Fixed divisor moments give
\[
\sum_{q\asymp Q,d\asymp D}\frac{\tau(qd)^C}{(qd)^2}
 \ll \frac{L^{O(1)}}{QD}=\frac{L^{O(1)}}Y,
\]
and
\[
\sum_{q\asymp Q,d\asymp D}\frac{\tau(qd)^C}{qd}\ll L^{O(1)}.
\]
The smooth \(m\)-sum contributes \(V L^{O(1)}\). For the single-lift class, using the actual condition \(p\mid q\),
\[
\sum_{\substack{q\asymp Q\\p\mid q}}\frac{\tau(q)^C}{q^2}
 \ll \frac{L^{O(1)}}{pQ},\qquad
\sum_{\substack{q\asymp Q\\p\mid q}}\frac{\tau(q)^C}{q}
 \ll \frac{L^{O(1)}}p. \tag{3}
\]
No external \(1/d\) or periodic averaging weight has been inserted.

| Witness and prime range | Progression factors | Contribution |
|---|---|---|
| \(p\mid(r,s)\), \(z<p\ll R\) | Both variables modulo \(\ell p\) | Main: \(\displaystyle M\sum_{p>z}p^{-2}\ll M/z\). If \(f>Ux^{-\delta/2}\), (2) adds \(\ll x^{1+\varepsilon}L^C\). |
| \(p\mid(s,\ell)\), \(z<p\ll\min(R,Q)\) | \(n_1\) modulo \(\ell\), \(n_2\) modulo \(\ell p\); use (3) | Main: \(\displaystyle M\sum p^{-2}\ll M/z\). The large-\(f\) \(+1\) term is \(\displaystyle \ll x^{1+\varepsilon}L^C\). |
| \(p\mid(n_1,n_2)\), \(z<p\le2U\) | Both variables in one class modulo \(\ell p\) | Same as the first row. |

For the large-\(f\) main terms, \(p>x^{\delta/3}\), so
\[
x^\varepsilon\sum_{p>x^{\delta/3}}p^{-2}\ll x^{-\delta/4}.
\]
The remaining \(x^{1+\varepsilon}L^C\) boundary is paid by the available main-term slack:
\[
\frac{M}{z}
 =x\,\frac{U}{Y}\,\frac1z
 \ge x^{1+\delta-1/(\log\log x)^3}
 \ge x^{1+\delta/2}
\]
eventually, and \(\varepsilon=\delta/16<\delta/2\). This payment is distinct from the literal \(xL^C\) error.

Hence the expanded bad-gcd union satisfies
\[
\boxed{\;
O\!\left(\frac{VU^2L^C}{Yz}+xL^C\right).
\;}
\]

### 5. Self-audit

- If \(v_p(\ell)\ge2\), the lift modulus is still exactly \(\ell p\), i.e. one additional \(p\)-power; no squarefreeness is used.
- In the third class, \(p\mid a\) and \(p\mid m\) are admissible. Formula (1) uses modulus \(mf\), so the two factors \(1/p\) from the two \(n\)-progressions remain valid; any extra divisibility of \(v_i\) is absorbed by \(\tau(v_i)^B\).
- If \(Q<z\), the class \(p\mid(s,\ell)\) is empty. If \(R<z\), the first two classes are empty. The remaining estimates are unchanged.
- Near the upper endpoints, if \(\ell p>U\), a common class contains at most one integer and the off-diagonal restriction eliminates it. In the single-lift class the possible single \(n_2\)-value is retained and paid as above.
- Prime endpoints are \(p\ll R\), \(p\ll\min(R,Q)\), and \(p\le2U\), respectively; no unrestricted prime tail is present.

Therefore all three classes are **PROVED FROM SPECIFIED INPUTS**, with no unpaid local sum.

Finally, since \(M=xU/Y\ge x^{1+\delta}\), both the stated \(xL^C\) term and the \(x^{1+\varepsilon}L^C\) boundary are absorbed, for every fixed \(A\), by \(M/L^A\). Thus the separate logarithmic formulation is also obtained:
\[
\boxed{\;O_A\!\left(\frac{VU^2}{Y(\log x)^A}\right)\quad\text{for every fixed }A.\;}
\]
This is a consequence of the fixed power slack, not a pointwise logarithmic bound on the summands.
