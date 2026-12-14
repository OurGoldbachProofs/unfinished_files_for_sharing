# R86 LD3 · Paying a genuine outer prefix family by the uploaded comparisons and Pascadi

**Inputs and scope.** Continue the *raw* last ledger [LD1 (7)](ledger.md), \(c=1\). Do **not** add [LD2](rough.md), whose split is different. We use the signed divisor identity and the separable comparison device of §§1–2 of the uploaded integer parity toolkit (file fingerprints and reconstruction in [R82](../../round82/lead/unlocked-toolkit.zh.md), [audit](../../round82/lead/integer-parity-toolkit-audit.md)) together with [Pascadi v2, Definition 1.1, Theorem 1.3(i), equation (1.2)](https://arxiv.org/html/2505.00653v2#S1). The latter distribution theorem is an input, not reproved. No invocation of the reflection argument, of an estimate after conditioning on an arbitrary n-mask, or of a near-full Fourier hypothesis. Only a finite Fourier expansion of order comparisons is used. In particular this is not just an application of the bound for *unlocked n* to a subset of its divisors.

## 1. One raw block, including signs and model

Use \(L=\log X,\ H=\mathfrak S_2 X/L^2,\ I=(X,2X],\ h=\pm2\) with prime indicator P as in LD1. For \(1\le k\le16\) take exponents \(v_i=\log_X p_i\) of **distinct primes** \(p_1>\cdots>p_k\); let \(S_j=\sum_{i\le j}v_i,\ S_0=0\). Define
\[
 \mathcal P_k:\quad v_k\ge .005,\qquad .524<S_k\le .610,\qquad
 S_{j-1}+3v_j\le .622\quad(1\le j\le k).                                \tag{1}
\]
Let \(\mathcal A_k\) be the odd integers \(d=p_1\cdots p_k t\) with (1) and **any** odd \(1\le t\le X^{.004}\). All prime factors of t are smaller than every displayed prime. Thus k and the displayed ordered tuple are recoverable from d and the families are pairwise disjoint. Write
\[
 V_k=\int_{\mathcal P_k,\ v_1>\cdots>v_k}\prod_i\frac{dv_i}{v_i}.
\]
We claim the genuine signed evaluation
\[
 \boxed{\displaystyle
 \frac1{HL}\sum_{d\in\mathcal A_k}\mu(d)
        \sum_{m:\,dm\in I}\log m\, P(dm+h)=(-1)^k V_k+o(1).}             \tag{2}
\]
It includes every term, including \(t>1\), with its Möbius sign. The shift is **fixed**, not averaged. The result is not about a prescribed choice of the last t or a prescribed m. Every m here lies between \(X^{.386}\) and \(2X^{.476}\).

All of \(\mathcal A_k\) lies in \(X^{.524}<d\le X^{.614}\). It does not overlap the full BFI segment \(d\le D_*\), the LD1 Maynard segment through \(X^{.518}\), or even Maynard I's ceiling \(X^{11/21-\epsilon}\), since \(.524>11/21\). This is a separate part of the actual unpaid tail of LD1. Any other strategy that pays the same d must remove them from its own cut before addition.

## 2. Exact comparison and triply well-factorable representation

We prove for every fixed A, uniformly at any one common \(x=y+h,\ X\le y\le2X\),
\[
 \sum_{d\in\mathcal A_k}\mu(d)\lambda(d)
     \left(\pi(x;d,h)-\frac{\pi(x)}{\varphi(d)}\right)\ll_A XL^{-A},
    \qquad \lambda(d)=1\quad\hbox{or}\quad \log d/L.                     \tag{3}
\]
The trivial sum of absolute progression errors is **not** asserted.

Partition each \(v_i\) into disjoint fixed intervals of width at most \(10^{-5}\) on \([.005,1]\), keeping only boxes meeting (1) and the order condition. Let \(b_i\) be their upper endpoints. Even at the upper corner,
\(\sum_{i<j} b_i+3b_j<.624\) for each j and \(\sum b_i+3(.004)<.624\), since there are at most 16 prime variables. Consider any \(Q_1 Q_2 Q_3=Q=X^{.624}\) with \(Q_i\ge1\). Put the whole variables with upper exponents \(b_1,\ldots,b_k,.004\), in that order, into the three capacities \(\log_X Q_j\). At each step the *sum* of remaining capacities exceeds three times the next exponent, so some capacity takes it. This is valid for **all** triples; no choice of actual integer within the box is needed.

We still have to enforce the cuts exactly. Here are details for the uploaded finite-comparison device when more than two variables meet.

1. A test \(p_1\cdots p_{j-1}p_j^3\le X^{.622}\), or a product endpoint from (1), is a comparison of an integer with a real T. Put the boundary at \(\lfloor T\rfloor+1/2\) and use the appropriate direction. In log-coordinates the distance from any possible integer to this boundary is \(\gg X^{-1}\), since \(T\le X\). Rounding each log to the grid \(1/\lceil X^4\rceil\) costs \(O(20X^{-4})\) in the full sum, hence preserves all these decisions. Comparisons of two primes use the same grid, on which equal primes retain equal ranks and unequal primes remain strictly ordered.
2. Each resulting comparison is the sign of an integral linear form in the rounded **individual** coordinates, plus a constant. Its absolute size is \(<J=O(X^4 L)\), taking J large enough. On \(\mathbb Z/(2J)\) the nonnegative test is the indicator of the first J residues. Its normalized Fourier coefficients have \(\ell^1\)-sum \(O(\log(2J))=O(L)\), by the finite geometric sum. Strict tests omit zero. Each phase splits multiplicatively in the separate *variables* (it need not be multiplicative as a function of an integer).
3. Multiply the expansions for these finitely many comparisons. The total absolute coefficient cost is \(O(L^{C_k})\), and each term is a product of 1-bounded functions of \(p_i,t\) after including \((-1)^k\mu(t)\). For \(\log d/L\) use the sum of the individual logarithms divided by L. Before imposing the cuts, repeats are allowed; exact rejection of repeated labelled primes follows from the comparisons, not from a neglect estimate.

Each such term is a Dirichlet convolution in \(k+1\) variables. For any chosen capacity triple group its variables according to the packing above. Each grouped coefficient is bounded in terms of k alone: a supported integer \(q\le X^{.624}\) has at most 124 labelled-size prime factors with multiplicity (each \(\ge X^{.005}\)); after specifying the labelled primes, the single t, if present, is forced. Thus the number of assignments is at most \(125^k\) in each group, even before the ordering tests. Empty groups give the unit sequence. Dividing the convolution by \(125^{3k}\) gives a triply well-factorable sequence of level Q in **exactly** Definition 1.1; the scaling is independent of the capacity triple. Apply Theorem 1.3(i) to each such term with residue h, \(\epsilon=.0005\), as \(Q\le x^{.625-.0005}\) for all large X. Increase the log accuracy before summing the Fourier costs and the fixed number of boxes. This proves (3).

## 3. Cancellation inside the raw block

Partial summation in the common endpoint in (3) handles \(\log n\), and the second weight in (3) handles \(\log d\). Therefore the numerator in (2) equals, with error \(O_A(XL^{-A})\),
\[
 (-1)^k\sum_{(p_i)\in\mathcal P_k}\frac1{\varphi(a)}
       \sum_{n\in I}P(n+h)
       \sum_{\substack{t\le X^{.004}\\2\nmid t}}
          \frac{\mu(t)}{\varphi(t)}\bigl(\log(n/a)-\log t\bigr),
          \qquad a=p_1\cdots p_k.                                        \tag{4}
\]
Here \(a,t\) are automatically coprime. By the two moments [LD1 (3)](ledger.md), the t-sum is \(\mathfrak S_2+O_A(L^{-A})\) uniformly in n and a. This step is essential: the \(t=1\) part alone can have size proportional to L **after** division by \(HL\). Mertens for primes on fixed power intervals gives \(\sum 1/\varphi(a)=V_k+o(1)\) over the ordered tuples: the measure \(\sum (p-1)^{-1}\delta_{\log_X p}\) tends to \(dv/v\) on \([.005,1]\), and the boundaries have zero product measure. Finally \(\sum_{n\in I}P(n+h)\sim X/L\). Since \(HL=\mathfrak S_2 X/L\), (4) proves (2).

## 4. Numeric ledger and what is *not* a lower bound

Let \(V_+,V_-\) be the sums of \(V_k\) over even and odd k, respectively. The integer certificate **py -3 -B prefix_check.py** gives
\[
 .04712149<V_+<.05847742,\qquad .04766928<V_-<.05903102.                   \tag{5}
\]
To reproduce, take scale \(R=6000\), denominator \(10^{30}\), bins \([i/R,(i+1)/R]\). Descend in i. Store the mass for k previously chosen bins with sum s of their lower indices. For a lower bound use distinct bins (update k in descending order), require
\(s+k+3(i+1)\le .622R,\ s+i+k+1\le .610R\),
and add to the answer at \(s+i\ge .524R\), with multiplier \(1/(i+1)\) rounded down after multiplication. Endpoints have measure zero. For an upper bound allow repeated bins (update k ascending), dropping the factorial in each repeated cell; use \(s+3i\le .622R,\ s+i\le .610R,\ s+i+k+1>.524R\), multiplier \(1/i\) rounded up. The inequalities follow from \(1/(i+1)\le\log(1+1/i)\le 1/i\). The same script checks the rank expansion and a small **rescaled toy** sum with genuine primality of \(dm\pm2\) in both summation orders. The toy thresholds are not used in (5).

If \(\mathcal D^{r,\text{rest}}_h\) is the LD1 raw debit with these families removed, then
\[
 B=1+V_+-V_- -\mathcal D^{r,\text{rest}}_h+o(1).                           \tag{6}
\]
The bounds (5) alone do not even fix the sign of \(V_+-V_-\). If one removes **only** the even families, write \(\mathcal D^{r,\text{no even}}_h\); the odd families then remain charged inside it. One sufficient *unproved* test is \(\liminf \mathcal D^{r,\text{no even}}_h\le 1.04712\), implying \(\limsup B>.0000014\). The different threshold is a calibrated transfer of these terms, not an independently established margin, and cannot be quoted as “4.7% closer to twins”. With an alternative pre-existing debit such as a whole-M raw replacement in LD1, use that replacement's own starting constant instead of 1 throughout (6).
