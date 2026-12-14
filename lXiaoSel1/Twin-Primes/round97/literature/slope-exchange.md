# R97-L12 · A true signed exchange across a moving slope (not a surplus)

Use [R97g](../lead/recursive.md), [R97i](../lead/tight.md), [R97j](../lead/volterra.md), [R97k](../lead/bulk.md) and [L10](sloping-large.md). Each shift \(h=+2,-2\) is fixed **separately**. Put \(L=\log X,\ v_d=\log_X d\),
\[
 [f]=\frac1H\sum_{X<n\le2X}1_{\mathbb P}(n+h)f(n),\quad
 H=2\prod_{\ell>2\ {\rm prime}}(1-(\ell-1)^{-2})\,X/L^2.
\]
All X limits are at fixed integer k, then k tends to infinity. The estimate is on the original signed high rows **before** expanding the last order (not the R97k arrow-parent cut).

## 1. Two realizations of the same sharp test

Set \(R=1/50,\ \delta=1000\log L/L,\ \gamma=1\) or \(2-e^{-k}\). Select primes q with \(e^{-2k}\le r=1/2-v_q\le R\). The index set consists of odd \(d>1,\ \Omega(d)\le k\) with
\[
 u_d=\begin{cases}
  1/2-v_d,&d\text{ without a selected prime},\\
  \gamma r-v_e,&d=qe,\ q\text{ selected}
 \end{cases}\qquad u_d\ge\delta .
\]
The second line implies \(v_e<.04\), hence uniqueness of q; multiple selected factors are inadmissible. This set is closed under nontrivial divisors. Use R97g (4)–(7) with \(Z_d=X^{u_d/4}\); in particular \(C_d=(1-(\ell_d-1)1_{\ell_d\mid\cdot})W_d=\sum_{j\mid\cdot}c_{d,j}\), where \(\ell_d\) is the first missing odd prime, at most the \((k+1)\)-st odd prime \(P_k\), and the square in \(W_d\) omits primes dividing \(2d\ell_d\). Put
\[
 f_y(d)=(1-2\log_y d)_+^2,\quad
 \xi(d)=\mu(d)1_{d\le\sqrt X},\quad
 a_d(y)=\mu(d)f_y(d)-\xi(d)-
        \sum_{1<b<d,\ b\mid d}a_b(y)c_{b,d/b},\quad
 M_\gamma=\sum_{d\mid n}a_d(n)C_d(n/d)
\]
(the last sum uses only admissible d). Thus \(\gamma=1\) is exactly the R97g raw correction. Non-squarefree d have zero coefficient. Write \(F=\sum_{b\mid n}\mu(b)f_n(b)\) and \(A=\sum_{b\mid n,b<\sqrt n}\mu(b)\). Then
\[
 \sum_d |[1_{d\mid n}a_d(n)C_d(n/d)]|=o_X(1),\qquad
 [1_{\Omega(n)\le k+1}|F-M_\gamma-A|]=o_X(1).                    \tag{1}
\]

Indeed \(a_d=O_k(1),a'_d=O_k(1/X)\) by recursion, since the sharp term is frozen at X. For the first assertion use R97g §3 without selected primes and L10 §2 with them. On the latter branch retain q as the second modulus, \(ej\) as the first, where \(j\le P_kX^{u_d/2}\) is an expansion factor of C. With \(w'=v_{ej}\le\gamma r-u_d/2+O_k(1/L)\), the three [Maynard I v2 Thm 1.1, p.3](https://arxiv.org/pdf/2006.06572v2#page=3) budgets \(w'+2v_q,\ 12w'+7v_q,\ 20w'+19v_q\) are at most
\(1-e^{-3k},3.84,9.92\), respectively, up to \(o_X(1)\). Each margin is fixed in the X limit. The same proof works on any sublist, with \(O_k(1)\) exterior multipliers or one extra prime \(\ell\le X^\epsilon,\ \epsilon<e^{-3k}/4\) in the lcm. As in L10, partition into dyadic modulus boxes; preimages cost a fixed divisor power, absorbed by Cauchy with arbitrary log saving, and integrate the derivative against common endpoints. No uniformity in k or individual maximum over endpoint times is needed. The two model branches cancel by coprimality at \(\ell_d\).

For the second assertion, every index \(dj\mid n\) produced on a low row is proper (\(v_{dj}<.53\)) so its order is at most k. An unselected d cannot introduce a selected q in j. In the selected case \(v_{ej}\le\gamma r-u_d/2+O_k(1/L)<\gamma r\). Thus the only missed strips in the exact collapse over proper divisors lie in
\[
 X^{1/2-\delta}<b\le\sqrt{2X},\qquad
 b=qE,\quad\gamma r-\delta<v_E\le\gamma r.
\]
These include the change from X to n at the root. For either strip choose a prime in b of exponent \(\gg_k1\) (q in the second case) and a prime of \(n/b\) of exponent \(\gg_k1\). With all other factors fixed, the first has reciprocal sum \(O_k(\delta+1/L)\); use the two-root upper sieve of R97g §4 on the second prime and \(n+h\) to pay \(O_k(1)\) in the normalized reciprocal measure. Repeated occurrences can be dropped as constraints after choosing the two slots. The total cost with bounded coefficients is \(O_k(\delta(1+\log L)^k)=o_X(1)\). Else the recursion gives exactly \(\mu(b)f_n(b)-\xi(b)\) for each b and the b=1 difference is zero. This proves (1). In particular **the full selected signed high-row total is unchanged to \(o_X(1)\)**: subtract (1) for the two versions, and use identity of the unselected rows. No absolute price is asserted for all orders and moving slack.

## 2. What is priced

Let \(U=\prod_{3\le p\le P_k}p\) over primes, \(t=d/(d,U)\) the core of a squarefree row, \(W=k/160,\ m_0=\lfloor k/6\rfloor\). On selected cores write \(t=qE,\ j=\Omega(E),\ u=\gamma r-v_E,\ w=\log(\gamma R/u)\). Let
\[
 P_\gamma(X)=-\!\!\sum_{\substack{d\ {\rm selected}\\j\le m_0,\ w\le W}}
 [1_{d\mid n,\ \Omega(n)\ge k+2}\,a_d(n)C_d(n/d)] .
\]
Write \(N_\gamma\) for the same signed price on *all remaining selected rows*. Thus \(P_\gamma+N_\gamma\) is the selected total in §1. We prove
\[
 \boxed{\limsup_X\left|P_\gamma(X)-
 \left(\frac2\gamma-4\log(25/24)+\frac4{25}\right)\right|
       \ll e^{-k/320}.}                                               \tag{2}
\]
Consequently \(\limsup_X|N_{2-e^{-k}}-N_1-1|\ll e^{-k/320}\). This is an exchange of one unit, **not** a one-unit improvement: the low-order target has not changed, and the complementary rows have exactly the compensating change. Both the cut and the domain use the displayed slope; this does not identify \(N_\gamma\) with either R97k's thin parent statistic or its child statistic.

Here are the arithmetic reductions at fixed k. Denote the window \(j\le m_0,w\le W\) by \(\mathcal I\). Its slack is at least \(b=\gamma R e^{-W}\), so \(r\ge R e^{-W}>e^{-2k}\) for sufficiently large k. As in R97i §3,
\[
 P_\gamma=\sum_{t\in\mathcal I}a_t(X)\,
 [1_{t\mid n,\ \Omega(n)\le k+1,\ \mu^2(n)=1,\ P^-(n)>P_k}W_t(n/t)]
 +o_X(1).                                                           \tag{3}
\]
For clarity the extra sharp discontinuity and order cutoff require the following checks.

* By (1) high rows with a minus sign become the same **low** rows with a plus sign. For \(d=tA', A'\mid U\) on these rows, discard any \(s\mid t\) with \(|v_s-.5|\le(1+2\log U)/L\) (i.e. discard such t). Necessarily q divides s. Fixing the remaining factors, q has reciprocal cost \(O_k(1/L)\) and a prime from the cofactor \(n/d\) is available for the two-root estimate. All such low costs are \(o_X(1)\). Thus the sharp divisibility sum in the collapsed recursion
\[
 a_d(y)=\sum_{c\mid d}(\mu(c)f_y(c)-\xi(c))
                -\sum_{1<c<d,\ c\mid d}a_c(y) C_c(d/c)
\]
pairs exactly at any fixed prime dividing \(A'\). Every ancestor's slack is at least \(b/2\) for large X. Hence R97i (6) applies with precisely its induction: for the prefix \(A'=\ell'_1\cdots\ell'_i\) of consecutive odd primes, the coefficient is \(a_t(X)\prod_{l\le i}(\ell'_l-2)+O_k(1/L)\); for other \(A'\) it is \(O_k(1/L)\). The C factors kill any fixed prime not among the prefix and its next trigger up to \(O_k(1/L)\), by paired coefficients of the inner square. When a fixed prime is present the only surviving possibilities are two adjacent prefixes, and they cancel, including if the fixed primes are repeated. All required \(tA'\mid n\) are proper and have order at most k here, so no missing last arrow occurs. Terms \(O_k(1/L)\) cost \(o_X(1)\) by the two-root bound on a cofactor prime.
* To justify removal of repeats and passage to compact cuts, on \(t=qE\) itself and \(p\mid E\) the same collapsed recursion and R97g (8) imply
\[
 |a_t(y)|\ll_k v_p+\sum_{s\mid t}1_{|v_s-1/2|\le v_p}.
\]
Indeed pair at p in the source and induct on subcores; when p is absent in the parent it occurs in the square. Each exceptional s contains q. Taking p the least non-trigger prime in n with \(v_p\le\epsilon\), use this bound if \(p\mid t\), and the paired square \(O_k(v_p^2)\) otherwise. The former indicator after fixing the other t-primes costs \(O_k(v_p+1/L)\ll_k v_p\) on q. Again take a large cofactor prime as free two-root axis; for sufficiently small \(\epsilon\) this is not p. By the estimate at R97i §2 the limsup loss is \(O_k(\epsilon(1+\log(1/\epsilon))^k)\). With every prime \(>X^\epsilon\), repeats cost \(o_X(1)\) by integer counting, proving (3).
* On this window let \(G_t=[1_{t\mid n,\,3\nmid n}W_t(n/t)]\). R97j (11)–(12) apply, replacing BV for selected moduli by §1:
\[
 G_t\ \rightsquigarrow\
 \frac4{u\phi(t)}\prod_{p\mid t}\frac{p-1}{p-2}.
\]
This denotes replacement with total absolute error \(o_X(1)\) weighted by \(|a_t(X)|\), not individual asymptotics. The t-prime estimate just proved also bounds \(\sum |a_t(X)|/\phi(t)\ll_k1\) and permits removing any tiny t-prime here. For the remaining t, the conditional square estimate of R97j §4, at \(3<\ell\le X^\epsilon,\ \epsilon<\min(e^{-3k}/4,b/8)\), costs \(O_k(\log\ell/((\ell-1)L^2))\) in its divisibility model. The extra prime in the lcm is allowed by §1. This removes tiny cofactor primes for \(O_k(\epsilon)\) in the weighted limsup; repeats on the compact cut again cost \(o_X(1)\). We estimate the difference between the full \(G_t\) and the low complement in (3) in §5, **not** by assuming a factorization law for \(n/t\).

## 3. A forced Volterra equation with a sharp moving source

Use R97j's slices \(d\mu_j^s\) on positive coordinates summing to s, eliminating the last with density \(1/(j!\prod_i y_i)\). Let \(y_S=\sum_{i\in S}y_i\), \(y[S]=(y_i)_{i\in S}\),
\(\Delta_y f(0)=\sum_S(-1)^{|S|}f(y_S)\), and
\(\mathcal W_A(y)=|\Delta_y(1-\cdot/A)_+(0)|^2\), meaning the squared difference of the linear tent. On a core qE with j smaller exponents y, the limiting coefficient is
\[
 \begin{split}
 H_r(x)&=1_{x\le r}-4(r-x)_+^2,\qquad b_0(r)=1-4r^2,\\
 b_j(r,y)&=\Delta_y H_r(0)
 -\sum_{S\subsetneq[j]} b_{|S|}(r,y[S])\,
       \mathcal W_{(\gamma r-y_S)/4}(y[S^c]) .                         \tag{4}
 \end{split}
\]
Indeed in the collapsed recursion the parents missing q have the **same** C on the remaining complementary factors whether q is inserted or not: q exceeds every possible square radius and is not a trigger. Hence precisely the ordinary (q-free) source cancels by the same recursion on E (zero for \(E=1\)); the remaining q-source has the displayed sign. R97g (7) gives (4) by induction on each compact cut. The only sharp surfaces have zero reciprocal measure.

For \(u=\gamma R e^{-w}\) let
\[
 A_0(w)=\frac{b_0(u/\gamma)}{\gamma(1/2-u/\gamma)}
       =\frac{2+4u/\gamma}{\gamma},\qquad
 A_j(w)=\int_{u/\gamma}^{R}\frac{dr}{1/2-r}
              \int b_j(r,y)\,d\mu_j^{\gamma r-u}(y)\quad(j>0).
\]
Define \(E_j,G_j,D_j\) by replacing \(b_j\) with \(|b_j|,\Delta_y H_r(0),|\Delta_y H_r(0)|\) respectively (all coincide for \(j=0\)). Continue these definitions to all \(w\ge0\) formally, without using the arithmetic for \(w>W\). Disintegration, as in R97j (7), gives
\[
 A_j=G_j-\sum_{l=1}^j A_{j-l}*\kappa_l,\qquad
 E_j\le D_j+\sum_{l=1}^j E_{j-l}*\kappa_l,\qquad
 \kappa_l(v)=\int\mathcal W_{1/4}\,d\mu_l^{1-e^{-v}} .                  \tag{5}
\]
Here \(*\) is convolution on the positive half-line. For removed total s the previous slack is \(u'=u+s\) and scaling the l-slice costs \(1/u'\); \(ds/u'=d\log u'\). If the remaining list is empty, \(u'=\gamma r\) supplies the \(1/\gamma\) in \(A_0\). Choosing the removed subset splits the factorials. By §2 and reciprocal-prime convergence on compact cuts,
\[
              \sum_{t\in\mathcal I}a_t(X)G_t
              \longrightarrow 4\int_0^W\sum_{j\le m_0}A_j(w)\,dw .     \tag{6}
\]
The factor is \(4/u\), not \(4/(u(1-v_t))\); the Jacobian is \(|du|=u\,dw\).

Here are absolute bounds ensuring the stated disintegrations and controlling the arithmetic truncation:
\[
 D_j(w)\ll 2^j(1+w+\log(j+1)),\quad
 \int_0^\infty e^{-13w/2}\sum_{j\ge0}(2/5)^jE_j(w)\,dw\ll1.             \tag{7}
\]
For the first, integrate out r instead, so \(r=(u+\sum y_i)/\gamma\) with measure \((\gamma(1/2-r)j!)^{-1}\prod dy_i/y_i\). Pair at the minimum coordinate m. The smooth difference costs \(O(2^j m)\), integrable by
\(\int_0^a\log^{j-1}(a/x)dx/(j-1)!=a\).
For \(\gamma=1\) the sharp difference is zero for \(j\ge1\). Otherwise \(\gamma-1\ge1/2\); for \(j=1\) the sharp cost is \(O(1+w)\). For \(j\ge2\), a surviving pair requires
\[
               |\gamma y_S-\sum y_i-u|\le \gamma m
\]
for some subset S missing the minimum. The coefficient of the largest coordinate M is \(-1\) or \(\gamma-1\); it is restricted to length at most \(8m\). Also \(\sum y_i>r\) forces \(M\ge u/j\). On a dyad \(T<M\le2T\), first pay \(8m/T\) for its reciprocal integral. The \(j-2\) middle coordinates cost \(\log^{j-2}(2T/m)\), the ordered choice of min and max changes \(1/j!\) to \(1/(j-2)!\), and integration in m costs \(O(1)\) per subset and dyad. This proves the first bound. The second follows from positive iteration of (5) and [R97k (5)](../lead/bulk.md), namely
\[
 \int_0^\infty e^{-13w/2}\sum_{l\ge1}(4/3)^l\kappa_l(w)\,dw<1088/1089.
\]

## 4. Signed cancellation at a moving step

We need a larger radius **after** integration, not the absolute estimate (7). For \(s>0\) and \(f\in C^1[0,s]\), as Taylor coefficients at \(z=0\),
\[
 \sum_{j\ge1}z^j\int\Delta_y f(0)\,d\mu_j^s(y)
   =-\frac{\sin\pi z}{\pi}\int_0^1 f'(sv)
            \left(\frac{1-v}{v}\right)^z dv .                        \tag{8}
\]
For \(f(x)=e^{-a x}\) integrate the left over s against \(e^{-p s}\), \(a,p>0\). The result is \((1+a/p)^z-1\) by the exponential series and the integral of \((1-e^{-ay})e^{-p y}/y\). Extracting the nth monomial, \(n\ge1\), and using homogeneity, the slice polynomial is \((-1)^n n\binom zn s^{n-1}\). The Euler beta integral on the right gives the same polynomial; constants vanish. Coefficient comparisons at fixed n are legitimate by this finite power expansion on each fixed j (higher differences vanish for \(j>n\)) and exponential domination for \(|a|<p\). Approximate \(f'\) uniformly by polynomials and integrate: paired differences are controlled by \(2^{j-1}\min y_i\) times the derivative error, integrable on every fixed slice (restrict the largest coordinate to be at least \(s/j\)). This proves (8).

For \(f(x)=1_{x\le r}\) the right side is instead
\[
     1_{s>r}\frac{\sin\pi z}{\pi s}\left(\frac{s-r}{r}\right)^z.
\]
This coefficient statement holds almost everywhere in \((r,s)\): integrate first in r against a smooth compact test, giving a smooth function with derivative minus that test. Fubini follows by pairing at the minimum and costing at most that coordinate in r per pair. Equivalently the jth coefficient for \(s>r\) is \(\Im(\log(s/r-1)+i\pi)^j/(\pi s j!)\). The map from \((r,u)\) to \((r,s)\) is nonsingular. Thus for \(\gamma>1\) its contribution to \(\sum_{j\ge1} z^jG_j(w)\), initially near zero, after \(a=\gamma-1-u/r\) is
\[
   1_{A>0}\frac{2\sin\pi z}{\pi}\int_0^A
          \frac{a^z\,da}{(1+a)(\gamma-1-2u-a)},\qquad
             A=\gamma-1-u/R .                                      \tag{9}
\]
For \(\gamma=1\) it is identically zero. In (9) subtract the rational factor's value at 0, adding its integral back as a constant times \(A^{z+1}/(z+1)\). The pole at \(-1\) is removable by the sine. On \(0<a<1/8\) the subtracted factor is \(O(a)\) uniformly; on the rest the denominator costs \(O(1+w)\) after integration, since \(\gamma-1-2u-A=u(1/R-2)>0\). Thus the continuation to \(|z|\le7/5\) has bound \(O(1+w+1_{A>0}A^{-2/5})\), integrable with weight \(e^{-13w/2}\) uniformly in the stated slopes (the onset has derivative \(\gamma-1\)). Its value at 1 is zero. **Summation before integrating in r would not justify this step.**

For the smooth term \(-4(r-x)_+^2\), the derivative \(8(r-sv)_+\) in (8) is uniformly Lipschitz as a function of v. Subtract its affine interpolant between 0 and 1: the remainder is \(O(s\min(v,1-v))\), hence regular on the same disk. The two affine basis integrals are polynomials by the beta formula. At \(z=1\) the result is minus the value of this derivative at 0, namely \(-8r\). Cauchy on \(|z|=7/5\) and (5) with R97k's contraction now give
\[
 \int_0^\infty e^{-13w/2}\sum_{j\ge0}(4/3)^j (|G_j(w)|+|A_j(w)|)\,dw
 \ll1 .
\]
In particular the unattenuated \(A_*=\sum A_j\) has a representative solving
\[
 A_*=G_*-A_* *\kappa,\quad
 G_*=\frac{2+4u/\gamma}{\gamma}-
                   \int_{u/\gamma}^R\frac{8r\,dr}{1/2-r},\quad
 \kappa(w)=\min(16(1-e^{-w}),4)                                    \tag{10}
\]
by R97k (4). Since \(G_*'=O(e^{-w})\), the stability calculation of R97k §4 still works. Explicitly \(g=\kappa'\), \(J=4-\kappa\),
\(A_*'+4A_*=G_*'+JA_*(0)+J*G_*'-J*g*A_*\). The last kernel after convolution with \(e^{-4w}\) has \(L^1(e^{w/2}dw)\)-norm at most
\(4(4/3)(4-12\log(4/3))/(4-1/2)<1\).
Thus \(A_*\) lies in that space uniformly, tends to zero by its differentiated equation, and
\[
 4\int_0^W A_*\,dw
  =G_*(\infty)+O(e^{-W/2})
  =2/\gamma-4\log(25/24)+4/25+O(e^{-W/2}).
\]

## 5. Pay the two different truncations

In (6) extending the *signed* orders from \(m_0\) to infinity costs
\(O((4/3)^{-m_0}e^{13W/2})\) by §4. For the price of passing from (3) to (6) we instead need *absolute* controls. At fixed k, after the compact reductions of §2, the missing complementary orders \(l=\Omega(n/t)\) satisfy \(l\ge k+1-j\). Apply R97j §4 with q as free two-root axis: \(v_q\ge.48\) gives cost \(O(1)\) with absolute constant in H units for sufficiently large X at each fixed cut. The other j core primes and l cofactor primes are unordered with factors \(1/j!\) and \(1/l!\). In the reciprocal limit their sums determine the missing q at \(v_q=1-\sum y_i-\sum z_i\), with \(z_i\) the cofactor exponents. The q factor is 1; enlarge it to \(1/v_q\ge1\). Changing from \(\sum z_i\) to r gives Jacobian 1, then from \(\sum y_i\) to u gives \(|du|=u\,dw\); at \(j=0\) use \(dr=du/\gamma\). The cofactor total is \(s=1/2-(\gamma-1)r+u\ge.48\). By R97k (11), valid verbatim for \(s\ge1/4\) in this range (the same last-axis elimination has cost at most 4),
\[
   \sum_{l\ge1}\rho^{l-1}\int\mathcal W_{u/4}\,d\mu_l^s
     \ll u^{-\rho},\qquad \rho=4/3 .
\]
This bound is uniform in r before taking the \(E_j\) integral. Therefore the total missing arithmetic orders have limsup price at most
\[
 C\rho^{-k}\int_0^W e^{w/3}\sum_{j\le m_0}\rho^j E_j(w)\,dw
 \ll \rho^{-k}(5\rho/2)^{m_0}e^{(13/2+1/3)W}
\]
by (7). Both exponential costs decay faster than \(e^{-k/320}\); together with (10) this proves (2).

**Boundary of the conclusion.** The sharp target is kept even on the slanted enlargement where its coefficient becomes zero. Fixing that target, one cannot collect a gain of 1 by passing from the old to the new slope. What remains is an unattenuated signed problem on the complementary incidences. No lower bound for \(B_X\), and no identification of this pair of complementary statistics with the R97k arrow-parent remainder, is asserted.
