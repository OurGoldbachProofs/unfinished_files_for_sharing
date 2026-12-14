# R97-L42 · The signed transition at each individual smallest prime

**Scope.** This uses the **actual** prime on the other side, for either fixed shift. [L37](prime-peak.md) gave the event in which the moving short-divisor test sees no nontrivial factor. Here the same signed test has an explicit positive response just beyond that gate, and admits moving lists of identified factors. All densities below are for the specified rim, not for the unpriced interior of [L41 (3)](rim-record.md).

## 1. A labelled total-variation estimate

As in [L39](rim.md), let \(h=\pm2\) be fixed, \(L=\log X,\ell=\log L,\ \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S_2 X/L^2\),
\[
 [F]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)F(n),\quad
 A(n)=\sum_{e\mid n,\ e<\sqrt n}\mu(e),\quad
 v=\log(\sqrt n/P^+(n)).
\]
Fix \(0<\alpha<\beta<\theta<1/2,\ U=L^\alpha,\ T=L^\beta\). Extend the Dickman function \(\rho\) by 0 on negative arguments, and use \(\rho=1\) on \([0,1]\). Write \(\gamma\) for Euler's constant. For each prime \(p\in(e^U,e^T]\) set \(s_p=v/\log p\). Then for some \(c>0\)
\[
 \boxed{\displaystyle
 \sum_p\sup_{I_p\subset (0,T/\log p]}
 \left|[1_{\{P^-(n)=p,\ s_p\in I_p\}}A(n)]
       +{2e^{-\gamma}\over p}\int_{I_p}(\rho(s)-\rho(s-1))\,ds\right|
       \ll L^{-c}.}                                                \tag{1}
\]
Each test is one interval, chosen separately per p. In fact one can insert **any** complex weight of modulus \(\le1\) and variation \(\le L^C\) per p on this s interval, in the bracket and corresponding integral, for any fixed C. Replacement by the same event restricted to squarefree odd-order n does not change the estimate. No assertion of relative accuracy for every single p is made.

More generally, let \({\cal C}\) be any family of products \(b=p_1\cdots p_j,\ e^U<p_1<\cdots<p_j=p\le e^T,\ 1\le j\le C_1\ell\). The event \(b\prec n\) means that the **complete part up to p** equals b (no extra factors or powers). Define
\[
 Z=\sum_{b\in{\cal C}}\frac{2^{\omega(b)}}b,\qquad
 D_b(s)=\sum_{f\mid b}\mu(f)\rho(s-\log f/\log p).
\]
For the above tests \(\psi_b\), with the same p convention and zero off the test range,
\[
 \sum_{b\in{\cal C}}\sup_{\psi_b}
 \left|[1_{\{b\prec n,\ 0<v\le T\}}\psi_b(s_p) A(n)]
 +\frac{2e^{-\gamma}}{b}\int_0^{T/\log p}\psi_b(s)D_b(s)\,ds\right|
 \ll L^{o(1)}(L^{2\beta-1}+ZL^{\beta-\theta})+O_A(L^{-A}) .         \tag{2}
\]
Here the last A denotes any fixed saving. The right side is \(O(L^{-c})\) for **all** prefixes through \(\delta\ell\) factors when \(\delta>0\) is sufficiently small: with \(W=(\beta-\alpha)\ell+o(1)\) the harmonic mass of the available primes, \(Z\le\sum_{j\le\delta\ell}(2W)^j/j!\), so one may take \(0<\delta<2(\beta-\alpha)\) and \(\delta\log(2e(\beta-\alpha)/\delta)<\theta-\beta\). Prefixes of different lengths are different tests on possibly overlapping n.

## 2. Proof of (2)

A repeated prime on these n is at least \(e^U\); all such inputs cost an arbitrary log saving by square counting, Cauchy and fixed divisor moments. On the squarefree composite even layers A is zero by complementation. At most \(C_1\ell\) prefixes occur on the same n. Temporarily use any prime divisor \(d\in(\sqrt X e^{-T},\sqrt{2X}]\) for \(P^+(n)\) and set \(v=\log(\sqrt n/d)\) in each summand. The **absolute** price for nonlargest d is \(O(\ell T^2/L)\) by [L39 §4](rim.md), since all tests have modulus at most 1. This step is prior to taking absolute values of the expanded divisors. The exact formula [L39 (4)](rim.md) with \(m=n/d\) gives
\[
 A(n)=-\sum_{\substack{e r'=m\\e<\exp v}}(\mu(e)+\mu(r')).
\]
For the specified prefix write \(m=bwr,\ e=fw,\ r'=(b/f)r,\ f\mid b,\ P^-(wr)>p\). Thus \(w\le e^T,\ r>X^{.49}\) for sufficiently large X. The price \(Z\) in (2) will occur **only** from summing the residual absolute estimates over labels and choices of f.

Replace \(1_{\mathbb P}(n+h)\) by \(\Lambda_z(n+h)/\log(n+h)\), \(z=L^{B_0}\) chosen large and \(\Lambda_z(t)=1_{P^-(t)>z}\prod_{q\le z}(1-1/q)^{-1}\). We detail the required differences from [L39 §2](rim.md), [L41 §3](rim-record.md).

* Use the second display of [Hughes v1 Theorem 12](https://arxiv.org/html/2612.15815v1#S1), \(\nu=-h\), with the four starts of [Theorem 36](https://arxiv.org/html/2612.15815v1#S10), \(2^{-i}L^\kappa,\ i=0,1,2,3,\ 0<\kappa<\min(\alpha,\theta,(1-2\theta)/3)\), octave ratio 2, step 16. For a given prefix only use complete octaves whose **lower log endpoint is at least \(\log p\)** and whose upper log endpoint is \(\le L^\theta\). One missing octave at the lower boundary costs bounded harmonic mass. The four starts cover every interior octave. Use the first rich leg among w,r as in L39, choosing one prime per band on the first \(K_0\) eligible occupied bands in the first qualifying family. For each selected product a, the integer \(G=n/a\) retains the entire prefix. For every candidate prefix of G, the eligibility test and the counts on the chosen leg are reconstructed on the remaining factorization of G with one added in each selected band. The denominators \(1+\omega_i\) on that leg of G give exactly the averaging multiplicity. In particular there is **not** a separate application per varying p or per f.
* The external coefficient sums over the remaining factorizations of G, of fixed divisor-power size: one may take \(O(\ell\,\tau(G)^5)\) since even \(2^{\omega(b)}\le\tau(G)\). On the chosen leg use \((-1)^{K_0}\) for its Möbius factor, if present. For \(\tau(n)\le L^{C_0}\) read this condition as \(2^{K_0}\tau(G)\le L^{C_0}\); choose \(C_0\) sufficiently large before choosing \(K_0\). Its discarded tail costs any requested log power by fixed divisor moments. As usual the accidental common prime of G and a costs at most \(O_{K_0}(XL^{O_{K_0}(1)}e^{-U/2})\) before normalization, by square exclusion.
* The factor \(\psi_b(v/\log p)\), extended by zero, has variation \(O(1+L^C)\) in v. Smooth it and the coupled cut \(\log r'-\log e-\log d>0\) in their own log variables over width \(L^{-J}\). The boundary error for the first factor follows by integration against its absolute variation measure: for each boundary at fixed d,b,w,f the number of r is \(O(XL^{-J}/(dbw)+1)\). The second cut has the same bound. One may impose harmless compact outer cutoffs at \(O(L)\). Here \(b\le e^{C_1\ell T}\), the number of \(d,b,w,f\) is \(X^{1/2+o(1)}\) near relevant boundaries, and \(Z\le e^{2W}\). Thus taking J large pays the smoothing cost. The common Fourier majorant is \(O((1+L^C)\min(L,|\xi|^{-1},L^J|\xi|^{-2}))\) per factor. At each frequency the selected a sees just a common unit character; the scaling by \(\log p\) was made **before** transformation in v. Endpoint phases and arbitrary outer signs per b are external. Handle \(L/\log(n+h)\), prime powers and shifted dyad endpoints as in L39. Hughes is used with a sufficiently large fixed log saving, then \(K_0,B_0\) and the \(L^{o(1)}\) index patterns. This proves the transfer on the rich portion.
* On the doubly sparse remainder remove \(\Omega(n)>C_2\ell\) by odd Rankin and fixed divisor moments as in [L37 §2](prime-peak.md). Write \(r=qR,\ q=P^+(r),\ \log q\gg L/\ell\). For each of \(L^{o(1)}\) possible octave patterns w uses primes of reciprocal mass \(O_{K_0}(1)\); R uses mass \((1-\theta)\ell+O_{K_0}(1)\). The early range **below p is forbidden** on both legs. For given d,b,f,w,R use the two-root upper sieve on q and \(dbwRq+h\), or prime counting on q with the trivial \(O(\ell/L)\) model. These cost \(\ll L^{o(1)} X/(dbwR L^2)\), including the at most logarithmic-in-L singular product. Summing first w,R by Euler products, then b,f and d, gives \(L^{o(1)}L^{1-\theta}Z L^{\beta-1}\) after normalization. This proves the claimed sparse fee.

On the model, fix d,b,w,f. In the \(\mu(r')=\mu(b/f)\mu(r)\) term, remove \(P^-(r)>p\) by \(\mu(r)1_{P^-(r)>p}=(1_{P^+\le p}*\mu)(r)\). Cut the smooth variable at \(\exp(L^{(1+\beta)/2})\) by harmonic Rankin at \(1/T\); the tail is smaller than any power of \(1/L\). As in L41 §3, treat odd translated primes through \(2\lceil\ell^2\rceil\) inclusion-exclusion, with maximal Möbius BV on the remaining long interval: all tested moduli are \(X^{o(1)}\), the variable has scale \(X^{1/2+o(1)}\), and a shared odd factor of the multiplier and modulus makes that intersection empty. Oddness of r is already enforced by the convolution, so the 2 factor is just a scalar. The additional variation costs only \(O(1+L^C)\). This term is negligible. In the \(\mu(e)\) term the normalized density on r is \(V(p)=\prod_{2<q\le p}(1-1/(q-1))\), up to arbitrary log precision. Indeed the translated condition tests \(q\le z<p_1\), none dividing dbw, so that 2 cancels, while the symmetric difference in local factors for \(z<q\le p\) costs \(O(1/z)\) just as in L41. Bonferroni errors are uniform since there are at most two roots per prime, \(\sum_{q\le p}2/q=O(\ell)\), and \(p^{2\lceil\ell^2\rceil}=X^{o(1)}\).

Consequently before integration on d, the only surviving density for a given b is
\[
 -{V(p)\over bH}\sum_{d\ {\rm prime}}{1\over d}
 \int_{X}^{2X}1_{\{0<v\le T\}}\psi_b(v/\log p)
       \sum_{f\mid b}\mu(f) M_p(v-\log f)\,{dt\over\log(t+h)},\qquad
 v=\log(\sqrt t/d),
\]
where \(M_p(y)=\sum_{w<e^y,\ P^-(w)>p}\mu(w)/\phi(w)\). The change \(1/w\to1/\phi(w)\) is negligible since \(w/\phi(w)=1+O(T e^{-U})\). All arbitrary log savings survive the summations since \(Z\ll L^2\), the w harmonic sum is \(O(1+T)\) and every test costs polynomial variation. Replace the d harmonic sum by its PNT integral \(dv/(\frac12\log t-v)\); this too costs any log saving by variation.

## 3. Uniform Dickman evaluation and the opposite charges

For \(0<y\le T\) **including unbounded \(y/\log p\)**,
\[
 M_p(y)=\rho(y/\log p)+O_A(L^{-A}).
\]
Indeed compare the ordered prime expansion from L41 §4, with \(1/j!\), to the continuous measure \(dx/x\) on \(1<x\le T/\log p\). The total mass of either measure is at most \((\beta-\alpha)\ell+O(1)\), and on every interval the one-dimensional discrepancy is \(O_B(L^{-B})\) for every B by PNT. Replacing one variable at a time costs at most this discrepancy times the exponential of the mass after summing all j: given the other variables there is just one interval. The repeated-prime diagonals cost \(O(e^{-U})\) times the same exponential by selecting a pair first. The infinite integral series is the Dickman function by its delay equation. At y=0 use the left value in strict sums, immaterial under the v integral. Since \(\int_0^\infty\rho=e^\gamma\) (equivalently integrate the L41 renewal identity and let \(T/\log p\to\infty\)), the displayed d integral permits replacement of both logarithm denominators by \(2/L^2\) at total cost \(O(Z T/L)\). Finally \(V(p)\log p=\mathfrak S_2e^{-\gamma}+O_A(L^{-A})\). This proves (2), hence (1).

For a transparent use, set \(F(s)=s\rho(s)\), with \(F(0)=0\). Then \(F'(s)=\rho(s)-\rho(s-1)\) away from the jump at 1. It is 1 below 1, strictly negative above 1, with \(F(\infty)=0\). For any fixed \(0\le a<b<\infty\), writing \(s=v/\log P^-(n)\), one has
\[
 \boxed{\displaystyle
 [1_{\{L^\alpha<v\le L^\beta,\ a<s\le b\}} A]
  =2e^{-\gamma}(F(a)-F(b))(\beta-\alpha)\ell+o(1).}                \tag{3}
\]
To see this when \(a>0\), enlarge the two log exponents slightly outwards in (1), then use Mertens: at a given s one integrates \(1/p\) on the exact range \(L^\alpha/s<\log p\le L^\beta/s\). Its mass is \((\beta-\alpha)\ell+O_A(L^{-A})\) uniformly. For \(a=0\) first use [L37 (2)](prime-peak.md) on \(0<s<1\) and subtract any intervening positive-lower-end interval. Equality at \(s=1\) forces a square and is negligible. Example: \(1<s\le2\) has **positive** price \(2e^{-\gamma}(2\log2-1)(\beta-\alpha)\ell+o(1)\). It does not give a second benefit against the full signed target. The atom-free derivative here is an integral within each least-prime record, not a sign assertion for each integer above 1.

Finite companion: [rim-prefix97.py](rim-prefix97.py). The asymptotic rests on the cited analytic inputs, not on the sample counts.
