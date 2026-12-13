# LP · How many slices recover independent three-way local factors?

## 1. Problem and result

Fix integers \(1\le m\le n\). There are at most n independent random pairs. Pair j has possible values
\[
        (h_j,h_j),\qquad (1,h_j),\qquad(1,1)
\]
with respective probabilities \(a_j,b_j,c_j>0\) summing to one. The \(h_j>1\) are real and any value occurs at most m times. Multiply the first and second components separately, including unknown positive constants A and B respectively, to obtain \(U,V\); empty products are allowed. Given these means, draw two independent Poisson counts Z and T. Write \((x)_k=x(x-1)\cdots(x-k+1)\), \((x)_0=1\).

Show that the rectangular table
\[
       \mathbb E (Z)_k(T)_l,\qquad
                 0\le k<2^{n+1}, \qquad 0\le l\le m                  \tag{1}
\]
determines all parameters, including the number of pairs, up to permutation. For \(m\le3\) show that the final slice \(l=m\) cannot be dropped, even if all k are allowed and A=B=1 are known.

This is a finite identification result. It does not assert that the estimates needed for numerical recovery are stable.

## 2. Recover the tilted transforms

For each l the table gives the moments of the positive measure \(\mu_l\) on possible values of U that assigns a point u the mass \(\mathbb E[V^l1_{U=u}]\). Indeed a Poisson variable has factorial moments equal to the corresponding powers of its mean. Each measure has at most \(2^n\) atoms, even if many products of the \(h_j\) coincide. If two candidates agree on the given table, the signed difference at l is supported on at most \(2^{n+1}\) points. Lagrange interpolation at these points gives the mass at each from (1), hence the measures agree.

Consequently the entire functions
\[
     f_l(s)=\int u^s\,d\mu_l(u)
       = A^s B^l \prod_j a_j h_j^l
                 \left(h_j^s + x_j + y_j h_j^{-l}\right),
       \quad x_j=b_j/a_j,\quad y_j=c_j/a_j                          \tag{2}
\]
are determined. Powers use the real logarithm of a positive base. If desired the atoms can first be retrieved directly: the first singular Hankel matrix of moments indexed \(0,\ldots,r\) has a kernel polynomial of degree r vanishing on the r atoms, by positivity. At \(r=2^n\) there might be no moment of order \(2r\) in (1); instead, after nonsingularity through \(r-1\) forces exactly r atoms, solve for a monic polynomial of degree r orthogonal to the lower powers using moments through \(2r-1\). Testing with the Lagrange polynomials again forces it to vanish on the support.

## 3. Recover the factors

If the product is empty the functions have no zero. Otherwise, let h be the largest base and r its multiplicity. In each function the first positive imaginary height of any zero is
\[
                         \frac{\pi}{\log h}.
\]
Indeed each factor in (2) vanishes when the real part equals
\(\log(x_j+y_j h_j^{-l})/\log h_j\)
and the imaginary part is an odd multiple of \(\pi/\log h_j\); each such zero is simple in that factor. Smaller bases cannot contribute at the first height. Thus the first height gives h and the zeros there, with multiplicities, give r and the multisets
\[
                   \{\,x_j+y_j h^{-l}:h_j=h\,\}
                         \quad(0\le l\le m).                         \tag{3}
\]
There is no need to match the zeros by their left-to-right order across slices.

Consider the polynomial in two variables
\[
              C(X,Y)=\prod_{h_j=h}(X-x_j-y_jY).
\]
From (3) its coefficients as a polynomial in X are known at \(m+1\) distinct Y values. They have degree at most \(r\le m\) in Y, so they are determined. Factorization uniquely recovers the multiset of \((x_j,y_j)\): evaluating at \(X=x_1+y_1Y\) forces an identical factor in any proposed second list, by the absence of zero divisors, and then one cancels. The probabilities now follow from \(a_j=1/(1+x_j+y_j)\). Divide out all recovered factors in (2), leaving the same problem on a shorter list. This induction identifies the whole list, and finally \(f_0(1), f_1(0)\) after division give A and B. No independence of the logarithms was used. The local ratios in our application already satisfy \((6/5)(10/9)=4/3\).

## 4. Small sharp obstructions

Take all m bases equal to 2 and write \(v_l=x+2^{-l}y\). For a given pair \(v_0>v_1>v_0/2>0\), \(x=2v_1-v_0,\ y=2(v_0-v_1)\) are positive and yield a valid probability triple. Two lists of such pairs are indistinguishable on slices \(0,\dots,m-1\) whenever the **multisets** of \(v_l\) agree for those l: the product of the \(a_j\)'s is fixed by the multiset at 0. Then (2) agrees for every s.

* \(m=1\): keep \(v_0=5\) and choose \(v_1=4\) or \(9/2\).
* \(m=2\): take the two values \(v_0=5,51/10\); pair them in either order with \(v_1=4,41/10\).
* \(m=3\): index by \(i=0,1,2\) and put
\[
       v_{0,i}=5+i/10,\qquad v_{1,i}=4+\sigma(i)/30
\]
where \(\sigma\) swaps either 0 and 1 or 1 and 2. Then
\(v_{2,i}=(3v_{1,i}-v_{0,i})/2=7/2+(\sigma(i)-i)/20\)
has the same multiset in both cases, since the displacements are \(-1,0,1\). The pairs are genuinely different because \(v_0\) determines i.

All these examples obey strict positivity. They prove sharpness **in number of consecutive slices starting at zero** for \(m\le3\); no other optimality is asserted.
