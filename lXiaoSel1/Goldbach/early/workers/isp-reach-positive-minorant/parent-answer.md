## Verdict

The reconstructed operator statement does **not** supply a fixed arithmetic minorant. Its relevant order is essentially

\[
\forall \text{ tested pairs }x\ \exists A_x
\]

rather than the order needed here,

\[
\exists \text{ one certificate }\lambda\ \forall n\in S_N.
\]

There is also an exact positive-data failure of the proposed finite certificate at \(N=1000,D=5\), for both \(a=1\) and \(a=3/2\): the best uncapped divisor-moment lower bound is exactly \(0\), even though the actual weighted target is positive. This is a failure of the moment-certificate method, not a counterexample to \(G(a)\).

---

# 1. Finite dual, separation, and the source quantifiers

## 1.1 The exact arithmetic linear program

Fix one even \(N\), one cutoff \(D\), and one exponent \(a\). Put

\[
\mathcal D_D=\{d\le D:d\text{ squarefree}\},
\qquad
M_{n,d}=1_{d\mid n}\quad(n\in S_N,d\in\mathcal D_D),
\]

and write

\[
u_n=a_n=1_{N-n\text{ prime}},\qquad b_n=B_a(n).
\]

Then the actual moment vector is

\[
A=M^{T}u,\qquad A_d=\sum_{\substack{n\in S_N\\d\mid n}}u_n.
\]

For a real vector \(\lambda=(\lambda_d)\), define

\[
w_\lambda(n)=(M\lambda)_n
 =\sum_{\substack{d\mid n\\d\le D}}\lambda_d.
\]

If

\[
M\lambda\le b
\]

componentwise, then, since \(u\ge0\),

\[
\sum_n u_nB_a(n)
\ge \sum_n u_n(M\lambda)_n
=\lambda^TA.
\]

No sign condition on the \(\lambda_d\) is needed. The function \(w_\lambda\) may be negative.

The best lower certificate obtainable from these moments is therefore

\[
\boxed{
Q_{N,D,a}
=
\max_{\lambda\in\mathbb R^{\mathcal D_D}}
\left\{
A^T\lambda:M\lambda\le b
\right\}.
}
\]

Its finite LP dual is

\[
\boxed{
P_{N,D,a}
=
\min_{\rho\ge0}
\left\{
b^T\rho:M^T\rho=A
\right\}.
}
\]

Thus \(\rho\) is an arbitrary nonnegative measure on \(S_N\) having the same divisibility moments as the actual prime-complement weight \(u\).

The primal is feasible because \(\rho=u\) is feasible. The dual is feasible because \(\lambda=0\) is feasible. Also \(b\ge0\), so the primal is bounded below by \(0\). Since \(d=1\) is a column,

\[
\sum_n\rho_n=A_1,
\]

so the primal fiber is a closed subset of a scaled simplex. Finite LP strong duality gives

\[
P_{N,D,a}=Q_{N,D,a}.
\]

In particular, the actual weight \(u\) is one feasible primal point, so

\[
Q_{N,D,a}=P_{N,D,a}\le b^Tu.
\]

## 1.2 Exact finite separation alternative

Let

\[
Z_a=\{n\in S_N:B_a(n)=0\}.
\]

Because \(B_a\in\{0,1\}\), the following two alternatives are exhaustive:

1. **Bad fiber:** There exists \(\rho\ge0\) such that
   \[
   M^T\rho=A,\qquad
   \operatorname{supp}\rho\subseteq Z_a.
   \]
   Then \(b^T\rho=0\), and no dual certificate can have positive payoff.

2. **Positive certificate:** There exists a real \(\lambda\) such that
   \[
   M\lambda\le b,\qquad A^T\lambda>0.
   \]

They cannot coexist, by weak duality. If the first fails, finite LP attainment gives a positive primal optimum and hence a positive dual certificate. This is the precise separation statement relevant to the arithmetic problem.

Thus the decisive obstruction is not the symmetry \(\lambda\leftrightarrow-\lambda\). It is the possible existence of a nonnegative, possibly fractional measure supported entirely on \(B_a=0\) while matching every available moment.

## 1.3 Approximate moments and adverse errors

Suppose exact moments \(A_d\) are not known, but

\[
|A_d-\widehat A_d|\le E_d.
\]

For an exactly feasible minorant \(M\lambda\le b\),

\[
\lambda^TA
\ge
\lambda^T\widehat A
-
\sum_d|\lambda_d|E_d.
\]

Therefore a valid sufficient condition is

\[
\boxed{
\sum_d\lambda_d\widehat A_d
-
\sum_d|\lambda_d|E_d
>0.
}
\]

Any additional scalar remainder must be subtracted with its adverse sign. Feasibility of the pointwise minorant remains exact; an approximate operator or approximate statistic must first be converted into an actual pointwise lower function.

This does not make the moment vector “free.” Exact \(A_d\) already uses the indicators \(1_{N-n\text{ prime}}\). Selecting \(\lambda\) by first computing the exact target-adjacent moments can be circular for an asymptotic proof. A proof would need to choose \(\lambda\) from \(N\) and independently established distributional estimates, not from the unknown successful representations.

## 1.4 Optional cap \(\rho\le1\)

This is a different LP. Its primal is

\[
\min_{\rho}\ b^T\rho
\quad\text{subject to}\quad
M^T\rho=A,\quad 0\le\rho\le1.
\]

It is feasible because the actual \(u\) is \(0\)-\(1\)-valued. Introducing a nonnegative dual vector \(\mu\) gives

\[
\boxed{
\max_{\lambda,\mu}
\left\{
A^T\lambda-\mathbf1^T\mu:
M\lambda-\mu\le b,\quad \mu\ge0
\right\}.
}
\]

Thus the cap introduces extra dual variables and cannot be silently omitted. The uncapped example below does not satisfy \(\rho\le1\), so it proves nothing about the capped LP.

## 1.5 The source's quantifier order

Let \(x=(v,w)\) denote a tested vector pair and let

\[
\Phi_x(G)=\operatorname{Re}\langle Gv,w\rangle.
\]

The reconstructed source statement has the form

\[
\forall x\in X\ \exists G_x\in\mathcal G
\quad
\Phi_x(G_x)\ge\mu>0,
\]

with both the operator and its phase allowed to depend on \(x\). Even if the ambient contraction \(S\) is fixed, this is not

\[
\exists G\in\mathcal G\ \forall x\in X
\quad
\Phi_x(G)>0.
\]

Averaging witnesses for a fixed tested pair does not change this. If

\[
\overline G_x=\sum_s\omega_sG_{s,x},
\]

then \(\overline G_x\) still carries the subscript \(x\). Approximating \(\overline G_x\) produces another pair-dependent witness.

### Conditional operator minimax formulation

One may introduce an attainable class only with additional declarations:

- all final witnesses must live in one common real ambient vector space;
- the permitted convex combinations must be specified;
- taking a closed convex hull is not automatically justified as “attainable”;
- for each arithmetic row \(n\), one must prescribe a pair \(x_n=(v_n,w_n)\);
- one must define a real-linear arithmetic evaluation, for example
  \[
  E(G)_n=\operatorname{Re}\langle Gv_n,w_n\rangle;
  \]
- and one must prove that \(E(G)\) lies in the divisor span, or otherwise define an enlarged certificate matrix.

The unit ball \(I_1(S)\) has a norm and convex structure, but it is not naturally ordered by the arithmetic pointwise order. The relevant order would have to be imposed through \(E\):

\[
E(G)\le B_a
\]

componentwise. The source statement supplies no map \(G\mapsto\lambda_G\), no arithmetic vectors \(v_n,w_n\), and no such order inequality.

Even after making all those choices, pure-pair reach only gives

\[
\inf_{x\in X}\sup_{G\in\mathcal G}\Phi_x(G)>0.
\]

A common witness would require the opposite minimax quantity. A sufficient new inequality would be

\[
\boxed{
\inf_{\nu\in\Delta(X)}
\sup_{G\in\mathcal G}
\sum_x\nu_x\Phi_x(G)>0.
}
\]

Under the necessary convexity, common-domain, continuity/closedness, and real-linear evaluation hypotheses, this is the mixed minimax condition that can yield

\[
\sup_{G\in\mathcal G}\inf_{x\in X}\Phi_x(G)>0.
\]

The source's pair-by-pair witnesses control only the pure measures \(\nu=\delta_x\), not mixtures. The arithmetic dual variable \(\rho/A_1\) is exactly such a mixed measure, because the \(d=1\) moment fixes its total mass.

If the stated approximation bound is an operator-norm bound \(\varepsilon\) on the relevant block for one fixed tested pair, then

\[
|\Phi_x(G)-\Phi_x(A)|
\le \varepsilon\|v\|\|w\|
\le4\varepsilon.
\]

Thus preservation of a scalar margin \(\mu\) for that same pair would require

\[
\varepsilon\|v\|\|w\|<\mu,
\]

and in the worst case \(\varepsilon<\mu/4\). If \(\varepsilon=24L(t)\tau\) is applicable to the tested vectors, the corresponding worst-case condition would be

\[
96L(t)\tau<\mu.
\]

This is only a same-pair preservation condition. It does not make the approximating operator independent of the pair, and the “end diagonal block” bound does not automatically control every arithmetic row.

For the finite arithmetic problem, the exact new inequality is simpler:

\[
\boxed{
\min_{\rho\ge0,\ M^T\rho=A}
\sum_n\rho_nB_a(n)>0.
}
\]

That, or equivalently the absence of a zero-cost fiber point, is exactly what forces a single real dual certificate.

---

# 2. Exact finite test: \(N=1000,D=5\)

For \(D=5\),

\[
\mathcal D_5=\{1,2,3,5\}.
\]

Since every \(n\in S_{1000}\) is odd, \(A_2=0\).

The complement prime ranges from \(3\) to \(499\), so

\[
A_1=\pi(500)-1=94.
\]

For \(3\mid n\), one has \(1000-n\equiv1\pmod3\). The primes \(p\le500\) congruent to \(1\pmod3\) are

\[
\begin{aligned}
&7,13,19,31,37,43,61,67,73,79,97,103,109,127,139,151,\\
&157,163,181,193,199,211,223,229,241,271,277,283,307,313,\\
&331,337,349,367,373,379,397,409,421,433,439,457,463,487,499,
\end{aligned}
\]

so

\[
A_3=45.
\]

For \(5\mid n\), the prime \(1000-n\) must be divisible by \(5\), hence it is \(5\). Thus \(n=995\) and

\[
A_5=1.
\]

Therefore

\[
(A_1,A_2,A_3,A_5)=(94,0,45,1).
\]

Now consider:

\[
\begin{array}{c|c|c|c|c}
n&\text{factorization}&B_1(n)&B_{3/2}(n)&
(1_{1\mid n},1_{2\mid n},1_{3\mid n},1_{5\mid n})\\ \hline
507&3\cdot13^2&0&0&(1,0,1,0)\\
527&17\cdot31&0&0&(1,0,0,0)\\
575&5^2\cdot23&0&0&(1,0,0,1)
\end{array}
\]

For \(a=3/2\), \(527\) fails because \(17^2>31\); the other two are not products of exactly two primes.

Define the integer measure

\[
\rho_{507}=45,\qquad
\rho_{527}=48,\qquad
\rho_{575}=1,
\]

with all other entries zero. Then

\[
\sum_n\rho_n=45+48+1=94,
\]

\[
\sum_{3\mid n}\rho_n=45,
\qquad
\sum_{5\mid n}\rho_n=1,
\qquad
\sum_{2\mid n}\rho_n=0.
\]

Hence

\[
M^T\rho=(94,0,45,1)=A.
\]

Moreover,

\[
\sum_n\rho_nB_a(n)=0
\]

for both \(a=1\) and \(a=3/2\). Thus the primal optimum is \(0\). Since \(\lambda=0\) is dual feasible, the dual optimum is also exactly \(0\).

This is an exact integer primal certificate, not a floating-point LP candidate. Its normalized version is the rational distribution

\[
\frac{45}{94}\delta_{507}
+\frac{48}{94}\delta_{527}
+\frac{1}{94}\delta_{575}.
\]

The actual target is nevertheless positive. For example,

\[
509,\ 521,\ 491,\ 479
\]

are prime, so

\[
1000=491+509=479+521.
\]

Therefore \(u_{509}=u_{521}=1\), and both \(509\) and \(521\) have \(B_a=1\). Hence

\[
\sum_nu_nB_a(n)\ge2
\]

for both exponents.

Interestingly, the three support points of the bad measure themselves have prime-complement indicator zero:

\[
1000-507=493=17\cdot29,
\]
\[
1000-527=473=11\cdot43,
\]
\[
1000-575=425=5^2\cdot17.
\]

So the bad measure is not the actual representation measure; it is a different nonnegative measure with the same low divisor moments.

A short exact checker is:

```python
from math import isqrt

def isprime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, isqrt(n) + 1))

def factors(n):
    out = []
    p = 2
    while p*p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out

def B(n, a):
    if isprime(n):
        return 1
    if a == 1:
        return 0
    f = factors(n)
    return int(len(f) == 2 and f[0]**2 <= f[1])  # a = 3/2

N = 1000
S = [n for n in range(N//2, N-2) if n % 2]  # through N-3
D = [1, 2, 3, 5]

u = {n: int(isprime(N-n)) for n in S}
A = [sum(u[n] for n in S if n % d == 0) for d in D]

rho = {507: 45, 527: 48, 575: 1}
R = [sum(rho.get(n, 0) for n in S if n % d == 0) for d in D]

assert A == [94, 0, 45, 1]
assert R == A

for a in (1, 1.5):
    assert all(B(n, a) == 0 for n in rho)
    assert sum(u[n] * B(n, a) for n in S) >= 2

print(A, R)
```

No numerical results are claimed here for \(N=6000\) or \(20000\), or for \(D=13,31\). A floating-point LP solution should not be reported as a proof unless either:

- its primal solution is converted to exact rationals and all moment equalities are checked exactly; or
- its dual solution is converted to exact rationals, every inequality \(w_\lambda(n)\le B_a(n)\) is checked exactly, and the resulting rational payoff is positive.

The displayed construction is uncapped. Since its weights include \(45\) and \(48\), it does not settle the optional \(\rho\le1\) LP.

---

# 3. Boolean parity contrast and an additional arithmetic statistic

## 3.1 Exact Boolean obstruction

Let

\[
X=\{-1,1\}^k,\qquad
\chi(x)=\prod_{j=1}^k x_j.
\]

Let

\[
E=\{x:\chi(x)=1\},\qquad
O=\{x:\chi(x)=-1\}.
\]

These are equal-size parity classes. For a monomial

\[
x_S=\prod_{j\in S}x_j,
\]

orthogonality gives

\[
2^{-k}\sum_{x\in X}\chi(x)x_S
=
\begin{cases}
1,&S=\{1,\dots,k\},\\
0,&|S|<k.
\end{cases}
\]

Consequently, the normalized uniform measures on \(E\) and \(O\) have identical moments for every polynomial of degree at most \(k-1\):

\[
\mathbb E_E f=\mathbb E_O f
\qquad (\deg f\le k-1).
\]

Equivalently, the signed parity contrast annihilates all degree-\(\le k-1\) tests. The degree-\(k\) statistic \(\chi\) itself separates the two distributions.

This is an explicit separation obstruction, not a consequence merely of dimension or compactness. At the boundary \(k=1\), degree-\(0\) data merely record equal cardinalities, while the degree-\(1\) parity coordinate separates them.

## 3.2 Why this is not the arithmetic \(B_a\) distinction

The Boolean even/odd classes are the two fibers of one fixed character \(\chi\). The arithmetic distinction is factorizational:

- \(B_1(n)=1\) exactly for primes;
- \(B_{3/2}(n)=1\) for primes and semiprimes \(n=rq\) with \(r^2\le q\);
- \(B_a(n)=0\) otherwise.

Moreover, every \(n\in S_N\) is already odd. Thus ordinary integer parity is constant on the arithmetic rows, and every even-\(d\) divisor column vanishes. The prime/composite or restricted-semiprime split is not an equal-cardinality parity split and has no supplied low-degree Boolean representation.

The Boolean degree-\(k\) column has an arithmetic analogue only after one specifies an actual arithmetic statistic. There is no automatic identification.

## 3.3 A specific physical extra statistic

One support-aligned choice is

\[
h_a(n)=
\begin{cases}
\log n,&n\text{ prime},\\[1mm]
\log r\,\log q,
&n=rq,\ r,q\text{ prime},\ r\le q,\ r\le q^{a-1},\\[1mm]
0,&\text{otherwise}.
\end{cases}
\]

It adds the column

\[
h_a=(h_a(n))_{n\in S_N}
\]

to the divisor-incidence matrix. The corresponding actual moment is

\[
H_{N,a}=\sum_{n\in S_N}u_nh_a(n),
\]

or explicitly,

\[
\begin{aligned}
H_{N,a}
={}&
\sum_{\substack{p\in S_N\\p\text{ prime}}}
1_{N-p\text{ prime}}\log p\\
&+
\sum_{\substack{rq\in S_N\\r,q\text{ prime}\\r\le q,\ r\le q^{a-1}}}
1_{N-rq\text{ prime}}\log r\log q.
\end{aligned}
\]

This is a constrained arithmetic correlation, hence a physical linear statistic. The augmented matrix and moment vector are

\[
M'=[M\ h_a],
\qquad
M'^Tu=(A,H_{N,a}).
\]

An augmented dual certificate has the form

\[
\sum_{d\mid n,d\le D}\lambda_d+\eta h_a(n)\le B_a(n)
\]

and payoff

\[
A^T\lambda+\eta H_{N,a}.
\]

Because \(h_a=0\) on every \(B_a=0\) row, every zero-cost primal measure has \(h_a\)-moment \(0\). Thus the exact separation condition is simply

\[
\boxed{H_{N,a}>0.}
\]

At \(N=1000\), the already verified prime successes \(509\) and \(521\) imply

\[
H_{1000,a}\ge \log509+\log521>0.
\]

Therefore adding this column separates the displayed bad fiber completely. But this is not an asymptotic solution: evaluating or estimating \(H_{N,a}\) is essentially a logarithmically weighted version of the desired arithmetic correlation. No such estimate is supplied.

If

\[
|H_{N,a}-\widehat H_{N,a}|\le E_H,
\]

then the admissible error for the one-column certificate is

\[
\widehat H_{N,a}-E_H>0.
\]

If the statistic itself is approximated pointwise,

\[
|\widetilde h_a(n)-h_a(n)|\le\varepsilon_n,
\]

then

\[
h_a^-(n)=\widetilde h_a(n)-\varepsilon_n
\]

is nonpositive on failure rows and is a lower approximation on success rows. After choosing \(\eta>0\) so that \(\eta h_a^-(n)\le1\) on all success rows, \(\eta h_a^-\) is a valid lower certificate; negative values on failure rows are allowed. This is a conditional consumer construction, not an estimate proved here.

A less target-aligned physical column is \(h(n)=\Lambda(n)\), adding

\[
\sum_{n\in S_N}1_{N-n\text{ prime}}\Lambda(n).
\]

It excludes the displayed bad measure because

\[
\Lambda(507)=\Lambda(527)=\Lambda(575)=0.
\]

However, \(\Lambda\) is nonzero on some composite prime powers, so it does not automatically annihilate every failure-supported measure. In general one would have to prove

\[
H\notin
\{h^T\rho:
\rho\ge0,\ M^T\rho=A,\ \operatorname{supp}\rho\subseteq Z_a\}.
\]

The support-aligned \(h_a\) makes this condition automatic, at the cost of making its moment much closer to the original target.

---

# 4. Self-audit

## Quantifiers

For one fixed \(N,D,a\), the certificate order is

\[
\exists\lambda\in\mathbb R^{\mathcal D_D}
\ \forall n\in S_N:
\quad
\sum_{d\mid n,d\le D}\lambda_d\le B_a(n),
\]

together with

\[
\sum_d\lambda_dA_d>0.
\]

The certificate may depend on \(N,D,a\), and—if permitted—on the available moment data.

For an asymptotic claim, the weaker relevant order would be

\[
\exists N_0\
\forall\text{ even }N\ge N_0\
\exists\lambda_N:
\quad
M_N\lambda_N\le b_N
\]

and

\[
\sum_d\lambda_{N,d}\widehat A_{N,d}
-
\sum_d|\lambda_{N,d}|E_{N,d}>0.
\]

A single \(\lambda\) uniform in \(N\) would be stronger and is not required by the finite formulation. The source's \(\forall x\exists A_x\) order supplies neither version.

## Minimax hypotheses

For the finite arithmetic LP:

- primal feasibility is witnessed by \(\rho=u\);
- dual feasibility is witnessed by \(\lambda=0\);
- \(b\ge0\) gives boundedness;
- the \(d=1\) column fixes total mass;
- finite LP duality gives equality and exact separation.

For an operator minimax argument, one additionally needs a common convex strategy set, a common arithmetic evaluation map, real-linear evaluations, and control of all mixed distributions. The reconstructed source statement does not verify those requirements.

## Positivity versus coefficient signs

The certificate condition is pointwise:

\[
w_\lambda(n)\le B_a(n).
\]

Neither \(w_\lambda\) nor the coefficients \(\lambda_d\) need be nonnegative. “Positive minorant” refers to the resulting weighted payoff or to a chosen evaluation, not to positivity of every coefficient. The source's inequality

\[
\operatorname{Re}\langle Av,w\rangle>0
\]

is positivity of one pair-dependent scalar evaluation, not positivity in the arithmetic pointwise order.

## Remaining free sums and labels

No asymptotic control is supplied here for:

- sums over source fibers or tree labels \(s\);
- independently chosen phases and projected vectors;
- endpoint choices \(A_-,A_+\);
- divisor sums \(\sum_d|\lambda_d|E_d\);
- the constrained \(r,q\) sums in \(H_{N,a}\);
- any remaining prime, semiprime, or complement-prime sums.

Even divisor columns are identically zero on \(S_N\), so their coefficients are free null directions in the finite LP.

## Adverse remainder

The source error \(24L(t)\tau\) is described only against an end diagonal block. It is not automatically a uniform error over all tested pairs or all arithmetic rows. To use it, one must prove that it controls the relevant vector action, use the adverse sign, and preserve the scalar margin. Even then it remains a same-pair result unless a common approximating operator is established.

## Failed and boundary tests

- **Failed certificate test:** \(N=1000,D=5\), both \(a=1\) and \(a=3/2\), has exact uncapped lower optimum \(0\), despite actual positive target count at least \(2\).
- **Boolean boundary:** for \(k=1\), degree-\(0\) moments fail to separate the parity classes, while the degree-\(1\) parity statistic does.

## Status classification

- **Source lemma:** used only as the reconstructed hypothesis; its pair-dependent quantifiers do not produce an arithmetic minorant.
- **Verified finite proof/computation:** the LP dual, exact separation alternative, optional-cap dual, and the \(N=1000,D=5\) integer construction above.
- **Conditional consumer:** a common operator would follow from an appropriate mixed minimax inequality and a proved arithmetic evaluation/order map; an extra support-aligned statistic would work if its weighted correlation had a certified positive lower bound.
- **Open distributional estimate:** asymptotic control of the required divisor moments, the adverse errors, or the constrained correlation \(H_{N,a}\) is not proved here.

No Goldbach-type theorem, invariant-subspace theorem, or new exponent \(a\) is obtained. In particular, no value such as \(1.63\ldots\) is used or reported.
