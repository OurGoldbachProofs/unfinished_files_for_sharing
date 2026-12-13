# ST · The sharp price of bad partners

## 1. Question

Let \(m\ge K\ge3\). On a product of m finite probability spaces let \(f\) be real. For a nonempty S let \(P_S f\) average **the coordinates in S**, fixing the others. Write \(E_S=\mathbb E|P_S f|^2\). Suppose
\[
       E_{\{j\}}\le1\quad\text{for every }j,\qquad
       E_S\le\epsilon\quad\text{for every }|S|=K,\qquad 0\le\epsilon\le1.
\]
Fix a coordinate i and \(1\le d<m\). What is the largest possible d-th largest member of \((E_{\{i,j\}})_{j\ne i}\)? Give a formula valid at the endpoints too, prove sharpness already on the uniform binary cube, and characterize equality through orthogonal components. For \(0<\alpha\le1\) and \(\epsilon=0\), determine the greatest possible number of partners j with \(E_{\{i,j\}}\ge\alpha\).

For a global comparison let \(\epsilon=0\) and prescribe a simple graph G on the m indices, having an edge, whose automorphisms act transitively both on vertices and on edges. Impose \(E_{\{i,j\}}=0\) on nonedges. Find the largest possible **minimum edge value**, describing equality. Must the one-vertex answer with d equal to the degree be attainable on the whole graph?

## 2. The cost of the d largest partners

For \(T\subseteq[m]\) define
\[
 f[T]=\prod_{j\in T}P_{\{j\}}\prod_{j\notin T}(1-P_{\{j\}})f,
       \qquad a_T=\|f[T]\|_2^2 .
\]
These are indexed by **missing** coordinates. The commuting orthogonal projections give \(E_S=\sum_{T\supseteq S}a_T\). Conversely all nonnegative \(a_T\) can be realized: on independent fair signs take \(f=\sum_T\sqrt{a_T}\prod_{j\notin T}x_j\). No bound on the entire norm was assumed.

Let D be any d largest partners, breaking ties arbitrarily, and \(r=K-1\). Regard \(a_T\) for \(i\in T\) as masses of total at most one, adding the deficit as an atom with value zero. Under this probability distribution define \(J=|T\cap D|\) on the former atoms. Then
\[
 \sum_{j\in D}E_{\{i,j\}}=\mathbb E J,\qquad
 \mathbb E\binom Jr=\sum_{\substack{U\subseteq D\\|U|=r}}E_{U\cup\{i\}}
                          \le\epsilon\binom dr .                      \tag{1}
\]
If \(d<r\) or \(\epsilon=1\) the answer is 1, attained by mass one at \(T=D\cup\{i\}\). Equality then means that the mass incident with i totals one and all of it contains D.

Otherwise put \(V=\epsilon\binom dr\) and choose the unique integer \(r-1\le t<d\) with
\(\binom tr\le V<\binom{t+1}r\). The answer is
\[
            \frac1d\left(t+\frac{V-\binom tr}{\binom t{r-1}}\right).  \tag{2}
\]
Indeed, \(\binom jr\) as a function on the integers lies above its line through \(t,t+1\), with equality only at these two integers: successive differences \(\binom j{r-1}\) are nondecreasing and strictly increasing from \(r-2\) on. Use (1) and bound the minimum of the d partner values by their average. Equality requires and suffices, among feasible data, that:

* the i-mass total one, with every positive incident component having \(J=t\) or \(t+1\);
* all \(\binom dr\) terms in (1) equal \(\epsilon\), and all d edge values are the same.

In fact the deficit atom has J=0 and \(t\ge1\), so equality forces the mass to be one. Attain it by taking \(T=\{i\}\cup H\), with H a uniform t- or \((t+1)\)-subset of D. Give the larger size probability \((V-\binom tr)/\binom t{r-1}\). Every K-test containing i is within budget; any K-test not containing i is dominated by the test obtained by replacing one of its entries by i. This proves sharpness, including \(\epsilon=0\). In that case the maximal number is
\[
                   \min\{m-1,\lfloor (K-2)/\alpha\rfloor\}.
\]
For a fixed d the upper envelope tends to \(\min(1,(K-2)/d)\) as \(\epsilon\downarrow0\).

## 3. The graph restriction

Put \(\Delta=\deg(G)>0\), \(\omega\) the size of a largest clique, \(s=\min(K-1,\omega)\). Positive masses are supported on cliques of size at most s, since a nonedge pair and a K-set both have zero mass. Consequently
\[
  2\sum_{\{i,j\}\in E(G)} E_{\{i,j\}}
       =\sum_T |T|(|T|-1)a_T
       \le (s-1)\sum_T |T|a_T\le(s-1)m.
\]
The answer is \((s-1)/\Delta\). To attain it take the image of one s-clique under a uniformly chosen automorphism, with total mass \(m/s\) distributed by this law. Each vertex sees mass one, and all edges see the same amount. Equality holds precisely when every positive nonempty component has size s, vertex masses all equal one and edge masses all equal the common value. The empty component is unconstrained. On cycles of length at least four with \(K\ge4\) the result is \(1/2\), even though the local answer at \(d=2\) is 1. For both this graph and (2) no claim is made for f restricted to take only two values.

## 4. Using the theorem for a family of frequencies

The proof only needs nonnegative masses. It therefore holds for \(a_T=\int\|f_\xi[T]\|^2\,d\nu(\xi)\), for complex functions with finite integrated mass and a positive measure, and allows independent auxiliary variables which are never averaged out. In particular
\[
       \sum_{j\ne i} E_{\{i,j\}}
          \le (K-2) E_{\{i\}}
                + \sum_{\substack{|S|=K\\i\in S}} E_S               \tag{3}
\]
by \(j\le K-2+\binom j{K-1}\) on nonnegative integers, with no need to normalize the one-position energies. The [arithmetic calculation](two-metrics.md) uses just (3), not the zero-nonedge condition or an inference from an unweighted estimate to a weighted one.
