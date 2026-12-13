# Audit of the rough Liouville model and its conductor range

12 December 2026. Reviewer nt_scout, audit 48. The three fixed hashes matched. The [model under review](rough-parity-model.md) has SHA-256 f33f54c0083854a94a598ede78430083f6c075964b88166cd55e8061dafea351. The inputs are [the marked test](marked-window.md) and [the Möbius boundary](mu-window.md).

**Verdict.** The stated paper claims pass under their stated hypotheses. In particular (1) is per divisor and (2) is a sum of maximal discrepancies. The error in (3) for general residues is essential to the stated range of that proof. The interval for the leading boundary coefficient is correct. Section 5 gives a separate unconditional deduction of (1), (2) and the boundary formula via the uniform theorem of Granville and Shao. That deduction is additional work for independent review. It does not remove the GRH input from the proof of (5) or of the full arbitrary-residue assertion (3).

## 1. Actual support

Write $x=N/2$, $L=\log x$, $y=\exp(L^{1/10})$, $W=\exp(L^\beta)$ with $1/10<\beta<1$. On $x/2<n\le x$, $b_n$ is the Cramér weight with sieve primes strictly below $y$, normalized by $S(N)$. The Euler product at odd primes gives an absolute positive lower bound for $S(N)$. Hence $b_n\ll L^{1/10}$. The function $F(n)=(-1)^{\Omega(n)}1_{P^-(n)>W}$ is completely multiplicative, including at repeated factors and with $F(1)=1$. In particular $a_n^*=b_n(1+F(n))$ lies in $[0,2b_n]$ and is zero at primes, since $W<x/2$ eventually. The upper bound on fixed rough regions follows directly from the model asymptotic in the Möbius window.

The signed difference $w_n^*=b_n F(n)$ is identically zero when a prime $\le W$ divides $n$. The upper limit for mark primes in the marked paper uses $\log N$ in place of $\log x$. For each fixed $\theta<\beta$, $(\log N)^\theta<L^\beta$ eventually. This proves the exact hit statement even with arbitrary weights on those positions. Only the actual band primes enter this comparison. It does not require the internal auxiliary sieve level in the marked proof to be below $W$. The choice $\beta=1/2$ works for each fixed $\theta<1/2$ with onset depending on $\theta$. It gives no assertion for all sequences of marks of arbitrary subpower size or for translated products.

## 2. Character estimates in the draft

### 2.1. Principal characters

For $q\le x^2$, the number of its distinct prime factors is $O(L)$. Excluding nonunits from the rough sum costs $O(XL/W)$, by counting multiples of primes above $W$ dividing $q$. The cost of replacing Liouville by Möbius on rough inputs is at most $\sum_{p>W}X/p^2=O(X/W)$. Prime-power evaluation verifies the convolution
\[
 \mu\,1_{P^->W}=\mu*1_{P^+\le W}.
\]
The terms with smooth divisor $s\le\sqrt X$ cost $\ll X(\log W)e^{-c'\sqrt{\log X}}$ by the ordinary Möbius prime number theorem and the smooth harmonic sum. For larger smooth divisors use exponent $1/\log W$ in Rankin's bound. The product is $L^{O(1)}$ by $p^{1/\log W}\le e$, treating the finitely many small primes separately. The other exponential saving is $\exp(-(\log X)/(2\log W))$. When $X\ge\frac14\exp(L^{\beta+\delta})$ with fixed $\delta>0$, both savings beat every fixed power of $L^{-1}$. This proves (4) for the principal character of every indicated modulus without a conductor saving or GRH.

### 2.2. Nonprincipal characters

The partial sums of any nonprincipal character modulo $q$ are bounded by $q$ by periodicity, giving $|L(s,\chi)|\ll q(1+|s|)$ on the draft's right half-plane. The inducing primitive character is nonprincipal as well. GRH gives zero-freeness for $\Re s>1/2$ and the finitely many omitted Euler factors have zeros only on $\Re s=0$. There is no pole at 1. Thus a holomorphic logarithm with the prescribed Euler value exists on the whole simply connected region.

On the disk about $2+it$ of radius $3/2-\eta_0/8$, the real part of the logarithm has upper bound $O(\log(x(2+|t|)))$ and the center value is bounded. Borel–Carathéodory on radius $3/2-\eta_0/4$ leaves a margin $\eta_0/4$ to the radius $3/2-\eta_0/2$. Cauchy gives the stated bound for $L'/L$ at $\sigma\ge\sigma_0=1/2+\eta_0/2$ up to 2, followed by absolute convergence to the right. The logarithm uses the actual modulus bound $q\le x^2$ and no assumption on the ratio of modulus to conductor.

For half-integer $H\ge2$, $c=1+1/\log H$, and $T=(xH(2+|t|))^{10}$, the truncated integral for $-L'/L(s+it,\chi)$ has error bounded by a constant times
\[
 \sum_{n\ge1}\Lambda(n)(H/n)^c\min\{1,(T|\log(H/n)|)^{-1}\}
            \ll H\log^2(2H)/T.
\]
Use $|\log(H/n)|\gg |n-H|/H$ for $n\asymp H$, sum reciprocal half-integer distances and use absolute convergence elsewhere. The horizontal bound is $O_{\eta_0}(H\log(xH(2+|t|))/T)$, and the vertical bound at $\sigma_0$ costs $O_{\eta_0}(H^{\sigma_0}\log^2(xH(2+|t|)))$ including the integral of $1/|s|$. The contour crosses no pole. Removing prime powers costs $O(\sqrt H\log^2(2H))$. The estimate applies to a real cutoff by using a half-integer with the same summation set.

Put $\sigma_1=1/2+\eta_0$. Partial summation of the resulting log-weighted prime sum uses the weight $v^{-\sigma_1}/\log v$ with the oscillation already in the partial sums. The exponent gap is $\eta_0/2$. In particular, for $|t|\le x^5$, the endpoint term and the integral
\[
 \int_W^\infty v^{-1-\eta_0/2}\log^2(xv(2+|t|))\,dv
        \ll_{\eta_0} W^{-\eta_0/2} L^2
\]
give the claimed linear logarithm bound. Larger real parts follow by the same estimate on partial tails and an extra decreasing weight. On compact subsets of $\Re s>\sigma_0$ the positive exponent gap yields locally uniform convergence. The higher log powers cost $O_{\eta_0}(\sum_{n>W}n^{-1-2\eta_0})=O_{\eta_0}(W^{-2\eta_0})$ for $\Re s\ge\sigma_1$. The Euler product has the correct plus sign inside the inverse factor for Liouville. Its logarithm is $o(1)$ in the prescribed rectangle, so the modulus is at most two there eventually.

The second Perron argument at $\lfloor X\rfloor+1/2$ and height $x^4$ stays within that rectangle when shifting to $\sigma_1$. Its coefficients have modulus at most one. The horizontal and truncation costs are $O(X\log(2X)/x^4)$ for $2\le X\le x$, and the new vertical line costs $O(X^{1/2+\eta_0} L)$. This proves (5) with the claimed conductor uniformity. For smaller $X$ the bound is immediate.

## 3. Residues, the maximal norm and projection to units

Take $n\equiv b\bmod d$, $g=(b,d)$, $D'=d/g$, $b'=b/g$, $X=x/g$. A small prime dividing $g$ kills the entire sum. Otherwise $n=gm$ gives $F(n)=(-1)^{\Omega(g)}F(m)$, also when $(g,m)>1$. The residual class $b'\bmod D'$ is reduced, with $D'=1$ allowed. Among sieve primes, those dividing $N$ automatically pass on $F(m)\ne0$ and those dividing $D'$ are fixed by the residual class. If a fixed condition fails the answer is zero. At the remaining primes $p<y$ we have $p\nmid gND'$, so $e\mid N-gm$ defines one reduced residue modulo every selected product $e$. Combined with the original condition it gives precisely one reduced class modulo $D'e$.

For even $j\asymp C_A\log L$, the difference of the two Bonferroni polynomials through degrees $j-1,j$ bounds the absolute error pointwise, even after the signed factor because $|F|\le1$. Summing the nonnegative degree-$j$ gap over $m$ gives a bound
\[
 \frac{X}{D'}\,\frac{(\sum_{p<y}p^{-1})^j}{j!}+O(E),
 \qquad E=y^j=\exp(O_A(L^{1/10}\log L)).
\]
Take $C_A$ large to give $L^{-A-4}$ in the first term. The endpoint error counts at most $E$ distinct products. The same count controls the number of terms in a bracket. Every $D'e$ is at most $x^2$ eventually.

For $X\ge \exp(L^{\beta+\delta})$ the endpoints in the original scale $[X/2,X]$ qualify for (4). In each character expansion the principal term has coefficient $1/\varphi(D'e)$. Its sum before normalization is at most
\[
 O\left(\frac{X}{D'}L^{-A'}\frac{D'}{\varphi(D')}\prod_{p<y}(1-1/p)^{-1}\right)
              \ll (X/D') L^{-A'+2}.
\]
The $O(\varphi(D'e))$ nonprincipal terms cancel their count against the denominator in the upper estimate using (5), without counting inducing representatives a second time. Including normalization, their cost is $O(E L^{1+1/10}X^{1/2+\eta_0})$. All conclusions hold for arbitrary interval endpoints because the character estimates apply to both endpoints with the same constants.

For $d\le x^{1-\epsilon}$ one has $X\ge x^\epsilon$. Choose $\eta_0=\eta/2$ and absorb $E L^{1+1/10}$ in $X^{\eta/2}$. Taking $A'>A+5$ proves (3). For all residues with $d\le x^{1/2-\epsilon}$ take $\eta<\min(\epsilon,1/4)$ to absorb $X^{1/2+\eta}$ into $x/(d L^A)$. At $b=0$ we have $g=d$, $D'=1$ and $X=x/d$. Even for $d\le x\exp(-L^{\beta+\delta})$, $E=X^{o(1)}$ and $\eta_0=1/8$ suffices to give (1). This is genuine per-divisor control. Summing the suprema separately with $\tau_k(d)$ costs $\sum_{d\le x}\tau_k(d)/d\ll_k L^k$, giving (2) even up to the extended endpoint. The same reasoning for (3) actually works whenever $X\ge\exp(L^{\beta+\delta})$, keeping its additive error. If $D'\le X^{1/2-\rho}$ for fixed $\rho>0$, the error can be absorbed by taking $\eta<\rho$.

For $a^{**}-b'$ the signed term is exactly $w^*1_{(n,N)=1}$. When $(d,N)>1$ the divisor sum vanishes. For $(d,N)=1$ the additional deletions have some $p\mid N$, $p>W$, so their total weight is $\ll (x/d)L^{1+1/10}/W$. In a general class a forced common prime annuls the sum, and the remaining primes of $N$ that can divide $n$ do not divide $d$. CRT costs $x/(dp)+1$ per prime, acceptable in (3). If the comparison remains the original $b$, replace $p>W$ by $p\ge y$ for the extra model loss. The aggregate bound follows from
\[
 \sum_{d\le x}\frac{\tau_k(d)}{[d,p]}
 \le (1+k)L^{k}O_k(1)/p
\]
by splitting at $p\mid d$ and using $\tau_k(pe)\le k\tau_k(e)$. Multiplying by $xL^{1/10}$ and summing over $p\mid N$, $p\ge y$ gives the paper's $O_k(xL^{k+2}/y)$. Fixed divisor-bounded tests also lose only $xL^{O(1)}y^{-1/2}$ by Cauchy and fixed divisor moments.

The per-modulus caveat with the original $b$ is necessary. For $N=2p^3$, $x=p^3$, $d=p$ with $p$ a growing odd prime, $a^{**}$ vanishes on all multiples of $p$. Since $p>y$, inclusion-exclusion for $b$ over these multiples gives $\sum_{p\mid n}b_n\sim x/(2p S(N))$, with $S(N)\asymp1$. Indeed none of the sieve primes divides $p$ and the retained bracket moduli are $x^{o(1)}$. This contradicts the per-modulus saving if one were to assert it for this mixed pair and arbitrary $d$.

## 4. Boundary size and sign

Use the Möbius paper's $\nu=.1515$, $0<\varepsilon<10^{-4}$, $z=x^{\nu-2\varepsilon}$, $D=x^{1/2-\varepsilon}$, $Y=x^{1/2-2\varepsilon}$ and $\Pi=x/(2L)$. The coefficient $\mu(d)1_{d_+\le Y}$ is bounded by one. By (2), the full $w^*H$ sum is $o_\varepsilon(\Pi)$. Least-prime pairing gives the exact hard boundary on $P^-(n)<z$, so $\mathcal M_\varepsilon^*$ is minus the remaining rough sum, up to this negligible error.

For large $x$, $z>W$. On the rough range $w_n^*=(-1)^{\Omega(n)}b_n$. Repetitions cost $O(x^{1-\nu+2\varepsilon}L^{O(1)})$ by the square-divisor bound and the bounded number of factors. All relevant log coordinates are above $.15$. The model estimate of [the Möbius paper §2](mu-window.md) charges $O(\varepsilon\Pi)+o_\varepsilon(\Pi)$ for deletion and restoration of fixed cutoff and proper-subset strips of width $10\varepsilon$. Only the model asymptotic is needed here. Away from the strips complementary subsets give zero on even factor counts. On odd counts the initial minus sign cancels the Liouville sign. Hence the prime contribution is $+1$, the three-factor contribution is $-2$ on balanced triples and zero elsewhere, and the five-factor contribution is $6-2R$. With $J=2\int R\,dV_5$ this gives
\[
 \mathcal M_\varepsilon^*/\Pi=B_3+6I_5-J+O(\varepsilon)+o_\varepsilon(1).
\]
Using the outward table of [the Möbius paper §4](mu-window.md), I obtain in units of $10^{-9}$
\[
 71750047+6(4109880)-2061697=94347630,\qquad
 71903677+6(4111116)-2060132=94510241.
\]
These enclose the leading coefficient. At a fixed $\varepsilon$ the two error terms remain. The erased version has the same leading coefficient by the absolute cost of the lost entries against $|H(n)|\le\tau(n)$. This is a genuine positive boundary for the artificial weights.

## 5. Additional deduction removing GRH from the divisor conclusion

The following argument is independent of the assertion for individual nonprincipal characters. It gives (1) including the extended endpoint, (2) and the calculation in §4 with classical unconditional inputs. It uses an average over the auxiliary sieve moduli **at a fixed original divisor $d$**. It is proposed here for separate review.

### 5.1. An averaged estimate uniform in the moving roughness threshold

I use [Granville and Shao, *When does the Bombieri–Vinogradov theorem hold for a given multiplicative function?*, Theorem 2.1, p. 4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FDFD27B36BF017F5F7B246E274D44622/S2050509418000142a.pdf/when-does-the-bombieri-vinogradov-theorem-hold-for-a-given-multiplicative-function.pdf#page=4). This is their uniform form, allowing the function to depend on the outer variable. Use their discrepancy
\[
 \Delta(f,U;q,a)=\sum_{\substack{m\le U\\m\equiv a\ (q)}}f(m)
             -\frac1{\varphi(q)}\sum_{\substack{m\le U\\(m,q)=1}} f(m),
 \qquad (a,q)=1 .
\]
At any endpoint $\frac14\exp(L^{\beta+\delta})\le R\le x$, put $l=\log R$. Thus $l\gg L^{\beta+\delta}$ and $\log W/l\ll L^{-\delta}$. I claim for each fixed $P>0$ that for some fixed $B_0$ one has
\[
 \sum_{q\le R^{1/2}/l^{B_0}}\max_{(a,q)=1}|\Delta(F,R;q,a)|
                     \ll_{P,\beta,\delta} R L^{-P}.                   \tag{A}
\]
Choose their exponent $A_0>1+(P+1)/(\beta+\delta)$, their auxiliary epsilon 1, $\gamma=2A_0+7$, $R_0=R/l^\gamma$, and $Q=R^{1/2}/l^{B_0}$ with $B_0>A_0+5$ sufficiently large as below. For the application at this endpoint use the same $F$ with the original $W$ throughout. Its local logarithmic derivative coefficients are $F(p)^j\log p$ at $p^j$, so it belongs to their class $\mathcal C$.

**Prime input.** On primes $F(p)=-1_{p>W}$. The ordinary prime-counting Bombieri–Vinogradov estimate with any fixed logarithmic saving follows by removing powers and partial summation from [Sedunova, Theorem 1.1, p. 636](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3), taking a sufficiently large log loss in the level. More explicitly the powers cost $O(Q\sqrt U\log^2 U)$ before partial summation, and replacing the common prime-counting main term by the reduced-class average costs at most the same maximum-error estimate, by averaging. For $R_0\le U\le R$ one has $Q\le U^{1/2}l^{-B_0+\gamma/2}$ and $\log U\asymp l$. Take $B_0$ large enough to give total discrepancy $O(Ul^{-A_0-2})$ there. Removing primes at most $W$ costs at most $2QW\le R^{1/2+o(1)}$ in the modulus sum. This pays for the required bound $U/(l^{A_0}\log(R/R_0))$ in their (2.1).

**Siegel–Walfisz input.** For all $\sqrt R\le U\le R$ and any fixed $C>0$,
\[
 \sup_{\alpha\in\mathbb R}\left|\sum_{m\le U}F(m)e^{2\pi i\alpha m}\right|
                            \ll_{C,\beta,\delta}U l^{-C}.              \tag{B}
\]
Indeed replace Liouville by Möbius on rough integers as in §2.1, at cost $O(U/W)$. Expand the smooth convolution and use [Davenport's bound as stated by Green and Tao, (1.3)](https://aif.centre-mersenne.org/item/10.5802/aif.2401.pdf#page=4) for the inner Möbius sum at frequency $s\alpha$ when the smooth divisor $s\le\sqrt U$. Here $\log(U/s)\gg l$, and the harmonic cost $\ll\log W\ll l$ is absorbed by an extra two powers. For $s>\sqrt U$ the Rankin tail is $O(UL^{O(1)}\exp(-cL^\delta))$ since $\log U/\log W\gg L^\delta$. This proves (B) without any conductor hypothesis. Detect any residue by averaging $q$ additive characters with coefficient $1/q$. The same bound follows for the class sum, and for the principal correction by averaging the reduced class sums. Taking $C=A_0+2B_0$ verifies the second hypothesis of Theorem 2.1 over its entire interval.

The theorem now gives $O(R l^{1-A_0})$, which implies (A) by our choice of $A_0$. No multiplication by the number of possible endpoints has been used.

### 5.2. Return to the given divisor, without averaging in it

Fix $d\le x\exp(-L^{\beta+\delta})$ and $I$. If $F(d)=0$ the sum vanishes. Otherwise $n=dm$, $X=x/d$, and the residual modulus $D'$ of §3 is 1. For every retained bracket product $e$ the test is a single reduced class $m\equiv N d^{-1}\bmod e$. All the products are distinct and
\[
 e\le E=\exp(O_A(L^{1/10}\log L))=X^{o(1)} .
\]
Both endpoints $R$ of the $m$ interval, adjusted by at most one to represent either convention, satisfy $R\asymp X$ and the lower threshold of §5.1. They are common to all $e$. In particular $E\le R^{1/2}/(\log R)^{B_0}$ for both endpoints. Apply (A) twice with $P>A+5$ and enlarge the set of moduli to all $q\le Q$ after taking absolute values. The two sums of discrepancies are $O(X L^{-P})$. The principal corrections have total absolute value $O(X L^{-P} C_y)$ by the unconditional (4) and $\sum_e1/\varphi(e)\le C_y$. Multiplying by $C_y/S(N)$ and adding the signed bracket error of §3 gives $O_{\beta,\delta,A}(X L^{-A})$.

The constants are uniform in the fixed choices of $I,d$, so taking $\sup_I$ for each $d$ is legitimate. This proves (1), and hence (2), without a GRH assumption. The upper range $d\le x^{1-\epsilon}$ is included by fixing any $0<\delta<1-\beta$ and taking $x$ sufficiently large. The same transfer in §4 now gives the boundary formula unconditionally. The proof would not give a factor $1/D'$ on the discrepancy error in a general residue class. The original conditional proof of (3) has a different scope.

This review is on paper. No Lean execution or external submission was made.
