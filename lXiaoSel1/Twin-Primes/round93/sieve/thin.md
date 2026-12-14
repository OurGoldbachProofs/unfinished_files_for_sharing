# R93s.2 · Thin sets of curvatures in a translated subgroup

**Paper estimate; no priority claim.** This is about the mixed chirp, not the fixed-shift prime correlation. Let p be an odd prime, \(m=p-1,\ \Gamma=\mathbb Z/m,\ G=\mathbb F_p^\times\), and \(\xi\) any primitive root. For \(c\in G\) put
\[
 S(k,l;c)=\sum_{v\bmod m}e_m(kv^2+lv)e_p(c\xi^v),\qquad
 M(k)=\sum_{l\bmod m}|S(k,l;c)|^6.
\]
Changing c translates v and permutes l up to phases. Also \(M(k+m/2)=M(k)\) by \(v^2\equiv v\bmod 2\). Choose \(a\mid m\) even, \(w_0\) even, \(n=m/a,\ d=(w_0,a)\), and any nonempty \(T\subset \mathbb Z/n\). For each \(t\in T\) use **either lift**
\[
        2k_t=w_t=w_0+a t \pmod m,\qquad R=|T|,\quad K=|T+T|/R .
\]
Fix \(0<\epsilon<1\). Then with constants depending only on \(\epsilon\)
\[
 \boxed{\quad
 p^{-9/2}\mathbb E_{t\in T} M(k_t)
 \ll
 \left(\frac{K}{R^{1-\epsilon}}+\frac1{R^{(1-\epsilon)/2}}+\sqrt{\frac{Kn}{\sqrt p}}\right)^{1/4} .\quad} \tag{1}
\]
For example, taking \(\epsilon=1/2\), if \(H=\min(R,\sqrt p/n)\to\infty\) and K is bounded, the mean saves \(H^{-1/16}\); outside an \(O_K(H^{-1/32})\) fraction, simultaneously for all l and all nonzero c the sums are at most \(p^{3/4}H^{-1/192}\) in magnitude. One can take an arbitrarily translated **short interval inside** the cyclic subgroup, or a bounded-doubling progression of any rank. There need be no positive power of p in R, no lower bound on \(R/n\), and no special hypothesis on d. The subgroup itself must be sufficiently short here: the step-one case with arbitrary offset and \(R\ll\sqrt p\) is **not** included. In contrast, [R93s](slow.md) permits all subgroup lengths for full translates and also handles all six legs. Neither enlarging T to its subgroup nor inverting T in quadratic completion gives (1).

## 1. Large common divisor; no doubling cost

We first prove
\[
        p^{-9/2}\mathbb E_T M(k_t)
         \ll p^{-1/2}
           +\left(\frac1d+\sqrt{R^{-1+\epsilon}+\frac n{\sqrt p}}\right)^{1/4}.       \tag{2}
\]
In fact \(n\) in this estimate can be replaced by the mean order of the nonzero differences \(t-t'\) in \(\mathbb Z/n\), with sum divided by \(R^2\).

Write \(N=m/d,\ H_d=\langle \xi^N\rangle\). Use the differencing in [R92s.5 §§1–2](../../round92/sieve/all-translates.md) at lift 1. With \(\chi(\xi)=e_m(1)\) and characters zero at zero, put
\[
 A_j(u,t)=\mathbb E_{z\in \xi^u H_d}\chi^{-w_t u}(z-1)\chi^j(z),
                   \qquad u\bmod N .
\]
Then
\[
  |S(k_t,l;c)|^2
      \le m+m\sqrt p\,\mathbb E_u\max_{j\bmod d}|A_j(u,t)|,\qquad
  \sum_l |S(k_t,l;c)|^4\le 2p^3 .
\]
Indeed in the difference by v the incomplete factor is a single Gauss sum indexed by \(w_t v\). For \(v=u+Nz\) the index is fixed and the outside quadratic is a character in z up to a constant since \(m\mid 2k_t N\). The fourth moment is Parseval on the full difference. These bounds use no average over t.

As in the proof of R92s.5 (3), majorize the fourth power of the maximum by the sum over j. The orthogonality condition \(z_1z_2=z_3z_4\) gives the tuple \(xz,yz,xyz,z\), \(x,y\in H_d\), with z uniform on G after averaging over u. Remove inputs having a zero character argument, and charge \(x=1\) or \(y=1\) by \(2/d\). Once x and y are fixed outside these exceptions, the remaining charge is at most
\[
  \mathbb E_{z\in G}1_{\rm valid}
    \left|\mathbb E_{t\in T}e_n(-t\,\log_\xi z\ \log_\xi F(z))\right|,\qquad
     F(z)=\frac{(xz-1)(yz-1)}{(xyz-1)(z-1)} .                            \tag{3}
\]
Here \(n\mid N\) and the phase involving \(w_0\) has been discarded **after** taking the T-average. The four arguments defining F must all be nonzero. No independence of z and its own logarithm is assumed.

By Cauchy square (3) inside the z-average. Equal t's cost \(1/R\). For each unequal pair let q be the order of its difference in \(\mathbb Z/n\); the phase is \(e_q(b\,\log_\xi z\ \log_\xi F(z))\) with b a unit. The Fourier coefficients of \(e_q(buv)\) on \((\mathbb Z/q)^2\) all have magnitude \(1/q\). The coefficient at zero is \(1/q\); it must **not** be discarded. Every nonconstant Fourier mode has normalized mean \(O(p^{-1/2})\) by the [multiplicative Weil estimate as in R91s.2](../../round91/sieve/coset.md). In fact for \((i,j)\ne(0,0)\bmod q\) the rational function \(z^i F(z)^j\) has valuation i at 0 and valuation \(-j\) or \(-2j\) at 1, and the assertion needs a simple zero or pole of F if \(2j=0\). When \(xy\ne1\) the pole at 1 is simple; when \(xy=1,\ x\ne y\) the zero at \(1/x\) is simple. The single further case \(x=y=-1\) costs at most \(1/d^2\). All omitted points cost \(O(1/p)\) per mode; equivalently clear denominators modulo q without increasing the number of distinct roots. This gives
\[
 \mathbb E_{u,t}\max_j |A_j(u,t)|^4
    \ll 1/d+\left(\mathbb E_{t,t'}1/\operatorname{ord}(t-t')
                     +n/\sqrt p\right)^{1/2}.
\]


## 2. A summable CRT bound for the zero modes

Uniformly for any R distinct elements of \(\mathbb Q/\mathbb Z\), without restricting the denominator of their generated subgroup,
\[
  \boxed{\qquad \sum_{x,y\in T}\frac1{\operatorname{ord}(x-y)}
                       \ll_\epsilon R^{1+\epsilon} .\qquad}             \tag{4}
\]
One cannot generally take \(\epsilon=0\): on a whole cyclic group of squarefree order R the ratio to R is \(\prod_{\ell\mid R}(2-1/\ell)\). Cruder but elementary without CRT, for a fixed x there are at most j points at order j; splitting at \(\sqrt R\) gives the weaker right side \(2R^{3/2}\).

To prove (4), take \(1<r=2/(1+\epsilon)<2,\ r'=r/(r-1)\), counting norms throughout. On a cyclic group of order \(\ell^a\), \(\ell\) prime, let \(K_\ell\) be convolution with \(1/\operatorname{ord}(x)\). Its matrix is positive semidefinite: the kernel is a positive linear combination of subgroup indicators \(1_{\operatorname{ord}\le\ell^j}\) by telescoping. We claim
\[
 \|K_\ell\|_{r\to r'}\le 1+C_r\ell^{-1/(r-1)} .                         \tag{5}
\]
By positivity and Cauchy for the semidefinite form it suffices to bound the quadratic form on \(f\ge0,\ \sum f^r=1\). Let \(1-\beta=\max f^r\), and remove a maximizing site to obtain h. The diagonal contribution is at most
\[
    (\max f)^{2-r}\le 1-(2-r)\beta/r.
\]
For any fixed \(s>1\), deleting the diagonal leaves convolution kernel \(k\) with \(\|k\|_s\ll_s\ell^{1/s-1}\), by counting \(\le\ell^j\) sites of order \(\ell^j\). The terms meeting the maximizing site are \(\ll_r \ell^{-1/r}\beta^{1/r}\) by Hölder with \(s=r'\). The rest are bounded by
\(\|k\|_{r'/2}\|h\|_r^2\ll_r\ell^{1-2/r}\beta^{2/r}\) by Young, since \(r'/2>1\). For all sufficiently large \(\ell\) the latter is at most half the diagonal deficit. Optimizing over \(\beta\) the remaining bound \(C_r\ell^{-1/r}\beta^{1/r}-(2-r)\beta/(2r)\) gives \(O_r(\ell^{-1/(r-1)})\). The finitely many small primes can be absorbed with Young's bound including the diagonal. This proves (5) independently of a.

Under CRT the kernel on the generated cyclic group is the tensor product because the primary orders are coprime. The \(r\to r'\) bound multiplies: apply one factor on the first variable, use
\(\|u\|_{\ell^{r'}_x(\ell^r_y)}\le\|u\|_{\ell^r_y(\ell^{r'}_x)}\) by Minkowski, and apply the other on the second variable (or reverse the order with the corresponding exchange). The product of (5) converges since \(1/(r-1)>1\). Pairing with \(1_T\) twice gives \(O_r(R^{2/r})\), proving (4). In §1 take \(t/n\) for the rational points. The final fourth root and the initial fourth-moment bound prove (2).

## 3. Small common divisor; a small sumset instead of a complete subgroup

We claim
\[
 p^{-9/2}\mathbb E_T M(k_t)
 \ll_\epsilon p^{-1/2}+
            \left(K\left(R^{-1+\epsilon}+\frac{dn}{\sqrt p}\right)\right)^{1/4}.     \tag{6}
\]
Assume \(dn\le\sqrt p\), else use the trivial triangle and fourth-moment estimates of §1. Put \(b=a/d,\ g(s)=p^{-1/2}\sum_{u\in G}\chi^s(u)e_p(u)\). As in [translate §3](../../round92/sieve/translate.md), define
\[
             U_t(x,y)=g(w_t x)g(w_t y)\overline{g(w_t(x+y))}.
\]
The determinant identity [progressions (8)](../../round92/sieve/progressions.md) and [homogeneous §3](../../round92/sieve/homogeneous.md) bound the left side of (6) by an absolute constant times
\[
          p^{-1/2}+\mathbb E_{x,y\in\Gamma}
             \max_{\nu\bmod n}\left|\mathbb E_T U_t(x,y)e_n(\nu t)\right|.
\]
Indeed the unscaled normals are distinct, the offset \(w_0\) in the phase at the base point contributes just a fixed unit, and the Jacobi substitution error for each t separately is \(O((w_t,m)/m+\sqrt p((w_t,m)/m)^2)=O(p^{-1/2})\). Here \((w_t,m)=d(w_0/d+bt,n)\le dn\).

By Cauchy on the frequencies of the squared polynomial, then Jensen, the fourth power of the last mean is bounded by
\[
  \frac{KR}{R^4}\!\!\sum_{t,t+h,t+k,t+h+k\in T}
       \mathbb E_{x,y\in\Gamma}F(x)F(y)\overline{F(x+y)},
 \qquad F(x)=\Delta_{ahx}\Delta_{akx}g(w_t x),                         \tag{7}
\]
where \(\Delta_u g(z)=g(z)\overline{g(z+u)}\). This is valid also for torsion: the four indices in their indicated order are in bijection with the solutions of \(t_1+t_4=t_2+t_3\) in T. No interval hypothesis is used.

The inner expectation is bounded in magnitude by the largest normalized Fourier coefficient of F by Parseval. In this coefficient replace x by \(x+nz\), averaging uniformly over z. The two increments are unchanged, and \(w_t nz\) runs over \(dn\Gamma\) of index dn since \((w_t/d,b)=1\). The x-character on z either averages to zero on the kernel or descends to this subgroup. Unless \(h x,k x,(h-k)x,(h+k)x\) vanish (at least one) modulo n, the four shifts are distinct. By the rank-two bound of [multifold §2, (2)](../../round92/literature/multifold.md), all normalized Fourier coefficients of \(\Delta_{ahx}\Delta_{akx}g\) are \(O(p^{-1/2})\), including the singular argument 1. Restricting to a coset of the subgroup by its dn characters therefore costs \(O(dn/\sqrt p)\). Here only the Fourier bound of §2 there is used, not the average S4. In this argument the bound is taken for each x **before** the x-average; no step treats the two increments as independent.

The exceptional x contribute at most
\[
 \sum_{u\in(h,k,h-k,h+k)}\frac1{\operatorname{ord}(u)}
\]
for each triple in (7), using additive orders modulo n. Each u, up to sign, is the difference of two specified vertices. For a fixed such ordered pair there are at most R completions, so (4) charges \(O_\epsilon(R^{2+\epsilon})\) in the unnormalized triple sum. The main term has at most \(R^3\) triples. This proves (6).

Finally the smaller of the two bounds (2),(6), after fourth powers and removal of their common \(O(p^{-1/2})\), is at most a constant times
\[
 K R^{-1+\epsilon}+\sqrt{R^{-1+\epsilon}+n/\sqrt p}
           +\min(d^{-1},Kdn/\sqrt p)
 \ll K R^{-1+\epsilon}+ R^{-(1-\epsilon)/2}+\sqrt{Kn/\sqrt p}.
\]
This proves (1). Only an auxiliary mean and the resulting relative exceptional estimate have been established; the individual unit curvature is still not covered.
