# R97-L21 · Unsigned near-half incidences: true exclusion cost and an ordinary two-bin law

**Result.** We price the count in [L18 (1)](low-pivots.md) before adding its Möbius signs. Its ordinary mass is asymptotic to \(2^l e^{-\gamma_E}/\pi\); it has the same limiting sorted shape as the central odd sharp **square** of [L20](palm.md), but a different mass. If even one other division at the same input is macroscopically inequivalent to a given one, that incidence has exponentially smaller total cost, on the actual shifted-prime sample as an upper bound. The saving is **relative to \(2^l\)**. It is not an absolute \(o(1)\) estimate of the unscaled signed sum.

## 1. Incidence measure

Take \(l\ge3\), positive coordinates x summing to 1 with
\(d\mu_l^1=\prod_{i<l}dx_i/(l!\prod_i x_i)\). Single out the minimum \(t\) (ties have measure zero), let \(v=\log(1/t)\) and \(S\) a subset of the other \(l-1\) labels, \(T\) its complement within those labels. Put \(x_S=\sum_{i\in S}x_i\). Call S valid if
\[
                         1/2-t<x_S<1/2.
\]
Then T is also valid; both are nonempty. Write \(A^\#\) for the number of valid oriented S. Write \(A=\sum_S(-1)^{|S|}1_{\rm valid}\) as in L18.

For the genuine upper comparisons, use \(x_i=\log_n p_i\) at the distinct prime factors of a squarefree n, \(I_l=1_{\mu^2(n)=1,\Omega(n)=l}\), with
\([F]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)F(n)\),
\(H=2\prod_{p>2}(1-(p-1)^{-2})X/\log^2X\) over primes. Fix either \(h=2\) or \(h=-2\). X goes to infinity first at each fixed l. The nonnegative ordinary estimates below transfer as upper bounds with factor \(K=3.243310\): use [LD12 (6)](../../round89/long-divisors/riesz.md) on the compact boxes, then [L18 §2](low-pivots.md) at the smallest prime. All finite-order division tests used below have piecewise planar boundaries, and discarded tests are bounded by \(A^\#\) times a constant at fixed l.

Define the truncated mass at total s by
\[
 U_j(s,t)=\int_{\min y_i>t}d\mu_j^s(y),\qquad
 d\mu_j^s(y)=\prod_{i<j}dy_i/(j!\prod_{i\le j}y_i).
\]
For \(0<t<s<1,\ j\ge1\), let Y have density \(1/(v y)\) on \((t,1)\) and use independent copies. Choosing one label in proportion to its size eliminates its reciprocal:
\[
 U_j(s,t)=\frac{v^{j-1}}{(j-1)!\,s}\Pr\!\left(\sum_{i=1}^{j-1}Y_i<s-t\right).
                                                               \tag{1}
\]
For \(j=1\) use an empty sum. Set \(U_j=0\) at \(s\le t\). More precisely, after a size-weighted choice, the remaining \(j-1\) labels have the independent law in (1) conditioned on its event, and the chosen label is s minus their sum. This is an identity for positive density, not an assumption on primes.

Distinguishing the minimum and summing over S partitions the original factorial:
\[
 \int A^\#d\mu_l^1
 =\sum_{\substack{j+k=l-1\\j,k\ge1}}
     \int_0^{1/l}\frac{dt}{t}\int_{1/2-t}^{1/2}
            U_j(s,t)\,U_k(1-t-s,t)\,ds .                              \tag{2}
\]
The factors \(j!,k!\) already occur inside U. A true integer example is a split \(n=pab,\ p=P^-(n),\ p^{-1}<a/b<p\) with every prime of ab strictly larger than p. No primality of a or b is assumed.

## 2. Exact total and color law on the ordinary simplex

Insert (1) twice in (2), put \(s=1/2-tw,\ w\in(0,1)\), and set \(s'=1-t-s\). The measure before the multiplier \(1_{v>\log l}\Pr_j\Pr_k/(ss')\) is exactly \(2^{l-3}\) times the law of three independent variables:
\[
       v\sim{\rm Gamma}(l-2,1),\qquad j-1\sim{\rm Bin}(l-3,1/2),
       \qquad w\sim{\rm Unif}(0,1).                                  \tag{3}
\]
Here \(\Pr_j,\Pr_k\) denote the probabilities in (1) for the two totals, and Gamma uses rate 1. In particular \(v/l\to1,\ j/v,k/v\to1/2\) in probability. For \(l\ge5\), the multiplier is bounded by an absolute constant (define it to be zero outside its indicated range).

We give the probability limit used in (3). For \(v\to\infty,\ (j-1)/v\to q>0\), the sum of \(j-1\) variables in (1) converges in law to a variable Z of Laplace transform
\[
 \mathbb E e^{-hZ}=\exp\!\left(q\int_0^1(e^{-hy}-1)\frac{dy}{y}\right).
\]
Indeed the transform before the limit is \((1+v^{-1}\int_t^1(e^{-hy}-1)dy/y)^{j-1}\); tightness follows from the bounded mean, and Laplace transforms determine the limit. The limiting law has no atoms. For \(0<d<1\) the probability that every \(Y_i\le d\) tends to \(d^q\). Otherwise condition on the index of the first \(Y_i>d\); that variable has density bounded by \(1/(d\log(1/d))\) and is independent of the others given the index. Thus every open interval of width \(\eta\) has limiting mass at most \(d^q+\eta/(d\log(1/d))\); let \(\eta\downarrow0\), then \(d\downarrow0\).

For \(0<s<1\), conditioning first on all \(Y_i<s\) and rescaling by s gives the same limiting sum with cutoff \(t/s\). Therefore
\[
      \Pr(Z<s)=C_q s^q,\qquad C_q=\Pr(Z<1)=\frac{e^{-q\gamma_E}}{\Gamma(q+1)} .
\]
For the constant, multiplying the limiting Laplace transform by \(h^q\) gives \(e^{-q\gamma_E}\) at infinity, since \(\int_0^h(1-e^{-z})dz/z=\log h+\gamma_E+o(1)\) by integration by parts and \(\Gamma'(1)=-\gamma_E\). Integrating the density on \((0,1)\) gives \(C_q\Gamma(q+1)\) instead, as required. The same cdf limit holds for \(s-t\) with s tending to a fixed positive interior value.

At \(q=1/2\), the multiplier in (3) tends in probability and in mean absolute difference to \(2C_{1/2}^2=8 e^{-\gamma_E}/\pi\). Hence
\[
 \boxed{\quad 2^{-l}\int A^\#d\mu_l^1\longrightarrow e^{-\gamma_E}/\pi,\qquad
 \limsup_{l\to\infty}2^{-l}\limsup_X [I_l A^\#]\le K e^{-\gamma_E}/\pi.\quad} \tag{4}
\]
In the ordinary incidence law, both parities of j have asymptotic mass one half, since they do so in (3) and the change of density tends to a constant in mean. In fact the normalized marginal on \((v,j,w)\) differs from (3) by \(o(1)\) in variation.

Conditionally on \((v,j,w)\), the two lists are independent. For a typical sequence of parameters of (3), the first mass-weighted pick divided by s in the first bin converges to a variable V with density \(q(1-z)^{q-1}\) on \(0<z<1\): the remaining mass has law \(Z\mid Z<s\). The conditional remaining list given its mass has exactly the same reciprocal law with one fewer label. Repeating gives convergence of any fixed number of successively chosen fractions to independent copies of V in each bin. In detail the one-step limit is uniform on any compact subinterval for the remaining mass, by the sequential argument above. For any fixed number of steps, first discard a neighborhood of zero for that mass using the preceding limit (its limiting mass is strictly positive almost surely), then shrink the neighborhood. This proves the assertion by induction on bounded continuous tests. In either bin the limiting mean residual fraction after m picks is \((q/(q+1))^m\). The residual controls the sorted \(\ell^1\) distance as in [L20 §3](palm.md), and the distinguished minimum tends to zero. Thus the full sorted list has the two-bin limit of L20 with \(a=q=1/2\), **also given either parity of j**, since conditioning on a parity of probability \(1/2\) preserves the typical parameter limits. This conclusion concerns ordinary incidences; an upper cap cannot force parity balance on primes.

## 3. An exponentially small exception for the original near-half products

Define the distance up to reversal of two divisions at the same n by
\[
 d(S,R)=\min\{x_{S\triangle R},\,1-t-x_{S\triangle R}\}.
\]
Let \(E_l(\epsilon)\) mean that *some* two valid divisions have \(d(S,R)\ge\epsilon\). For any fixed \(0\le b<1-\log2,\ 0<\epsilon_0\le1/4\), put
\[
 \epsilon=\epsilon_0 e^{-bl},\quad c=\log 2+b,\quad I(c)=c-1-\log c>0 .
\]
Then in the same order of limits,
\[
 \boxed{\quad
 \int 1_{E_l(\epsilon)} A^\# d\mu_l^1+
           \limsup_X[I_l1_{E_l(\epsilon)} A^\#]
 \ \ll_{b,\epsilon_0}\ 2^l e^{-I(c)l}.\quad}                         \tag{5}
\]
At fixed positive resolution the exponent \(I(\log2)>.05966\). This is a leading-scale statement, not the \(o(1)\) absolute error in the much coarser localization of L18.

For \(v<cl\) the gamma law (3) gives (5) by exponential Markov at tilt \(1-1/c<0\). Suppose now \(v\ge cl\), so \(t\ll\epsilon\) with arbitrarily small ratio for large l. The distance is a pseudometric by taking weighted Hamming distance modulo the global flip, an isometry. In the exceptional event each valid S therefore has some valid R with \(d(S,R)\ge\epsilon/2\). Counting all such ordered pairs dominates the left count.

Split the labels other than the minimum into four boxes of respective masses
\(a=x_{S\setminus R},\ b'=x_{S\cap R},\ c'=x_{R\setminus S},\ d'=1-t-a-b'-c'\).
Put \(u=a+b',\ w'=b'+c'\), both in \((1/2-t,1/2)\). The condition on d implies \(a+c',b'+d'\ge\epsilon/2\). Since \(|a-c'|<t,\ |b'-d'|\le t\), all four boxes have mass at least \(\epsilon/8\). For given \(u,w'\), integration in \(b'\) costs
\[
 \int\frac{db'}{a b' c' d'}\ll
 \int_{\epsilon/8}^{1/2-\epsilon/8}
             \frac{db'}{(b')^2(1/2-b')^2}\ll1/\epsilon.
\]
Here \(a,c'\) are comparable to \(1/2-b'\) and \(d'\) to \(b'\); the change \((a,b',c')\mapsto (u,b',w')\) has unit Jacobian. Use (1) without its probability on each box. The four factorials, after removing one label per box, sum to \(4^{l-5}/(l-5)!\), and the two free widths cost \(t^2\). Including the minimum, the whole bound is thus
\[
  \ll\epsilon^{-1}\int_{cl}^\infty e^{-2v}
                    \frac{(4v)^{l-5}}{(l-5)!}\,dv
   \ll_{c}\epsilon^{-1}2^l e^{-I(2c)l}.
\]
The last step is the upper tail of a Gamma of shape \(l-4\), with \(2c>1\). Since \(I(2c)-I(c)=c-\log 2=b\), (5) follows. The same comparison applies at fixed l to the true test by §1. The count includes both orientations and does not identify the sign of a split with the product of its two Möbius signs.

The check incidence97.py uses exact subset and partition counts, an analytic one-box constant and real integer shifts. The rate bound is not estimated from those finite data.
