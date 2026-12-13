# R57 · Sharp exponents for the three exterior-record tests

The lower bounds here only use classical estimates. For the matching upper exponents we use [R56](../../round56/lead/exterior.md), in particular its printed Hughes input. This is a local research note. No numerical leading constant is asserted for the **optimal** predictor.

## 1. What is and is not known after revealing the two records

Keep \(p,X,H,a,m,h,L,\ell,U,Z,B_*,N,\mathcal J\) as in R56, so \(L=\log X,\ 0<\alpha<\theta<1/2\), \(\log U=L^\alpha,\ \log Z=L^\theta\). First permit any deterministic set \(\mathcal M\) of hidden primes in \((U,Z]\). For positive n let
\[
 C(n)=\prod_{l\in\mathcal M}l^{v_l(n)},\qquad
 B(n)=\prod_{l\le U}l^{v_l(n)},\qquad T(n)=n/(B(n)C(n)).
\]
The old convention is recovered by hiding every prime in the interval. Write
\[
 s=\prod_{l\in\mathcal M}\left(1-\frac1{l-1}\right).
\]
Uniformly in this choice, define a deterministic guess for the sign of \(\lambda(p-h)\) from the observed pair \((b,t)=(B(p-h),T(p-h))\):
\[
 \widehat\lambda(b,t)=
   \begin{cases}
       \lambda(bt),&bt\in\mathcal J,\\
      -\lambda(bt),&bt\notin\mathcal J .
   \end{cases}
\]
For every fixed \(A>0\) its success rate is
\[
              \frac12+s-\frac12s^2+O_A(L^{-A}).                    \tag{1}
\]
Furthermore, writing TV for total variation,
\[
 \mathrm{TV}\big((B(p-h),T(p-h)),(B_*,T(N))\big)
              \ge s-O\big(\ell/(L\log U)\big),                      \tag{2}
\]
with independent \(B_*,N\). This second test does not ask for the sign.

Hence for the original contiguous gap, where \(s=(1+o(1))L^{\alpha-\theta}\), all three quantities
* the advantage above one half of the best sign predictor,
* the TV in (2),
* the TV for the triple including the sign against its independent fair model,

are \(L^{\alpha-\theta+o(1)}\). Indeed (1) gives a lower bound on the first, and consequently on the third; (2) gives the second. All are bounded above by the triple TV in R56. For a non-contiguous gap (1)–(2) are still valid but R56 is not by itself a matching upper bound.

## 2. Computing the success rate

Let \(K(n)=\sum_{l\in\mathcal M}1_{l\mid n}\), counting distinct divisors in the hidden set. For real \(z\in[-1,1]\) we have uniformly
\[
  \mathbb E z^{K(p-h)}
       =\prod_{l\in\mathcal M}\left(1+\frac{z-1}{l-1}\right)
                                     +O_A(L^{-A}).                   \tag{3}
\]
Take \(0^0=1\). This is an elementary use of the Bombieri–Vinogradov theorem; compare [Ford, Theorem 1](https://arxiv.org/pdf/2408.03803#page=3) for the full valuation model without the additional progression. For clarity, Taylor-expand at 1 to order \(J-1\), with \(J=\lceil C_A\ell\rceil\). The error for \(z^k\) is at most \(2^J\binom{k}{J}\) on this whole interval, by the derivative bound on the real segment. At each order \(j\le J\) the factorial moment divided by \(j!\) uses squarefree products d of j distinct primes of \(\mathcal M\). For each d the progression modulo \(md\) given by \(p\equiv a\bmod m,\ p\equiv h\bmod d\) is unique and reduced, since \(U>m,|h|\). All moduli are distinct and \(\le mZ^J=X^{o(1)}\). At both interval endpoints the classical theorem with the maximum over reduced residues bounds the sum of errors against the logarithmic-integral main terms by \(O_D(XL^{-D})\) for any fixed D. Choose D after \(A,C_A,\beta,\tau\) to absorb \(2^J\), normalization by \(\asymp H/(\varphi(m)L)\), and the prime count in the denominator. This recovers the factorial moments of independent Bernoulli variables of probabilities \(1/(l-1)\). With \(u=\sum_{l\in\mathcal M}1/(l-1)\le 2\ell\), their last Taylor remainder is bounded by \((2eu/J)^J\), smaller than \(L^{-A-2}\) for sufficiently large \(C_A\). This proves (3).

The chance some hidden prime occurs twice is \(O((H/(mU)+Z)\varphi(m)L/H)\), negligible to every fixed log power. Thus the cases \(z=0,-1\) give respectively
\[
  \Pr(C(p-h)=1)=s+O_A(L^{-A}),\qquad
  \mathbb E\lambda(C(p-h))=s^2+O_A(L^{-A}),
\]
because replacing each \(1-2/(l-1)\) by \((1-1/(l-1))^2\) has total cost \(O(1/U)\). Finally \(bt\in\mathcal J\) holds exactly when \(C=1\), since any nontrivial C exceeds U. The predictor is right on this event and on the disjoint event \(\lambda(C)=-1\). This proves (1).

## 3. A test using no sign

Test \(bt\in\mathcal J,\ bt+h\) prime. For the real records this is the first event from §2. For the surrogate, discard \(b>U^{C_0\ell}\) at cost \(O(L^{-10})\) by R56 §3 with \(C_0\) sufficiently large. Fix any remaining b and write \(N=t d\). If \(bt\in\mathcal J\), then \(d\le3b\) and \(t\in\mathcal J/b\). Discard every other condition except that t has no prime \(\le U\) and \(bt+h\) is prime. If \((b,h)>1\) the count is zero. Otherwise the elementary dimension-at-most-two upper sieve of [R53 (4)](../../round53/lead/reverse.md) gives at most
\[
       O_h\left(\frac{H}{b\log U\,L}\frac b{\varphi(b)}\right)
\]
possible t: exclude one root through U on t, and one through a sufficiently small power of X on \(bt+h\), with no second root at primes of b and only the fixed possible coincidences at primes of h. Indeed \(H/b=X^{1-o(1)}\). Multiplying by \(3b\) and dividing by \(|\mathcal J\cap\mathbb Z|\) bounds the conditional probability by \(O_h(\ell/(L\log U))\). Average over b. This proves (2).

## 4. Even the large record by itself has a sharp exponent

Return to the contiguous gap, \(T(n)=\prod_{l>Z}l^{v_l(n)}\). Then
\[
 \mathrm{TV}(T(p-h),T(N))=L^{-\theta+o(1)}.                           \tag{4}
\]
For the upper bound the large record is unchanged on choosing the small exponent \(\alpha>0\) arbitrarily small in R56. For the lower bound take the event \(t\in\mathcal J,\ t+h\) composite. Among ordinary N, \(P^-(N)>Z\) already gives \(t=N\) and has probability \((e^{-\gamma}+o(1))/\log Z\) by the same Taylor argument as (3), now with integer probabilities \(1/l\), CRT floor errors \(O(2^J Z^J/H)\), and Mertens' product theorem. Removing \(N+h\) prime costs \(O(1/L)\) by the ordinary prime number theorem on the stated intervals. On the shifted-prime side, \(t\in\mathcal J\) with \(t+h\) composite requires \((p-h)/t\ge2\). This leaves at most \(O_h(1)\) possibilities at the endpoints since \(H\le X\). In particular the TV is at least \((e^{-\gamma}+o(1))/\log Z\).

**Limit of the tests.** The visible events in these proofs exploit the occasional absence of all hidden factors, not a decision about a designated pair of primes. No individual asymptotic for the twin-prime count follows.
