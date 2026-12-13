# R68 · How many whole rows can an adversary wipe out?

**Scope.** Internal paper deduction. The prime-to-sieve replacement in §2 depends on the **modified** register arguments, in particular [cycle-filter](../repository/cycle-filter.md), [rainbow](../../round66/correlation/rainbow.md) and [small-balanced §2](../../round66/lead/small-balanced.md). It is not attributed to the printed results of [Hughes v1](https://arxiv.org/html/2612.15815v1). The independent finite-prime model estimate and the extremizing examples in §§3–5 do not require that modification. No priority or formal verification claim.

## 1. Statement

Set \(L=\log Y,\ \ell=\log L,\ \lambda=\log\ell,\ U=\exp(L^{1/4000})\).
Fix \(c>0,\ z=c\ell,\ W=\prod_{p\le z}p\), so \(W=L^{c+o(1)}\). Choose one of the following k, with b positive and fixed:
\[
 \begin{array}{c|ccc}
 k&6&8&10\\ \hline
 E_k&2.40&3.40&4.38
 \end{array}
 \qquad b+c<E_k-2.002 .                                             \tag{1}
\]
Let \(\mathcal D\) be the distinct products of k different primes in \((U,1.1^{1/k}U]\). Use uniform probability on this finite set. A row is indexed by d in this set. For a set S of integers in \((Y,2Y]\), define
\[
 F_h(d,S)=\frac{L\varphi(W)}{W|S|}\#\{q\in S:Wdq+h\text{ prime}\},
       \qquad h\in\{-1,1\}.
\]
Consider either of the two classes of tests, with the displayed A **strictly positive**:

* arbitrary S with \(|S|\ge Y L^{-b}\): put \(A=b\);
* sets S of primes with \(|S|\ge Y L^{-b}\): require \(b>1\), put \(A=b-1\).

For each nonempty subset H of the two shifts,
\[
 \boxed{\displaystyle
  \sup_S \Pr_d\{\min_{h\in H} F_h(d,S)=0\}
       \sim \frac{|H|}{\lambda}\log(1+A/c).}                        \tag{2}
\]
Exactly the same asymptotic holds with zero replaced by any upper threshold \(o(1)\) that is nonnegative, including a prescribed fixed number of hits. For any **fixed** tolerance \(\eta>0\) the supremum probability of at least one \(|F_h-1|>\eta\) is \(O_{\eta,b,c}(1/\lambda)\). In particular for every allowed S most d have the expected counts, and for most d both signs are attained. This is **not** one set of good d simultaneously for every S, and the two signs can use different q. The threshold in (2) is not an exact asymptotic for a fixed positive tolerance.

For instance one may take \(k=10,\ c=.01,\ b=2\) and **any** subset of the primes of size at least \(Y/L^2\). The worst fraction missing at least one sign is asymptotic to \(2\log(101)/\log\log\log Y\). Both signs individually give actual primes at distance one from a multiple of Wd, not necessarily from the same multiple.

## 2. A single signed test on arbitrary row support

Put \(w=L^{B_0}\) with a sufficiently large fixed exponent. Write
\[
 R_h(d,q)=\prod_{z<p\le w}
            \frac{1-1_{Wdq+h\equiv0\ (p)}}{1-1/p},
 \qquad M_h(d)=|S|^{-1}\sum_{q\in S}R_h(d,q).
\]
For some fixed \(\nu>0\) depending on the strict margin in (1), uniformly in S,
\[
                    \mathbb E_d|F_h(d,S)-M_h(d)|\ll L^{-\nu}.        \tag{3}
\]
To see exactly which estimate is being used, split the q range at ratio 1.1, and in a piece starting at Q take \(x=.95WQU^k\). All nonzero pairs belong to \(x<Wdq+h\le2x\). Use the proof of [few-tags (1)](../../round50/repository/few-tags.md) with the new equal-height estimates of [cycle-filter §4](../repository/cycle-filter.md), retaining the initial Cauchy support as in [packing (3)](../../round67/lead/packing.md). Explicitly, for the sign of the inner sum as a weight on the **whole product** d and coefficient \(1_{q\in S}\) at the distinct integers Wq, the bound in this piece is
\[
 \sum_{d\in\mathcal D}\left|
 \sum_{q\in S\cap\mathrm{piece}}(\Lambda-\Lambda_w)(Wdq+h)\right|
 \ll WY\,\#\mathcal D\ L^{1+.001-E_k/2}
                   \left(\frac{|S|}{WY}\right)^{1/2}.
\]
Here \(\Lambda_w(n)=1_{P^-(n)>w}\prod_{p\le w}(1-1/p)^{-1}\). The support factor only uses that the h-variable in few-tags (here Wq) takes at most \(|S|\) values, not any pseudorandomness of S. One may dyadically round this density at constant cost; its exponent is below 3. All K small slots are handled by the independent coloring and fixed zero-weight reserves of small-balanced; \(\#\mathcal D\asymp_k U^k/(\log U)^k\). The separate Type I errors have, say, precision 30. Using a common w is legitimate by choosing \(B_0\) strictly above the required fixed lower exponent. The output shifts here use \(\nu=-h=\pm1\) instead of \(\pm2\) in the upstream notation: the conjugation in Hughes §8 (8.2) is then unimodular, the primitive-position condition \((z_1,\nu)=1\) is automatic and every slot is prime to \(\nu\). There is no parity condition on the arbitrary external coefficient.

Dividing by \(|S|\#\mathcal D\) costs at most \(L^{(b+c)/2+o(1)}\) in the last factor after cancellation. For each d, higher powers of primes cost \(Y^{1/2+o(1)}\); and \(\log(Wdq+h)=L+O(L^{1/4000}+\ell)\), so replacement of the log on true hits by L is harmless in the mean (the model is \(O(\ell)\) pointwise). Multiplying the sieve by \(\varphi(W)/W\) removes precisely its automatic factors at \(p\le z\). This proves (3).

## 3. Exposure up to a large constant times log log Y

Hold \(B>\max(2,c)\) fixed for the limit in Y. Let \(R_h^{(B)},M_h^{(B)}\) use \(z<p\le B\ell\) only. Uniformly in S,
\[
 \limsup_{Y\to\infty}\lambda\,\mathbb E_d|M_h-M_h^{(B)}|^2
                        \ll_b 1/B,                                  \tag{4}
\]
with the implied constant independent of B.

For any fixed q and q', a mixed moment of two kernels, each either full or truncated, is given to \(O(L^{-10})\) by replacing d by independent uniform units at each prime. Indeed freeze all but one of the k ordered primes (allow repetitions at negligible cost), and apply upper and lower Bonferroni with consecutive orders about \(100\ell\) to the forbidden residues on the last prime. There are at most two forbidden unit classes per prime. The independent-model remainder is bounded by the corresponding symmetric sum, at most \((O(\log\ell))^j/j!\) at order j. The moduli are squarefree and at most \(\exp(O(\ell^2))\), well inside the maximal prime Bombieri–Vinogradov range at U. The weights \(2^j\) and the normalizations \(O(\ell^2)\) are absorbed by choosing a sufficiently high fixed precision in powers of \(\log U=L^{1/4000}\). The estimates are uniform before averaging over the frozen primes and q, q'. No simultaneous equidistribution of d modulo the whole product up to w is being asserted.

Under the independent-unit model let \(C_{\rm low}(q,q')\) be the truncated product moment. This is nonnegative and at most \(1+o_B(1)\) by Mertens, since \(\sum_{c\ell<p\le B\ell}1/p=o_B(1)\). The moment of the two *differences* equals
\[
 C_{\rm low}(q,q')\{C_{\rm tail}(q,q')-m_{\rm tail}(q)-m_{\rm tail}(q')+1\}.
\]
Here C is a product moment and m a first moment over the remaining primes \(B\ell<p\le w\). At a prime not dividing q the single factor expectation is \(1-1/(p-1)^2\), and at \(p\mid q\) it is larger. Hence \(m_{\rm tail}\ge1-O(1/(B\ell))\). Outside \(p\mid qq'(q-q')\) the two distinct unit holes give a product factor \(1+O(1/p^2)\); at other primes use \((1-1/p)^{-2}\). For \(q\ne q'\), putting \(D(v)=\sum_{p>B\ell,\ p\mid v}1/p\) for nonzero integers v, this gives
\[
 C_{\rm tail}(q,q')\le
 \exp\{O(1/(B\ell))+3D(q)+3D(q')+3D(q-q')\}.
\]
The diagonal costs \(O(\ell^2/|S|)\) in total.

For completeness, for any nonzero integer random variable v of absolute value at most \(2Y\), whose atoms have mass \(\le 2L^b/Y\), and each fixed \(a>0\),
\[
 \limsup_{Y\to\infty}\lambda\left(\mathbb E e^{aD(v)}-1\right)\le 2ab/B.       \tag{5}
\]
Take \(T=B\ell\), \(t=T\log T/(2a)\). Expanding over squarefree divisors and bounding the number of multiples of u by \(4Y/u\) shows
\[
 \mathbb E e^{at D(v)}
 \le 8L^b\prod_{p>T}(1+(e^{at/p}-1)/p)
 \le 8L^b\exp(O(\sqrt T\log T)).
\]
Indeed the logarithm of the product is at most \(at\sqrt T\sum_{n>T}n^{-2}\). Take the \(1/t\) power by Hölder. The three variables q, q', and \(q-q'\) for independent draws from S, conditioned to differ, satisfy the atom bound. Hölder with three factors and (5) prove (4).

## 4. Cost of fixing residues

Write \(a_p(u)=\Pr_{q\in S}(q\equiv u\bmod p)\). Under the truncated model the fraction of q killed at p is
\[
                  R_p=a_p(-h/(Wd)\bmod p),
\]
with the argument uniform on the nonzero residues. These variables are independent, \(0\le R_p\le1,\ \mathbb E R_p\le1/(p-1)\). For events involving the entire low range the independent model has error \(o_B(1/\lambda)\), because its product modulus is \(L^{B+o(1)}\) or smaller. Freeze k minus one primes again and use Siegel–Walfisz at U for all its classes, with arbitrarily high fixed precision.

Fix \(0<\gamma<1/4\). Call a nonzero class heavy if \(a_p(u)\ge1-\gamma\), and let \(\mathcal H\) be the primes in \((z,B\ell]\) with such a class. Each of them has just one. Then
\[
                  (1-\gamma)\sum_{p\in\mathcal H}\log p
                                  \le (A+o(1))\ell.                 \tag{6}
\]
For a uniform q in S the entropy of its residue vector on these primes is at most the sum of the coordinate entropies, each at most \(\log2+\gamma\log p\). The number of coordinates is \(o_B(\ell)\). If their product is m, each vector has at most \(2Y/m\) representatives among integers. For S of primes it has at most \(O(Y/(\varphi(m)L))\) representatives by Brun–Titchmarsh (nonunit vectors have none), and \(m/\varphi(m)=1+o_B(1)\). Thus in either case its probability is \(\ll L^A/m\), giving entropy at least \(\log m-A\ell-O(1)\). This proves (6). Consequently
\[
 \limsup\lambda\sum_{p\in\mathcal H}\frac1{p-1}
             \le\log\left(1+\frac{A}{c(1-\gamma)}\right).            \tag{7}
\]
For a fixed budget start with the smallest primes above z, since both cost and reciprocal reward favor those primes. By PNT the cutoff is at most \((c+A/(1-\gamma)+o(1))\ell\); partial summation gives (7).

The chance that \(\sum_p R_p\ge1-\gamma/2\) without any single \(R_p\ge1-\gamma\) is \(O_{B,c,\gamma}(\lambda^{-2})\). Indeed on this event \(\sum_{p\ne p'}R_pR_{p'}\ge(1-\gamma/2)\gamma/2\); its expectation is \(O_{B,c}(1/\lambda^2)\). The fraction left alive is at least \(1-\sum R_p\) and the sieve normalization is at least 1. Hence the chance \(M_h^{(B)}\le\gamma/2\) is bounded by the price in (7) divided by \(\lambda\), up to \(o_B(1/\lambda)\).

For \(F_h\le o(1)\), (3) costs \(o(1/\lambda)\) at fixed tolerance \(\gamma/8\), and (4) costs \(O_b(1/(B\gamma^2\lambda))\) in limsup for the remaining separation. First let B grow, then send \(\gamma\) to zero. Union over H proves the upper bound of (2). For a fixed positive tolerance from 1, take B fixed: the truncated kernel is at most \(1+o_B(1)\), and the expectation of \(\sum R_p\) is \(O_{B,c}(1/\lambda)\). Equations (3), (4) and Markov give the remaining upper claim.

## 5. A matching obstruction

Fix \(0<\xi<A\) and let m be the product of all primes \(c\ell<p\le(c+A-\xi)\ell\). Take S to consist of **all** integers, respectively primes, congruent to 1 modulo m in the row interval. Since \(m=L^{A-\xi+o(1)}\), ordinary counting, respectively Siegel–Walfisz, gives the required size. Each p in that product and each \(h\in H\) kills the whole corresponding row whenever \(d\equiv-h/W\bmod p\). All outputs exceed these p. For a given p the two classes are distinct. Uniform units modulo m, justified as in §4, therefore give a lower bound
\[
 1-\prod_{p\mid m}(1-|H|/(p-1))+o(1/\lambda)
      = \frac{|H|\log(1+(A-\xi)/c)+o(1)}{\lambda}.
\]
Let \(\xi\downarrow0\). This is a genuine obstruction to using a faster uniform exception rate over adversarial q-sets. It does not obstruct an individual set chosen for arithmetic reasons.
