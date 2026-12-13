# R41 · Sharp one-coordinate obstruction on the actual prime-factor grid

**Scope.** A counterexample to inference from specified averaged tests, **not** a counterexample to an assertion about actual primes. Every axis below consists of actual primes, and the fake output labels vanish on the forbidden small-prime residues. They do **not** obey the definition of primality. We do not claim to reproduce estimates for arbitrary inputs outside this grid.

## 1. Setup and claims

Write \(L=\log X,\ \ell=\log L,\ S=2\prod_{p>2}(1-1/(p-1)^2)\) and use
\[
 M=\lfloor\log\ell\rfloor,\quad w_i=\ell^3\,16^{i-1},\quad
 P_i=\exp(w_i),\quad Q=X/\prod_{i\le M}P_i .
\]
Let \(x_i\) be uniform on primes in \((P_i,(1+.1/M)P_i]\), \(q=x_0\) uniform on primes in \((Q,1.5Q]\), all independently. Then \(X<m=q\prod_{i=1}^M x_i<2X\); the axes are disjoint, the tuple uniquely determined by m, and \(Q=X^{1-o(1)}\). Let \(E_T\) average over coordinates in T keeping the others fixed, \(E_i=E_{\{i\}}\). Put
\[
 w=L^B,\qquad \Lambda_w(n)=\frac{1_{P^-(n)>w}}{\prod_{p\le w}(1-1/p)}
\]
for any fixed \(B>0\). We use one specified w at a time.

For every sufficiently large X there is one deterministic binary output table a with \(a(n)=0\) unless \(P^-(n)>w\). Put
\[
 \widehat\Lambda(n)=a(n)\log n,\qquad f_h=\frac L S a(m+h),
               \qquad h\in\{-2,2\}.
\]
There are two choices of the set I of protected coordinates: all the small axes \(\{1,\ldots,M\}\), or **all** axes including 0. The conclusions below apply to either choice, with a separately constructed table.

* For each \(i\in I\) and **every** fiber,
\[
                  (E_i f_{+2})(E_i f_{-2})=0.                         \tag{1}
\]
In particular when q is fixed, changing any one small prime can never supply opposite signs. This includes the case where the two varying primes might have been equal. Yet on each such fiber one of the two averages is \(2+o(1)\) and the other exactly zero. If \(0\notin I\), then \(E_0 f_h=1+o(1)\) uniformly for both h.
* For every pair of axes \(i\ne j\), uniformly on every remaining fiber and both signs,
\[
  E_{\{i,j\}} f_h=1+o(1),\qquad
  E_j (E_i f_h)^2=2+o(1)\quad(i\in I).                                \tag{2}
\]
In particular averaging any larger set of coordinates also yields \(1+o(1)\), uniformly. All fixed absolute moments of \(E_i f_h\) are bounded. Both signs occur in every two-coordinate fiber.
* For any \(T\) with \(|T|\ge3\), uniformly in the other coordinates **and in arbitrary complex unit-disc weights** on the individual coordinates,
\[
  \left|E_T\Big[(\widehat\Lambda-\Lambda_w)(m+h)
               \prod_{i\in T}\xi_i(x_i)\Big]\right|
                 \ll_A L^{-A}\qquad(A>0).                              \tag{3}
\]
This includes every fixed Hughes-type number of small coordinates at least 3 on this grid. It also permits absolute values over the remaining tuples, since the estimate is uniform for each such tuple. In particular any two small coordinates with a third averaged q coordinate allow such product tests, with arbitrary test weight on q. Equivalently after averaging q one may put absolute values on the two-small-coordinate sum, with the two test weights fixed independently of q. These are grid estimates, not a claim about every band or every cutoff in Hughes.

## 2. The deterministic local calculation

Uniformly in all the fixed complementary coordinates,
\[
                  E_i\,\Lambda_w(m+h)=S+o(1)                            \tag{4}
\]
for every i, including q. In fact all fixed factors exceed w. For each odd prime \(p\le w\) there is one reduced forbidden class for \(x_i\); the prime 2 forbids none. Inclusion-exclusion up to the neighboring even and odd orders around \(\ell\) has squarefree moduli at most \(\exp(O_B(\ell^2))\), which is below the one-third power of each axis scale. The harmonic mass is \(O_B(\log\ell)\); the factorial tail is \(o(\ell^{-C})\) for each fixed C. Apply ordinary prime Bombieri–Vinogradov with maximal residues and endpoint subtraction. For scale Z the bound \(O_{B,C'}(Z/(\log Z)^{C'})\), divided by the number of primes \(\gg Z/(M\log Z)\) and multiplied by \(O_B(\ell)\), tends uniformly to zero since \(\log Z\ge\ell^3\). The prime counts used here follow from the ordinary prime number theorem with its logarithmic error. The main product after normalization is \(2\prod_{2<p\le w}(1-1/(p-1)^2)\), proving (4).

## 3. Binary construction and the one-axis moments

For every distinct integer d appearing as \(m/x_i\), \(i\in I\), independently choose a fair sign \(c_d\in\{-1,1\}\). The integer d identifies the missing coordinate and all other entries. Independently choose Bernoulli variables \(\eta_{m,h}\) with probabilities
\[
       \Pr(\eta_{m,h}=1)=2^{|I|}\frac{\Lambda_w(m+h)}{\log(m+h)} .
\]
They are at most \(O_B(2^{M+1}\ell/L)=o(1)\). Define
\[
        a(m+h)=\eta_{m,h}\prod_{i\in I}1_{c_{m/x_i}=h/2}.             \tag{5}
\]
Set the table to zero elsewhere. This definition is consistent: within each sign m is unique at its output, and if \(m+2=m'-2\), then \(m,m'\) are prime to 3 so the shared output is divisible by 3. Both Bernoulli probabilities at such an output vanish.

Condition on \(c_{m/x_i}\) for a protected fiber. The remaining random bits for different values of \(x_i\) are independent: deleting another coordinate retains \(x_i\). Thus (1) is exact, and the conditional mean of the allowed \(E_i f_h\) is
\[
             \frac2S E_i\!\left[\frac L{\log(m+h)}\Lambda_w(m+h)\right]
                    =2+o(1)
\]
by (4). Along an unprotected q fiber all relevant bits at different q are independent and the same mean holds with 2 replaced by 1. For \(i\in I,\ j\ne i\), the signs \(c_{m/x_i}\) vary independently as \(x_j\) varies.

Write \(N_i\) for the size of the i-th axis. We have \(\min N_i\ge \exp(\ell^3/2)\) for large X. The bounded-summand Hoeffding inequality at tolerance \(\delta=\exp(-\ell^2)\) gives probability at most \(2\exp(-cN_i\delta^2/L^2)\) for each deviation of a fiber mean from the conditional mean; the same bound with \(N_j\) covers a color frequency along j. The number of these tests is \(O((M+1)^2 X)\) by injectivity. A union bound works because \(\exp(\ell^3/2-2\ell^2-2\ell)\gg L\). Consequently (1)–(2) and the stated uniform versions hold with probability tending to one.

## 4. Why no product phase detects the coloring on three or more axes

Use a simple matrix estimate. In a fixed \(n\times r\) matrix of independent centered random variables of modulus at most \(C L\), the probability that
\[
       \sup_{|a_s|,|b_t|\le1}\left|\frac1{nr}\sum_{s,t} A_{st}a_s b_t\right|
                              >\delta
\]
is at most \(C'\exp(C'(n+r)-c'nr\delta^2/L^2)\). For real weights use the extrema at signs in each factor and Hoeffding; decompose complex weights into real and imaginary parts at constant cost. Here n and r are any two axis sizes, so \(nr\delta^2/L^2\gg n+r+L\), with a ratio tending to infinity.

First condition on all colors. The Bernoulli fluctuations in \(\widehat\Lambda(m+h)\) about its conditional mean have independent entries as two chosen coordinates vary and all others are held fixed, for each fixed h. The matrix estimate controls their contribution. The remaining, conditional-mean error is
\[
 \Lambda_w(m+h)
   \left(\prod_{j\in I}(1+(h/2)c_{m/x_j})-1\right).
\]
Expand over nonempty \(J\subseteq I\). For such a term choose any \(j\in J\) and any two distinct coordinates different from j. Condition on all colors other than the family obtained by deleting j. On the chosen matrix the term is a deterministic bounded coefficient times **independent** fair signs, since both varying coordinates were retained in \(m/x_j\). Its magnitude is \(O_B(\ell)\). The same matrix estimate applies. All probability bounds are uniform in the conditioned data. There are \(O(2^{M+1}(M+1)^3 X)\) tests even allowing all terms, matrix choices, and all fixed remaining entries. Thus all bounds hold at once with probability tending to one, compatibly with §3.

For any T of size at least three, each expanded term has a permissible pair of coordinates in T not equal to its designated j. Average in these two first, paying at most \(\delta\); the remaining factors have modulus at most one. The total cost is at most \((1+2^{M+1})\delta\ll_A L^{-A}\) for every fixed A. This proves (3). In particular the failure at distance one is not the defect of a linear-syndrome model that an individual coordinate phase could expose.

## 5. A sharp target for a true arithmetic input

For any nonnegative functions on this grid let \(A_i=E_i f_{+2}\), \(B_i=E_i f_{-2}\). If both total means tend to one and (1) holds for the chosen i, then
\[
      \mathbb E(A_i^2+B_i^2)=\mathbb E(A_i+B_i)^2
                  \ \ge\ (\mathbb E(A_i+B_i))^2=4-o(1).
\]
The model attains equality asymptotically. In particular a merely bounded two-output sieve estimate does not suffice: it is the **constant** which matters. A sufficient new arithmetic estimate, for some \(i\ge1\) or even on average over i, is
\[
           \mathbb E\big((E_i f_{+2})^2+(E_i f_{-2})^2\big)
                  \le 4-\epsilon                                      \tag{6}
\]
with fixed positive \(\epsilon\). It would force the mixed product mean at least \(\epsilon/2-o(1)\). This is a sufficient target, not an assertion that (6) is known, nor that it is necessary for an overlap. Both the table and the target differ from the unmultiplied twin-prime question.
