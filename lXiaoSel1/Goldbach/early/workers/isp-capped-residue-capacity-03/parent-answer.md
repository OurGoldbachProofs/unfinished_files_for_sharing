## 1. Exact finite capped/uncapped LP at \(N=1000\)

Let

\[
J=\{501,503,\ldots,899\},\qquad
C_j=\{n\in J:n\equiv j\pmod {30}\}.
\]

For the eight cells with nonzero physical mass, let \(s_j=|C_j|\), \(A_j=\sum_{n\in C_j}a_n\), and let

\[
d_{\beta,j}=\#\{n\in C_j:B_\beta(n)=0\},
\qquad \beta\in\{1,3/2\}.
\]

Thus \(d_{1,j}=b_j\) and \(d_{3/2,j}=c_j\). The supplied data give:

\[
\begin{array}{c|rrrrrrr}
j&s_j&A_j&b_j&(A_j-b_j)_+&c_j&(A_j-c_j)_+&\\ \hline
3 &13&9 &13&0&6 &3\\
9 &13&7 &13&0&6 &1\\
11&13&9 &7 &2&5 &4\\
17&13&8 &4 &4&3 &5\\
21&14&9 &14&0&9 &0\\
23&14&9 &6 &3&5 &4\\
27&14&9 &14&0&9 &0\\
29&14&10&7 &3&6 &4
\end{array}
\]

The omitted odd residue cells have \(A_j=0\), so nonnegativity forces their variables to be zero and they do not affect either optimization. The eight displayed masses sum to \(70\), and the cell sizes sum to \(108\).

### 1.1. Uncapped model

For either target, the primal problem is

\[
\min_{\rho\ge 0}
\sum_{n\in J}B_\beta(n)\rho_n
\quad\text{subject to}\quad
\sum_{n\in C_j}\rho_n=A_j.
\]

Every displayed cell has \(b_j,c_j\ge1\). Let \(u_{\beta,j}\) be, for example, the smallest member of

\[
Z_{\beta,j}=\{n\in C_j:B_\beta(n)=0\}.
\]

Set

\[
\rho_{u_{\beta,j}}=A_j
\]

and set all other variables in \(C_j\) to zero. This is permitted without the cap, even when \(A_j>1\), and has objective zero.

The uncapped dual lower certificate is simply \(y_j=0\) for every cell: the pointwise constraints \(y_j\le B_\beta(n)\) hold, giving lower bound \(0\).

Hence the exact uncapped minima are

\[
\boxed{M^{\mathrm{uncapped}}_1=0,\qquad
M^{\mathrm{uncapped}}_{3/2}=0.}
\]

These witnesses are deliberately not physical: they concentrate several units of mass on one raw atom.

---

### 1.2. Capped primal upper certificates

Now impose \(0\le \rho_n\le1\). For a fixed target \(\beta\), order the bad set \(Z_{\beta,j}\) increasingly and also order its complement \(C_j\setminus Z_{\beta,j}\) increasingly. Define a binary witness as follows:

1. If \(A_j\le d_{\beta,j}\), put mass \(1\) on the first \(A_j\) bad atoms and zero elsewhere in \(C_j\).
2. If \(A_j>d_{\beta,j}\), put mass \(1\) on all \(d_{\beta,j}\) bad atoms and on the first \(A_j-d_{\beta,j}\) good atoms.

This is constructive, uses distinct atoms, satisfies the cap, and has cell objective

\[
(A_j-d_{\beta,j})_+.
\]

Thus it gives the upper bounds

\[
M^{\mathrm{capped}}_\beta
\le \sum_j(A_j-d_{\beta,j})_+.
\]

From the table:

\[
\begin{aligned}
\sum_j(A_j-b_j)_+
 &=2+4+3+3=12,\\
\sum_j(A_j-c_j)_+
 &=3+1+4+5+4+4=21.
\end{aligned}
\]

---

### 1.3. A cap-aware dual lower certificate

Let \(y_j\in\mathbb R\) be cell multipliers and let \(\eta_n\ge0\) be multipliers for the upper caps. The pointwise dual constraints are

\[
y_j-\eta_n\le B_\beta(n)
\qquad(n\in C_j).
\]

Indeed, for every capped feasible \(\rho\),

\[
\begin{aligned}
\sum_j A_jy_j
 &=\sum_{n\in J}y_{j(n)}\rho_n\\
 &\le \sum_{n\in J}\bigl(B_\beta(n)+\eta_n\bigr)\rho_n\\
 &\le \sum_{n\in J}B_\beta(n)\rho_n+\sum_{n\in J}\eta_n.
\end{aligned}
\]

The last inequality is exactly where the cap is used: \(\eta_n\rho_n\le\eta_n\). Therefore

\[
\sum_n B_\beta(n)\rho_n
\ge \sum_j A_jy_j-\sum_n\eta_n.
\]

For target \(\beta\), let

\[
E_\beta=\{j:A_j>d_{\beta,j}\}.
\]

Take

\[
y_j=
\begin{cases}
1,&j\in E_\beta,\\
0,&j\notin E_\beta,
\end{cases}
\qquad
\eta_n=
\begin{cases}
1,&n\in C_j,\ j\in E_\beta,\ B_\beta(n)=0,\\
0,&\text{otherwise}.
\end{cases}
\]

If \(j\in E_\beta\), then:

- at a bad atom, \(y_j-\eta_n=1-1=0=B_\beta(n)\);
- at a good atom, \(y_j-\eta_n=1=B_\beta(n)\).

Outside \(E_\beta\), both multipliers are zero. Hence this is a valid dual certificate with value

\[
\sum_{j\in E_\beta}A_j-\sum_{j\in E_\beta}d_{\beta,j}
=\sum_j(A_j-d_{\beta,j})_+.
\]

It matches the binary primal witnesses. Therefore

\[
\boxed{M^{\mathrm{capped}}_1=12,\qquad
M^{\mathrm{capped}}_{3/2}=21.}
\]

More generally, the dual reduces exactly to the finite cell-capacity formula. If \(s_j=|C_j|\), then for a fixed cell the least possible cap charge for a given \(y\) is

\[
d_j\max(y,0)+(s_j-d_j)\max(y-1,0).
\]

Thus the cell dual contribution is

\[
A_jy-d_j\max(y,0)-(s_j-d_j)\max(y-1,0).
\]

For \(0\le y\le1\), this is \(y(A_j-d_j)\); for \(y\ge1\), it is

\[
(A_j-s_j)y+s_j-d_j,
\]

which cannot improve on \(y=1\), since \(A_j\le s_j\). Negative \(y\) cannot improve on \(y=0\). The cell optimum is therefore exactly \((A_j-d_j)_+\).

The overloaded cells are

\[
E_1=\{11,17,23,29\},
\qquad
E_{3/2}=\{3,9,11,17,23,29\}.
\]

---

### 1.4. Hand verification of the nontrivial cell \(j=17\)

The cell is

\[
C_{17}=
\{527,557,587,617,647,677,707,737,767,797,827,857,887\}.
\]

Its four composite members are

\[
527=17\cdot31,\qquad
707=7\cdot101,\qquad
737=11\cdot67,\qquad
767=13\cdot59.
\]

All other members are prime. For the claimed primes, after excluding divisibility by \(2,3,5\), the nonzero remainders modulo the remaining possible prime divisors are:

\[
\begin{array}{c|rrrrrrr}
n&7&11&13&17&19&23&29\\ \hline
557&4&7&11&13&6&5&-\\
587&6&4&2&9&17&12&-\\
617&1&1&6&5&9&19&-\\
647&3&9&10&1&1&3&-\\
677&5&6&1&14&12&10&-\\
797&6&5&4&15&18&15&-\\
827&1&2&8&11&10&22&-\\
857&3&10&12&7&2&6&16\\
887&5&7&3&3&13&13&17
\end{array}
\]

A dash means that the divisor exceeds \(\sqrt n\). Hence \(b_{17}=4\).

For \(B_{3/2}\),

\[
707=7\cdot101,\qquad 7^2=49\le101,
\]

so \(707\) is \(B_{3/2}\)-good. In contrast,

\[
17^2=289>31,\qquad
11^2=121>67,\qquad
13^2=169>59,
\]

so \(527,737,767\) are \(B_{3/2}\)-bad. Thus \(c_{17}=3\), agreeing with the supplied row.

The complements are:

\[
\begin{array}{c|c}
n&1000-n\\ \hline
527&473=11\cdot43\\
557&443\ \text{prime}\\
587&413=7\cdot59\\
617&383\ \text{prime}\\
647&353\ \text{prime}\\
677&323=17\cdot19\\
707&293\ \text{prime}\\
737&263\ \text{prime}\\
767&233\ \text{prime}\\
797&203=7\cdot29\\
827&173\ \text{prime}\\
857&143=11\cdot13\\
887&113\ \text{prime}
\end{array}
\]

The eight claimed primes have the following nonzero remainder certificates, again after excluding \(2,3,5\):

\[
\begin{array}{c|rrrrrr}
p&7&11&13&17&19&23\\ \hline
443&2&3&1&1&6&-\\
383&5&9&6&9&3&-\\
353&3&1&2&13&-&-\\
293&6&7&7&4&-&-\\
263&4&10&3&-&-&-\\
233&2&2&12&-&-&-\\
173&5&8&4&-&-&-\\
113&1&-&-&-&-&-
\end{array}
\]

Therefore \(A_{17}=8\), exactly as supplied.

The actual sequence \(a_n\) is itself capped and has these cell masses. Consequently the actual objective is at least \(12\) for \(B_1\) and at least \(21\) for \(B_{3/2}\). The table does not give the actual objectives, so these are fibre lower bounds, not equalities for the physical sequence.

---

## 2. Fixed-wheel asymptotic test

### 2.1. Actual residue demand

Let \(L\) be even, and let \(J_N\) be the odd integers in an interval of length \(H\) contained in

\[
\left(\frac N2,\frac{9N}{10}\right].
\]

The reflected complement interval is

\[
I_N=N-J_N\subset
\left[\frac N{10},\frac N2\right),
\]

also of length \(H\). For a residue \(j\bmod L\), the actual mass is

\[
A_j(N)
=
\#\{p\in I_N:p\text{ prime},\ p\equiv N-j\pmod L\}.
\]

Let \(P^+(L)\) be the largest prime divisor of \(L\). If

\[
\frac N{10}>P^+(L),
\]

then no prime in \(I_N\) divides \(L\). Hence

\[
A_j(N)=0
\quad\text{unless}\quad
\gcd(N-j,L)=1.
\]

Thus all potentially nonzero cells are reduced shifted prime classes.

---

### 2.2. CRT supply of cube-divisible bad atoms

Choose a prime \(\ell\nmid L\). For every allowed residue \(j\), the congruences

\[
n\equiv j\pmod L,\qquad n\equiv0\pmod{\ell^3}
\]

have a unique solution class modulo

\[
M=L\ell^3,
\]

because \((\ell,L)=1\). Every such \(n\) has at least three prime factors counted with multiplicity, so it is neither prime nor a product of two primes. In particular,

\[
B_1(n)=B_{3/2}(n)=0.
\]

In any interval of length \(H\), the number of points in this CRT class is at least

\[
S_j\ge \left\lfloor\frac{H}{L\ell^3}\right\rfloor.
\]

If this exceeds \(A_j(N)\), one may place mass \(1\) on any \(A_j(N)\) distinct such points. This preserves the actual cell mass exactly and gives zero target value.

#### Forcing visibly synthetic complements

Choose an additional prime \(u\nmid L\ell\) and impose

\[
n\equiv N\pmod u.
\]

The joint CRT modulus is then

\[
M=L\ell^3u.
\]

Every selected complement \(N-n\) is divisible by \(u\). If \(N/10>u\), it is larger than \(u\), hence composite. Thus every selected raw can be forced to have composite complement, making the measure plainly different from the physical sequence. The supply lower bound becomes

\[
S_j\ge
\left\lfloor\frac{H}{L\ell^3u}\right\rfloor.
\]

One may omit this extra congruence and set \(u=1\) in the formulas.

---

### 2.3. Explicit prime-demand bound

For a reduced class \(a\bmod L\), use the standard interval form of the Brun–Titchmarsh theorem:

\[
\pi(x+H;L,a)-\pi(x;L,a)
\le
\frac{2H}{\phi(L)\log(H/L)},
\qquad H>L,\quad (a,L)=1.
\]

This is an unconditional standard theorem, not an unproved hypothesis. It gives, uniformly in every allowed cell,

\[
A_j(N)
\le
\frac{2H}{\phi(L)\log(H/L)}.
\]

Therefore a sufficient condition for the capped residue-only model to have a zero-cost witness is

\[
\boxed{
\left\lfloor\frac{H}{L\ell^3u}\right\rfloor
\ge
\frac{2H}{\phi(L)\log(H/L)}
}
\tag{1}
\]

together with

\[
H>L,\qquad
\ell\nmid L,\qquad
u\nmid L\ell,\qquad
N/10>\max(P^+(L),u).
\]

A slightly stronger but cleaner inequality is

\[
\boxed{
\frac{H}{L\ell^3u}-1
\ge
\frac{2H}{\phi(L)\log(H/L)}.
}
\tag{2}
\]

This explicitly displays the \(\ell^3\) cost and, if used, the extra factor \(u\).

Put

\[
x=\frac HL,\qquad R=\frac L{\phi(L)},\qquad C=\ell^3u.
\]

Then (2) becomes

\[
\frac{x}{C}-1\ge \frac{2Rx}{\log x},
\]

or

\[
\frac1C-\frac1x\ge \frac{2R}{\log x}.
\tag{3}
\]

A simple sufficient regime is

\[
x\ge4C,\qquad \log x\ge4RC.
\tag{4}
\]

Indeed, then

\[
\frac1C-\frac1x\ge\frac{3}{4C}
>
\frac{1}{2C}
\ge\frac{2R}{\log x}.
\]

---

### 2.4. Consequence for every fixed wheel

For fixed even \(L\), choose fixed distinct primes \(\ell,u\nmid L\). Since \(H\) is comparable to \(N\), one has \(x=H/L\to\infty\). The left side of (3) tends to \(1/(\ell^3u)>0\), while the right side tends to zero. Thus (2), and hence the zero-cost construction, holds for all sufficiently large \(N\).

Therefore:

\[
\boxed{
\text{For every fixed even wheel }L,\text{ the cap-induced positive
residue-only lower bound eventually vanishes.}
}
\]

In particular, the positive values \(12\) and \(21\) at \(N=1000,L=30\) do not constitute an asymptotic mechanism from fixed residue totals.

This is a statement about the residue-only capped fibre, not about the actual prime-complement sequence or the source ISP Reach theorem.

---

### 2.5. Elementary fixed auxiliary wheel alternative

For fixed \(L\), the same conclusion can be obtained without Brun–Titchmarsh. Let

\[
Q=\prod_{i=1}^k q_i
\]

be a product of distinct auxiliary primes not dividing \(L\), and exclude the finitely many complements equal to one of the \(q_i\). For a reduced class \(a\bmod L\), inclusion-exclusion over divisors \(d\mid Q\) counts integers avoiding every \(q_i\). For each \(d\), the conditions

\[
p\equiv a\pmod L,\qquad p\equiv0\pmod d
\]

define one class modulo \(Ld\), so its count in an interval of length \(H\) is \(H/(Ld)\) plus an error of absolute value at most \(1\). Therefore

\[
A_j(N)
\le
\frac HL\prod_{i=1}^k\left(1-\frac1{q_i}\right)+2^k.
\tag{5}
\]

Choose enough auxiliary primes so that

\[
\delta_Q:=\prod_{i=1}^k\left(1-\frac1{q_i}\right)
<\frac1{\ell^3u}.
\]

This is possible because the Euler product over primes not dividing \(L\) tends to zero. Then

\[
\boxed{
\frac{H}{L\ell^3u}-1
\ge
\frac HL\,\delta_Q+2^k
}
\tag{6}
\]

is an elementary sufficient condition for the same capped zero-cost witness. For fixed \(L,\ell,u,Q\), it holds for sufficiently large \(H\).

---

## 3. An explicit growing-\(L\) regime

A squarefree growing-wheel family can be made explicit by leaving two small primes out:

\[
L_y
=
6\prod_{\substack{11\le q\le y\\q\ \mathrm{prime}}}q,
\qquad y\ge11.
\]

Then \(5,7\nmid L_y\). Choose

\[
\ell=5,\qquad u=7.
\]

Thus

\[
\ell^3u=5^3\cdot7=875,
\]

and the joint CRT modulus is \(875L_y\). Moreover,

\[
R_y:=\frac{L_y}{\phi(L_y)}
=
3\prod_{\substack{11\le q\le y\\q\ \mathrm{prime}}}
\frac q{q-1}.
\]

Choose \(N\) divisible by \(4\), and take the odd integers in

\[
J_N=\left(\frac N2,\frac{3N}{4}\right],
\]

so that \(H=N/4\). If

\[
\frac{N}{4L_y}\ge
\exp(3500R_y)
\]

and \(N/4>\max(y,7)\), then, with \(x=N/(4L_y)\),

\[
x\ge4\cdot875,\qquad
\log x\ge4R_y\cdot875.
\]

Thus (4), hence (2), holds. The capped model can therefore assign every actual cell mass to distinct raws satisfying

\[
n\equiv j\pmod{L_y},\qquad
125\mid n,\qquad
n\equiv N\pmod7.
\]

Every such raw is \(B_1\)- and \(B_{3/2}\)-bad, and every corresponding complement is a multiple of \(7\) larger than \(7\), hence composite. This is an explicit infinite growing-\(L\) regime, although the numerical threshold is intentionally enormous.

For example, as \(y\to\infty\) through primes, one may take the least multiple of \(4\) exceeding

\[
4L_y\exp(3500R_y)
\]

and also exceeding \(4\max(y,7)\).

---

## 4. Limits, modulus accounting, and audit

1. **Where the construction is not justified.**  
   The displayed proof needs \(H>L\) for the logarithm in Brun–Titchmarsh and needs enough CRT points, in particular \(H\gtrsim L\ell^3u\). If

   \[
   \log(H/L)\lesssim \frac{L}{\phi(L)}\ell^3u
   \]

   or \(H<L\ell^3u\), this one-\(\ell\) construction is not certified. Failure of the sufficient inequality does not prove that the capped LP has a positive minimum; another bad set or another auxiliary prime might still suffice. A stronger uniform AP upper bound would be the missing input in a faster-growing-wheel regime.

2. **Joint moduli.**  
   With one auxiliary cube and one complement-forcing prime, the CRT modulus is

   \[
   \operatorname{lcm}(L,\ell^3,u)=L\ell^3u.
   \]

   If several distinct cube primes \(\ell_1,\ldots,\ell_s\) were used simultaneously, the joint modulus would be

   \[
   L\prod_{i=1}^s\ell_i^3,
   \]

   not merely the collection of separate moduli. This test therefore does not represent all cube levels \(\ell\le N^{1/2}\), or all levels of the original problem.

3. **What information is preserved.**  
   The synthetic measure preserves exactly the totals

   \[
   \sum_{n\equiv j\pmod L}\rho_n=A_j(N)
   \]

   for every residue cell. It does not preserve the locations of the actual prime complements, pointwise values, or counts in shorter subintervals. Requiring all point-interval counts would be a substantially stronger problem.

4. **Operation of the cap.**  
   In the finite dual, the cap enters precisely through

   \[
   \eta_n\rho_n\le\eta_n.
   \]

   In the asymptotic construction, it is respected by using distinct CRT raws with mass exactly \(1\).

5. **Source and Goldbach status.**  
   No error in the source ISP Reach theorem is established here. The finite capped LP is an independent arithmetic constraint. The asymptotic construction is a synthetic countermodel to the sufficiency of fixed residue totals plus the cap. It does not describe the physical sequence and gives no all-even-\(N\) implication. Therefore no new Goldbach exponent follows.
