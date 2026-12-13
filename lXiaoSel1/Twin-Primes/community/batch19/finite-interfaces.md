# BV2 · How much information can survive every two-coordinate erasure?

## 1. Question

Work on any product of m finite uniform spaces, \(m\ge3\). Let \(\nu\) be uniform on a nonempty subset of the product. Write \(f\) for its density relative to product-uniform measure, and \(P_S f\) for the density after erasing the coordinates in S, that is, averaging them out. The hypotheses are
\[
      P_S f=1\quad(|S|=3),\qquad
      \mathbb E(P_{\{i\}}f-1)^2\le1\quad(1\le i\le m).
\]
For any pair let \(d_{ij}=\tfrac12\mathbb E|P_{\{i,j\}}f-1|\), the TV distance of the erased law from uniform on what remains.

1. Show that the mean of \(d_{ij}\) over the partners of any one pivot i is at most \(1/(2\sqrt{m-1})\). Give the equality conditions in terms of the erased densities and show the value is **attained** for \(m-1=4^r,\ r\ge1\), already by a subset of density one half.
2. Can there be a sequence, \(m\to\infty\), with
\[
                    \liminf\sqrt{2\pi m}\min_{i<j}d_{ij}\ \ge 1?
\]
Here the minimum is over **all pairs at once**, there is still only one subset per product, and the coordinate alphabets may grow. Size and shape of the subset in this second part are unrestricted. We do not ask for the best possible constant there.

These are questions about honest probability measures, unlike the earlier [unrestricted square budgets](../batch16/finite-interfaces.md). An assignment of orthogonal masses need not be a nonnegative density, let alone uniform on a set.

## 2. Equality for one pivot

Fix i. The functions \(g_j=P_{\{i,j\}}f-1\), \(j\ne i\), are pairwise orthogonal: averaging \(g_k\) over j gives zero if \(j\ne i,k\). They are the respective projections of \(g=P_{\{i\}}f-1\). Consequently
\[
    \left(2\sum_{j\ne i}d_{ij}\right)^2
       \le(m-1)\sum_{j\ne i}\mathbb E g_j^2
       \le(m-1)\mathbb E g^2\le m-1.
\]
For feasible data, equality holds exactly when \(g=\sum_{j\ne i}g_j\) and all \(|g_j|\) are identically \(1/\sqrt{m-1}\). Indeed the first inequality is Cauchy over the product of the space and the uniform partner index. These conditions also force the variance bound at the pivot to be tight.

Put \(N=m-1=4^r\) and \(V=\mathbb F_2^r\times\mathbb F_2^r\). Use one free pivot coordinate and N independent uniform V-coordinates \(X_j\) indexed by \(j\in V\). Write \(q(a,b)=a\cdot b\), and take the ordinary full dot product on V in
\[
      s_j=(-1)^{\,q(j)+\sum_{k\in V}(k+j)\cdot X_k},\qquad
      f=1+N^{-1/2}\sum_{j\in V}s_j .
\]
Each \(s_j\) omits exactly j among the N coordinates and is balanced in every other such coordinate. If \(\sum X_k=(u,v)\), summing the signs gives, up to a common sign,
\[
                \sum_{a,b}(-1)^{a\cdot b+a\cdot u+b\cdot v}
                            =2^r(-1)^{u\cdot v}.
\]
Hence f is zero or two with mean one, so it is of the required subset form. Every pair not containing the pivot gives uniform density, hence so does every triple. The one-position densities are f for the pivot and \(1+s_j/\sqrt N\) for the other positions, also the densities after erasing the pivot together with j. This proves attainment. This example by itself gives **zero** for the all-pairs minimum.

## 3. Every pair simultaneously

Take m equal to a prime q tending to infinity. Start with independent uniform \(X_t\in\mathbb F_q\) at the q positions, and set
\[
        (A,B,C)=\sum_{t\in\mathbb F_q} X_t(1,t,t^2).
\]
Any three of the directions form a basis, so the triple is uniform even if only three coordinates are averaged over. Choose a random table \(Z(a,b)\) of independent uniform field elements and take \(f_0=q\,1_{\{C=Z(A,B)\}}\). For every choice of table this is a mean-one density with uniform triple erasures.

**Line averages.** Fix t. On each of the q base lines \(b-ta=c\), the q values \(Z(a,ta+c)-t^2a\) are independent uniform bins. The density after erasing t, at a uniformly selected line parallel to \((1,t,t^2)\), is the occupancy of one of these bins. Each of the \(q^2\) lines has the same weight since the syndrome \((A,B,C)\) is uniform. Thus
\[
    \mathbb E_X(P_{\{t\}}f_0-1)^2=\frac{2}{q^2}\,B_t,
\]
where \(B_t\) is the total number of unordered pairs in the same bin, summed over base lines. Among the \(q\binom q2\) comparisons, each collision has probability \(1/q\) and any two different comparisons are independent (also when they share one draw). The displayed variance under X, regarded as a random variable in Z, has mean \(1-1/q\) and variance \(2(q-1)^2/q^4\). By Chebyshev and a union bound, with probability tending to one all q such variances are at most \(1+u\), where \(u=1/\lfloor q^{1/4}\rfloor\).

**Plane averages.** For \(s\ne t\), the q parallel planes are given by \(C-(s+t)B+stA=c\). They see the occupancies \(N_c\) of \(q^2\) independent balls in q bins, since \(Z(a,b)-(s+t)b+sta\) is uniform independently over all base points. The density on a plane is \(N_c/q\). Therefore
\[
 d^0_{st}=\frac1{2q^2}\sum_c|N_c-q|,
 \qquad \mathbb E_Z d^0_{st}
    =\frac1{2q}\mathbb E|N_0-q|
    =(1-1/q)\Pr(N_0=q)\sim (2\pi q)^{-1/2}.
\]
For the identity, writing \(Y\) for the binomial with one trial removed and \(p=1/q\), the positive deviation is \(q(\Pr(Y\ge q)-\Pr(N_0\ge q+1))=q(1-p)\Pr(Y=q)\). Also \(\Pr(Y=q)=\Pr(N_0=q)\), and Stirling gives the asymptotic. Changing one table entry changes \(d^0_{st}\) by at most \(q^{-2}\). Exposing the \(q^2\) entries in order, the conditional-expectation increments have conditional range of that length. The bounded-difference inequality gives lower-tail probability at most \(e^{-2\sqrt q}\) at deviation \(q^{-3/4}\). Thus **all** pairs are within the required lower error simultaneously, with probability tending to one. This is compatible with the line bounds, without any assumption of independence across directions.

**A single uniform subset.** Fix a successful table and set
\(F=1+(f_0-1)/(1+u)\). Its one-coordinate variance bounds are all at most 1, its triple erasures are uniform, and all the pair distances were multiplied by \(1/(1+u)=1-o(1)\). To realize these projections exactly with the required type of density, choose an integer R clearing the denominators of the two values of \(F/q\) in \([0,1]\). Enlarge each coordinate by an independent uniform value \(Y_j\) in \(\mathbb Z/R\mathbb Z\). Use the subset
\[
           \left\{\text{least residue of }\sum_j Y_j
                                 < R F(X)/q\right\}.
\]
Its density is \(1/q\). As soon as one coordinate is erased the auxiliary residue sum is uniform, even conditional on all X and the remaining Y's. The density of every nonempty erasure is consequently exactly the corresponding average of F. This proves the second assertion.

The resulting lower scale is a caution for [the arithmetic comparison](short-records.md): even positivity, exact equality on all three-coordinate tests and bounded single-coordinate second moments do not force a little-o improvement over the inverse square root of the number of slots. The subsets are not prime labels or counterexamples on the integers.
