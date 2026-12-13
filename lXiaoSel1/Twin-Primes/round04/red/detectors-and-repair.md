# R4 red: what distinguishes a Liouville label, and a localized repair

**Scope.** This is an information-separation argument, not a statement about the frequency of actual twin primes. No formalization. We use the [R2 notation and unconditional budget](../../round02/lead/handoff.md) and the [R3 sieve construction](../../round03/sieve/r3-parity-full-bv.md). References to Hughes compare resolutions against that preprint's stated results, not an audit of all its inputs or formal claims. The non-unit-class detector, the repair, and the discrepancy estimates for the repair do not rely on Hughes.

Put \(m\in I=(X,2X]\), \(n=m+2\), \(L=\log X\), \(a=.175\), \(S=2\prod_{\ell>2}(1-(\ell-1)^{-2})\), \(H=SX/L^2\),
\(E_j=\{m\in I:P^-(m)>X^a,\ \Omega(m)=j\}\), \(c_2=\log(33/7)\); products indexed by \(\ell\) run over primes. Use \(\theta(n)=(\log n)1_{\mathbb P}(n)\) and \(\lambda(m)=(-1)^{\Omega(m)}\). On the scales below \(\theta\) can be replaced by \(\Lambda\), except for exact claims of Boolean labels and the explicit contribution from prime powers.

## 1. A non-unit-class test at the exact support

For any \(0<\beta<1\), the true prime log labels vanish for every non-unit residue \(b\bmod d\), \(1<d\le X^\beta\). For von Mangoldt we even have
\[
 \sum_{1<d\le X^\beta}\max_{(b,d)>1}
 \sum_{\substack{m\in I\\ n\equiv b\bmod d}}\Lambda(n)
 \ \le\ X^\beta\log(3X).
 \tag{N}
\]
Fix a prime \(\ell\mid(b,d)\). Every contributing n is a power of this very same prime, whose total weight up to \(3X\) is at most \(\log(3X)\). Nonnegativity allows any further restriction to \(m\in E_j\). The usual maximal Bombieri–Vinogradov (BV) bound restricts to **unit** classes and does not imply (N) for general nonnegative labels.

For \(Z\to\infty\), \(\log Z\le L/(\log L)^2\), let
\[
 W_Z(n)=1_{P^-(n)>Z}\prod_{\ell\le Z}(1-1/\ell)^{-1}.
\]
Whenever the labels on \(E_2\) equal \(2W_Z(n)\), their total there is
\[
 (2Sc_2+o(1))X/L. \tag{1}
\]
Indeed \(|E_2|\sim c_2 X/L\) by summing \(m=qr,\ q\le r\) prime via PNT. For fixed q the r interval lies below \(2X/q\), with \(X/q\gg\sqrt X\); all r in it exceed Z. Exclude \(r\equiv-2/q\bmod\ell\) for odd primes \(\ell\le Z\). Use ordinary prime BV in r at both endpoints with inclusion-exclusion cut after \(J=\lceil(\log L)^{3/2}\rceil\) prime factors. The moduli are \(Z^{J+1}=X^{o(1)}\); the discarded main term is bounded relatively by \((\sum_{2<\ell\le Z}1/(\ell-1))^J/J!\), smaller than any fixed inverse power of L; BV errors are \(O_A((X/q)L^{-A})\) including the normalization. The surviving product is \(2\prod_{2<\ell\le Z}(1-(\ell-1)^{-2})\to S\). The sum of \(1/q\) is bounded in the fixed exponent band. This also proves (1) for the localized repair below.

For every fixed \(0<\epsilon<1/2\) the number of \(m\in E_2\) with \(P^-(n)>X^\epsilon\) is \(O_\epsilon(X/L^2)\): apply the dimension-two upper sieve to \(m,m+2\) at a small fixed power below both \(\epsilon\) and a. A squarefree modulus has \(\le2^{\omega(d)}\) roots and an endpoint error of at most that size, so a sufficiently small power level absorbs the error. The product at the sieving cutoff has order \(L^{-2}\). As \(\|W_Z\|_\infty=O(\log Z)=o(L)\), only \(o(X/L)\) weight can remain on those n. Hence
\[
 \sum_{Z<\ell\le X^\epsilon}
 \sum_{\substack{m\in E_2\\\ell\mid n}} 2W_Z(n)
 \ \ge\ (2Sc_2+o(1))X/L. \tag{2}
\]
This is an obstruction even for arbitrarily small **fixed** exponents. It also holds for any nonnegative labels with the mass (1), height \(o(L)\) on \(E_2\), and no output factor up to Z. A random Boolean rounding with the same means still fails with high probability: sum the weights over the union of the offending classes, counting each output once. Independent bounded summands give fluctuations \(O(L^2\sqrt X)=o(X/L)\). No inference for **all** deterministic spiky labels follows merely from their height.

## 2. How far would the most direct repair of (N) have to go?

Suppose instead \(0\le Y(n)\le\log n\) obeys (1) in total on \(E_2\) and passes the weak consequence \(\sum_{\ell\le X^\beta}\sum_{\ell\mid n}Y(n)=o(X/L)\), \(\beta=.495\). Except for \(o(X/L)\) weight, n is a prime or a product \(pr\) of two primes \(X^\beta<p\le r\) (multiplicity allowed). In the latter case we only require \(P^-(pr-2)>X^a\), dropping the requirement of exactly two input factors. For a fixed such p, majorize by all primes r with \(X+2<pr\le2X+2\) and \(pr-2\) free of odd primes up to \(z=X^{.12}\). Apply the one-dimensional upper linear sieve at \(D=X^{.24}\), \(s=2\), to these primes r. At each odd \(\ell\le z\) the forbidden reduced class has density \(1/(\ell-1)\) since \(p>z\). The product is \((S e^{-\gamma}+o(1))/\log z\); \(F(2)=e^\gamma\). The ordinary BV remainder is \(O_A((X/p)L^{-A})\) uniformly in p because \(X/p\gg X^{1/2}\) and \(.24<.25\). PNT and prime partial summation therefore give an upper bound
\[
 \left(\frac1{.12}\int_\beta^{1/2}\frac{du}{u(1-u)}+o(1)\right)H
 =\left(\frac{\log(.505/.495)}{.12}+o(1)\right)H < .167 H.
 \tag{3}
\]
The p range extends to \(\sqrt{2X+2}\), changing only \(o(H)\). The limsup form of the linear sieve constant suffices, taking the sieve approximation error to zero after X tends to infinity. See also [the balanced endpoint argument](../../round02/root/balanced-endpoint.md), here with the opposite shift and a prime-variable BV sieve.

Consequently
\[
 N(E_2)=\#\{m\in E_2:n\in\mathbb P\}
 \ \ge\ (2c_2-\log(.505/.495)/.12-o(1))H>2.93H.
 \tag{4}
\]
If the same family passes every \(\beta<1/2\), let \(\beta\uparrow1/2\) after the liminf to obtain at least \(2c_2\) in that normalization. These are **necessary conditions** on such a repair; (4) is not known here to be impossible. The [R2 sufficient target](../../round02/lead/handoff.md) is an upper bound \(N(E_2\cup E_3)<2.6479H\) with slack; it is not available as an input. Thus a trivial true support test detects the surrogate but does not solve the needed estimate.

Using \(\sum_{d\mid n}\Lambda(d)=\log n\) on every n with all proper divisors evaluated genuinely would force the actual \(\Lambda(n)\), not an intermediate theorem. Summing that exact replacement against the desired shell incurs the long signed tail of [R2](../../round02/red/mobius-tail.md). The global second moment also detects the unrounded unmasked surrogate, by \(\sum\Lambda^2\sim XL\) versus height \(o(L)\) times mass \(O(X)\). It does not persist as a leading-order detector under log-Boolean rounding.

## 3. A repair invisible at currently stated global phase precisions

The unmasked model \(W_Z(n)(1+\lambda(m))\) has its own mass as its correlation with \(\lambda(m)\). If the mass is \((1+o(1))X\), this already violates the one-sided upper bound \(o(X)\) implied by [Hughes, Corollary 10](https://arxiv.org/html/2612.15815v1#S1) with shift \(-2\), by partial summation. That preprint states the stronger \(O_\eta(XL^{-1/2+\eta})\), but not for the fixed-power rough slice at its natural scale. The paper lists external hypotheses for its formal statements in §1; this note does not claim independent verification of that development.

Now take exactly \(Z=\exp(L/(\log L)^2)\), \(R(m)=1_{P^-(m)>Z}\) and
\[
 B(n)=(1-R(m))\theta(n)+R(m)W_Z(n)(1+\lambda(m)). \tag{5}
\]
Each scale has its own labels. The cutoff is larger than all the prime bands in [Hughes §2](https://arxiv.org/html/2612.15815v1#S2) but smaller than every fixed positive power of X. Thus **any test supported where the shifted integer m has a marked band prime is literally unchanged** for this shift. The repair agrees with the raw parity model on every fixed positive power rough shell: it gives no prime-input hits, no \(E_3\) hits, and (1) on \(E_2\). It still violates (N). The number Z here prepares the false labels; it is not the smaller w in Hughes' comparison.

For every fixed integer \(C\ge1\),
\[
 \sum_{m\in I}d_C(m)\,|B(n)-\theta(n)|
 \ll_C \frac{X(\log L)^{2C+4}}L .
 \tag{6}
\]
To see this, extract any prime divisor \(p>Z\) of \(m=rp\) where \(R=1\), allowing overcount. Then \(P^-(r)>Z,\ r\le 2X/Z\) and \(d_C(rp)\le C d_C(r)\). Both p and \(rp+2\) are free of primes through Z whenever a nonzero difference is possible. For each such r a two-dimensional upper sieve on the p variable at \(Z^\xi\) for a sufficiently small constant \(\xi>0\) gives \(O(X/(r\log^2 Z))\) integers: one forbidden residue at 2, two at every odd prime up to \(Z^\xi\), independent of r. The length is \(X/r\ge Z/2\), hence e.g. a small fixed power of Z as level handles root-count remainder uniformly. Multiply by \(O(L)\) for the height and use
\[
 \sum_{P^-(r)>Z,\ r\le 2X/Z}\frac{d_C(r)}r
 \le\prod_{Z<\ell\le2X}(1-1/\ell)^{-C}
 \ll_C (L/\log Z)^C .
\]
For unit-bounded tests one can sharpen (6) directly to \(O(X/\log Z)\) by applying the dimension-two sieve to \(m,n\) for the model and the one-dimensional prime-variable upper sieve to \(n-2\) for primes n (ordinary BV at \(D=Z^2=X^{o(1)}\)). Both estimates apply to arbitrary subintervals by positivity.

Here is the exact comparison:
* Every bounded phase, including shifts other than \(-2\), sees at most \(O(X(\log L)^2/L)=o_\eta(XL^{-1+\eta})\) change for fixed \(\eta>0\). In particular [Hughes Theorem 3 and Corollary 11's absolute comparison](https://arxiv.org/html/2612.15815v1#S1) do not exclude (5), **at the scale of the dyadic block**. Proposition 4 is an existence lower bound on worst-case error for genuine primes, not a uniform upper bound at \(X\log L/L\).
* For functions on **m** bounded by \(d_C(m)\), (6) is beneath Theorem 5 and even Theorem 7 at any fixed positive \(\eta\): (1.1) there with \(y=2,\ y'=x\asymp X\) makes the allowed error at least a constant times \(XL^{-1+\delta/2+\eta}\). No claim is made about divisor-bounded functions at unrelated affine shifts or about sharper specialized divisor asymptotics.
* Corollary 10's rough squarefree sign comparison assumes \(\log Z_0\le L^{1/2-2\eta}\). On dividing log weights by \(\log n\) the change is \(O(X(\log L)^2/L^2)\), smaller than the claimed tolerance \(L^{-\eta}\pi(X)/\log Z_0\). Its cutoff cannot be set equal to \(X^{.175}\). This is a comparison of the errors for scale-X cumulative statements; the paper is not invoked for an additional short-interval theorem.
* None of this preserves bounds \(o(X/L)\) on arbitrary bounded tests, or resolves the signed budget \(.49 S X/L\). No \(\eta\) is sent to zero as a function of X.

One may turn (5) into log-Boolean labels by independent rounding **only** at \(R=1\), as in [R3 §4](../../round03/sieve/r3-parity-full-bv.md). In addition to its polynomial family of interval and shell events, impose concentration on the single nonnegative sum of rounded weights on R multiplied by \(d_C(m)\). It is within \(o(X/L^A)\) of its mean for each fixed A and C, since \(d_C(m)=X^{o_C(1)}\) and independent bounded summands have variance \(O(X^{1+o(1)})\). This preserves the bound (6) by the positive majorants in its proof, not by a union bound over all multiplicative functions. Include the unweighted sum on R separately for its sharper bound. For a common family as C varies, use a slowly increasing finite set of C by diagonalization. No rounding changes any marked m.

## 4. The repair retains maximal BV in reduced classes

For any fixed \(\alpha<1/2\), all fixed \(A>0\), the deterministic means in (5) satisfy
\[
 \sum_{d\le X^\alpha}\max_{(b,d)=1}\sup_{J\subset I}
 \left|\sum_{m\in J,\ n\equiv b(d)}B(n)-|J|/\varphi(d)\right|
 \ll_{A,\alpha} X/L^A. \tag{7}
\]
Here J runs over intervals. The signed part \(R W_Z\lambda(m)\) follows from [R3 §§2–3](../../round03/sieve/r3-parity-full-bv.md), with both cutoffs Z and joint order \(J_0=\lceil(\log L)^{3/2}\rceil\). Indeed \(Z^{2J_0+1}=X^{o(1)}\), the reciprocal prime sum is \(O(\log L)\), hence the factorial tail still beats every log power, and the normalization is now \(O(L)\). The reduced Liouville BV used there is the classical statement on p. 1 of [Shao](https://arxiv.org/pdf/1607.01814v2#page=1); use the intervening level \((\alpha+1/2)/2\) in place of .498. A large \((b-2,d)\) is explicitly factored out in that argument, not assumed absent. Ordinary BV treats \(\theta\); the difference \(\theta-\Lambda\) costs \(O(X^{\alpha+1/2}L^2)\) even by summing trivially in d.

It remains to prove the zero main term for \(R(W_Z-\theta)\). Truncate the exclusion of odd primes through Z in m at \(J_0\) factors. Even n give zero for both labels. For each squarefree h in this expansion, \(h\mid m\) and \(n\equiv b\bmod d\) are incompatible or give a single **reduced** class modulo \(k=[h,d]\le X^{\alpha+o(1)}\). Here h is odd and the class is 2 modulo h. Each k arises from at most \(\tau(k)^2\) pairs. The true prime discrepancy is summable to every inverse log power after this multiplicity by BV, Cauchy–Schwarz, the bound \(O(XL/k)\) for each maximum and fixed divisor moments.

For any reduced class \(c\bmod k\), direct Bonferroni counting for \(W_Z\) at the same order gives
\[
 \sum_{m\in J,\ n\equiv c(k)}W_Z(n)
 =\frac{|J|}k\prod_{\ell\le Z,\ \ell\mid k}(1-1/\ell)^{-1}
 +O_A(X/(kL^A)+X^{o(1)}).
\]
The omitted primes dividing k contribute a relative \(O(L/Z)\) to the difference from \(|J|/\varphi(k)\); that too is summable. For the first truncation's Bonferroni remainder (each term nonnegative), use these same discrepancy bounds on the next layer \(j=J_0+1\). Its main contributions total at most
\[
 \ll X(\log L)\sum_{\omega(h)=j,\ h\ {\rm squarefree},\ P^+(h)\le Z}
 \sum_{d\le X^\alpha}\frac1{[d,h]}
 \ll XL(\log L)\frac{(2\sum_{\ell\le Z}1/\ell)^j}{j!}
 \ll_A X/L^A,
\]
since \(\sum_{d\le X^\alpha}1/[d,h]\le(1+L)\tau(h)/h\). This proves (7). As in R3, independent log-Boolean rounding adds at most \(O(L^2\sum_{d\le X^\alpha}\sqrt{X/d})=o(X/L^A)\) on a common high-probability event. One can diagonalize over a countable sequence \(\alpha\uparrow1/2\).

**Bottom line.** Genuine fixed-power output support rules out the displayed model; full reduced BV plus the quoted shifted tests at their stated precisions still do not, even jointly. This does not transfer any lower or upper bound for true shifted primes. A useful new theorem must exploit the output support or an equivalently sharp signed input without charging for a disguised copy of the desired estimate.
