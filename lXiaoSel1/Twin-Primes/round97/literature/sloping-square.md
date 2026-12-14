# R97-L9 · A sign-preserving square with a linear rather than quadratic debit

**Statement and limitations.** Use either fixed \(h=\pm2\), the **true** sample \(X<n\le2X,\ n+h\) prime, \(L=\log X,\ H=\mathfrak S_2 X/L^2,\ [g]=H^{-1}\sum 1_{\mathbb P}(n+h)g(n),\ B_X=[1_{\mathbb P}]\), and LD12's quadratic ramp F as in [L7](sloping.md). We construct another family of zero-mean corrections \(M_k^\square\), for which
\[
 B_X-D_k^\square+T_k^\square=4+o(1),\quad
 T_k^\square=[1_{\Omega(n)\ge k+2}(F-M_k^\square)],\quad
 D_k^\square=[1_{\Omega(n)\le k+1}N_k^\square]\ge0.                      \tag{1}
\]
Again k is fixed before \(X\to\infty\). This time the two charges obey
\[
 \limsup_X |D_k^\square-4k|+\limsup_X|T_k^\square-4k|\ll\sqrt k.          \tag{2}
\]
This is an alternative to [L8](sloping-price.md), **not** another deduction on the same tail. The new low-order target has a sign even off the bounded-order rows (except a negligible endpoint). The actual high-order terms \(F-M_k^\square\) do not have that sign. We obtain no positive twin lower bound. Dependencies: classical BV, Mertens, a two-root upper sieve, [L5](selberg.md), [L6](diagonal.md), [R97g](../lead/recursive.md), and LD12. The analogue of the L8 Poisson step needs a weighted phase estimate, proved in §4 below.

## 1. The mask indexed by the largest prime

Fix an integer \(k\ge4\). For odd primes \(q\le\sqrt X\), set \(y=\log_X q,\ r=1/2-y,\ \sigma=(1-1/k)/2\). Define nonnegative functions \(U_q(n)\) of **only prime factors smaller than q** by either rule:

* For \(y<1/4\), put \(Z=X^{r/10}\). Group odd primes \(\ell<q,\ \ell\le Z\) in
\(Z^{2^{-j-1}}<\ell\le Z^{2^{-j}}\), \(j\ge0\); denote their counts in n (without multiplicity) by \(c_j\). Use
\[
              U_q(n)=\prod_j\sum_{a=0}^{2(j+1)}(-1)^a\binom{c_j}{a}.
\]
As in [L6 §1](diagonal.md), this has squarefree divisibility support \(e\le Z^8\), coefficient moduli at most 1.
* For \(1/4\le y\le1/2\), put \(Z=X^{\sigma r}\). Use the Selberg square in [L5 §1](selberg.md) with the omitted primes **just 2**, not \(6p\):
\[
 \begin{split}
 b(d)&=\prod_{\ell\mid d}1/(\ell-2),\quad g(d)=1/\phi(d),\quad
 S(Z)=\sum_{\substack{d\le Z\\d\text{ odd squarefree}}} b(d),\\
 a_d&=\frac{\mu(d)b(d)}{g(d)S(Z)}
       \sum_{\substack{t\le Z/d,\ t\text{ odd squarefree}\\(d,t)=1}} b(t),
 \qquad U_q(n)=\left(\sum_{d\mid n,\ d\le Z,\ d\text{ odd squarefree}}a_d\right)^2 .
 \end{split}                                                         \tag{3}
\]
Products in b are over primes. Here \(Z<q\); at \(r=0\), \(Z=1\) and \(U_q=1\). The support of the square is \(e\le Z^2\).

In either case write \(U_q(n)=\sum_{e\mid n}u_q(e)\); \(u_q(1)=1\), all supported e are odd squarefree with factors \(<q\), \(qe\le\sqrt X\), and \(|u_q(e)|\le3^{\omega(e)}\). For n odd and \(p=P^-(n)\) put
\[
 A_k^\square(n)=1-\sum_{\substack{q\mid n,\ q\le\sqrt X\\q\text{ prime}}}U_q(n),
 \qquad N_k^\square(n)=\sum_{\substack{q\mid n,\ p<q\le\sqrt X\\q\text{ prime}}}U_q(n).
\]
On any composite with \(p\le\sqrt X\), \(U_p(n)=1\), so \(A_k^\square=-N_k^\square\) exactly. On a prime the value is 1. The only other rows are semiprimes with both factors \(>\sqrt X\), receiving 1; their total price is \(O(1/L)\) by [L4 §3](three.md). Distinct primes are counted once even on powers.

## 2. Transfer to the actual finite-order test

Write \(A_k^\square=\sum_{d\mid n}\xi(d)\) with \(\xi(1)=1,\ \xi(qe)=-u_q(e)\) for squarefree products grouped by greatest prime q, and all unassigned coefficients zero. Use exactly [R97g](../lead/recursive.md)'s \(\delta=\delta_X\to0,\ D=X^{1/2-\delta},\mathcal D,C_d,c_{d,j},h_d\) and [L7 (2)](sloping.md)'s recursion, replacing \(\mu(d)\alpha_y(d)\) by \(\xi(d)\). Denote its new centered sum by \(M_k^\square\). The coefficients \(\xi\) are fixed on the dyad; they are not computed anew as n moves.

Here is the check needed to apply the absolute estimates (4) of L7. For any squarefree \(j\ell\le D\) with at most k prime factors and \(\ell\) prime, putting \(v=\log_X\ell\), we have
\[
       |\xi(j)+\xi(j\ell)|\ll_k\min(1,v/h_{j\ell}).                     \tag{4}
\]
If \(\ell\) is not the greatest, call the greatest prime q. In the group case the two coefficients cancel unless \(\ell>Z\) or its group would exceed its cap. Either requires \(v\gg_k r\), since an overflow among at most k factors requires a bounded group index. If \(\ell\) is the greatest, the estimate is automatic at \(v\ge1/4\); at sufficiently small \(v\) depending only on k, all involved smaller primes are in groups beyond index k, so both coefficients coincide with Möbius coefficients. This includes the singleton. In the square case and \(\ell<q\), put \(j=qe\). Write \(a_b=0\) off the cutoff. Then
\[
 u_q(e)+u_q(e\ell)=
       \sum_{[a,b]_{\rm lcm}=e}(a_a+a_{a\ell})(a_b+a_{b\ell}).
\]
By the harmonic estimate of L5 and [R97g (7)–(8)](../lead/recursive.md), uniformly on the indicated bounded orders,
\(a_b=\mu(b)(1-\log_Z b)_++O_k(1/\log Z)\)
for odd squarefree b (use the zero extension when \(b>Z\)); \(\log Z\gg\delta L\) here. Each parenthesis is \(O_k(\min(1,v/r))\) since \(\log\ell\ge1\), and \(r\ge h_{j\ell}\). This proves (4). The same pairing of the inner divisors in (3) gives
\(U_q(n)\ll_k\min(1,(\log_X p)/r)^2\)
whenever \(p<q\) and \(\Omega(n)\le k+1\), interpreting it trivially if \(\log Z\le1\). For the group case a nonzero \(U_q\) with \(p<q\) requires \(\log_Xp\gg_k r\): either p exceeds Z or its group count must exceed its cap.

Apply L7 (3) with \(\mu(j)f_y(j)-\xi(j)\) in its first sum, using (4) for the small-prime pairing. The R97g (9) bound follows, so the absolute and signed transfer of [L7 (4)](sloping.md) holds unchanged, with \(O_k((1+\log(1/\delta))^k)\) absolute price. As there the low rows outside the edge \(D<b\le\sqrt{2X},\,b\mid n\) collapse exactly to \(A_k^\square\). On the edge \(F-M_k^\square\) has price \(o(1)\) by R97g §4. To see that \(N_k^\square\) also does, first keep \(v_p=\log_X p\ge\epsilon\) fixed away from zero; the same two-large-prime count gives \(O_{k,\epsilon}(\delta)\). For the remaining tiny p, q must be in the square branch for small enough \(\epsilon\). Even without any edge restriction its price is at most
\[
       \ll_k \sum_{v_p<\epsilon}\frac{v_p}{p}
                       (1+\log(1/v_p))^{k-2}+o(1).                    \tag{5}
\]
Indeed q in a strip of r-width \(t\ge1/L\) near \(y\ge1/4\) costs \(O_k(t)\) times the reciprocal weights of the remaining factors other than q and a large prime of \(n/q\), exactly as in [R97g §4](../lead/recursive.md) (here \(q\ge X^{1/4}\) itself is the first large prime). The small p is not either large prime. Use \(t=v_p\) near zero and \(t=2^i v_p\) on successive dyadic strips in r; the squared bound on \(U_q\) gives a total \(O_k(v_p)\). Large repetitions are negligible and the remaining prime factors have exponents at least \(v_p\). This proves (5), tending to zero in limsup as \(\epsilon\downarrow0\). Thus (1) follows as in L7. In particular (5) allows passage from compact r to \(r=0\) at fixed k for the **low-order** sum: with \(v_p\ge\epsilon\), a shrinking q strip about \(\sqrt X\) costs \(o_\epsilon(1)\) in the iterated limit.

## 3. Compute the full cost in the main window, before cutting the order

Below \(y<1/4\), the contribution of \(q>p\) is \(O(1)\) uniformly in k in limsup. Here are details to avoid a logarithmic loss. For \(q\ge Z\), \(y\ge1/22\), the full grouped upper weight has model mean \(O(1/\log Z)\) by the proof of L6 §1 (even with first cap 2), uniformly. For \(q<Z\), the product with q least contributes nothing to \(N_k^\square\). Thus we bound \(U_q-1_{q=p}\) on q-divisible rows by the nonnegative error polynomial E of L6 §1 for the same groups. In this case the groups have no primes until at least index \(J=\lfloor\log_2(r/(10y))\rfloor\). Their no-hit model product is \(O(1/\log q)\), and the relative error is at most an absolute constant times
\[
            R_J=\sum_{j\ge J} C^{2j+2}/(2j+2)!
\]
for some absolute C. The omitted empty groups cause no error. In both cases the expanded modulus qe has exponent \(\le y+.8r\le.45\), q is uniquely its largest prime, coefficients cost \(O(1+\log\log X)\), and ordinary BV as in L6 §2 pays \(o(H)\) total before normalization. The upper model sums are bounded: for \(q\ge Z\) use \(r\ge1/4\) and \(y\ge1/22\); for \(q<Z\) sum \(O(R_J/(y\phi(q)))\) over bands \(y\asymp2^{-J}\), using \(\sum_q1/\phi(q)\ll1\) on each band by the reciprocal-prime estimate. The resulting \(\sum_J2^J R_J\) is finite. No claim that the entire uncut rough sequence is sparse is being used.

Now take \(1/4\le y\le1/2-e^{-k}\), i.e. \(e^{-k}\le r\le1/4\). Use first the full price \(\sum_q[1_{q\mid n}U_q]\) without a restriction on order or leastness. The independent model on odd primes \(\ell\le Z\) has divisibility probabilities \(g(\ell)=1/(\ell-1)\). As in L5 §1, (3) has model mean \(1/S(Z)\), \(S(Z)=\mathfrak S_2^{-1}\log Z+O(1)\), and \(|a_d|\le1\). All moduli \(qe\) have exponent at most \(1/2-r/k\), with fixed positive margin at fixed k. The original q is largest, and every e has at most \(3^{\omega(e)}\) preimages in the square. Thus the same maximal BV estimate and divisor-weighted Cauchy bound as in L5 §2 give
\[
 \lim_{X\to\infty}\sum_{q\ \rm in\ window}[1_{q\mid n}U_q]
 =\frac1{\sigma}\int_{e^{-k}}^{1/4}\frac{dr}{r(1/2-r)}
 =4k+O(1).                                                         \tag{6}
\]
Indeed the price per q before summation is \(L/(\mathfrak S_2\phi(q)S(Z))\) up to a uniform relative main-term error \(O(1/L)\) and summably small absolute errors. The integral is \((2/\sigma)\log((1/2-e^{-k})/e^{-k})\). Removing q least costs \(O(1)\) by the unmarked rough upper sieve through \(X^{1/4}\) on n with \(n+h\) prime (or two local roots through \(X^{1/1024}\)).

For subsequent compact passage, on this same window the total full price with any prime divisor \(\ell\le X^\epsilon\) in n is \(O_k(\epsilon)\) in limsup, for \(0<\epsilon<e^{-k}/(2k)\). To see this apply BV **also** to the expanded moduli \(q[e,\ell]_{\rm lcm}\), still below the square-root level by a fixed margin for fixed k, with at most a further \(\tau\) loss. For example the Cauchy estimate with \(\tau^4\) of [R97h §2](../lead/signed-pairs.md) suffices. To evaluate the model let \(I_b\) be the independent divisibility bit at an odd prime b and put \(V_b=(I_b-g(b))/(1-g(b))\). Then \(\mathbb EV_b=0,\ \mathbb EV_b^2=1/(b-2)\). The square root polynomial before squaring in (3) equals
\[
         \frac1{S(Z)}\sum_{d\le Z,\ d\ {\rm odd\ squarefree}}\prod_{b\mid d}(-V_b).
\]
This follows by expanding and recovering \(a_d\) exactly using \(g(b)/(1-g(b))=1/(b-2)\). At \(I_\ell=1\), \(V_\ell=1\), so d and \(d\ell\) cancel for \(\ell\nmid d,\ d\le Z/\ell\). By orthogonality
\[
    \mathbb E(I_\ell U_q)\le
        g(\ell)\frac{S(Z)-S(Z/\ell)}{S(Z)^2}
      \ll g(\ell)\frac{\log\ell}{(\log Z)^2}.                        \tag{7}
\]
Sum over \(\ell\le X^\epsilon\) and use \(\sum g(\ell)\log\ell\ll\epsilon L\), then the same q sum as (6). This proves the compact reduction even though the unrestricted square weight does not have a fixed bound in the order. For \(0<r<e^{-k}\) we need only the low-order upper bound; there (5) already permits the same reduction with a vanishing, possibly k-dependent, error.

## 4. The uniform weighted order estimate

Fix \(q\ge X^{1/4}\). After the compact reductions we may first work with \(r\ge\epsilon'>0\), every other prime of n above \(X^\epsilon\), and ignore repetitions. Indeed all orders are then bounded depending only on \(\epsilon\) and the square coefficients are bounded, while repetitions have negligible count. Write \(j=\Omega(n/q)\ge1\), \(t_i=\log_X p_i\) for these other primes, \(s=1-y=1/2+r\), \(A=\sigma r\). By (3) and the harmonic estimate used in §2, \(U_q\) tends uniformly on these compact pieces to
\[
      \left|\sum_{S\subseteq[j]}(-1)^{|S|}
                    (1-t_S/A)_+\right|^2,\qquad t_S=\sum_{i\in S}t_i .
\]
With q as the free prime in the two-root upper estimate of [L8 §1](sloping-price.md), the limiting upper price in \(dy\) is bounded by an **absolute** constant times the sum of the following integrals over the orders in question:
\[
 J_j(s,A,\epsilon)=\frac1{s(j-1)!}
       \int_{\substack{t_1,\ldots,t_{j-1}\ge\epsilon\\
                         t_j=s-\sum_{i<j}t_i\ge\epsilon}}
       \left|\sum_{S\subseteq[j]}(-1)^{|S|}(1-t_S/A)_+\right|^2
                               \prod_{i<j}\frac{dt_i}{t_i}.            \tag{8}
\]
Here there is no separate least-prime label p; only q is distinguished. Drop its nonleast constraint for the upper bound. As in L8, for each fixed complementary product m the allowed q range differs in log-X coordinates from \(1-\log_Xm\) by \(O(1/L)\). Thus the nonnegative limiting weight, continuous on the compact piece, can be bounded by its supremum over that vanishing interval before taking the ordinary reciprocal-prime limit. The symmetric greatest-dimension integral acquires \(1/(s(j-1)!)\) by \(s=\sum_i t_i\), not \(1/(s j!)\). This uses fixed compact parameters to pass to the limit; only the **next** bound must be uniform.

For \(3/4\le z\le5/4\), we claim
\[
              \sum_{j\ge1}z^{j-1}J_j(s,A,\epsilon)\ll r^{-z}.         \tag{9}
\]
To prove this, split the sum inside the square into subsets omitting or containing j, using \(|u-v|^2\le2(|u|^2+|v|^2)\). Among the other \(j-1\) variables call \(t_i\le A\) active. Inactive variables cannot occur in any nonzero chosen subset in either part. Write \(f(u)=(1-|u|)_+\). The first part is the alternating difference of \(f\) on active variables \(t_i/A\) with center 0. In the second part complement **only the active subset**: up to a common sign it is the same difference with center \((s-\sum_{\rm inactive}t_i)/A\). Indeed
\(t_j+t_S=s-\sum_{\rm inactive}t_i-\sum_{\rm active\setminus S}t_i\ge0\)
on the original domain. Now extend each of the two *squared differences* to the independent box \(\epsilon\le t_i\le1\) using these tents. The enlarged integral is an upper bound. For inactive coordinates the total exponential generating weight is at most \(A^{-z}\), since their reciprocal mass is at most \(\log(1/A)\); this remains true for the second center by the uniform estimate below.

More explicitly fix all inactive coordinates, so the center c of either difference is fixed. Put \(a=\min(1,\epsilon/A)\). The remaining exponential generating integral is
\[
 \sum_{l\ge0}\frac{z^l}{l!}\int_{[a,1]^l}
     \left|\sum_{S\subseteq[l]}(-1)^{|S|} f(c-x_S)\right|^2
                           \prod_{i\le l}\frac{dx_i}{x_i}.
\]
It is \(O(1)\) uniformly in c and \(0<a\le1\). Indeed the Fourier transform of the tent is \(O((1+|u|)^{-2})\), by writing it as a convolution of unit interval indicators. Use frequencies u,v in radians. Fourier-invert both factors and perform the exponential sum **before** taking absolute values. For each \(a>0\) this is legitimate by the two integrable transforms and \(\prod |1-e^{iux_i}|\le2^l\). The modulus of the resulting exponential is
\[
  \exp\big(z\{L_a(u)+L_a(v)-L_a(u-v)\}\big),\qquad
  L_a(u)=\int_a^1(1-\cos(ux))\frac{dx}{x}.
\]
Uniformly \(L_a(u)=\log\min(1+|u|,1/a)+O(1)\), by splitting at \(1/|u|\) and integrating the oscillatory tail by parts. The exponential is consequently
\(\ll ((1+|u|)(1+|v|)/(1+|u-v|))^z\):
the cap creates at most a constant factor because
\(\max(1,a(1+|u-v|))\le2\max(1,a(1+|u|))\max(1,a(1+|v|))\).
The final majorant
\[
 \frac{(1+|u|)^{z-2}(1+|v|)^{z-2}}{(1+|u-v|)^z}
\]
is uniformly integrable in the stated range. If \(|v|<|u|/2\), use \((1+|u|)^{-2}(1+|v|)^{-3/4}\), and interchange the variables on the other separated side. At comparable dyadic sizes T the integral is \(O(T^{2z-3}\int_0^{4T}(1+w)^{-z}dw)=O(T^{-1/4})\) for \(T\ge1\). This proves (9), since \(s\ge1/2\) and \(\sigma\ge3/8\). In particular no factor \(C^j\) has been inserted by the two-root argument.

## 5. Cutting at the actual order k

For \(k\ge16\), on the window of (6) the missing high orders have \(j\ge k+1\). Apply (9) with \(z=1+1/\sqrt k\) to majorize their total by
\[
        \ll z^{-k}\int_{e^{-k}}^{1/4} r^{-z}\,dr\ll\sqrt k .
\]
For \(0<r<e^{-k}\) only the low orders \(j\le k\) are needed; take \(z=1-1/\sqrt k\) to get
\[
        \ll z^{-(k-1)}\int_0^{e^{-k}} r^{-z}\,dr\ll\sqrt k .
\]
Both estimates follow from \(\log(1\pm k^{-1/2})=\pm k^{-1/2}+O(k^{-1})\). First let X tend to infinity for fixed k and compact cutoffs; then use (7), (5) and the compact q-strip estimates to remove the cutoffs. Combining these bounds with (6) and the bounded cost of \(y<1/4\) proves (2) for \(D_k^\square\); apply (1) and the classical \(B_X=O(1)\) upper bound for its companion.

This reduces the leading loss from \(2e^{-\gamma}k^2\) in L8 to \(4k\) on a **different** test. Neither estimate controls the signed difference at unit scale. The main-window cost also exhibits a local obstruction: among square weights with the same permitted divisors and unit coefficient, (3) has least independent-model mean. Indeed the orthogonal products used in (7), with norms squared b(d), show by Cauchy that evaluation at all bits zero is at most \(S(Z)^{1/2}\) times the model \(L^2\) norm of the polynomial before squaring (each product then equals b(d)). Equality holds in (3). This does not rule out non-square tests, cross-row compensation, or stronger distribution on a different range.

[sloping_square97.py](sloping_square97.py) checks the finite recursions, the conditioned identity behind (7), and the active-complement split of (8). These are algebra checks, not a measurement of the asymptotic constant.
