# Short prime labels cancel against a second, unsieved quotient row

**Local paper calculation.** In each box of [B37](../batch37/window.md) we bound a sum of absolute errors, one for every choice of three prime labels. The sum inside each error must keep its sign. On a test against genuine semiprimes, the positive and negative contributions are each at least of order the full local main term. The estimate does not bound the remaining unmarked square.

## 1. The test and the error scale

Fix one box, and let X tend to infinity through integers. Write \(L=\log X,\ H=\mathfrak S_2X/L^2,\ \mathfrak S_2=2\prod_{\ell>2}(1-(\ell-1)^{-2})\), with products over primes. The prime labels p and r have the following base-X exponents. The intervals are open on the left.

| box | p | r | range containing the integer q | D |
|---|---|---|---|---|
| I | \((.15,.16]\) | \((.015,.02]\) | \((X^{.84},2X^{.85}]\) | \(X^{.329}\) |
| II | \((.38,.40]\) | \((.06,.10]\) | \((X^{.60},2X^{.62}]\) | \(X^{.049}\) |

Use **ordinary** positive integers s coprime to 6. A row \((p,r)\) occurs at s if \(X<pq=rs-2\le2X,\ q\in\mathbb Z\). Its weight is
\[
 \omega_{pr}=(2\log_{2X+2}r)\inf_{X\le y\le 2X}w(\log_y p),\qquad
 w(t)=4t(1-t)-1_{1/7<t\le2/7}\min(4t^2,.26).
\]
The same s is used on both legs of the bilinear form. For any two real row arrays F,G, with arguments suppressed, put
\[
 {\cal C}(F,G)=\sum_{(s,6)=1}s
  \sum_{(p,r),(p',r')\ {\rm at}\ s}^{*}
      \omega_{pr}\omega_{p'r'}F_{pr}(s)G_{p'r'}(s).
\]
The ordered star requires \(p\ne p'\) and \(s(r-r')^2>X\). Denote the summand after fixing the first two labels and summing over s and the other labels by \({\cal C}_{pr}(F,G)\). The full form without the star is \({\cal G}\); write \(\|F\|_s^2={\cal G}(F,F)\). The exact \(\mathcal M_X\) is [B37 (3)](../batch37/window.md), including both logarithms and the actual endpoints; \(\mathcal M_X\asymp X^2/L^3\asymp LH^2\). We use the B37 long sum
\[
 B(q)=\frac{\Lambda(q)}{\log q}-T(q),\qquad
 T(q)=\frac1{\log q}\sum_{\substack{d\mid q\\ d\le D}}\mu(d)\log(q/d).
\]
It is zero at primes. B37 gives
\({\cal C}(B,B)={\cal C}(1_{\mathbb P},1_{\mathbb P})-\mathcal M_X+o(H^2)\).
The upper bound on this difference is open.

For a fixed \(C>0\) allow any second array G with
\(\max|G|\le X^{.0002}\) and \(\|G\|_s\le X L^C\). A bound by any fixed power of \(\tau(q')\) times a fixed log power suffices, after increasing C. The estimates below hold for each such array, even when it depends on X. It is the **same** array for all first labels. Write \(\mathcal E\) for a bound \(\ll_{A,C} X^2L^{-A}\) for every fixed \(A>0\).

Take the fixed band \(\mathcal V=\mathbb P\cap(X^{.0003},X^{.0004}]\). We prove
\[
 \boxed{\quad
 \sum_{p,r}\sum_{v\in\mathcal V}
    \left|{\cal C}_{pr}(1_{v\mid q}B(q),G)\right|=\mathcal E .
 \quad}                                                         \tag{1}
\]
For example G can require that \(q'\) be a prime, a semiprime, or a member of a chosen factorization class, with bounded weights. The left side counts incidences, not the union of all v-events. For an actual disjoint test define
\[
 J(q)=\sum_{\substack{q=vu\\v\in\mathcal V,\ u\ \rm prime}}\log_q v ,
 \qquad B_+=\max(B,0),\quad B_-=\max(-B,0).
\]
Then
\[
 \begin{split}
 \sum_{p,r}\sum_{v\in\mathcal V}
   \left|{\cal C}_{pr}(1_{v\mid q}B_+,J)
        -{\cal C}_{pr}(1_{v\mid q}B_-,J)\right|&=\mathcal E,\\
 \sum_{v\in\mathcal V}{\cal C}(1_{v\mid q}B_\pm,J)&\gg\mathcal M_X .
 \end{split}                                                    \tag{2}
\]
Thus the error in pairing the two signs is \(o(H^2)\) even though the terms being paired cost at least \(\gg LH^2\). The positive side requires at least three prime factors counted with multiplicity, whereas J requires exactly two. We do not separately evaluate either side to an asymptotic.

## 2. A short-divisor projection on the original s

Set \(F_0=X^{.0005}\). Allow a real coefficient \(\lambda_{pr}(f)\), independent of s, bounded in absolute value by \(2^{\omega(f)}\) for squarefree \(f\le F_0\); \(\omega(f)\) here counts distinct prime factors. Define
\[
 \rho_{pr}(q)=\sum_{\substack{f\mid q,\ f\le F_0\\ f\ {\rm squarefree}}}
                        \lambda_{pr}(f),\qquad
 A_D(q)=\sum_{d\mid q,\ d\le D}\mu(d).
\]
The following estimates are uniform:
\[
 \|\rho A_D\|_s^2=\mathcal E,\qquad
 \|\rho T\|_s^2+\|\rho B\|_s^2=\mathcal E
                  \quad\text{if }\lambda_{pr}(1)=0\text{ for all }p,r .       \tag{3}
\]
On the first estimate we make no assumption about the coefficient at 1.

For clarity, the number of rows at s is \(O(X/s)\), since fixed r leaves at most seven p. Also the number of partners omitted per row is \(O((X/s)^{1/2}+1+(X/s)X^{-.15})\). These are the counts in [B37 §3](../batch37/window.md). Hence restoring or removing the star on arrays bounded by \(X^{o(1)}\) costs \(O(X^{2-.0075+o(1)})\), still power-small if the other array is bounded by \(X^{.0002}\). In particular this applies to \(\rho A_D,\rho T,\rho B\), since \(|\rho|\le3^{\omega(q)}\). For the norm of an arbitrary row array R we also have
\[
   \|R\|_s^2\ll X\sum_{s,(p,r)\ {\rm at}\ s}|R_{pr}(s)|^2.                \tag{4}
\]
Given p,q there are \(O(1)\) possible prime r dividing \(pq+2\) in the box. The ordinary divisor moment bound
\(\sum_{u\le Y}\tau(u)^j\ll_j Y(1+\log Y)^{2^j-1}\)
for fixed positive integer j and \(\sum_p1/p\ll1\) over either p-box justify the assertion on G in §1. One proof of the moment bound uses \(\tau^j\le\tau_{2^j}\) pointwise: at a prime power of exponent e, j choices of exponents in \([0,e]\) give e nested subsets of \(\{1,\ldots,j\}\) by thresholding, and the multiplicities of the subsets recover the choices.

**CRT error.** Work first on the star. At fixed labels expand both divisibility conditions \(f\mid q,g\mid q'\) and the two short sums over d,e. For a given \(f,g,d,e\) the complete conditions give at most two classes modulo the lcm of \(p[f,d],p'[g,e],6\), with brackets denoting lcm. This follows directly from \(rs\equiv2\bmod p[f,d]\) and its primed copy: a common factor of the slope and modulus is impossible because r is an odd prime. Each incomplete progression costs \(O(X/R_0)\) by bounded variation when \(r,r'\asymp R_0\), including the two possible log weights and the common star interval. Since \(F_0^2=X^{.001}\), the total error in either box is
\[
        \ll X^{1.998+.001+o(1)}=X^{1.999+o(1)} .                    \tag{5}
\]
Indeed the exponent before adding the marks is \(1+2(.16)+.02+2(.329)\) or \(1+2(.40)+.10+2(.049)\). This calculation uses no independence of actual primality tests.

**Conditional Euler factors.** Start with the unforced s-progression of density \(1/(3pp')\). With respect to this progression let \(\delta(f,g)\) be the density for \(f\mid q,g\mid q'\). It is at most \(2/[f,g]\). All the forcing primes are below every label prime. Away from 2 and 3 each forced prime permits at most one residue of s. A shared prime must divide \(r-r'\); 2 is impossible, and at 3 an allowed test costs \(1/2\). If the conditions are incompatible, omit them. Otherwise condition on the forced classes; local factors remain independent by CRT.

At each prime \(\ell\), let \(a,b,c\) be the conditional probabilities that \(\ell\) divides q, \(q'\), or both, respectively. The signed local generating polynomial on the two divisor sums is
\[
    1-a z_1-b z_2+c z_1 z_2 .
\]
At an unforced prime these are the [B37 §3 factors](../batch37/window.md). At a prime dividing f, \(a=1,c=b\), so the polynomial is
\[
                 (1-z_1)(1-bz_2).                              \tag{6}
\]
For primes dividing g use the transposed formula. A common prime is covered by (6) with \(b=1\). This local zero, not the number of forced rows, pays the signed error.

Divide each polynomial by \((1-z_1/\ell)(1-z_2/\ell)\) and denote the resulting multiplicative coefficients by \(j_{f,g}(i,h)\). This extracts \(\mu(n)/n\) in each variable. Write \(t=[f,g]\). Uniformly for compatible labels one has, with absolute constants,
\[
 \sum_{i,h}|j_{f,g}(i,h)|\ll L^{O(1)}C_1^{\omega(t)},\qquad
 \sum_{i,h}|j_{f,g}(i,h)|(ih)^{1/8}
       \ll \exp(O(L^{1/4})) C_1^{\omega(t)} t^{1/4}.              \tag{7}
\]
Indeed at a forced prime these local costs are \(O(1)\) and \(O(\ell^{1/4})\) by (6) and the geometric series. Away from \(6prp'r'(r-r')\) an unforced prime has \(a=b=1/\ell,c=0\), giving tails \(O(\ell^{-2})\) and \(O(\ell^{-7/4})\); exceptional unforced tails are \(O(\ell^{-1})\) and \(O(\ell^{-3/4})\). There are \(O(L)\) exceptional primes. Thus (7) follows by summing in order of increasing prime. The absolute summation over f,g costs only a fixed power of L, since
\[
 \sum_{f,g}|\lambda_{pr}(f)\lambda_{p'r'}(g)|\,\delta(f,g) C_1^{\omega(t)}
             \le 2\prod_{\ell\le F_0}(1+8C_1/\ell)\ll L^{O(1)} .            \tag{8}
\]
In (7) the extra \(t^{1/4}\le X^{.00025}\) is used only for truncation.

**Both short sums.** Truncate to \(i,h\le X^{.02}\). By (7)–(8) the tail, also when completing the main term, costs at most \(X^{-.0025+.00025+o(1)}\) relative to the unforced density, allowing fixed powers of L. For surviving pairs, each of \(D/i,D/h\) is at least \(X^{.029}\). In the T case, for example,
\[
 \sum_{n\le D/i}\frac{\mu(n)}n\log\frac{q}{in}=1+O_A(L^{-A})
\]
uniformly on the continuous s-interval by the Möbius prime number theorem. Divide this by \(\log q\); similarly for the other leg. Without the logarithm the inner sum is \(O_A(L^{-A})\). Inside the discarded tail use the elementary \(O(L^2)\) bounds for the nonempty inner sums. The total base integral without either log denominator is \(O(X^2/L)\) by B37 §3. Consequently in the \(A_D\) case only \(\mathcal E\) remains. In the T case the completed main coefficient for each \(f,g\) with a forced prime is zero by (6) at \(z_1=z_2=1\). This proves the first two norm estimates of (3).

If \(\lambda_{pr}(1)=0\), then \(\rho(q)\Lambda(q)\) vanishes unless q is a proper prime power, since prime q exceeds \(F_0\). There are \(O(X^{.16+.425}L)\) candidate \((p,q)\) in I and \(O(X^{.40+.31}L)\) in II. Equation (4) and the divisor bound give a power saving for this exceptional part. This proves the final estimate of (3).

By Cauchy in \({\cal G}\) and star restoration, \(\mathcal C(\rho B,G)=\mathcal E\) under the second hypothesis of (3). Set all coefficients to zero except at each \(v\in\mathcal V\), where \(\lambda_{pr}(v)\) is the sign of the corresponding real inner sum in (1). It is a constant for all s once \((p,r,v)\) is fixed. This proves (1).

## 3. What cancels and what cannot be dropped separately

In either box \(D^2<q\) and every \(v\in\mathcal V\) is below D. At \(q=vu\) counted by J, u exceeds D and \(B(q)=-\log_q v\). Hence \(J\le B_-\) and \(\sum_{v\in\mathcal V}1_{v\mid q}B_-(q)\ge J(q)\). On any product of two primes, even a square, \(\Lambda(q)/\log q-T(q)\le0\): for a square here, whose root exceeds D it is \(1/2-1\), and for distinct primes use [B37 §5](../batch37/window.md). Thus \(B_+\) can be positive only at \(\Omega(q)\ge3\).

To obtain a lower bound on \(\mathcal C(J,J)\), first sum J at all rows. Fix p,v and take actual primes u with \(X<pvu\le2X\). The condition \(r\mid pvu+2\) selects the reduced class \(-2/(pv)\bmod r\); neither p nor v equals r. The condition \((s,6)=1\) keeps one of the two unit u-classes modulo 3, and parity holds automatically. Here and below a fraction modulo a prime with invertible denominator denotes multiplication by the inverse. The maximal prime-counting form of Bombieri–Vinogradov on \(3r\) applies for fixed p,v: the u-length \(Y=X/(pv)\gg X^{.5996}\) and \(r\le X^{.10}\). The sum of errors over r is \(O_A(YL^{-A})\), with the same bound under bounded weights of bounded variation in u. Summing over p,v uses their bounded harmonic masses. The main term per triple \(p,v,r\) is
\[
 \frac{\omega_{pr}}{2(r-1)}
       \int_{X/(pv)}^{2X/(pv)}\frac{\log v}{\log(vu)}
                                        \frac{du}{\log u}.
\]
All three prime bands have positive limiting harmonic mass, the row and logarithmic weights are bounded below by positive constants, and q in J has a unique v. Therefore
\[
 \sum_{s,(p,r)\ {\rm at}\ s}\omega_{pr}J(q)\gg X/L,\qquad
 \|J\|_s^2\gg X^2/L^3
\]
by Cauchy and \(\sum_s1/s\ll L\) over the relevant range. Restore the star at power-small cost. Nonnegativity, then (1), give
\[
  \sum_{v\in\mathcal V}{\cal C}(1_{v\mid q}B_-,J)
             \ge {\cal C}(J,J)\gg\mathcal M_X,\qquad
  \sum_{v\in\mathcal V}{\cal C}(1_{v\mid q}B_+,J)
             \ge {\cal C}(J,J)-O_A(X^2 L^{-A}).
\]
This proves (2). In particular the signed cancellation estimate is not an estimate for a set of total cost already below \(H^2\). The same proof of (1) with \(G=B\) or a bounded selection of the second row also applies. It cannot be used to replace \(B_+\) by an independent model.

## 4. Deleting exact small-prime patterns, including a fixed order of the B38 marks

A single marked incidence is not a union. We now delete the union for a smaller cutoff. Let
\[
       \ell_2=\log L,\qquad
       z=X^{10^{-6}(\log\ell_2)/\ell_2},\qquad
       S(q)=\{\ell\in\mathbb P:\ell\le z,\ \ell\mid q\}.
\]
For each \((p,r)\), let \(b_{pr}\) be any real function of a subset of the primes through z, bounded by 1, with \(b_{pr}(\varnothing)=0\). With right side \(O(X^2L^{-440})\) in place of \(\mathcal E\) in (3), one may replace \(\rho\) by \(b_{pr}(S(q))\), with the same empty-set restriction for T and B but none for \(A_D\).

Indeed finite inclusion-exclusion writes this function as a divisor sum with squarefree \(P^+(f)\le z\), coefficients bounded by \(2^{\omega(f)}\), and coefficient \(b_{pr}(\varnothing)\) at 1. For \(a=(\log\ell_2)/\log z\), use
\[
 D_*(q)=\sum_{\substack{f\mid q,\ f>F_0\\f\ {\rm squarefree},\ P^+(f)\le z}}
                                          2^{\omega(f)}.
\]
By (4), it suffices to bound \(\sum_{q\le Y}\tau(q)^2 D_*(q)^2\) with \(Y=2X/p\). For each pair f,g of divisors let \(t=[f,g]\). The bound
\(\sum_{q\le Y,\ t\mid q}\tau(q)^2\ll 4^{\omega(t)}(Y/t)L^3\)
follows by submultiplicativity and the divisor moment estimate. Apply \(1_{f>F_0}\le(f/F_0)^a\) to one leg and drop the other cutoff. This gives
\[
 \sum_{q\le Y}\tau(q)^2 D_*(q)^2
   \ll YL^3 F_0^{-a}
       \prod_{\ell\le z}\left(1+\frac{8+24\ell^a}{\ell}\right)
   \le YL^{-440}                                                   \tag{9}
\]
for large X. Here \(F_0^{-a}=L^{-500}\), and
\[
 \sum_{\ell\le z}\frac{\ell^a-1}{\ell}
 \le\frac{\ell_2-1}{\log z}\sum_{\ell\le z}\frac{\log\ell}{\ell}
 \le (1+o(1))\ell_2 .
\]
The inequality uses convexity in \(\log\ell\); the product has logarithm at most \((56+o(1))\ell_2\) by Mertens. Equation (4), bounded harmonic mass and (3) give the claimed squared norm. If
\(z\) is replaced by \(z'=X^{10^{-6}/\ell_2}\), the choice \(a=(\log\ell_2)/\log z'\) gains \(L^{-500\log\ell_2}\) in place of \(L^{-500}\). In that case the right side is \(\mathcal E\).

In particular write
\(B^{<}=B\,1_{S(q)\ne\varnothing}\), \(B^{>}=B-B^{<}\). We have
\[
 \begin{split}
  {\cal C}(B^{<},B^{<})&\ll X^2 L^{-440},\\
  |{\cal C}(B^{<},B^{>})|&\ll X^2 L^{-218},\\
  {\cal C}(B^{>},B^{>})
   &={\cal C}(1_{\mathbb P},1_{\mathbb P})-\mathcal M_X+o(H^2).         \tag{10}
 \end{split}
\]
Indeed (4) gives \(\|B^{>}\|_s\ll XL^2\), and \(|B|\le 2\tau(q)\). We have suppressed absolute-value signs on the left of upper bounds written with \(\ll\). The first two bounds are valid on the star by the same restoration argument. The last equality uses [B37 (1)](../batch37/window.md); a relative \(o(1)\) error in \(\mathcal M_X\) alone would not justify it.

This union is also a real deletion. Use \((\sqrt z,z]\) for v in the J-test of §3. Its limiting harmonic mass is \(\log 2\), its weight \(\log_q v\gg \log_X z\) and the same BV calculation applies. Consequently
\[
        {\cal C}(|B^{<}|,|B^{<}|)\gg
                     \mathcal M_X(\log_X z)^2\gg H^2\,L/\ell_2^2 .
\]
In particular the quotient by \(H^2\) diverges. This lower bound uses the actual finite cutoff z, not a limit with z fixed first.

**Fixed-order marks.** In [B38](../batch38/sparse.md), let \(\nu(q)\) count the distinct prime factors in \((L^{12},L^{13}]\), and \(k=\lfloor10^{-4}L/\log L\rfloor\). On \(1\le\nu< k\), the B38 function \(F=1_{\mathbb P}-A_D-U\) is exactly \(-A_D\): the integer is composite and has too few marks for U. These prime labels lie below \(z'\). By the \(A_D\) case, for any \(J_0\subseteq\{1,\ldots,k-1\}\),
\[
        \|F\,1_{\nu\in J_0}\|_s^2=\mathcal E,\qquad
        {\cal C}(F\,1_{\nu\in J_0},G)=\mathcal E.                     \tag{11}
\]
For example take exactly one mark, and G equal to F on the other classes and zero on that class. This choice is admissible: \(U\) is nonnegative with squared norm \(\mathcal M_X+o(H^2)\) by B38 (5)–(6), and the other two terms obey (4). The \(\nu\ge k\) classes must **not** be treated as \(-A_D\); the positive comparison U then occurs.

## 5. Where the argument stops

Equation (1) controls a sum over tagged first labels against one common second array. A test chosen jointly from \((p,r,v,p',r')\) need not define that same array. Nor is a perfect signed sum for first incidences a perfect sum for their union. For a cutoff \(X^\theta\) the direct double short-divisor endpoint estimate in (5) would require \(1.998+2\theta<2\) if each forcing product were allowed that full length. In particular a fixed-band union cannot be handled by freely expanding *all* its products at that cost. The estimate in (9) also loses its fixed log saving for fixed positive \(\log_X z\) with the displayed choice of a.

Most importantly, after (10), the unmarked products \(q\) still include semiprimes with both factors above D, contributing \(-1\), and products with the other sign (for example three factors near exponent .28 in box I, with a permitted total exponent). There is no first forced prime on which to use (6). If both legs instead retain prime tests, the two primalities are at \(q=(rs-2)/p\) and \(q'=(r's-2)/p'\) on that same s, not one residue condition of bounded length. Nothing above supplies an upper estimate on \({\cal C}(B^{>},B^{>})\) at \(o(H^2)\), let alone on the whole B36 test. This is the stopping point, not an impossibility assertion for different methods.

See [forced_check.py](forced_check.py) for finite tests of the local conditioning, the choice of signs and the row-pair indexing.
