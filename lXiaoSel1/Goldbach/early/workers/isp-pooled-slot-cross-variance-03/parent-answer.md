## Conclusion

Averaging over the complete injection orbit does recover the first-order multiplier cancellation:

\[
f_1(0)=f_1(1)=f_1(2)=1.
\]

The squared residual has a positive mixed second difference

\[
f_2(2)-2f_2(1)+f_2(0)
=\frac{148}{25M(M-1)}.
\]

Thus it detects a mixed \(P\)-\(R\) hit. However, after weighting by \(a_n\), the pooled difference is exactly

\[
\frac{148}{25M(M-1)}
\sum_{\ell\in P}\sum_{q\in R}A_{\ell q}.
\]

Normalizing the coefficient to one merely returns the original mixed sum. Hence the random symmetric pooling supplies no new distribution estimate or normalized saving. This is an exact algebraic identity, not an arithmetic cancellation theorem.

---

## 1. Geometry and the mixed moduli

Let

\[
U=N^{2/5},\qquad
V=\frac{3N}{5U}=\frac35N^{3/5},\qquad
UV=\frac35N.
\]

The prime labels lie in

\[
\ell\in P:\quad N^{2/5}<\ell\le \frac{11}{10}N^{2/5},
\]

and

\[
q\in R:\quad
\frac35N^{3/5}<q\le \frac{33}{50}N^{3/5}.
\]

For sufficiently large \(N\), the two intervals are disjoint, and every prime in their union exceeds \(N^{1/3}\). Therefore an \(n<N\) has at most two distinct hits in \(P\cup R\). Repeated powers do not increase the hit count.

For every cross pair,

\[
\frac35N<\ell q\le \frac{363}{500}N.
\]

The upper inequality is strict for the stated prime intervals. Indeed, if \(11U/10\) were an integer, then \(N^{2/5}\) would be rational, forcing \(N=m^5\); then \(11m^2/10\) being integral forces \(10\mid m\), making the endpoint even and greater than \(2\). The same argument applies to

\[
\frac{11V}{10}=\frac{33m^3}{50}.
\]

In any case,

\[
\frac{363}{500}N<N-3
\]

for sufficiently large \(N\), while \(3N/5>N/2\). Thus every \(\ell q\) is an odd integer in the prescribed interval. Moreover,

\[
2\ell q>\frac65N>N,
\]

so the only multiple of \(\ell q\) in the interval is \(\ell q\) itself. Hence

\[
\boxed{A_{\ell q}=a_{\ell q}
=\mathbf 1_{\,N-\ell q\ {\rm prime}}}
\qquad(\ell\in P,\ q\in R).
\]

Also,

\[
\ell^2>N^{4/5}>\frac{33}{50}N^{3/5}\ge q
\]

for sufficiently large \(N\), so every such \(\ell\) is excluded as an \(r\)-factor at \(a=3/2\).

### Divisors of \(N\)

The restriction removing prime divisors of \(N\) discards exactly the cases

\[
\ell\mid N\quad\text{or}\quad q\mid N.
\]

These do not remove a positive cross term. For example, if \(\ell\mid N\), then

\[
\ell\mid N-\ell q.
\]

But

\[
N-\ell q>\frac{137}{500}N>\ell
\]

for sufficiently large \(N\), so the complement is composite. The same applies if \(q\mid N\), since \(137N/500>q\) eventually. Thus every discarded cross product has \(A_{\ell q}=0\).

---

## 2. Exact moment calculation

There are \(57\) source slots:

\[
-1,\quad 1,\quad
25\text{ copies of }i/5,\quad
25\text{ copies of }-i/5,\quad
5\text{ zeros}.
\]

After padding to \(M\) slots, there are \(M-52\) zeros in total.

The relevant source moments are

\[
\sum_j u_j=0,
\]

\[
\sum_j u_j^2
=1+1+25\left(\frac{i}{5}\right)^2
 +25\left(-\frac{i}{5}\right)^2
=2-1-1=0,
\]

whereas the modulus moments do not vanish:

\[
\sum_j |u_j|^2
=1+1+\frac{50}{25}=4,
\]

and

\[
\sum_j |u_j|^4
=1+1+\frac{50}{625}
=2+\frac{2}{25}
=\frac{52}{25}.
\]

Thus the complex-square cancellation \(\sum u_j^2=0\) is not a cancellation of squared norms.

### Ordered sampling denominators

For a label set \(C\) of size \(k\), the complete injection orbit has

\[
(M)_k=M(M-1)\cdots(M-k+1)
=\frac{M!}{(M-k)!}
\]

elements. For any fixed one or two hit labels, their assigned slots are uniformly distributed over the ordered distinct pairs

\[
\frac1M\sum_s,\qquad
\frac1{M(M-1)}\sum_{s\ne t},
\]

respectively. This remains true after extending a fixed assignment to all remaining labels; no independence assumption is involved.

### First observable

For \(h=0\), \(F=1\), so \(f_1(0)=1\).

For \(h=1\),

\[
f_1(1)=1-\frac1M\sum_su_s=1.
\]

For \(h=2\),

\[
F=(1-u_s)(1-u_t)
=1-u_s-u_t+u_su_t.
\]

Now

\[
\frac1{M(M-1)}\sum_{s\ne t}u_su_t
=
\frac{\left(\sum_su_s\right)^2-\sum_su_s^2}{M(M-1)}
=0.
\]

Therefore

\[
\boxed{f_1(0)=f_1(1)=f_1(2)=1.}
\]

This cancellation is pointwise in the actual integer \(n\): it depends only on its number of active labels, not on arithmetic independence of primes. It also shows that averaging does not distinguish the prime \(n=541\) from the mixed semiprime \(n=793\) in the first observable.

### Squared residual

For \(h=0\),

\[
f_2(0)=0.
\]

For \(h=1\),

\[
|F-1|^2=|u_s|^2,
\]

so

\[
\boxed{f_2(1)=\frac4M.}
\]

For \(h=2\), put

\[
g_s=|1-u_s|^2.
\]

Because \(f_1(2)=1\),

\[
f_2(2)
=\mathbb E_\pi |F|^2-1.
\]

The values of \(g_s\) are:

- \(0\) at \(u=1\);
- \(4\) at \(u=-1\);
- \(26/25\) at each of the fifty \(\pm i/5\) slots;
- \(1\) at the \(M-52\) zero slots.

Hence

\[
\sum_sg_s=M+4,
\]

and

\[
\sum_sg_s^2
=16+50\left(\frac{26}{25}\right)^2+(M-52)
=M+\frac{452}{25}.
\]

Therefore

\[
\mathbb E_\pi |F|^2
=
\frac{(M+4)^2-\left(M+\frac{452}{25}\right)}
     {M(M-1)},
\]

and so

\[
\boxed{
f_2(2)
=\frac{8M-\frac{52}{25}}{M(M-1)}
=\frac8M+\frac{148}{25M(M-1)}.
}
\]

Equivalently,

\[
\boxed{
f_2(h)=\frac4M h+
\frac{148}{25M(M-1)}\binom h2
\qquad(h=0,1,2).
}
\]

The additional zero padding leaves \(f_1\) unchanged but dilutes \(f_2\).

---

## 3. Exact mixed contrast

Define

\[
J_f(n)
=f(h_P(n)+h_R(n))-f(h_P(n))-f(h_R(n))+f(0).
\]

Because \(h_P+h_R\le2\), the only nonzero case is \(h_P=h_R=1\). Thus, for every symmetric hit-count observable,

\[
J_f(n)
=
\bigl(f(2)-2f(1)+f(0)\bigr)
\mathbf 1_{\{h_P(n)=h_R(n)=1\}}.
\]

For \(f_1\),

\[
\boxed{J_{f_1}(n)=0.}
\]

For \(f_2\), put

\[
c_M:=\frac{148}{25M(M-1)}>0.
\]

Then

\[
\boxed{
J_{f_2}(n)
=c_M\mathbf 1_{\{h_P(n)=h_R(n)=1\}}.
}
\]

Since a mixed hit must be \(n=\ell q\), uniquely,

\[
J_{f_2}(n)
=c_M\mathbf 1_{\{n=\ell q\text{ for some }\ell\in P,q\in R\}}.
\]

Without the \(a_n\)-weight, this counts every raw rectangle product:

\[
\sum_{n\in I_N}J_{f_2}(n)=c_M|P||R|.
\]

To count Goldbach representations, one must include \(a_n\):

\[
\sum_{n\in I_N}a_nJ_{f_2}(n)
=
c_M\sum_{\ell\in P}\sum_{q\in R}A_{\ell q}.
\]

Thus the raw coefficient on every \(A_{\ell q}\) is exactly \(c_M\), with no dependence on \(\ell\) or \(q\).

### Pooled form

Let

\[
H_C:=\sum_{n\in I_N}a_nh_C(n)
=\sum_{\ell\in C}A_\ell
\]

and

\[
B_C:=\sum_{n\in I_N}a_n\binom{h_C(n)}2
=\sum_{\{\ell,m\}\subset C}A_{\ell m}.
\]

Repeated prime powers do not occur in \(B_C\), because only distinct labels are counted. Then

\[
\mathcal V_C
:=\sum_{n\in I_N}a_nf_2(h_C(n))
=
\frac4M H_C+c_MB_C.
\]

Since \(P\) and \(R\) are disjoint,

\[
H_{P\cup R}=H_P+H_R
\]

and

\[
B_{P\cup R}=B_P+B_R+
\sum_{\ell\in P}\sum_{q\in R}A_{\ell q}.
\]

Consequently,

\[
\boxed{
\mathcal V_{P\cup R}-\mathcal V_P-\mathcal V_R
=
c_M\sum_{\ell\in P}\sum_{q\in R}A_{\ell q}.
}
\]

This is an exact identity over the complete assignment orbit.

### Normalization obstruction

To make one physical mixed pair have coefficient one, divide by \(c_M\):

\[
\frac1{c_M}
=\frac{25M(M-1)}{148}.
\]

Indeed,

\[
\frac{\mathcal V_C}{c_M}
=
\frac{25(M-1)}{37}H_C+B_C,
\]

and hence

\[
\boxed{
\frac{25M(M-1)}{148}
\left(\mathcal V_{P\cup R}-\mathcal V_P-\mathcal V_R\right)
=
\sum_{\ell\in P}\sum_{q\in R}A_{\ell q}.
}
\]

Every \(A_{\ell q}\) now has coefficient exactly \(1\). The \(O(M^{-2})\) raw signal therefore gives no normalized saving. If the raw pooled contrast has error \(\varepsilon\), the normalized error is

\[
\frac{25M(M-1)}{148}\varepsilon.
\]

Any error or distribution loss is amplified by the same normalization needed to recover the target count.

---

## 4. Finite fixture \(N=1004\)

Take the manually specified pools

\[
P=\{13\},\qquad R=\{61\},\qquad M=57.
\]

Then

\[
793=13\cdot61,\qquad 1004-793=211,
\]

and

\[
541\text{ is prime},\qquad 1004-541=463.
\]

Both \(541\) and \(793\) lie in the required interval. Also \(13^2>61\).

For \(M=57\),

\[
c_{57}
=\frac{148}{25\cdot57\cdot56}
=\frac{37}{19950}.
\]

Moreover,

\[
f_2(1)=\frac4{57}=\frac{1400}{19950},
\]

and

\[
f_2(2)
=\frac8{57}+\frac{37}{19950}
=\frac{2837}{19950}.
\]

Thus:

- At \(n=541\), \(h_P=h_R=0\), so
  \[
  f_1=1,\qquad f_2=0,\qquad J_{f_1}=J_{f_2}=0.
  \]

- At \(n=793\), \(h_P=h_R=1\), so
  \[
  J_{f_1}=1-1-1+1=0,
  \]
  while
  \[
  J_{f_2}
  =\frac{2837-1400-1400}{19950}
  =\frac{37}{19950}>0.
  \]

Here

\[
A_{13\cdot61}=A_{793}=1,
\]

and the normalized contrast returns \(1\). This fixture is only an algebraic finite test; its manually chosen singleton pools are not claimed to be the asymptotic pools generated by \(U=N^{2/5}\) and \(V=3N/(5U)\).

---

## 5. Symmetric observables and pooling

For any observable \(f\) depending only on \(h\in\{0,1,2\}\),

\[
f(h)
=f(0)+\bigl(f(1)-f(0)\bigr)h
+\bigl(f(2)-2f(1)+f(0)\bigr)\binom h2.
\]

Therefore its pooled value has the form

\[
\sum_n a_nf(h_C(n))
=
f(0)T+\bigl(f(1)-f(0)\bigr)H_C+\Delta_fB_C,
\]

where \(T=\sum_na_n\) and

\[
\Delta_f=f(2)-2f(1)+f(0).
\]

Taking the \(P\cup R\), \(P\), \(R\) inclusion-exclusion difference cancels the \(T\), \(H_C\), \(B_P\), and \(B_R\) terms, leaving

\[
\boxed{
\Delta_f\sum_{\ell\in P}\sum_{q\in R}A_{\ell q}.
}
\]

Thus every symmetric observable has the same mixed target up to the scalar \(\Delta_f\). Some may have zero or negative scalar, but no choice of symmetric pooling creates a different correlation or a new physical moment.

For the present observables,

\[
\Delta_{f_1}=0,\qquad
\Delta_{f_2}=c_M.
\]

This rules out a lower distribution cost from symmetry or pooling alone. A genuinely different statistic would have to retain label identity or use a new joint arithmetic moment, together with an independently justified sign and bound. None is supplied here.

---

## 6. Prime-slot counts and distribution ranges

Using the prime number theorem in the fixed-relative-length intervals,

\[
|P|
=\left(\frac14+o(1)\right)\frac{N^{2/5}}{\log N},
\]

and

\[
|R|
=\left(\frac1{10}+o(1)\right)\frac{N^{3/5}}{\log N}.
\]

Removing prime divisors of \(N\) changes these counts by only \(O(\log N)\), hence negligibly. Therefore, with

\[
K:=|P|+|R|,
\]

one has

\[
K=\left(\frac1{10}+o(1)\right)\frac{N^{3/5}}{\log N}.
\]

A minimal choice

\[
M=\max(57,K)
\]

therefore satisfies

\[
M=\left(\frac1{10}+o(1)\right)\frac{N^{3/5}}{\log N}.
\]

The direct rectangle has

\[
|P||R|
=\left(\frac1{40}+o(1)\right)\frac{N}{\log^2N}
\]

candidate products.

The modulus ranges are:

\[
\begin{array}{c|c}
\text{modulus} & \text{range}\\ \hline
\ell\in P &
N^{2/5}<\ell\le \frac{11}{10}N^{2/5}\\[2mm]
q\in R &
\frac35N^{3/5}<q\le \frac{33}{50}N^{3/5}\\[2mm]
\ell q &
\frac35N<\ell q<\frac{363}{500}N.
\end{array}
\]

In particular, every \(q\in R\) eventually satisfies

\[
q>\frac35N^{3/5}>N^{1/2},
\]

so all such \(q\) lie above a level \(N^{1/2}/\log^B N\) for fixed \(B\ge0\). A distribution estimate restricted to that level does not cover the \(R\)-moduli. The cross moduli \(\ell q\asymp N\) are at a still higher distribution level. No theorem has been supplied that extends a sieve or Type II estimate to either range.

---

## 7. What first-order hit data can actually provide

The normalized \(f_2\) contrast itself does not avoid the mixed pair information: it is exactly the mixed sum. Its linear part, involving the first-order \(A_\ell\), cancels in the contrast.

There is, however, an elementary labeled-incidence bound. For fixed \(\ell\in P\), distinct \(q\in R\) give distinct products \(\ell q\). Every positive \(A_{\ell q}\) contributes one term to \(A_\ell\). Hence

\[
\sum_{q\in R}A_{\ell q}\le \min\{A_\ell,|R|\}.
\]

Therefore

\[
\boxed{
\sum_{\ell\in P}\sum_{q\in R}A_{\ell q}
\le
\sum_{\ell\in P}\min\{A_\ell,|R|\}.
}
\]

This is no weaker than either

\[
\sum_{\ell\in P}A_\ell
\]

or

\[
|P||R|,
\]

and can be strictly smaller if individual \(A_\ell\) are small or zero. It may be combined with the symmetric \(R\)-bound and the support sets

\[
P_+=\{\ell\in P:A_\ell>0\},\qquad
R_+=\{q\in R:A_q>0\},
\]

for example through

\[
|P_+||R_+|,
\qquad
\sum_{\ell\in P}\min\{A_\ell,|R_+|\}.
\]

The information comes solely from nonnegative incidence and unique factorization, not from the random weights or the source multiplier. If only upper bounds \(\overline A_\ell\ge A_\ell\) are independently available, one may replace \(A_\ell\) by \(\overline A_\ell\). No such estimates are assumed here, and no strict asymptotic improvement over the basic caps is proved.

Thus first-order data can sometimes reduce the enumeration, but the symmetric pooled variance does not supply that information. For the \(R\)-side, one would need \(A_q\) at moduli above \(N^{1/2}\), which is precisely the unverified distribution issue.

---

## 8. Self-audit

### Exact facts established here

- The supplied weights satisfy
  \[
  \sum u_j=\sum u_j^2=0,
  \quad
  \sum|u_j|^2=4,
  \quad
  \sum|u_j|^4=\frac{52}{25}.
  \]
- The full-orbit expectations are
  \[
  f_1(0)=f_1(1)=f_1(2)=1,
  \]
  \[
  f_2(0)=0,\quad f_2(1)=\frac4M,\quad
  f_2(2)=\frac8M+\frac{148}{25M(M-1)}.
  \]
- The weighted mixed contrast is exactly
  \[
  c_M\sum_{\ell,q}A_{\ell q}.
  \]
- Every symmetric hit-count observable has the same target up to its scalar second difference.
- The finite \(N=1004\) calculations are exact.

### Source theorem versus new construction

- The algebraic list and its first two complex moments come from the supplied source data.
- The uniform injection of actual prime labels into slots is a new randomization. The supplied description says the source paper does not randomize prime labels.
- The source's fiber measure and mean-square argument do not automatically apply to this new injection measure.
- No source error is proved by these calculations. A claim that the paper itself randomizes prime labels would be unsupported by the supplied source description.

### Proven errors in proposed inferences

- Equating \(\sum u_j^2=0\) with \(\sum|u_j|^2=0\) is false.
- The previous fixed-slot embedding can give \(F=1\) on both the prime and semiprime strata; averaging \(f_1\) still gives \(1\) on both.
- A nonnegative variance does not by itself give an upper bound on the mixed sum.

### Unverified hypotheses not used

- No independence of actual primes is assumed.
- No distribution theorem is extended to \(q\in R\) or to \(\ell q\asymp N\).
- No cancellation of \(\sum A_{\ell q}\) is assumed.
- No Type II correlation is asserted.
- No positive prime-or-two-prime lower mass is supplied.

### Scope

The rectangle argument is for sufficiently large even \(N\), apart from the separate finite fixture. The fixture is not an asymptotic test. Even a proved upper bound on this forbidden semiprime rectangle would not by itself prove a new \(G(a)\): that would require the full all-even-\(N\) existence implication and an independently established positive allowed-representation mass. No new Goldbach exponent follows from this probe.
