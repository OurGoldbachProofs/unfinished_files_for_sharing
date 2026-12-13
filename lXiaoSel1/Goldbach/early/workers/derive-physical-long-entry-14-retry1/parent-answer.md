## Audit verdict

The physical chart does supply the missing input to the checked one-/two-long theorem. No squarefree unfolding of \(\rho_N\), no termwise prime support for Heath-Brown factors, and no global chart-independent error estimate is needed.

The conclusion is a uniform logarithmic saving for the one-/two-long branches. It is **not** a fixed-power saving for the \(\epsilon_x\)-term, since the stipulated
\[
\epsilon_x=\exp\!\bigl(-c(\log\log x)^2\log\log\log x\bigr)
\]
is only \(x^{-o(1)}\). A fixed-power conclusion would require the exact additional hypothesis \(\epsilon_x\ll x^{-\eta}\) for some fixed \(\eta>0\).

---

## 1. Simultaneous parameter choices

Put
\[
\Theta_{\rm loc}:=\frac{599/1000+3/5}{2}=\frac{1199}{2000}.
\]
Choose, successively,
\[
0<\zeta<
\frac12\min\left\{
\frac{a_*}{100},
\frac{1-\Theta_{\rm loc}}{20},
\frac{1-\frac32\Theta_{\rm loc}}{40}
\right\},
\qquad \sigma=\frac{\zeta}{2000},
\]
then
\[
0<\kappa<
\frac12\min\left\{
\kappa_*,\frac{\sigma}{200},
\frac1{2K_{\rm mom}}
\right\},
\]
and finally
\[
0<k_0<
\frac12\min\left\{
\frac{\kappa}{4(1+\kappa)},
1-\frac{\theta_*}{\Theta_{\rm loc}}
\right\}.
\]
These choices give
\[
\frac{\theta_*}{1-k_0}<\Theta_{\rm loc}<\frac35,
\]
and
\[
20\zeta+\Theta_{\rm loc}<1,\qquad
40\zeta+\frac32\Theta_{\rm loc}<1.
\]

Because \(x\ge cN^{1-k_0}\),
\[
D_*\le N^{\theta_*}
 \ll x^{\theta_*/(1-k_0)}
 \le x^{\Theta_{\rm loc}}
\]
for all sufficiently large \(N\). Also
\[
(1-k_0)(1+\kappa)>1,
\]
so the harmless constant \(c\) can be absorbed for large \(N\), giving
\[
N\le x^{1+\kappa}.
\]
The upper chart comparison below gives \(x\le CN\), hence \(c_0x\le N\).

---

## 2. Physical coefficient and exact mean

For fixed \(J,B\), uniformly in the local range \(D\le D_*\),
\[
\sum_{\substack{q\le D\\(q,N)=1}}|\rho_N(q)|
 \ll D(\log x)^{C_q},
\]
\[
\sum_{\substack{q\le D\\(q,N)=1}}q^{1/2}|\rho_N(q)|
 \ll D^{3/2}(\log x)^{C_q},
\]
and
\[
\sum_{\substack{q\le D\\(q,N)=1}}\frac{|\rho_N(q)|}{\phi(q)}
 \ll (\log x)^{C_q}.
\]
Indeed, \(\tau(q)^J\le d_{2^J}(q)\), and
\[
\frac1{\phi(q)}
=\frac{q/\phi(q)}q
\ll \frac{\tau(q)}q.
\]
Also \(\log N\asymp\log x\), so the stipulated \(\log^BN\) bound is a \(\log^Bx\) bound.

Thus the exact coprime mean may use exactly
\[
\sum_{\substack{q\le D\\(q,N)=1}}
 \frac{\rho_N(q)}{\phi(q)}
\]
and no second \(1/\phi(q)\) is introduced. Its absolute coefficient sum is polylogarithmic. The congruence side has only the \(D\)- or \(D^{3/2}\)-type absolute sums appearing in the checked theorem.

For \(b\ne N\), the physical congruence is \(q\mid b-N\), and therefore
\[
\sum_{\substack{q\le D_*,(q,N)=1\\q\mid b-N}}|\rho_N(q)|
 \le (\log N)^B\sum_{d\mid |b-N|}d_{2^J}(d)
 =(\log N)^B d_{2^J+1}(|b-N|).
\]
This is bounded by a fixed power of \(\tau(|b-N|)\), so it is exactly of the type covered by the mixed moment estimate below.

The support condition \((q,N)=1\) is retained throughout. It is what makes the residue
\[
Nm^{-1}\pmod q
\]
primitive whenever \((m,q)=1\), and it is not enlarged by any coefficient unfolding.

---

## 3. Complete-product trim, \(b=N\), and proper powers

Let
\[
Y=2N^{1-k_0}.
\]
For large \(N\), \(Y<N\). The smooth trim can be chosen equal to zero below \(N^{1-k_0}\) and equal to one above \(Y\), with fixed-shape logarithmic derivatives.

For ordinary labelled factorizations, the number of labels producing a given complete product \(b\) is bounded by \(d_{k_*}(b)\), up to the fixed polylogarithmic geometric factor. On the congruence side, the additional \(b\)- and \(|b-N|\)-divisor factors are handled by the moment lemma below. Since
\[
N\ll Y^{1+\kappa},
\]
the interval version applies with interval length \(Y\) and shift \(N\). Hence
\[
E_{\rm trim,cong}\ll N^{1-k_0}(\log N)^C.
\]
On the exact-mean side there is no \(|b-N|\)-divisor factor, and the \(1/\phi(q)\) sum is polylogarithmic, giving the same bound. Thus the trim has a fixed power saving.

For a proper prime power \(\ell=p^r\), \(r\ge2\), the lower physical restriction gives
\[
\ell\ge cN^{a_*}.
\]
For every fixed \(C\),
\[
\sum_{\substack{p^r\ge cN^{a_*}\\r\ge2}}
 \frac{d_C(p^r)}{p^r}
 \ll N^{-a_*/2+o(1)}.
\]
The \(r=2\) sum is dominant. Ignoring primality of the remaining labelled variables only increases their count, which is bounded by a fixed divisor function. Thus the total contribution of terms in which at least one original group is a proper power is
\[
\ll N^{1-a_*/2+o(1)}
\]
before the congruence restriction. On the congruence side, the divisor sum in \(|b-N|\) is bounded pointwise by \(N^\varepsilon\); choosing \(\varepsilon<a_*/4\) preserves a power saving. On the mean side, the same estimate is easier. There are only \(2^{k_*}\) choices of corrected groups.

At \(b=N\), one cannot use \(\tau(0)\). The weighted number of labelled representations of \(N\) is at most \(d_{Ck_*}(N)N^{o(1)}=N^{o(1)}\). Every admissible \(q\) divides \(0\), so the absolute coefficient sum contributes at most
\[
\sum_{q\le D_*}|\rho_N(q)|\,N^{o(1)}
 \ll D_*N^{o(1)}
 \ll N^{\theta_*+o(1)}.
\]
In the pure prime chart this term may in fact vanish because \(N\) is even and all original primes eventually exceed \(2\), but the stated bound does not rely on that.

Consequently the total pre-Heath-Brown error is
\[
E_{\rm pre}
 \ll N^{1-k_0+o(1)}
   +N^{1-a_*/2+o(1)}
   +N^{\theta_*+o(1)}
 \ll N^{1-\eta_{\rm pre}+o(1)}
\]
for
\[
\eta_{\rm pre}
=\min\left\{k_0,\frac{a_*}{2},1-\theta_*\right\}>0.
\]

No squarefree collision estimate has been inserted here: the same physical \(\rho_N\) is used throughout.

---

## 4. Exact Heath-Brown identity and rough factors

Let
\[
Z=(2R)^{1/3},\qquad \mu_Z=\mu\,1_{[1,Z]}.
\]
Since
\[
(\mu-\mu_Z)^{*3}*1^{*2}*\log
\]
vanishes on \(n\le2R\), expanding and using \(\mu*1=\varepsilon\) and \(\mu*\log=\Lambda\) gives
\[
\Lambda
=
3\mu_Z*\log
-3\mu_Z^{*2}*1*\log
+\mu_Z^{*3}*1^{*2}*\log,
\]
i.e.
\[
\Lambda
=\sum_{j=1}^3(-1)^{j-1}\binom3j
 \mu_Z^{*j}*1^{*(j-1)}*\log.
\]
This is exact on \(n\le2R\).

At the original-group level,
\[
1_{\mathbb P}(n)
=\frac{\Lambda(n)}{\log n}
-\sum_{\substack{r\ge2\\n=p^r}}\frac1r.
\]
The second term is precisely the proper-power correction bounded above. The actual logarithms are retained. In logarithmic slot coordinates they are smooth:
\[
\log(Ue^u)=\log U+u,
\qquad
\frac1{\log(Ue^u)}
=\frac1{\log U}\frac1{1+u/\log U}.
\]
There is no singularity on an original prime slot because those variables are \(\gg N^{a_*}\).

The rough projector distributes over convolution variables, with \(P^-(1)=\infty\). No prime indicator is imposed on a \(1\)- or \(\log\)-slot. A composite product of convolution variables remains inside its single signed Heath-Brown term.

Moreover,
\[
Z_i=(2R_i)^{1/3}\le (2X)^{1/3}
 \le X^{1/3+\zeta/4}
\]
for large \(N\). Hence no \(\mu_Z\)-factor can occupy the forbidden long-slot range. The long variables are therefore of the permitted \(1\)- or \(\log\)-type.

---

## 5. The actual geometric chart

There are at most \(6k\) convolution slots per chart, or at most \(6k+1\) if one common slot is counted separately. If \(U_i\) is the lower dyadic scale, then each convolution variable lies in \([U_i,2U_i)\), while the original complete product lies in \([X,X^+]\). Therefore
\[
X\le 2^{6k+1}x,\qquad x\le X^+,
\]
and the requested, slightly weaker bounds follow:
\[
2^{-7k-1}X\le x\le 2^{6k-1}X^+.
\]
The trim and the original product comparison then give
\[
cN^{1-k_0}\le x\le CN.
\]

Let
\[
A=2^{6k_*+2}X^+.
\]
The preceding comparison shows \(A\asymp_{k_*}x\). Since \(f\) is eventually increasing,
\[
f(x)\le z=f(A).
\]
Also \(\log A=\log x+O_{k_*}(1)\), hence
\[
z
=\exp\!\left(\frac{\log A}{(\log\log A)^3}\right)
\le x^{2/(\log\log x)^3}
\]
for all sufficiently large \(x\).

### Smooth extension

Let \(Q\) be the bounded rectangle in
\[
u_i=\log(n_i/U_i)
\]
on which the actual geometric factor is being used. Choose a fixed smooth cutoff \(\eta_Q\), equal to one on \(Q\), supported in a fixed enlargement of \(Q\), and with derivatives uniformly bounded in the bounded family of rectangles. If the physical \(W_N\) is already defined on a neighborhood, take
\[
\widetilde w=\eta_Q W_N;
\]
otherwise use a fixed smooth extension operator before multiplying by \(\eta_Q\). The extension agrees with the actual factor on \(Q\). It introduces no characteristic function and hence no sharp coupled boundary when the original support crosses a slot rectangle.

All actual logarithmic factors, fixed binomial coefficients, \(1/\log U\) scalars, and the smooth trim are absorbed into \(\widetilde w\). The physical derivative contract gives
\[
D_w
:=\sum_{S\subseteq[s]}
 \left\|\partial_{2S}\widetilde w\right\|_1
 \ll (\log x)^{C_w}.
\]

For the Fourier transform convention
\[
\widehat w(\xi)
=\int_{\mathbb R^s}\widetilde w(u)e^{-2\pi i u\cdot\xi}\,du,
\]
integrating twice in every coordinate with \(|\xi_i|\ge1\) gives
\[
|\widehat w(\xi)|
\ll_s
\left\|\partial_{2T}\widetilde w\right\|_1
\prod_{i\in T}|\xi_i|^{-2},
\qquad
T=\{i:|\xi_i|\ge1\}.
\]
Thus
\[
\|\widehat w\|_1\ll_sD_w.
\]
For \(H\ge1\), splitting according to a coordinate with \(|\xi_i|>H\) gives
\[
\int_{\|\xi\|_\infty>H}|\widehat w(\xi)|\,d\xi
\ll_s\frac{D_w}{H}.
\]
There is no \(H^s\) frequency-count factor.

If the checked theorem requires nonnegative smooth weights, a smooth majorant can be obtained by mollifying \(|\widetilde w|\) on the fixed bounded rectangle and adding a fixed uniform-continuity error. This preserves polylogarithmic derivative norms and introduces no arithmetic cutoff.

---

## 6. Mixed divisor moment

For fixed \(K\ge1\), the elementary interval estimate
\[
\sum_{n\in I}d_K(n)
\ll_K
 |I|(\log 2U)^{K-1}
 +U^{1-1/K}(\log 2U)^{K-2}
\]
holds for every interval \(I\subset[1,U]\). It follows by ordering the \(K\) divisor variables and inducting on \(K\): the smallest factor is at most \(U^{1/K}\).

For
\[
U\ll x^{1+\kappa},
\qquad |I|\ll x,
\]
the second term is
\[
\ll x^{(1+\kappa)(1-1/K)}(\log x)^{K-1}.
\]
Since \(\kappa\le1/(2K)\),
\[
(1+\kappa)\left(1-\frac1K\right)
\le 1-\frac1{2K},
\]
so
\[
\sum_{n\in I}d_K(n)
\ll_K x(\log x)^{K-1}.
\]

The pointwise inequality
\[
d_r(n)^2\le d_{r^2}(n)
\]
follows prime by prime from
\[
\binom{e+r}{r-1}^{\!2}
\le \binom{e+r^2}{r^2-1},
\]
because the ratio of successive sides is governed by
\[
\left(\frac{e+r}{e+1}\right)^2
\le\frac{e+r^2}{e+1}.
\]
Also \(\tau(n)^j\le d_{2^j}(n)\). Hence, with
\[
K_{\rm mom}=2^{2\max(R,S,1)},
\]
Cauchy–Schwarz gives
\[
\begin{aligned}
\sum_{\substack{b\in J\\b\ne a}}
 \tau(b)^R\tau(|b-a|)^S
&\le
\left(\sum_{b\in J}d_{2^{2R}}(b)\right)^{1/2}
\left(\sum_{b\in J}d_{2^{2S}}(|b-a|)\right)^{1/2}\\
&\ll x(1+\log x)^{K_{\rm mom}-1}.
\end{aligned}
\]
If \(a\) lies inside \(J\), deleting \(b=a\) splits the shifted values into at most two intervals. If \(a<0\) or \(a>Cx\), they form one interval. In every case their upper endpoint is \(O(x^{1+\kappa})\).

This proves the required mixed moment. It is used with \(a=N\), which is legitimate because \(N\le x^{1+\kappa}\). It is not used on the exact-mean side, where no divisor of \(b-N\) occurs.

---

## 7. Separated short coefficient and long profiles

Each short arithmetic coefficient is a convolution of factors of the following types:

- \(\mu(m)1_{m\le Z}\), whose absolute \(\ell^1\)-norm is at most \(Z\);
- a \(1\)-slot on a dyadic interval, whose \(\ell^1\)-norm is at most its length;
- a \(\log\)-slot, whose \(\ell^1\)-norm is at most its length times \(O(\log x)\);
- the rough projector, which only decreases the absolute sum;
- the bounded smooth chart factor.

Convolution multiplies \(\ell^1\)-norms. Since there are only \(6k_*\) slots and the product of their scales is \(M\),
\[
\sum_m|\alpha_m|\ll M(\log x)^{C_\alpha}.
\]
No primality of the factors is used.

The long profiles are the actual smooth extension multiplied by a \(1\)- or \(\log\)-factor and by the permitted sign-independent rough cutoff. In rescaled logarithmic coordinates, the chain rule gives
\[
\|g\|_1+\|g'\|_1\ll(\log x)^{C_g}
\]
for the one-long core and
\[
\|g\|_1+\|g''\|_1\ll(\log x)^{C_g}
\]
for the two-long core. Endpoint transitions are placed in strips of width
\[
\delta_x=(\log x)^{-B_{\rm strip}}.
\]
Their total mass is \(O(\delta_x)\), and after rescaling each transition its shape derivatives are fixed. Thus the checked endpoint input is met without a sharp joint domain.

---

## 8. Fourier/Mellin tail and absolute modulus sums

The absolute modulus factors that can multiply the omitted Fourier mass are bounded by
\[
\mathcal S_0(D)\ll D(\log x)^{C_q},
\qquad
\mathcal S_{1/2}(D)\ll D^{3/2}(\log x)^{C_q}.
\]
On the mean side the corresponding factor is only
\[
\mathcal S_{-1}(D)\ll(\log x)^{C_q}.
\]
Therefore the omitted mixed Mellin mass is bounded, up to fixed chart scalars, by
\[
(\log x)^{C_{\rm sc}}\frac{D_w}{H}\,
M\mathcal S_0(D)
\]
in the one-long case and by the analogous
\[
(\log x)^{C_{\rm sc}}\frac{D_w}{H}\,
M\mathcal S_{1/2}(D)
\]
in the two-long case. These are no larger than the modulus-bearing terms in the checked theorem, apart from logarithms.

Choose
\[
H=(\log x)^{C_H}
\]
after fixing all derivative and moment orders. Since the Fourier argument uses the \(L^1\)-measure of \(\widehat w\), not a frequency count, the theorem's logarithmic exponent does not acquire a factor proportional to \(C_H\).

---

## 9. Application of the checked one-/two-long theorem

Set \(D=D_*\) in local units. The preceding work gives
\[
D\le x^{\Theta_{\rm loc}},
\qquad
|\rho_N(q)|\le \tau(q)^J(\log x)^{O(1)},
\]
and all chart, short-coefficient, profile, endpoint, and mixed-tail hypotheses of the checked theorem.

For the one-long branch, the permitted theorem gives
\[
E_1
\ll
(\log x)^{C_1}
\bigl(MU\epsilon_x+My+MyD\bigr).
\]
Here
\[
x\asymp MU,\qquad M\le x^{20\zeta},\qquad D\le x^{\Theta_{\rm loc}}.
\]
Also
\[
z\le x^{2/L^3},\qquad
y=z^{2\lfloor L^2\rfloor+1}\le x^{6/L},
\quad L=\log\log x,
\]
for large \(x\). Hence
\[
E_1
\ll
(\log x)^{C_1}
\left[
x\epsilon_x
+x^{20\zeta+6/L}
+x^{20\zeta+\Theta_{\rm loc}+6/L}
\right].
\]

For the two-long branch,
\[
E_2
\ll
(\log x)^{C_2}
\left[
MUV\epsilon_x+M(U+V)y+My^2+My^2D^{3/2}
\right].
\]
Now
\[
x\asymp MUV,\qquad U,V\ge x^\nu,\qquad M\le x^{40\zeta}.
\]
Therefore
\[
M(U+V)\ll x^{1-\nu},
\]
and
\[
E_2
\ll
(\log x)^{C_2}
\left[
x\epsilon_x
+x^{1-\nu+6/L}
+x^{40\zeta+12/L}
+x^{40\zeta+\frac32\Theta_{\rm loc}+12/L}
\right].
\]

The retained Kloosterman residue is the primitive class
\[
Nm^{-1}\pmod q,
\qquad (q,N)=1,\quad (m,q)=1,
\]
and the arbitrary-modulus bound
\[
|S(j,\ell;q)|
\le \tau(q)q^{1/2}(j,\ell,q)^{1/2}
\]
is used exactly as in the permitted checked input. No rederivation is needed.

Let
\[
\Delta_1=
\min\left\{
1-20\zeta,\,
1-20\zeta-\Theta_{\rm loc},\,
1-20\zeta-\frac32\Theta_{\rm loc}
\right\}>0
\]
and
\[
\Delta_2=
\min\left\{
\nu,\,
1-40\zeta,\,
1-40\zeta-\frac32\Theta_{\rm loc}
\right\}>0.
\]
Choose
\[
\delta=\frac12\min(\Delta_1,\Delta_2).
\]
For sufficiently large \(L\), all non-\(\epsilon_x\) terms are \(O(x^{1-\delta})\). For every fixed \(A>0\),
\[
(\log x)^{C_i}\epsilon_x\le(\log x)^{-A}
\]
eventually. The Fourier tail is made at most \(x(\log x)^{-A}\) by choosing \(C_H\) larger than the fixed chart, coefficient, and derivative exponents plus \(A\). Independently choose \(B_{\rm strip}\) larger than the fixed endpoint exponent plus \(A\). Thus the endpoint and Fourier tolerances are also \(O(x(\log x)^{-A})\).

There is no circularity:

- \(R,S,K_{\rm mom}\), and the derivative orders are fixed first.
- The checked theorem's exponents do not depend on \(C_H\), because no frequency-count factor is used.
- Endpoint profiles are fixed-shape after rescaling, so their use does not make the theorem exponent depend on \(B_{\rm strip}\).
- \(C_H\) and \(B_{\rm strip}\) are then chosen once for the desired \(A\).

---

## 10. Physical one-/two-long entry

For every fixed \(A>0\), there is a threshold
\[
N_0=N_0(k_*,a_*,c,C,J,B,R,S,\nu,
\text{fixed derivative and theorem constants},A)
\]
such that uniformly for every allowed even \(N\ge N_0\), every physical chart, and all \(1\le k\le k_*\),
\[
E_{\rm long,1}+E_{\rm long,2}
\ll
N(\log N)^{-A}+N^{1-\delta}.
\]
Together with the pre-Heath-Brown power-saving terms,
\[
E_{\rm physical,1+2}
\ll
N^{1-\eta_{\rm pre}+o(1)}
+N(\log N)^{-A}
+N^{1-\delta}.
\]

No new main term is introduced by a composite Heath-Brown factor, and no prime-support condition is imposed on the convolution variables.

### Self-audit limitations

1. The stipulated \(\epsilon_x\) gives an arbitrarily large logarithmic saving, but not a fixed power saving. A downstream claim of \(O(N^{1-\eta})\) for the entire one-/two-long branch would need the additional quantitative hypothesis
   \[
   \epsilon_x\ll x^{-\eta}
   \]
   for some fixed \(\eta>0\).

2. A sharp original-prime coincidence mask such as \(1_{p_i\ne p_j}\) is not supplied by the physical contract. Repeated labelled primes must remain included unless the explicit formula for \(W_N\) itself vanishes there.

3. No sharp “wall” mask may be inserted at a slot boundary, and no replacement of the physical \(\rho_N\) by an analytically unfolded squarefree coefficient is justified. The proof above uses \(\rho_N\) directly.

4. No global \(O(N^{1-\eta_0+o(1)})\) estimate was transferred to individual \(x\)-charts; all estimates above are local to the chart and use its actual \(x,M,U,V,D\).
