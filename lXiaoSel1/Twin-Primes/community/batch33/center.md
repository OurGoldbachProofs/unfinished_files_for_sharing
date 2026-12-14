# A central ramp on genuine semiprime inputs, at difference two

**Local paper derivation.** No output-prime estimate is assumed or concluded. §1 uses the *proof* of [LD14](../../round90/long-divisors/linear.md), not its prime-input conclusion as a black box. §2 is a half-level calculation. §3 isolates two open lower estimates. §4 tests the logical dependence of those estimates on the central calculation.

## 1. Observable and absolute control on the actual sample

Let \(X\to\infty\) through integers, \(L=\log X,\ \ell=\log L,\ a=1/7,\ b=2/7,\ h=+2\) fixed. The same proof works separately for \(h=-2\).
Put
\[
 {\mathfrak S}_2=2\prod_{\ell'>2\ {\rm prime}}(1-(\ell'-1)^{-2}),
 \quad H={\mathfrak S}_2 X/L^2,\quad I=(X,2X],
 \quad\psi(t)=1_{a<t\le b}\min(4t^2,13/50),\quad
 w(t)=4t(1-t)-\psi(t).
\]
For \(n=pq\in I\) with primes \(X^a<p<q\), set \(G_X(n)=w(\log_n p)\), otherwise 0. This is a unique factorization, \(0\le G_X\le1\). The lower cutoff really is \(X^a\), whereas the argument of \(\psi\) uses \(n\). The observable of [batch 32](../batch32/README.zh.md) is **exactly**
\[
 m=n+h,\quad \{f\}_G=H^{-1}\sum_{n\in I}G_X(n) f(m),\qquad
 W=\{1_{\mathbb P}\}_G.
\]
Indeed its square ramp on \(pq\) is \(1-(1-2\log_n p)^2=4t(1-t)\); \(p\le X^a\) implies \(\psi=0\). In the remainder only the **output** \(m\) receives a linear ramp:
\[
 R_u(m)=\sum_{d\mid m}\mu(d)(u-\log_m d)_+,\qquad
 W_0=\int_a^{1/2} w(t)\frac{dt}{t(1-t)}.
\]
We prove, for fixed \(0<\alpha<1/2\),
\[
 \sup_{\alpha\le u\le1/2}|\{R_u\}_G-W_0|=o(1).                         \tag{1}
\]
This evaluates a signed ramp, not a prime indicator. One must not use BV directly out to \(\sqrt{2X+2}\).

**Transfer of absolute bounds.** Write \(k=\omega(m)\) for the number of distinct prime factors. If \(1<z<3/(2\sqrt 2)\), \(0<\beta<3/2-\sqrt2 z\), then for \(u,u'\in[\alpha,1-\alpha]\),
\[
 \{z^k |R_u|\}_G\ll 1,\qquad
 \{z^k |R_u-R_{u'}|\}_G\ll |u-u'|^\beta,\qquad
 \sup_u\{1_{\mu^2=0}|R_u|\}_G=o(1).                                  \tag{2}
\]
The \(O(1)\) end rows in replacing \(I+h\) by \(I\) cost \(o(1)\) even in the Lipschitz bound, by \((2z)^{\omega(m)}=X^{o(1)}\). As in LD14 §2 discard \(k>20\ell\) or \(v=m/\mathrm{rad}(m)>X^{1/10}\) for the first two estimates: use \(2^k\) for both magnitude and Lipschitz constant, the elementary moment bound for \((4z)^k\) with \(2^{-20\ell}\), and Cauchy on multiples of squares of numbers \(>X^{1/20}\). The remaining \(m\) has a largest prime \(r\nmid v\) dividing m, \(m=M r\), \(r\ge X^{1/(2k)}\) since the primes in v together with the extra multiplicities contribute at most \(v^2\).

For fixed M, \(Y=X/M\ge X^{1/(2k)}/2\). Count primes \(r\in(Y,2Y]\) such that \(G_X(Mr-h)>0\). If M is even there are none. Otherwise **both** \(r,Mr-h\) avoid all primes through \(Z=Y^{1/1024}<X^a\); the second avoidance follows from the input support, not primality. The elementary two-root sieve of [LD12 (3)](../../round89/long-divisors/riesz.md) gives
\[
 \ll \frac Y{\log^2 Z}\prod_{p\mid M,\ p>2}\frac{p-1}{p-2}
           +O(Y^{268/1024})\ll k^3\,\frac X{ML^2}.
\]
Indeed the local roots at odd primes are distinct unless \(p\mid M\); the local loss product is \(O(k)\) by ordering the distinct odd prime divisors. This also handles \(k=1\) for prime m; proper prime powers number \(O(\sqrt X L)\).

This is precisely what LD14 needs from the shifted test. For \(z<z_1<3/(2\sqrt2)\) with \(\beta<3/2-\sqrt2 z_1\), a nonnegative majorant \(A_M\) for the absolute value of each retained summand before multiplication by \(G_X z^k\) costs at most a constant times \(\sum_{P^+(M)\le 2X} z_1^{\omega(M)} A_M/M\), since \(k^3 z^k\ll z_1^{k-1}\). In particular one can take the supremum over the phase interval of length \(O(1/L)\) used in LD14 (8), **not** a supremum over signs on the frequency integral. All quantities in LD14 (4)–(9) from here on depend on m only. For clarity, in that argument the dyadic integral for \(1\le T\le L^5,\ Q=\min(T,L)\) and its \(u\)-derivative divided by T are bounded in this norm by
\(O(Q^{\sqrt2 z_1-3/2+\epsilon}(T/Q)^{-1/2})\);
multiplication by \(T^\beta\) is still summable. The tails \(T<1\) and \(T>L^5\) are controlled as there using the Euler product and the \(2^k\) bound, respectively. This proves the first two estimates with that paper input.

The last estimate is **not** an assertion that m rarely has a small square divisor. First discard \(k>K\) at absolute cost \(O_z(z^{-K})\). For fixed \(2\le k\le K\), pair d with \(dP^-(m)\) in the Möbius sum to get \(|R_u|\le 2^{k-1}\log_m P^-(m)\). For \(p=P^-(m)\le X^\eta\), \(0<\eta<1/(2K)\), this p belongs to M, not r. The preceding majorant, summing all positive exponents in M, costs
\[
 \ll_k \sum_{p\le X^\eta}\frac{\log p}{L(p-1)}
       \left(C+\log\frac{2L}{\log p}\right)^{k-2}
 \ll_k \eta(1+|\log\eta|^{k-2}).
\]
The last bound follows by dyadic subdivision of \((\log p)/L\) and the weighted prime harmonic sum. Above \(X^\eta\) a repeated prime costs \(O(X^{1-\eta}+\sqrt X)\) rows for fixed \(\eta\). Thus take X large, then \(\eta\) small for fixed K, then K large. The argument also gives absolute control on all small-minimum rows. In particular (2) treats **fixed small prime squares** without setting their unweighted density to zero.

## 2. The half-level mean: a separate proof

For any fixed \(A>0\) one can choose a fixed \(C=C(A)>0\) so that \(D=\sqrt X/L^C\) satisfies
\[
 \sum_{\substack{d\le D\\2\nmid d}}\sup_{X\le y\le2X}
 \left|\sum_{\substack{X<n\le y\\n\equiv-h\bmod d}}G_X(n)
 -\frac1{\varphi(d)}\sum_{\substack{X<n\le y\\(n,d)=1}}G_X(n)\right|
 \ll_A X L^{-A}.                                                       \tag{3}
\]
Here the two long variables are p and q, not a prime in the output. We give the details to distinguish the cutoffs and the input mask.

* It suffices first to fix y and prove the estimate with saving \(L^{-A'}\), for \(A'>2A+10\). A mesh of \(O(L^{A+4})\) endpoints then costs that factor, and interpolation costs \(O(X L^{-A-4}\sum_{d\le D}(1/d+1/\varphi(d))+D)\), by counting all integers.
* For this y partition p and q into multiplicative intervals of ratio \(1+L^{-B}\), with \(B>2A'+20\) fixed. Keep full boxes and freeze w there. The discontinuities are at \(p^7=n,\ p^7=n^2\), in addition to the order, lower p cutoff and product endpoints. The lower p cutoff can be an interval endpoint. For either discontinuity \(p=n^\xi,\ \xi=a,b\), all boundary boxes have \(p\asymp X^\xi\) and \(q=p^{1/\xi-1}(1+O(L^{-B}))\), giving \(O(X L^{-B}+\sqrt X)\) possible pairs even for integer p,q. The same bound follows near \(p=q\) and the product endpoints (for the latter one can just count integers n). Away from them w varies by \(O(L^{-B})\). Each product of two primes has at most two ordered representations. For any boundary set E of products, the total cost incurred on progression sides is
\[
 \ll\sum_{n\in E}\tau(n+h)\ll |E|^{1/2}(XL^3)^{1/2};
\]
on main-term sides it is \(O(|E|L)\). The same estimates with the uniform variation times the full region pay the smooth errors. This avoids assuming BV for an arbitrary mask of two primes.
* On each remaining box \(p\asymp P,\ q\asymp Q,\ PQ\asymp X,\ P,Q\gg X^a\), use character orthogonality (the prescribed residue is a unit). A nonprincipal character modulo d has primitive conductor \(f>1,\ d=fr\); the only extra restriction inside the primitive sums is coprimality with r. Use \(\varphi(fr)\ge\varphi(f)\varphi(r)\). For fixed r, the conductor range \(1<f\le L^J\) gives arbitrary log saving by Siegel–Walfisz on each interval (endpoints of size at least a fixed power of X). Deleting primes dividing r costs \(O_a(1)\) per axis. There are only polynomially many such characters in L, and \(\sum_{r\le D}1/\varphi(r)\ll L\). On \(f\asymp F>L^J/2\), Cauchy and the classical multiplicative large sieve for primitive characters give, before the \(1/\varphi(r)\) factor,
\[
 \sum_{f\asymp F}\frac1{\varphi(f)}
 \sum_{\chi\bmod f}^{*}
 \left|\sum_{p\ {\rm in\ box},(p,r)=1}\chi(p)\right|
 \left|\sum_{q\ {\rm in\ box},(q,r)=1}\chi(q)\right|
 \ll \frac{\sqrt{PQ}}F\sqrt{(F^2+P)(F^2+Q)}
 \ll X\!\left(\frac1F+\frac1{\sqrt P}+\frac1{\sqrt Q}+\frac F{\sqrt X}\right).
\]
The conductor sum can be enlarged after taking absolute values; for the last bound keep \(F\le D\). With \(O(L^{2B+2})\) boxes and \(O(L)\) conductor scales take e.g. \(J,C>2B+A'+12\), then the requisite Siegel–Walfisz savings. This proves (3).

For \(A=6\) fix C as above. For all sufficiently large X and \(\alpha\le u\le u_X=1/2-(C+1)\ell/L\), we have \(m^u\le D\). Expand \(R_u\); only odd divisors occur because \(G_X\) forces n odd. For each d the weight \((u-\log_{n+h}d)_+\) has bounded variation and supremum \(\le1\) in n. Thus (3) pays every error uniformly by partial summation. The removal of \((n,d)=1\) in the main term has cost per input
\(\ll L(1/(p-1)+1/(q-1))\ll LX^{-a}\), also negligible after summation. By the two elementary odd-modulus moments in [LD1 (3)](../../round86/long-divisors/ledger.md), uniformly at \(m^u\ge X^{\alpha/2}\),
\[
 \sum_{2\nmid d}\frac{\mu(d)}{\varphi(d)}(u-\log_m d)_+
       =\frac{\mathfrak S_2}{\log m}+O_\alpha(L^{-5}).
\]
Finally \((L/X)\sum_{n\in I}G_X(n)\to W_0\) by the prime number theorem on the q interval and Mertens in p: on compact subintervals away from \(a,b,1/2\) replace \(\log_n p\) by \(\log_X p\), and bound fixed small neighborhoods of the endpoints and breaks by \(\ll\sum_p 1/p\) there. This proves (1) through \(u_X\). For \(u_X<u\le1/2\) the extra absolute price by (2) is \(O((\ell/L)^\beta)\), proving (1). Thus the last short strip is handled by the linear-ramp continuity estimate, not by extending (3).

## 3. Two nonprime-output tests

On squarefree \(m>1\), pairing complementary subsets gives
\[
 R_{1-u}(m)-\mu(m)R_u(m)=\Lambda(m)/\log m=1_{\mathbb P}(m).
                                                                    \tag{4}
\]
Indeed \(x_+-(-x)_+=x\) and \(-\sum_{d\mid m}\mu(d)\log d=\Lambda(m)\). Hence \(2R_{1/2}=1\) on primes and zero on the other odd layers. On two primes \(m=rs,\ r<s\), it equals \(2\log_m r\). On even layers \(k\ge4\) it vanishes when \(P^+(m)\ge\sqrt m\): subsets omitting the largest factor are then all in the linear part and their alternating linear sum is zero. Define
\[
 \begin{split}
 A_2(X)&=\{1_{\{m=rs,\ r<s\ {\rm primes}\}}\ 2\log_m P^-(m)\}_G,\\
 T(X)&=\{1_{\{\mu^2(m)=1,\ k\ge4\ {\rm even},\ P^+(m)<\sqrt m\}}
                            \ 2R_{1/2}(m)\}_G .
 \end{split}
\]
Both have **two composite ends**. T is signed; (2) supplies an absolutely summable majorant for its layers after grouping by k, not a small explicit constant for a particular fixed truncation. For k=4 and ordered exponents \(x_1\le x_2\le x_3\le x_4<1/2\), direct expansion gives \(2R_{1/2}=-4\min(x_1,1/2-x_4)\): a negative contribution. For example near six equal exponents the value is positive (at equality \(1-6\cdot2/3+15/3=2\)). No absolute value is applied to T.

Equations (1), (2), (4) prove
\[
 \boxed{\,W+A_2+T=2W_0+o(1)\,},\qquad
 W-W_0=-\{\mu R_{1/2}\}_G+o(1).                                      \tag{5}
\]
The second identity, with actual \(\mu(m)\), does include output primes; the first is used to isolate tests **without** them.

Set \(A_0=2\log 2\,W_0,\ T_0=(1-2\log2)W_0\), the ordinary shape references derived below. For fixed \(h=+2\), two open estimates are
\[
 \liminf_{X\to\infty} A_2(X)\ge A_0-.007,\qquad
 \liminf_{X\to\infty} T(X)\ge T_0-.007.                                \tag{6}
\]
These are **lower** bounds, including the second despite \(T_0<0\). Given both, (5) implies \(\limsup W\le W_0+.014<1.29\). The looser allowances .035 each give \(W_0+.07\). Neither test is claimed necessary; a joint shortfall at most .014 would suffice. There is no independent addition of another saving from the \(\mu\)-version of (5).

Writing \(r=\sqrt{13/200}\),
\[
 W_0=4(1/2-a)-4\left(\log\frac{1-a}{1-r}-(r-a)\right)
                     -\frac{13}{50}\log\frac{b(1-r)}{r(1-b)}
 \in(1.27574556219,1.27574556220).
\]
Together with [R96d §4](../../round96/lead/complementary.md), LD35 **original** at \(V=75\), and the notation of batch 32,
\(\liminf(B+U+W)>2.51174099\).
So (6) and \(U\le1.22+o(1)\) along an unbounded sequence would imply \(\liminf B>.00199\) **on that sequence**. This is conditional. If (6) itself is weakened to a subsequence condition, both estimates and the low bound must hold there together. The known upper estimates for U do not supply it. No hypothesis about a signed estimator or the alternative output law of R96e, opposite shift, or Li input is used to derive (5).

## 4. A larger family of **proved** observations on the output

One might try conditioning the ramp on several known prime factors of m. Fix \(j\ge1,\ \epsilon>0\). For a bounded Riemann-integrable function g on \([0,1]^j\), supported on \(v_i\ge\epsilon,\ \sum_i v_i\le 1/2-u\), write
\[
 L_g(m)=\sum_{\substack{p_1,\ldots,p_j\mid m\\
                       \text{distinct primes, ordered tuple}}}
               g(\log_Xp_1,\ldots,\log_Xp_j).
\]
The ordering labels positions, without a size restriction or factorial; extend g by zero off the cube. For fixed \(0<u<1/2\),
\[
 \boxed{\quad
 \lim_{X\to\infty}\{L_g R_u\}_G
 = W_0 \int g(\mathbf v)
     \sum_{J\subseteq[j]}(-1)^{|J|}
             1_{\{v_J<u\}}
           \prod_{i=1}^j\frac{dv_i}{v_i},\qquad v_J=\sum_{i\in J}v_i .
 \quad}                                                               \tag{7}
\]
The exponent budget is on the product of the tags **and** the ramp cutoff. For instance a single tag with \(v_1<u\) has zero main term; this is cancellation, not absence of integers.

First assume \(\sum v_i\le1/2-u-\eta\) on the support for a fixed \(\eta>0\). For a tag tuple put \(P=\prod p_i\). Expanding \(R_u\) gives a congruence of modulus \(D'=[P,d]\le3X^{1/2-\eta}\), odd as before. Each such modulus arises only \(O_{j,\epsilon}(1)\) times: choose j distinct macroscopic prime divisors in order, then each tagged prime may or may not be in d, and the rest of d is forced. Thus (3), bounded variation in n and the same nonunit correction still apply, without a new sign restriction on g. The main sum over d at a fixed tuple and n is
\[
 \frac1{\varphi(P)}\sum_{J\subseteq[j]}(-1)^{|J|}
 \sum_{(d',2P)=1}\frac{\mu(d')}{\varphi(d')}
                   \left(u-\log_m P_J-\log_m d'\right)_+ ,
 \qquad P_J=\prod_{i\in J}p_i .
\]
At the common endpoint n the m in this expression is \(n+h\), not the tag product P. Erasing the restriction \((d',P)=1\) within the inner sum costs \(O_j(L X^{-\epsilon})\) by the harmonic bound. For \(y=m^u/P_J>1\), multiply that sum by \(\log m\); one obtains
\(\sum_{d'\le y,\ 2\nmid d'} \mu(d')\log(y/d')/\varphi(d')\).
By LD1 (3) with scale y this is uniformly bounded and tends to \(\mathfrak S_2\) as \(y\to\infty\); for \(y\le1\) it is zero. Cut out fixed small neighborhoods of \(v_J=u\), take X large and shrink the neighborhoods. The tag measures \(\prod 1/(p_i-1)\) converge by Mertens to \(\prod dv_i/v_i\) on the compact box, irrespective of the removed diagonals, which have total weight \(O_{j,\epsilon}(X^{-\epsilon})\). This proves (7) for the strict budget. For equality of budgets keep g fixed but use \(u'<u\); (2) applies since \(|L_g|\ll_{j,\epsilon}\|g\|_\infty\). Now let \(u'\uparrow u\) and use dominated convergence on the right. This argument does not extend (7) beyond the half-level.

## 5. Two separate failures despite *all* the marked means

Here is an obstruction solely for the indicated linear-profile data. It does **not** replace the actual integers by an alternative prime sequence. It even preserves the formal right side of (7) when \(u+\sum v_i\le3/4\) instead; this larger range is **not** asserted arithmetically.

**Ordinary functional.** Use the simplex of unordered prime exponents \(\mathbf x\) with positive entries summing to 1, integrated by
\[
 \mathcal I(f)=\sum_{k\ge1}\int f(\mathbf x)\,d\nu_k,\qquad
 d\nu_k=\frac{dx_1\ldots dx_{k-1}}{k!\prod x_i},
\]
where \(k=1\) has one unit atom at 1. Symmetric functions only, and only absolutely convergent integrals, are used; this is not a probability measure. Interpret \(R_u\) as the alternating subset sum on these coordinates and \(L_g\) as above, using \(x_i\) in place of \(\log_Xp_i\). For each fixed \(0<u<1\),
\[
       \mathcal I(R_u)=1,\qquad
       \mathcal I((-1)^k R_u)=0.                                      \tag{8}
\]
Indeed [LD14 §§1,5](../../round90/long-divisors/linear.md) on the ordinary side gives absolute integrability with \(z^k\) and the ordinary simplex limit. To evaluate the limit, expand \((L/X)\sum_{X<m\le2X}R_u(m)\) and replace multiples of d by density \(1/d\), costing \(O(L X^{u-1})\) by bounded variation. The zero-order and first log moments of \(\mu(d)/d\) give \(1/\log m+O_u(L^{-4})\) in the inner sum by the ordinary PNT for Möbius with partial summation. This proves the first equality. The second follows from (4) on each simplex, the first equality at \(1-u\), and the unit prime atom. In particular the ordinary integral of \(2R_{1/2}\) at k=2 is
\(\int_0^{1/2}2t\,dt/(t(1-t))=2\log2\); at even \(k\ge4\) together it is \(1-2\log2\). This explains the references in (6) after multiplication by \(W_0\).

**Marking rule.** Given fixed j labelled tags of exponents \(\mathbf v\), let \(s=1-\sum v_i\). In the integral against \(\nu_k\), choosing the \(k!/(k-j)!\) ordered tags and rescaling the remaining exponents by s gives
\[
             \left(\prod_i\frac{dv_i}{v_i}\right)\frac{d\nu_{k-j}}s
\]
when s is positive; the support excludes \(k=j\). The alternating ramp is exactly
\[
        s\sum_{J\subseteq[j]}(-1)^{|J|}R_{(u-v_J)/s}(\mathbf x_{\rm rest})
\]
on the rescaled remaining coordinates, with nonpositive parameters giving zero. If \(\sum v_i\le1-u\), every positive parameter is below 1 except on a null boundary. By (8), \(\mathcal I(L_gR_u)\) is the integral on the right of (7) without \(W_0\), and \(\mathcal I((-1)^kL_gR_u)=0\). To justify this use of (8), first condition on the tags keeping the entire finite difference intact. Fubini on that difference follows from absolute integrability with \(z^k\) and the bounded number of tags, and for almost every **fixed tuple** the finitely many inner sums at parameters in \((0,1)\) converge absolutely. No estimate uniform down to parameter 0 is required.

**Tilt.** Put \(\delta=1/4,\ \gamma=1/18,\ C_\delta=-\log(1-\delta)-\delta\). For \(0\le\lambda\le1+\gamma\) take on the output shapes the density
\[
 D_\lambda(\mathbf x)=1+(-1)^k\left(-\gamma+
                      \lambda\sum_{x_i\le\delta}x_i\right).
\]
This is between 0 and 2. Use the product of the input measure \(w(t)dt/(t(1-t))\) on \((a,1/2]\) and the output measure \(D_\lambda\,d\nu\). All statements are therefore also true after any fixed bounded mask in the input variable t. If \(u+\sum v_i\le3/4\), every marked mean is unchanged. Indeed, split the extra sum in \(D_\lambda\) into already marked coordinates and one further distinct tag. Even with that extra tag the total plus u is at most 1. Hence the terms with \((-1)^k\) vanish by the marking rule. To remove the lower cutoff on the last tag take it first positive and then down to 0, using \(\sum x_i\le1\) and absolute integrability. This proof also treats no tags. The individual ramp absolute and continuity bounds persist up to constants by \(0\le D_\lambda\le2\).

The three columns of this model, denoted by a superscript *, satisfy
\[
 W^*=(1+\gamma)W_0,\qquad
 A_2^*-A_0=2W_0(-\gamma\log2+\lambda C_\delta),\qquad
 T^*-T_0=-\gamma W_0-(A_2^*-A_0).
\]
The second identity uses \(\int_0^\delta t\,dt/(1-t)=C_\delta\), and the last follows from the unchanged central mean. Take
\[
 \lambda_A=\gamma\log 2/C_\delta,\qquad
 \lambda_T=\gamma(\log 2-1/2)/C_\delta .
\]
Both belong to \([0,1+\gamma]\), as checked also with directed rationals in the script. At the first choice \(A_2^*=A_0\) exactly and T misses by \(W_0/18>.07\). At the second \(T^*=T_0\) exactly and the two-prime column misses by the same amount. In both \(W^*>W_0+.07\). Thus even either **exact ordinary price alone** plus every marked mean above does not force the looser high bound within this family of shape measures. No claim is made that these measures satisfy every other sieve inequality or can occur on the integers.

**Relation to [R96e](../../round96/lead/interpolate.md).** Its artificial output law can be varied without changing any of the genuine composite quantities in (5) if only \(1_{\mathbb P}\) is replaced. On its dyads the fillers have a small divisor of the used neighbor, so none contributes to G; the other neighbor is divisible by 3. Rows prescribed uniformly at 0 or 4 therefore give artificial W differing in the limit by
\(4\int_{.206}^{.25} w(t)\,dt/(t(1-t))>0\)
by (2) of that paper, Mertens and the fact that the floor errors total \(O(X^{.25}/H)\). They cannot both obey (5) with the same actual composite counts. This is a compatibility test for primality, not a contradiction to the interpolation lemma, whose short-modulus and whole-circle estimates never impose (4).
