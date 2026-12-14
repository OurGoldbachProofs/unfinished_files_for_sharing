# R91b · Prescribed translations: a two-direction exclusion test for arbitrary masks

**Paper lemma.** The [moving-mask theorem](moving-mask.md) bounds the number of exceptional translations but need not cover the prescribed translation zero. Here we fix **two actual arbitrary label lists**, possibly different. In two specified regimes we control *all* translations at once outside an exceptional set of **directions**. In the large-prime-factor regime there are fewer than \(p^\epsilon\) exceptional projected directions, for any fixed \(\epsilon>0\), on tuning the permitted list-size exponent. This is a structural test, not an assertion that any given pair necessarily passes. The gain applies to the **intersection**, even with arbitrary edge phases there; [R90](../../round90/lead/bare.md) then handles the parent masks so as to cut the exact union.

## 1. Setup and tests

Let \(p\) be an odd prime, \(m=p-1,\ \Gamma=\mathbb Z/m,\ N=\sqrt p\). Use counting norms. Choose parameters \(0<\eta,\epsilon<1/4\), then \(\kappa>0\) sufficiently small. For any \(S,T\subset\Gamma\), each of size \(\le Np^\kappa\), let
\[
 E=\{(j,i): Ai+Bj+\sigma\in S,\quad Ci+Dj+\tau\in T\}.
\]
Assume \(\max_{x=A,B,C,D}\gcd(x,m)\le p^\kappa\). The test conclusion is, uniformly for \(\sigma,\tau\in\Gamma\) and **every** matrix supported in E with \(|K_{ji}|\le \sqrt p/m\),
\[
                   \|K\|_{2\to2}\le p^{-\kappa}.                         \tag{1}
\]
No oscillation is assumed for (1). Thus this holds for the exact Gauss kernel or any submask on the intersection.

**Projected test.** Let \(r\mid m\) be prime; write \(F(x)=\#\{s\in S:s=x\bmod r\}\), \(G(y)\) similarly for T. Require \(AD-BC\ne0\bmod r\). Suppose either

* \(r\ge Np^\eta\), or
* \(r\ge p^\eta\), \((|\operatorname{supp} F||\operatorname{supp}G|)^{1/2}\le rp^{-\eta}\), \(\min(\|F\|_\infty,\|G\|_\infty)\le Np^{-\eta}\), and \(\gcd(AD-BC,m)\le p^\kappa\).

For \(d\in\mathbb F_r^\times\), count the b in \(\mathbb F_r\) such that
\[
           U_d(b):=\sum_x \sqrt{F(x)G(dx+b)}\ \ge Np^{-7\kappa}.          \tag{2}
\]
Let \(\mathcal E_r\) comprise d with count \(\ge p^{\eta/2}\). Then
\[
 \boxed{\quad |\mathcal E_r|<p^\epsilon;\qquad
 D/B\notin\mathcal E_r\ \text{or}\ C/A\notin\mathcal E_r
                  \quad\Longrightarrow\quad (1).\quad}                   \tag{3}
\]
Ratios here are modulo r. The hypotheses ensure each is nonzero and defined. The exceptional set depends on the **pair** S,T, not on the selected shifts or coefficients. This quantifier matters if a new list is chosen for each direction.

**All-modulus alternative.** For this test require that \(A,B,C,D\) be units modulo m and \(\gcd(AD-BC,m)\le p^\kappa\). For \(r\mid m\) let \(H_r\subset\Gamma\) have order r. Assume that for every \(r\in[Np^{-\eta},Np^\eta]\) dividing m, *at least one of* S,T has \(\le Np^{-\eta}\) entries in every coset of \(H_r\). This is automatic if the interval has no such divisor. Set
\[
 e_d=\#\{s,s'\in S,t,t'\in T:\ t-t'=d(s-s')\},\quad
 \mathcal E=\{d\in\Gamma^\times:e_d\ge N^3p^{-\eta/2}\}.
\]
Then \(|\mathcal E|/\phi(m)\le p^{-\eta/3}\); again (1) follows if either ratio **mod m** is outside \(\mathcal E\). In fact the single computed inequality \(e_d<N^3p^{-\eta/2}\) suffices irrespective of coset concentration, as long as the unit and determinant conditions hold. The same is true of testing (2) directly when \(r\ge Np^\eta\).

## 2. Why there are very few projected bad ratios

If there are at least \(p^\epsilon\), take a uniform bad d, then a uniform b among its incidences in (2). The probability of any slope is \(\le p^{-\epsilon}\). The probability of sending any given x to any given y is at most \(p^{-\eta/2}\), since conditionally on d the intercept is prescribed. Apply [R87d Lemma A](../../round87/lead/affine.md#1-an-affine-operator-lemma) at the **prime r**, with exponent \(\min(\epsilon,\eta/2)\); its inputs are [Tao, 254B Notes 4, Lemma 1](https://terrytao.wordpress.com/2012/01/13/254b-notes-4-the-bourgain-gamburd-expansion-machine/) and [Rudnev–Shkredov, v3, Theorem 5](https://arxiv.org/pdf/1812.01671v3#page=5). Indeed the permutation \(f(x)\mapsto f(d^{-1}(x-b))\) is on the nonconstant frequencies the representation \(e_r(bv)\widehat f(dv)\) for the positive Fourier sign. For some \(\gamma>0\) depending only on \(\epsilon,\eta\), applying the constant and orthogonal projections to \(\sqrt F,\sqrt G\) gives
\[
 Np^{-7\kappa}
 \le\mathbb E U_d(b)
 \le\frac{\|\sqrt F\|_1\|\sqrt G\|_1}r
     +O_{\epsilon,\eta}\big(r^{-\gamma}\sqrt{|S||T|}\big)
 \ll N(p^{2\kappa-\eta}+p^{\kappa-\eta\gamma}).
\]
For the first regime use \(\|\sqrt F\|_1\le |S|\) by integrality, likewise G. For the second use Cauchy on the two projected supports. This contradicts the lower bound if \(10\kappa<\min(\eta,\eta\gamma)\), proving the count in (3).

## 3. From projected degree to norm

Take \(d=D/B\bmod r\), so in column i we have \(y=dx+b\), \(b=(C-dA)i+\tau-d\sigma\bmod r\). At a given x each exact first label s has at most \(\gcd(B,m)\) possible rows and each exact t at most \(\gcd(D,m)\). Thus
\[
 \deg(i)\le p^\kappa\sum_x \min(F(x),G(dx+b))\le p^\kappa U_d(b).
\]
Row and column degrees are always \(\le Np^{2\kappa}\). Columns of degree below \(Np^{-6\kappa}\) cost \(O(p^{-2\kappa})\) by Schur. For the rest b must be counted in (2), so for a passing ratio there are fewer than \(p^{\eta/2}\) choices. In the large-r regime \(C-dA\ne0\bmod r\) bounds the number of such columns by \((m/r)p^{\eta/2}\le Np^{-\eta/2}\). Their Hilbert–Schmidt cost is \(O(p^{-\eta/4+\kappa})\).

In the other regime fix one b. The number of compatible exact label pairs is \(\sum_x F(x)G(dx+b)\le N^2p^{\kappa-\eta}\). Each pair has at most \(\gcd(AD-BC,m)^2\) lifts, by applying the adjugate matrix; hence the heavy edges have Hilbert–Schmidt cost \(O(p^{-\eta/4+3\kappa/2})\). Taking \(\kappa<\eta/100\) suffices. Swapping rows and columns gives the other direction \(C/A\). This proves (1) in (3). Notice that \(A+B,C+D\) have not been used.

## 4. No prime-field input in the all-modulus alternative

For unit \(d=D/B\bmod m\), the column degree now equals \(\nu_d((C-dA)i+\tau-d\sigma)\) for \(\nu_d(b)=\#\{s\in S:ds+b\in T\}\). Therefore
\[
 \sum_i\deg(i)^2\le \gcd(AD-BC,m)\sum_b\nu_d(b)^2
                           \le p^\kappa e_d.
\]
If \(d\notin\mathcal E\), there are \(\le Np^{13\kappa-\eta/2}\) heavy columns as in §3. Their Hilbert–Schmidt cost is \(O(p^{15\kappa/2-\eta/4})\). The other columns, and the swapped test, work as in §3.

Write \(R_r(S)\) for the number of ordered pairs with difference of exact additive order r. Multiplication by a uniform unit takes any element of order r uniformly to the \(\phi(r)\) elements of that order: reduction of units from m to r is onto by prime-wise lifting. Hence
\[
  \mathbb E_{d\in\Gamma^\times} e_d=\sum_{r\mid m}
                                     \frac{R_r(S)R_r(T)}{\phi(r)}.         \tag{4}
\]
The bound \(R_r(S)\le |S|\min(r,|S|)\), and the analogous bound for T, gives \(N^3p^{4\kappa-\eta+o(1)}\) for the total off the indicated interval; use \(\tau(m), r/\phi(r)\le p^{o(1)}\). On the interval one of the two factors, say \(R_r(S)\), is \(\le |S|Np^{-\eta}\); for the other use \(R_r(T)\le |T|r\). Thus the same total bound holds. Markov proves the exceptional fraction in §1.

## 5. Returning to the signed scalar and limitations

In either test one may use a family of at most \(p^\zeta\) slants and lists with every pair passing **one** test (the prime r may vary). Require the hypotheses of [R90 (1)](../../round90/lead/bare.md) on each parent separately, in particular the sums of its coefficients also have small gcd with m. Choose \(\kappa\) small enough for that result, with parent saving \(\gamma_0>0\). For first-hit label phases, sum individual parent matrices, then remove each later contribution once, charging it to the pair consisting of the first and the later hit. Each correction is an arbitrary submask with edge phases allowed by (1). The exact local union therefore costs
\[
 O(p^{\zeta-\gamma_0}+p^{2\zeta-\kappa}).
\]
Take \(0<3\zeta<\min(\gamma_0,\kappa)\); no exponential inclusion-exclusion is needed. One cannot choose unconstrained independent phases on the parent edges themselves. Applying [R90 §2](../../round90/lead/bare.md#2-full-integration-and-a-test-on-the-actual-remaining-mass) unchanged with this new local norm (old separated restrictions cost \(p^{o(1)}\)) gives \(o(X)\) for the removed part of the log-weighted \(LP,Lf'\) scalar at either fixed shift, equivalently \(o(H)\) unweighted, \(H=\mathfrak S_2 X/\log^2 X\). The possible R86 sparse correction is charged only once. No bound on the complement is supplied, nor a positive twin lower bound.

The tests are not unconditional claims about all pairs. For example if \(m\) has a divisor \(r\asymp N\) and \(S=T=H_r\), all unit directions have \(e_d=r^3\). Independently, two coincident projected slopes with large determinant gcd may select the same parent. [R91a](moving-mask.md) remains useful on directions failing the tests at many but not all translations. The full list families are not assumed independent of the data: one checks the test **after** making choices; the small exceptional-set count is only for a fixed pair of lists.

**Finite diagnostic.** Run `py -3 -B direction_check.py` in this directory. For \(p=1019,r=509\) the two test lists with two lifts of each residue \(0,\ldots,15\) have exactly 6 projected directions with at least 6 intercepts of score \(\ge16\) (these numbers are illustrative thresholds, not the theorem's constants). Replacing one list by \(0,\ldots,31\) checks unequal fibres, and \(p=389,r=97\) checks nonuniform fibres \(1,4\). Both axes of 39,168 exact edge instances, including non-unit entries and nonzero offsets, check the inequalities of §3. Equation (4) is verified by direct enumeration of every unit for all three examples and for \(p=257,\ H_{16}\), where the energy is 4096 in every direction. This does not infer an asymptotic saving from the finite examples.
