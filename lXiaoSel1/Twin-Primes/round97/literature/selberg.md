# R97-L5 · Keep the single residue switch but compress its two large masses

Use exactly the integer sample, both signs **separately**, weights \(F,D_2,u_i,b_i\), \(L=\log X\), \(H=\mathfrak S_2 X/L^2\), \(R(n)=1-2\,1_{3\mid n}\), bracket and \(B_X\) of [L4](three.md). The test below still reads only \(\Omega(n)\ge3\). There is no hard presieve. In L4 the two opposite incidence masses are each of order L, even after removing semiprimes. Here one can make that scale **arbitrarily slowly divergent** using nonnegative Selberg squares, retaining a specific genuinely forced negative region. No strict whole-residual upper bound is proved.

## 1. Local weights and exact normalization

Let \(\delta=\delta_X\to0\), with \(1000\log L/L\le\delta\), and set \(D=X^{1/2-\delta}\). In particular one may take \(D=\sqrt X e^{-L^{1/4}}\) asymptotically. For each prime \(3<p\le D\) set
\[
 Z_p=\min\!\left(X^{.02},\ \frac{X^{1/4}}{L^{100}\sqrt p}\right),\quad
 {\cal D}_p=\{d\le Z_p:\mu^2(d)=1,\ (d,6p)=1\}.
\]
These are deterministic data; in particular \(Z_p\ge L^{400}\) for large X. On this divisibility-closed set put
\[
 g(d)=\frac1{\phi(d)},\quad k(d)=\prod_{\ell\mid d,\ \ell\ {\rm prime}}\frac1{\ell-2},
 \quad S_p=\sum_{d\in{\cal D}_p} k(d),
\]
\[
 a_{p,d}=\mu(d)\frac{k(d)}{g(d)S_p}
    \sum_{\substack{m\in{\cal D}_p\\dm\le Z_p,\ (m,d)=1}} k(m),
 \qquad W_p(m)=\left(\sum_{d\in{\cal D}_p,\ d\mid m} a_{p,d}\right)^2 .
\]
Here \(a_{p,1}=1,\ |a_{p,d}|\le1\): for each m in the inner sum, all \(em\) with \(e\mid d\) are allowed, distinct across the pairs, and \(\sum_{e\mid d}k(e)=k(d)/g(d)\). In particular \(W_p\ge0\), identically 1 if \(P^-(m)>Z_p\). No pointwise upper bound of 1 on the square is needed.

For each r in the set, Möbius inversion gives
\(\sum_{d:\,r\mid d}a_{p,d}g(d)=\mu(r)k(r)/S_p\). Indeed the displayed formula for a is the inverse sum over multiples of d. Since
\(g([d,e])=g(d)g(e)\sum_{r\mid(d,e)}1/k(r)\),
\[
     \sum_{d,e\in{\cal D}_p}a_{p,d}a_{p,e}g([d,e])=\frac1{S_p}.       \tag{1}
\]
Square brackets around two divisors denote lcm, not expectation.

Uniformly over these p,
\[
 S_p=\frac1{2\mathfrak S_2}\frac{p-2}{p-1}\log Z_p+O(1).              \tag{2}
\]
For a direct proof convolve \(1/n\) with the multiplicative sequence whose local polynomial at \(\ell\nmid6p\) is
\((1-t/\ell)(1+t/(\ell-2))\), and at \(\ell\mid6p\) is \(1-t/\ell\). The convolution is the squarefree summand in \(S_p\) up to its cutoff. The absolute coefficient sum with \(1+\log n\) is uniformly bounded: both nonconstant terms are \(O(\ell^{-2})\) away from \(2,3,p\), with the exceptional varying cost \(O((1+\log p)/p)\). Apply the ordinary harmonic sum, bounding the leading tail times \(\log Z_p\) by the first log moment. The product at 1 without the omitted p is
\((1-1/2)(1-1/3)\prod_{\ell>3}(1+1/(\ell(\ell-2)))=1/(2\mathfrak S_2)\)
where the product is over primes. Omitting p inserts \((p-2)/(p-1)\).

## 2. Actual cancellation and cost, with arbitrary prescribed radii as above

Use
\[
  J_i^*(n)=\sum_{\substack{3<p\le D,\ p\mid n\\p\ {\rm prime}}}
   b_i(v_p)D_2(\log_n p)\,W_p(n/p),\qquad M_i^*(n)=R(n)J_i^*(n),\quad
  T_i^*=[1_{\Omega(n)\ge3}\{u_iF-M_i^*\}].
\]
For both signs of h, after expanding the square, on \(p[d,e]\mid n\) the two reduced classes of \(n+h\bmod 3p[d,e]\) have the same price; their \(R(n)\) factors are opposite, by L4 §2. This uses \(3\nmid p[d,e]\) and \(p\nmid [d,e]\); **d and e may share primes**. Thus \([M_i^*]=o(1)\), even summing the absolute signed discrepancy over p. On just one class, the common multiplier in the prime main term after (1) is \(1/(2(p-1)S_p)\).

Here are the error details. Use [Vaughan BV p.3](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=3) at \(3X\), \(Q=3\sqrt X L^{-200}\), which covers \(3p[d,e]\) by construction. Let \(E(q)\) be the maximum over reduced residues and upper endpoints through \(3X\) of the absolute Chebyshev prime-weight error about \(t/\phi(q)\). Then
\(\sum_{q\le Q}E(q)\ll XL^{-160}\) including prime-power removal. Trivially \(E(q)\ll XL\tau(q)/q\). A collapsed q has at most \(\omega(q)3^{\omega(q)}\le\tau(q)^3\) choices of \(p,d,e\): after choosing p each remaining prime is in d, e, or both (the 3 is reserved). Even if the choices have different weights, partial summation costs \(O(1/L)\) per occurrence as in L4. By Cauchy
\[
 \sum_{q\le Q}\tau(q)^3 E(q)
 \ll (XL^{-160})^{1/2}(XL^{129})^{1/2}=o(H).
\]
Indeed \(\sum_{q\le Q}\tau(q)^7/q\ll L^{128}\) by the positive Euler product. All estimates precede division by H.

For \(j=0,1\) each sign sector on the full sample therefore has price
\[
 [1_{\{1_{3\mid n}=j\}} J_i^*]
 =\int_0^{1/2-\delta}
   \frac{4 b_i(v)(1-v)}{\min(.02,(1/2-v-200\log L/L)/2)}\,dv+o(1)
 =4\log(1/\delta)+O(1).                                             \tag{3}
\]
To verify the first equality, (1) gives \(\frac{L}{\mathfrak S_2}\sum_p b_i(v_p)D_2(v_p)/(2(p-1)S_p)\) up to relative \(O(1/L)\) *on each sign band*, besides the BV error. Put \(z(v)=\log_X Z_p\) as a function of \(v=v_p\). By (2) this is \(\sum_p b_i(v_p)D_2(v_p)/((p-2)z(v_p))\) with relative error \(O(1/(L z(v_p)))\) per term. Replacing \(p-2\) by p costs \(O(1/L)\) below \(v=.4\) and is exponentially cheap above. For \(z^{-j'}\), \(j'=1,2\), partial summation against \(\sum_{p\le X^v}\log p/p=vL+O(1)\) gives the corresponding integral with absolute error \(O(1/(L\delta^{j'}))\), including fixed bands. The \(j'=2\) integral is \(O(1/\delta)\), so the error from (2) is \(O(1/(L\delta)+1/(L\delta)^2)=o(1)\). At the upper end \(b_i(v)=1\); integration of the singular piece with \(r=.5-v\) gives \(4\log(1/\delta)+O(1)\) since \(200\log L/L\le\delta/5\). The absolute band sum with \(|b_i|\) has the same leading term.

## 3. Which tests survive

The prime and semiprime identities of L4 still apply: when n is a marked semiprime its cofactor is above \(Z_p\), and on p=3 or \(P^-(n)>D\) there is no mark. Those latter two charges are \(O(1/L)\) and \(O(\delta+1/L)\) by the same two-form upper sieve. Therefore
\[
 B_X+T_0^*=4+o(1),\qquad \liminf_X(B_X+T_1^*)\ge .87696365627962.    \tag{4}
\]
Removing primes and semiprimes from (3) costs \(O(1)\) by L4 §4. Since the absolute sum of incidence terms on each sector is bounded above by the corresponding \(|b_i|\) calculation, and below by the absolute value of (3), the absolute sector masses of \(J_i^*\) on \(\Omega\ge3\) are \(4\log(1/\delta)+O(1)\) **on each side**. The F part has bounded absolute mass by [LD12 §§1–2](../../round89/long-divisors/riesz.md). In particular any prescribed arbitrarily slow diverging positive function \(g(X)\) can be used, e.g. \(\delta=\max(1000\log L/L,e^{-g(X)})\) for large X, with total absolute price at most \(8g(X)+O(1)\). This is not a uniform \(O(1)\) assertion as the cut tends to the exact midpoint.

On E of [R97f §§1–3](../lead/block.md), where the true least prime exceeds \(X^{.02}\) and there are at least two factors through \(X^{.03}\), every \(W_p(n/p)=1\), \(R=1\), and the cutoff eventually exceeds \(X^{.47}\). Thus for i=0 exactly the same one-sided E bound is inherited under the inputs of that paper. Excluding E from this new test gives
\[
        \liminf_X(B_X+T_{0,\mathrm{off}\ E}^*)>6.27489154 .
\]
This is the **same deletion once**, not a separate gain on either prior test. The strict reverse bound on that off-E statistic remains open. Compressing variation does not itself secure the required sign.

[selberg97.py](selberg97.py) checks 45 rational Gram identities, including common factors of d,e, and both CRT signs. A toy \(X=2^{16},D=190,Z_p\le13\) run counts 1045/1073 exact semiprime payments and 197/188 incidences with two marks in \((13,47]\) and no lower factor, for \(h=2,-2\), respectively. It checks 1985/1996 nonzero nonunit square weights. It does not measure the limiting constants.
