# Two critical lists after a prime shift

**Scope.** Paper deduction using [Bienvenu, Acta Arith. 179 (2017), Thm 1.3, pp. 2–3 of the preprint](https://arxiv.org/pdf/1607.06625#page=3) as an input, not a new proof of that theorem. The result is for typical prime shifts. It does **not** specialize to the unshifted row of [CP](../batch20/critical-rows.md), nor give a common prime label.

## 1. Statement, including conditioning

Fix \(u>0,\ B>0,\ z\ge3,\ M_z=\prod_{\ell\le z}\ell\) and an odd residue b modulo \(M_z\). Products over \(\ell\) are over primes. Let \(X\to\infty\) through integers, \(L=\log X,\ P=uL\log L,\ X/L^B\le H\le X\). Take r uniformly among the primes in \((H,2H]\); independently take q uniformly in \((X,2X]\) with \(q\equiv b\bmod M_z\). For \(i=0,1\), put
\[
    Z_i(q,r)=\sum_{P<p\le2P,\ p\ {\rm prime}}1_{\mathbb P}(pq+2r+2i).
\]
For the model, let \(Q_\ell=b\bmod\ell\) for \(\ell\le z\); beyond z let the \(Q_\ell\)'s be independent uniform residues. At an odd prime write \(g_\ell=\ell/(\ell-1),\ s_\ell=1-1/(\ell-1)^2\), and
\[
 d_\ell(x,a)=
 \begin{cases}
  0&x=a=0,\\
  g_\ell&\text{exactly one of }x,a\text{ vanishes},\\
  s_\ell&\text{neither vanishes}.
 \end{cases}
\]
Indeed this is \(g_\ell\) times the probability that \(\pi x+2a\ne0\bmod\ell\) for a uniform unit \(\pi\). With r fixed, take
\[
 \lambda_i(r,Q)=2u\prod_{\ell>2}d_\ell(Q_\ell,r+i).
\]
Given Q, draw two independent Poisson variables with these means (mean zero is allowed). Their **mixture** over Q is denoted by \(\Pi_r\). The same Q is used for both. With \((n)_j=n(n-1)\cdots(n-j+1)\), put for \(k=(k_0,k_1)\) fixed nonnegative integers
\[
  A_k(r)=\mathbb E_q\prod_i(Z_i)_{k_i},\qquad
  m_k(r)=\mathbb E_Q\prod_i\lambda_i(r,Q)^{k_i}.
\]
Then uniformly in H in the stated range,
\[
 \mathbb E_r |A_k(r)-m_k(r)|^2=o(1),\qquad
 \mathbb E_r d_{\rm TV}(\mathcal L_q(Z_0,Z_1\mid r),\Pi_r)=o(1).
                                                                    \tag{1}
\]
In particular for the **first list** alone the predictor can be taken to be the fixed mixed Poisson distribution in CP. In this marginal the prime r is a unit at every prime up to any fixed cutoff once X is large. In the second list one may not simply use the same predictor: if \(3\mid b,\ r\equiv-1\bmod3\), that list is identically empty.

## 2. Arithmetic moments with separated labels

We require the following one- and two-copy computation. For \(a=1\) or 2 take independent row variables \(q_s\) (\(s=1,\dots,a\)) in the same residue b, and just **one** common r. Prescribe \(k_{s,i}\) slots of type i on row s; let \(t=\sum_{s,i}k_{s,i}\). In the expanded moment retain only tuples whose p labels are distinct **within each row**, even across its two types; across the two rows equality is allowed.

We may additionally restrict r to any fixed unit class \(c\bmod M_y\), \(y\ge z\), and normalize its average accordingly. Define a random residue array R by fixing \(R_\ell=c\) through y and choosing independent uniform **units** elsewhere. For each row take an independent copy \(Q^s\) of Q, independent of R. The separated moment tends to
\[
                  \mathbb E_R\prod_{s=1}^a m_{k_s}(R),               \tag{2}
\]
where R is substituted coordinate by coordinate. Without the added restriction use independent units at **all** odd primes, by averaging c. We prove (2) directly; in particular (2) with a=2 is not deduced by squaring an average.

Fix the labels. Use the forms
\[
                     r,\quad p q_s+2r+2i
\]
after writing \(r=c+M_y v,\ q_s=b+M_z w_s\). These are \(t+1\) forms in \(a+1\) variables. The linear parts are pairwise nonproportional, including across rows; within a row this uses separated labels. At scale \(3X\) the box volume is \(\gg_{y,z}X^{a+1}L^{-B}\), all values are positive, and the coefficients are \(O_{y,z}(L^2)\). Hence the hypotheses on size and volume of Bienvenu Thm 1.3 hold, with parameters fixed independently of the labels. Half-open faces may be removed at cost \(O_{y,z,t}(X^a L^{t+1})\) in the weighted sum. For systems with a local obstruction the prime count is exactly zero for X large: only primes \(\ell\le\max(y,t+1)\) can obstruct, as beyond this every nonconstant form excludes at most one hyperplane. All values exceed these primes.

On the admissible systems apply the cited relative asymptotic, which is uniform under these fixed size bounds. Prime powers of exponent at least two are negligible: each affected form attains \(O((PX)^{1/2}\log(PX))\) possible such values, each on \(O_{y,z}(X^a)\) lattice points, and all weights are polylogarithmic. This pays even after summing all \(O_t(L^t)\) labels. Each logarithm is \((1+o(1))L\) uniformly. Divide out the count of primes r in the class and the number of rows; this uses only the prime number theorem in fixed arithmetic progressions. Thus the expectation at one label tuple is \(L^{-t}\) times its normalized singular series, with a uniform relative error and negligible additive errors just described.

Here is that normalization explicitly. At \(\ell\le y\) the r factor \(g_\ell\) (also \(g_2=2\)) cancels against the r denominator. At all larger primes its weighted unit restriction is equivalent to averaging a uniform unit \(R_\ell\). At \(\ell\le z\) all row coordinates are fixed, beyond z independent uniform. The factor at two is \(2^t\); the remaining local factors are
\[
       \gamma_\ell=
       \mathbb E_{R_\ell,Q_\ell^s}
       \prod_{s,i,p}g_\ell 1_{pQ^s_\ell+2(R_\ell+i)\ne0\ \bmod\ell}.
                                                                    \tag{3}
\]
For a finite set of primes, averaging labels gives independent uniform units in each slot by the prime number theorem in fixed progressions and CRT. The number of labels is asymptotic to \(uL\); conditioning on distinctness in each row changes every bounded finite test by \(o(1)\). Averaging (3) over those units gives exactly the indicated d factors in (2). It remains to justify the passage through the infinite product.

## 3. Collision tails

For \(\ell>\max(y,2t+2)\), the usual first two inclusion-exclusion bounds on hyperplanes give
\[
 \gamma_\ell=1+O_t(\ell^{-2})
   +O_t\Big(\ell^{-1}\sum_{\Delta}1_{\ell\mid\Delta}\Big),           \tag{4}
\]
in the sense of an absolute error bound. Use as \(\Delta\) the labels themselves and the differences of two labels on the same row, all nonzero. Indeed include the form r before conditioning: off these divisors every two forms have independent linear parts modulo \(\ell\). On the divisors all single forms still exclude exactly \(1/\ell\) of points.

For \(Y>\max(y,2t+2)\) and a fixed \(C>0\), each quantity
\(\exp(C\sum_{\ell>Y,\ell\mid\Delta}1/\ell)\) tends to 1 in **every fixed finite norm** in the iterated limit X first, then Y, under the label average. To see this for a difference, fix the first prime. For squarefree \(d\le P^{1/3}\), divisibility of the difference by d has probability \(O_t(1/\varphi(d))\) by Brun–Titchmarsh, also when excluding finitely many previous choices. Expand the product using nonnegative divisor coefficients bounded by \(C_1^{\omega(d)}/d\), increasing \(C_1\) for the required moment. On the small divisors the nonconstant part sums to at most
\(\prod_{\ell>Y}(1+C_1/(\ell(\ell-1)))-1=o_Y(1)\).
On the rest use \(P^{-1/3}(1+C_1)^{\omega(|\Delta|)}=P^{-1/3+o(1)}\). For a single prime label this estimate is immediate. The finitely many differences can be combined by Hölder. Consequently the product through Y has bounded second moment uniformly in Y (use (4) starting at a fixed large cutoff), and the omitted product tends to 1 in mean square by the same argument. This justifies taking the limit and proves (2).

On the model side the products defining \(\lambda_i\) converge: outside zeros the absolute logarithmic tail is at most a constant times
\(\sum\ell^{-2}+\sum_{\ell\mid r+i\text{ or }Q_\ell=0}1/\ell\). For the random unit array R use \(R_\ell+i=0\) in place of divisibility. The expected number of simultaneous zeros above Y is \(O(\sum_{\ell>Y}\ell^{-2})\) for the independent arrays. All fixed moments of the positive upper products are bounded. Indeed random Q and R give local costs \(1+O_t(\ell^{-2})\) beyond y. For an actual random prime r the exceptional divisors of r or \(r+1\) have the same exponential tail estimate as in the preceding paragraph, now using \(H^{1/3}\) and the unit progression \(-1\bmod d\) for \(r+1\); the probability of some simultaneous zero above Y is at most \(\mathbb E_r\sum_{\ell>Y,\ell\mid r(r+1)}1/\ell=o_Y(1)+o_X(1)\). This proves convergence in every fixed finite norm of the truncated model to the full one, in the same iterated sense, for actual r as well. A finite conditioning multiplies the bounds by at most a fixed constant.

## 4. Recover the conditional moments and the law

For a single type (2) already controls every fixed factorial moment, since within that type the expansion uses distinct labels. Therefore the ordinary moments of \(Z_0+Z_1\) of every fixed order are bounded after averaging both variables, also with the fixed congruence restrictions. For any fixed k, the discarded terms within one row are between zero and
\((Z_0+Z_1)^{k_0+k_1}1_{D(q,r)>0}\) with D as in [the diagonal calculation](diagonal.md). That calculation gives \(\Pr(D>0)=O(1/L)\), still true after conditioning since both restrictions have positive limiting probability. Hence the conditional mean of the discarded terms has \(L^2_r\) norm \(O_k(L^{-1/4})\) with fixed parameters, by Jensen then Cauchy–Schwarz using the moment of order \(4(k_0+k_1)\). The conditional separated moments have bounded \(L^2_r\) norm. It follows from (2) that
\[
   \mathbb E_r A_k^2\to\mathbb E_R m_k(R)^2,\qquad
   \mathbb E_r[A_k f(r)]\to\mathbb E_R[m_k(R) f(R)]
\]
for every bounded function f of a **fixed finite** list of residues (restrict to each unit class and average). Here R has independent uniform unit entries. Use for f the model moment obtained by truncating the products at Y, and then increase Y. Section 3 and Cauchy–Schwarz allow replacing f by the full \(m_k\) on both sides and also show \(\mathbb E_r m_k(r)^2\to\mathbb E_Rm_k(R)^2\). This proves the first claim of (1).

For clarity, the second claim requires no uniform high-dimensional error from Bienvenu. Fix \(j_0,j_1\ge0\). The alternating binomial expansion of
\(1_{\{Z_0=j_0,Z_1=j_1\}}\) truncated at total additional degree n has expectation
\[
 \sum_{\substack{h_0,h_1\ge0\\h_0+h_1\le n}}
 \frac{(-1)^{h_0+h_1} A_{j+h}(r)}
 {j_0!j_1!h_0!h_1!}.
\]
It is an upper bound for even n and a lower bound for odd n: choose \(j_i\) labels from each list, then forbid all remaining labels by Bonferroni. The same sandwich for \(\Pi_r\) uses \(m_{j+h}\). For each fixed n the two truncations agree in mean absolute error up to \(o(1)\). The mean model gap at additional degree \(n+1\) converges to
\[
 \mathbb E_{R,Q}
  \frac{\lambda_0^{j_0}\lambda_1^{j_1}(\lambda_0+\lambda_1)^{n+1}}
              {j_0!j_1!(n+1)!}.
\]
It tends to zero as n increases. Indeed
\(\|\lambda_i\|_d=O_{u,z}(1+\log(d+2))\) under the independent arrays: bound the product through \(d+2\) trivially by Mertens, and use \(1+O(d/\ell^2)\) for the expected local d-th power afterwards, since a zero residue on either input is \(O(1/\ell)\). Thus each individual probability converges in mean absolute error. Uniform tightness on average follows from the bounded first moments. Summing on a fixed square and then sending its width to infinity proves the second assertion.

The first-list model after truncation at fixed Y is exactly that of CP with the same truncation, since \(r>Y\). Removing the truncation costs vanishing mean TV by coupling Poisson variables at two intensities with mismatch probability at most the absolute difference of the intensities. This proves the marginal claim. No arithmetic distribution is asserted at a fixed exceptional r.

## 5. A boundary for continuation

The separated computation established (1) for \(H\ge X/L^B\) for every fixed B. Its proof uses a second true direction of variation. Taking \(H=1\) does not recover the fixed shift; even if the parameter r were set to 1 by hand, the forms as functions of q alone are parallel. Likewise, after setting \(p=p'\), the two parallel forms \(pq+2r,pq+2r+2\) never become a finite-complexity pair by making H long. Their joint contribution discarded in §4 is small in the displayed limiting norms, but by [the exact inversion](diagonal.md) resolving its natural scale would solve a much stronger problem.

A specific **open target** for this packet is to take \(H=\exp(\sqrt L)\) and prove just the first-list second factorial moment in \(L^2_r\) for all fixed \(u,z,b\). A successful proof needs both a single q and a pair of independent q variables with one common r. It would give an almost-all result for prime shifts smaller than every fixed power of X, not the CP assertion for a shift selected in advance.
