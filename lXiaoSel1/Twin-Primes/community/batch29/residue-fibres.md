# LD7 after the sign flip: which joint residue tests really disappear?

Internal paper draft. No registration or external release. **The constant mode is not controlled.** A positive answer to a zero-mean test here is not a bound for the twin count or for the absolute size of an uncentered signed sum.

## 1. Same integers, two choices of what to reveal

Use the [LD7 §1](../../round87/long-divisors/complementary.md) notation: \(X<n\le 2X\), \(P=1_{\mathbb P}\), \(h=\pm2\) separately, \(L=\log X,\ v(n)=\log_X n,\ H=\mathfrak S_2 X/L^2,\ Y=X^{1/10000},\ D=X^{.4913},\ J(n)=1_{P^-(n)>Y}\) with \(J(1)=1\), and
\[
 \alpha=.161,\qquad \beta=.4873,\quad \sigma=1-\beta=.5127,\quad
 A=(\alpha,\beta],\quad
 w(v)=\tfrac12 1_{(.161,.170]\cup(.206,.46]}(v)+1_{(.46,\infty)}(v).
\]
In the signed d sum choose **any** subset of \(d>D\) before varying the new modulus r. In particular one can use the complement of the even prefixes in LD7. Keep \(n=dm,\ m>Y\) and the real condition \(P(n+h)\); a single entry's coefficient, before division by H, is
\[
 J(n)P(n+h)\,v(m)
 \begin{cases}
  \mu(d/p)\, w(v(p))/(1-v(p)),& p\mid d,\quad v(p)\in A,\\
  \mu(d/q)\, w(1-v(q))/(1-v(q)),& q\mid d,\quad 1-v(q)\in A,
 \end{cases}                                                       \tag{1}
\]
where p and q are prime. Use the upper and lower rows separately or add/subtract them. A row indexed by z means **low:** \(z=p\), or **high:** \(z=n/q\), not the large marker q. In both cases \(n=zt,\ z\le 2X^\beta,\ J(z)=1\). In the high row \(t=q\) is prime. No primality restriction on high z is assumed. The map from the high triple \((n,d,q)\) to \((z,t,d)\) is one-to-one. Revealing this complementary z is what permits the same exponent on the two sides.

More generally allow any complex weights \(a_z(t,d)\), bounded by a constant, supported on \(n=zt\) in that dyad with \(J(n)P(n+h)=1,\ d\mid n\). They may depend on the observed integer sample but are fixed across r. This class includes (1), the terminal half-band if \(z\le2X^\beta\) is replaced by \(2X^{1/2}\) and the exponent adjusted, and real prime-only restrictions. No distribution conjecture is imposed on these weights.

For each \(r,c\pmod r,z\) and ordinary interval I in the d-coordinate write
\[
 A_{r,c,z}(I)=\sum_{t,\,d\in I}a_z(t,d)1_{zt\equiv c\ (r)},\qquad
 A_z(I)=\sum_{t,\,d\in I}a_z(t,d)
\]
(where I restricts d only). Let \(\mathcal R\) be the primes in \((R,2R]\). Define
\[
 V=\frac1{H|\mathcal R|}\sum_{r\in\mathcal R}\sum_z
     \sum_{c\bmod r}\sup_I |A_{r,c,z}(I)-A_z(I)/r| .                   \tag{2}
\]
The interval and the dual complex sign are chosen **separately and retrospectively** at every triple \((r,c,z)\). The comparison uses its very same I. In particular this is not an absolute value after cancelling opposite signed rows.

**Theorem.** Uniformly for \(L^8\le R\le X^{\sigma+o(1)}\), \(V=o(1)\). For any fixed \(B\ge0\), uniformly for \(L^{2B+8}\le R\le X^\sigma/L^{2B+8}\), \(V\ll_B L^{-B}\). The same holds if the empirical comparison distributes \(A_z(I)\) uniformly on the \(r-2\) admissible classes \(c(c+h)\ne0\bmod r\) instead. For every fixed \(0<\delta<1-\sigma\), at \(R=X^{\sigma+\delta}\) there is a **true, one-sign** preselected subset of the low row in (1) contained in LD7's complementary d set with \(\liminf V>0\). Thus the power endpoint is sharp in this family. This is not a lower bound for the uncut low-minus-high table.

## 2. Maximal price and endpoint

Write \(N_z=X/z\). The number of d entries at any \((z,t)\) is \(O_u(1)\), \(u=10000\), since \(J(n)=1\) forces \(\Omega(n)\le u\) for large X. Moreover
\[
 \#\{t:X<zt\le 2X,\ J(zt)P(zt+h)=1\}\ll_u N_z/L^2,\qquad
 \sum_{z\le2X^\beta,\ J(z)=1}1/z\ll_u1.                                \tag{3}
\]
For the first inequality sieve t by the two forbidden roots of \(t(zt+h)\) at every odd prime up to Y (z has no such prime divisor); omit 2. For an elementary upper bound use the blocks and upper polynomials of [LD2 §2 (5), §4](../../round86/long-divisors/rough.md) with truncations \(2(32+i)\) and root proportions \(2/p\). Their normalized cost is bounded, since the sum of proportions per block is bounded and each is at most \(2/3\): the e-th symmetric sum is bounded by a constant to power e divided by \(e!\), and the block survival products are bounded below. The main factor \(\prod_{2<p\le Y}(1-2/p)\ll L^{-2}\); the moduli are \(\le Y^{132}\), giving floor cost \(O(Y^{264})\), harmless uniformly. The second inequality follows from the Euler product on \(Y<p\le2X^\beta\). For \(0\le\theta\le .1\), peeling off a prime of z and summing that prime by Mertens, then the rest by this product, gives
\[
        \sum_{X^{\beta-\theta}<z\le2X^\beta,\ J(z)=1}1/z
                         \ll_u\theta+1/L.                             \tag{4}
\]
The peeled prime has lower bound Y, so any ratio at most \(2X^\theta\) costs \(O_u(\theta+1/L)\) uniformly.

For generality consider integers \(r\in(R,2R]\) and subtract every additive frequency of reduced denominator \(b<U\), with \(2\le U\le R\), including zero. Namely replace the difference in (2) by
\[
 E_{r,c,z}(I)=\sum_{t,\,d\in I}a_z(t,d)
 \left(1_{zt\equiv c\ (r)}
    -\frac1r\sum_{\substack{b\mid r\\ b<U}} c_b(zt-c)\right),
 \quad c_b(v)=\sum_{j\bmod b}^{*} e(jv/b).                              \tag{5}
\]
Let \(\mathcal R\) be any family there with size \(\gg R/L\); prime moduli meet this for \(R\le X\) and \(R\to\infty\). For \(r\) coprime to z, Parseval and grouping reduced fractions give, for each fixed dyadic d-block I,
\[
 \begin{split}
 \sum_{r\in\mathcal R,(r,z)=1}\sum_c |E_{r,c,z}(I)|^2
 &\le \sum_{U\le b\le 2R}\frac{2}{b}
       \sum_{j\bmod b}^{*}\left|\sum_t a_{z,I}(t)e(jt/b)\right|^2\\
 &\ll (N_z/U+R)\sum_t|a_{z,I}(t)|^2,\quad
 a_{z,I}(t)=\sum_{d\in I}a_z(t,d).
 \end{split}                                                          \tag{6}
\]
Indeed multiplication by z permutes the reduced numerators, and \(\sum_{r\in(R,2R],b\mid r}1/r\le2/b\). In \(B_0\le b<2B_0\) these fractions have circular spacing at least \(1/(4B_0^2)\). On disjoint arcs of this length bound the squared value of the trigonometric sum by its squared local mean (mean of the square) plus the integral of the absolute derivative of the square modulus. Cauchy–Parseval gives \(O(B_0^2+N_z)\) times the squared coefficient norm, as \(t\le2N_z\). Sum the geometric scales to get (6).

Every interval is a disjoint union of \(O(L)\) canonical dyadic blocks. Cauchy costs \(O(L)\) on the squares, after which sum over *all* such blocks. At each level the sum of the squared coefficient norms is \(O_u(N_z/L^2)\) by (3) and the bounded d multiplicity. There are \(O(L)\) levels, so (6) with supremum **inside** both sums costs \(O_u((N_z/U+R)N_z)\). Cauchy over \((r,c)\), division by \(H|\mathcal R|\), and (3) now give for \(z\le 2X^\beta\)
\[
 \frac1{H|\mathcal R|}\sum_z\sum_{r\in\mathcal R,(r,z)=1}
       \sum_c\sup_I |E_{r,c,z}(I)|
 \ll L^{5/2}\sqrt{U^{-1}+R/X^\sigma}.                                 \tag{7}
\]
For \((r,z)>1\), at most \(O_u(R/Y)\) moduli occur per z and the absolute kernel in (5) summed over c is \(O(1+U^2)\). Thus add \(O_u((1+U^2)L/Y)\). With prime moduli the comparison in (2) holds **for every** \(2\le U\le R\) and that last cost is only \(O_u(L/Y)\), independently of U. Replacing the uniform comparison by the admissible-class version changes the total by \(O_u(1/R)\) using (3), since their probability vectors have \(\ell^1\) distance \(4/r\).

Take \(U=L^{2B+8}\) for the power-log conclusion. For the endpoint in the prime case take \(U=L^8\), discard the labels in (4) at absolute cost \(O_u(\theta+L^{-1})\), where
\[
 \theta=\max(0,\log_X(R/X^\sigma))+8\log L/L.
\]
This tends to zero; (7) for the remaining labels uses \(R/X^{\sigma+\theta}\le L^{-8}\). Thus (2) tends to zero as asserted. Formula (7) also works in the log-saving interior with **all integer moduli**; there one must keep the low rational frequencies of (5), not just the constant. In the prime version any additional factor depending on \((r,c,z)\) of modulus at most 1 acts after this estimate. An arbitrary new mask on d or n varying with r does not.

## 3. Why the range stops: an actual negative portion of the unpaid table

Fix \(\theta_0=\min(\delta/2,.0005)>0\). In the low row keep exactly
\[
      d=p\ell,\quad X^{\beta-\theta_0}<p\le X^\beta,\qquad
                   X^{.005}<\ell\le X^{.0051},                         \tag{8}
\]
both primes. Here \(.4918<v(d)\le .4924\), so \(d>D\) and d is not an LD6 even prefix (those exceed \(X^{.524}\)). The roles of p and \(\ell\) are unique. The sign is negative, and the magnitude \(v(m)/(1-v(p))\) exceeds .98. More than just a model survives. Apply the lower polynomial of [LD2 §2 (5)–(6)](../../round86/long-divisors/rough.md) with truncation parameter **10** to the count in (8) (the weights are the original ones; only this count uses a different proof of survival). The emitted odd Y-smooth modulus is \(\le Y^{44}\), so the combined modulus is at most \(X^{.4968}\); it determines \(p,\ell\) and that modulus uniquely by the factor ranges. The residue h is reduced, coefficients cost \(O(1+\log L)\), and ordinary Bombieri–Vinogradov for the prime \(n+h\) therefore pays the total distribution error \(o(H)\). The small-root survival product is asymptotic to \(\mathfrak S_2 e^{-\gamma}/\log Y\). Mertens on the two independent factor ranges gives
\[
 \liminf_X H^{-1}\sum_{d\text{ in }(8)}\sum_{m:X<dm\le2X}
                 J(dm)P(dm+h)
 \ge u e^{-\gamma}\left(1-\frac{b_{10}}{1-b_{10}}\right)
       \log\!\frac{\beta}{\beta-\theta_0}\log\!\frac{.0051}{.005}>0,       \tag{9}
\]
where \(b_{10}=2(.7)^{20}/(20!)\cdot (1-.49/(21\cdot22))^{-1}\). This is a count with its actual d multiplicities, exactly as in (1). Here m is automatically greater than Y.

For each fixed p the possible n lie at at most \(2X/p\le 2X^{\sigma+\theta_0}\) sites, hence occupy \(o(r)\) classes whenever \(r>X^{\sigma+\delta}\). Take the full interval in (2). The empty classes alone give at least \((1-o(1))|A_p|/H\) after summing over c. With (9) this proves the asserted lower bound. The argument also survives restriction of the comparison to the admissible classes. It does not claim a failure of any prime distribution theorem: the proposed tests retained too much information.

## 4. What moved

For example one may try to detect an excess in the **sum** of the LD7 high and low contributions on the unpriced complement by a dual sign \(b_{r,c,z}\) of zero mean in c for each \((r,z)\). On the full d interval the entire normalized response, even after summing its absolute value over labels and then averaging over r, is \(o(1)\) in the prime range of §1. For d cuts that vary with c, subtract the empirical comparison **with the same cuts**, not an independently chosen main term. Upper and lower rows do not need cancellation against one another for these claims.

This kills an adaptive nonconstant-component strategy; it leaves the unrestricted constant component and the original \(.71457\) question open. It is not a fixed-modulus assertion, nor can one keep q itself on the high side while retaining this range by the same argument. Re-running (6)–(7) with high \(z=q\le X^{.839}\) gives the smaller interior range \(R\le X^{.161}/L^{2B+8}\). The \(.5127\) theorem and the \(.161\) variant must not be interpreted as a single estimate on their joint labels. The only outside estimates used are elementary Mertens / prime number estimates and the usual BV input already specified in LD2, not an assumed parity-sensitive cancellation.
