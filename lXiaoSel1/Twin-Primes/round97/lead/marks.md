# R97d · Centred second marks and a zero-semiprime test

**Status.** Two replacements, not two credits. The first keeps the mark genuinely least and gives an explicit two-sided sieve interval, not an exact conditional mean. The second works over all semiprimes, drops leastness on **other** inputs, and gives quantitative \(o(H)\). We account for all new cofactor rows, including those outside the original fixed-power rough support. Neither estimate controls the remaining signed sum.

Use [R97a](signed.md)'s conventions \(P=1_{\mathbb P}\), \(H,[\,],G_c,B_X,\Sigma_W,\Sigma_D\), \(c=.01\), each fixed h separately. Throughout \(D_2(t)=4t(1-t)\), logarithms are natural, and a mark r is a **prime**, counted once if it divides a cofactor regardless of multiplicity. Set
\[
 \nu_Y(m)=\sum_{Y<r\le Y^2,\ r\mid m}1,\qquad
 A_Y=\sum_{Y<r\le Y^2}\frac1{r-1}=\log 2+o(1),\qquad
 U_Y(m)=1-\nu_Y(m)/A_Y .
\]
Use the actual \(A_Y\), not its limit. In the integer sieve at \(n+h\) prime and \(r\mid n\), the residue is h modulo r, giving \(1/\varphi(r)=1/(r-1)\), not \(1/r\). No such formula is applied at 2.

## 1. A genuine least-mark test at fixed powers

Let \(p\) run over the primes with \(.01<x_p=\log_Xp\le.02\), put \(n=pm\), and define
\[
 C_{\rm least}=[\sum_{p\mid n\ {\rm in\ band}}
   1_{P^-(m)>p}\,D_2(\log_n p)\, U_p(m)].
\]
The **sum over p of the absolute values of the individual brackets** has limsup at most
\[
                 8\log(2)/22! < 5\cdot10^{-21}.                          \tag{1}
\]
This is **not** an \(o(1)\) claim. The total variation assertion permits arbitrary row multipliers bounded by one. On every semiprime in this band \(p^2<X/p<q=m\), hence \(\nu_p=0\) and subtraction cancels the true F exactly. The selected exponent is to base X; the weight itself is to base n.

Proof. Work with the two positive rows, first with the roughness indicator only, then with the additional requirement \(r\mid m,\ p<r\le p^2\). In the second case write \(m=rk\), and sieve k through p. The sieve primes are odd and strictly below p. The factor p is left out of the sieve: imposing \(p\nmid m\) afterwards costs \(o(H)\) in the sum by \(\sum_{p>X^c}2X/p^2\), even with the marks since \(\nu_p\le101\) for large X. No \(r^2\) exclusion is made: each r belongs to just one slot, and k may be divisible by r. Since \(r>p\), this does not change the sieve for k.

At any fixed \(s<22\) sufficiently close to 22, use linear sieve level \(p^s\). For a squarefree sieve modulus j, the full modulus is either pj or prj. The largest is at most \(p^{s+3}\le X^{.02(s+3)}\), strictly below the BV level. In either family the labels are recovered uniquely by size, so the ordinary Bombieri–Vinogradov theorem at the two shifted endpoints controls the **sum of absolute errors** to any log power. A bounded row selector or the division by \(A_p\) causes no loss. Use the one-dimensional linear sieve as in [LD32 §§2–4](../../round95/long-divisors/coarse.md) or [R96-L3 §3](../../round96/literature/staircase.md), now with the full absolute remainder. The model units for the two rows are
\[
 \frac1{x_p(p-1)},\qquad \frac1{x_p(p-1)(r-1)} .
\]
Indeed the odd-root product through p is asymptotic to \(\mathfrak S_2 e^{-\gamma}/\log p\), and in these units the common lower and upper prices are \(e^{-\gamma}f(s)\), \(e^{-\gamma}\mathcal F(s)\). After summing in r and dividing by \(A_p\) the units agree **exactly**. Use one upper and one lower endpoint to bound their difference in either direction; the width is \(2\rho(s-1)/s\), \(\rho\) Dickman. For the absolute sum per p apply the two estimates on the two subsets selected by the sign, not twice on the whole band. With any fixed sieve tolerance first take X large, then remove the tolerance and send \(s\uparrow22\).

The same upper endpoints bound the positive row masses in sum, so the smooth \(D_2(\log_n p)\) can be replaced by \(D_2(x_p)\) **when estimating**, at \(o(1)\) cost. The total remaining model mass is
\(\int_{.01}^{.02}4(1-t)\,dt/t<4\log 2\), giving (1) by \(\rho(21)\le1/21!\). No independence assumption between the rough survivor and r was made. A fixed \(\alpha>1\) with marks through \(p^\alpha\) instead permits the same proof with \(s+1+\alpha<25\), provided \(p^\alpha<X/p\) for exact cancellation.

## 2. All rows, with a moving small cutoff

Let \(L=\log X,\ \ell=\log L,\ Y=\exp(2L/\ell^2)\),
\[
       D=\sqrt X/Y^{10\ell},\quad \mathcal P=\{p\text{ prime}:X^c<p\le D\}.
\]
For sufficiently large X, \(X^c>Y^2\) and D exceeds \(X^c\). The p here is an **incidence**, not necessarily least. For any fixed \(A>0\),
\[
 \boxed{\sum_{p\in\mathcal P}\max_{X\le u\le2X}
 \left|\sum_{\substack{X<n\le u\\p\mid n}}P(n+h)1_{P^-(n/p)>Y} U_Y(n/p)\right|
       \ll_A H L^{-A}.}                                                 \tag{2}
\]
This is a signed cancellation per true p after summing absolute errors in p. It is not a bound on the sum of absolute values inside the row. Arbitrary multipliers of uniformly bounded supremum and variation within each p-row follow by partial summation, even chosen after seeing the rows.

**Proof with explicit orders.** Since \(n+h\) is a large prime, n and \(n/p\) are odd. Split the odd primes through Y into
\[
 \mathcal L_1=(2,Y^{1/\ell^2}],\qquad \mathcal L_2=(Y^{1/\ell^2},Y].
\]
Choose even orders \(K_1=2\lfloor\ell^2/2\rfloor,\ K_2=2\lfloor2\ell\rfloor\).
In each group i let \(B_i\) be the even Bonferroni sum over distinct primes through order \(K_i\); let \(E_i\) be the nonnegative elementary symmetric sum of degree \(K_i+1\) of the divisibility indicators. If \(J_i\) is exact avoidance, then \(0\le J_i\le B_i,\ B_i-J_i\le E_i\), so
\[
 0\le B_1B_2-J_1J_2\le E_1B_2+B_1 E_2.                                  \tag{3}
\]
In errors we may dominate each \(B_i\) by the sum with absolute coefficients. Apply (3) to the unmarked and separately to the positive marked rows with weights \(1/A_Y\).

For each squarefree term \(j_1j_2\) and the optional r the largest possible modulus is bounded even if **both** error degrees are used:
\[
 p\,r\,j_1j_2
 \le p\,Y^{2+(K_1+1)/\ell^2+K_2+1}
 \le p\,Y^{4\ell+5}
 \le \sqrt X/Y^{6\ell-5}.
\]
The log-to-base-X exponent at the last allowed p is at most
\(1/2-20/\ell+(4\ell+5)2/\ell^2=1/2-12/\ell+10/\ell^2\).
In particular the modulus is below \(\sqrt X/L^B\) for every fixed B eventually. The factors p, r and the two prime lists are disjoint and recovered uniquely from the modulus: \(p>X^c>Y^2,\ r\in(Y,Y^2]\), and both lists below or equal to Y. For sufficiently large X, \(Y\to\infty\); no r is 2 or divides h. Any powers of r in m still count its one divisibility indicator only. Ordinary BV with maximum endpoint therefore pays \(O_A(HL^{-A})\) over all labels, including the two positive errors and the p maxima.

After replacing each progression by \((\pi(u+h)-\pi(X+h))/\varphi(\text{modulus})\), the two terms involving \(B_1B_2\) cancel identically: the marked term factors out \(\sum_r1/(r-1)=A_Y\). For the error terms put \(b_i=\sum_{r\in\mathcal L_i}1/(r-1)\). Their absolute model sums before dividing by H are
\[
 \ll \frac X L \sum_{p\in\mathcal P}\frac1{p-1}
 \left(\frac{b_1^{K_1+1}}{(K_1+1)!}e^{b_2}
       +\frac{b_2^{K_2+1}}{(K_2+1)!}e^{b_1}\right).
\]
Here \(b_1=O(\ell)\), \(b_2=2\log\ell+O(1)\), and the p sum is bounded. By the elementary factorial lower bound each term in parentheses is \(O_A(L^{-A-2})\) for every fixed A. A **single** cut at order \(4\ell\) across all primes would not justify this last assertion. This proves (2).

## 3. Exact cancellation including the upper edge

Let \(b(v)\) be any bounded coefficient on \(c<v\le \log_X\sqrt{2X}\), possibly X-dependent, with \(|b|\le1\). Define on the whole n dyad
\[
 C_b(n)=\sum_{\substack{p\mid n\\ X^c<p\le\sqrt n}}
 b(\log_X p)\, D_2(\log_n p)
 \begin{cases}
 1_{P^-(n/p)>Y} U_Y(n/p),&p\le D,\\
 1_{P^-(n/p)>X^{.2}},&p>D .
 \end{cases}
\]
The first part has signed bracket \(O_A(L^{-A})\) by (2): \(D_2(\log_n p)\) has bounded variation on the dyad. For \(p>D\) put \(M=X/p\gg\sqrt X\). An eligible m lies in \((M,2M]\), avoids primes through \(X^{.2}\), and \(pm+h\) is prime. Sieve the integers m with these two roots through \(M^{1/1024}\) as in [LD12 §2 (3)](../../round89/long-divisors/riesz.md). The two roots are distinct at each odd sieving prime, since \(p>D>M^{1/1024}\); parity has its one allowed class. The resulting bound is \(O(M/\log^2 M)\) uniformly; it covers the restricted lower endpoint \(m\ge p\) by enlargement. Thus even the **absolute** bracket of this part is
\[
 \ll\sum_{D<p\le\sqrt{2X}}1/p \ll 1/\ell.                              \tag{4}
\]
Indeed \(\log_XD=1/2-20/\ell\), so partial summation of the elementary upper bound for primes gives (4). This is the total cost \(O(H/\ell)\) before normalization, not a claim of arbitrary log saving at the top.

On **every** semiprime \(n=pq,\ p\le q,\ \log_Xp>c\) the only eligible p is the least one, including \(p=q\). We have \(q\ge\sqrt n>Y^2\) and \(q>X^{.2}\). Consequently \(C_b(n)=b(\log_X p)F(n)\) exactly, including squares since then \(F(p^2)=1=D_2(1/2)\). There is no eligible divisor on a prime n. These two facts are pointwise, unlike (2) and (4).

Use \(b_W(v)=-2\) on \((.182,.206]\) and 1 otherwise, or \(b_D(v)=1/2\) on \((1/7,2/7]\) and 1 otherwise, extending the uniform bound by a factor two as needed. They are precisely the even-order multipliers of [R97a (2)](signed.md). Hence
\[
 \widetilde\Sigma=[1_{x>c}Fu-C_b]=\Sigma+O(1/\log\log X),                \tag{5}
\]
and the new summand is zero on **all** semiprimes (including those below the original cutoff). The original sufficient limits transfer **unchanged** to \(\widetilde\Sigma\), not with a numerical gain. Its \(-2B_X\) remains. Its other terms now involve at least three prime factors with multiplicity. It is crucial not to reimpose \(x>c\) on the second term: for \(Y<P^-(n)\le X^c\) these additional, potentially large, *signed* cofactor rows are part of (5). They have not been bounded separately, nor become free under absolute values. The main replacement does not assume p is least on such composites, or even on the original rough composites.

## 4. Stress tests and non-additivity

On R96e and its [R97r-A expansion](../repository/wide.md), the support cutoff of the filler factor is \(\exp(L/\ell^2)<Y\). A filler has such a factor, different from the selected p; the other neighbor has a factor 3. Thus neither contributes to \(C_b\) or the old observable. Every remaining active semiprime is cancelled exactly, so \(\widetilde\Sigma^A=0\) on both tables for large dyads. In particular the strong negative test still fails, while the weak tests pass. This is **not** a transfer of (2) to the tables: for the wide W law the old value was 3.344, and hence \([C_{b_W}]^A\to3.344\), in direct violation of (2) plus (4).

Section 1 instead stays on a genuine least-prime band and only removes those semiprimes. It has the stated fixed width cost, not the all-row asymptotic. [R97c](quotient.md)'s quadratic quotient is a third choice; these are alternative subtractions, never two copies on one row. [mark97.py](mark97.py) checks cancellations, CRT factors, and the two-band truncation inequality on finite samples only.
