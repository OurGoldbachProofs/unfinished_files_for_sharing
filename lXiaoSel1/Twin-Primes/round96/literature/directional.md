# R96-L5 · Switch the positive divisor before paying the short sieve

## 1. Scope

Keep [L4](right-min.md)'s formulas (1) and §4, on either fixed sign \(h=+2,-2\) separately. In particular \(H=2\prod_{\ell>2,\ \ell\ {\rm prime}}(1-1/(\ell-1)^2)X/\log^2X\); all sums use \(X<n\le2X,\ n+h\) **prime** and are divided by H. For a prime mark p put \(x=\log_Xp,\ W=X/p,\ \sigma_p=1/((p-1)(1-x))\) and
\[
 [f]_p=H^{-1}\sum_{X<pm\le2X}1_{\mathbb P}(pm+h) f(m),
 \quad F(m)=\sum_{d\mid m}\mu(d)(1-2\log_m d)_+^2,\quad F_\pm=(\pm F)_+ .
\]
Replace the \(C_i\) in L4 (1) by \(10^{-6}\) times [directional.py](directional.py)'s costs in cell \(i=\lfloor1000x\rfloor\), on the **same** domain \(l\le x<b\), l fixed positive, b=.074 in M or I and b=.084 in II. In symbols
\[
 \sum_{l\le x<b}\left([1_{P^-(m)>p}F_+(m)]_p-C_i\sigma_p\right)_+=o(1).
 \tag{1}
\]
The resulting stand-alone upper prices on true squarefree two- and three-prime \(n\), with least prime in \((1,X^e]\) and weight \(F(n)\), are below:

|input|e=.163|e=.169|e=.182|
|:--|--:|--:|--:|
|M, Maynard I|2.56420464|2.65819143|2.86158606|
|I, Li v2 (7)|2.56163352|2.65562031|2.85901493|
|II, Li v2 (8)|2.54780738|2.64179417|2.84518880|

These are **replacement** certificates, not savings to add to any costs already including the same rows. In the [L4b](split-price.md) comparison the integral L must also be updated; in [B32](../../community/batch32/descent.md) substitute just the row prices before minimizing. There is no lower estimate on the primes-alone term here. All upstream qualifications, particularly for the separate preprint inputs I and II, are those of L4.

## 2. Use a true product only in the direction which needs it

Fix \(i\ge1,\ X_i=(i+1)/1000\). For V in [LD38](../long-divisors/conditional.md)'s table with \(i/1000\ge1/(V+1)\), let \(a=1/V,\ U=V/2,\ Y=W^a\). This implies \(p>Y\) off the left endpoint (one p, of negligible total weight at a fixed exponent; alternatively approach the interval from inside). As in L4, bound the desired positive part by that on \(P^-(m)>Y\) **before** writing \(F_+=F+F_-\). The negative price for this choice of V is exactly the LD38 upper allowance \(N(V)\). The rest of this section prices only the signed term **from above**.

Expand F on this support, initially taking \(d\le W^{1/2}\), and write \(m=dk,\ u=\log_Yd,\ t=U-u\). In the continuous limit the weight is \(4a^2t^2\); all cutoff, collision and weight replacements use L4 §2, including its fixed-box integer upper bound. Its proof works unchanged for \(a\le1/14\): \(.249-a>0\), length \(\gg\sqrt W\), and no explicit ceiling on that integer price is needed for discarding exceptional strips. We price each d-box in units \(\sigma_p/(a\phi(d))\) after summation over d in this box. The common model value is \(E=e^{-\gamma}\). All inequalities are averaged against arbitrary \(0\le b_p\le1\), uniformly, and hence give the claimed summable excess. This is not a pointwise law at prescribed d or p.

**New direction switch.** When \(d>1\) is squarefree with \(\mu(d)=+1\), d has at least two prime factors. Supply its smallest q, of exponent \(\le(1-x)/4\), as the true Siegel–Walfisz axis in the same product-box bound used for the negative part in [L4 §3](right-min.md), i.e. [R76c](../../round76/correlation/cap.md) and [LD12 §3](../../round89/long-divisors/riesz.md). The p coefficient is on the remaining product, of bounded multiplicity at fixed cuts. The p, d, k factors all have fixed positive exponent minima here. Use **all** prime factors of rough k, sorting within each list on finitely many compact boxes, not a further sieve on k. Overlaps, including \(p\mid dk\), are negligible by the power bound or by approaching coincident exponent faces with arbitrarily thin boxes. Thus on this sign we may also charge the upper price
\[
 K\,\omega(U+t),\qquad K=3.24331,\qquad K\,\omega(U+t)<1.824.
 \tag{2}
\]
Here \(\omega\) denotes Buchstab's function, not the number of prime factors. To check the normalization, for each p and ordered d-list the harmonic PNT measure is the product of \(dy/y\) over its prime exponents y. For the k-list the exponent sum in base Y is \(2U-u=U+t\); its ordinary count weight is \(\omega(U+t)/(a\log W)\) by the prime-product convolution (sum over list lengths \(j\ge1\) of \(1_{[1,\infty)}(s)/s\) convolved j times and divided by \(j!\)). Equivalently, in the original \(\log_X\) coordinates the terminal prime contributes \(1/(a(1-x)s_j)\) when its \(\log_Y\) coordinate is \(s_j\); the other k-primes contribute \(ds_i/s_i\). The p weight is \(b_p/p\), with \(1/p\sim1/(p-1)\) and \(1/d\sim1/\phi(d)\) uniformly here. This yields (2) in the stated units and explains why it has **no further** \(1/(1-x)\). The cutoff \(U+t\ge7\) gives \(\omega(U+t)\le E+2/7!<.562\) by the bound in [LD33 §2](../../round95/long-divisors/truncate.md); \(E<.5615\).

When \(\mu(d)=-1\), even for a lone very large prime d, no positive estimate of this kind is needed: the signed upper bound needs the **lower** rough bound only. When \(d=1\), (2) is not applied.

## 3. Pair the two directions with their actual densities

Use the same \(\delta\) and slot proof as L4 §2. For the signed term this gives sieve ratio at least, up to arbitrarily small losses,
\[
 v=\min(2t,t+D),\qquad D=(\delta-X_i/2)/(a(1-X_i)).
\]
For nonpositive v only (2) and the trivial lower zero will be used away from d=1. Assign the following effective prices with \(\Gamma=.912\):
\[
 g(v)=\begin{cases}
 \Gamma&v\le1/\Gamma,\\
 \rho(v-1)/v&v>1/\Gamma,
 \end{cases}
 \qquad
 w(v)=\begin{cases}
 \Gamma&v\le1/\Gamma,\\
 \omega(v)&v>1/\Gamma .
 \end{cases}
\]
Here \(\rho\) is Dickman's function. Upward expense for the positive d sign is \(g+w-E\), downward expense for the negative d sign \(g-w+E\). On \(v\le1/\Gamma<2\) these are exactly \(1.824-E\) and E, using (2) and zero. Otherwise use the ordinary linear sieve: its two multipliers satisfy \(E(\mathcal F+f)=2\omega,\ E(\mathcal F-f)=2\rho(v-1)/v\), by the prime-list formulas [Tao, Supplement 5, (6)–(9)](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/) or the delay equations. Remainders still use the well-factorable form of L3/L4. Both effective expenses are nonnegative and nonincreasing, joining continuously at \(1/\Gamma\). One may select the transfer separately on each fixed narrow box.

For \(u>1\), positive and negative d signs have harmonic densities \((\omega(u)+\rho'(u))/2,\ (\omega(u)-\rho'(u))/2\) respectively, by the unsigned and signed products of [LD32 §3](../../round95/long-divisors/coarse.md). Pair the allowances **after** this split; the total density of the upward charge is
\[
 \omega(u)g(v)+\rho'(u)(w(v)-E)
 \le \omega(u)g(v)+\frac{\rho(u-1)}{u}\min(.062,g(v)).
 \tag{3}
\]
Indeed \(w\ge1/2\) (on \([1,2]\) by \(1/v\), and then by delay averaging), and \(E-w\le g\) by nonnegativity of the upward expense. This bounds the positive part of the second term even if the sign density is highly unbalanced.

At the unit atom use \(2g_0(v_0)\) with \(v_0=\min(U,U+D)>6,\ g_0(s)=\rho(s-1)/s\), as in L4. In total the upper price to compare with the old one is
\[
 4-8a+4aE J(U)+N(V)+8aU^2g_0(v_0)
 +4a\int_0^{U-1}t^2\left(\omega(U-t)g(v)+\frac{\rho(U-t-1)}{U-t}\min(.062,g(v))\right)dt .
 \tag{4}
\]
Take only a minimum among individually valid prices, not a subtraction between them. In particular, no receipt for (2) on a lone large prime was used.

## 4. Directed reproduction

Run [directional.py](directional.py), Python 3.10+, assertions on. The script compares the first two available table entries at each i with L4's own price. It uses the same directed grid as L4. The Buchstab upper rows on u are \(1/u\) below 2, .570 through 3, .566 from 3 through 7 as in L1, .562 thereafter. On \([2,3]\), maximize \(1+\log(u-1)-.57u\) at \(1+1/.57\). The harmonic estimate \(H_n-\log n-1/(2n)<\gamma\) follows by summing the strict trapezoid inequalities for \(1/t\); the code checks \(E<.5615\) with n=10000 and the nonnegative exponential series. For the rest use \(t^2\) at the upper end, g at the lower end, u at its smaller value for \(\rho(u-1)/u\), and truncate the Dickman argument from above at 16. Every V/2 is on this grid. The tail from 14 uses \(D>-1\) and (3) bounded by \(2g\), as in L4. All logged weights and sample counts are separated; the latter test just the eligible small axis. On the illustrative \(X=2^{18}\), with p=5,7,11,13,17, and V=14, the two signs gave 9828 and 9944 non-unit positive d occurrences on the rough sample, all with \(q^4\le m\).
