# R87 · A vector identity for the actual smooth and long-label tests

**What this adds.** The smooth representation in [R86 S/A](../../round86/literature/smooth-bridge.md) evaluated one fixed weight. [LD2](../../round86/long-divisors/rough.md) computed a rough Möbius short term for the unmarked twin count. Here an entire vector of labels, including marked products and the empty product, is controlled in total variation. The same positive prime-pair measure occurs with opposite signs in two gauges. We first compute a sign-changing endpoint without sieving n, then add a genuine lower cutoff on every prime factor of n, not just a cap on the number of occupied bands. **No sign saving on the full twin residual is inferred.** All asymptotics are separate for each fixed orientation.

## 1. Conventions and an exact separation

Take \(X<n\le2X,\ h\in\{-2,2\},\ P=1_{\mathbb P},\ L=\log X,\ l(v)=\log v/L,\ \mathfrak S=2\prod_{p>2}(1-1/(p-1)^2),\ H=\mathfrak S X/L^2\).
Write \([F]=H^{-1}\sum_n P(n+h)F(n)\). The X-dependent label set is
\[
 {\cal A}=\{a\le D:P^-(a)>X^\alpha\},\qquad \alpha=.161,\quad P^-(1)=+\infty.
\]
No squarefree condition on a. Take \(X^{.2}\le D\le\sqrt X\), \(Z=2X/D\), and \(J(n)=1\) or \(J(n)=1_{P^-(n)>Y}\) with \(Y<X^\alpha\). Put \(c_a=1-l(a)\). Define the following **normalized** coordinates, with no coprimality imposed on a and t:
\[
\begin{aligned}
 T_a&=\left[J(n)\sum_{at\mid n,\,at\le D}\mu(t)\right],&
 S_a&=\left[J(n)1_{P^+(n)\le Z}\sum_{at\mid n,\,at\le D}\mu(t)\right],\\
 C_a&=\left[J(n)\sum_{at\mid n,\,at\le D}\mu(t)l(n/(at))\right],&
 A_a&=\left[J(n)\sum_{at\mid n,\,at>D}\mu(t)l(n/(at))\right],\\
 U_a&=H^{-1}\#\{q>Z:X<aq\le2X,\ q,\ aq+h\text{ prime}\},&
 V_a&=H^{-1}\#\{q:X<aq\le2X,\ q,\ aq+h\text{ prime}\}.
\end{aligned}
\]
The T,S,C,A vectors depend on the choice of J; U,V do not. Then
\[
 T_a-S_a=U_a,\qquad
 \sum_a |C_a+A_a-c_a V_a|=o(1).                                      \tag{1}
\]
Indeed, with \(P^+(n)=q>Z\) we have \(n=qr,\ r<D\), and \(at\le D\) dividing n is precisely \(at\mid r\). If \(a\mid r\) summing over \(t\mid r/a\) forces \(r=a\). Then J(n)=1. The full log convolution is \(1_{a\mid n}\Lambda(n/a)/L\). Its higher powers over **all** a cost \(O(L\sum_{a\le\sqrt X}\sqrt{X/a})=O(X^{3/4}L)\) before normalization, and genuine q has \(l(q)=c_a+O(1/L)\). The two-linear-form upper sieve for q and \(aq+h\), over \(q\asymp X/a\ge\sqrt X\), gives \(V_a\ll1/a\): the local loss \(\prod_{p\mid a}(p-1)/(p-2)\) is bounded since each p is large and \(\Omega(a)\le3\). This is also [the joint upper bound (B)](../../round82/lead/unlocked-toolkit.zh.md). Mertens gives \(\sum_{a\in{\cal A}}1/a=O_\alpha(1)\). For \(a\le D/2\), \(U_a=V_a\). The total difference is \(O_\alpha(1/L)\), since
\[
 \sum_{a\in{\cal A},\,a>1,\,W<a\le2W} 1/a\ll_\alpha 1/L.              \tag{2}
\]
To see (2), remove one prime factor of a and sum over that prime in a dyadic interval above \(X^\alpha\); sum the reciprocal of the remaining rough factors using Mertens again. Similarly on an interval of multiplicative width K the bound is \(O_\alpha((1+\log K)/L)\).

## 2. Unsieved endpoint: not just the sum of the signed vector

Use \(J=1,\ D=\sqrt X/L^{C_0}\), for sufficiently large fixed \(C_0\) in classical Bombieri–Vinogradov, abbreviated BV. Put
\[
 M(y)=\sum_{t\le y,\ 2\nmid t}\mu(t)/\phi(t),\quad
 N(y)=-\sum_{t\le y,\ 2\nmid t}\mu(t)\log t/\phi(t).
\]
Then
\[
 \boxed{\quad
 \sum_{a\in{\cal A}}\left|S_a+U_a-\frac{L\,M(D/a)}{\mathfrak S\phi(a)}\right|
 +\sum_{a\in{\cal A}}\left|A_a+c_a S_a+\frac1{\phi(a)}\right|=o(1).
 \quad}                                                             \tag{3}
\]
Proof. For each \(d\le D\) there are at most \(2^3\) rough labels dividing d, counting a repeated prime only through its exponent. Thus absolute BV summed over d pays the total of all row errors even when multiplied by arbitrary unit phases chosen after the rows have been evaluated. Use partial summation at common endpoints for the log version, as in [R86 §2 (B)](../../round86/literature/smooth-bridge.md). There are no even d. In replacing \(\phi(at)\) by \(\phi(a)\phi(t)\), the total normalized cost is at most
\(O(L^2\sum_a\phi(a)^{-1}\sum_{p\mid a}(p-1)^{-1})=o(1)\), since \(\sum_{p\mid t,\,t\le D}1/\phi(t)\ll L/(p-1)\) for each fixed p. By [LD1 §2](../../round86/long-divisors/ledger.md), for every fixed B,
\[
 |M(y)|+|N(y)-\mathfrak S|\ll_B(1+\log y)^{-B},\qquad
 \int_1^\infty M(t)\,dt/t=\mathfrak S.
\]
The integral identity follows by summation by parts. Thus (2), summing dyadic blocks backwards from D and handling \(a=1\) separately, gives
\(\sum_a(|M(D/a)|+|N(D/a)-\mathfrak S|)/\phi(a)=O(1/L)\).
The principal prime-count coefficient divided by H is \(L/\mathfrak S+O(1)\) by PNT. Replacing \(l(n)\) by 1 **after** summing over t costs \(O(\sum_a|M(D/a)|/\phi(a))=o(1)\). Therefore T equals the first model of (3), and C equals \(c_a T_a+1/\phi(a)\), both to total absolute error \(o(1)\). Now apply (1) and (2).

Let \(K\to\infty,\ \log K=o(L)\). For \(a\le D/K\), (3) gives
\[
 \sum (S_a)_+=o(1),\qquad
 \sum (A_a+1/\phi(a))_-=o(1),                                         \tag{4}
\]
where \(x_\pm=\max(0,\pm x)\). The opposite variations may have order one. On \(D/K<a\le D\) one has \(\sum U_a=o(1)\), hence the entire S-vector there agrees with the explicit first model in (3) in total variation. For prime labels alone and any fixed \(1\le b<c\),
\[
 \lim_{X\to\infty}\sum_{p\in{\cal A},\ b\le D/p<c}(S_p)_\pm
       =\frac2{\mathfrak S}\int_b^c (M(t))_\pm\,dt/t.                  \tag{5}
\]
This follows by PNT on the finitely many constancy intervals of M. Dyadic domination extends to \(c=K\to\infty\). In particular the signed slice \([11,13)\) is **negative**, \(-\log(13/11)/(30\mathfrak S)\), since M there is \(1-1/2-1/4-1/6-1/10=-1/60\). The positive slice \([1,3)\) is \(2\log(3)/\mathfrak S\). The full prime edge sums to +2, not the sum of the absolute values. This is a genuine smooth-n test uniform over adaptive **labels**, not over tests that vary with n within a label.

## 3. Positive roughness on n: a vector short-side theorem

This section deliberately changes D. Use [LD2 (5), (6), (8)](../../round86/long-divisors/rough.md). Take an integer \(r\ge1,\ u>1/\alpha,\ s=u/2-4r-7\), with \(s/u\ge .2,\ b_r<1\), and
\[
 Y=X^{1/u},\quad D=Y^s,\quad J(n)=1_{P^-(n)>Y},\quad
 b_r=\frac{2(7/10)^{2r}}{(2r)!}\left(1-\frac{.49}{(2r+1)(2r+2)}\right)^{-1}.
\]
First take u,r fixed, X tending to infinity. Alternatively let \(u\to\infty\) with \(u\le\log\log X,\ r=\lceil\log u\rceil\) (all size requirements then hold eventually). Write \(v_a=\log_Y a,\ z_a=s-v_a,\ \gamma\) for Euler's constant and \(\rho\) for the Dickman function. Define
\[
 t_a=\frac{u e^{-\gamma}}{\phi(a)}\rho(z_a),\quad
 g_a=\frac{e^{-\gamma}}{\phi(a)}\int_0^{z_a}\rho(v)\,dv,\quad
 k_a=(1-s/u)t_a+g_a.
\]
For **each** of the next two sums the limsup is at most \(8us\,b_r/(1-b_r)\) for fixed u,r; for growing u each is \(o(1)\):
\[
  \sum_a |S_a+U_a-t_a|,\qquad \sum_a |A_a-c_a U_a+k_a| .                \tag{6}
\]
For growing u, on \(a\le D Y^{-g}\), \(g=\lceil\log u\rceil\), also
\[
  \sum_a\big(|S_a+U_a|+|A_a-c_a U_a+1/\phi(a)|\big)=o(1).              \tag{7}
\]

Proof. In T and C we must first impose \(P^-(at)>Y\), so \(P^-(t)>Y\). Apply the upper and lower block polynomials of LD2 (5) to the remaining n condition for each label and each t separately. We can choose the sign of the approximation after seeing the label error because the total **absolute** sum of prime distribution errors is available; equivalently sum the deterministic upper bound on each absolute error. On each expanded modulus \(at e\), where e is a squarefree product of primes at most Y, the decomposition \(d=at,e\) is unique. There are at most eight choices of a for that d. Since \(e\le Y^{4r+4},\ de\le X^{1/2}/Y\), the absolute BV and common-endpoint partial summation of LD2 apply with factor eight. The loss of the upper minus lower independent models, with the extra factor \(l(n/(at))\in[0,1+O(1/L)]\) if needed, is at most \(8us\,b_r/(1-b_r)+o(1)\) for fixed u,r, or \(o(1)\) for growing u, directly by LD2 (6) and the majorant there for the sum over d (we use \(|\mu(t)|\), so replace its squarefree d-product by \(\prod_{Y<p\le D}(1-1/p)^{-1}(1+O(\sum_{p>Y}p^{-2}))\) to allow repeated primes). No sign restriction on a selection of labels is needed.

Replacing \(\phi(at)\) by \(\phi(a)\phi(t)\) costs \(o(1)\) as before. Use
\(V(Y)=\prod_{2<p\le Y}(1-1/(p-1))=(1+O(1/\log Y))\mathfrak S e^{-\gamma}/\log Y\).
Thus the T and C central models are respectively \(u e^{-\gamma}/\phi(a)\) times
\[
 F_Y(z_a),\qquad
 (1-s/u)F_Y(z_a)+u^{-1}\!\int_0^{z_a}F_Y(t)\,dt,\quad
 F_Y(v)=\sum_{P^-(t)>Y,\ t\le Y^v}\mu(t)/\phi(t).
\]
The second formula is partial summation, using \(c_a-z_a/u=1-s/u\). Replacing \(l(n)\) by 1 here costs \(O(us/L)\) in total. By LD2 (8), \(F_Y(v)=\rho(v)+O((1+s)^2/\log Y)\) uniformly, so model errors in the displayed formulas are \(o(1)\) also after summing over labels. Apply (1) to prove (6). Finally \(\rho(t)\le1/\lfloor t\rfloor!\), \(\int_0^\infty\rho=e^\gamma\), \(\sum_a1/\phi(a)=O_\alpha(1)\); hence the total T-model and the deficiency of \(g_a\) from \(1/\phi(a)\) on the interior in (7) are \(O_\alpha((u+2)/\lfloor g\rfloor!)=o(1)\).

## 4. The actual signed R on rough, smooth *composites*

Use the precise w, \(m=-.212635489862452\ldots\), R of [R86 §1](../../round86/literature/smooth-bridge.md). For growing u take the interior \(a\le D Y^{-g}\) of (7), and apply the signed weights \(b(1)=-1,\ b(p)=w(l(p))\) on prime labels, zero otherwise. Then
\[
 \boxed{R=-m-\sum b(a)S_a+o(1)
           =\sum\frac{b(a)}{c_a}A_a+o(1).}                            \tag{8}
\]
Indeed the omitted smaller prime factors in \((D Y^{-g},\sqrt{2X}]\) carry total \(O((r+g+1)/u+1/L)=o(1)\) by the two-form sieve and Mertens. On the included labels \(U=V\), so \(\sum bU=[f']+o(1)=R+m+o(1)\). The principal \(\sum b(a)/(c_a\phi(a))\) tends to m by ordinary Mertens. Formula (8) uses no estimate after masking the long d; it follows from (7) **before** any further deletion. Both ledgers have genuine \(P^-(n)>X^{1/u}\), hence every nonzero term on the A side has \(n/(at)>Y\); every n on the S side has also \(P^+(n)\le 2X^{1/2+(4r+7)/u}\). On this latter side n cannot be prime. This uses the adaptive growth of u only to make the missing balanced strip negligible. Equivalently one can first fix u and then send it to infinity in these bounds. A **fixed** u with no charge for that strip would be incorrect.

For a fixed example retaining every strip, take \(u=200,\ r=6,\ s=69,\ g=12\), or \(Y=X^{.005}, D=X^{.345}, D Y^{-g}=X^{.285}\). For this paragraph define \(W=[F_{(.285,\infty)}w]\) as the actual weighted semiprime count in the same normalization (weight on the smaller factor). Formula (1) now gives exactly \(\sum bU=[f']-W\) for large X. With sums over these interior labels, we have the explicit tests
\[
  \limsup |R-(-m+W-\sum b S_a)|<.000011,\qquad
  \limsup |R-(-m+W+\sum (b/c) A_a+m_{.285})|<.000022,                 \tag{9}
\]
where \(m_{.285}=-1+\int_0^{.285}w(t)dt/[t(1-t)]\). To check constants, in (6) restricted to these labels only, the multiplicity is at most 3 (the label 1 plus at most two distinct primes above \(X^{.161}\) in \(d\le X^{.345}\)). Bounding even by 8 gives \(8us b_r/(1-b_r)<.0000066\). On the interior \(\sum_{\rm used}1/\phi(a)\le 1+\log(.285/.161)+o(1)<1.6\), and the extra cost for each coordinate family is at most \(1.6(200+2)/12!<.00000068\); \(c_a\ge1/2\). These are upper error allowances, not achieved signs. Under the sufficient R86b benchmark \(\liminf R\le .71512\), one would need e.g. \(\limsup\sum b S_a\ge-m-.71512=-.50248451013754\ldots\) in (8); the corresponding test in (9) must subtract W and allow the extra error. This is not a proof of either inequality. In particular \(\sum b S_a\) can have both signs because \(b(1)<0\) and b is positive on the retained prime labels.

## 5. Source and reproducibility boundaries

* Classical prior: Möbius inversion, two-linear-form upper sieve and absolute BV; precise versions are linked in R86 §§2–3. The uniform short-side sifting here uses the detailed block inequalities and Dickman proof in LD2. Compare also [Grimmelt v2, Lemma 2.4, p.17](https://arxiv.org/pdf/1809.10008v2#page=17), dimension-one fundamental lemma: \(g(p)=1/(p-1)\) on odd primes and sifting level \(Y^{4r+4}\) would give relative error \(O(e^{-4r-4})\) instead of the explicit block bound. That qualitative alternative is not the source of the numerical allowances above.
* [Lichtman v1, Theorem 1.1, p.1](https://arxiv.org/pdf/2211.09641v1#page=1) does admit shift \(a=h\), \(p=n+h\), and e.g. threshold \(P^+(n)\le X^{.2844}\). It is a lower bound \(X/(\log X)^C\) on unweighted smooth shifted primes with a C not set to 2. Neither the extra rough condition nor the signed truncated Möbius test follows; no such comparison was used.
* The vector TV estimates (3), (6), their shared U-measure, signed endpoint slice and signed application (8)–(9) are project derivations, not ascribed to those papers. There is no priority claim. A natural next test is to price the retained negative interior variation by a **different** input on rough, smooth composites. Ordinary BV on the whole T must not be reused after restricting to S.
* Run **py -3 -B smooth_tv.py**. This is a finite verification of (1)'s first equality with J=1 for 289 actual labels in \(X=2^{21},D=1267,Z=\frac{2X}{1267}\), not a check of a limiting rate. For \(h=+2,-2\) respectively, the five prime labels with \(11\le D/p<13\) give raw (T,S,U) totals \((-138,-989,851)\), \((-163,-1010,847)\). The interior \(15a\le D\) consists of 20 labels, with zero positive S mass in this finite test. The argument proving (4) does not assume that finite sign pattern persists pointwise.
