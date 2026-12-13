# R43 · Two freely selected prime axes: retaining, not assuming away, the small conductors

**Status.** Paper deduction from [Pascadi v2, Lemma 4.2](https://arxiv.org/html/2505.00653v2#S4.E5), the large sieve and the usual well-factorable linear sieve. It uses the raw second-moment argument in [R4 §2–4](../../round04/sieve/r4-sw-projection.md) with a different centering. This is **not** Proposition 4.4 as printed: that proposition requires short-axis Siegel–Walfisz (SW). Nor does this prove the distribution of the output primes with equality. The low modes remain in the main term, even for dense input sets.

## 1. Formulation

Let \(L=\log x,\ a\in\{2,-2\},\ e\) odd, \(1\le e\le L^C\) for fixed C. Let \(N M\asymp x,\ x^{.349}\le N\le x^{.351}\). Put primes p in \((N,2N]\) and primes q in \((M/e,2M/e]\), with **arbitrary** coefficients \(0\le\alpha_p,\beta_q\le1\) (depending on e is allowed). Thus the tested output is \(epq-a\). Write
\[
 S=2\prod_{r>2}\bigl(1-(r-1)^{-2}\bigr),\qquad
 G(e)=\prod_{r\mid e}(r-1)/(r-2),
\]
where r runs over primes. For \(T=L^B\) define
\[
 \mathcal M_T=
 \sum_{\substack{f\le T\\(f,2e)=1}}
 \frac{\mu(f)}{\prod_{r\mid f}(r-2)}
 \sum_{\chi\bmod f}^{*}\chi(e)\overline{\chi(a)}
 \left(\sum_p\alpha_p\chi(p)\right)
 \left(\sum_q\beta_q\chi(q)\right).                                  \tag{1}
\]
The star is primitive characters and includes the single character for \(f=1\). The sum is real. For B a sufficiently large fixed constant depending on C,
\[
 \sum_{p,q}\alpha_p\beta_q\,1_{\mathbb P}(epq-a)
 \le \left(\frac{10}{3}+o(1)\right)\frac{S G(e)}{L}\mathcal M_T
           +o\bigl(x/(eL^3)\bigr).                                    \tag{2}
\]
Here the main coefficient can be chosen independent of e and the weights, and the additive error is uniform. It is equivalently enough to use \(10/3+\eta\) for every fixed \(\eta>0\). One can increase B by any fixed amount. The availability of (2) does not permit replacing (1) by the product of the two masses. For instance a bias modulo 3 can give a nonprincipal mode of absolute coefficient 1 if \(3\nmid e\).

## 2. Projection with an arbitrary long sequence

For an odd modulus \(b\) coprime to e, with all factors below N, write
\[
 R_T(b)=\sum_{p,q}\alpha_p\beta_q\left(
 1_{epq\equiv a\ (b)}
 -\frac{1}{\varphi(b)}
      \sum_{\substack{f\mid b\\f\le T}}\sum_{\chi\bmod f}^{*}
            \chi(epq)\overline{\chi(a)}\right).
\]
For any fixed \(A>0\), B sufficiently large in terms of A, and any complex 1-bounded \(\gamma_j,\nu_v\) on \((jv,2e)=1\), one has
\[
             \sum_{j\le x^{.346},\,v\le x^{.255}}\gamma_j\nu_v R_T(jv)
                        \ll_A x L^{-A}.                               \tag{3}
\]
The coefficients on the prime axes can here also be complex and 1-bounded. The factors of jv are smaller than p and q. In applying dispersion take \(n=p,m=e q\) with the long coefficient supported only on these multiples of e. In particular m is a unit at every modulus considered. Splitting j,v dyadically, the R4 inequalities (1) have fixed slack: \(2(.351)+.255=.957,\ 2(.351)+5(.255)=1.977,\ .346<.349\). Dyadic endpoints can be extended by zero, and absolute constant factors are harmless.

Here are details of why no long-axis SW is needed. The sole substitution in R4 is at the end of its §2 projection step. Write \(z_0=x^{1/(\log\log x)^3},\ y_0=x^{1/\log\log x},\ v=d r\) with d the \(<z_0\)-smooth part, and \(s=jd\). The tail \(d>y_0\) is negligible as there by Rankin: even the full centering has at most \(O(T^2)\) characters per modulus, \(O(x/(jv))\) representations for the uncentered count (the products \(epq\) are distinct), and the harmonic tail saves \(\exp(-(\log\log x)^2)L^{O(1)}\). On dyadic d,r cells with \(d\le y_0\), denote the v weight by \(\eta_{d,r}\). Every primitive conductor \(\le T\) dividing sr divides s, since \(P^-(r)\ge z_0>T\). Inducing its character to modulus s costs no terms on the support. For every such character,
\[
          \varphi(sr)^{-1}=(r\varphi(s))^{-1}(1+O(L/z_0)).
\]
This holds even when s and r meet. Thus, against the long weights, the entire centering in (3) agrees up to \(O_A(x L^{-A})\) with
\[
  G_{j,d}(m)=\frac s{\varphi(s)}
   \sum_{\substack{\chi\bmod s\\\operatorname{cond}\chi\le T}}
       \chi(m)\sum_{r}\frac{\eta_{d,r}}{sr}
                      \sum_n\alpha_n\overline{\chi(a\bar n)} .
\]
The displayed projection replaces the principal-only center. No individual character sum of \(\beta\) has been estimated.

Now Cauchy in \(j,d,m\) and positive smoothing remove the long coefficient altogether. The remainder of [R4 (3)–(8)](../../round04/sieve/r4-sw-projection.md) applies verbatim, including the following checks. The smooth cross term and projection square are given by orthogonality on the full m interval since \(M/(sr)\gg x^{.64-.602}\) for large x. The zero frequency of the raw square equals the energy of **all** characters modulo s. The discarded near diagonal and collisions of rough r factors are bounded before applying any cancellation. For nonzero frequencies use Pascadi Lemma 4.2 with its \(R=1/2\) (singleton 1), S the dyadic r scale, fixed d, and the red/blue separation of the distinct short primes. The conditions (4.5) follow from the R4 two inequalities and \(j<N\). For the remaining conductors \(>T\) in the zero frequency, the multiplicative large sieve gives the R4 §4 saving \(L^{O_A(1)}(1/T+S_0/N)\), \(S_0\asymp jd\), before taking square roots, with \(S_0/N\ll x^{-.002}\) eventually. This replaces the use of SW typified by [Maynard I (14.7), p.49](https://arxiv.org/pdf/2006.06572#page=49). The prescribed T is uniform on all dyadic factors. This proves (3).

## 3. Exact small-prime presieve and large-modulus remainders

Take \(w=\exp(L^{.01})\), \(D=x^{.60},\ z=D^{1/2}\). Presieve the outputs exactly by all odd primes below w not dividing e. Primes dividing e cannot divide an output. For squarefree d on \(w\le r<z\) denote the presieved mass of multiples of d by \(A_d\); put
\[
              V_e(w)=\prod_{\substack{2<r<w\\r\nmid e}}
                                    (1-1/(r-1)).
\]
For any fixed \(A_0>C+10\), taking (3) with a larger fixed A, one has
\[
 \begin{split}
     A_1&=V_e(w)\mathcal M_T+O(xL^{-A_0}),\\
     \sum_{j\le x^{.345},\,v\le x^{.255}}^{\dagger}
                   \gamma_j\nu_v ( A_{jv}-A_1/\varphi(jv) )
       &\ll_{A_0}x L^{-A_0} .                                          \tag{4}
 \end{split}
\]
Here \(\dagger\) restricts jv to squarefree products of primes in \([w,z)\); the two weights are arbitrary 1-bounded. In particular any tiny possible negative part of (1) can be absorbed by the first error.

To prove this, replace exact presieving by inclusion-exclusion over squarefree u supported on the presieving primes with \(\omega(u)\le R\), where \(R=\lceil C_1\log L\rceil\), \(C_1\) sufficiently large depending on \(A_0,B\). Then \(u\le w^{R+1}<x^{.001}\) eventually. The total Bonferroni error, even summed absolutely with the large modulus weights, is
\[
 \ll x L^2\sum_{\omega(u)=R+1}1/u
 \le xL^2\frac{(.01\log L+O(1))^{R+1}}{(R+1)!},
\]
on this support. Indeed for fixed u,j,v the number is \(O(x/(ujv))\) by distinctness and \(ujv<x\). The error is arbitrarily small in powers of L. To sum \(R_T(ujv)\), first impose squarefreeness of j,v separately. Common primes of j,v all exceed or equal w; dropping the cross gcd in this sum costs \(O(xT^2 L^{O(1)}/w)\) by the harmonic sum with a shared prime and the trivial discrepancy bound. Merge u into j: the resulting coefficient is 1-bounded since the \(<w\) part and the remaining part are unique. Now (3) applies, and covers the singleton \(j=v=1\) as well.

The small conductor inside a main term must divide u. Extend the u sum in that term without a cutoff, paying at most \(O(x T^2 L^{O(1)})\) times the tail of \(\sum_{\omega(u)>R}1/\varphi(u)\) over the same small primes. This tail is again negligible by the exponential series with first moment \(.01\log L+O(1)\). For each squarefree \(f\le T\) coprime to 2e,
\[
       \sum_{f\mid u}\frac{\mu(u)}{\varphi(u)}
                 = V_e(w)\,\frac{\mu(f)}{\prod_{r\mid f}(r-2)}
\]
on the presieve support. Thus the centering is \(V_e(w)\mathcal M_T/\varphi(jv)\). Taking A larger than \(A_0\) by a fixed amount covers \(\sum_{j,v}1/\varphi(jv)\ll L^{O(1)}\) when replacing it by \(A_1/\varphi(jv)\). This is not a circular choice: A precedes B, then \(C_1\) can be enlarged with B without changing the \(x^{.001}\) allocation.

## 4. One-dimensional linear sieve after presieving

Use [Lichtman, Thm. 2.10 and Def. 2.1](https://arxiv.org/pdf/2109.02851#page=8), i.e. Iwaniec's well-factorable linear sieve. For clarity we retain its full dimension hypothesis on all odd primes; **we do not assign density zero on the whole presieved interval**.

For every presieved output insert independent artificial divisibility by each odd prime \(r<w\), including divisors of e, with probability \(g(r)=1/(r-1)\). Preserve the actual divisibility on \([w,z)\). This is a finite nonnegative sieve sequence: for indicator weights, all artificial probabilities are rational; take a common denominator, realize each divisibility pattern with its prescribed multiplicity by distinct positive representatives using CRT modulo the product of odd primes below z, then divide all counts by that denominator. No large actual output is changed in the prime test. General real weights follow by layer cake on both input axes and the uniformity for sets.

Write \(V(u)=\prod_{2<r<u}(1-g(r))\). The augmented sifted count up to z equals \(V(w)\) times the genuine presieved count surviving the large primes, and its total mass is \(A_1\). For squarefree d on the odd primes below z write \(d=d_s d_b\), separating \(r<w\) and \(r\ge w\). Its remainder with the full density g is exactly
\[
                  g(d_s)(A_{d_b}-A_1/\varphi(d_b)).
\]
The dimension hypothesis follows from Mertens for this full g. Each upper-sieve remainder piece is well-factorable at D, so split it at \(x^{.345}\) and \(x^{.255}\). For fixed small parts of the two factors, impose their disjoint squarefree support and apply (4) to the two remaining factors, with the size restrictions retained in their individual coefficients. The cost of summing over both small parts is at most \(\prod_{2<r<w}(1+g(r))^2\ll(\log w)^2\). The number of pieces depends only on the fixed sieve accuracy. Therefore, since the tested primes all exceed z, the required count is at most
\[
   A_1\frac{V(z)}{V(w)}(F(2)+O(\eta))
                     + O_{\eta}(xL^{-A_0}(\log w)^2/V(w)).
\]
Here \(F(2)=\exp(\gamma)\), \(V(z)\sim S\exp(-\gamma)/\log z\), and \(V_e(w)=V(w)G(e)\) exactly since \(e<w\). Inserting (4), then taking \(x\to\infty\) and \(\eta\downarrow0\), gives (2). The proof tolerates any fixed log-power finer box losses by increasing \(A_0\) at the outset. The residual in (2) concerns each e and box separately; summing it over extra indices needs the corresponding budget.
