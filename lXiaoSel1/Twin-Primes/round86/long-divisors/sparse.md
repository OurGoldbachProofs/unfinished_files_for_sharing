# LD5 · One sparse-n filter for the signed cofactor ledgers

**Conclusion.** There is a simultaneous reduction to genuine n with very few occupied bands of small prime divisors, and with the complementary factor \(m=n/d>\exp((\log X)^\sigma)\) for any fixed \(\sigma<1/2\). This treats terms not controlled in LD1 through the d-index alone. It **does not** prove enough cancellation on the remaining terms. We also show why the raw LD3 block keeps its price after this restriction. No expectation about a random prime is substituted into an unmarked fiber.

**Inputs.** We use the stated second estimate of [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10) (HTML lines 142–148 and 1021–26, model at line 42), in the same four-start form as [R54 §§1–2](../../round54/correlation/reverse-moment.md). We do not use a growing number of slots or the paper's error for an individual bounded multiplicative function. We also use ordinary prime and Möbius PNT, and Bombieri–Vinogradov for Möbius, e.g. [Granville–Shao, Theorem 1.1(b), p.2](https://arxiv.org/pdf/1706.05710#page=2) with \(f=\mu,\ g=1,\ f1_\mathbb P=-1_\mathbb P\) (classical Möbius Siegel–Walfisz). The distribution results themselves are not re-proved here.

## 1. The actual statistic

Use [LD1](ledger.md) with \(I=(X,2X],\,L=\log X,\ \ell=\log L,\,h=\pm2\) separately, \(H=\mathfrak S_2 X/L^2,\ B=H^{-1}\sum_{n\in I}P(n)P(n+2)\), P the prime indicator. For a divisor weight a put
\[
  \mathcal U(a;\mathcal C)=\frac1{HL}\sum_{\substack{dm=n\in I\\\mathcal C}}
           a(d)\log m\,P(n+h).
\]
Only odd n contribute. A star in the condition position means no further restriction. We handle the following choices, not their arbitrary restrictions:

* \(a_1(d)=\mu(d)1_{d>D_*}1_{d\notin\mathcal J}\), as in LD1 (7), \(D_*=\sqrt X\exp(L^{1/4})\). Here \(\mathcal J\) requires \(D_*<d\le X^{.518}\) and a prime factor in \((X^{.065},X^{.071}]\). Omitting this exclusion is also allowed.
* With \(w(t)=\tfrac12 1_{(.161,.170]\cup(.206,.46]}(t)+1_{t>.46}\), \(D=\sqrt X/L^{C}\) for a sufficiently large fixed BV constant C, take
\[
 a_2(d)=1_{d>D}\left(-\mu(d)+\sum_{\substack{p\mid d,\ p\le D\exp(-L^\eta)}}
     \frac{w(\log_X p)}{1-\log_X p}\mu(d/p)\right).                      \tag{1}
\]
Here and in all marking sums p is prime. Fix
\[
             0<\sigma<\theta<1/2,\qquad \theta<\eta<1 .
\]
The guard in (1) is wider than in [the literature seat's neutral identity, §5](../literature/smooth-bridge.md). It gives **the same full statistic up to \(o(1)\)**. Indeed discarding those extra primes in the **full** von Mangoldt convolution costs \(O((L^\eta+\ell)H/L)+O(X^{3/4}L)\) after division by L, by the two-form upper bound there and dyadic reciprocal summation. In its **short** term \(D/p\ge\exp(L^\eta)\) kills the moving Mertens endpoint, while the missing first-moment integral has length \(O((L^\eta+\ell)/L)\). Thus \(\mathcal U(a_2;*)=R+o(1)\) with exactly the signed R in [R85](../../round85/lead/upper.md). This reasoning is **before** any sparse-n condition. The version with marks up to \(\sqrt X\), no guard, has a different constant.

Choose K, fixed \(B_0,F\), and microbands as below. Write \(\mathcal B\) for n with **fewer than K occupied bands in each of four colors**, and \(M=\exp(L^\sigma)\). Then
\[
 \boxed{\quad B=1+\mathcal U(a_1;n\in\mathcal B,\ m>M)+o(1),\qquad
 R=\mathcal U(a_2;n\in\mathcal B,\ m>M)+o(1).\quad}                       \tag{2}
\]
The first criterion is a limsup greater than \(-1\), the second a liminf at most \(.71457\) as in R85. **Both are open, not additive.** The endpoint \(m\le M\) alone, without any n-filter, contributes \(o(1)\) to either original ledger. It is automatically disjoint from all LD3 proper-prefix powers. In §5 we prove compatibility also for the full filter in (2).

## 2. Extract the bands from the product, not a surrogate rectangle

Fix \(c=2\) and \(0<\kappa<\min(\theta,(1-2\theta)/3)\). Use the constants \(K,B',C_\flat\) of Hughes Theorem 36 with \(\vartheta=\theta\), precision 300 and shift \(-h\). Take \(B_0>B'+100\), \(F>C_\flat+B_0+100\), \(w_0=L^{B_0},U=L^F\). Put
\[
 N=\max\{n:2^nF\ell\le L^\theta/4\},\quad Z=\exp(2^N F\ell),\quad
 \mathcal I_i=(\exp(2^iF\ell),\exp(2^{i+1}F\ell)]\quad (0\le i<N).
\]
Color by \(i\bmod4\). Each start is allowed and successive starts of a color have ratio 16 in logarithmic scale; all used bands are inside the allowed heights. We have \(\log Z\asymp L^\theta,\ N=O(\ell)\). A band is occupied if it contains a prime divisor of n. Put
\[
    \Lambda_{w_0}(v)=\prod_{p\le w_0}\frac{1_{p\nmid v}}{1-1/p}.
\]

For \(a=a_1,a_2\), and optionally also restricting \(m\le M\), the **unnormalized** signed sum on \(n\notin\mathcal B\) changes by \(O(XL^{-10})\) if \(P(n+h)\) is replaced by \(\Lambda_{w_0}(n+h)/\log(n+h)\). The same assertion holds for
\[
 a_3(d)=1_{d\in\mathcal A_j}\mu(d)F_3(\mathbf v)
\]
with any fixed j in [LD3](prefix.md), bounded \(F_3\) depending only on the large prefix primes. This last use allows even nonseparated weights in the **transfer**; using the LD3 main term still requires suitable factorability as in LD4.

Here are details of the assignment to the two axes. Replace P first by \(\Lambda/\log\); powers cost \(X^{1/2+o(1)}\). The indicator of membership in I versus the shifted Hughes dyad costs at most \(X^{o(1)}\). Choose the first color with at least K occupied bands and in it the first K occupied bands. Extract one prime per such band as their product b. Split the K named slots between d and m, writing
\[
                   d=b_d u,\quad m=b_m v,\quad b=b_db_m,\quad t=uv .
\]
Outside the integers with a repeated band prime, every such choice occurs with a unique split, and the inverse multiplicity is \(\prod_{i\ {\rm chosen}}(1+\omega_i(t))^{-1}\), with \(\omega_i\) counting distinct prime divisors in the band. Earlier-color failures and earlier skipped bands depend only on t, since the colors are disjoint. Extend the formulas to all tuples by these same rules. The repeated-prime exceptional integers have count \(\ll X/U\); their **total** extended weight before logarithms is \(O(\tau(n))\), since for each \(d\mid n\) the sum of reciprocal multiplicities is bounded by \(2^K\) (a selected prime lying in both d and m can be assigned either way). Each band with r distinct primes contributes \(r\) choices, denominator at least r. The weights in (1) have boundedly many marks. Thus Cauchy and \(\sum_{n\le 3X}\tau(n)^2\ll XL^3\) suffice even with logarithms and the model.

The Möbius factor on the d side becomes \((-1)^{\Omega(b_d)}\mu(u)\), or the same with \(\mu(u/p)\) for the displayed large mark. Every prime condition defining \(\mathcal J\), the marks of (1), and the LD3 prefix is on primes larger than Z, determined from u. The remaining d and m endpoints are at most a fixed number of comparisons of products of the single selected primes and u or v, including \(d/a\le X^{.004}\) in LD3 with a the recovered prefix. Separate them as in [LD4 §1](factor-block.md) by rounded logarithms and finite Fourier series. The absolute coefficient cost is \(O(L^5)\) or less, and each b coefficient factors over the K separate prime bands. The factor \(\log m\) is a sum over assigned slots and v, costing \(O_K(L)\). Replace \(1/\log(n+h)\) by \(\int_0^1 n^{-z}\,dz\) at cost \(O(X^{-1})\) pointwise in that multiplier; this is a bounded separated superposition.

For each fixed selection and split, aggregate u,v into t. The aggregated coefficient after removing the stated absolute costs is \(O(\tau(t))\). Clip at \(L^{40}\) for this bound. The discarded part costs \(O(X L^{-30})\) per selection up to constants, since \(\sum_{b}1/b\ll_K1\), \(\Lambda,\Lambda_{w_0}\ll L\) and \(\sum_{t\le T}\tau(t)^2\ll T\log^3(2T)\). Apply the second estimate of Theorem 36 to the remaining t coefficients with \(\nu=-h\); it gives arbitrary t phases and bounded amplitudes via the absolute sum over t. There are \(O_K((1+\ell)^K)=L^{o(1)}\) selections. This proves the asserted transfer. It does **not** allow an arbitrary post-selection on b.

## 3. Why the model on the marked region vanishes for the two full tails

An indicator of \(n\in\mathcal B\) is a sum with signs of \(L^{o(1)}\) terms
\[
                        1_{(n,\prod_{\ell'\in S}\ell')=1},               \tag{3}
\]
where S is a union of prime bands in \((U,Z]\). Indeed enumerate exact occupied profiles of size at most \(4(K-1)\) and impose their nonemptiness by inclusion-exclusion. (The empty profile counts once.) The coefficients with multiplicity sum to 1, as evaluation at \(n=1\) shows. The complement is one minus this sum. Fix m. Any marked-profile sieve (3) applies separately to m and d.

In \(a_1\) the additional exclusion \(\mathcal J\) on \((D_*,X^{.518}]\) is a finite inclusion-exclusion over products a of at most seven large primes, with \(a\le X^{.497}\) as in LD1. For \(a_2\) use \(a=1\) or the single marked prime. In either case write \(d=at\), obtaining a bounded coefficient times \(\mu(t)\), with \((t,a)=1\) for the inclusion-exclusion in \(a_1\). This coprimality can be dropped at negligible cost after extracting \(\mu(a)\): terms with \(p\mid a,t\) cost \(O(X L^{O(1)}\sum_a a^{-1}\sum_{p\mid a}1/p)\), and all such p exceed \(X^{.065}\). In (1) there is no coprimality needed. In all cases \(\sum_a1/a\ll1\) by Mertens and
\[
          (t,S)=1,\qquad \log t\ge L^\eta
\]
for large X (in the seven-prime case \(t>X^{.003}\)). Here \((t,S)=1\) abbreviates avoidance of every prime of S. No small t remains at a marking endpoint. We prove cancellation of the model even with (3) imposed.

For \(t\asymp T\) fix m,a. We need the sum of \(\mu(t)1_{(t,S)=1}\Lambda_{w_0}(amt+h)\) over an interval, times \(\log m/\log(amt+h)\), a common weight of bounded variation \(O(1)\). When \(am\) is even the model vanishes. Otherwise enforce t odd separately and expand the sieve on **odd** small primes through adjacent orders around \(100\ell\). The omitted mass in absolute value is \(O(TL^{-50})\): the forbidden classes in t are at most one per prime, the sum of forbidden fractions at most \(2\ell\), and the factorial tail at this order is \(O(L^{-100})\); the number of floor errors is at most \(w_0^{100\ell+3}=\exp(O(\ell^2))\ll T L^{-100}\). The normalization \(\prod_{p\le w_0}(1-1/p)^{-1}\ll\ell\) is harmless. Every remaining progression (including the compulsory odd-class condition modulo 2) modulo \(q\le\exp(O(\ell^2))\) has odd part coprime to \(am\), and reduced t-class there; at 2 require t odd, also a reduced class. Distinct sieve subsets have distinct q.

To justify the progression estimate with the extra S-condition, use
\[
    \mu\,1_{(\cdot,S)=1}=\mu*1_{S^\infty},                               \tag{4}
\]
where the right indicator allows exactly integers supported on primes of S, including 1. Write \(t=uj\), u so supported. For \(u>\sqrt T\) use the trivial count \(\le2T/u\) for each q: the bound
\[
  \sum_{\substack{u>\sqrt T\\u\in S^\infty}}\frac1u
   \le \exp(-\log T/(2\log Z))
       \prod_{p\le Z}(1-p^{-1+1/\log Z})^{-1}
   \ll L^{O(1)}e^{-c L^{\eta-\theta}}
\]
by Mertens does not justify paying \(\exp(O(\ell^2))\) when \(\eta=\theta\); it absorbs this total q-count here since \(\eta>\theta\). The product bound follows by \(p^{1/\log Z}\le e\) for the linear terms and a bounded square tail. For \(u\le\sqrt T\), u is prime to every q. Apply Möbius BV to j at each common endpoint of size \(\asymp T/u\), with the reduced residue multiplied by \(u^{-1}\). The q-cutoff is below \((T/u)^{1/3}\), and the log precision may be chosen \(>200/\eta\). The comparison with the reduced-class mean is negligible too: the sum of \(\mu(j)1_{(j,q)=1}\) to \(y\asymp T/u\) is \(\ll_A y(\log y)^{-A}\) uniformly here. To see this use (4) for primes of q in the usual Möbius PNT; these primes are \(\le w_0\), and the same Rankin tail with \(w_0\) in place of Z is smaller still. Use \(\sum_{q\le\exp(O(\ell^2))}1/\phi(q)\ll1+\ell^2\), and \(\sum_{u\in S^\infty}1/u\ll\log Z\). Partial summation also handles the preceding weight on the interval (or its dyadic intersection). All endpoints of a nonempty dyadic piece are comparable to T. Thus each dyadic error is \(O(TL^{-30})\). For fixed m,a only \(O(1)\) comparable dyads are needed since \(X<amt\le2X\); \(\sum_{m,a}X/(ma)\ll XL\). The marked-region model contribution is \(o(HL)\).

Combining with §2 gives, for \(a_1,a_2\), the vanishing of the actual signed part on \(n\notin\mathcal B\), with or without \(m\le M\).

## 4. A genuinely paid endpoint, and the absolute cost left

For fixed \(m\le 2X/D\), odd, with \(Y=X/m\gg X^{.49}\), consider \(d\in(Y,2Y]\) with \(dm\in\mathcal B\) and \(dm+h\) prime. For each possible profile of occupied bands ignore its nonemptiness and exclude from d all primes in the other bands. Sieve \(dm+h\) also by primes through \(y=X^{1/(1000\ell)}\), which exceeds Z eventually. At an odd forbidden band prime \(p\nmid m\) the two roots are distinct; if \(p\mid m\) only the d-root is present. Elsewhere only the prime-value root is tested, absent when \(p\mid m\); at 2 the single root excludes even d. Thus the survival product is at most
\[
 \prod_{p\le y}(1-1/p)\,\frac{m}{\phi(m)}
 \prod_{p\in S}(1-1/p)
 \ll L^{-1-\theta+o(1)} .
\]
Here S omits only \(O_K(1)\) bands, each of bounded harmonic mass. The estimate uses Mertens, \(m/\phi(m)\ll1+\ell\). Ordinary upper Bonferroni through the even order near \(100\ell\) is enough: the sum of probabilities is at most \(2\ell+O(1)\), the factorial tail \(O(L^{-100})\), and all residue-class floor errors are \(\le y^{100\ell+3}2^{100\ell+3}=X^{.1+o(1)}\). Summing over \(L^{o(1)}\) profiles gives
\[
   \#\{d\in(Y,2Y]:dm\in\mathcal B,\ dm+h\ \mathrm{prime}\}
          \ll (X/m)L^{-1-\theta+o(1)}.                                  \tag{5}
\]

Necessarily m itself is sparse. For \(m\le M<Z\) its allowed primes lie below U or in a bounded number of occupied bands. An Euler-product majorant thus gives \(\sum_{m\le M,m\in\mathcal B}1/m\le L^{o(1)}\). Both weights in (2) are bounded by an absolute constant. By (5), the **absolute** cost in \(\mathcal U\) on \(m\le M,\ n\in\mathcal B\) is \(O(L^{\sigma-\theta+o(1)})=o(1)\). Together with the signed calculation on its complement this proves (2), including the assertion about the small m end without the sparse condition. No claim of an absolute estimate on the marked part with small m is needed.

For the entire remaining range allow primes above Z in m as well. The harmonic bound is now \(L^{1-\theta+o(1)}\); hence the absolute price on the sparse ledger is \(O(L^{2-2\theta+o(1)})\). It does **not** give a strict margin. The same sieve with \(m=1\) bounds the number of distinct tested integers by \(X L^{-1-\theta+o(1)}\), still much larger than H.

## 5. Compatibility with previously priced *raw* prefix blocks

It would be invalid to apply (2) and then simply discard the same prefix a second time. Here is the compensating calculation. For \(a_3\) as in §2 we claim
\[
       \mathcal U(a_3; n\notin\mathcal B)=o(1).                            \tag{6}
\]
Indeed, in the model (3) fix the ordered large-prime prefix \(a\), write \(d=at,\ t\le X^{.004}\), and put \(V_S=\prod_{p\in S}(1-1/p)\). Here \(a\) is coprime to t and has no band primes. For fixed odd t avoiding S, count in m with \(X<atm\le2X\), avoiding S in m and using the \(w_0\)-sieve on \(atm+h\). The two prime sets are disjoint. The same adjacent-order Bonferroni argument as §3, with \(\sum1/p\le2\ell\) and \(Z^{100\ell+3}=X^{o(1)}\), works up to every partial endpoint with **absolute** error \(O((X/(at))L^{-40})\), since \(X/(at)\ge X^{.386}\). After the model normalization, the density is
\[
    V_S\prod_{p\mid at,\ p\le w_0}(1-1/p)^{-1}
        =V_S\,\frac{at}{\phi(at)}(1+O(L/w_0)).
\]
At 2 this uses t odd; even t give no contribution. Transfer \(\log m/\log(atm+h)\) by partial summation and change variables \(y=atm\). Thus, apart from errors \(o(XL^{-2})\), the **unnormalized** model with (3) is
\[
 \sum_{a}\frac{(-1)^j F_3(\mathbf v)}{\phi(a)}
 \int_X^{2X}
 \frac{ V_S}{\log(y+h)}
 \sum_{\substack{t\le X^{.004},\ t\ {\rm odd}\\(t,S)=1}}
           \frac{\mu(t)}{\phi(t)}(\log(y/a)-\log t)\,dy .
\]
The t-sum is uniformly
\[
   \mathfrak S_2\prod_{p\in S}(1-1/(p-1))^{-1}+O(L^{-20}).
\]
For a direct verification multiply the Dirichlet series in LD1 (3) by \(\prod_{p\in S}(1-p^{-v}/(p-1))^{-1}\). The new factor has nonnegative coefficients, sum \(O(\log Z)\) at zero and, by Rankin with exponent \(1/\log Z\), tail past \(X^{.002}\) of size \(L^{O(1)}e^{-cL^{1-\theta}}\) (also with one logarithm by halving that exponent). The shorter portion leaves at least \(X^{.002}\) for LD1; its constant log moment vanishes, the first derivative gives the displayed product. Multiplying by \(V_S\) leaves exactly
\[
  \prod_{p\in S}\frac{(p-1)^2}{p(p-2)}=1+O(U^{-1}).
\]
The result is therefore independent of S to error \(o(XL^{-2})\). The coefficients for \(\mathcal B\) in (3) sum to 1, the full sum uses \(S=\varnothing\), and the number of terms is only \(L^{o(1)}\). Hence the model on \(n\notin\mathcal B\) is \(o(HL)\); §2 proves (6).

The \(a_3\) subfamilies are entirely in \(m>M\). For \(a_1\), one can now remove only the even families, retaining the opposite sign families in the residual as in LD3 (6), or remove all with their signed price \(\sum_j(-1)^j V_j\) counted once. For the different \(a_2\) ledger, on the same d families the coefficient is \(\mu(d)F_3\) with
\[
          F_3=-1-\sum_i w(v_i)/(1-v_i),
\]
since all possible nonzero marks belong to the prefix and are \(<X^{.208}\). Thus in that ledger alone the removable price of each family is \((-1)^j\int_{\mathcal P_j}F_3\prod_i dv_i/v_i\) by [LD4 (3)](factor-block.md); the order constraint is understood. This does not show that the full residual meets its threshold. Neither (2) nor (6) asserts compatibility with arbitrary further restrictions, including the unrestricted full Maynard mask, the rough LD2 split, or an auxiliary test on the shifted prime.

### Reproduction and limits

Run `py -3 -B sparse_check.py` here for exact checks of the assignment, exceptional-profile expansion, convolution (4), small Euler factors and finite endpoint partition with both signs of h. Tiny bands there are a combinatorial unit test only. No Lean or third-party code was run. The analytic input here is on the **marked** sum; it cannot be re-used on a completely unmarked remainder to claim a pointwise prime asymptotic.
