## Screening verdicts

- **CAP finite:** The capped minima \(12\) and \(21\), and uncapped minima \(0\), are correct. The supplied execution receipt also gives physical objectives \(19\) and \(37\). Thus the parent answer’s statement that the physical objectives were not supplied is now outdated. The receipt’s target code matches the definitions in the question.
- **CAP fixed wheel:** The CRT cube-multiple construction is valid and gives an eventual zero-cost synthetic measure for every fixed even wheel, under the stated interval and exceptional-prime hypotheses. One repair is needed in the elementary auxiliary-wheel argument: primes equal to an auxiliary \(q_i\) must either be excluded explicitly or charged by an additional \(O(k)\) term.
- **CAP growing wheel:** The displayed \(L_y\) regime is valid and nonvacuous, though very expensive. It does not cover arbitrary growing wheels or all auxiliary cube levels.
- **POOL:** The ordered-slot moments and contrast
  \[
  \frac{148}{25M(M-1)}
  \]
  are correct. After normalization, every mixed \(A_{\ell q}\) has coefficient exactly \(1\). Therefore the small raw variance is dilution, not an arithmetic saving.
- **POOL incidence refinement:** A valid labeled incidence cap exists, but no guaranteed strict asymptotic improvement is proved. Symmetric pooling itself supplies none.
- **Decision:** Stop treating either fixed-residue cap positivity or symmetric hit-count pooling as an asymptotic mechanism. Continue only with the finite cap LP as a diagnostic, or with genuinely labeled incidence data whose cost and estimates are supplied independently.

No source error, new Goldbach exponent, or impossibility theorem follows.

---

# 1. CAP: exact finite fibre

## 1.1 Execution-target audit

I did not rerun the script. Inspection shows that its target agrees with the question:

- `target(n,1)` is exactly \(B_1(n)=1_{\{n\text{ prime}\}}\).
- For \(a=3/2\), every possible smaller prime factor \(r\le\sqrt n\) is tested, together with primality of \(n/r\) and
  \[
  r^2\le n/r.
  \]
  This is exactly \(B_{3/2}(n)=1\) for primes or admissible semiprimes \(rq\).
- `actual_score` tests both \(1000-n\) prime and the relevant target, so its reported \(19\) and \(37\) are physical objectives, not LP minima.

The omitted residue cells indeed have zero physical mass: every complement lies in \([101,499]\), so a prime complement is coprime to \(30\), and \(1000-n\) can occupy only the eight listed residue classes modulo \(30\).

## 1.2 Reusable capped-cell lemma

Let \(C\) be a finite cell, \(s=|C|\), let \(B:C\to\{0,1\}\), and let

\[
d=\#\{n\in C:B(n)=0\},\qquad
A=\sum_{n\in C}\rho_n,
\]

where \(A\in[0,s]\). Then

\[
\boxed{
\min_{\substack{\rho\ge0,\ \rho_n\le1\\ \sum_C\rho_n=A}}
\sum_{n\in C}B(n)\rho_n
=(A-d)_+.
}
\tag{1}
\]

For integral \(A\), a binary witness is obtained by filling bad atoms first, then good atoms.

### Proof

The bad atoms can carry total mass at most \(d\), so at least \((A-d)_+\) mass must lie on good atoms. This gives the lower bound. Filling all available bad atoms first attains it.

The cap-aware dual is

\[
\max_{y\in\mathbb R,\ \eta_n\ge0}
Ay-\sum_{n\in C}\eta_n
\]

subject to

\[
y-\eta_n\le B(n).
\]

For feasible \(\rho\),

\[
Ay=\sum_C y\rho_n
\le \sum_C(B(n)+\eta_n)\rho_n
\le \sum_C B(n)\rho_n+\sum_C\eta_n,
\]

where the last step uses \(\rho_n\le1\). Thus the dual objective is a lower bound.

For fixed \(y\), the least admissible cap charge is

\[
d\,y_+ +(s-d)(y-1)_+.
\]

Hence the cell dual value is

\[
g(y)=Ay-dy_+-(s-d)(y-1)_+.
\]

It equals

\[
g(y)=
\begin{cases}
Ay,&y\le0,\\
(A-d)y,&0\le y\le1,\\
(A-s)y+s-d,&y\ge1.
\end{cases}
\]

Since \(0\le A\le s\), its maximum is \((A-d)_+\). An explicit optimal choice is \(y=1\) when \(A>d\), with \(\eta_n=1\) on bad atoms and \(0\) elsewhere; otherwise take \(y=0\).

For the uncapped problem, a positive-mass cell has minimum \(0\) if it contains a bad atom, and minimum \(A\) if it contains none.

## 1.3 Finite certificates

The overloaded cells are

\[
E_1=\{11,17,23,29\},
\]

giving

\[
(9-7)+(8-4)+(9-6)+(10-7)=2+4+3+3=12,
\]

and

\[
E_{3/2}=\{3,9,11,17,23,29\},
\]

giving

\[
(9-6)+(7-6)+(9-5)+(8-3)+(9-5)+(10-6)
=3+1+4+5+4+4=21.
\]

Every displayed positive-mass cell contains at least one bad atom, so uncapped witnesses concentrate the full cell mass on one bad raw atom. Therefore

\[
\boxed{
M^{\rm uncapped}_1=M^{\rm uncapped}_{3/2}=0,\qquad
M^{\rm capped}_1=12,\qquad
M^{\rm capped}_{3/2}=21.
}
\]

The receipt gives

\[
\boxed{\text{physical objectives}=19\text{ and }37,}
\]

so the fibre bounds are strict:

\[
19>12,\qquad 37>21.
\]

They certify lower bounds for the actual sequence, not equalities.

## 1.4 Hand check of cell \(17\)

The cell is

\[
527,557,587,617,647,677,707,737,767,797,827,857,887.
\]

Its composite members are

\[
527=17\cdot31,\quad
707=7\cdot101,\quad
737=11\cdot67,\quad
767=13\cdot59.
\]

Trial division by primes through \(\sqrt n\) confirms that the remaining nine are prime. Thus \(b_{17}=4\). For \(B_{3/2}\),

\[
7^2\le101,
\]

so \(707\) is good, while

\[
17^2>31,\qquad 11^2>67,\qquad 13^2>59,
\]

so \(527,737,767\) are bad. Hence \(c_{17}=3\).

The complements are

\[
473=11\cdot43,\quad
413=7\cdot59,\quad
323=17\cdot19,\quad
203=7\cdot29,\quad
143=11\cdot13,
\]

and the remaining complements

\[
443,383,353,293,263,233,173,113
\]

are prime by trial division. Thus \(A_{17}=8\), agreeing with the row.

---

# 2. CAP: fixed-wheel CRT countermodel

## 2.1 CRT cube-supply lemma

Let \(L\) be even, \(N\) even, and let \(J_N\) consist of the odd integers in an interval of length \(H\) contained in

\[
\left(\frac N2,\frac{9N}{10}\right].
\]

Its reflected interval

\[
I_N=N-J_N
\]

has the same length and lies in

\[
\left[\frac N{10},\frac N2\right).
\]

For a residue \(j\bmod L\), the actual mass is

\[
A_j(N)
=
\#\{p\in I_N:p\text{ prime},\ p\equiv N-j\pmod L\}.
\]

If

\[
\frac N{10}>P^+(L),
\]

then no prime in \(I_N\) divides \(L\). Consequently:

- \(A_j(N)=0\) if \((N-j,L)>1\);
- otherwise \(N-j\) is a reduced residue class modulo \(L\).

Choose distinct primes \(\ell,u\nmid L\). For each \(j\), impose

\[
n\equiv j\pmod L,\qquad
n\equiv0\pmod{\ell^3},\qquad
n\equiv N\pmod u.
\tag{2}
\]

Because the moduli are pairwise coprime, (2) is one class modulo

\[
M=L\ell^3u.
\]

Since \(L\) is even and \(j\) is odd, every solution is odd. The number of such points in \(J_N\) is at least

\[
\left\lfloor\frac{H}{L\ell^3u}\right\rfloor.
\]

Every such \(n\) satisfies

\[
\ell^3\mid n,
\]

so

\[
\Omega(n)\ge3
\]

with multiplicity. Therefore \(n\) is neither prime nor a semiprime \(rq\). It is bad for both requested targets, and more generally for every target in the stated family with \(a\le2\).

Also,

\[
u\mid N-n.
\]

If \(N/10>u\), then \(N-n>u\), so every corresponding complement is composite. Thus the witness is visibly synthetic. One may omit this condition by setting \(u=1\).

Distinct selected points carry mass \(1\), and different \(j\)-classes are disjoint, so all caps and all original residue totals are respected simultaneously.

## 2.2 Brun–Titchmarsh demand bound

For a reduced class \(a\bmod L\), interval Brun–Titchmarsh gives

\[
\pi(x+H;L,a)-\pi(x;L,a)
\le
\frac{2H}{\phi(L)\log(H/L)},
\qquad H>L.
\]

Thus, uniformly in every potentially nonzero cell,

\[
A_j(N)\le
\frac{2H}{\phi(L)\log(H/L)}.
\]

A sufficient zero-cost condition is therefore

\[
\boxed{
\left\lfloor\frac{H}{L\ell^3u}\right\rfloor
\ge
\frac{2H}{\phi(L)\log(H/L)}
}
\tag{3}
\]

together with

\[
H>L,\qquad
\frac N{10}>\max(P^+(L),u).
\]

A cleaner stronger condition is

\[
\boxed{
\frac{H}{L\ell^3u}-1
\ge
\frac{2H}{\phi(L)\log(H/L)}.
}
\tag{4}
\]

Writing

\[
x=\frac HL,\qquad R=\frac L{\phi(L)},\qquad C=\ell^3u,
\]

condition (4) becomes

\[
\frac1C-\frac1x\ge\frac{2R}{\log x}.
\tag{5}
\]

For example, it holds if

\[
x\ge4C,\qquad \log x\ge4RC.
\tag{6}
\]

Indeed, the left side of (5) is at least \(3/(4C)\), while the right side is at most \(1/(2C)\).

## 2.3 Fixed-wheel quantifier

For fixed even \(L\), choose fixed \(\ell,u\nmid L\). If \(H\) is comparable to \(N\), then \(H/L\to\infty\), so (6) eventually holds. The exceptional-prime inequalities also eventually hold.

Therefore:

\[
\boxed{
\begin{array}{l}
\text{For every fixed even }L,\text{ every sufficiently large even }N,\\
\text{and every interval family of the stated type, the capped model}\\
\text{using only the actual residue totals has a zero-cost synthetic measure.}
\end{array}}
\]

This is a statement about the residue-total fibre only. It does not preserve the physical locations of prime complements or shorter-interval counts.

## 2.4 Elementary fixed-wheel alternative, with repair

Let

\[
Q=\prod_{i=1}^k q_i
\]

be a product of distinct primes not dividing \(L\), and set

\[
\delta_Q=\prod_{i=1}^k\left(1-\frac1{q_i}\right).
\]

For a reduced class \(a\bmod L\), inclusion-exclusion gives

\[
\#\{m\in I_N:m\equiv a\pmod L,\ (m,Q)=1\}
=
\frac HL\delta_Q+O(2^k),
\]

with absolute error at most \(2^k\).

There is one small quantifier repair to the parent answer: a prime complement can equal one of the \(q_i\), in which case it is excluded from the avoidance count. Thus universally one may write

\[
A_j(N)\le \frac HL\delta_Q+2^k+k.
\tag{7}
\]

Alternatively, under

\[
\frac N{10}>\max_i q_i,
\]

the \(+k\) term is unnecessary. The parent’s displayed bound is correct under this explicit exception-disposal condition.

Choose \(Q\) so that

\[
\delta_Q<\frac1{\ell^3u},
\]

which is possible because the Euler product over primes not dividing \(L\) tends to zero. Then

\[
\boxed{
\frac{H}{L\ell^3u}-1
\ge
\frac HL\delta_Q+2^k+k
}
\tag{8}
\]

is an elementary sufficient condition for the same zero-cost construction. For fixed \(L,\ell,u,Q\), it eventually holds.

## 2.5 Explicit growing-wheel regime

Let

\[
L_y=6\prod_{\substack{11\le r\le y\\r\text{ prime}}}r,
\qquad
\ell=5,\qquad u=7.
\]

Then

\[
\ell^3u=875,\qquad
\frac{L_y}{\phi(L_y)}
=
3\prod_{\substack{11\le r\le y\\r\text{ prime}}}\frac r{r-1}
=:R_y.
\]

Take \(N\equiv0\pmod4\) and let \(J_N\) be the odd integers in

\[
\left(\frac N2,\frac{3N}{4}\right],
\]

so \(H=N/4\) and the complements lie in \([N/4,N/2)\). If

\[
\frac{N}{4L_y}\ge \exp(3500R_y)
\quad\text{and}\quad
\frac N4>y,
\tag{9}
\]

then

\[
x=\frac{N}{4L_y}\ge4\cdot875,\qquad
\log x\ge4\cdot875R_y,
\]

so (6), hence (4), holds. Also \(N/4>y\ge P^+(L_y)\) and \(N/4>7\), disposing of exceptional complements and forcing every selected complement to be a composite multiple of \(7\).

The joint modulus is \(875L_y\). This is a genuine infinite growing-\(L\) regime, but it does not represent arbitrary growing wheels or all cube primes simultaneously. With several cube primes, the joint modulus is

\[
L\prod_i\ell_i^3,
\]

not the collection of separate moduli.

Failure of (3) or (4) merely means this one-\(\ell\) construction is not certified; it does not prove a positive capped minimum.

---

# 3. POOL: ordered-slot moments

## 3.1 Geometric support

With

\[
U=N^{2/5},\qquad V=\frac{3N}{5U}=\frac35N^{3/5},
\qquad UV=\frac35N,
\]

the ranges are

\[
N^{2/5}<\ell\le\frac{11}{10}N^{2/5},
\]

and

\[
\frac35N^{3/5}<q\le\frac{33}{50}N^{3/5}.
\]

For large \(N\), the pools are disjoint and every label exceeds \(N^{1/3}\). Hence an integer \(n<N\) has at most two distinct labels from \(P\cup R\) dividing it.

For \(\ell\in P,q\in R\),

\[
\frac35N<\ell q\le\frac{363}{500}N.
\]

The weak upper endpoint is already sufficient, since

\[
\frac{363}{500}N<N-3
\]

eventually. No endpoint-parity argument is needed. Also,

\[
2\ell q>\frac65N>N,
\]

so the only supported multiple of \(\ell q\) is \(\ell q\) itself. Thus

\[
\boxed{
A_{\ell q}=a_{\ell q}
=1_{\{N-\ell q\text{ prime}\}}.
}
\]

Moreover,

\[
\ell^2>N^{4/5}>\frac{33}{50}N^{3/5}\ge q,
\]

so every cross product is forbidden at \(a=3/2\).

If \(\ell\mid N\), then \(\ell\mid N-\ell q\); if \(q\mid N\), then \(q\mid N-\ell q\). Since

\[
N-\ell q\ge\frac{137}{500}N,
\]

which eventually exceeds both \(\ell\) and \(q\), the complement is composite. Hence removing divisors of \(N\) discards no positive cross term.

Repeated powers do not increase \(h_C\), because \(h_C\) counts distinct active labels.

## 3.2 Exact moments

The \(57\) source slots are

\[
-1,\quad 1,\quad
25\text{ copies of }i/5,\quad
25\text{ copies of }-i/5,\quad
5\text{ zeros}.
\]

After padding to \(M\) slots, there are \(M-52\) zeros. The relevant moments are

\[
\sum_su_s=0,\qquad
\sum_su_s^2=0,
\]

but

\[
\boxed{
\sum_s|u_s|^2=4,\qquad
\sum_s|u_s|^4=\frac{52}{25}.
}
\]

Thus complex-square cancellation is not cancellation of squared norms.

For one active label, its slot is uniform on the \(M\) slots. For two active labels, their ordered slots are uniform on the \(M(M-1)\) ordered distinct pairs. This is an injection-orbit marginal, not arithmetic independence.

For \(h=0,1\),

\[
f_1(0)=1,\qquad
f_1(1)=1-\frac1M\sum_su_s=1.
\]

For \(h=2\),

\[
F=(1-u_s)(1-u_t),
\]

and

\[
\frac1{M(M-1)}\sum_{s\ne t}u_su_t
=
\frac{(\sum u_s)^2-\sum u_s^2}{M(M-1)}
=0.
\]

Therefore

\[
\boxed{f_1(0)=f_1(1)=f_1(2)=1.}
\]

For the second observable, put

\[
g_s=|1-u_s|^2.
\]

The values are \(0,4,26/25,1\), and

\[
\sum_sg_s=M+4,\qquad
\sum_sg_s^2=M+\frac{452}{25}.
\]

Thus

\[
\mathbb E|F|^2
=
\frac{(M+4)^2-(M+452/25)}{M(M-1)}.
\]

Since \(\mathbb EF=1\),

\[
f_2(2)=\mathbb E|F-1|^2
=\frac{8M-52/25}{M(M-1)}
=\frac8M+\frac{148}{25M(M-1)}.
\]

Hence

\[
\boxed{
f_2(0)=0,\qquad
f_2(1)=\frac4M,\qquad
f_2(2)=\frac8M+\frac{148}{25M(M-1)}.
}
\]

Equivalently,

\[
\boxed{
f_2(h)=\frac4Mh+
\frac{148}{25M(M-1)}\binom h2
\qquad(h=0,1,2).
}
\]

## 3.3 Mixed contrast and normalization

Let

\[
c_M=\frac{148}{25M(M-1)}.
\]

Because \(h_P+h_R\le2\),

\[
J_f(n)
=
\bigl(f(2)-2f(1)+f(0)\bigr)
1_{\{h_P(n)=h_R(n)=1\}}.
\]

Therefore

\[
J_{f_1}(n)=0,
\]

while

\[
\boxed{
J_{f_2}(n)=c_M\,1_{\{n=\ell q\text{ for some }\ell\in P,q\in R\}}.
}
\]

After weighting by \(a_n\),

\[
\boxed{
\sum_n a_nJ_{f_2}(n)
=
c_M\sum_{\ell\in P}\sum_{q\in R}A_{\ell q}.
}
\]

Thus every \(A_{\ell q}\) has the same raw coefficient \(c_M\). Normalizing gives

\[
\boxed{
\frac{25M(M-1)}{148}
\sum_n a_nJ_{f_2}(n)
=
\sum_{\ell\in P}\sum_{q\in R}A_{\ell q}.
}
\]

The \(O(M^{-2})\) coefficient is exactly cancelled by normalization. It is not a distribution saving.

## 3.4 Every symmetric hit-count observable

For any one fixed function \(f:\{0,1,2\}\to\mathbb C\),

\[
f(h)=f(0)+\bigl(f(1)-f(0)\bigr)h
+\Delta_f\binom h2,
\]

where

\[
\Delta_f=f(2)-2f(1)+f(0).
\]

Writing

\[
T=\sum_na_n,\qquad
H_C=\sum_{\ell\in C}A_\ell,\qquad
B_C=\sum_{\{\ell,m\}\subset C}A_{\ell m},
\]

one obtains

\[
\sum_na_nf(h_C(n))
=
f(0)T+\bigl(f(1)-f(0)\bigr)H_C+\Delta_fB_C.
\]

The inclusion-exclusion difference over \(P\cup R,P,R\) therefore equals

\[
\boxed{
\Delta_f\sum_{\ell\in P}\sum_{q\in R}A_{\ell q}.
}
\]

Thus every symmetric hit-count observable has the same mixed target up to one scalar. For the two tested observables,

\[
\Delta_{f_1}=0,\qquad \Delta_{f_2}=c_M.
\]

This is the exact first failure of the pooling proposal: symmetry forgets label identity, while the desired mixed statistic is already the unique second-difference component.

## 3.5 Finite fixture

For

\[
N=1004,\quad P=\{13\},\quad R=\{61\},\quad M=57,
\]

we have

\[
793=13\cdot61,\qquad 1004-793=211,
\]

and

\[
541\text{ prime},\qquad 1004-541=463\text{ prime}.
\]

Also \(13^2>61\). At \(M=57\),

\[
c_{57}
=
\frac{148}{25\cdot57\cdot56}
=
\frac{37}{19950}.
\]

Moreover,

\[
f_2(1)=\frac4{57}=\frac{1400}{19950},
\]

and

\[
f_2(2)=\frac8{57}+\frac{37}{19950}
=\frac{2837}{19950}.
\]

Thus \(n=541\) has \(h_P=h_R=0\), while \(n=793\) has \(h_P=h_R=1\) and mixed contrast \(37/19950\). The mean \(F\) is \(1\) in both strata. This fixture is algebraic only; its singleton pools are not the asymptotic dyadic pools.

## 3.6 Slot counts and distribution levels

The standard PNT calculations give

\[
|P|
=
\left(\frac14+o(1)\right)\frac{N^{2/5}}{\log N},
\]

and

\[
|R|
=
\left(\frac1{10}+o(1)\right)\frac{N^{3/5}}{\log N}.
\]

Removing prime divisors of \(N\) changes these by at most \(O(\log N)\). Hence, for the minimal choice,

\[
M=\max(57,|P|+|R|)
=
\left(\frac1{10}+o(1)\right)\frac{N^{3/5}}{\log N}.
\]

The candidate rectangle has

\[
|P||R|
=
\left(\frac1{40}+o(1)\right)\frac{N}{\log^2N}
\]

products.

The moduli satisfy

\[
\ell\asymp N^{2/5},\qquad
q\asymp N^{3/5}>N^{1/2},\qquad
\ell q\asymp N.
\]

Thus the \(R\)-moduli eventually exceed \(N^{1/2}/\log^B N\) for every fixed \(B\), and the cross moduli are larger still. No supplied distribution theorem covers these levels.

## 3.7 Valid labeled incidence cap

Let

\[
S=\sum_{\ell\in P}\sum_{q\in R}A_{\ell q},
\]

and define

\[
P_+=\{\ell\in P:A_\ell>0\},\qquad
R_+=\{q\in R:A_q>0\}.
\]

For fixed \(\ell\), positive terms \(A_{\ell q}\) correspond to distinct supported numbers \(\ell q\), each contributing to \(A_\ell\). Therefore

\[
\sum_{q\in R}A_{\ell q}
\le \min\{A_\ell,|R_+|\}.
\]

The symmetric argument gives

\[
\boxed{
S\le
\min\left\{
|P_+||R_+|,
\sum_{\ell\in P}\min(A_\ell,|R_+|),
\sum_{q\in R}\min(A_q,|P_+|)
\right\}.
}
\tag{10}
\]

This is no weaker than the basic caps

\[
\sum_{\ell\in P}A_\ell,\qquad
\sum_{q\in R}A_q,\qquad
|P||R|,
\]

and can be strictly smaller. Its information comes from labeled incidence and unique factorization, not from random symmetric pooling.

No strict asymptotic improvement is proved: no independent estimates for the \(A_\ell,A_q\) or support-set sizes were supplied. In particular, (10) is a valid data-dependent cap, not a distribution theorem.

---

# 4. Stop/continue implications

## Fixed residue/cap

- **Continue:** the exact finite capped LP is a valid diagnostic and gives the certificates \(12\) and \(21\).
- **Stop:** claiming that those positive values form an asymptotic mechanism from fixed-wheel residue totals. For every fixed even wheel, the CRT cube construction eventually gives a zero-cost synthetic measure.
- **Limited continuation:** growing wheels can be handled in explicitly certified regimes such as \(L_y\), but failure of that one-\(\ell\) inequality is not a positive result. Richer pointwise or subinterval data would be a different problem.

## Symmetric hit-count pooling

- **Stop:** symmetric permutation pooling as a route to a cheaper normalized mixed estimate. Every symmetric \(f(h)\) reduces to the same mixed sum up to its second difference.
- **Possible bookkeeping continuation:** the labeled incidence cap (10). It is exact and independently measurable, but no strict asymptotic saving or suitable high-modulus distribution estimate is currently supplied.
- A genuinely different statistic would have to retain label identity or use a new physical joint moment; none is established here.

These conclusions do not address all multipliers, arbitrary changing moduli, GRH, the source ISP theorem, or Goldbach. No new \(a\) follows. The asymptotic statements above are fresh internal derivations, not externally accepted results.
