# R13 | Residual sign test against one genuinely rough two- or three-factor integer

**Status.** Paper reduction. The input for the double sieve is Pascadi's 25 Nov 2026 preprint, in the form [checked in R12](../../round12/correlation/pascadi-polygon.md), not a kernel verification or an independent proof of the cited theorem. This argument uses a **new pair of weights**; the estimate below must not be added to the leading constants from the other reductions. There is no bound here for the decisive signed imbalance.

## 1. The new sign pattern

Take \(X\to\infty,\ L=\log X,\ m\in(X,2X],\ n=m+2,\ S=2\prod_{p>2}(1-(p-1)^{-2})\), and \(V\in C_c^\infty((1,2))\) nonnegative of integral 1. Write \(H=SX/L^2\) and \(B_V=\sum_m V(m/X)1_{\mathbb P}(m)1_{\mathbb P}(n)\). Fix
\[
 \alpha=1/500000,\quad y=X^\alpha,\quad
 \beta=1/4,\quad z=X^\beta,\quad
 \sigma=.531,\quad D=X^\sigma.
\]
Restrict both arguments to \(P^-(mn)>y\); this does not affect the prime pair count. For j on this support, let \(C(j)\) indicate \(P^-(j)>z,\ \Omega(j)\in\{2,3\}\), counting prime factors with multiplicity. Define \(B(j)\) to count the following **witnesses**, with multiplicity:
* an even length \(k\ge2\) and distinct primes \(z\ge p_1>\cdots>p_k>y\) dividing j, with \(p_k=P^-(j)\);
* writing \(P_i=p_1\cdots p_i\), require \(P_i p_i^2<D\) for every even \(i<k\), but \(P_kp_k^2\ge D\).

Then, with \(\langle f,g\rangle=H^{-1}\sum_{P^-(mn)>y}V(m/X)f(m)g(n)\),
\[
 \frac{B_V}{H}
  =2G-G^2+\langle B,B\rangle+\langle C,C\rangle
                    -\langle B,C\rangle-\langle C,B\rangle+E_X,\qquad
 \limsup|E_X|<10^{-29},\quad .440<G<1.12 .                        \tag{1}
\]
In particular the contribution before this signed correction is **strictly larger than .686**, including the displayed error, for all large X. An upper bound
\[
 \langle B,C\rangle+\langle C,B\rangle-\langle B,B\rangle-\langle C,C\rangle
 \le .686                                                       \tag{2}
\]
on an unbounded sequence would suffice for infinitely many twins; it is **not** proved.

Relative to the double-Möbius rows, (1) localizes every adverse term to one genuine rough semiprime or three-prime product, opposite an explicit even first-failure witness. No primality test at the original scale occurs in (2). In particular, the favorable \(\langle C,C\rangle\) is not being estimated by independence. A large-\(k\) truncation with its own cost is in §6.

## 2. The exact lower polynomial and weights

On \(y<p\le z\), take the lower Rosser polynomial
\[
 A(j)=\sum_{d\mid j}\lambda_d,\qquad
 \lambda_{p_1\cdots p_k}=(-1)^k
 \quad\text{if }p_1>\cdots>p_k,\ P_ip_i^2<D\quad(2\mid i,\ i\le k),
\]
zero on all other nonempty products; \(\lambda_1=1\). Every supported d is \(<D\): for odd \(k\ge3\) use the preceding even test and \(p_k<p_{k-1}\), and for \(k=1\) use \(z<D\). The sign rule agrees with [Motohashi, Lemma 8, pp. 44–45](https://www.math.utoledo.edu/~codenth/Spring_13/3200/NT-books/Lectures_on_Sieve_Methods_and_Prime_Number_Theory-Motohashi.pdf#page=56).

Direct subset expansion gives
\[
 1_{P^-(j)>z}=A(j)+B(j)\qquad(P^-(j)>y).
\]
Indeed every omitted subset has a unique first failed even prefix; summing over subsets of the strictly smaller primes gives 1 if there are none, 0 otherwise. The failed prefix itself has positive sign. No assumption on exponents of primes is required. A witness always has \(P_k\le D\), by \(z^2<D\) for \(k=2\) and the previous even test thereafter. Hence \(j/P_k\ge X^{1-\sigma}>1\), so no prime has a witness. Also \(B\) and C have disjoint supports.

At \(P^-(j)>z\), more than four factors are impossible for large X. Four imply all four primes in \((X^{1/4},3X^{1/4}]\), giving \(O(X/L^4)\) possibilities even allowing order by the PNT. As all counts on the y-rough support are bounded in terms of fixed \(\alpha\), the total error they make in (1) is \(o(1)\). Thus for correlation purposes \(1_{\mathbb P}-A=B-C\). Expand
\[
 1_{\mathbb P}\otimes1_{\mathbb P}
   =A\otimes1_{\mathbb P}+1_{\mathbb P}\otimes A-A\otimes A
             +(1_{\mathbb P}-A)\otimes(1_{\mathbb P}-A).
\]
We show that the first two terms have normalized means G each, and the third, before the minus sign, \(G^2\), within the error in (1).

## 3. Presieve and one-prime terms

Use the joint upper polynomial U and telescoping error polynomial E of [R11 §2](../../round11/sieve/fixed-double-rough.md) on odd primes \(\le y\). On one side sieve j with prime neighbor, and for the double term sieve \(mn\) on odd m. In the respective independent local models \(g_1(p)=1/(p-1)\), \(g_2(p)=2/p\), write \(V_i(y)=\prod_{2<p\le y}(1-g_i(p))\). The coefficients of U,E are 1-bounded on squarefree moduli \(d_0\le R=X^{.0005}\); in either model the error relative to \(V_i\) is at most
\(\Delta=4\cdot3^{24}8^{101}/101!\).
This is a pointwise upper/lower bracket **for the small-prime indicator**; for a signed polynomial replace the indicator by U, bounding the absolute error by E times the unsigned divisor expansion. The latter changes \(\lambda_d\) to \(|\lambda_d|\), not to a prime-pair model.

For both mixed terms we need fixed-residue \(+2\) or \(-2\) distribution of primes to the actual weights \(\lambda_d\) times \(U_{d_0}\), or \(|\lambda_d|\) times \(E_{d_0}\). Here is a verification of factorability; arbitrary Rosser weights are **not** asserted well-factorable. We use the [Bombieri--Friedlander--Iwaniec theorem as stated by Lichtman, Def. 2.1 and Thm. 2.2, p. 5](https://arxiv.org/pdf/2109.02851#page=5).

Fix the number of large primes in d, bounded in terms of \(\alpha\), and dyadic cells for each such prime. Retain only occupied lists of cells. Let \(M_i\) be the upper endpoints. For each prefix of an ordered admissible witness, \(P_{i-1}p_i^2\le X^{.531}\): for \(i=1\) use \(z^2=X^{.5}\), at even i the cubic condition is stronger, and at odd \(i\ge3\) use the preceding cubic test and \(p_i<p_{i-1}\). Hence
\[
           M_1\cdots M_{i-1} M_i^2\le X^{.532}
\]
for all large X, allowing the factor \(2^{O_\alpha(1)}\) of a cell. Append the small component as one more box with endpoint R; the final squared test holds with \(X^{.54}\) in place of \(X^{.532}\), since \(dR^2\le X^{.532}\) before cell enlargement. The empty list also works. For **every** split \(X^{.54}=Q_1Q_2,\ Q_i\ge1\), assign each box in order to a slot with enough residual multiplicative capacity. If neither accepts it, the product of both residual capacities is less than the box endpoint squared, contrary to the prefix bound.

To obtain the *same sequence* for all such splits, first separate the cutoff and ordering restrictions into individual prime sequences, independently of the slot split. This only costs a fixed power of L depending on \(\alpha\). For example, replace each strict monomial cutoff by a half-integer between allowed and disallowed integer products. With positive primes in the retained cells all relevant products are \(O_\alpha(X^3)\); on the log scale the comparison gap is \(\gg_\alpha X^{-3}\). For strict prime order use \(\log p_i-\log p_{i+1}>\tfrac14 X^{-2}\) in place of \(p_i>p_{i+1}\), valid also at ties. Rounding the individual logs on a grid \(X^{-10}\) preserves every comparison for large X. On a cyclic group of size \(O_\alpha(X^{10}L)\), taken large enough to avoid wraparound, a consecutive interval has normalized Fourier coefficient \(\ell^1\) norm \(O_\alpha(L)\) by summing the geometric-series bound. Fourier expand each test, including every prefix condition, before grouping slots. Each summand is now a convolution of individual prime sequences, 1-bounded on their respective cells, and the one small component. In a slot the latter, if present, is uniquely recovered as the y-smooth part; permutations of the large primes cost at most \(k!\) for a list of size k, even allowing the repeated primes introduced by separation. Dividing the entire summand by \((k!)^2\) therefore gives a well-factorable sequence of level \(X^{.54}\), using an identity coefficient for an empty slot. This normalization is harmless as k is bounded independent of X.

Since \(.54<4/7\), BFI with arbitrary log savings covers the Fourier and dyadic costs. Apply it to prefix endpoints comparable to X and partially sum against V (or its translate). Odd moduli are retained throughout. The main fraction is exactly \(1/\varphi(d_0d)=1/(\varphi(d_0)\varphi(d))\). Define
\[
 G=\frac{e^{-\gamma}}{\alpha}\lim_{X\to\infty}\sum_d\frac{\lambda_d}{d}.
\]
The limit exists by Mertens on prime exponent intervals \([\alpha,\beta]\) and finite ordered simplex integration for each admissible list; boundary planes and repeated-prime masses vanish. Replacing d by \(\varphi(d)\) in this denominator changes the sum by \(o(1)\), since there are boundedly many factors all exceeding y. Mertens gives \(V_1(y)\sim S e^{-\gamma}/(\alpha L)\). The two normalized signed mixed terms thus each give G before the small-presieve error.

## 4. Double term and error accounting

Writing \(d\mid m,e\mid n\), allocate each small presieve label to \(r_1\mid m,r_2\mid n\) with \(r_1r_2\le R\). Coprimality is automatic on odd support. Use exactly [the trilinear proof, R12 §§2–4](../../round12/correlation/pascadi-polygon.md), with the following explicit changes.

* In each axis, the coefficient of \(d'=dr_1\) or \(e'=er_2\) is still 1-bounded after fixing the vectors of counts of the primes of \(r_1,r_2\) per small band. The Rosser tests are internal to the individual large part, hence they need no separation in this application. The vectors determine the combined U or E coefficient, with \(X^{o(1)}\) choices. There is **no** extra product cutoff or Perron cost.
* Both upper endpoints are \(\le X^{.5315}\) on the support. For lower dyadic endpoints \(M=X^x\ge N=X^v\), \(2x+v\le1.5945\) and \(243x+146v\le206.7535\). These improve the two inequalities in R12 (2). The lower cutoff .499 there is not needed: if \(x+v<1-10^{-6}\), all nonzero frequencies are negligible by rapid decay; otherwise \(v\ge .468499\). In all surviving boxes \(x\le.5315,\ x+v\le1.063\), which are stronger than the crude bounds used in the exponent check there. The amplifier \(X^{2x-1+.00035}\) still exceeds 1. Thus [Pascadi Thm. 4.7, proof (4.11)](https://arxiv.org/html/2611.34917v1#S4) with multiplier \(\pm1\), after Poisson on the odd CRT class, gives \(o(X/L^2)\) in aggregate for both U and E. Singleton modulus 1 boxes have no surviving frequency and can equally be handled by ordinary smooth progression summation.
* The zero frequency is now exactly
\[
 \frac{X}{2}[U]_2\sum_{(d,e)=1}\frac{\lambda_d\lambda_e}{de}
\]
for the signed approximation, with E and unsigned large weights for the error. Here \([U]_2\) is the small-model expectation, reflecting \(2^{\omega(r_1r_2)}\) allocations when summing a combined label. The coprimality condition in the large harmonic sum costs \(o(1)\) if removed: the unsigned harmonic sum is bounded and a repeated large prime costs \(O_\alpha(\sum_{p>y}p^{-2})\). By \(V_2(y)/2\sim S e^{-2\gamma}/(\alpha L)^2\), this term gives \(G^2\) before the small-presieve error.

For either \(d^{-1}\) or \(\varphi(d)^{-1}\) the unsigned large harmonic sum is at most \(2/\alpha\) for large X by the Euler product over \(y<p\le X\). In each of the three terms, replacing the roughness indicator and then the polynomial expectation costs at most \(2\Delta\) times its unsigned normalized main scale plus \(o(1)\). The two mixed and one double errors together are at most \(100\Delta\alpha^{-4}+o(1)\), whose fixed part is \(<10^{-29}\) by [the R11 rational replay](../../round11/sieve/rough_budget.py). No distribution estimate for arbitrary unsigned moduli of size \(X^{.531}\) is used.

## 5. Evaluating the lower-sieve constant without a uniform small-prime assumption

Let \(s=\sigma/\beta=2.124\). In the independent divisor model at \(y<p\le z\), selection probability \(1/p\), the expected no-hit indicator is \(\sim\alpha/\beta\). For each failed prefix of length k, the expectation includes no prime below \(p_k\) in that band. Dividing by the no-hit probability leaves in the limit
\[
 \frac{\beta}{u_k}\prod_{i=1}^k\frac{du_i}{u_i},\qquad
       u_i=\log_Xp_i,\quad \beta\ge u_1>\cdots>u_k>\alpha,
\]
on the region of the failed tests of §1. This follows from Mertens uniformly for \(p_k>y\), including the harmless endpoint at \(p_k\). Denote that integral by \(R_k^{(\alpha)}\). The exact lower identity of §2 gives
\[
 G=\frac{e^{-\gamma}}{\beta}\left(1-\sum_{k\ge2\ {\rm even}}R_k^{(\alpha)}\right).
                                                                    \tag{3}
\]
Removing the cutoff \(u_k>\alpha\) only increases each nonnegative integral. Scale the unrestricted variables by \(\beta\), and write \(R_k(s)\) for the result at general \(s\ge2\). Then
\[
 R_2(s)=
 \begin{cases}
  1-4/s+(3/s)\log(3/(s-1)),& 2\le s\le4,\\
  0,&s>4,
 \end{cases}
 \qquad R_{k+2}=\mathcal T R_k,
\]
\[
 (\mathcal T h)(s)=\frac1s\int_{\max(2,s-2)}^\infty
                      h(r)\log\frac{r+1}{s-1}\,dr .                 \tag{4}
\]
Indeed the first-failure integral at the first two normalized variables \(u>v\) is \(\int_{s/4}^1(3/(s-u)-1/u)du/u\) for \(s\le4\). For a later failure the first two must pass \(u+3v<s\). The residual scale is \(r=(s-u-v)/v>2\), with an extra \(1/v\) from the last-prime normalization. Now \(dv/v^2=-dr/(s-u)\); integrate \(du/(u(s-u))\) from \(s/(r+2)\) to 1. This proves (4) by nonnegative integration.

Here are self-contained bounds for this recursion, using the standard linear-sieve functions only in an elementary analytic identity. Put \(h_0(s)=e^{2-s}\). For \(2\le s\le4\) Jensen for the logarithm against a unit exponential variable gives
\[
 (\mathcal T h_0)(s)/h_0(s)
   \le e^{s-2}s^{-1}\log(4/(s-1))\le\log2 .
\]
The derivative of the middle expression is nonpositive because
\(1/v+1/v^2-\log(4/v)\) is minimized at \(v=2\) on \(1\le v\le3\), with positive minimum; take \(v=s-1\). For \(s\ge4\) the bound is \(e^2s^{-1}\log(s/(s-1))\le\log2\). Thus \(\mathcal T\) contracts in supremum norm relative to \(h_0\).

Define the Buchstab function b by \(b(s)=1/s\) on \([1,2]\) and \((sb(s))'=b(s-1)\) for \(s>2\). It is bounded, and \(\sup_{[j,j+1]}|b'|\le j^{-1}\sup_{[j-1,j]}|b'|\) for integers \(j\ge2\), using one-sided derivatives and \(s b'=b(s-1)-b(s)\) (bound the difference by the maximum derivative on the two adjacent intervals). Consequently the limit exists with factorial convergence. Its value is \(e^{-\gamma}\): for \(W(t)=\int_1^\infty b(s)e^{-ts}ds\), integration by parts gives \(-tW'(t)=e^{-t}(1+W(t))\), so \(1+W(t)=\exp(\int_t^\infty e^{-r}dr/r)\). Use \(\lim_{t\downarrow0}tW(t)\) and the usual gamma integral. Let \(\rho\) be Dickman's function from [R11 §3](../../round11/sieve/fixed-double-rough.md), so \(u\rho'(u)=-\rho(u-1)\) for \(u>1\), \(\rho=1\) on \([0,1]\), and \(0<\rho(u)\le1/\lfloor u\rfloor!\) for \(u\ge1\).

Set \(f(s)=e^\gamma(b(s)-\rho(s-1)/s)\), \(F(s)=e^\gamma(b(s)+\rho(s-1)/s)\) for \(s\ge1\). They satisfy \((sf)'=F(s-1),\ (sF)'=f(s-1)\) for \(s>2\), \(f=0\) on \([1,2]\), and \(F=2e^\gamma/s\) on \([1,3]\). Their differences from 1 decay factorially. Hence \(h=1-f\) satisfies
\[
 s(F(s)-1)=\int_{s-1}^\infty h(r)\,dr\quad(s\ge3),\qquad
 h=R_2+\mathcal T h\quad(s\ge2).                                \tag{5}
\]
For the second equation differentiate after multiplying by s. On \([2,4]\) the derivative on the right is
\(1-3/(s-1)-(2e^\gamma-3)/(s-1)=1-F(s-1)\), using the first identity at 3. Above 4 it is \(-(\int_{s-2}^\infty h)/(s-1)=1-F(s-1)\). Both sides times s tend to zero at infinity. Contraction now proves \(h=\sum_{j\ge1} R_{2j}\ge0\). Also \(F\ge1\) on \([1,3]\) directly and thereafter by (5). Consequently
\[
 h(s)\le F(s)-f(s)=2e^\gamma\rho(s-1)/s\le e^\gamma h_0(s),
\]
where \(\rho(u)\le e^{1-u}\) for \(u\ge1\) follows from \(u\rho(u)=\int_{u-1}^u\rho(v)dv\le\rho(u-1)\).

At the parameters of (3), \(R_2^{(\alpha)}=R_2(s)\) since any first failure has \(u_2\ge(\sigma-\beta)/3>\alpha\). As \(sf(s)=2e^\gamma\log(s-1)\) on \([2,4]\), this proves
\[
 .440<\frac{2}{\sigma}\log(s-1)\le G
  \le\frac{e^{-\gamma}}{\beta}(1-R_2(s))<1.12.
\]
The numerical margins are also checked in [rosser_check.py](rosser_check.py).

## 6. Which cross terms remain, and how far we can truncate

A witness satisfies \(u_k\le \sigma/k\) since \(P_k\le D\). At \(k=2\), \(u_2\ge(\sigma-\beta)/3=.09366\ldots\), so this witness occurs only for \(3\le\Omega(j)\le10\) for large X. For \(k>2\) the preceding successful even test and final failure give \(p_k^3>p_{k-2}\). More concretely \(u_k>(\sigma-\beta)/3^{k/2}\) for \(k>2\): the first two primes obey \(u_1+3u_2<\sigma\), so the unused amount after them is \(>\!2u_2\) and at least \(2(\sigma-\beta)/3\). Every further passed pair leaves at least a third of the previous amount: the next exponent is at most half the unused amount by the previous passing test, and the second at most one third of what is left after the first. At the final pair the last exponent is therefore at least one sixth of the unused amount. Combining these inequalities gives the stated bound. All minimum exponents on the chosen support also exceed \(\alpha\).

For a concrete truncation put \(B_{\le 2J}\) for the witness count up to length \(2J\). Take \(J\ge15\) fixed. In an adverse cross term with longer witnesses in j, let d be the product of the k selected primes, \(k\ge32\). Its least prime is \(p_k\le X^{.531/32}\). Count odd \(j\) in the original interval or its translate, divisible by d, with \(j/d\) free of primes below \(p_k\), and with \(j\pm 2\) free of primes \(\le X^{.10}\). This is an **upper** count: in the cross term the latter is in fact \(X^{1/4}\)-rough composite. The smooth V-weight is understood. Apply the elementary Selberg square with support \(Z=X^{.23}\) to this progression of parameter length \(X/(2d)\gg X^{.469}\). At odd primes the first condition excludes one class below \(p_k\); the second excludes one class up to \(X^{.10}\) except when the prime divides d. The two classes, when present, are distinct because the shift is 2. The mean \(\log r\) in the unrestricted Selberg denominator, as in [R12 §3](../../round12/sieve/smooth-composite-mass.md), is at most \((.10+.531/32)L+O(1)\), so the reciprocal loss from truncating at Z is at most 2.1 for large X. The total rounding per d is \(O_V(X^{.46+o(1)})\), uniformly negligible relative to \(X/(dL^2)\); the main integral of V is one. Mertens, including the half factor for odd j, therefore gives at most
\[
  (2.1+o(1))H\frac{e^{-2\gamma}}{.10\,u_k\,d}.
\]
Primes dividing d omit at most a \(1+o(1)\) relative factor since all exceed y and their number is bounded in terms of \(\alpha\). This applies also for the translated interval.

Sum first over d by the same harmonic integrals as in (3), then over both orientations. Since \(\sum_{k>2J}R_k(s)=\mathcal T^J h(s)\) for even indices, this gives
\[
 \limsup\{\langle B-B_{\le2J},C\rangle+
             \langle C,B-B_{\le2J}\rangle\}
 \le \frac{4.2 e^{-\gamma}}{.10\beta}(\log 2)^J .
\]
The bound is \(<.394\) at \(J=15\) and \(<.064\) at \(J=20\). The positive witness–witness term may simply be truncated from below. Thus (2) with \(B_{\le40}\) in place of B and **.622** in place of .686 also suffices. This does not pay any of the low-order cross terms and does not assert (2).

**Comparison with other tests.** Every unfavorable witness pair is rough above \(X^\alpha\) in both arguments, and on the C side all factors exceed \(X^{1/4}\). Such pairs do not even have nontrivial divisors in the subpower strips removed by the R11 short-marker arguments. The present result concerns whole integer pairs and the new first-failure counts, not a bound for the same individual determinant rows after an extra cut. In particular the favorable and unfavorable terms should not be replaced by independent local probabilities.
