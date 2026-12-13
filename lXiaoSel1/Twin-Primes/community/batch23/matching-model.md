# Arbitrary fixed-gap prices behind one sequence of short-interval tests

**Internal paper result.** This is an obstruction for substituting other labels for primes. No conclusion about the actual distribution of twin primes follows. Parts of §4 comparing with true \(\Lambda\) use the printed theorem cited there. All other assertions up to that point use elementary tools (including Mertens' theorem).

## 1. Statement

Write \(L=\log X,\ l=\log L,\ h=\log l\), natural logs, and \(z(X)=X^{\sqrt h/l}\) for sufficiently large X. There is one infinite set A of positive integers with successive gaps tending to infinity and \(P^-(n)>z(n)\) on A. For \(F(n)=1_A(n)\log n\) it passes **all** the following tests. Unless noted otherwise use integer endpoints and \(I=(X,X+H],\ X^\delta\le H\le X\), for each fixed \(0<\delta<1\). Write \(W_w(n)=\prod_{p\le w}(1-1/p)^{-1}1_{p\nmid n}\), p prime.

* For every fixed \(\varepsilon>0,C>0\), uniformly for \(d\le H^{1-\varepsilon},(a,d)=1\), and \(0\le H'\le H\),
\[
 \sum_{X<n\le X+H',\,n\equiv a(d)}F(n)
              =\frac{H'}{\varphi(d)}+O_{\delta,\varepsilon,C}\left(\frac H{dL^C}\right).      \tag{1}
\]
This implies the sum over d of the maximal errors is \(O_{\delta,\varepsilon,C}(HL^{-C})\), by increasing C.
* For every fixed \(k\ge2,C>0\), choose any sufficiently large fixed D. Then
\[
  \|F-W_{L^D}\|_{U^k(I)}\ll_{\delta,k,C,D}L^{-C}.                  \tag{2}
\]
Use the sum over all integer cubes with every vertex in I, divided by their number, then take the \(2^{-k}\) power. With \(X^{5/8+\delta}\le H\le X\), (2) also holds with \(\Lambda\) instead of \(W_{L^D}\), with no exceptional intervals.

In fact for any **prescribed** sequence \(\theta_1,\theta_2,\ldots\) of finite nonnegative reals there is one A satisfying the same tests and roughness, but with the gap requirement replaced by the following. For every fixed finite nonempty set S of nonnegative offsets, replace \(F(n)\) on the left of (1) by \(\prod_{s\in S}F(n+s)\), require \((d,\prod_{s\in S}(a+s))=1\), and replace its main term by
\[
 \frac{H'}{d}\left(\prod_{s<t\in S}\theta_{t-s}\right)
 \prod_p (1-1/p)^{-|S|}
 \begin{cases}1&p\mid d,\\1-\nu_p/p&p\nmid d,\end{cases}
 \qquad \nu_p=\#(S\bmod p).                                       \tag{3}
\]
Constants can additionally depend on S and the sequence. For a gap with price zero no such pair occurs at sufficiently large n. Taking all prices zero gives the first example. Taking \(S=\{0,2\},d=1\), partial summation (or summing dyads first and discarding \(n\le\sqrt X\)) gives
\[
 \#\{n\le X:n,n+2\in A\}
 =(\theta_2\mathfrak S+o(1))X/\log^2X,\quad
 \mathfrak S=2\prod_{p>2}(1-1/(p-1)^2).
\]
Thus the tests allow exactly zero or any prescribed positive leading coefficient. When \(\theta_2=0\), the construction below can suppress such pairs even in the initial segment, by starting past the point where gap two is activated.

## 2. Probability space and uniformity

On a dyad \([B,2B), B=2^j\), set \(w_B=z(2B)\) and \(p_n=W_{w_B}(n)/\log n\). These are \(O(\sqrt h/l)\) by Mertens, with X replaced by B. The function z is eventually increasing. Set all labels below a sufficiently large starting point to zero. Begin with the zero-price example. Connect n to \(n+t\) for \(1\le t\le\lfloor\sqrt{\log_3 n}\rfloor\), where \(\log_3 n=\log\log\log n\). Each incident edge at n gets endpoint probability \(x_n=p_n^{1/d_n}\), \(d_n\) the degree (at isolated vertices use one private flag). Then \(d_n\le2\sqrt{\log_3 n}\), and \(x_n\le\exp(-\sqrt{\log_3 n}/3)\) eventually, including zero marginals. Choose exclusive endpoint flags independently across edges and fire iff all incident flags fire. Thus the fire probability is \(p_n\), neighbors cannot both fire, and the gaps must tend to infinity provided there are infinitely many fires. This follows from (1).

For general prices, restrict the edges from n to \(1\le t\le m(n)\), where m is the largest nonnegative integer up to \(\sqrt{\log_3 n}\) with \(\max_{1\le t\le m}\theta_t\le1+\sqrt{\log_3 n}\) (empty allowed). This is nondecreasing and tends to infinity. Use the new degrees as before and on each such edge put joint probability \(\theta_t x_nx_{n+t}\); all four cells are nonnegative after increasing the starting point. The edge pairs remain independent. Then for every fixed S the simultaneous probability is
\[
              \prod_{s\in S}p_{n+s}\ \prod_{s<t\in S}\theta_{t-s}
\]
eventually, by counting each internal edge once and taking the lone endpoint probability on every outgoing edge. No independence is asserted for edges incident to the same *vertex fire*. Independent primitive variables are the edge pairs and private flags only.

We verify all random assertions on a single realization. For each fixed S, every interval \(I\subset[B,4B]\), and any progression of step \(1\le d\le 2B\), the sum of \(\prod F(n+s)\) differs from expectation by at most
\[
                O_S((\log B)^{|S|+3}\sqrt{|I|/d+1})                \tag{4}
\]
eventually almost surely. At most \(O_S((|I|/d+1)(1+\sqrt{\log_3 B}))\) independent variables occur, each changing the sum by at most \(2|S|(\log(5B))^{|S|}\). Bounded differences gives failure \(\ll_S e^{-(\log B)^4}\) for a specified test; polynomially many choices and Borel–Cantelli suffice.

For \(\widetilde W(n)=W_{w_B}(n)\) on each dyad and \(E=F-\widetilde W\), the normalized \(2^k\)-power of the \(U^k\) norm over any such I with \(H=|I|\ge B^\delta\) has expectation
\[
                  O_k((\log B)^{2^k}(1+\sqrt{\log_3 B})/H).
\]
Indeed the expectation of the cube product vanishes unless two distinct vertex indices have integer values at distance at most \(2\sqrt{\log_3(4B)}\), including coincidences. Each such linear condition permits \(O_k(H^k(1+\sqrt{\log_3 B}))\) cubes against \(\gg_k H^{k+1}\). Each of \(O(H(1+\sqrt{\log_3 B}))\) variables changes the normalized average by \(O_k((\log B)^{2^k}/H)\) since prescribing one vertex leaves \(O_k(H^k)\) cubes. The same concentration argument with threshold \(H^{-1/8}\) gives a bound \(2H^{-1/8}\) almost surely on **all** these intervals eventually. Take a countable intersection for all S, k, and rational \(\delta>0\). Neither C nor D requires a new choice of labels.

## 3. A common truncation with growing roughness

Use primes through \(w=z(5X)\) (including offsets across a dyad boundary). In any test below the forbidden event at a prime has probability at most \(m/p\) for some fixed m. This refers to the uniform model on the relevant residue coordinates; independent across primes by CRT. For any fixed target \(L^{-A}\), compare the exact product of nonoccurrence indicators to finite polynomials as follows.

Split into blocks \(w^{2^{-j-1}}<p\le w^{2^{-j}}\), \(j\ge0\), stopping once no primes remain below. There are \(O(l)\) blocks and the sum of the forbidden probabilities in each is at most a constant \(C_m\) by Mertens, including the last small blocks. Use the Bonferroni upper truncation \(U_j\) through an even integer \(r\sim K l/h\) and the lower \(L_j\) through \(r+1\), with K a sufficiently large fixed constant. For the exact product V the pointwise inequalities are
\[
 0\le\prod U_j-V\le\sum_j (U_j-L_j)\prod_{i\ne j}U_i .
\]
Indeed each exact block indicator lies in \([0,U_j]\), whether or not its lower truncation is positive. In the CRT model each upper has expectation \(\le1+C_m^{r+1}/(r+1)!\), and the difference has expectation at most \(C_m^{r+1}/(r+1)!=L^{-K+o(1)}\) by the elementary symmetric sum bound. Independence of blocks thus gives total width \(L^{-K+o(1)}\). Every expanded monomial has squarefree modulus
\[
                     e\le w^{2(r+1)}=X^{O_K(1/\sqrt h)}=X^{o(1)}.   \tag{5}
\]
For each product polynomial separately the subset of prime events is uniquely encoded by e; the displayed sum has only \(O(l)\) terms. We need not pay a separate factor for each way of choosing a block at each monomial. This is why even the simultaneous \(L^{-A}\) tests allow the growing roughness here. K can absorb any **fixed** power of L charged for normalizations.

Apply this first to (3). Split the progression interval into \(O_S(1)\) pieces on which the dyads for each offset are fixed, with endpoints differing by at most a bounded number of integers from their continuous lengths. Prime factors of d do not give forbidden events because of the admissibility assumption. At all other primes the events are unions of residue classes of n, one for each active shift. The progression variable has the same model since \((d,e)=1\) in (5). The count per monomial on a piece of length T differs from its CRT expectation times \(T/d\) by at most \(O(e)\) by elementary periodicity, hence altogether by \(X^{o(1)}\) after Mertens normalization and summation. The numerator of (4) has expectation given by §2, so replace every product of W's by that CRT main term. This has error \(O_{A,S}((H/d)L^{-A})+X^{o(1)}\) with A as large as desired.

Each active shift is normalized by \(p/(p-1)\) at p. Below all the cutoffs these local factors give exactly (3). Above the smallest cutoff \(\gg z(X)\), with no distinct offsets colliding, omitting some or all normalizations and exclusions costs relative \(O_S(p^{-2})\) per prime not dividing d; at a prime dividing d allow \(O_S(1/p)\). Thus the tail costs \(O_S((1+\log d)/z(X))\) relatively. A vanishing small local factor means the CRT main terms are both zero. The main term coefficient is \(O_S(L^{|S|})\) even using the crude Mertens bound through d. Finally \(H/d\ge H^\varepsilon\) absorbs all \(X^{o(1)}\) and (4); all choices of the shorter \(H'\) are allowed. This proves (1) and (3).

## 4. Cubes and actual primes

Within a dyad expand the normalized \(2^k\)-power of \(\|\widetilde W-W_{L^D}\|_{U^k(I)}\) in products of \(m=2^k\) vertex weights with a choice of cutoff at each vertex. For each product apply §3, using the vector of base and k steps modulo each prime. A forbidden event is the union of the zero conditions at active vertices. The cube domain has count \(\gg_k H^{k+1}\) and lies in a box of side \(O_k(H)\) after translating its base. All side-e grid boxes inside it have exactly the CRT proportion. Those meeting any of its bounding hyperplanes contain \(O_k(e H^k)\) lattice points altogether for \(e\le H\): enlarge each hyperplane by \(O_k(e)\) and count along a coordinate of coefficient one. Thus all normalized errors from (5) total \(X^{o(1)}/H\) times at most a fixed power of L. This is negligible for every fixed \(\delta>0\).

For each p the linear forms at two distinct cube vertices are independent modulo p since a minor is \(\pm1\). For any subset of j active vertices the forbidden probability is \(j/p+O_k(p^{-2})\) by the first two union bounds. With the normalizations this gives \(1+O_k(p^{-2})\) at large p uniformly over all cutoffs; the finitely many small factors are bounded in terms of k. All products therefore have the same main term through \(L^D\) up to an absolute \(O_k(L^{-D})\), which cancels in the signed expansion. Choosing D and K larger than \(2^k C+10\) proves (2) by §2. If I crosses a dyad boundary split it in two. By zero extension and the triangle inequality for \(U^k\) a piece of length T costs at most \(O_k((T/H)^{(k+1)/2^k})\) times its normalized norm. For \(T<X^{\delta/2}\) even the supremum \(O(L)\) suffices, otherwise use the proof for exponent \(\delta/2\).

For true \(\Lambda\) use [Teräväinen, arXiv:2610.03707v2, Thm 1.1, (1.3)–(1.5)](https://arxiv.org/pdf/2610.03707v2#page=2) with \(w=L^D\) and fixed k, as in [the earlier exceptional-model calculation](../batch21/quantitative-shifts.md). Its loss \(w^{-2^{-k-2}}\) is absorbed by increasing D. Any allowed exceptional conductor \(f\le L^D\) has \(1-\beta\gg_D L^{-1/2}\) by Siegel's bound at exponent \(1/(4D)\) and the \(O(\log^2(2f))\) derivative bound there. The exceptional term is uniformly negligible. Only this comparison uses \(H\ge X^{5/8+\delta}\), with ineffective constants.

## 5. What survives the substitution

In [batch21, (b)](../batch21/quantitative-shifts.md) one can now also substitute F for \(\Lambda\) at all tested outputs, keeping any one *distinct* anchor function unchanged and the input labels and the primality of r genuine. Use exactly the same cyclic embedding, since (2) supplies every requested norm and \(F(n)\ll L\). The telescoping estimate does not involve a second test on the same label. Taking \(\theta_2=0\) therefore defeats a proposed implication from those replacement estimates, roughness at z and (1) to a positive common-label main term, **not** a conjecture about actual primes or the other properties of primes. In particular no comparison of F with a demand to share the same elementwise support as \(\Lambda\) has been proved.
