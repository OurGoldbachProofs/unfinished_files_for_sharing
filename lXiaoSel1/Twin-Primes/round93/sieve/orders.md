# R93s.3 · Rational differences and the maximal divisor function

**Paper theorem, no priority claim.** This sharpens the zero-mode estimate in [thin §2](thin.md). It is a finite harmonic-analysis problem with no restrictions on the denominator of the ambient group. Let \(T\) be a set of R distinct points in \(\mathbb Q/\mathbb Z\); write
\[
 B_T(x,y)=\frac1{\operatorname{ord}(x-y)},\qquad
 \mathcal E_R=\sup_T R^{-1}\sum_{x,y\in T}B_T(x,y),\qquad
 \mathcal N_R=\sup_T\|B_T\|_{\ell^2(T)\to\ell^2(T)},\qquad
 D_R=\max_{1\le n\le R}\tau(n).
\]
In particular \(\operatorname{ord}(0)=1\); the circles may equivalently be sets of distinct roots of unity. For \(L=\log\log(16R)\) we have absolute bounds
\[
      \boxed{\quad \frac{D_R}{O(1+L)}
          \ \le\ \mathcal E_R\ \le\ \mathcal N_R
          \ \le\ D_R\exp(O(1+L^4)).\quad}                              \tag{1}
\]
Thus the logs of both extremal quantities equal \(\log D_R+O(1+L^4)\). In particular they have leading term \((\log 2+o(1))\log R/\log\log R\). The error asserted here is in the **logarithm**, not a determination of the leading multiplicative factor. A single ambient bound by the number of divisors of a common denominator need not give any bound at all in terms of R. The distinction between arbitrary sets and an entire cyclic group matters.

## 1. A small lower bound loss

On a cyclic group of order \(n=\prod_\ell \ell^{a_\ell}\) the common row sum is
\[
          \sum_{b\mid n}\frac{\varphi(b)}b
              =\prod_{\ell\mid n}\big(1+a_\ell(1-1/\ell)\big)
              \ge \tau(n)\prod_{\ell\mid n}(1-1/\ell).
\]
For \(n\le R\) the last product is \(\gg(1+L)^{-1}\). In detail, primes \(>\log(16R)\) cost \(O(1)\) in the logarithm by counting prime factors; for the smaller primes put \(z=\log(16R)\) and \(s=1+1/\log z\). Replacing 1 by s in the Euler product changes its logarithm by \(O((\log z)^{-1}\sum_{\ell\le z}(\log\ell)/\ell)=O(1)\) by Chebyshev's bound, and the inverse product at s is at most \(\zeta(s)\le1+\log z\). Take a maximizing n, use \(\lfloor R/n\rfloor\) disjoint full cosets, and fill the leftover sites arbitrarily. The full cosets cover at least half the sites and all entries are nonnegative. This proves the lower bound; the middle inequality tests the constant vector.

## 2. The local inequality at one digit

Fix \(0<\epsilon\le1/4,\ r=2/(1+\epsilon)\), and a prime \(\ell\). All vector norms are counting norms. Assume initially
\(\ell\ge C\epsilon^{-2}\)
with C a sufficiently large absolute constant. For \(0\le c\le1\), \(v_i\ge0,\ 1\le i\le\ell,\ \sum v_i^r=1\), let
\[
 M=\max(1,(1+c)\ell^{-\epsilon}).
\]
Then
\[
 \sum_i v_i^2+\frac c\ell\sum_{i\ne j}v_i v_j
   \le M+C_1 c\left(\frac{1_{\ell^\epsilon\le3}}{\ell\epsilon}
                              +\epsilon^{-2}\ell^{-1-2\epsilon}\right).       \tag{2}
\]
The first term in the maximum pays a single atom, the second the approximately flat vector; it is important not to **add** these costs.

Write \(w_i=v_i^r\). For any subset I of indices with \(0<w_i\le1/2\), let \(\beta=\sum_{i\in I}w_i\) and
\[
 D_I=\sum_{i\in I}w_i(M-w_i^\epsilon),\qquad
 h(w)=\frac{w^\epsilon}{M-w^\epsilon}.
\]
By Cauchy, \((\sum_{i\in I}v_i)^2\le D_I\sum_{i\in I}h(w_i)\).
We have
\[
 \frac1\ell\sum_{i\in I}h(w_i)
      \le \frac{\beta^\epsilon}{M\ell^\epsilon-\beta^\epsilon}
                                   +\frac{C_2}{\ell\epsilon}.        \tag{3}
\]
Indeed h, extended by zero at 0, is increasing and concave on \([0,1/16]\): the sign of its second derivative is that of
\((1+\epsilon)w^\epsilon-(1-\epsilon)M\),
nonpositive there since \(\log((1+\epsilon)/(1-\epsilon))\le\epsilon\log 16\) for \(0<\epsilon\le1/4\). Replace the at most sixteen larger entries by zero and apply Jensen over all \(\ell\) sites; each removed term is \(O(1/\epsilon)\).

If no \(w_i>1/2\), take all positive sites. As \(M\ell^\epsilon\ge 1+c\), the main term of (3) times c is at most one (the case \(c=0\) is trivial). For \(\ell^\epsilon>3\) it is at most \(1/2\), so that the error is absorbed. In either case \(D_I\le2\) gives (2).

If there is one site of mass \(>1/2\), omit it from I. The empty I is immediate. Now \(\beta<1/2\); the main term of (3) times c is at most \(\beta^\epsilon\) because \(M\ell^\epsilon-\beta^\epsilon\ge c\). Hence after the error is included the factor is \(\le1-c_0\epsilon\) for some absolute \(c_0>0\). Also \(D_I\ge (1-2^{-\epsilon})\beta\). The remaining diagonal deficit is therefore at least \(c_1\epsilon^2\beta\), without using the deficit at the omitted site. The off-diagonal terms involving that site are at most \(2c\ell^{-1/r}\beta^{1/r}\). Optimizing the latter minus the deficit gives
\[
   O\!\left(c^{r/(r-1)}\epsilon^{-2/(r-1)}\ell^{-1/(r-1)}\right)
               \ll c\epsilon^{-2}\ell^{-1-2\epsilon}.
\]
Here \(1/(r-1)=(1+\epsilon)/(1-\epsilon)\ge1+2\epsilon\) and \(\epsilon^{-O(\epsilon)}\) is bounded. This proves (2).

## 3. All primary digits and all primes

On \(\mathbb Z/\ell^a\) let \(C_a\) be the maximum quadratic form of B on the unit \(r\)-ball. It equals the \(r\to r'\) norm for \(r'=r/(r-1)\): the kernel is a positive combination of nested subgroup indicators, and hence positive semidefinite, so apply Cauchy for this form; nonnegative entries allow nonnegative vectors. Put
\[
 A_a=\max_{0\le j\le a}(1+j)\ell^{-j\epsilon}.
\]
Partition into \(\ell\) cosets of the subgroup of order \(\ell^{a-1}\); let \(v_i\) be the r-norm on the i-th class. Between different classes B is identically \(\ell^{-a}\). The within-class cost is \(\le C_{a-1}\sum_i v_i^2\). By Hölder the cross-class cost is at most
\(\ell^{-1-(a-1)\epsilon}\sum_{i\ne j}v_i v_j\).
With \(c=\ell^{-(a-1)\epsilon}/C_{a-1}\le1\) and (2) this proves
\[
 \begin{split}
 C_a&\le\max\{C_{a-1},\ \ell^{-\epsilon}C_{a-1}+\ell^{-a\epsilon}\}
                   +O(\ell^{-(a-1)\epsilon} B_\ell),\\
 B_\ell&=\frac{1_{\ell^\epsilon\le3}}{\ell\epsilon}
                              +\epsilon^{-2}\ell^{-1-2\epsilon}.
 \end{split}                                                        \tag{4}
\]
The recurrence with no error and initial value 1 is *exactly* \(A_a\): if a candidate \(j<a\) attains \(A_{a-1}\), its incremented candidate \((2+j)\ell^{-(j+1)\epsilon}\) dominates \(\ell^{-\epsilon}A_{a-1}+\ell^{-a\epsilon}\), and using \(j=a-1\) as a test in the latter expression pays the new candidate at a. Since the map in (4) is 1-Lipschitz and \(\ell^{-\epsilon}\le2^{-\epsilon}\), we obtain uniformly in a
\[
                          C_a\le A_a+O(B_\ell/\epsilon).             \tag{5}
\]

For the \(O(\epsilon^{-2})\) excluded small primes, Young directly gives \(C_a\le(1-\ell^{1-r'/2})^{-2/r'}\ll1/\epsilon\), independently of a. For the other primes,
\[
  \sum_\ell B_\ell/\epsilon
  \ll \epsilon^{-2}\sum_{2\le j\le3^{1/\epsilon}}j^{-1}
       +\epsilon^{-3}\sum_{j\ge2}j^{-1-2\epsilon}\ll\epsilon^{-4}.
\]
Using \(A_a\ge1\), (5), and CRT tensorization as in [thin §2](thin.md) gives the following \(r\to r'\) norm bound on **any** cyclic group:
\[
       \|B\|_{r\to r'}\le
       \exp(O(\epsilon^{-4}))
                   \prod_{\ell\ {\rm prime}}\max_{j\ge0}(1+j)\ell^{-j\epsilon}.
\]
The product has finite support. Restricting to R points and using
\(\|f\|_r\le R^{\epsilon/2}\|f\|_2\) twice gives
\[
     \mathcal N_R\le
       \exp(O(\epsilon^{-4}))R^\epsilon\max_{n\ge1}\tau(n)n^{-\epsilon}.       \tag{6}
\]

## 4. The divisor cutoff

Order the increments \((\ell,j),\ j=1,2,\ldots\), by nonincreasing
\(\log(1+1/j)/\log\ell\); break ties arbitrarily. There are finitely many above each positive threshold. Take the longest initial segment whose product n of the primes, with repeats, does not exceed R. Let \(\epsilon\) be the next ratio and \(\ell_*\) its prime. This tends to zero; work with large R. Each prime is taken in its natural j order and the prefix maximizes \(\tau(n)n^{-\epsilon}\) since each increment has ratio of multiplicative factors \((1+1/j)\ell^{-\epsilon}\). Also \(R/n<\ell_*\), so
\[
               R^\epsilon\max_{u\ge1}\tau(u)u^{-\epsilon}
                          \le 2D_R .
\]
All primes below \(2^{1/\epsilon}\) occur in n at least once. Thus Chebyshev's lower bound on the log primorial, applied up to \(2^{1/\epsilon}/2\), gives \(\epsilon^{-1}\ll 1+L\). This proves (1).

For completeness the leading divisor term requires only Chebyshev's bounds. Using the first \(\lfloor(1-\alpha)\log R/\log\log R\rfloor\) primes gives the lower bound with factor \(1-\alpha\) for every fixed \(\alpha>0\), since the j-th prime is \(O(j\log(2j))\). For the upper bound, the primes up to \((\log R)^{1-\alpha}\) cost \(o(\log R/\log\log R)\) in log divisor count even at exponents \(\le\log_2 R\); all larger ones cost at most \((\log 2)\log R/((1-\alpha)\log\log R)\) by \(1+j\le2^j\). Send \(\alpha\) to zero.

**Application and limit.** In [thin](thin.md) one may now replace the energy term \(O_\epsilon(R^{-1+\epsilon})\) by \(R^{-1} D_R\exp(O(1+L^4))\), without any restriction on the ambient denominator. The lower bound shows why its \(R^{o(1)}\) loss cannot generally be replaced by a fixed polylogarithm. It tests only the zero-frequency cost; the original chirp sum or any prime-pair correlation need not attain this extremum.
