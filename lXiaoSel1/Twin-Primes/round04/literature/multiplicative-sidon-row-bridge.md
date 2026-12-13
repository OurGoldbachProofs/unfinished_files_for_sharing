# R4 / multiplicative Sidon information: a true-output separator and a quantitative row-moment bridge

**Status: Working analytic note for independent checking.** The separator below is exact for primes and does not inspect the parity of the input. It rejects the [two localized tables](localized-parity-models.md). The transfer to the row moment is two-sided with negligible additive error, but no genuinely smaller upper constant for primes is proved. The factor-graph method is classical; see [Liu and Pach, The number of multiplicative Sidon sets of integers](https://arxiv.org/abs/1808.06182). We prove the less sharp rough-composite version needed here, including the local versus global distinction.

## 1. Actual objective and collision count

Take \(L=\log X,\ M_0=X/L,\ w=\exp(L^{1/3}),\ Y=2X+2\), and use the [R3 least-prime rows](../../round03/lead/true-row-moment.md). Let \(\mathcal U\) consist of integers \(n=m+2\) with \(m\in E_2\cup E_3\) at cutoff \(X^{.175}\), and \(P^-(n)>w\); \(\mathcal P_0\) consists of the primes in \(\mathcal U\). For \(n\in\mathcal U\) write \(q(n)=P^-(n-2)\). Denote by \(M_q\) the full number of **inputs** in that row, before testing \(P^-(m+2)>w\). For a set \(A\subseteq\mathcal U\) put
\[
 F(A)=\sum_q\frac1{M_q}
  \sum_{\substack{n\ne n'\in A\\q(n)=q(n')=q}}\log n\log n',
\]
empty rows omitted, ordered pairs. By uniqueness of the least-prime label, adding one number changes \(F\) by at most \(2\log^2 Y\): at most \(2(M_q-1)\) summands are added in one row. Thus the true von Mangoldt objective of R3 is \(F(\mathcal P_0)+O(\sqrt X\,L^3)\), since proper prime powers are \(O(\sqrt X L)\) in number and each has weight at most \(\log Y\). This argument also handles a proper prime power excluded by the presieve.

Let \(C_4(A)\) be the number of unordered four-element subsets whose elements admit a partition with equal products, \(ab=cd\). All four elements must be different. Call a set collision-free if this count is zero (we need only this weak Sidon property). Primes are collision-free. More strongly, in this narrow interval no such collision can involve a prime \(n\): the equality would make \(n\) divide another output, but \(2n>Y\). No converse is assumed.

## 2. A size bound and supersaturation for rough composites

Any collision-free subset of the **composite** members of \(\mathcal U\) has size at most
\[
 K=O(Y/w+Y^{3/4}).                                                   \tag{1}
\]
Here and below fix a sufficiently large absolute implicit constant in \(K\). To see this, select exactly one nontrivial factorization \(n=uv\), \(u\ge v>1\), for each composite; e.g. take its least prime factor as \(v\). There is no need for a more delicate factorization because here \(v>w\). Hence
\(\sqrt X<u\le Y/w,\ v\le Y/u\).
Split the larger endpoint \(u\) into dyadic ranges \([U,2U)\), beginning at \(\sqrt X\). In each range form a bipartite graph: the left vertex is \(u\), the right vertex \(v\), and the edge is the chosen representation. A square with distinct \(u_1,u_2\) and distinct \(v_1,v_2\) gives
\[
 (u_1v_1)(u_2v_2)=(u_1v_2)(u_2v_1).
\]
Its four integers must all be distinct: a repeated product on two different edges would give two selected representations of the same integer, contrary to the construction. This is why we **do not** insert every possible factorization as a separate edge.

With \(s\le 2U\) left vertices, \(t\le Y/U\) right vertices and \(e\) edges, absence of a square gives \(\sum_u d(u)(d(u)-1)\le t(t-1)\) by counting ordered pairs of distinct right neighbors. Cauchy therefore yields \(e^2\le s(e+t^2)\), or \(e\le s+t\sqrt s\ll U+Y/\sqrt U\). Summation over the dyadic intervals costs at most a geometric constant at each end, giving (1).

Now suppose \(A\) contains \(N>2K\) composites. Select each of the composites independently with probability \(p=2K/N\). After deleting at most one vertex per surviving collision, the remaining set is collision-free, so \(pN-p^4 C_4(A)\le K\). Consequently
\[
 C_4(A)\ge \frac{N^4}{16K^3}.                                     \tag{2}
\]
In particular either localized Boolean construction has realizations with
\(C_4(A\cap(E_2+2))\gg X w^3/L^8\).
Indeed its hit count there is \((2c_2+o(1))H\) by [the construction](localized-parity-models.md), with \(H=S X/L^2\). Among genuine primes in \(E_2+2\) there are \(O(H)\) possible hits by [the ordinary product upper sieve](../../round01/repository/two-shell.md); each is sampled with probability \(O(\log w/L)=o(1)\). Markov gives \(o(H)\) sampled genuine primes with probability tending to one (e.g. threshold \(H L^{-1/3}\)). This event can be intersected with the preceding high-probability tests. Thus \(N\gg H\) on this **fixed-power input shell** and \(K=O(X/w)=o(H)\). The lower bound is for the tables on this event, not for every abstract assignment having just their global mass.

## 3. A quartic penalty on the exact second-moment objective

For any \(\delta>0\),
\[
 0\le\sup_{A\subseteq\mathcal U}\{F(A)-\delta C_4(A)\}-F(\mathcal P_0)
 \ll K\left(L^2+L^{8/3}\delta^{-1/3}\right).                      \tag{3}
\]
The lower bound uses \(A=\mathcal P_0\). Monotonicity and the single-vertex bound give \(F(A)\le F(\mathcal P_0)+2(\log Y)^2 N\) for \(N\) composite outputs. For \(N\le2K\) this suffices. Otherwise (2) reduces the excess to bounding \(O(L^2)N-\delta N^4/(16K^3)\) from above. Rescale \(N=K L^{2/3}\delta^{-1/3}t\) and use the finite maximum of a fixed negative-leading quartic. With \(\delta=w^{-2}\), the error in (3) is \(O(X L^{8/3}/w^{1/3})=o(M_0)\). Thus the R3 target is, up to its \(o(M_0)\) slack, equivalent to controlling a positive quadratic **minus a weak quartic collision penalty** on all subsets of the presieved universe. The formulation contains no prime-output membership test in the optimization. This is an equivalence, not the needed upper bound.

## 4. Why local collision constraints alone give no such upper bound

On \(\mathcal U\), take the full model's probabilities \(p_n=U(n-2)/\log n\) from [R4](localized-parity-models.md); here \(R=1\). Then \(p_{\max}\ll L^{-2/3}\). For each \(S'\subseteq\mathcal U\) with \(|S'|\le r\), define local all-ones moments
\[
 y_{S'}=\begin{cases}
   \prod_{i\in S'}p_i,&C_4(S')=0,\\
   0,&C_4(S')>0 .
 \end{cases}
\]
Take \(r=\lfloor c L^{2/3}\rfloor\), with \(c>0\) sufficiently small that \(r p_{\max}\le\log 2\). For every set of at most \(r\) labels these are the moments of a genuine joint probability supported on collision-free subsets. In fact, for disjoint \(S',T'\) prescribing ones and zeroes, the cylinder probability is
\[
 \sum_{B\subseteq T'}(-1)^{|B|}y_{S'\cup B}.
\]
It is zero if \(S'\) already contains a collision. Otherwise it is bounded below by
\(\prod_{i\in S'}p_i(2-\prod_{j\in T'}(1+p_j))\ge0\).
Inclusion-exclusion gives total mass one since \(y_\varnothing=1\), and marginalization cancels the extra terms, proving consistency across overlapping subsets.

Every first and every distinct-pair moment is **unchanged** from the independent model. The estimated quadratic objective on these local laws is therefore \(F\) with labels replaced by the deterministic means \(U\), not a statistic of a jointly existing global table. Its value exceeds \(4.463 S^2 M_0\) for large \(X\), by the same total-mass and negligible-diagonal calculation as [R3 §3](../../round03/literature/liouville-short-divisor-barrier.md). So even all valid local inequalities supported on at most \(r\) labels, with consistent local distributions, including every individual four-output prohibition, cannot by themselves yield the proposed \(3.25 S^2 M_0+o(M_0)\) bound. This does not cover constraints conditioning a **global** sum on local events, nor global semidefinite positivity. No claim about a full hierarchy with such constraints is made.

## 5. What global constraint closes that relaxation gap?

There is a useful sharp distinction. Write \(x_i\in[0,1]\) for candidate first moments and \(z_{ij}\in[0,\min(x_i,x_j)]\) for symmetric distinct-pair moments. Use the same factor graph on all candidate composites (one representation each), not just a chosen subset. For a selected edge \(uv\) write its label as \(x_{uv}\) and similarly for \(z\). Add both of the following to the pair relaxation:

1. For each pair of distinct right endpoints \(v,v'\) in a dyadic graph,
\[
 \sum_{u:\ uv,uv'\ {\rm edges}} z_{uv,uv'}\le1.
\]
These are **global common-ratio cliques**: the ratios are all \(v/v'\). Two distinct successful left neighbors force a square, and the chosen representation guarantees four distinct integers.
2. For each left vertex, require nonnegative variance of its degree:
\[
 \left(\sum_{v:\ uv\ {\rm edge}}x_{uv}\right)^2
 \le\sum_{v:\ uv\ {\rm edge}}x_{uv}+
       \sum_{v\ne v':\,uv,uv'\ {\rm edges}}z_{uv,uv'}.
\]

Summing and applying Cauchy as in §2 shows that the **sum of first moments on all composites** is at most \(K\). These constraints are satisfied by every global collision-free assignment. They also follow from globally positive degree-four moments on squares of degree-two polynomials, Boolean identities and zero moments on prohibited quadruples: for \(Z_{vv'}=\sum_u X_{uv}X_{uv'}\) the constraints give \({\mathbb E}Z_{vv'}^2={\mathbb E}Z_{vv'}\) and \({\mathbb E}Z_{vv'}^2\ge({\mathbb E}Z_{vv'})^2\). This argument uses **global** positivity for all summands of that ratio, not consistency on any one square.

In the ordered row objective with pair weights \(z_{ij}\), the total involving at least one composite is then \(\le 2(\log Y)^2 K=o(M_0)\) by \(z_{ij}\le x_i\) at a composite endpoint; prime-prime pairs contribute at most \(F(\mathcal P_0)\). Hence this stronger relaxation's optimum differs from the true answer by \(o(M_0)\). It rejects the local pseudomoments of §4, unlike isolated collision inequalities.

**Remaining gap.** This does not lower the actual upper-sieve constant. All genuine primes remain isolated from these collisions on the given interval. The constraints in §5 alone leave their entire mass free, and they can be saturated at every prime simultaneously. A numerical upper bound for this relaxation using arithmetic information at the **input** side, one that does not pay for the isolated vertices just by recounting the primes in the desired rows, would be new input. The useful transfer is (3) and the distinction between §4 and §5, not an asserted improvement of the target.
