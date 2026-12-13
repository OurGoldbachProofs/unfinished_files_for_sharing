# EC · When does deleting a pair of labels preserve an alternating minorant?

**Finite problem and paper solution.** The criterion below is exact, not a sufficient bound obtained by controlling each term absolutely. Section 4 gives a finite optimisation problem even when the labels vary on whole intervals. [Arithmetic use](arithmetic-targets.md) is separate.

## 1. Statement

Let \(0<e\le1/4400,\ \lambda=23e/19,\ \kappa=17/4\), \(K_0(t)=t(t-\lambda)\). Work with finite lists of positive reals of sum one; selections are of indices. Discard equalities at \(1/2\) for a single part or a sum of two parts. A singleton is type P. Type F has four parts, exactly three in \((.144,.272]\) and the fourth above .272.

For any list D of eligible parts (at most .5), use
\[
 \Psi(D)=\kappa\sum_{j=0}^3\sum_{A\subseteq_o D,\ |A|=j} x_A c(A),
\]
where \(A\) is ordered without replacement and \(x_A\) is the product. With \(v=1-\sum A\), the coefficients at sizes zero to three are
\[
\begin{split}
 c(\emptyset)&=1,\quad c(x)=\frac{2-x-\lambda}{(1-x)(1-x-\lambda)},\\
 c(x,y)&=3+3\,1_{x+y\ge1/2},\\
 c(x,y,z)&=
 \begin{cases}
 (5v+1-3\lambda-c((1-v)/3))/(v(v-\lambda)),&v>1/2,\\
 (18-W/\kappa)/(1-4\lambda),&v\le1/2.
 \end{cases}
\end{split}
\]
Here \(W=1/(6xyzv)\) when \((x,y,z,v)\) is of type F and all four parts are eligible, and zero otherwise. These are exactly the coefficients of [R33 (2)](../../round33/lead/merge.md). The input, proved there in §2, is that the unrestricted transform
\[
 T(U)=\sum_{D\subseteq U_{\le.5}}(-1)^{|D|}\Psi(D)K_0(1-\sum D)
 \le\kappa1_P+1_F. \tag{1}
\]
One may take (1) and the R33 price bounds as given. The obstruction below concerns a new restriction, not a restatement of (1).

Fix \(.45\le\eta<.5\). Call \(p\in(\eta,.5)\) a medium part and all parts \(\le\eta\) small. Choose any symmetric relation on medium values (including possible loops). A selection D containing a related pair of distinct **indices** is forbidden. Assign a nonnegative charge \(\alpha(p)\) to every medium value and on allowed D use
\[
 \Psi'(D)=\Psi(D)-
 \kappa\sum_{p\in D_{\rm med}}\alpha(p)
 \sum_{\substack{A\subseteq_o D_{\rm small},\ |A|=3\\ \sum A\le1-p-\eta}}x_A c(A).
 \tag{2}
\]
Set \(\Psi'=0\) on forbidden selections. Write \(T'\) for (1) with this new coefficient.

**Find necessary and sufficient conditions for \(T'(U)\le \kappa1_P+1_F\) on every allowed input list U**, where only D, not U, is tested against the forbidden relation. For a finite catalogue of medium values, show also that any nonnegative weighted total charge has a minimum with all charges in \(\{0,1/2,1\}\). Why does testing lists with *five* small parts suffice, even though shorter lists have other signs?

## 2. Finite differences and the obstruction

The answer is
\[
                   \alpha(p)+\alpha(q)\ge1
        \qquad\text{on every forbidden pair }(p,q).              \tag{3}
\]
Thus a loop requires \(2\alpha(p)\ge1\). There are at most two medium parts. With none related in U, each term subtracted in (2) has four marked positions and hence even sign. After fixing them, if g is the total of ineligible parts (zero or one part above .5), the remaining alternating differences for zero, one, two, or more eligible parts are
\[
             g(g-\lambda),\quad u(2g+u-\lambda),\quad 2uv,\quad0.
\]
They are nonnegative: the residual total is at least \(\eta\), and \(g=0\) or \(g>.5\). Hence this change can only decrease T.

Suppose now \(p,q\) are related and \(U=(p,q,S)\). There is no giant and \(0<s=\sum S=1-p-q<.10\). The same argument for (2) applies with \(g=q\) for the charge on p and conversely: fixing p forbids q. Every triple of S meets the cutoff for both p and q. Before applying these charges the deleted contribution in units of \(\kappa\) is
\[
 G=\sum_{B\subseteq S}(-1)^{|B|}\Psi(p,q,B)K_0(s-\sum B)/\kappa .
\]
For five small parts, T is zero, and
\[
                 G/\prod S=-12\sum_{A\subset S,\ |A|=3} c(A)<0 .
\]
Here and below an unadorned subset sum is unordered. Each singleton charge subtracts exactly \(-\alpha(p)G\) or \(-\alpha(q)G\) in the same units, because every remaining two-part difference equals twice the product independently of g. Therefore \(T'/\kappa=-G(1-\alpha(p)-\alpha(q))\); (3) is necessary. Every forbidden pair permits five positive small parts of the prescribed total avoiding the excluded planes (choose a generic split). With more than five small parts every difference vanishes.

## 3. Why no smaller test is needed

Write, for B in the preceding sum,
\[
 \Psi(p,q,B)/\kappa=
 P_0+\sum_{i\in B}iD_i+\sum_{i,j\in B}^{o}ij E_{ij}
          +\sum_{i,j,k\in B}^{o}ijk c(i,j,k)
\]
with letters denoting part values. The coefficients are
\[
\begin{split}
 P_0&=1+p c(p)+q c(q)+12pq,\\
 D_i&=c(i)+2p c(p,i)+2q c(q,i)+6pq c(p,q,i),\\
 E_{ij}&=c(i,j)+3p c(p,i,j)+3q c(q,i,j).
\end{split}
\]
All triples here have \(W=0\), since each contains a part below .10. The R33 bounds and \(2\le c(i)\le2.35\) on this small range give
\[
 5.2<P_0\le10.01,\quad 29\le D_i\le43,\quad3\le E_{ij}\le61.
\]
Small-only triples have \(3\le c(A)\le6.01\); the other triples lie between 3 and 18.03. In particular \(D_i\ge2+6(p+q)+108pq>29\).

* One small part: \(G=P_0 s(s-\lambda)\) can be negative. But \(T/(\kappa pqs)=12(1-3\lambda)-2(c(p)+c(q)+c(s))\le-12\), since each medium singleton costs at least 5. Thus \(T/\kappa-G<0\) as \(10.01\lambda/(pq)<.014\).
* Two: \(G/\prod S=2P_0-\sum_{i\in S}(s-i-\lambda)D_i>10.4-43s>0\).
* Four: \(G/\prod S=4\sum_{i<j}E_{ij}-6\sum_i(i-\lambda)c(S\setminus i)>72-6\cdot.10\cdot6.01>0\).
* Three: \(G/\prod S=-2\sum_iD_i+2\sum_i(i-\lambda)E_{S\setminus i}\). In \(T/(\kappa\prod S)=-12pq\sum_{|A|=3,A\subset U} c(A)\), the three triples containing both p and q cancel the \(6pq\) terms of \(2\sum_iD_i\) on subtracting G. The seven other triples have price at least 3 each. Let h count pairs \((r,i)\), \(r=p,q,\ i\in S\), with \(r+i>.5\). Each such pair forces both triples \((r,i,j),\,j\ne i\) to have price at least 18. Each triple covers at most two such pairs, hence at least h of the seven triples earn the extra 15. Therefore
\[
 \frac{T/\kappa-G}{\prod S}
 \le 6\cdot2.35+36(p+q)+6h+6\cdot61\lambda
      -12pq(21+15h)<0.
\]
Indeed \(pq>.45^2,\ 6\cdot61\lambda<.101\). This counting is needed; replacing all pair costs by 6 without charging high triples would not prove the bound.

Thus the lower-cardinality cases are safe even before subtracting the singleton charges. This proves (3).

## 4. Optimising the repairs

Clip charges to one. In the compact feasible polytope of (3) a linear cost has an extreme minimiser. If a coordinate there is strictly between zero and one and different from \(1/2\), take its connected component of tight edges. Values alternate between \(x\) and \(1-x\), so there is no loop or odd cycle in the component. Perturb the two classes by opposite small increments in either direction; inactive constraints have positive slack and boundary values are not touched. This contradicts extremality. Uniform charge \(1/2\) is therefore a sharp constant on any nonempty graph and a lower bound of \(1/2\) is individually forced on every vertex with a loop.

The finite assertion is about coefficient censorship, **not** that the omitted arithmetic sum is small. It applies also to a graph specified by finitely many intervals; for a finite weighted optimisation on those intervals the variables are constant per interval, with loops if two medium parts in the interval can form a forbidden pair.
