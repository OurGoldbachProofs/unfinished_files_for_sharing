## Verdict

Under the stated inputs (I), (S), and (J), with the same \(Q=W^L\) throughout, the proposed marked estimate is provable:

\[
\boxed{\;
\sum_{\substack{h\in I\\P^-(h)>z}}
w_h B_\kappa(h)M_\theta(h)
\ll_A \frac{x}{W^A}.
\;}
\]

The proof does not require a full short-row \(\tau_3\)-moment. The essential point is to keep the constant term together with the truncated ternary term before applying the Vaughan identity. Estimating \(T_\theta\) by itself would fail at the direct \(\Lambda\)-row on primes. The correct combined weight is \(1-T_\theta/3\), which vanishes on primes.

All constants below depend on the fixed exponents and on the choices of \(L,K,c\), but not on \(x\).

---

## 1. Coexistent parameters

Let \(\eta_0\) be the absolute constant in (S), and shrink it if necessary so that

\[
0<\eta\le \frac1{10}.
\]

Choose

\[
\boxed{\;
\kappa=\frac{\eta}{10},\qquad
\theta=\frac{\eta}{5},\qquad
\varepsilon=\frac{\eta}{10}.
\;}
\]

Then \(\theta>\kappa\), and

\[
\theta+2\kappa+\varepsilon=\frac{\eta}{2}<\eta,
\]

\[
2\theta+2\kappa+\varepsilon=\frac{7\eta}{10}<\frac{49}{100},
\]

and

\[
3\theta=\frac{3\eta}{5}<1.
\]

Also \(\kappa<\eta/2\), as required by (J).

For a requested logarithmic exponent, choose \(L\) sufficiently large for (I), (S), and (J), and fix

\[
Q=W^L
\]

once and for all. No later step changes \(Q\).

For the rough-sieve truncation, take

\[
k=\lceil K\log W\rceil ,
\]

where \(K>1\) is chosen after \(L\), sufficiently large that

\[
K\log K>L+20+16K+\mathcal E
\]

for the internal logarithmic exponent \(\mathcal E\) used below. Then choose \(c>0\), after \(A,L,K\), so small that it meets the threshold in (J) and also

\[
c\le \min\left(1,\frac{\varepsilon}{2K}\right).
\]

With

\[
z=x^{c/\log W},
\]

we have, for large \(x\),

\[
z^k
=\exp\left(\frac{cW}{\log W}\lceil K\log W\rceil\right)
\le x^\varepsilon.
\]

Thus every truncation divisor \(s\) occurring below satisfies \(s\le x^\varepsilon\).

---

## 2. Exact inclusion-exclusion for the truncated ternary divisor count

For arbitrary \(h\), put

\[
\mathcal A_y(h)
=
\sum_{\substack{a\mid h\\a\le y}}\tau(h/a),
\]

\[
\mathcal P_y(h)
=
\sum_{\substack{a,b\le y\\ab\mid h}}1,
\]

and

\[
\mathcal R_y(h)
=
\sum_{\substack{a,b,c\le y\\abc=h}}1.
\]

These are the one-small-slot, two-small-slot, and three-small-slot intersections. Full inclusion-exclusion over the three slot conditions gives the exact formula

\[
\boxed{\;
T_\theta(h)
=
3\mathcal A_y(h)-3\mathcal P_y(h)+\mathcal R_y(h).
\;}
\]

The two-slot sum is over ordered pairs \((a,b)\) satisfying the physical divisibility condition \(ab\mid h\). It is not a sum over unrelated conditions \(a\mid h\), \(b\mid h\). On squarefree \(h\), \(ab\mid h\) automatically forces \((a,b)=1\), but in the extension to arbitrary \(h\) no coprimality assumption is made.

If \(3\theta<1\), then for \(h\in I=(x/2,x]\),

\[
abc\le y^3=x^{3\theta}<x/2<h
\]

for sufficiently large \(x\). Hence

\[
\boxed{\mathcal R_y(h)=0\qquad(h\in I).}
\]

For squarefree \(h\) and \(a\mid h\),

\[
\tau(h/a)=\frac{\tau(h)}{\tau(a)}.
\]

Therefore, on squarefree \(h\),

\[
T_\theta(h)
=
3\tau(h)
\sum_{\substack{a\mid h\\a\le y}}\frac1{\tau(a)}
-
3
\sum_{\substack{a,b\le y\\ab\mid h}}1.
\]

Define, now for every \(h\),

\[
D_y(h):=\sum_{\substack{a\mid h\\a\le y}}\frac1{\tau(a)},
\qquad
P_y(h):=\sum_{\substack{a,b\le y\\ab\mid h}}1,
\]

and

\[
\widetilde T_\theta(h):=3\tau(h)D_y(h)-3P_y(h).
\]

Then

\[
\widetilde T_\theta(h)=T_\theta(h)
\qquad\text{for squarefree }h.
\]

Also,

\[
D_y(h)\le \tau(h),\qquad P_y(h)\le \tau(h)^2,
\]

and hence

\[
|\widetilde T_\theta(h)|\ll \tau(h)^2.
\]

Since \(T_\theta\le \tau_3\le \tau^2\),

\[
|T_\theta(h)-\widetilde T_\theta(h)|
\ll \tau(h)^2.
\]

---

## 3. The squarefree surrogate and the genuine squareful error

Write

\[
m(h):=\frac{\tau(h)-2}{2}.
\]

The candidate marker has the useful exact decomposition

\[
M_\theta
=
1+3m-\frac{T_\theta}{3}.
\]

Define

\[
\widetilde M_\theta
:=
1+3m-\frac{\widetilde T_\theta}{3}.
\]

Then \(\widetilde M_\theta=M_\theta\) on squarefree \(h\).

The pointwise bound on \(B_\kappa\) is

\[
|B_\kappa(h)|
\le
\frac1W
\sum_{abc=h}|\Lambda(b)|
\le \tau_3(h)
\le \tau(h)^2.
\]

Thus

\[
|B_\kappa(h)|
\bigl(|M_\theta(h)|+|\widetilde M_\theta(h)|\bigr)
\ll \tau(h)^4.
\]

If \(h\) is rough and not squarefree, some prime \(p>z\) satisfies \(p^2\mid h\). Writing \(h=p^2t\), possibly with \(p\mid t\), gives

\[
\tau(p^2t)\le 3\tau(t).
\]

Consequently,

\[
\begin{aligned}
\sum_{\substack{h\le x\\P^-(h)>z\\h\text{ not squarefree}}}
\tau(h)^4
&\ll
\sum_{p>z}\sum_{t\le x/p^2}\tau(t)^4  \\
&\ll
\sum_{p>z}\frac{x}{p^2}(1+\log x)^{15}\\
&\ll \frac{xW^{15}}{z}.
\end{aligned}
\]

Therefore

\[
\sum_{\substack{h\in I,\ P^-(h)>z\\h\text{ not squarefree}}}
|w_hB_\kappa(h)|
\,|M_\theta(h)-\widetilde M_\theta(h)|
\ll
\frac{xW^{L+17}}{z}.
\]

This is a genuine \(x\log^C x/z\) estimate. Since

\[
\frac1z=\exp\left(-\frac{cW}{\log W}\right),
\]

it is \(O(x/W^{\mathcal E})\) for every fixed \(\mathcal E\), after choosing \(c>0\). Thus it is not an \(x^{o(1)}/z\) error.

It remains to estimate \(\widetilde M_\theta\). Put

\[
G_\theta(h):=1-\frac{\widetilde T_\theta(h)}3
=1-\tau(h)D_y(h)+P_y(h).
\]

Then

\[
\boxed{\widetilde M_\theta=3m+G_\theta.}
\]

Input (J) already supplies the marked estimate for \(m=(\tau-2)/2\). Hence it remains to prove

\[
\sum_{\substack{h\in I\\P^-(h)>z}}
w_hB_\kappa(h)G_\theta(h)
\ll_A \frac{x}{W^A}.
\]

The important feature is that \(G_\theta\) vanishes at primes.

---

## 4. Rough-sieve truncation

Let

\[
\mathcal S_k(h)
:=
\sum_{\substack{s\mid h\\s\text{ squarefree}\\p\mid s\Rightarrow p\le z\\\omega(s)\le k}}
\mu(s).
\]

Then

\[
1_{P^-(h)>z}=\mathcal S_k(h)+\mathcal E_k(h).
\]

Because

\[
|G_\theta(h)|\ll \tau(h)^2,
\qquad
|B_\kappa(h)|\le \tau(h)^2,
\]

the supplied truncation estimate with \(j=4\) gives

\[
\begin{aligned}
\sum_{h\le x}
|w_hB_\kappa(h)G_\theta(h)|\,|\mathcal E_k(h)|
&\ll
W^{L+2}
\sum_{h\le x}\tau(h)^4|\mathcal E_k(h)|\\
&\ll
xW^{L+17}K^{-k}(\log z)^{16K}.
\end{aligned}
\]

Now

\[
K^{-k}\le W^{-K\log K},
\qquad
\log z=\frac{cW}{\log W},
\]

so the preceding error is

\[
\ll
xW^{L+17+16K-K\log K},
\]

which is \(O(x/W^{\mathcal E})\) by the stated choice of \(K\).

If one instead bounds the short Vaughan convolutions after division by \(W\), the same \(j=4\) moment suffices:

\[
\frac{|(\mu_{\le v}*\log)(h)|}{W}\ll \tau(h),
\]

\[
\frac{|(\mu_{\le v}*\Lambda_{\le v}*1)(h)|}{W}
\ll \tau_3(h)\le \tau(h)^2,
\]

and \(|\Lambda_{\le v}(h)|/W\le1\). Thus no larger rough-sieve divisor moment is hidden.

---

## 5. Exact Vaughan expansion before absolute values

The exact identity is

\[
WB_\kappa
=
\Lambda
-\mu_{\le v}*\log
+\mu_{\le v}*\Lambda_{\le v}*1
-\Lambda_{\le v}.
\]

Since \(h\in I\) and \(v=x^\kappa<x/2\), the last term is identically zero:

\[
\Lambda_{\le v}(h)=0.
\]

Write

\[
V_1(h):=(\mu_{\le v}*\log)(h)
=
\sum_{\substack{d\mid h\\d\le v}}\mu(d)\log(h/d),
\]

and

\[
V_2(h):=(\mu_{\le v}*\Lambda_{\le v}*1)(h)
=
\sum_{\substack{d,e\le v\\de\mid h}}\mu(d)\Lambda(e).
\]

For the second row, set \(q=de\) and

\[
\alpha(q):=
\sum_{\substack{de=q\\d,e\le v}}\mu(d)\Lambda(e).
\]

Then

\[
V_2(h)=\sum_{\substack{q\mid h\\q\le v^2}}\alpha(q).
\]

The \(\Lambda\)-orientation is retained: the \(\Lambda\)-factor is specifically \(e\), while \(d\) carries \(\mu\). For a fixed row divisor \(r\),

\[
\begin{aligned}
\sum_{q\mid r}|\alpha(q)|
&\le
\sum_{de\mid r}\Lambda(e)\\
&=
\sum_{e\mid r}\Lambda(e)\tau(r/e)\\
&\le
\tau(r)\sum_{e\mid r}\Lambda(e)\\
&=
\tau(r)\log r\\
&\ll W\tau(r).
\end{aligned}
\]

Thus the \(\Lambda\)-weight costs only one fixed \(W\), not an additional unbounded divisor moment.

The identity is applied to the combined weight \(G_\theta=1-\tau D_y+P_y\), before taking absolute values. This preserves the cancellation on the direct \(\Lambda\)-row.

---

## 6. Direct \(\Lambda\)-row

The direct row is

\[
\sum_{\substack{h\in I\\P^-(h)>z}}
w_h\Lambda(h)G_\theta(h).
\]

If \(h=p\) is prime, then \(p>x/2>y\). The only divisor of \(p\) not exceeding \(y\) is \(1\), and the only ordered pair \(ab\mid p\) with \(a,b\le y\) is \((1,1)\). Hence

\[
D_y(p)=1,\qquad P_y(p)=1,
\]

and therefore

\[
G_\theta(p)=1-2+1=0.
\]

Thus actual primes contribute exactly zero.

The remaining \(\Lambda\)-support consists of prime powers \(p^r\), \(r\ge2\), which are squareful. The preceding squareful estimate, with the additional harmless factor \(\Lambda(p^r)\le W\), gives

\[
\sum_{\substack{h\in I,\ P^-(h)>z\\h=p^r,\ r\ge2}}
|w_h\Lambda(h)G_\theta(h)|
\ll_A \frac{x}{W^A}.
\]

So the direct row is harmless.

---

## 7. The short rows and the single-lcm reduction

After replacing the rough indicator by \(\mathcal S_k\), each short-row term has the form

\[
\sum_s\mu(s)
\sum_{\text{short factors}}
\sum_{h\in I,\ r\mid h}
w_h F(h)\cdot(\text{log or coefficient}),
\]

where

\[
r=\operatorname{lcm}(\text{slot divisor},\text{short-row divisor},s).
\]

The row divisor is always the actual lcm. Shared prime factors are not replaced by products, although products are used only for the upper bound on \(r\).

### The log row

For \(V_1\), the short divisor is \(d\le v\). The three pieces of \(G_\theta\) give:

\[
\begin{array}{c|c|c|c}
\text{term} & \text{row divisor }r & r\le & \text{preimage weight}\\ \hline
1
& \operatorname{lcm}(d,s)
& x^{\kappa+\varepsilon}
& \tau(r)^2\\[2mm]
-\tau(h)D_y(h)
& \operatorname{lcm}(A,d,s)
& x^{\theta+\kappa+\varepsilon}
& \tau(r)^3\\[2mm]
P_y(h)
& \operatorname{lcm}(AB,d,s)
& x^{2\theta+\kappa+\varepsilon}
& \tau(r)^4.
\end{array}
\]

Here \(A\le y\), respectively \(A,B\le y\), and the factor \(1/\tau(A)\) in \(D_y\) is retained but is bounded by \(1\). The ordered pairs in \(P_y\) satisfy \(AB\mid h\), hence \(AB\mid r\), and their number for fixed \(r\) is at most \(\tau(r)^2\).

The factor \(\log(h/d)\) is paid by partial summation. For any interval \(H\subset I\), define

\[
R_r(t)=
\sum_{\substack{h\in H,\ h\le t\\r\mid h}}w_h f(h),
\qquad f(h)=1\ \text{or}\ \tau(h).
\]

Then

\[
\sum_{\substack{h\in H\\r\mid h}}
w_hf(h)\log(h/d)
=
\log(x/d)R_r(x)
-\int_{x/2}^{x}R_r(t)\,\frac{dt}{t},
\]

up to the harmless lower-endpoint term. Thus it is bounded uniformly in \(H\) by \(W\sup_t|R_r(t)|\). This is exactly where the interval-supremum forms of (I) and (S) are used.

### The \(\mu\)-\(\Lambda\)-\(1\) row

For \(V_2\), the convolution divisor is \(q=de\le v^2\), and the remaining factor \(h/q\) is unique. The corresponding rows are

\[
\begin{array}{c|c|c|c}
\text{term} & \text{row divisor }r & r\le & \text{preimage weight}\\ \hline
1
& \operatorname{lcm}(q,s)
& x^{2\kappa+\varepsilon}
& W\tau(r)^2\\[2mm]
-\tau(h)D_y(h)
& \operatorname{lcm}(A,q,s)
& x^{\theta+2\kappa+\varepsilon}
& W\tau(r)^3\\[2mm]
P_y(h)
& \operatorname{lcm}(AB,q,s)
& x^{2\theta+2\kappa+\varepsilon}
& W\tau(r)^4.
\end{array}
\]

For example,

\[
\sum_{\substack{A\le y,\ A\mid r\\s\mid r}}
\frac1{\tau(A)}
\sum_{q\mid r}|\alpha(q)|
\ll W\tau(r)^3,
\]

and the two-slot term has one additional ordered-pair count, giving \(W\tau(r)^4\).

The one-slot rows use (S), because they contain the factor \(\tau(h)\). The constant and two-slot rows use (I). The required divisor bounds are

\[
\theta+2\kappa+\varepsilon<\eta
\]

and

\[
2\theta+2\kappa+\varepsilon<0.49,
\]

exactly as imposed above. The other rows have smaller exponents.

Thus, after choosing \(L\) sufficiently large to absorb the fixed \(W\)-factors from \(\log(h/d)\) and \(\log r\), the short rows satisfy, for every fixed \(\mathcal E\),

\[
\sum_{\substack{h\in I\\P^-(h)>z}}
w_hV_i(h)G_\theta(h)
\ll_{\mathcal E}\frac{x}{W^{\mathcal E}},
\qquad i=1,2.
\]

The highest fixed divisor preimage moment actually needed here is \(4\). One may take \(C_0=5\) in (S) and divisor exponent at least \(5\) in (I) to leave room for the fixed logarithmic losses.

Combining the direct row, the two short rows, the rough-sieve restoration, and the squareful surrogate proves

\[
\sum_{\substack{h\in I\\P^-(h)>z}}
w_hB_\kappa(h)G_\theta(h)
\ll_A \frac{x}{W^A}.
\]

Input (J)'s marked estimate for \(m=(\tau-2)/2\) then gives the same bound for \(\widetilde M_\theta=3m+G_\theta\), and the squareful replacement proves the actual marked estimate.

---

## 8. The resulting same-\(Q\) compensated identity

Let

\[
C_\theta(h):=1-M_\theta(h).
\]

Equivalently,

\[
\boxed{\;
C_\theta(h)
=
3-\frac32\tau(h)+\frac{T_\theta(h)}3
=
\frac{T_\theta(h)}3
-3\frac{\tau(h)-2}{2}.
\;}
\]

Using the unmarked identity from (J),

\[
\sum_{h\in I}w_h\Lambda(h)
=
W\sum_{\substack{h\in I\\P^-(h)>z}}w_hB_\kappa(h)
+O_R\left(\frac{x}{W^R}\right),
\]

and the proved marker estimate, we obtain

\[
\boxed{\;
\sum_{h\in I}w_h\Lambda(h)
=
W\sum_{\substack{h\in I\\P^-(h)>z}}
w_hB_\kappa(h)C_\theta(h)
+
O_A\left(\frac{x}{W^A}\right).
\;}
\]

To get endpoint error \(x/W^A\), prove the marker estimate with exponent \(A+1\), because its error is multiplied by \(W\). The error \(O_R(x/W^R)\) in the unmarked (J) identity is already at the \(\Lambda\)-scale and is not multiplied by \(W\).

The other errors multiplied once by \(W\) at the endpoint are:

- the squareful mismatch \(M_\theta-\widetilde M_\theta\);
- the rough-sieve restoration error;
- the direct prime-power row;
- the short Vaughan-row errors;
- the marked \((\tau-2)/2\) error used inside \(M_\theta\).

The parameter choices above leave one extra logarithmic power for precisely this final multiplication.

The relationship with the marked form of (J) is also transparent. If

\[
D(h):=2-\frac{\tau(h)}2=1-\frac{\tau(h)-2}{2},
\]

then (J) gives

\[
\sum_{h\in I}w_h\Lambda(h)
=
W\sum_{\substack{h\in I\\P^-(h)>z}}
w_hB_\kappa(h)D(h)
+O_R(x/W^R).
\]

The new residual is \(C_\theta=T_\theta/3-3(\tau-2)/2\), while the marker satisfies

\[
M_\theta
=
1+3\frac{\tau-2}{2}-\frac{T_\theta}{3}
=
1-C_\theta.
\]

Thus the new identity is another same-\(Q\) compensation of the same Vaughan support, not a new estimate for an unrestricted \(\tau_3\)-moment.

---

## 9. Exact local values

### Actual primes

If \(h=p\in I\), then \(p>y\), \(\tau(p)=2\), and the three ordered factorizations are

\[
(p,1,1),\quad(1,p,1),\quad(1,1,p).
\]

Hence \(T_\theta(p)=3\), so

\[
M_\theta(p)=0,\qquad C_\theta(p)=1.
\]

### Distinct semiprimes

Let \(h=pq\), \(p\ne q\). There are \(3^2=9\) assignments of the two primes to the three slots. Since there are only two primes, every ordered factorization has an empty slot, hence a factor \(1\le y\). Therefore

\[
T_\theta(pq)=9,
\]

and

\[
M_\theta(pq)=1,\qquad C_\theta(pq)=0.
\]

Thus the compensation also removes all squarefree semiprimes.

### Distinct three-prime products

Let \(h=pqr\) with distinct primes. There are \(3^3=27\) ordered assignments.

If all three primes exceed \(y\), a factor is \(\le y\) precisely when it is empty. The six surjections onto the three slots are the only assignments with no empty slot. Hence

\[
T_\theta(pqr)=27-6=21,
\]

and

\[
M_\theta(pqr)=3,\qquad C_\theta(pqr)=-2.
\]

If at least one of the primes is \(\le y\), the 21 assignments with an empty slot are included, and each of the remaining six assignments has the three primes as singleton factors. At least one singleton is then \(\le y\). Therefore all 27 assignments are included:

\[
T_\theta(pqr)=27,
\]

and

\[
\boxed{\;
M_\theta(pqr)=1,\qquad C_\theta(pqr)=0.
\;}
\]

Thus the exact physical squarefree three-prime sector removed by the coefficient is

\[
\boxed{\;
\left\{
h=pqr:
\begin{array}{l}
p,q,r\text{ distinct},\\
P^-(h)>z,\\
\min\{p,q,r\}\le y
\end{array}
\right\}.
\;}
\]

The complementary all-large three-prime sector remains with coefficient \(-2\).

The size regime

\[
\kappa<\log_x p<\theta
\]

is nonempty. For example, choose any \(\alpha\in(\kappa,\theta)\) and set the other two logarithmic sizes near

\[
\frac{1-\alpha}{2}.
\]

Since \(3\theta<1\),

\[
\frac{1-\alpha}{2}>\theta.
\]

Also, for large \(x\),

\[
\frac{c}{\log W}<\kappa,
\]

so such a \(p\) is automatically \(>z\). In this regime the local coefficient is still \(C_\theta(pqr)=0\).

### Higher squarefree products

For squarefree \(h\) with \(r=\omega(h)\), the exact residual is

\[
C_\theta(h)
=
3-3\cdot 2^{r-1}+\frac{T_\theta(h)}3,
\]

or, equivalently,

\[
M_\theta(h)
=
-2+3\cdot 2^{r-1}
-2^r
\sum_{\substack{a\mid h\\a\le y}}2^{-\omega(a)}
+
\sum_{\substack{a,b\le y\\ab\mid h}}1.
\]

If every prime factor exceeds \(y\), then the excluded assignments are exactly the surjections of the \(r\) primes onto the three slots. Thus

\[
T_\theta(h)=3^r-\bigl(3^r-3\cdot2^r+3\bigr)
=3\cdot2^r-3,
\]

and therefore

\[
\boxed{\;
M_\theta(h)=2^{r-1}-1,\qquad
C_\theta(h)=2-2^{r-1}.
\;}
\]

If exactly one prime factor is \(\le y\) and all others exceed \(y\), the same counting gives \(M_\theta(h)=1\), hence \(C_\theta(h)=0\).

The weight can genuinely change sign on higher squarefree products. For example, let

\[
h=pqrs
\]

with \(p,q\le y\), \(r,s>y\), and \(pq>y\). The only ordered assignments whose three factors all exceed \(y\) are the six assignments in which \(p,q\) occupy one slot together and \(r,s\) occupy the other two slots singly. Thus

\[
T_\theta(h)=81-6=75,
\]

and

\[
M_\theta(h)=-2+24-\frac{75}{3}=-3,
\qquad
C_\theta(h)=4.
\]

If instead \(pq\le y\), then every ordered assignment has a factor at most \(y\), so

\[
T_\theta(h)=81,\qquad
M_\theta(h)=-5,\qquad
C_\theta(h)=6.
\]

Thus no sign or cancellation is being assumed on the higher squarefree residual.

---

## 10. Prime powers

For \(h=p^r\), let

\[
m=\left\lfloor\frac{\log y}{\log p}\right\rfloor.
\]

Since \(h>x/2>y\), one has \(m<r\). Ordered factorizations correspond to

\[
i+j+k=r,\qquad i,j,k\ge0,
\]

and the factor \(p^i\) is at most \(y\) precisely when \(i\le m\). Hence

\[
T_\theta(p^r)
=
\binom{r+2}{2}
-
\binom{r-3m-1}{2}_+,
\]

where the second binomial is interpreted as zero if its upper parameter is \(<2\). Therefore

\[
M_\theta(p^r)
=
-2+\frac32(r+1)
-\frac13\left[
\binom{r+2}{2}
-\binom{r-3m-1}{2}_+
\right].
\]

In particular, if \(p>y\), then \(m=0\), \(T_\theta(p^r)=3r\), and

\[
\boxed{\;
M_\theta(p^r)=\frac{r-1}{2}.
\;}
\]

This is zero at \(r=1\), as required, and is nonzero for genuine prime powers. Those are precisely the surviving direct-\(\Lambda\) terms, and they are absorbed by the squareful \(xW^C/z\) estimate.

---

## 11. What remains open

The argument establishes only the marked estimate and the resulting compensated identity. It does not establish any of the following:

1. **No cancellation of the removed sectors.**  
   The coefficient \(C_\theta\) vanishes on squarefree semiprimes and on squarefree three-prime products having at least one prime factor \(\le y\). This does not imply
   \[
   \sum_{\text{those }h}w_hB_\kappa(h)
   \]
   is small or cancels.

2. **The all-large three-prime sector remains.**  
   For squarefree \(pqr\) with all three primes \(>y\),
   \[
   C_\theta(pqr)=-2.
   \]
   No estimate or cancellation is asserted for that sector.

3. **No full \(\tau_3\) short-row estimate.**  
   The proof works because:
   - the one-small-slot term becomes a \(\tau(h)\)-weighted row with divisor at most \(x^{\theta+2\kappa+\varepsilon}<x^\eta\);
   - the two-small-slot term is Type I with divisor at most \(x^{2\theta+2\kappa+\varepsilon}<x^{0.49}\);
   - the three-small-slot intersection is empty because \(3\theta<1\).

   Nothing here treats an unrestricted short-row \(\tau_3\)-moment.

4. **Higher squarefree residuals remain signed.**  
   The exact divisor-sum formula above is available, but no positivity, prime independence, or cancellation is claimed.

5. **Conditional status.**  
   The conclusion inherits exactly the GRH/ABL and other analytical premises already present in (I), (S), and (J). No new Goldbach-type bound or conjectural independence is used.

Thus, within the stated hypotheses, there is no failed estimate: the actual marked estimate holds, and the same-\(Q\) residual is the compensated identity with \(C_\theta=1-M_\theta\).
