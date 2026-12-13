# R42 · Two-coordinate prime output law above ordinary multipliers

We use the second estimates of [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10) as stated, and ordinary prime BV, PNT and an upper sieve. The argument combines the [two-coordinate estimate](../../round41/lead/two-deletions.md) with the [reciprocal lift](../../round41/repository/ordinary-deletion.md) but keeps **both d and the large prime q fixed** in the final conditional expectation. The short cell labels and q must be recovered without allowing them to depend illegally on the factors averaged by Hughes.

## 1. Sampling and conclusion

Fix \(0<\rho<1\). Write \(L=\log X,\ \ell=\log L,\ S=2\prod_{p>2}(1-(p-1)^{-2})\). With \(c=2,\vartheta=1/3,\kappa=1/20,A=50\) let \(K=K_0,B,C_\flat\) be the constants from Hughes. Choose fixed
\[
       0<\alpha<\beta<\min(1/20,1/(100K)).
\]
Use the n bands of primes \(\mathcal P_i=(\exp w_i,\exp(2w_i)]\cap\mathbb P\), \(w_i=L^\alpha16^{i-1},\ 2w_i\le L^\beta\). Thus \(n\asymp\ell\), eventually \(n<.182\ell\). Partition each band into \(\lceil100nw_i\rceil\) cells of equal logarithmic width. A cell I has lower endpoint \(y_I\) and length \(\asymp y_I/n\), and \(p/y_I\le\exp(.01/n)\) throughout. Write \(b_I=\sum_{p\in I}1/p,\ b_i=\sum_{p\in\mathcal P_i}1/p=\log2+o(1)>.69\).

Sample as follows.

* On odd integers \(D_1<d\le D_2\), sample with probability proportional to \(1/d\), where \(1\le D_1<D_2\le X^\rho,\ J=\log(D_2/D_1)\ge nL^\beta\). Their mass V is \(\asymp J\).
* Choose two **different** band indices \(i<j\) uniformly. Choose cells I in i and R in j independently with probabilities \(b_I/b_i,b_R/b_j\).
* Choose a prime q uniformly with \(1.15X/(d y_I y_R)<q\le1.5X/(d y_I y_R)\).

For \(h=\pm2\) use \(G(d)=\prod_{p\mid d}(p-1)/(p-2)\) and set
\[
 F_h=\frac{L}{S G(d)b_I b_R}
        \sum_{u\in I,v\in R}\frac{1_{\mathbb P}(dquv+h)}{uv}.
\]
Here and throughout, cells consist of primes. Then uniformly in those intervals
\[
                   \mathbb E|F_h-1|^2\ll_{\rho,\alpha,\beta} n^{-1/2}.                \tag{1}
\]
All \(dquv\) lie in \((X,2X]\). In particular for \(1-O(n^{-1/4})\) of the sample, simultaneously for the **same d, q and cells** and for each sign separately,
\[
         \#\{(u,v)\in I\times R:dquv+h\text{ prime}\}
           =(1+O(n^{-1/8}))\,\frac{S G(d)}L |I||R| .                 \tag{2}
\]
Indeed the reciprocal weights vary by \(1+O(1/n)\). By Markov this also holds for a proportion \(1-o(1)\) of d by reciprocal measure, each with conditional success probability \(1-o(1)\). For fixed positive proportion subintervals in the q range the same inference holds. The two pairs may differ and can be chosen with disjoint coordinates because both cell sizes grow faster than any fixed power of L. No assertion for a prescribed d, for d=1, or on a bounded-ratio d interval is made.

## 2. Lift and positive enlargement

The cost of a second moment must be controlled before discarding any exceptional sets. Uniformly in every d and fixed cells, \(\mathbb E_q |F_h-1|^2\ll_\rho1\). To see this, use Jensen to fix v first, then expand the square of the u average. The diagonal costs \(O(L^2/|I|)=o(1)\). Off the diagonal the three forms are \(q,dvuq+h,dvu'q+h\). At odd primes dividing dv there is just one root; off \(2d v u u'(u-u')\) there are three. At the remaining odd primes there is at least one. The dimension-three upper sieve of [R41 §3](../../round41/lead/two-deletions.md), using the scale \(Q\asymp X/(d y_I y_R)\ge X^{(1-\rho)/2}\), thus gives
\[
      \ll_\rho \frac{Q}{L^3}\,G(dv)^2
                         D(uu'(u-u'))^3,\qquad
      D(z)=\exp\left(\sum_{p\mid z}1/p\right).
\]
Indeed the ratio at a prime dividing dv to the product normalization is \((1-1/p)^{-2}\le((p-1)/(p-2))^2\). A prime covering all classes leaves no hits. All slopes are polynomially bounded in Q. The factor \(D(u-u')^3\) has bounded mean by the same divisor expansion and prime BV as in R41 §3; replacing M there by n costs only logarithmic powers. As \(G(dv)\ll G(d)\), division by the q count proves the assertion. This proof also bounds the second moment of an average in **any one** cell alone when all other small factors are fixed, provided the q interval has comparable endpoints and length \(\asymp Q\), scale at least \(X^{(1-\rho)/2}\), and the normalization contains the G factor of the fixed product, up to bounded multiples.

Discard d with a repeated band prime or with at least \(8n\) distinct band primes. As in [ordinary deletion §2](../../round41/repository/ordinary-deletion.md) the cost after normalization is \(\ll e^{-L^\alpha}+e^{-c_0 n}\) for an absolute \(c_0>0\). Write the remaining d as e times all its band primes. Take \(\mathcal E\) to be all odd e with no band prime between the bounds \(\max(1,D_1\exp(-8nL^\beta))\le e\le D_2\).

Use nonnegative count vectors \(\mathbf m\) with \(|\mathbf m|\le 8n+1\). Each labelled slot k of band i has first a random cell with the law above, then independently a random prime \(p_k\) of that cell with probability \(1/(p_k b_{I_k})\). Thus its full law is reciprocal on the band. Put
\[
   w(\mathbf m)=\prod_i b_i^{m_i}/m_i!,\quad
   a=e\prod_k p_k,\quad Q_0=X/(e\prod_k y_{I_k}).
\]
Only cells enter \(Q_0\). Repeated draws are allowed. By the proof of ordinary deletion (4),
\[
 \sum_{e\in\mathcal E}\frac1e\,\exp(\textstyle\sum b_i)\ll J.          \tag{3}
\]
In detail, more than half the exponential mass has at most \(8n\) slots by the Poisson mean. On the lifted integers the factorial weights never exceed reciprocal weight, by uniqueness of the window-free factor and permutation counts. The widened interval has logarithmic length \(\le J+16nL^\beta\), proving (3).

For each fixed e, counts and cells, give q the **unnormalized** measure \(L/q\) on primes in \((Q_0,1.5Q_0]\); the mass is bounded above and below by positive constants depending only on \(\rho\), by PNT. The original q probability is dominated by a constant times this measure: the original d contributes fewer than \(8n\) parent slots whose product exceeds its product of cell endpoints by a factor at most \(\exp(.08)<1.15\). This widening is applied only to nonnegative squares. For the enlarged sample \(X<aq\le1.5e^{.09}X<2X\) where \(e^{.09}\) denotes the ordinary exponential.

Let \(P_k\) average the prime in slot k within its fixed cell and put
\[
                g=\frac{L}{S G(e)}1_{\mathbb P}(a q+h)-1 .
\]
Replacing \(G(d)\) with \(G(e)\) on the original sample costs \(O(n e^{-L^\alpha})\) in norm by the preceding uniform bound and \(G(d)/G(e)=1+O(n e^{-L^\alpha})\). Below the norms are in the within-cell primes and the enlarged q measure; expectation subscript c means averaging the slot cells. It suffices to bound
\[
 \sum_{e\in\mathcal E}\frac1e\sum_{\mathbf m}w(\mathbf m)
       \mathbb E_c\sum_{k,l\ {\rm in\ distinct\ bands},\,k<l}
                        \|P_kP_l g\|_2^2
                      \ll J n^{3/2}.                                  \tag{4}
\]
Indeed, for a squarefree parent window its representations give exactly reciprocal weight after factorials. Adding slots to distinct bands i,j changes the relative weight by \(m_i m_j/(b_i b_j)\) from terminal to parent. Summing over the \(m_i m_j\) possible pairs of positions and using \(1/(b_i b_j)=O(1)\) gives (4) as an upper bound up to a constant, before division by \(V\binom n2\). The dyad restriction on the original d has now disappeared.

## 3. Cancellation averaged over K distinct cell labels

For each choice of T consisting of K slots in different bands, put \(P_T=\prod_{k\in T} P_k\). We claim
\[
 \sum_{e\in\mathcal E}\frac1e\sum_{\mathbf m}w(\mathbf m)
       \mathbb E_c\sum_T\|P_T g\|_2^2\ll J L^{-1/4}.                    \tag{5}
\]
Take nonintegral \(w\asymp L^{|B|+4}\). Just as in [R41 §2](../../round41/lead/two-deletions.md), uniformly with all but one selected prime held fixed, averaging \(\Lambda_w(aq+h)\) gives \(S G(e)(1+O(L^{-2}))\). Indeed all primes of the bands exceed w; for odd primes dividing e there is no forbidden class. Above w, the tail in \(G(e)\) is \(1+O(L/w)\). Use two Bonferroni orders around \(100\ell\), BV at the two endpoints of the cell with partial summation for \(1/p\), and note \(w^{100\ell+O(1)}<\exp(L^\alpha/3)\) and \(\log y_I\ge L^\alpha\). The BV saving is any desired power of L after increasing its fixed exponent. This argument does not require a uniform-in-e prime theorem at a large fixed modulus.

For the discrepancy \(\Lambda-\Lambda_w\), take first the integrated **absolute first** moment of the conditional average divided by \(S G(e)\). Fix \(\mathbf m,T\) and only the K selected cell indices, not the remaining cells or primes. After summing the other cells, each nonselected prime determines its own cell. In the signed expression for the absolute moment the weight of a tuple apart from its bounded sign is exactly
\[
       \frac{L}{S G(e) a q \prod_i m_i!}.
\]
The sign may depend jointly on e, q, all nonselected primes and the selected cells, but not on the selected primes inside those cells. Use Hughes with shift \(-h\) and the K selected bands, with prime weights \(y_{I_k}/p_k\) on the selected cells and zero elsewhere. The outer variable is \(t=e q\prod_{k\notin T}p_k\). Apart from \(L/(S X)\) and the factorials, its coefficient is bounded by
\[
                 X/(t G(e)\prod_{k\in T} y_{I_k})\le1,
\]
because \(q>Q_0\). The enlarged q interval is imposed at this outer step. There are \(O_\rho(1)\) choices for q given t, since \(q\ge X^{(1-\rho)/2}\); for each choice all window primes of \(t/q\) are recovered as the remaining multiset, and e is unique. Even if some draws repeat, there are at most \(\prod_i m_i!\) orders. Thus the total outer coefficient is bounded. Moving endpoints by h and excluding proper prime powers costs \(X^{1/2+o(1)}\) before normalization: for each integer the selected band prime divisors have at most \(\tau(m)\) possible products and the same bounded outer counting applies.

The cost for fixed counts, T and chosen cells is now \(\ll_\rho (XL^{-50}+X^{1/2+o(1)})L/X\). There are at most \(\binom{9n+1}n<L\) count vectors, \(O_K(n^K)\) choices T, and \(O_K((nL^\beta)^K)\) choices of their cells. This small last cost is why \(\beta K<.01\) was imposed. The integrated absolute first moment of the discrepancy therefore costs \(\ll L^{-46}\), and its integrated square \(\ll L^{-45}\) by the pointwise \(O(L)\) bound. The \(O(L^{-2})\) model error and the \(1+O(1/L)\) replacement of the prime logarithm on nonnegative averaged outputs now give (5), since the total measure including choices T is \(O_K(n^K J)\) by (3).

## 4. Pair projection price

Use the orthogonal within-cell decomposition of R41 §4, with q always external. A component missing labels in at least K distinct bands is covered by (5), with multiplicity at most \((8n+1)^2\) in (4). Otherwise it misses at most \(r=(K-1)\max_i m_i\) slots. Its pair multiplicity in (4) is at most \(r/2\) times its single-slot multiplicity. But
\[
             \sum_k\|P_k g\|_2^2\ll_\rho |\mathbf m|
\]
uniformly by the one-cell estimate of §2, as \(G(a)/G(e)=1+O(n\exp(-L^\alpha))\). Thus (4) is
\[
 \ll n^2 J L^{-1/4}
     +O_{\rho,K}\left(n\sum_{e\in\mathcal E}\frac1e
                      \sum_{\mathbf m}w(\mathbf m)\max_i m_i\right)
 \ll J n^{3/2}.
\]
The last step uses (3) and \(\mathbb E\max_i m_i\le(\sum_i\mathbb E m_i^2)^{1/2}\ll\sqrt n\) for independent Poisson variables of means \(b_i<1\) after normalizing the exponential series. This proves (1). It is not a theorem for a single dyad of parent multipliers or for deleting only one slot at fixed q.
