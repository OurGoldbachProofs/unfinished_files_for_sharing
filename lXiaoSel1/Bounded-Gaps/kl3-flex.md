# Flexible three-factor deletion by simultaneous modulus and frequency splitting

A refinement of [kl3.md](kl3.md), using the same complete-sum bound and no further analytic input. This is an estimate for *three smooth variables*, not for arbitrary Type II coefficients, and not a proof of the required prime estimate.

## 1. Statement and exponents

Keep the squarefree moduli $Q=X^s$, $.535\le s\le.540$, and $m\le X^{.0004}$ of kl3.md. Allow unbalanced $N_i=X^{t_i}$ satisfying $.10\le t_i\le.50$ and
$.999\le t_1+t_2+t_3\le1.001$.
All estimates below cost at most $X^{.9994+o(1)}$ after summing $Q,m$ and allowing any primitive residue at each modulus. In particular:

1. If some $t_i\in[.353,.372]$, the **entire** three-factor discrepancy is covered, for every such $Q$.
2. In general there is an explicit removable class of dual frequency triples. It contains **every** nonzero triple with
\[
 \exists f\mid Q,\quad \alpha=\log_X f\in[0,.040],\qquad
 \exists u\mid |h_1h_2h_3|,\quad
       .164+\alpha\le\log_X u\le.186+\alpha/2.                        \tag{P}
\]
The removable class may be slightly larger than (P): it is defined by the deterministic selection in §2. We do **not** assert the same saving for an arbitrary subset of the removable class. In particular (P) takes $f=1$, without requiring any small divisor of $Q$.

As in kl3.md, $H_i=Q/N_i$, $H=H_1 H_2 H_3$ and $d r=Q$ in the conductor expansion. The $r>X^{.041}$ part costs at most $X^{.9984+o(1)}$ even on arbitrary subsets by absolute values. Truncate to $0<|h_i|\le H_i X^\varepsilon$ for arbitrarily small fixed $\varepsilon$; tails cost arbitrary power savings. For a chosen $f$ take $d_1=(d,f), d_2=d/d_1$. Suppose that we have separated into $u_1u_2u_3=u,\ v_1v_2v_3=v$, where $|h_i|=u_i v_i$, with a dyadic range $u\asymp U=X^\beta$ and $v\le V=H X^{3\varepsilon}/U$ (up to an absolute factor), and that
\[
 .163+\alpha\le\beta\le.187+\alpha/2                                      \tag{R}
\]
up to $o(1)$. The norm check in §3 permits the application of (3) of kl3.md. Here $V\le X^{.458-\alpha+3\varepsilon+o(1)}<d_2$ since $d_2\ge X^{.494-\alpha}$. The cost per $Q,m,r$ is bounded by
\[
 X^{o(1)} Q r^{-1/2}\left(\sqrt{f/U}+\frac{(Q/f)^{1/4}}{\sqrt{H/U}}\right).
\]
Counting $Q$ on each dyadic band and including $m$, the two exponent bounds are
\[
 2s+.0004+(\alpha-\beta)/2\le.9989,\qquad
 .75s+.0004+(t_1+t_2+t_3+\beta)/2-\alpha/4\le.9994.                 \tag{E}
\]
For claim 1 there is no shape selection: choose $f=1$, $u=|h_i|$, $v=|h_j h_k|$ with the entire ranges $U=H_i X^\varepsilon,\ V=H_j H_k X^{2\varepsilon}$. Since $.163\le s-t_i\le.187$, (E) applies. A lower restriction on $|h_i|$ is not required.

## 2. Exact selection with no hidden arbitrary coefficient

For claim 2, let $\delta=.001$ and partition the log exponents of primes exceeding $\delta$ into fixed half-open bins of width $10^{-6}$. Assign exact endpoints consistently. Exponents above 1 cannot arise for large $X$. For each of the three absolute frequencies record the counts with multiplicity in all the bins, and also record the **aggregate** logarithmic mass of prime factors of exponent $\le\delta$ in the three frequencies, rounded **down** to a multiple $c$ of $.0001$. A shape is this finite table. Since $H\le X^{.621}$ and $\varepsilon$ can be taken sufficiently small, at most 622 prime occurrences lie above $\delta$ across the triple. The number of shapes is bounded independently of $X$; this is an existence estimate, not a recommendation to enumerate them in a numerical sieve.

For this $Q$ and shape inspect its candidate divisors $f$ as in (P), and all choices of how many factors of each bin and each frequency to put into $u$. Let $a$ be the resulting sum of **lower** bin endpoints for the selected occurrences. Qualify if
\[
 a\le .186+\alpha/2,\qquad a+c\ge.163+\alpha.
\]
The removable class consists of the shapes with at least one qualification. Freeze the first qualifying choice under a fixed order, independently of the actual integers within the bins. Every witness (P) qualifies: using its selected occurrences loses at most $.000622$ in bin roundings and less than $.0001$ in the available small mass. Conversely our test may select slightly more than its guaranteed inner range. This is intentional.

In each bin and each frequency put the prescribed number of **smallest** prime occurrences into $u_i$. If $a\ge.163+\alpha$, put no further occurrences into $u$. Otherwise, in increasing order of (small prime, source frequency index), take the shortest prefix bringing the selected **small** mass to at least $.163+\alpha-a$. There is enough by qualification. Its overshoot is at most $.001$. Ties within a frequency for the same prime are indistinguishable. This uniquely specifies the integer factors. We obtain (R): if no prefix is needed the upper bound is $.186+\alpha/2+.000622$, and if one is needed it is $.164+\alpha+.000622\le.187+\alpha/2$ for $\alpha\le.040$.

## 3. Separation and norm check

This section is necessary because a pointwise factorization of the support by itself does not imply a bilinear bound.

* Fix a qualifying shape and its prescribed counts. The counts in $u_i$ and $v_i$ are now separate unary constraints. Selecting the smallest occurrences in each bin requires only that the largest selected prime in that bin and source be at most the least remaining one. For the small prefix use the same test with the lexicographic key (prime, source index) across all three; code the key by $4p+i$. Use default sentinel values for empty sets. The threshold crossing and the condition that removal of the last selected occurrence drops the small mass below threshold depend only on the $u$ side.
* Each two-side integer order test can be separated with coefficient variation $O(\log X)$ by the finite Fourier series of the order indicator on differences modulo an integer larger than twice the key range. This follows from the geometric-series bound on its Fourier coefficients. The aggregate small mass condition and the cutoffs $u_i v_i\le H_i X^\varepsilon$ are comparisons of a product of two positive integers to a real endpoint. Replace each endpoint by its exact half-integer cut and use the logarithmic sign expansion of [coherent-bridge.md](coherent-bridge.md) §2, at arbitrary precision. Alternatively these comparisons are ordinary order tests after replacing the right side by the corresponding integer quotient. Their domain is polynomial-sized. The number of order tests is fixed; all variations together are $X^{o(1)}$.
* The three smooth factors $\widehat W_i(\pm u_i v_i/H_i)$ are separated by Fourier inversion in the log ratio as in kl3.md §5. For each fixed choice of signs the normalized complete sum depends only on $uv$, with a possible sign in its local unit.
* For each $p\mid r$ and each $i$ split into the three **disjoint** cases $p\mid u_i$ (no condition on $v_i$), $p\nmid u_i,\ p\mid v_i$, or $p\nmid u_i v_i$. These are all products of unary conditions. In the first two attach $p-1$ only to the side carrying the required divisor. In the last attach $-1$. This exactly realizes $c_r(u_i v_i)$ even at repeated factors. There are $3^{3\omega(r)}=X^{o(1)}$ choices. Denote the resulting required divisors on the two sides by $D_{i,1},D_{i,2}$, so $\prod_i D_{i,1}D_{i,2}\le r^3$.
* Group the separated triple on each side by its product, with the products in $u\asymp U$, $v\le V$. Their multiplicities are at most $\tau_3$; an integer on side 1 is divisible by $\prod_i D_{i,1}$ even if a prime is required for two different $u_i$. Each individual coefficient is bounded by $X^{o(1)}$ times this product of divisors. Counting multiples gives $\|a\|_2^2\ll X^{o(1)} U\prod_i D_{i,1}$ and likewise $\|b\|_2^2\ll X^{o(1)} V\prod_i D_{i,2}$. Thus $\|a\|_2\|b\|_2\ll X^{o(1)}\sqrt{UV}\,r^{3/2}$, as required for (E).

This proves the removal of the specified shapes without any unjustified factorability assumption. The same argument works using the exact finite order kernels throughout, so that the only analytic tails in this selection are from Schwartz decay.

## 4. Concrete residual constraint

For a nonremoved triple, even the product of **all** its prime factors $\le X^{.022}$ counted with multiplicity has size $<X^{.164}$. Otherwise the first prefix crossing $.164$ has exponent at most $.186$ and supplies (P) with $f=1$. Also there can be no prime or product of prime factors in that interval, nor in the shifted intervals of (P). This restriction is simultaneous across all three dual variables. A triple of primes of exponents near $.205$ with no usable modulus divisor is an example where this method does not suffice. The gain applies to precisely the separable class constructed above; it cannot automatically be combined with a different truncation by subtracting estimates on arbitrary overlaps.
