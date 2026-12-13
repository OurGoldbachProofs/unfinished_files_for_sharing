# Which paired variance estimate follows on the prime cells?

This is an application, not another exercise. We use exactly [R48b conditional-cap §§1–2](../../round48/correlation/conditional-cap.md), including its spectral small-multiplier assumptions, and [LC2](finite-interfaces.md). Given the same inputs, a sufficient ratio there is
\[
                  n\ge K+1,\qquad n>2.82414(K-1).                  \tag{A}
\]
This improves \(20/7\) for that restricted method. It need not be competitive with approaches that use a stronger analytic theorem rather than the variance inputs.

## 1. Why the cross term has this sign

Use \(k=2/(5/8-2\eta),\ D=1/(1+\gamma),\ \mu=D/k\) from R48b. For a fixed index i, the outside data and classes, put \(f_j(p)=F_j(p)/k,\ z_j=\mathbb E_p f_j(p)\) for the four rectangles j. Pair entries in each **row**: entries 1,2 use exactly the same micro-prime sample p and two different macro classes, and the same holds for 3,4. No coupling between rows is required. Scores satisfy \(0\le f_j\le 4/k+o(1)\). An expectation with respect to p in a paired product always uses the **same** p. Let
\[
           \mathcal Q_h(f)=\sum_j f_j^2+2h(f_1 f_2+f_3 f_4)
\]
where h is the positive number in LC2 (2).

Take the negation of the positive-fraction conclusion in R48b §2 with threshold \(\lambda\). On all but a fraction \(\lambda\) of samples the coloring and rectangular prices there give
\[
    z_j\le x_j y_j+\epsilon,\qquad
    \mathbb E_p f_j(p)^2\le y_jz_j+O(\epsilon),\qquad
    \epsilon=4\lambda+1/(R_0-2)+o(1).
\]
Here \(x,y\) are exactly the fractions of LC2. In addition
\[
              \mathbb E_p f_1(p)f_2(p)+\mathbb E_p f_3(p)f_4(p)
                            =O(\lambda).
\]
Indeed at each p in a row one edge class is the wrong color. Multiply its score by the uniform upper bound for the other. The sum of the wrong-color averages in the two classes is at most \(4\lambda\) by R48b §2. This argument fails with independently resampled p's. Exceptional outside samples cost \(O(\lambda)\) after integration since the scores are uniformly bounded. Thus
\[
               \mathbb E\mathcal Q_h(f)
                    \le\mathbb E\sum_j y_jz_j+O(\epsilon+\lambda).      \tag{B}
\]

## 2. The projection is on uncut scores

For \((K-1)/n\le R'<1\) the ordinary orthogonal estimate in R48b applies to **both** the sum and the difference of the two macro scores in each row. To see the indexing explicitly, first fix the entire vector of micro classes; form the vector of the two macro tests on this same product space. For each K-set the two projected coordinates equal \((\mu,\mu)+o_{L^2}(1)\) by the assumed scalar bounds. Decompose the two coordinates by sets of nonconstant micro variables, keeping any additional coordinates and strata outside. The summed squared norm on components missing at least K indices is \(o(1)\) after centering and integration, by finite union over K-sets at fixed n. On the others the averaged survival fraction for \(\mathbb E_p\) is at most \((K-1)/n\). The two eigenvalues of the paired quadratic form are \(1\pm h\), both positive, so the same estimate applies to it. Average over the full vector of classes; the sum over the two rows at any i is twice the average over the active micro class. This gives
\[
       \mathbb E\mathcal Q_h(z)
            \le 4(1-R')(1+h)\mu^2 +R'\mathbb E\mathcal Q_h(f)+o(1).
\]
The centering coefficient is \(1+h\), **not** 1. No clipping preceded this step.

Set \(q_j=(z_j-\epsilon)_+\) off the exceptional set, and zero on it with any legal capacities. Boundedness gives \(O(\epsilon+\lambda)\) errors in the first, second and paired moments as well as in \(\mathbb E\sum y_jz_j\). As \(\mathbb E\sum z_j=4\mu+o(1)\), for every fixed \(C'\) this and (B) give
\[
 \mathbb E[Q+hP-R'M-C'S]
   \le 4(1-R')(1+h)\mu^2-4 C'\mu+O(\epsilon+\lambda).                  \tag{C}
\]
Under (A) use \(R'=1/2.82414<R\) and \(C'=C(1-R')/(1-R)\) from LC2. At \(\mu=5/16\) the right side without the error is strictly below the left by a uniform margin. Choose \(\eta\) sufficiently small, then \(\gamma\) sufficiently small retaining the spectral input, then \(R_0\) large, then \(\lambda>0\) small, then X large. This contradicts (C), proving (A) sufficient. In particular the conclusion keeps the same type of mixed vertices as R48b, not two prime hits at one input. Sharpness of (1) in LC2 is not sharpness of the n-to-K ratio for actual primes.

**Limit of the argument.** The active row and the active column may vary across samples. A given outside multiplier in a prescribed set could be absent from all good rows. In particular, forcing useful probabilities on products of many primes does not force anything on multiplier one. The [R49 extension](../../round49/repository/tensor-rows.md) changes the class of available analytic tests; its absolute rows are not derived merely from (B)–(C).
