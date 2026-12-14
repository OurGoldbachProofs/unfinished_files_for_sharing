# R97s · A true-prime hyperbola with two visible factors and one composite edge

**Result and limits.** The output is a prime at one fixed shift, not a linear combination of proxies. We can expose both the entire small-prime-power part s and *any* short divisor t of the remaining integer, and take absolute discrepancies before summing over either. At the sharp cutoff the remaining error is on the H scale, not smaller. On just this error we can switch from the prime output to a specified composite output. No estimate for the resulting signed composite correlation is asserted.

Related comparisons, with different sampling or scope: [Ford, Poisson Approximation of prime divisors of shifted primes](https://arxiv.org/abs/2408.03803), [LD32](../../round95/long-divisors/coarse.md), [LD54](../long-divisors/complete-marks.md). The primary distribution input below is [Maynard I, v2 Thm 1.1, p.3](https://arxiv.org/pdf/2006.06572v2#page=3), including its absolute values. Only §5 requires the two proxy inputs in [LD53](../long-divisors/packet-wall.md). No priority or formal verification claim.

## 1. The two records

Throughout take one fixed \(h=2\) or \(-2\), \(L=\log X\), \(\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\), \(H=\mathfrak S X/L^2\), \(P=1_{\mathbb P}\). Write
\[
 \langle W,f\rangle=\frac L X\sum_{X<n\le2X,\ n\ {\rm odd}} W(n)f(n+h),
 \qquad [W]_f=\frac L{\mathfrak S}\langle W,f\rangle .
\]
Use \(\tau\) for the number of divisors, \(\omega\) for distinct prime factors, \(\Omega\) with multiplicity. Take a sufficiently small fixed \(c>0\), \(Y=X^c\), and let \(S(n)=\prod_{p\le Y}p^{v_p(n)}\), where \(v_p\) is the integer valuation. In every displayed double limit X goes first. Let
\[
 \begin{gathered}
  P^+(s)\le Y,\quad s\ {\rm odd},\quad b=\log_Xs\le\xi=1/24,\qquad
  P^-(t)>Y,\quad y=\log_Xt\le(1-b)/2,\quad r=(1-b)/2-y,\\
  \chi=.002,\quad v=\max(\{0\}\cup\{\log_Xp:p\mid t,\ p\le X^\chi\}),
  \qquad d_*=r+v/2,\\
  V_s=\prod_{2<p\le Y}\left(1-\frac{\phi(s)}{\phi(sp)}\right),\quad
  \pi(s)=V_s/\phi(s),\qquad
  a_{s,t}=\langle 1_{S(n)=s,\ t\mid n/s},P\rangle .
 \end{gathered}
\]
The lists include 1. The unrestricted law \(\pi\) on odd smooth s is a product: for each odd \(p\le Y\), the tail at \(p^e,\ e\ge1\), is \(1/\phi(p^e)\). At p already dividing s the exclusion probability uses \(1/p\), not \(1/(p-1)\). Repeated factors in t are allowed too.

For any fixed \(A,B>0\) and any nonnegative weights \(g_s\le\tau(s)^B\), we have
\[
 \boxed{\quad
 \sum_s g_s\sum_t e^{d_*/c}
   \left|a_{s,t}-\frac{\pi(s)}{\phi(t)}\right|
 \ll c\sum_s g_s\pi(s)+O_{A,B,c}(L^{-A}).
 \quad}                                                             \tag{1}
\]
Here and below the loose comparison on the first term has an absolute constant unless indicated otherwise; it is independent of c, the record set and the signs. We allow \(g_s\le L^B\tau(s)^B\), or even \(g_s\le 2.1^{\Omega(s)}\), by the cutoff below. One may select any subfamily after seeing the sample; the first charge is **relative to the selected s budget**, not to a selected t budget. For fixed c the model t budget before the exponential weight is of order \(1/c\) per s. Thus the relative unweighted TV price inside each chosen family of s is \(O(c^2)\), apart from the summable log error.

## 2. Proof of the weighted edge estimate

In a record (s,t), write \(n=stk\), and impose \(P^-(k)>Y\). Use odd prime blocks \(Y^{2^{-i-1}}<p\le Y^{2^{-i}}\), \(i\ge0\), omitting empty blocks. On each block use the even Bonferroni polynomial of order \(2(m+i)\) on the number of primes dividing k. Their product \(U_m\ge1_{P^-(k)>Y}\) on odd k, and a nonnegative majorant \(V_m'\) of the difference is the sum over blocks of the next binomial coefficient on that block times the other upper polynomials. These assertions follow by telescoping, using the odd lower cut on one block at a time. The two expansions have coefficients bounded by 1, since the excess block is unique. Their divisors j have \(\log_X j\le(4m+6)c\) by geometric summation. At the independent model probabilities \(\phi(s)/\phi(sp)\), one has
\[
 \mathbf E V_m'\le B_m V_s,\quad
 V_s\le\mathbf E U_m\le(1+B_m)V_s,\qquad B_m\le(C_0/m)^{2m}.
\]
Indeed each block has bounded total intensity by Mertens and a uniformly positive empty probability. The relative charge of its next binomial is at most \(C_1 C_2^{2(m+i)+1}/(2(m+i)+1)!\); take the sum times the exponential of the sum. This uses no assumption about independence on the prime axis.

**A crude bound even at the wall.** Uniformly if \(P^+(s)\le Y,\ P^-(t)>Y,\ st\le X^{.56}\), we have
\[
                   a_{s,t}\ll\pi(s)/\phi(t).                          \tag{2}
\]
Indeed retain odd k, sieve k through Y, and simultaneously sieve \(stk+h\) through \(X^{.01}\), using separate upper polynomials as above with \(m=1\). Their product has at most \(O(X^{.1+10c})\) terms, and the CRT rounding cost is negligible even relative to the proposed bound. Primes dividing st cannot remove an output residue. Other odd primes up to Y remove two distinct residues on k. The independent residue model therefore gives the survival factor
\[
     V_s \prod_{\substack{2<p\le X^{.01}\\p\nmid st}}(1-1/p)
            \ \ll\ \frac1L\,\frac{st}{\phi(st)} V_s .
\]
The upper polynomials cost a bounded multiple of this product: group primes by the common refinement of the two partitions, or condition first on all input-hit indicators. Explicitly, expand each block upper as at most the exact empty indicator plus its next binomial. In each product term mark the excess blocks on both sides. Relative to full survival, removing their empty requirements costs at most a constant per such block (bounded intensity, at most \(2/3\) excluded). Each marked binomial then costs at most \(C^3 C^{2i}/(2i+3)!\) up to absolute exponential factors in i, since distinct marked primes have independent residues, and simultaneous marks on the same prime are impossible. One can bound the per-prime specified cost relative to full survival by \(3/p\). Summing the products is bounded. This proves (2) without any independence assumption between the two sieve polynomials at a shared prime.

**Rows with room.** Put \(a_*=\min(d_*,.001)\). If \(a_*\ge32c\), take \(m=\lfloor a_*/(16c)\rfloor\). Then \(z=(4m+6)c\le a_*/2\). Choose p to be the prime attaining v or 1 if \(v=0\). For each term of the two polynomials use Maynard's ordered slots
\[
                    q_1=sp,\qquad q_2=tj/p .
\]
There is no coprimality requirement between the slots. In particular j can meet s. The modulus is the **product** \(stj\). The main coefficient \(1/\phi(stj)\) gives exactly \(1/\phi(st)\) times the indicated local factors. With \(x=b+v,\ w=y-v+z\) we have
\[
 \begin{split}
 x+2w&=1-2d_*+2z\le1-32c,\\
 12x+7w&=3.5+8.5b+5v-7r+7z<3.88,\\
 20x+19w&=9.5+10.5b+v-19r+19z<9.97 .
 \end{split}
\]
For fixed c, finitely many sufficiently fine boxes in the two exponents preserve strictness at both endpoints \(X+h,2X+h\). Thus absolute discrepancies sum with arbitrary log-power savings. For fixed total modulus l one can recover t by keeping prime factors above Y, then split its complement into s and j in at most \(\tau(l)\) ways. The additional weight \(L^B\tau(s)^B\) is harmless: Cauchy with the estimate at higher log saving and the single-modulus bound \(O(X\tau(l)/l)\) suffices, since fixed divisor moments over \(l\le X\) weighted by \(1/l\) are at most powers of L. Likewise the exponential in (1) is bounded for fixed c. Consequently for these rows the error is bounded in the required summed sense by
\(O(B_m+1/L)\pi(s)/\phi(t)\), with the \(1/L\) from the prime count at the endpoints. More precisely the excess above this bound has weighted sum \(O_{A,B,c}(L^{-A})\); signs can be chosen separately on both tails.

**Two simultaneous losses in the untreated corner.** For \(l\ge0\) put \(D=(l+1)c\). Uniformly in s,
\[
       \sum_{\substack{t\\d_*<D}}\frac1{\phi(t)}
              \ll (l+1)^2 c\qquad(D\le .001).                       \tag{3}
\]
Write \(t=AB\), all factors of A in \((Y,X^{2D}]\), all of B above \(X^\chi\). In fact the band from \(2D\) up to \(\chi\) is absent by the definition of v. The sum over A costs \(O(D/c)\) by the Euler product and Mertens. For \(B>1\), its exponent lies in an interval of width D at fixed A. Keeping all but one of its at most \(1/\chi\) prime factors, the last one costs \(O_\chi(D)\) by Mertens, uniformly in that interval for X sufficiently large at fixed c. For \(B=1\) one needs \(\log_X A>.47\); tilting by \(A^{1/(2DL)}\) costs only a constant times \(D/c\), since
\(\sum_{p\le X^{2D}}(p^{1/(2DL)}-1)/p\ll1\).
The gain \(\exp(-.47/(2D))\ll D\) suffices. If \(D>.001\), the trivial \(O(1/c)\) bound on *all* rough t by the Euler product is enough to retain (3), with a larger constant.

Sum in bands \(lc\le d_*<(l+1)c\). The first 32 bands cost \(O(c)\) by (2),(3). For larger l before the cap on \(a_*\), the series with terms
\(e^{l+1}(l+1)^2B_{\lfloor l/16\rfloor}\)
converges. After the cap,
\(c^{-1}e^{1/c}B_{\lfloor .001/(16c)\rfloor}=o(c)\).
The \(O_c(1/L)\) relative error can be absorbed in c for sufficiently large X. This proves (1) for the divisor-bounded weights.

For \(g_s\le 2.1^{\Omega(s)}\) first truncate at \(L^{B'}\) with \(B'\) sufficiently large. The discarded terms on both sides are \(O_{A,c}(L^{-A})\): for example
\(g_s 1_{g_s>L^{B'}}\le L^{-B'/4}2.1^{5\Omega(s)/4}\).
Apply (2) and the t bound, then the Euler product with \(2.1^{5/4}<3\) on odd s. There is no analogous free disposal of powers of 2 on an even sample.

## 3. A genuine biased law of all small prime powers

Let \(T(n)\) be any one of \(\tau(n),2^{\omega(n)},2^{\Omega(n)}\). On independent odd records lift the ordinary law to
\[
  Z_T=\sum_s T(s)\pi(s),\qquad
  \Pi_T(s)=T(s)\pi(s)/Z_T,\qquad
  \kappa_T=\tfrac12\prod_{p>2}(1-1/p)\mathbf E_{\pi}T(p^{v_p}).
\]
Here and in this display the sums and product expectations use all powers at each eligible prime, **without** a product cutoff; in the infinite product extend the same local law to each odd p. Each infinite factor is \(1+O(p^{-2})\). Thus \(Z_T\sim\kappa_T e^\gamma cL\); for \(2^\omega\) one has \(\kappa_T=1/2\), for \(2^\Omega\) one has \(\kappa_T=\frac12\prod_{p>2}(1+2/(p(p-2)))\). Define
\[
                N_T(s)=\frac1X\sum_{S(n)=s,\ X<n\le2X}P(n+h)T(n).
\]
For any family \(\mathcal B\) of s with \(b\le\xi\), even chosen from the counts, and fixed A,
\[
 \boxed{\quad
 \sum_{s\in\mathcal B}
     |N_T(s)-\kappa_T(1-b+2c)\Pi_T(s)|
         \ll c^2\Pi_T(\mathcal B)+O_{A,c}(L^{-A}).
 \quad}                                                             \tag{4}
\]
In particular the term linear in c must not be dropped for the empty record. A relative log saving requires that the selected probability not be smaller than every inverse log power. No claim is made here for a prescribed individual integer n.

Indeed, away from \(p^2\mid n,\ p>Y\), all three choices on \(n/s\) agree with \(\tau(n/s)\). The exceptional rows cost \(O_{A,c}(L^{-A})\) using \(\#\{n:\exists p>Y,\ p^2\mid n\}\ll X/Y\), Hölder with the \(5/4\)-moment on odd n as in §2 and \(T(n)\le 2^{\Omega(n)}\). Pair divisors of \(n/s\) by complementation. Twice the short t sum up to \((X/s)^{1/2}\) suffices, apart from those with \(t\in[(X/s)^{1/2},(2X/s)^{1/2}]\). For these use (2), which also holds in that thin extension. Their harmonic sum is \(o_c(1)\) uniformly in s by fixing all but one of at most \(1/c\) rough prime factors and using Mertens in a bounded-ratio interval. This error is relative to the selected measure and can be made smaller than \(c^2\) in (4). The square endpoint causes no extra term.

For fixed c and \(u=(1-b)/(2c)\), the model sum of \(1/\phi(t)\) over the short rough t tends, uniformly in b, to
\[
    J(u)=1+\sum_{j\ge1}\frac1{j!}
       \int_{\substack{x_i\ge1\\\sum x_i\le u}}\prod_i\frac{dx_i}{x_i}.
\]
This follows by finite prime-product integration; repeated factors and \(1/\phi(t)-1/t\) have vanishing mass, and the limiting cumulative away from zero is continuous. We need
\[
                    J(u)=e^{-\gamma}(u+1)+O(1/u).
\]
For completeness, \(J'(u)=\omega_B(u)\), Buchstab's function: eliminate a coordinate after symmetrizing with \(\sum x_i/u=1\), obtaining \(u J'(u)=J(u-1)\) for \(u>1\). The oscillation of \(\omega_B\) on \([m,m+1]\) contracts by a factor at most \(1/m\) from the preceding interval for integer \(m\ge2\), by
\(v\omega_B(v)=m\omega_B(m)+\int_m^v\omega_B(t-1)dt\).
Hence there is a linear asymptote with factorially small remainder. Its slope and intercept follow by comparing the first two terms at \(w\downarrow0\) in
\[
 \int_0^\infty e^{-wu} J(u)\,du
   =w^{-1}\exp\!\left(\int_w^\infty e^{-t}dt/t\right)
   =e^{-\gamma}w^{-2}(1+w+O(w^2)).
\]
This also explains the \(+2c\). Apply (1) with \(g_s=T(s)1_{s\in\mathcal B}\), multiply by \(2/L\) and use \(Z_T\) above.

### Tail strong enough for rare real tilts

Here is a useful uniform bound. Write
\(T_z(n)=z^{\Omega(n)}\) or \(z^{\omega(n)}\), and allow also \(T_2=\tau\) in this paragraph. For real \(1.999\le z\le2.001\),
\[
 \frac1X\sum_{b(S(n))>\xi} P(n+h) T_z(n)
                \ll e^{-a/c} L^{z-2}                               \tag{5}
\]
with some absolute \(a>0\), for sufficiently large X at fixed c. Also under the tilted model with density proportional to \(T_z(s)\pi(s)\), the probability of this tail is \(O(e^{-a/c})\) and the mean b is \(O(c)\). The model bounds are immediate by exponential tilting at \(1/(4c)\) and Mertens, using \(2.001 e^{1/4}<3\).

For the actual estimate halve c repeatedly to \(\sigma\) until for the first time the record \(s=S_{\le X^\sigma}(n)\) has exponent \(\le\xi\). Use odd primes only, and set \(Y'=X^\sigma\); necessarily \(Y'\ge\sqrt3\). For this paragraph alone \(\pi_\sigma\) denotes the corresponding law. Two elementary bounds used uniformly down to this endpoint are
\[
 \sum_{s'}T_z(s')\pi_\sigma(s') e^{\log_X s'/(4\sigma)}
       \ll(\sigma L)^{z-1},\qquad
 \sum_{\substack{d:\ P^-(d)>Y'\\P^+(d)\le (Y')^2,\ \Omega(d)=l}}
                      \frac{2^{\Omega(d)}}{\phi(d)}\ll (4/3)^{-l}.
\]
The first follows from the Euler product, with extra first-order cost bounded by a constant times \(\sum_{p\le Y'}(\log p)/(p\log Y')\); the local higher powers converge uniformly. For the second, insert \((4/3)^{\Omega(d)}\) and use Mertens on the single band, retaining all powers.

If \(\log_Xs>\xi/2\), set \(d=1\). Otherwise there are at least \(l=\lceil\xi/(4\sigma)\rceil\) prime factors with multiplicity in the next band; take any l of them to form d and sum over all such d for an upper bound. Thus \(sd\le X^{\xi+\xi/2+2\sigma}\). Write \(n=sdm\) and \(P^-(m)>Y'\). In either case
\[
 T_z(n)\le T_z(s)\exp(.0011/\sigma)\,2^{\Omega(dm)}
\]
for sufficiently large X, since \(\Omega(dm)\le \log_X(2X)/\sigma\). To keep (5) uniform we cannot drop large repeated prime factors for free at very small \(\sigma\). Use the identity
\[
  2^{\Omega(m)}=\sum_{e\mid m} a(e)\tau(m/e),
 \qquad \sum_{i\ge0}a(p^i)x^i=\frac{(1-x)^2}{1-2x}
       =1+\frac{x^2}{1-2x}.
\]
Discard \(n/\operatorname{rad}(n)>X^{.01}\) once at the outset, with a power saving by weighting \(2.001^{\Omega(n)}\) by \((n/\operatorname{rad}(n))^{.1}\) and summing over odd integers by the Euler upper bound. Hence \(a(e)\ne0\) forces \(e\le X^{.02}\), since e is squarefull. The sum of \(a(e)/\phi(e)\) over odd e is bounded.

Expand \(\tau(m/e)\) by twice the short half (an upper bound), with factor \(t\le\sqrt{2X/(sde)}\); the new known product \(sdet\le X^{.56}\). Apply (2) with \(\sigma\) in place of c and rough factor det. The proof of (2) is uniform here: the upper polynomials still have bounded relative cost even when the input prime partition is empty. Use \(\phi(det)\ge\phi(d)\phi(e)\phi(t)\) and \(\sum_{P^-(t)>Y',t\le X}1/\phi(t)\ll1/\sigma\). Thus for a given \(\sigma\) the normalized contribution, apart from the initial discard, is
\[
 \ll \frac{(\sigma L)^{z-1}}{\sigma L}
       e^{.0011/\sigma}
       \big\{e^{-\xi/(8\sigma)}+(4/3)^{-\xi/(4\sigma)}\big\}.
\]
Both exponents beat .0011. The dyadic sum gives (5). The same argument at z=2 dominates \(\tau\).

## 4. A complex band centred at 2 on actual shifted primes

In particular, for **any** \(z=z_X\to 2\) in the complex plane,
\[
 \boxed{\quad
 \frac1X\sum_{X<n\le2X}P(n+h)z^{\Omega(n)}
   =\kappa_{2^\Omega} L^{z-2}+o(L^{|z|-2}) .
 \quad}                                                              \tag{6}
\]
Use the real logarithm of L in the power. The analogous formula holds for distinct factors with \(\kappa_{2^\omega}\). The error is relative to the main term when \((|z|-\Re z)\log L=O(1)\); no such relative claim is made in the rest of the band. The limit at 2 for \(\tau\) instead is \(\kappa_\tau\). These are *not* evaluations at a fixed nonreal contraction like the one in [R97q](contract.md).

To see this, at fixed c, on \(b\le\xi\) replace \(z^{\Omega(n/s)}\) by \(2^{\Omega(n/s)}\) at uniform relative absolute cost \(O_c(|2-z|)\), since the exponent there is \(\le 2/c\); use the same rule for \(\omega\). Now apply the proof of (4) with \(T_z(s)\) on the s side only, taking \(g_s=T_{|z|}(s)\) in the error estimate. The repeated rough factors remain negligible by the same \(5/4\) moment. With (5) and the model mean-b bound this gives
\[
 \frac{e^{-\gamma}}{cL}\sum_s\pi(s)T_z(s)
       + O\big((c+o_{X;c}(1))c^{|z|-2}L^{|z|-2}\big)
\]
for the left side of (6), with an additional \(O(e^{-a/c}L^{|z|-2})\) allowed. In the main term use the Euler product of the independent model. Removing \((1-1/p)^{1-z}\) at each odd prime leaves factors \(1+O(1/p^2)\) uniformly near 2. By Mertens this gives
\[
 \sum_s\pi(s)T_z(s)
 = (e^\gamma c L/2)^{z-1}
   \left(\prod_{p>2}(1-1/p)^{z-1}
                 \mathbf E_\pi T_z(p^{v_p})+o_{X;c}(1)\right).
\]
First let X grow at fixed c, then make c arbitrarily small. In particular one obtains the standard Gaussian for \((\Omega(n)-2\log L)/\sqrt{2\log L}\) in the probability measure proportional to \(2^{\Omega(n)}P(n+h)\), and similarly with \(\omega\); take \(z=2\exp(iu/\sqrt{2\log L})\). This does not resolve individual parity classes.

## 5. A sharper reduction of the signed edge, including the endpoint exponent 0

Use \(s=1\), and put
\[
 A_\alpha(n)=\sum_{t\mid n,\ t\le\sqrt X}\mu(t)(1-2\log_Xt)^\alpha,
 \quad
 G_\alpha(c,X)=[1_{P^-(n)>Y}A_\alpha(n)]_P,\qquad \alpha\ge0 ,
\]
with \(0^0=1\). One may instead take \(\log_n t\) and cutoff \(\sqrt n\): the additional strip has vanishing rough harmonic mass as in §3, and for \(\alpha>0\) the power is uniformly continuous. Set \(U_c=1/(2c)\) and let \(\rho\) be Dickman's function, zero on the negative axis and 1 at zero. Equation (1) gives
\[
 \limsup_X\left|G_\alpha(c,X)-
   \frac{e^{-\gamma}}{c}\int_{[0,U_c]}(1-u/U_c)^\alpha\,d\rho(u)\right|
          \ll_\alpha c^\alpha .                                      \tag{7}
\]
Indeed bound \((2r)^\alpha\) by \(C_\alpha c^\alpha e^{d_*/c}\), and use \(L V_1/\mathfrak S\sim e^{-\gamma}/c\). In the model, the short-divisor computation of J in §3, now with signs \((-1)^j\), is exactly \(\rho\) because \(u\rho'(u)=-\rho(u-1)\); keep the atom at zero. For every fixed real \(\alpha>0\) the model is
\[
             2\alpha-4\alpha(\alpha-1)c+O_\alpha(c^2)
\]
by integration by parts and the first two Dickman moments \(\int\rho=\int u\rho=e^\gamma\), obtained by the same Laplace series with the sign reversed. The Taylor expansion is used only up to \(U_c/2\); beyond, the integrable endpoint is harmless by \(\rho(u)\le1/\lfloor u\rfloor!\). The second term is not resolved by this error when \(\alpha\le1\). The bound in (7) can use one constant for \(0\le\alpha\le1\). Hence, for example, \(G_{\alpha(c)}=o(1)\) in absolute limsup if \(\alpha(c)\downarrow0\) with \(\alpha(c)\log(1/c)\to\infty\). This is on the rough sample and says nothing of the uncut fractional weight without it.

For \(\alpha=0\) the error in (7) is only \(O(1)\). Here it can be transferred, **with its sign**, to a thin composite edge. Put \(M=\lceil\log(1/c)\rceil\),
\[
 \begin{split}
 \mathcal T&=\{P^-(t)>Y,\ t\le\sqrt X,\quad d_*(1,t)< c M\},\\
 E(n)&=1_{P^-(n)>Y}\sum_{\substack{t\mid n\\t\in\mathcal T}}\mu(t),
 \quad E_0=\frac{L V_1}{\mathfrak S}\sum_{t\in\mathcal T}\frac{\mu(t)}{\phi(t)} .
 \end{split}
\]
Thus \(t>\sqrt X/Y^M\). Every factor of t up to \(X^{.002}\) is below \(Y^{2M}\). In particular the t=1 prime input is absent. For \(m=n+h\), use exactly the LD53 nonnegative outputs:
R marks three distinct primes of ordered exponents \(x<y<z\) with \(x>.22,\ x+y>.57\); D on two distinct primes with smaller exponent \(.22<x\le.43\) is \((x-.22)/.17\), zero otherwise. Write \(\bar R=(1-C)/2,\ \bar D=U-1\) with C,U the LD53 constants. We get
\[
 \boxed{\quad
 G_0(c,X)
 =2\{[E]_R-\bar R E_0\}+O(\sqrt c\,M^{5/2})+o_{X;c}(1)
 =-\{[E]_D-\bar D E_0\}+O(\sqrt c\,M^{5/2})+o_{X;c}(1).
 \quad}                                                             \tag{8}
\]
Both sides on the right use only composite–composite pairs. The full model in (7) is \(e^{-\gamma}\rho(U_c)/c=o(c)\). Outside \(\mathcal T\), (1) bounds the discrepancy by \(O(e^{-M})+o_{X;c}(1)\), since the weight there is at least \(e^M\). Hence \(G_0=[E]_P-E_0+O(c)+o_{X;c}(1)\).

To prove the two replacements, use \(U_M,V'_M\) from §2 on \(k=n/t\), since t is already rough. Take \(\Delta=(4M+6)c,\ \delta=\sqrt{\Delta}\), small enough as c decreases. For the signed sum of upper polynomials the majorant with unsigned coefficients **on the t labels** is nonnegative on all odd n. The error majorant from \(V'_M\) is also nonnegative. Both are divisor packets of level \(X^{.5+\Delta}\); the split into a rough t and small j is unique. The mass of the first, in H units, is at most
\[
      (1+B_M)\frac{L V_1}{\mathfrak S}\sum_{t\in\mathcal T}1/\phi(t)
           \ll M^2
\]
by (3), and the second costs \(O(B_M M^2)\). Apply LD53 (1) to the proxies with these majorants. In passing from the polynomials to the exact event, both absolute proxy values are bounded by \(2\,1_{P^-(m)>X^{.165}}\), whose distribution is [R97r-P (3)](../repository/first.md) (or use nonnegativity of P,D,R and both LD53 identities for the error majorant). The model changes by at most the same factorial cost. The surviving discrepancies are \(O((\delta+B_M) M^2)+o_{X;c}(1)\), proving (8).

### What is still needed

In the sharp sum use the \(\sqrt n\) convention. On squarefree composite n of even order it vanishes by pairing complementary divisors with equal Möbius signs. On prime n it is 1. Rough repeated factors cost \(o_{X;c}(1)\). Thus, putting
\(J_c=[1_{P^-(n)>Y,\ \Omega(n)\ge3\ {\rm odd}} A_0(n)]_P\),
\[
 B_X=2([E]_R-\bar R E_0)-J_c+O(\sqrt c\,M^{5/2})+o_{X;c}(1).
\]
Here the **same** X and c must be used. The unknown \(J_c\) remains a true signed sum; this is not an additional deduction from any other signed budget. Even the estimate \([E]_R=\bar R E_0+o(1)\), not proved here, would still require controlling the odd composite part. This neither yields a twin-prime lower bound nor shows that one cannot obtain it.
