# R50b · Positive ordinary density with bounded band entropy

**Scope.** Elementary counting input, independent of the modified operator estimates. There is no shifted-prime estimate in this note.

## 1. Sample size

Let \(L=\log Z,\ l=\log L\). Fix \(F>10\), put \(z=L^F\), and let
\[
       \exp(L^{.01})\le D\le\exp(L^{.03}).
\]
Use all complete bands \(\mathcal P_j=\{p\in\mathbb P:z^{2^j}<p\le z^{2^{j+1}}\}\), starting at \(j=0\), up to and including the first one with upper endpoint at least \(2D\). The last upper endpoint is at most \((2D)^2\le\exp(L^{.04})\) eventually. The band count \(J\le .05l\) for sufficiently large Z, and
\[
             V_j=\sum_{p\in\mathcal P_j}1/p=\log 2+O(1/\log z)
\]
uniformly. We keep the full last band even when the actual d range truncates it; the support condition on selected products is separate.

There are at least \(e^{-\gamma}D/(4F)\) different **odd** integers \(d\in(D,2D]\) with a representation
\[
 d=u n,\quad 1\le u\le L,\quad n\ {\rm squarefree},\quad P^-(n)>z,
 \quad m_j=\#\{p\in\mathcal P_j:p\mid n\},\quad k=\sum_jm_j,
\]
\[
              .001l\le k\le l,\qquad
              \sum_{m_j>0}m_j\log(2m_j)\le100l.                    \tag{1}
\]
Here \(\gamma\) is Euler's constant, all logarithms are natural and all inequalities are uniform in D once F is fixed. The representation is unique since u is the entire part supported on primes \(\le z\). The same conclusion for any single interval \(I\subset (D,2D]\) of length \(H\ge D/L^b\), b fixed, holds with D replaced by H in the **count**, all other definitions unchanged.

For each odd \(u\le L\), take n uniformly in \(I/u\) sifted by \(P^-(n)>z\). For any squarefree \(f\le D^{.2}\) with \((f,\prod_{p\le z}p)=1\), including 1, the count in this sample divisible by f is
\[
          \frac{H}{u f}\prod_{p\le z}(1-1/p)\big(1+O_{A,F,b}(L^{-A})\big)
                                                                         \tag{2}
\]
for any prescribed fixed A. Indeed Bonferroni at adjacent orders about \(100l\) suffices: the harmonic moment \(\sum_{p\le z}1/p=O_F(\log l)\) gives a factorial tail \(\exp(-\Omega(l\log l))\); the total floor errors are at most \(z^{100l+3}=\exp(O_F(l^2))\), negligible compared with \(D^{.8}/L^{1+b}\). By Mertens' product and the odd harmonic sum, the total initial count is
\[
       (1+o(1))\,\frac{e^{-\gamma}}{F l}H
                     \sum_{\substack{u\le L\\u\ {\rm odd}}}1/u
          =(1+o(1))\,\frac{e^{-\gamma}}{2F}H.
\]

## 2. Discards inside each u sample

For \(n\in I/u\), the unsifted number with a prime square \(p^2\mid n,\ p>z\) is
\(O(H/(uz)+\sqrt{2D/u})\); this is a vanishing fraction even of the sifted sample. For all n, count distinct factors, and write \(k_0\) for the number of primes dividing n in \(z<p\le D^{.1}\), with \(m_j^0\) their counts in each band. Write
\[
       \lambda=\sum_{z<p\le D^{.1}}1/p
               =\log\log D-\log(F l)+O(1).
\]
By (2) with \(f=p\) and \(f=pq\) for distinct p and q,
\[
 \mathbb E k_0=\lambda+o(1),\quad
 {\rm Var}(k_0)\le\lambda+o(1),\quad
 \mathbb E\sum_j (m_j^0)^2
    \le (1+\max_j V_j)\lambda+o(1).
\]
For the last inequality the ordered same-band pairs cost at most the sum of squares of the corresponding truncated reciprocal masses. Since \(.009l\le\lambda\le .031l\) eventually, and at most ten distinct factors exceed \(D^{.1}\), Chebyshev removes only \(o(1)\) of the sample for the k restriction. Also
\[
 \mathbb E\sum_{m_j>0}m_j\log(2m_j)
       \le \mathbb E\sum_jm_j^2
       \le 2(1+\max_jV_j)\lambda+200+o(1)<.2l
\]
eventually, since \(\log(2s)\le s\) for \(s\ge1\). Markov at \(100l\) discards at most .002. These estimates prove (1), with slack.

## 3. Exact coloring probabilities and losses

Freeze one profile \(\mathbf m\) obeying (1). Omit empty bands. Independently and uniformly color each prime in band j by one of its \(m_j\) labels. For a **fixed** n in this profile the event of seeing all labels in every band has probability
\[
       \pi_{\mathbf m}=\prod_j\frac{m_j!}{m_j^{m_j}}\ge e^{-k}\ge L^{-1}.          \tag{3}
\]
Indeed the underlying primes are distinct, and \(s!\ge(s/e)^s\). On success the product of the k labels represents n exactly once, with each prime assigned its own color. The probability of the simultaneous success of several n is not used. For each cell write
\(V_{j,c}=\sum_{p\in\mathcal P_j:\ {\rm color}(p)=c}1/p\).
Its mean is \(V_j/m_j\), and its variance is at most \(O(1/(m_j z))\) by independence. Let Good mean that every cell is between half and \(3/2\) of its mean. By Chebyshev and the union bound
\[
             \Pr(\neg{\rm Good})\ll\sum_j m_j^2/z\ll l^2/L^F.
\]
In particular every fixed n succeeds in a Good coloring with probability at least \(\pi_{\mathbf m}/2\). On Good, \(1/(4m_j)< V_{j,c}<2/m_j\) eventually, so
\[
             \prod_{j,c}V_{j,c}^{-1}
                  \le \exp\left(\sum_jm_j\log(4m_j)\right)
                  \le L^{100+\log 2}.
\]
The normalizer can also be saved by working with ambient unnormalized weights, where appropriate.

For any nonnegative row cost \(E(d)\), and one fixed u and profile, the following is a deterministic consequence:
\[
          \sum_d E(d)\le
          2L\,\mathbb E_{\rm colors}
            \left[1_{\rm Good}\sum_{d:\ {\rm success}} E(d)\right].        \tag{4}
\]
The d sum is over its original support in this u and profile; the costs are independent of the colors. Thus any upper estimate uniform in the Good partitions transfers to the original absolute sums, and for any lower mass needed some one Good partition retains at least \(1/(2L)\) of that mass. The number of profiles is at most
\(\binom{\lfloor l\rfloor+J}{J}\le 2^{l+J}\le L^{.74}\).
Including every u and every profile therefore costs \(O(L^{2.74})\) against a uniform single-coloring upper bound. These comparisons also apply to count weighted by \(1/d\), or any fixed nonnegative weight. They do not assert cancellation for an arbitrarily recolored signed sum.
