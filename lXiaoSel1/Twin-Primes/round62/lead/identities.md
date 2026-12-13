# R62 · Information in the middle identities, not just their count

**Paper deduction.** The arithmetic inputs are [R59 §§2–3](../../round59/lead/conditional.md) and [R58 exact-count §§1–3](../../round58/correlation/exact-count.md), hence ultimately [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10) as printed. No numerical claim of priority or formal verification. All logarithms, including those used in entropy, are natural.

## 1. Statement

Keep [R61 §1](../../round61/lead/same-row.md) **without extra conditioning**: choose p uniformly among primes in \((X,X+H]\) in a reduced progression \(a\bmod m\), where \(H/X=\delta\in[L^{-\beta},1]\), \(m\le L^\tau\), \(L=\log X,\ \ell=\log L\). Fix \(h\ne0,\ 0<\alpha<\theta<1/2\), and put \(U=e^{L^\alpha},\ Z=e^{L^\theta}\). In
\[
                  p-h=BCT
\]
take the complete products of primes \(\le U,\ (U,Z],\ >Z\), with multiplicities. The information of the product C is that of its whole factorization. Set
\[
 s=(\theta-\alpha)\ell,\qquad
 d(\delta)=\delta^{-1}\int_1^{1+\delta}\log y\,dy,\qquad
 H_f=-\int_0^\infty f(x)\log f(x)\,dx .
\]
Here f is the density of the sum of a Poisson process of intensity \(dy/y\) on \((0,1]\), and \(\gamma\) is Euler's constant. With \(g=(a-h,m),\ G(l)=l/(l-1)\), let
\[
 \begin{split}
 u_l&=1-1/(l-1)\quad(l\ {\rm prime}),\\
 A_U&=-\log g+\!\!\sum_{\substack{l^e\Vert m\\ l^e\mid g}}\log G(l)
          -\!\!\sum_{\substack{l\le U\\l\nmid hm}}u_l\log u_l ,\\
 D_X&=\log\frac{X L\varphi(m)}H+d(\delta)+A_U-\gamma+H_f.
 \end{split}
\]
Use \(0\log0=0\). Then for arbitrary fixed \(N>0\),
\[
 \begin{array}{ll}
 I(C;B)=O_N(L^{-N}),       & I(B;T)=o(1),\\
 I(C;T)=s+o(1),            & I(C;B,T)=s+D_X+o(1),\\
 I(C;B\mid T)=D_X+o(1),    & I(B;T\mid C)=D_X+o(1).
 \end{array}                                                        \tag{1}
\]
In contrast, [R60](../../round60/lead/information.md) finds \(I(\Omega(C);B,T)\) of order \(1/s\). Neither the near independence of B from each of C,T separately nor the count law describes the information about the **identities** when the outside records are seen together.

For example when \(H=X,m=1\),
\[
 I(C;B,T)=(1+\theta)\ell+(2\log 2-1)+\mathfrak c_h+H_f+o(1),
 \quad
 \mathfrak c_h=\sum_{l\ {\rm prime}}
     \{\log(1-1/l)-1_{l\nmid h}\,u_l\log u_l\}.                       \tag{2}
\]
The series converges absolutely by cancellation at large l. The leading coefficient depends on the upper cut, not the lower cut. In (1), all errors tend to zero uniformly for fixed parameters as above. A fluctuation result is given in §4.

## 2. Entropies of the small records

Write \(\mathsf H\) for discrete entropy. R59 §2 identifies in absolute mass the law of \((B,C)\) with the independent small-prime laws \(\pi_b,\xi_c\) of [R56 §1](../../round56/lead/exterior.md) on the respective ranges, to every fixed inverse-log precision. In particular, for the **sampled** B and C,
\[
 \begin{split}
 \mathsf H(B)&=\mathbb E\log B+A_U+O_N(L^{-N}),\\
 \mathsf H(C)&=\mathbb E\log C+s+O_N(L^{-N}),\\
 I(C;B)&=O_N(L^{-N}).
 \end{split}                                                        \tag{3}
\]
To see the entropy precision directly, collapse products greater than \(3X\) to a cemetery point. The true products never need this point, and log alphabet sizes are \(O(L)\). For the comparison laws the omitted entropy and first log moment are smaller than any fixed log power. Indeed for a supported product d from either law its probability is \(\gg1/(d\log Z)\): multiply the nonzero zero-exponent probabilities by Mertens, handle 2 separately, and note that forcing a compatible residue can only increase the local probabilities. Also \(\mathbb E d^{1/\log Z}\ll 1\) by the Euler products (the forced part is \(\le m\) and \(\sum_{l\le Z}(\log l)/l\ll\log Z\)). Thus even the log moment beyond \(3X\) has an exponential saving in \(L/\log Z\). Apply the elementary common-part entropy bound [R60 (2)](../../round60/lead/information.md).

For B the expected correction \(-\log(b\pi_b)\) under the model is exactly \(A_U\). At a prime outside mh it is \(-\log u_l\) only at exponent zero, and at 2 with \(u_2=0\) this outcome is impossible. A prime power in m forces the stated truncated exponent, with a geometric tail precisely in the case \(l^e\mid g\). For C the analogous correction has mean
\(\sum_{U<l\le Z}-u_l\log u_l=s+O_N(L^{-N})\) by partial summation and the prime number theorem. In fact
\[
                     -\log(c\xi_c)=s+o_{\Pr}(1),                     \tag{4}
\]
by the variance bound \(O(\sum_{l>U}l^{-3})\) and transfer in total variation. Mertens applied to the B correction gives \(A_U=\alpha\ell+\gamma+\mathfrak c_h+o(1)\) when \(m=1\).

## 3. The large records: why total variation is enough here

For the joint law P of \((B,T)\), for the marginal T, and for the product CT, we claim respectively
\[
 \begin{split}
  \mathsf H(B,T)&=\mathsf H(B)+\mathbb E\log T-\gamma+H_f+o(1),\\
  \mathsf H(T)&=\mathbb E\log T-\gamma+H_f+o(1),\\
  \mathsf H(CT)&=\mathbb E\log(CT)-\gamma+H_f+o(1).
 \end{split}                                                        \tag{5}
\]
Here the generic finite-alphabet entropy estimate times \(O(L)\) would be too large. On the joint alphabet with \(\sqrt X\le t\le3X,\ P^-(t)>Z,\ \pi_b>0\), use the reference **measure**
\[
         \mu_{bt}=\pi_b e^\gamma/t,\quad
         x_t=\log(X/t)/\log Z.
\]
Its total mass is \(O(L)\). There are no samples with \(\pi_b=0\). The omitted range \(t<\sqrt X\) costs \(O_N(L^{-N})\) even with an extra factor L, by the Rankin estimate of §2 or R59 applied to the product BC. Its entropy contribution obeys the same type of estimate by the alphabet bound and binary entropy.

For some fixed \(c>0\), [R58 (2), (4)–(5)](../../round58/correlation/exact-count.md) give
\[
       \sum_{b,t}\mu_{bt}|P_{bt}/\mu_{bt}-f(x_t)|\ll L^{-c}.           \tag{6}
\]
Indeed \(D_Z^*/\log Z=e^\gamma+O_N(L^{-N})\) by the prime number theorem, and the point-sum density truncated at \(e^{-s}\) differs from f by \(O((1+s)e^{-s})\) in \(L^1\). That estimate also holds under the sampled weights by bounded variation and the uniform quadrature there. One can take any \(0<c<\theta-\alpha\). This gives the analogous comparison for T by summation. For CT use the T assertion with lower and upper exponents \(\alpha/2,\alpha\), so that its large record is exactly CT, with \(x_{ct}=\log(X/(ct))/\log U\) and reference \(e^\gamma/(ct)\). No joint comparison with a different independent integer sample is being asserted.

On the retained joint alphabet, \(P_{bt}/\mu_{bt}\ll L^{O(1)}\) pointwise: the possible number of middle integers is at most \(3X/(bt)\) by ignoring primality, the total prime sample is \(\asymp H/(\varphi(m)L)\), and \(\pi_b\gg1/(b\log U)\). Likewise for either single record use just its possible number of multiples. Hence (6) allows replacing \(P/\mu\) by f in the integral of \(z\log z\), with error \(o(1)\). For instance truncate below \(L^{-4}\), costing \(O(L^{-3}\ell)\), and use Lipschitz constant \(O(\ell)\) thereafter. The function f is nonincreasing and bounded on \((0,\infty)\), and \(\int e^x f(x)\,dx<\infty\); thus \(f\log f\) extended by zero has bounded variation and integrable tails (use monotonicity to get \(f(x)\ll e^{-x}\) for \(x\ge1\)). Quadrature applies to it as well. We obtain
\[
            \sum P\log(P/\mu)=-H_f+o(1).
\]
Since \(-\sum_b\Pr(B=b)\log\pi_b=\mathsf H(B)+o(1)\) by the same tail and finite-sample estimates as in §2, expanding the reference gives (5).

Products on disjoint prime ranges encode their factors without loss, so \(\mathsf H(C,T)=\mathsf H(CT)\), whereas
\(\mathsf H(B,C,T)=\log(H/(\varphi(m)L))+o(1)\), by uniform sampling of p and the prime number theorem in the indicated small progression. Finally
\(\mathbb E\log(BCT)=\log X+d(\delta)+o(1)\)
by partial summation. Substitution gives (1), including the conditional informations by the chain rule, and then (2).

## 4. The deviations of the information densities

This section also describes how much the individual records can fluctuate around (1). Now fix h, m, a and assume \(\delta\to\delta_0\in[0,1]\). For jointly discrete random records define
\[
 \imath(A;D)=\log\frac{\Pr(A,D)}{\Pr(A)\Pr(D)}
\]
evaluated at the observed values. Take independent random variables \(D_1,D_2\) of density f, \(R\) uniform on \([0,1]\), and independent Bernoulli variables \(I_l\) of success probabilities \(u_l\), independent of all the preceding variables. Write
\[
  Z_0=\sum_{\substack{l>2\\l\nmid hm}}(-\log u_l)(I_l-u_l),
  \quad V_0=\log(1+\delta_0 R)-d(\delta_0),\qquad d(0)=0 .
\]
The series converges in mean square by the summable variance bound. The following two convergences hold jointly:
\[
 \begin{split}
 \imath(C;T)-s
       &\ \Longrightarrow\ \log f(D_1)-\log f(D_2),\\
 \imath(C;B,T)-(s+D_X)
       &\ \Longrightarrow\ Z_0+V_0-\log f(D_2)-H_f.                 \tag{7}
 \end{split}
\]
These are limits in distribution, not a uniform assertion about all rows. The two limits share \(D_2\).

Indeed an absolute-mass approximation of a true mass P by nonnegative masses M with error \(o(1)\) gives \(M/P\to1\) in P-probability by Markov, whether or not M has mass exactly one. Thus the logarithms in (7) may use (6) and its analogues along with \(\xi_c\) from (4), at additive \(o_{\Pr}(1)\) cost. Values where a model log does not exist are negligible. Using the exact uniform mass of the full triple, the left sides become
\[
 \begin{split}
    &\log f(x_{CT})-\log f(x_T)+o_{\Pr}(1),\\
    &[-\log(B\pi_B)-A_U]+[\log((p-h)/X)-d(\delta)]
                      -\log f(x_T)-H_f+o_{\Pr}(1).
 \end{split}
\]

By R59 §2 and the independent Euler law, \((\log B/\log U,\log C/\log Z)\) tends jointly to independent \(D_1,D_2\). To check this directly, at an unrestricted prime \(l>2\) not dividing h the Laplace factor for the first sum has expansion
\[
  1+\frac{e^{-t\log l/\log U}-1}{l}
           + O_t\!\left(\frac{\log l}{l^2\log U}\right).
\]
The log of the product tends by partial summation to \(\int_0^1(e^{-ty}-1)\,dy/y\). The finitely many fixed exceptional primes contribute \(o(1)\) in log, and for the second coordinate the omitted lower range contributes \(O_t(\log U/\log Z)\). This proof remains valid after discarding any fixed list of small primes. Thus the limiting pair is independent of every fixed finite sum in \(Z_0\), and then of the limiting correction by its mean-square tail under the product law and TV transfer. The variable \((p-X)/H\) is asymptotically uniform and independent of these variables: repeat R59 §2 on any fixed positive fractional subinterval of the original interval with precisely the original thresholds, and use the prime number theorem in the class. This verifies joint convergence by testing intervals of that last variable. Since
\[
 x_{CT}=\log B/\log U+o(1),\qquad x_T=\log C/\log Z+o_{\Pr}(1)
\]
and f is continuous and positive at every positive argument, (7) follows.

For \(h=2\), even these identities keep the prime count of \(p-2\) random. Large information in the middle factorization is not a lower bound on the exceptional event that \(p-2\) itself is prime.
