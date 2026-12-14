# R97z.2 · The original smooth square beyond the one-third collar

**Scope.** A moving logarithmic collar in the same signed sum, with no
further credit against its price. This uses the [moving wall](moving-wall.md),
including the **unweighted** interval estimate there. Part of the range
optionally uses a preprint. There is no transfer to a fixed positive
increase in the exponent of X.

## 1. Statement

Use [R97y](deconvolve.md) throughout: \(h=\pm2\) separately,
\(L=\log X,\ \ell=\log L,\ H=\mathfrak S X/L^2,\ P=1_{\mathbb P}\).
In particular
\(C^*(q)=\mu(q)(\sum_{r\mid q}R(r)^2-2)\) with the same smooth f,
**base X also on subarguments**, and \(U_X=[\lambda R^2]\).
Fix \(0<\kappa<1,\ 0<\alpha<1\) and set
\[
       Y=\exp(L^\kappa),\qquad D=\sqrt X\exp(L^\alpha).
\]
There are two options for the auxiliary exponent \(h_0\):

* **Without Hughes**, take \(h_0=\kappa\).
* If \(\kappa<1/2\), using also [Hughes v1 Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10),
  second estimate, one can take \(h_0=1/2\).

For \(2\alpha<1+h_0\), define the remaining term, **including \(m=1\)**,
\[
 M_{X,\alpha,\kappa}=
 \frac1H\sum_{\substack{X<qm\le2X,\ P^-(qm)>Y,\ \mu^2(qm)=1\\
                         q>D,\ q\ {\rm composite}}}
                    P(qm+h) C^*(q).
\]
Then
\[
 \boxed{\begin{split}
 M_{X,\alpha,\kappa}&=U_X+\mathcal K_f(1/2)+o(1),\\
 \liminf_X\left(M_{X,\alpha,\kappa}+(1+z^2)B_X\right)&>2.17586184757,\\
 \limsup_X\left(M_{X,\alpha,\kappa}+1.3606611512B_X\right)&\le4.88602348473
 \end{split}}                                                       \tag{1}
\]
with z as in [R97r](smooth.md) and the last price from
[LD65](../long-divisors/refund-square.md). The true shifted prime is
still required; q prime contributes zero since \(R(q)=R(1)=1\) for
\(q>D\). In particular:

1. For **every original** \(0<\kappa<1/3\), this covers all
   \(\alpha<(1+\kappa)/2\) without Hughes, or all \(\alpha<3/4\)
   with that input. Increasing the old cutoff to this one removes the
   signed interval between them at \(o(H)\) on the **same rough sample**.
2. If one may choose \(\kappa=\alpha\), then **every fixed**
   \(0<\alpha<1\) works without Hughes. This changes the preliminary
   roughness threshold when \(\alpha\ge1/3\); it is not the first
   assertion on a longer interval of the old sample.

The sufficient upper test on the liminf has not been established.
In particular even (1) does not price the genuinely long part with
\(m<2\sqrt X\exp(-L^\alpha)\) below the target.

Here is the discrepancy statement we prove on the way. For every
fixed \(\varepsilon>0\), interval I inside
\([\sqrt X\exp(-L^\alpha),\sqrt X\exp(L^\alpha)]\), write
\[
 \begin{split}
 \mathcal T_I(A)&=\frac1H
       \sum_{\substack{X<qm\le2X,\ q\in I\\P^-(qm)>Y,\ \mu^2(qm)=1}}
                  C^*(q)A(qm+h),\\
 P_Y(t)&=\frac{1_{P^-(t)>Y}}{\log t\prod_{p\le Y}(1-1/p)} .
 \end{split}
\]
Uniformly in I, with \(a=\max(\alpha,h_0)\),
\[
        |\mathcal T_I(P-P_Y)|\ll L^{2a-1-h_0+\varepsilon}.           \tag{2}
\]
For \(\alpha\le\kappa\) the version without Hughes even permits
replacing \(C^*(q)\) in (2) by **arbitrary** individual weights
bounded by \(\max_{d\mid q}|C^*(d)|+1\); see §3. The assertion on
longer windows is for the signed sum, not its absolute value.
We use no finite-field distribution result in (1) or (2).

## 2. A short-anchor estimate for two restricted legs

Fix \(a<\eta<\tau<1\), eventually as close to a as needed. Write
\(T=\exp(L^\eta)\) and \(\Delta=L^{\tau-1}\).
Use F and E of [R97z.1 (1)–(3)](moving-wall.md).
Here p is 1 or a prime in \((Y,T]\). We allow fixed powers of
\(\ell\) many choices **per p** of a list \(\mathcal S_p\) of odd
primes \(\le T\), containing all odd primes \(\le Y\); put
\[
  I_p(b)=1_{\ell'\nmid b\ \forall\ell'\in\mathcal S_p},\qquad
  V_p=\prod_{\ell'\in\mathcal S_p}(1-1/\ell').
\]
Endpoints of the lists may depend on p. All integer variables d,b
in this section are odd. Use a single interval \(\mathcal J_p\)
for d in \([\sqrt X T^{-3},\sqrt X T^3]\), of log length \(w_p\),
again allowed to depend on p and the list. The product test is
\(X<pdb\le2X\). We may further restrict d arbitrarily **in the
left sides** below. Let \(0\le u_p\le1\) depend only on p and the
choice of list. In sums over p we include all the indicated choices.
Then
\[
\begin{split}
 &\frac1H\sum_p u_p\sum_{d\in\mathcal J_p} I_p(d)
    \left|\sum_{b} I_p(b)(P-P_Y)(pdb+h)\right|
   \ll L\Delta^2\sum_p\frac{u_p}{p}(1+w_p)V_p^2+O_A(L^{-A}),\\
 &\frac1H\sum_p u_p\sum_{d\in\mathcal J_p} I_p(d)
              \sum_b I_p(b)(P+P_Y)(pdb+h)
   \ll L\sum_p\frac{u_p}{p}(1+w_p)V_p^2+O_A(L^{-A}).               \tag{3}
\end{split}
\]
The constants are independent of the choices, for any fixed
prescribed A. Multiplying either left side just inside the d sum
by \(W(pd)\ge0\) satisfying
\(\sum_{j\le2X} W(j)^k/j\ll_k L\) for each fixed integer \(k\ge1\)
costs an arbitrarily small fixed power \(L^\varepsilon\) in these
applications (where we seek only a fixed power saving). This follows
from Hölder in the indicated nonnegative measure: \(P+P_Y\ll1\),
the number of choices with \(pd=j\) is \(O(L\ell^{O(1)})\), and the
kth moment is \(\ll_k L^{4+o(1)}\). Thus an unweighted \(O(L^b)\)
bound becomes \(O_k(L^{b(1-1/k)+(4+o(1))/k})\).

**Proof.** On the b variable expand the forbidden primes by inclusion
and exclusion through \(J=2\lceil\ell^2\rceil\) entries. The moduli
\(pde,\ e\mid b\) so obtained are \(\le\sqrt X\exp(L^\tau)\).
All such truncations in this proof are accurate to any log power
after summation: a row with more entries than the truncation has at
least J different primes \(\le T\) in n or in \(n+h\), with
\(n=pdb\). Their population is \(O(X(C\ell)^J/J!)\), also allowing
a bounded change of the dyad endpoints. All multiplicities and
truncated sums are bounded by fixed divisor powers at n and \(n+h\)
times fixed log powers; use Cauchy and ordinary divisor moments.
The same factorial argument restores independent Euler probabilities,
whose sum of individual probabilities is \(O(\ell)\).

For F in place of P, the result of the b sum in the first line,
**before subtracting the comparison**, is
\[
 \frac{\sum_{X<t\le2X} F(t)}{\phi(pd)}
       \prod_{\ell'\in\mathcal S_p}
                \left(1-\frac{\phi(pd)}{\phi(pd\ell')}\right).
                                                                    \tag{4}
\]
The error is arbitrary-log small in the indicated total variation by
R97z.1 (1); each modulus has at most a fixed divisor power times
\(\ell^{O(1)}\) representations. The bounded endpoint shift h is
negligible after counting divisors. The displayed product is
\(\ll V_p\), including when p itself is in the list. Also
\[
              \sum_{d\in\mathcal J_p}\frac{I_p(d)}{\phi(d)}
                   \ll(1+w_p)V_p .                                \tag{5}
\]
Indeed \(d/\phi(d)=1+O(L/Y)\) here, and expansion on integers d
to the same J gives the harmonic main term \(w_p V_p\) if parity
is dropped (still excluding 2 by restricting to odd d when estimating
\(d/\phi(d)\)). The counting errors per divisor in the reciprocal sum
are \(O(X^{-.47})\) and the number of terms is \(X^{o(1)}\).
Use the even upper Bonferroni inequality for very short intervals.

For \(P_Y\) the analogous formula has exactly the same product and
\(\int_{X+h}^{2X+h}dt/\log t\) in the numerator. To see this, on the
original b progression use ordinary integer counting for b and expand
both its sieve and the sieve of \(pdb+h\) at Y. These truncated CRT
counts plus partial summation cost \(X^{.5+o(1)}\) in total before
normalization, since there are at most \(X^{.5+o(1)}\) progressions
and each expansion has \(X^{o(1)}\) terms. At 2 the shifted sieve
forces odd b and its normalization cancels that half. For odd
\(\ell'\le Y\), \(pd\) is a unit, two distinct roots are forbidden,
and division by \(1-1/\ell'\) leaves \(1-1/(\ell'-1)\).
For \(\ell'>Y\) only b is sieved and the factor is \(1-1/\ell'\),
which differs from (4) by a total relative \(O(1/Y)\) (equal at
divisors of pd). Replacing \(pd\) by \(\phi(pd)\) in the denominator
costs a relative \(O(L/Y)\). These relative errors are negligible.
PNT and R97z.1 (2) now give the required discrepancy size from (4);
P itself is bounded above by F.

It remains essential to bound the actual E in the first line of (3).
By positivity, **discard any additional d restriction and d signs**
at this point, not before estimating F. Expand \(I_p(d),I_p(b)\)
on both legs, with divisors \(f\mid d,\ e\mid b\). Set \(d=fq'\).
Then \(r=pef=X^{o(1)}\), the interval for \(q'\) is
\(\mathcal J_p/f\subset[X^{.48},X^{.5+\xi}]\) for large X, and
\(q'\) is now an **unweighted** odd variable. R97z.1 (3) applies:
for fixed r there are at most \(\tau_2(r)^{O(1)}\ell^{O(1)}\)
choices including intervals. No coprimality of \(q'\) to r is
imposed. The main term restores (4) with E in its numerator. In this
restoration one can first fix d, restore the f sieve by its exact
integer divisors and then the e product as above. Rows with the f
truncation failing have negligible reciprocal mass by the harmonic
multiple bound \(\sum_{d\le2X,\ f\mid d}1/d\ll L/f\), the factorial
bound and Cauchy with reciprocal divisor moments. Apply (5) to finish
the proof of (3). In particular we have not estimated E for individual d
by a dispersion theorem with arbitrary d coefficients.

## 3. Paying only for the two changes of membership

In the option without Hughes, put \(\theta=\kappa\) and regard every
integer as sparse. Otherwise fix
\(\kappa<\theta<1/2\) arbitrarily close to \(1/2\).
The precise occupancy convention in §4 covers all but bounded prime
harmonic measure of \((Y,\exp(L^\theta)]\) by \(O(\ell)\) disjoint
octaves. For this section it suffices that sparse n have at most a
fixed number of occupied octaves there, with sparsity determined by
the set occupied in **n itself**. Sparse here is not a density estimate
for its unsigned price.

If \(P^-(n)>T\), use (3) with \(p=1,\ d=q,\ b=m\), excluding all
odd primes up to T. This costs
\[
           \ll L^{2\tau-1-\eta+\varepsilon'}
\]
for arbitrarily small \(\varepsilon'>0\), by Mertens and
[R97y (5)](deconvolve.md) for the weight. All uses of (3) after
restricting to squarefree n are valid: a repeat above Y has support
\(O(X/Y)\) and Cauchy with divisor moments absorbs all log losses
and multiplicities. In particular for the special claim following
(2) when \(\alpha\le\kappa\), one may simply take this same argument
with the sieve **only up to Y**, using \(w_1\le 2L^\alpha\) and
\(\tau\) arbitrarily close to \(\kappa\). This gives
\(L^{2\tau-1+\alpha-2\kappa+\varepsilon'}\), sufficient for the
stated individual-weight version, and needs no occupancy test.

On the other sparse rows fix \(p=P^-(n)\in(Y,T]\). For a prescribed
admissible occupied set, require the octaves outside it to be empty
and enforce the nonempty conditions by inclusion and exclusion, already
taking account of p. Thus there are \(\ell^{O(1)}\) terms per p.
After removing p both legs exclude all odd primes through p and the same
forbidden octaves. These are exactly lists in (3), with
\[
       V_p\ll(\log p+L^\theta)^{-1}.
\]
Indeed each allowed octave costs \(O(1)\) in prime harmonic measure,
and one can use the stronger of the p and octave restrictions.
For the option without Hughes there are no octaves in this argument.

Write \(n=pdb\) and take any ordered splitting of \(n/p\) into d and b.
The two assignments of p contribute on the original row exactly
\[
                 C^*(d)1_I(d)+C^*(pd)1_I(pd).
\]
On \(d\in I\cap(I/p)\) this is
\[
 C^*(d)+C^*(pd)=-\mu(d)\sum_{r\mid d}R(pr)^2,\qquad
             |C^*(d)+C^*(pd)|\le v_p^2 W(pd),                    \tag{6}
\]
where \(v_p=\log_Xp\). Take W to dominate also \(1+\max_{e\mid pd}
|C^*(e)|\). To check its moments, insert
\(M_t(p)\le4\pi^2t^2v_p^2\) in the Fourier bound in R97y §2.
The additional factor in W is at most a constant times
\(\int|\widehat f(t)|\,t^2\prod_{\ell'\mid pd}(1+M_t(\ell'))dt\).
The same Euler bound there and Schwartz decay still give
\(\sum_{j\le2X}W(j)^k/j\ll_{k,f}L\) for every fixed k. In particular
the factor \(v_p^2\) is real gain on the common range, not gained
on either changing boundary. Apply the **second** line of (3) with
\(u_p=v_p^2,\ w_p\le 2L^\eta\). The normalized common cost is at most
\[
 L^{1+\eta+o(1)+\varepsilon'}
        \sum_{Y<p\le T}\frac{v_p^2}{p\log^2 p}
        \ll L^{\eta-1+o(1)+\varepsilon'} .
\]
If (6) is used beyond the squarefree rows during a positive majorization
one may take W as just defined, dropping repetitions at the end.
Its moments also apply on all pd. In the first line of (3) with the
original coefficients, the repeated entire n may be omitted after
summing since the coefficients there have fixed divisor bounds.

On the two intervals of the symmetric difference of I and \(I/p\)
each log length is at most \(\log p\), even if the intervals are
disjoint. Only the **first** line of (3) is used, now with \(u_p=1\)
and the original signed coefficient outside the b sum. The cost is
\[
 \ll L^{2\tau-1+o(1)+\varepsilon'}
       \sum_{p\le T}\frac{1+\log p}{p(\log p+L^\theta)^2}
 \ll L^{2\tau-1-\theta+o(1)+\varepsilon'} .                      \tag{7}
\]
For the last inequality split at \(\log p=L^\theta\), using
\(\sum_{p\le Z}\log p/p\ll\log Z\) and dyadic blocks of log p above.
All intervals are within the allowed d range. The preceding estimates
prove (2) on sparse n: take \(\eta,\tau\) close enough to a,
\(\theta\) close to \(h_0\) when necessary, then
\(\varepsilon'\) small. Here concentrated costs concern *discrepancy*.
Bounding the two large sparse boundary sums separately by ordinary
two-root counting does not give (7).

## 4. Optional upgrade on the original coarse sample

Only the Hughes option needs this section. It uses the rich-leg device
of [R97r-AC §2](../repository/adjacent-collar.md), modified so the
residual status is invariant when p is moved. Fix
\(0<\kappa'<\min(\kappa,(1-2\theta)/3)\).
In Hughes v1 [§2](https://arxiv.org/html/2612.15815v1#S2) and
[Theorem 36](https://arxiv.org/html/2612.15815v1#S10) take the band
factor 2 and the four starts \(2^{-j}L^{\kappa'},\ j=0,1,2,3\).
These exceed the required constant times \(\log L\) eventually. In
each family of log intervals \((w,2w]\), w increasing by a factor 16,
retain just the complete intervals inside \([L^\kappa,L^\theta]\).
Their union across families is disjoint and misses at most two edge
octaves. With accuracy 600, use the resulting common fixed \(K_0\)
and choose the Cramér cutoff Y itself; it is eventually above the
required log power and below \(\exp(L^{1-\kappa'})\).
The shift parameter is \(-h\). We use Theorem 12's **second**
estimate, summed absolutely in the outer cofactor and uniform in the
complex marks on the chosen band primes. No one-log-weight additive
level or consequence for fixed small orders is used.

Call n sparse if in each family it occupies **fewer than \(2K_0\)**
retained octaves. This meets §3. Otherwise select the first qualifying
family of n. For each split \(n=qm\), at least one leg occupies
\(K_0\) retained octaves there. Use q if possible, m otherwise; select
the first \(K_0\) occupied octaves of that leg, denoted by the index
set J. The whole classification before choosing a leg is on n, not
on one particular divisor of n.

For clarity, the exact multiplier, on squarefree q, is
\[
 C^*(q)=\iint \widehat f(t)\overline{\widehat f(u)}
      \prod_{\ell'\mid q}\left[-1-
       (1-e(tv_{\ell'}))(1-e(-uv_{\ell'}))\right]\,dt\,du
        -2\mu(q),\qquad e(x)=\exp(2\pi i x).                       \tag{8}
\]
Here f is smoothly extended with compact support to the real line.
The product follows by Fourier inversion of the two copies in
\(\sum_{r\mid q}R(r)^2\), then summing over r. Do not put absolute
values inside (8) before applying the band theorem.

We give details of the weight and cutoff costs. On squarefree n discard
\(\omega(n)>100\ell\): absolute coefficients per n cost
\(\ll_f6^{\omega(n)}\), and the ordinary moment of \(12^{\omega(n)}\)
costs \(O(XL^{11})\), enough with \(2^{-100\ell}\).
Extract from the chosen leg a product a of one prime per selected
octave and write that leg \(a b'\), the other \(c'\), with outer
cofactor \(g=b'c'\). For coprime squarefree assignments the classification
is recovered externally by adding one to the J coordinates of the
chosen leg. Use weights
\(\prod_{i\in J}(1+\omega_i(b'))^{-1}\) to compensate for the
choices, where \(\omega_i\) counts primes in octave i.
Impose \(P^-(g)>Y,\ \mu^2(g)=1,\ \omega(g)+K_0\le100\ell\).
Allowing \((a,g)>1\) temporarily costs any log saving, since a square
above Y is present, and the total multiplicities and the local factors
are bounded by fixed divisor powers. The same estimate covers prime
powers in the von Mangoldt replacement (using \(O(\sqrt X\log X)\)
shifted prime powers instead). Move to \(X<ag+h\le2X\) at bounded
endpoint cost up to divisor and log powers.

When extracting a from q, divide the local factors of (8) on a by 5;
their moduli are at most one, and restore \(5^{K_0}\) afterwards.
Handle the separate \(\mu(q)\) multiplicatively too. When extracting
from m, all factors in (8) stay on q. For the interval in \(\log q\)
use half-integer q endpoints before taking logs and smooth the two
edges in log coordinates to width \(X^{-2}\); this is exact on
integer q and has Fourier \(L^1\) norm \(O(L)\), by integrating
\(O(\min(L,|\xi|^{-1},X^2|\xi|^{-2}))\). The multiplier
\(L/\log(n+h)\) cut off smoothly on a fixed enlargement in
\(\log(n/X)\) has Fourier \(L^1\) norm \(O(1)\).
Their a phase is a single \(a^{i\xi'}\), allowed in the same
multiplicative marking. At fixed frequencies the outside coefficient
summed over all \(g=b'c'\) splittings **at each g** costs
\(\ll_f6^{100\ell}\), independent in exponent of \(K_0\).
The number of J choices is \(O_{K_0}((1+\ell)^{K_0})\) after fixing
the saving. The stated theorem, followed by the Fourier integrations,
thus bounds the rich part of (2) by \(O(L^{-10})\). This completes
the proof of (2).

## 5. From the collar to the full short side

The chosen \(\eta>\max(\alpha,h_0)\) may be as close to a as needed.
Use the dividing point \(D_-=\sqrt X\exp(-L^\eta)\).
Up to \(D_-\) use ordinary BV after expanding roughness on the
cofactor through \(J=2\lceil\ell^2\rceil\), as in R97y §2:
\(D_-Y^J<\sqrt X L^{-B}\) for every fixed B, the modulus factorization
is unique, and fixed divisor weights are absorbed by increasing the
saving. Here the shifted prime endpoints are common.

On \((D_-,D]\) apply (2) with \(\eta\) in place of \(\alpha\);
\(2\eta<1+h_0\) may be assumed. For \(P_Y\) use the CRT calculation
of §2 with only primes up to Y (no occupancy or least-prime
restriction now). It gives the same main term as in BV. Therefore
the whole short side up to D in H units is
\[
        \frac{\pi(2X+h)-\pi(X+h)}H\, V(Y)
                      \sum_{\substack{q\le D\\P^-(q)>Y}}
                                \frac{C^*(q)}{\phi(q)}+o(1).
\]
This tends to \(-\mathcal K_f(1/2)\) by R97y §§3–4, which concern
ordinary integers only: in its (7) choose the exponent for cutting
the small-prime inverse at **any** fixed number between \(\kappa\)
and 1. The tilt then still kills the tail faster than any log power,
and all arguments of its (8) still have log base X tending to \(1/2\).

Finally, for \(\kappa\ge1/2\) one must strengthen the **preliminary**
smallest-prime deletion in R97y; its crude PNT cost alone would not
work. At fixed \(j=\omega(n)\le J_0\), ignore repetitions at
\(o(1)\) square price by [R97m §2](moment.md) and [R97r](smooth.md)
(or discard \(n/\operatorname{rad}(n)>X^{1/10}\) as there).
Pairing at the least p gives \(|R(n)|\ll_{J_0,f}v_p\).
For each M remaining after deleting the largest simple prime q,
the two-root bound of R97m §2 is \(\ll_{J_0}X/(M L^2)\);
q is at least \(X^{1/(2J_0)}\), hence not the p in question.
Thus in H units the cost for \(p\le Y\) is
\[
       \ll_{J_0,f}(1+\ell)^{J_0}\sum_{p\le Y}\frac{v_p^2}{p}
          \ll_{J_0,f}(1+\ell)^{J_0}L^{2\kappa-2}=o(1)
\]
by log-weighted Mertens; extra powers of any prime cost only the
geometric reciprocal sum. Let \(J_0\to\infty\) **after** the limsup
using the absolute square tail of R97r. Prime squares above Y have
negligible support even with divisor weights. Now the exact identity
\(\sum_{q\mid n}C^*(q)=\mu(n)R(n)^2\) on squarefree \(n>1\) yields
(1). This argument gives no permission to delete the \(m=1\)
part, to transfer the remainder by treating \(C^*\) as constant on
the other leg, or to compare the true liminf with the upper envelope
as if the envelope were attained.
