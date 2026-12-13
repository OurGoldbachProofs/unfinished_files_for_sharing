# R5. A strictly positive refund in the **joint** first-moment upper sieve

Paper estimate for audit; no priority or twin-prime claim. Uses the [repository seat's .6 transfer, §§2–4](../repository/prime-support-transfer.md) for the **original** upper majorant and a new placement for the subtracted terms. In particular this is not a claim for all moduli through \(X^{5/8}\).

## 1. Common measure and statement

Set \(a=.175,\ L=\log X,\ \mathfrak S=\mathfrak S_2,\ H=\mathfrak S X/L^2\). On \(X<m\le 2X\) let \(n=m+2\) be a genuine prime, \(R_a=\{P^-(m)>X^a\}\), \(E_j=R_a\cap\{\Omega(m)=j\}\); \(N\) counts such prime outputs. Then
\[
 \limsup\frac{N(E_2\cup E_3)}{H}
 \le\limsup\frac{N(R_a)}{H}
 \le \frac{10}{3}\left(1+\int_0^{3/7}\frac{\log(1+y)}{2+y}\,dy\right)
 -\frac{3642376950502559}{10^{18}}
 <3.448231. \tag{1}
\]
The original .6 bound is \(<3.451873\); the new term is an actual lower bound on **unused weight in that same majorant**. It is not a second copy of the R4 credit on nonprime n. Compared with the old \(4/7\) benchmark 3.5522410602 the rounded upper constants differ by more than .104. The necessary remaining improvement for the project's \(2.6748H\) threshold is still substantial.

## 2. Exact multiplicities of the first failures

Use the original majorant \(U_0(m)U_1(m)\) of the cited transfer. Here \(v=X^\eta,\ 0<\eta<.01\) is sufficiently small; \(U_0\) is a nonnegative upper sieve below v, equal to 1 if there are no such prime factors. \(U_1\) is the ordinary Rosser upper sum for distinct primes between v and \(X^a\), with level \(D_0=X^{.6-50\delta}\), retaining a decreasing list \(p_1>\cdots>p_k\) only if \(p_1\cdots p_{j-1}p_j^3<D_0\) for each odd \(j\le k\). Write \(F\) for the distinct primes in this range dividing m.

Expand the exact survival \(1_{F=\varnothing}\) by inclusion-exclusion. Each list discarded from this expansion has a unique **first** failed odd test j. Fix that prefix. The remaining suffix is any subset of the available primes strictly below its last prime \(p_j\), so the sum of its signs including the prefix is \(-1\) if \(p_j=\min F\) and 0 otherwise. Therefore
\[
 U_1(m)-1_{F=\varnothing}=
 \#\{\text{first-failed odd prefixes in }F\text{ ending at }\min F\}.\tag{2}
\]
This is an integer identity, independent of repeated prime factors in m. For \(p_i\le X^a\) the first test never fails because \(3a=.525<.6-50\delta\). A triple with \(p_1p_2p_3^3>X^{.6}\) and \(p_3\) the least prime of m therefore costs **one full unit** of slack. Even if intermediate primes are present, (2) pays all the distinct such triples, not just the three smallest primes. All triples counted below have \(p_3>v\), no prime of m below \(p_3\), and hence \(U_0=1\). There are no negative payments on any other input.

## 3. A rectangular lower bound for paid triples

Take three fixed disjoint exponent intervals \(I_i=(l_i,u_i]\subset(.08,.175]\), \(l_1\ge u_2,\ l_2\ge u_3,\ l_1+l_2+3l_3>.6\). Here and below \(p_i\) is prime in \(X^{I_i}\). Set \(b=p_1p_2p_3\), and count the tuples with \(n=m+2\) prime and
\[
 b\mid m,\qquad P^-(m/b)>X^{u_3}.
\]
The latter condition provides precisely the least-factor guarantee required for (2); not all qualifying prefixes need be recovered. Distinct tuples within and across disjoint boxes are counted with the multiplicity in (2).

Choose a single arm \(i\in\{1,2,3\}\) and put
\[
 r=u_i,\quad B=\sum_{j\ne i}u_j,\quad
 R=\min((1-B)/2,(2-5B)/2),\quad D=R-r.
\]
Suppose
\[
 R>\max(1/3,2r),\qquad 2u_3<D\le4u_3. \tag{3}
\]
Then the limiting inferior of this tuple count divided by H is at least
\[
 \left(\prod_{j=1}^3\log(u_j/l_j)\right)
 \frac2D\log(D/u_3-1). \tag{4}
\]
The several exponents here are fixed numbers, not the levels themselves.

### 3.1 Distribution for this lower sieve, not merely an upper support

Use the [well-factorable lower linear sieve, Lichtman (2.3)–(2.5), Theorem 2.10](https://arxiv.org/pdf/2109.02851#page=8) acting on \(m/b\). Use level \(X^{D'}\) with \(2u_3<D'<D\) close enough that \(R'=r+D'>\max(2r,1/3)\). For each well-factorable piece \(\lambda\), we require the discrepancy for \(n\equiv+2\pmod{bd}\), summed over the labeled primes and \(d\le X^{D'}\) with coefficient \(\lambda(d)\). We give the placement explicitly.

* Use the same Heath-Brown threefold reduction as [prime-support-transfer, §§2.2–2.4](../repository/prime-support-transfer.md). Our aggregate modulus is \(\le X^{B+R'}<X^{5/8}\), because \(B+\min((1-B)/2,(2-5B)/2)\le5/8\). Its coefficient before splitting is bounded: for each fixed modulus the prime labels have \(O(1)\) choices since every marked prime exceeds \(X^{.08}\), and d is then determined. The original product interval, SW on a rough medium axis, truncation of divisor-bounded complementary coefficients and the endpoint costs from that proof are unchanged. With no medium axis, the one-long-variable rounding remains \(O(X^{10\delta'+5/8+o(1)})\); with two long variables \(X^{5/8}<(X/M)^{2/3-.003}\) for \(M\ll X^{8\delta'}\) with sufficiently small fixed \(\delta'>0\), so the absolute estimate [Maynard II v1, Prop. 5.2](https://arxiv.org/pdf/2006.07088v1#page=7) applies. We may reduce this auxiliary \(\delta'\) independently of the original upper level.
* On a medium axis \(X^{2\delta'}\le N\le X^{1/3+\delta'}\), let \(\nu=\log_X N\). Give the two marked primes other than \(p_i\) to group \(Q_2\), with product bounded by \(X^B\). Give groups \(Q_1,Q_3\) exponent capacities \(c_1=\nu-\delta',\ c_3=R'-c_1\), both positive if \(\delta'\) is small. The larger of them exceeds r by (3) and the choice of D'. Put \(p_i\) in that group; subtract r from its capacity and split the well-factorable \(\lambda(d)\) at the two remaining exponents, whose sum is exactly \(D'\). Its two coefficients are 1-bounded. Convolving a marked prime into one coefficient costs \(O(1)\) because its number of choices in a group product is bounded by the exponent constraint. The two primes in \(Q_2\) are ordered by disjoint intervals. Each dyadic component now has three separately bounded group coefficients; no coefficient on \(p_i\) depends on which prime n was encountered.
* The constraints of [Pascadi v2, Prop. 4.4, (4.15)](https://arxiv.org/html/2505.00653v2#S4) follow: \(Q_1/N\ll X^{-\delta'}\) and the two other exponents are at most \(2R'+B+2\delta'\), \(2R'+5B+2\delta'\), strictly below 1 and 2 by choosing \(\delta'\) after \(D'\). The auxiliary epsilon in (4.15) is smaller still. Changing the factorization with the medium dyad is legitimate because the original weight is unchanged. No general upper-support placement for these \(>.6\) moduli is invoked.

These arguments permit a fixed arbitrary log saving for the unrestricted well-factorable pieces. Restriction of d to odd squarefree divisors of the small-prime product is justified as in [R4a §2](../../round04/correlation/signed-rough-refund.md): completely multiplicative twists for smoothness and oddness, expansion of \(\mu^2(d)\), and the finite exponent Fourier expansion at \(h^2\mid d\) for \(h\le L^8\) (only polylogarithmic cost). Larger h have total absolute error \(O(XL^2/L^8)\) by the trivial \(O(XL/(bd))\) bound and \(\sum_b1/b=O(1)\), negligible in H units. This argument needs no assumption about coprimality across groups.

### 3.2 Local factors, transference to actual counts, and collisions

The principal mass is \(Y\sum_b1/\varphi(b)\), \(Y=\pi(2X+2)-\pi(X+2)\sim X/L\), with odd-prime density \(1/(p-1)\). To use actual mass instead, the ordinary BV error for b alone has arbitrary log saving: (3) gives \(B<4/15\) and \(r\le.175\), so \(b<X^{.45}\), and the ordered boxes give unique b labels. The cost of this change inside the d sum is \(O(L)\) times that error for each bounded piece. For \(d\) sharing primes with b we have exactly
\[
 \frac1{\varphi(bd)}=\frac1{\varphi(b)\varphi(d)}
 \prod_{p\mid(b,d)}(1-1/p).
\]
All such p exceed \(X^{.08}\), so replacing the product by 1 costs \(O(YX^{-.08}L)\), not a missing constant. The sieve product to \(X^{u_3}\) is asymptotic to \(\mathfrak S e^{-\gamma}/(u_3 L)\) since even d are not used. Mertens gives the three harmonic masses in (4). Applying \(sf(s)=2e^\gamma\log(s-1)\) on \(2\le s\le4\), sending the fixed sieve loss to zero and then \(D'\uparrow D\) proves (4).

No n-side prime label \(\ell\mid n\) can equal a prime \(q\mid m\) on odd m since \((m,m+2)=1\). In the R4 n-side *principal model* apparent collisions cost a power saving as common factors of the modulus and a rough m; they were not discarded as an algebraic impossibility in that model. Here all three labels divide m. The sieve on \(m/b\) excludes repeated \(p_3\); repeats among larger primes in the cofactor need not be excluded by (2). A boundary between two boxes belongs to one half-open interval only. Equal exponent cells for two labels are omitted entirely in the lower sum.

## 4. Finite certificate and comparison with the other estimates

Use grid \(K=4000\) and the disjoint cells \((j/K,(j+1)/K]\), retaining only ordered triples in §3. For each box the script [check_triples.py](check_triples.py) chooses the arm with the largest admissible D **once**, uses \(\log y>2(y-1)/(y+1)\) for each harmonic mass and for \(\log(D/u_3-1)\), and rounds each contribution down to \(10^{-18}\) units. Its integer output by the chosen single-prime arm is

| arm | cells | floored numerator |
|---|---:|---:|
| 1 | 613440 | 3113028112761124 |
| 2 | 54950 | 465346964104780 |
| 3 | 7353 | 64001873636655 |

The sum is \(3642376950502559/10^{18}\). This finite sum involves no empirical prime counts. In the script \(A=2KD\), so \(2\log(D/u_3-1)/D\) is bounded below by \(8K(A-4(k+1))/A^2\); the other three lower factors are \(2/(2j+1)\) at their respective indices. All boxes are fixed independently of X. Their total liminf can be taken before the limits of the original upper majorant in §1, giving (1).

The earlier [R4b](../../round04/correlation/refund-integral.md) comparison is different: there the target consists only of selected m labels and the correction removes nonprime n from an *output-side* rough count. Its approximately .0074H improvement over a sum of product upper bounds **cannot** be subtracted from (1). Here n is prime throughout and the credit counts identified overpayments on **nonrough m** in a single common input-side weight. The role of the q and middle-r refinements of R4 is therefore independent (e.g. weighted second moments), not a direct discount against the stronger joint cap. The gap from (1) to the needed first-moment coefficient is more than .77 in H units.
