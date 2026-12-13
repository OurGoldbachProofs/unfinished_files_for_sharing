## Candidate conclusion

The proposed coefficient \(16\) survives, provided the moving singular set is handled by the finite one-prime comparison below, not by inserting a moving singular series into an asymptotic formula.

The comparison gives the factor
\[
\frac{s-1}{s-2},
\]
not \(2(s-1)/(s-2)\). Prime factors of \(N\) beyond the sieve cutoff are not recovered from \(J(R)\); instead, replacing the truncated product by the larger full product defining \(C_N\) is a valid upper-bound slack. The exceptional factor from \(r\) is present because \(r<R\) throughout the required range.

Thus the conditional numerical implication is positive, subject only to the supplied Li–Liu theorem and the supplied classical finite Selberg inequality.

---

# 1. Uniform two-linear-form upper bound

All logarithms are natural.

Put
\[
C_2=\prod_{s>2}\left(1-\frac1{(s-1)^2}\right),\qquad
C_N=C_2\prod_{\substack{s\mid N\\s>2}}\frac{s-1}{s-2}.
\]

For an even integer \(N\) and an odd prime \(r\nmid N\), define
\[
H=\left\lfloor\frac Nr\right\rfloor,\qquad
R=\left\lfloor\frac{\sqrt H}{(\log H)^{10}}\right\rfloor,
\]
and
\[
A_r(N)=\#\{1\le t\le H:\ t\ \text{and}\ N-rt\ \text{are prime}\}.
\]

## Theorem 1: uniform moving-prime upper bound

There is an absolute constant \(C\) such that, for every \(\varepsilon>0\), there is \(H_0(\varepsilon)\) with the following property.

Let \(N\) be even, let \(r\) be an odd prime with \(r\nmid N\), and put \(H=\lfloor N/r\rfloor\). If
\[
H\ge H_0(\varepsilon)
\quad\text{and}\quad
r\le R,
\]
then
\[
\boxed{
A_r(N)
\le
(16+\varepsilon)C_2
\left(\prod_{\substack{s\mid N\\3\le s\le R}}\frac{s-1}{s-2}\right)
\frac{r-1}{r-2}
\frac{H}{(\log H)^2}
+
C\frac{H}{(\log H)^3}.
}
\tag{1}
\]

Consequently,
\[
\boxed{
A_r(N)
\le
(16+\varepsilon)C_N
\frac{r-1}{r-2}
\frac{H}{(\log H)^2}
+
C\frac{H}{(\log H)^3}.
}
\tag{2}
\]

The constants and the choice of \(H_0(\varepsilon)\) are independent of \(N\), \(r\), and the prime factorization of \(N\). Equivalently, the main term may be written
\[
(16+o(1))C_N\frac{r-1}{r-2}\frac{H}{(\log H)^2},
\]
with the \(o(1)\) uniform as \(H\to\infty\).

No squarefreeness assumption on \(N\) is made; only its distinct prime divisors matter.

---

## Proof

### 1.1. Forbidden classes

Sieve the integers \(1\le t\le H\) by the two forms
\[
L_1(t)=t,\qquad L_2(t)=N-rt.
\]

For a prime \(s\), the forbidden classes are the roots modulo \(s\) of
\[
t\equiv0\pmod s
\quad\text{or}\quad
N-rt\equiv0\pmod s.
\]

Because \(N\) is even and \(r\) is odd:

- At \(s=2\), the two roots coincide, so there is one forbidden class.
- If \(s\) is odd and \(s\nmid Nr\), there are two distinct forbidden classes.
- If \(s\mid N\), the two roots coincide at \(0\), so there is one class.
- If \(s=r\), then \(N-rt\equiv N\not\equiv0\pmod r\), so only \(t\equiv0\pmod r\) is forbidden.

Thus
\[
\nu(s)=
\begin{cases}
1,&s=2\text{ or }s\mid Nr,\\
2,&s>2,\ s\nmid Nr.
\end{cases}
\tag{3}
\]
The local density is \(g(s)=\nu(s)/s\).

For squarefree \(d\), CRT gives exactly
\[
\nu(d)=\prod_{s\mid d}\nu(s)
\]
forbidden classes modulo \(d\). Hence, if \(\mathcal E_d\) denotes their union,
\[
\#(\mathcal E_d\cap[1,H])
=
\frac{\nu(d)}dH+e_d,
\qquad
|e_d|\le \nu(d).
\tag{4}
\]

The bound in (4) is exact and independent of \(N,r,H\).

---

### 1.2. The finite Selberg input

Use the supplied finite Selberg inequality: with
\[
h(s)=\frac{g(s)}{1-g(s)}=\frac{\nu(s)}{s-\nu(s)}
\]
and
\[
J_h(R)=\sum_{\substack{d\le R\\d\text{ squarefree}\\p\mid d\Rightarrow p\le R}}h(d),
\]
the sifted count satisfies
\[
S_r(H,R)
\le
\frac{H}{J_h(R)}
+
\sum_{\substack{d\mid\prod_{s\le R}s\\d\le R^2}}
\tau_3(d)|e_d|.
\tag{5}
\]

Here
\[
h(2)=1,
\]
while for odd \(s\),
\[
h(s)=
\begin{cases}
\dfrac1{s-1},&s\mid Nr,\\[1ex]
\dfrac2{s-2},&s\nmid Nr.
\end{cases}
\tag{6}
\]

No asymptotic for \(J_h\) is being assumed.

---

### 1.3. CRT remainder

Since \(d\) is squarefree,
\[
\tau_3(d)=3^{\omega(d)},\qquad
\nu(d)\le 2^{\omega(d)}.
\]
Therefore
\[
\tau_3(d)\nu(d)\le 6^{\omega(d)}\le \tau_6(d).
\]
The standard fixed divisor-function moment gives
\[
\sum_{d\le x}6^{\omega(d)}
\ll x(\log(2x))^5.
\]
Consequently,
\[
\sum_{\substack{d\le R^2\\d\text{ squarefree}}}
\tau_3(d)|e_d|
\ll R^2(\log(2R))^5.
\tag{7}
\]

Since
\[
R^2\le \frac{H}{(\log H)^{20}},
\qquad
\log R\le \frac12\log H,
\]
(7) gives
\[
\sum_{d\le R^2}\tau_3(d)|e_d|
\ll \frac{H}{(\log H)^{15}}
\ll \frac{H}{(\log H)^3}.
\tag{8}
\]

This is uniform in \(N\) and \(r\). The many exceptional prime divisors of an arbitrary primorial-type \(N\) do not enter the CRT error.

---

### 1.4. Finite comparison with the fixed model

Let \(h_0\) be the fixed model
\[
h_0(2)=1,\qquad h_0(s)=\frac2{s-2}\quad(s>2).
\]
Its Selberg sum is denoted \(J_0(R)\).

We compare \(J_h(R)\) and \(J_0(R)\) one exceptional prime at a time.

Fix an exceptional odd prime \(s\le R\). For any current positive multiplicative function \(\widetilde h\) differing from \(h_0\) only at other primes, write
\[
A=\sum_{\substack{d\le R\\s\nmid d}}\widetilde h(d),
\qquad
B=\sum_{\substack{d\le R/s\\s\nmid d}}\widetilde h(d).
\]
Then
\[
J_{\widetilde h}(R)=A+\widetilde h(s)B,
\qquad 0\le B\le A.
\tag{9}
\]

Changing the local value at \(s\) from
\[
h_0(s)=\frac2{s-2}
\]
to
\[
h_1(s)=\frac1{s-1}
\]
gives
\[
A+h_1(s)B
\ge
\frac{s-2}{s-1}\bigl(A+h_0(s)B\bigr).
\tag{10}
\]

Indeed, after multiplication by \(s-1\), (10) is
\[
(s-1)A+B\ge (s-2)A+2B,
\]
which is exactly \(A\ge B\).

This proves the important orientation:
\[
\frac{1+h_1(s)}{1+h_0(s)}
=
\frac{s/(s-1)}{s/(s-2)}
=
\frac{s-2}{s-1}.
\tag{11}
\]
Thus there is no extra factor \(2\).

Iterating (10) over the exceptional primes gives the exact finite inequality
\[
J_h(R)
\ge
J_0(R)
\prod_{\substack{3\le s\le R\\s\mid Nr}}
\frac{s-2}{s-1}.
\tag{12}
\]
Since \(r\nmid N\) and \(r\) is prime, the exceptional set is the disjoint union of the odd prime divisors of \(N\) and \(r\). Therefore
\[
\frac1{J_h(R)}
\le
\frac1{J_0(R)}
\left(\prod_{\substack{3\le s\le R\\s\mid N}}\frac{s-1}{s-2}\right)
\frac{r-1}{r-2}.
\tag{13}
\]

This comparison is entirely finite. It does not use a moving singular-series asymptotic.

---

### 1.5. Fixed-model coefficient

For the fixed model,
\[
S_0
=
\prod_s
\left(1-\frac{\nu_0(s)}s\right)
\left(1-\frac1s\right)^{-2}
=2C_2.
\]
The supplied fixed asymptotic is
\[
J_0(R)
=
\left(\frac1{2!S_0}+o(1)\right)(\log R)^2
=
\left(\frac1{4C_2}+o(1)\right)(\log R)^2.
\tag{14}
\]
Its implied error is independent of \(N,r\).

From the definition of \(R\),
\[
\log R
=
\frac12\log H-10\log\log H+o(1),
\]
and hence
\[
\frac1{J_0(R)}
=
\frac{16C_2+o(1)}{(\log H)^2}.
\tag{15}
\]

Combining (5), (8), (13), and (15) gives the sifted bound
\[
S_r(H,R)
\le
(16+o(1))C_2
\left(\prod_{\substack{3\le s\le R\\s\mid N}}\frac{s-1}{s-2}\right)
\frac{r-1}{r-2}
\frac{H}{(\log H)^2}
+
O\!\left(\frac{H}{(\log H)^3}\right).
\tag{16}
\]

---

### 1.6. Small prime values and the endpoint

If \(t\) and \(N-rt\) are both prime, then either:

1. \(t>R\) and \(N-rt>R\), in which case \(t\) survives the sieve; or
2. \(t\le R\); or
3. \(N-rt\le R\) is prime.

Thus
\[
A_r(N)\le S_r(H,R)+2\pi(R).
\tag{17}
\]
For each small prime \(\ell\le R\), the equation
\[
N-rt=\ell
\]
determines at most one \(t\), so the second small-value contribution is at most \(\pi(R)\).

Because \(r\nmid N\),
\[
N-rH=N\bmod r\in\{1,\dots,r-1\}.
\]
Thus \(N-rt>0\) throughout \(1\le t\le H\); there is no negative-value endpoint. If the endpoint value is \(1\), it is harmlessly overcounted by the sieve. If it is prime, it is one of the small-prime exceptions.

Finally,
\[
2\pi(R)\le 2R
\ll \frac{H}{(\log H)^3},
\]
so (17) is absorbed into the additive error. This proves (1).

For (2), simply note that
\[
\prod_{\substack{3\le s\le R\\s\mid N}}\frac{s-1}{s-2}
\le
\prod_{\substack{s\mid N\\s>2}}\frac{s-1}{s-2}
=\frac{C_N}{C_2}.
\]
This is where prime factors of \(N\) beyond \(R\) are handled: they are not obtained from \(J_h(R)\), but adding their positive factors only enlarges the upper bound. No uniform asymptotic for the full moving singular product is used.

---

# 2. Application to the narrow band

Let
\[
a_0=1.4,\qquad a_1=1.39900,
\]
so the exponents are \(0.4\) and \(0.399\). The representations in
\[
D_{1,1.4}(N)\setminus D_{1,1.399}(N)
\]
have prime \(r\) and
\[
q^{0.399}<r\le q^{0.4}.
\]

Set
\[
\delta=\frac1{100000},\qquad
\beta=\frac27,\qquad
\alpha=(1-\delta)\frac{399}{1399}.
\]

## 2.1. The large-product range

If
\[
rq\le N^{1-\delta},
\]
then
\[
N-N^{1-\delta}\le p<N.
\]
There are at most \(N^{1-\delta}+1\) possible integers \(p\). For fixed \(p\), the prime factorization of
\[
N-p=rq
\]
determines \(r,q\) uniquely in the required order, because
\[
r\le q^{0.4}<q
\]
for \(q\ge2\). Hence this part contributes at most
\[
N^{1-\delta}+1.
\tag{18}
\]
This is charged once globally, not once per \(r\), and
\[
N^{1-\delta}=o\!\left(C_N\frac{N}{(\log N)^2}\right)
\]
because \(C_N\ge C_2>0\).

---

## 2.2. The remaining \(r\)-range

Suppose
\[
rq>N^{1-\delta}.
\]
Since \(r>q^{399/1000}\),
\[
q<r^{1000/399},
\]
and therefore
\[
N^{1-\delta}<rq<r^{1399/399}.
\]
Thus
\[
r>N^{(1-\delta)399/1399}=N^\alpha.
\tag{19}
\]

Also \(r\le q^{2/5}\) gives \(q\ge r^{5/2}\), so
\[
rq\ge r^{7/2}.
\]
Since \(rq<N\),
\[
r<N^{2/7}=N^\beta.
\tag{20}
\]

Thus every remaining representation has
\[
N^\alpha<r\le N^\beta.
\tag{21}
\]

---

## 2.3. Verification that \(r<R\)

For \(r\le N^\beta\),
\[
\frac Nr\ge N^{1-\beta}=N^{5/7}.
\]
For large \(N\),
\[
H=\left\lfloor\frac Nr\right\rfloor\ge \frac12N^{5/7}.
\]
Also \(H\le N\), so
\[
R
=
\left\lfloor\frac{\sqrt H}{(\log H)^{10}}\right\rfloor
\gg
\frac{N^{5/14}}{(\log N)^{10}}.
\]
Because
\[
\frac{5}{14}-\frac27=\frac1{14}>0,
\]
we have
\[
R>N^{2/7}\ge r
\]
for all sufficiently large \(N\), uniformly in the eligible \(r\). Therefore the local factor
\[
\frac{r-1}{r-2}
\]
is indeed present in Theorem 1.

---

## 2.4. The cases \(r\mid N\)

If \(r\mid N\), then from
\[
N=p+rq
\]
we get \(r\mid p\). Since \(p\) is prime,
\[
p=r.
\]
Thus
\[
N=r(q+1),\qquad q=\frac Nr-1.
\]
For each prime divisor \(r\) of \(N\), there is at most one such representation. Hence the total contribution is at most
\[
\omega(N)\le \frac{\log N}{\log2}
=o\!\left(C_N\frac{N}{(\log N)^2}\right).
\tag{22}
\]

This includes \(r=2\). Repeated prime powers in \(N\) cause no additional representations and no additional local factors.

For odd \(r\nmid N\), the case \(p=2\) forces \(q=2\) by parity; conversely \(q=2\) forces \(p=2\). This is covered by the small-value term \(t=2\) in Theorem 1.

---

## 2.5. Summation over prime \(r\)

Apply (2) with
\[
H_r=\left\lfloor\frac Nr\right\rfloor.
\]
Uniformly for \(r\le N^\beta\),
\[
\frac{H_r}{(\log H_r)^2}
=
\frac{N/r}{\log^2(N/r)}(1+o(1)).
\tag{23}
\]
Moreover,
\[
\log(N/r)\ge(1-\beta)\log N.
\tag{24}
\]

The local \(r\)-factor satisfies
\[
\frac{r-1}{r-2}=1+\frac1{r-2}.
\]
Consequently,
\[
\sum_{\substack{N^\alpha<r\le N^\beta\\r\text{ prime}}}
\frac1r\frac{r-1}{r-2}
=
\sum_{\substack{N^\alpha<r\le N^\beta\\r\text{ prime}}}\frac1r
+
O(N^{-\alpha}).
\tag{25}
\]
Mertens' theorem on the fixed exponent band gives
\[
\sum_{\substack{N^\alpha<r\le N^\beta\\r\text{ prime}}}\frac1r
=
\log\frac{\beta}{\alpha}+o(1).
\tag{26}
\]

The additive errors in (2) sum uniformly:
\[
\sum_r\frac{H_r}{(\log H_r)^3}
\ll
\frac{N}{(\log N)^3}
\sum_r\frac1r
\ll \frac{N}{(\log N)^3}.
\tag{27}
\]

Therefore the number \(E(N)\) of representations in the narrow difference satisfies
\[
E(N)
\le
(16+o(1))
C_N\frac{N}{(\log N)^2}
\frac1{(1-\beta)^2}
\log\frac{\beta}{\alpha}
+o(H_N),
\tag{28}
\]
where
\[
H_N=C_N\frac{N}{(\log N)^2}.
\]
Equivalently,
\[
\frac{E(N)}{H_N}
\le
\frac{16}{(1-\beta)^2}
\log\frac{\beta}{\alpha}
+o(1).
\tag{29}
\]

---

# 3. Exact rational comparison with \(0.062\)

We have
\[
1-\beta=\frac57,
\qquad
\frac{16}{(1-\beta)^2}
=
16\frac{49}{25}
=
\frac{784}{25}.
\tag{30}
\]

Also
\[
\frac{\beta}{\alpha}
=
\frac{2/7}{(99999/100000)(399/1399)}
=
\frac{2798}{2793}\frac{100000}{99999}
=
\frac{279800000}{279297207}.
\tag{31}
\]
Hence
\[
\frac{\beta}{\alpha}-1
=
\frac{502793}{279297207}.
\tag{32}
\]

Using \(\log u\le u-1\),
\[
\frac{16}{(1-\beta)^2}\log\frac{\beta}{\alpha}
\le
\frac{784}{25}\frac{502793}{279297207}
=
\frac{394189712}{6982430175}.
\tag{33}
\]

Now \(0.062=31/500\), and
\[
\frac{394189712}{6982430175}<\frac{31}{500}
\]
because
\[
31\cdot 6982430175
-
500\cdot394189712
=
19360479425>0.
\tag{34}
\]

Thus
\[
\boxed{
\frac{16}{(1-\beta)^2}\log\frac{\beta}{\alpha}
<0.062.
}
\tag{35}
\]
The exact rational slack in this comparison is
\[
\frac{31}{500}
-
\frac{394189712}{6982430175}
=
\frac{19360479425}{3491215087500}>0.
\tag{36}
\]

The uniform \(o(1)\) terms in (29), together with the globally charged errors (18) and (22), can therefore be made smaller than this fixed positive gap.

---

# 4. Conditional implication

Treat the supplied Li–Liu result as an input:

> Under the stated full \(\mathrm{WEH}(0.999)\), every sufficiently large even \(N\) satisfies
> \[
> D_{1,1.4}(N)>0.062\,H_N.
> \]

The unconditional upper bound above shows that, for sufficiently large even \(N\),
\[
D_{1,1.4}(N)-D_{1,1.39900}(N)
\le
(0.062-\eta)H_N
\]
for some fixed \(\eta>0\). Therefore
\[
D_{1,1.39900}(N)
\ge
D_{1,1.4}(N)
-
\bigl(D_{1,1.4}(N)-D_{1,1.39900}(N)\bigr)>0.
\]

Hence, in the notation supplied,
\[
\boxed{
\mathrm{WEH}(0.999)
\Longrightarrow
D_{1,1.39900}(N)>0
}
\]
for every sufficiently large even \(N\).

This is a conditional candidate implication, not a new unconditional record.

---

# 5. Self-audit

1. **Finite Selberg input:** Only the supplied finite inequality is used. No moving singular-series asymptotic is assumed.

2. **Fixed-model constant:** The fixed model has \(S_0=2C_2\), hence \(1/(2!S_0)=1/(4C_2)\). The cutoff \(\log R\sim \tfrac12\log H\) supplies the other factor \(4\), giving \(16C_2\).

3. **Local-factor orientation:** The one-prime comparison is
   \[
   A+\frac{B}{s-1}\ge \frac{s-2}{s-1}\left(A+\frac{2B}{s-2}\right),
   \]
   because \(A\ge B\). The reciprocal factor is therefore \((s-1)/(s-2)\), with no erroneous factor \(2\).

4. **Primes beyond \(R\):** No factor for such primes is derived from \(J_h(R)\). The proof deliberately replaces the truncated \(N\)-product by the larger full product in \(C_N\).

5. **Arbitrary factorization of \(N\):** The finite comparison is iterated one prime at a time and has no error depending on \(\omega(N)\). Repeated prime powers do not change the local residue count.

6. **The factor from \(r\):** It is legitimate only when \(r\le R\). The exponent check
   \[
   \frac{5}{14}>\frac27
   \]
   proves this uniformly in the application.

7. **CRT error:** The exact counting error is \(|e_d|\le\nu(d)\), and the divisor moment gives \(O(H/\log^{15}H)\), stronger than required.

8. **Small prime values:** Both \(t\le R\) and \(N-rt\le R\) are charged. Each small value of the second form gives at most one \(t\).

9. **Endpoint:** For \(r\nmid N\), \(N-r\lfloor N/r\rfloor\in[1,r-1]\), so no zero or negative second-form value occurs. The \(r\mid N\) endpoint is handled separately.

10. **\(p=2,q=2\):** For odd \(r\), parity makes \(p=2\) equivalent to \(q=2\); this is covered by the small-value exception. The case \(r=2\) is in the \(r\mid N\) count.

11. **Global small-product charge:** The \(N^{1-\delta}\) term is charged once, not once per \(r\).

12. **Summation:** The additive sieve errors are summed as \(O(N/\log^3N)\), using \(\sum 1/r=O(1)\) on the fixed exponent band. No uniform short-interval PNT is used.

13. **Numerical margin:** The strict rational inequality (35) has a fixed positive gap, so the non-explicit uniform \(o(1)\) does not leave an unpaid main-term constant.

No use is made of the \(K=8\) bad-range estimate, Maynard–Chan weights, GRH, full-scale independence of residue classes, Möbius-correlation positivity, or any unreplayed prior M78 claim.
