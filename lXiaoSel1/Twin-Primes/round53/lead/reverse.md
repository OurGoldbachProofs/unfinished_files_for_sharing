# R53 · Reversing the rows: almost-full arithmetic progressions

**Logical status.** This deduction uses the **printed** second estimate of [Hughes, Theorems 12 and 36, v1](https://arxiv.org/html/2612.15815v1#S10), with its stated uniformity. It does not require the new tensor estimate or the moving parameters of R49–52. It has not itself been formalized. Compare Corollary 37 and Remark 38 there: that corollary already supplies primes in the specified fixed class for almost all moduli in a fixed log-power range. The purpose here is to recover the arithmetic-progression **main term**, first as a nearly full lower bound, then in density as an asymptotic when the quotient grows faster than every fixed log power.

## 1. Statement

Fix a nonzero integer h and \(A,b,\tau\ge0,\ B>0\). Let \(L=\log Y,\ Y<q\le2Y\), and consider the count
\[
 N(q;I,m,r)=\#\{d\in I\cap\mathbb Z:d\equiv r\bmod m,\ dq+h\ \text{prime}\}.
\]
Here \(I\subset(D,2D]\), \(|I|\ge D L^{-b}\), \(1\le m\le L^\tau\), and q is **admissible** when \((q,h)=1,\ (qr+h,m)=1\). The main term is
\[
 M(q;I,m)=\frac{q}{\varphi(qm)}\int_I\frac{dt}{\log(qt+h)}
   =(1+O_{B,h}(1/L))\frac{qm}{\varphi(qm)}
                          \frac{|I|}{m\log(YD)} .                     \tag{1}
\]

1. For any fixed \(0<\epsilon<1/2\) there is a constant \(C_0\) such that if
\[
                         L^{C_0}\le D\le Y^B,
\]
then apart from \(O(Y L^{-A})\) integers q we have \(N\ge(1-\epsilon)M\) for **every** \(I,m,r\) for which q is admissible. D may be chosen at each Y; the exception bound is uniform. In particular in \(qD+h<p\le 2qD+h\) the one fixed class \(p\equiv h\bmod q\) contains at least \((1-\epsilon)qD/(\varphi(q)\log(YD))\) primes for such q, by using half the tolerance in the integral version. One may restrict to prime q and take A arbitrarily large before choosing \(C_0\).
2. If \(\log D/\log L\to\infty,\ D\le Y^B\), then \(N=(1+o(1))M\) for almost all admissible q, **also for almost all admissible prime q**. Here take a single \(I,m,r\) at each Y; the convergence in proportion is uniform in that choice, not an assertion of a common exceptional set over the tests. Explicitly, for every fixed positive relative tolerance the failing proportion tends to zero. Empty admissible families are disregarded. For bounded m one may take the assertion simultaneously for all intervals of length at least a fixed positive multiple of D, by bracketing on a finite mesh.
3. All fixed finite lists of h are allowed, by intersection with the separate qualifications. The d's may be different. There is **no** claim that \(q\log q\) times an arbitrarily slowly diverging function is an upper bound for the least prime in the class, and no assertion for d=1.

## 2. A weight carried by the printed estimate

We give details to avoid a circular choice of the exponent \(C_0\). Fix a small tolerance \(0<\eta<1/10\) first. Put
\(P=100(1+A+b+\tau)\). Use the second estimate of Theorem 36 with precision \(4P\), \(c=2,\ \vartheta=1/4,\ \kappa=1/10,\ \nu=-h\); denote its fixed band count by K and its fixed exponents by \(B_1,C_\flat\). In the notation of [§2 there](https://arxiv.org/html/2612.15815v1#S2), each band is \((e^{w_i},e^{2w_i}]\) with \(w_{i+1}=16w_i\). Take the **same** start and cutoff
\[
       w_1=F\log L,\qquad w=L^{B_2},\quad
       B_2>B_1+\tau+10,\quad F>C_\flat+B_2+10
\]
at each \(x=YD/2,YD,2YD,4YD\). Indeed \(\log x\asymp_B L\), so the lower and upper conditions in the two theorems hold eventually. Take \(KJ\) successive bands in K blocks of J each, where J is fixed so large that \(2K\,2^{-J}<\eta\). All these bands exist for Y sufficiently large, and all their primes exceed w. Denote the block unions by \(\mathcal B_i\), and the highest endpoint by \(z=L^{F'}\) with fixed \(F'=2F16^{KJ-1}\). Only now will a lower bound on \(C_0\) in terms of these parameters be imposed.

Let \(k_i(n)\) count **distinct** prime divisors of n from \(\mathcal B_i\). For every integer d put
\[
  W(d)=\sum_{\substack{d=a u\\a=p_1\cdots p_K,\ p_i\in\mathcal B_i}}
                 \ \prod_{i=1}^K\frac1{1+k_i(u)}.                   \tag{2}
\]
There is no restriction on u. Then \(0\le W(d)\le1\), since on each choice \(1+k_i(u)\ge k_i(d)\) and there are \(\prod k_i(d)\) choices. Moreover \(W(d)=1\) if every block occurs and no prime from the blocks occurs twice. The weight depends only on d. In particular it makes no assumption of independence with q.

We claim that for each \(I,m,r\) as above (even any subinterval), with \(\Lambda_w(v)=1_{P^-(v)>w}\prod_{p\le w}(1-1/p)^{-1}\),
\[
 \sum_{Y<q\le2Y}\left|
      \sum_{\substack{d\in I\\ d\equiv r\bmod m}}
           W(d)(\Lambda-\Lambda_w)(dq+h)
                   \right|\ll YD L^{-P/2}.                         \tag{3}
\]
Choose any phase depending on q in front of the inner sum. Split the outputs into the four displayed dyads and the choices of one band per block into \(J^K\) possibilities. For one such choice let a run over the full products of the K bands. Write \(n=uq\). To make the weight on a legitimate:

* All a are units modulo m. Split according to \(a\equiv v\bmod m\), imposing \(u\equiv r\bar v\bmod m\) on the complementary side. Expand \(1_{a\equiv v}\) by characters modulo m of total coefficient modulus one. There are at most m values of v.
* For \(a u\in I\) use a difference of two ordinary Perron cutoffs at half-integers (shift endpoints to encode exactly the included integers), real part \(1/\log x\) and height \(x^3\). The cost in absolute integral is \(O(L)\), and for each term the error is \(O(x^{-2})\): the log-distance to a cutoff is \(\gg1/D\), \(D\ll x\). The weight \(\chi(a)a^{-1/\log x-it}\) is **a product of one-bounded prime weights**. Endpoint prefactors are bounded. This use of Perron can equivalently be made after the finite sums.
* The coefficient of n, summed over its decompositions \(n=uq\), is independent of a and bounded by \(\tau(n)\), including the q phase, the u weight in (2), and the factor from Perron. Truncate where \(\tau(n)>L^{P+10}\). Even before using any cancellation the discarded cost is at most
\[
 \ll L^{1-P-10}\sum_a\sum_{n\le 3x/a}\tau(n)^2
 \ll_K x L^{-P-6},
\]
since \(\sum_a1/a\ll_K1\) and the second divisor moment on \([1,T]\) is \(O(T\log^3(2T))\). This same elementary bound absorbs the Perron errors.

The printed estimate sums the absolute discrepancies in n and therefore costs \(O(xL^{-4P+P+10})\) on the truncated part. Its uniformity in the prime coefficients permits the integral. The costs \(L^{1+\tau}\) and \(J^K\) still leave (3). In particular no estimate for a nonmultiplicative coefficient on a, or for separate phases depending on the pair \((a,n)\), is hidden here.

## 3. A uniform small-prime count

We record the sieve details, since uniformity in the **large modulus q** must be preserved. For integer n in an interval of length T, specify at most two forbidden residues at each prime \(p\le z\), with number \(j_p<p\). For each \(\delta>0\) there is a fixed \(s_0=s_0(\delta)\) such that, whenever \(T\ge z^{s_0}\) and z is large, the avoiding count is
\[
           (1+O(\delta))\,T\prod_{p\le z}(1-j_p/p)                  \tag{4}
\]
with the relative error at most \(\delta\) after enlarging \(s_0\). The residue choices can be arbitrary. For completeness split the primes into log-dyadic blocks \((z^{1/2^{i+1}},z^{1/2^i}]\), \(i\ge0\), stopping below 2. Under independent uniform residues, the sum of the forbidden probabilities in each block is bounded absolutely by Mertens, and its survival probability is bounded below by an absolute positive constant. Use the even Bonferroni upper polynomial in block i through order \(2(R+i)\), and the adjacent odd lower. Products of the uppers majorize the full indicator; subtract from that product the sum of single upper-minus-lower differences times all other uppers to minorize it, by telescoping the nonnegative upper factors. The expectation gap in one block is at most \(C^{2(R+i)+1}/(2(R+i)+1)!\); independence across blocks and the lower bounds give any prescribed relative accuracy by increasing R. Every CRT product has modulus at most \(z^{4R+6}\), with at most \(2^{\omega(f)}\le f\) residue choices for modulus f, and at most \(O(1+\log\log z)\) occurrences per modulus. The interval count for each class has absolute discrepancy at most 1. Taking \(s_0>10R+30\) absorbs the total error relative to the main term, since the latter's product is \(\gg1/\log^2 z\). An impossible prime with \(j_p=p\) simply makes the count zero.

Apply (4) to \(d=r+mn\) in I, with \(|I|\ge D L^{-b-2}\). Choose \(C_0\) large enough that \(|I|/m\ge z^{s_0}\), and also \(C_0>10F'+b+\tau+10\). At \(p\le w\) dividing qm there is no forbidden residue for admissible q, and at every other such p there is one. With \(G(v)=v/\varphi(v)\) this proves
\[
 \sum_{d\in I,\ d\equiv r(m)}\Lambda_w(dq+h)
   =(1+O(\eta))\,G(qm)|I|/m,                                        \tag{5}
\]
since \(G(qm)\) truncated at w has relative tail \(O(L/w)\). Here and below use (4) with \(\delta=\eta\). For missing a specified block, additionally exclude zero for d at each prime in that block, disjoint from the model primes and coprime to m. The relative factor is \(\prod_{p\in\mathcal B_i}(1-1/p)=2^{-J}(1+o(1))\). The total weighted by the model where any block prime occurs twice is at most
\[
   O\big((\log w)( |I|/(m e^{w_1})+z )\big)
       =o(|I|/m).
\]
Thus (5) holds also with the weight W, with an absolute \(O(\eta)\) relative error. The same argument with no model primes gives
\[
 \#\{d\in I:d\equiv r\bmod m,\ W(d)<1\}=O(\eta |I|/m)                \tag{6}
\]
whether or not q is admissible.

## 4. Weighted primes and the lower bound

Use (3) on initial intervals on a grid of \(\lceil L^{b+2}\rceil\) steps, with threshold \(D L^{-b-\tau-2}\), and take the union over the \(\ll L^{2\tau}\) test classes. This removes \(O(YL^{-A-1})\) integers q. Proper prime powers in \(dq+h\le 5YD\) have total weighted cost \(\ll (YD)^{1/2+o(1)}\) over all d,q, by the elementary divisor bound on the number of representations of each shifted power. They can be removed at the same threshold with at most \(O(YL^{-A-1})\) further exceptions. The true W-weighted log-prime count is nonnegative; subtract grid endpoints and bracket a general interval by inner and outer grid intervals. Their lengths differ from its length by relative \(O(L^{-2})\) and each is covered by (5). The discrepancy thresholds are negligible since \(G(qm)\ge1\). Dividing by \(\log(YD)+O_h(1)\) shows that
\[
  \sum_{\substack{d\in I,\ d\equiv r(m)\\dq+h\ {\rm prime}}} W(d)
       =(1+O(\eta)+o(1))\, M(q;I,m).                                 \tag{7}
\]
This proves part 1 by taking \(\eta\) sufficiently small, since \(W\le1\).

## 5. The upper side in density

Keep one test \(I,m,r\), put \(g=(m,r)\), and take either all admissible q or only admissible prime q; denote the resulting set by \(\mathcal Q\), putting \(\sigma=0,1\), respectively. Whenever the local conditions admit such q,
\[
              |\mathcal Q|\asymp_h Y L^{-\sigma}\, G(g)/G(m).        \tag{8}
\]
For all integers this follows by CRT modulo \([m,|h|]\). For primes use the ordinary prime number theorem in classes of log-power modulus (or prime Bombieri–Vinogradov with an arbitrarily large fixed saving). Indeed at \(p\mid m,\ p\nmid rh\), the omitted proportion is \(1/p\) or \(1/(p-1)\); the two surviving products are comparable by the convergent product over \(p>2\), with zero survival for primes when 2 forces it. Primes of h contribute only fixed factors or a local impossibility. A common prime of g and h makes the test impossible.

Uniformly in d the number of \(q\in\mathcal Q\) with \(dq+h\) prime is
\[
                    \ll_{B,h} Y L^{-1-\sigma}G(d).                  \tag{9}
\]
It is zero if \((d,h)>1\). Otherwise sieve the variable q by (4) with fixed tolerance \(1/4\) and cutoff \(Y^{1/(2s_0)}\), excluding the root of \(dq+h\) when \(p\nmid d\), also zero if \(\sigma=1\). Outside primes dividing dh there are \(1+\sigma\) distinct roots; at primes of d the ratio to the generic bound costs \(G(d)\) times at most an absolute constant by convergence of the quadratic correction. Primes of h and 2 cost a fixed factor or give no solutions. This proves (9) by Mertens, independently of the choice of \(\eta\).

On the progression for d, \(G(d)=G(g)\prod_{p\mid d,\ p\nmid m}p/(p-1)\). The sum over d of the **square** of the latter product alone is \(O(|I|/m)\). To see this expand with squarefree coefficients \(\prod_{p\mid f}((p/(p-1))^2-1)\le 6^{\omega(f)}/f\) for \((f,m)=1\), and count multiples by \(|I|/(mf)+O(1)\). The main coefficient sum after division by f is bounded, and the endpoint cost \(O((1+\log(2D))^6)\) is negligible by the lower bound on D. Thus (6), (9) and Cauchy give
\[
  \sum_{q\in\mathcal Q}\big(N(q;I,m,r)-N_W(q;I,m,r)\big)
   \ll_{B,h}\sqrt\eta\, \frac{Y}{L^{1+\sigma}}\,G(g)\frac{|I|}m ,
\]
where \(N_W\) denotes the left side of (7). By (1), (8) and \(G(qm)\ge G(m)\), this is \(O_{B,h}(\sqrt\eta)\) times a lower bound for \(|\mathcal Q|\min_{q\in\mathcal Q} M(q;I,m)\) up to fixed constants. The log-power exceptional count in (7) can be made negligible relative to (8), taking \(A>\tau+2\) for this application. Markov at any fixed tolerance now proves part 2, by taking the upper limit in Y **before** letting \(\eta\downarrow0\). The growth hypothesis on D is what permits an arbitrarily large fixed \(C_0(\eta)\) in this order. No constant-power asymptotic at \(D=L^C\) follows.
