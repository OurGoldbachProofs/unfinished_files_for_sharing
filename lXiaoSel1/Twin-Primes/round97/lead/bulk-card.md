# R97j-k · A finite integer-partition test for the continuum algebra

Companion to [volterra.md](volterra.md) and [bulk.md](bulk.md). This is an exact **lattice analogue**, not a discretization estimate, a prime argument or an independent proof of passage to the limit. It checks the orientation of the slack, the normalization of the unordered slices, repeated parts, the square and the coloring step.

## 1. Two discrete identities

Write \(z_\lambda=\prod_{r\ge1}r^{b_r}b_r!\) for the multiplicities \(b_r\) of the parts of an integer partition. Use \(\Delta_\lambda f(\ell)\) as in R97k §2, treating equal parts as different slots. Set
\[
 M_n(q,f)=\sum_{\lambda\vdash n}q^{\#\lambda}|\Delta_\lambda f(0)|^2/z_\lambda,\quad
 M_0(q,f)=|f(0)|^2 .
\]
With \(\nabla f(j)=f(j)-f(j+1)\), for every \(n\ge1\) we have
\[
 M_n(1,f)=\sum_{\ell=0}^{n-1}|\nabla f(\ell)|^2,\qquad
 M_n(1+q,f)=M_n(q,f)+
       \sum_{m=0}^{n-1}\sum_{\ell=0}^{n-m-1} M_m(q,\nabla f(\ell+\cdot)).
\]
For the first identity polarize on the geometric sequences \(u^j,v^j\). The partition generating function is
\[
 \exp\sum_{r\ge1} x^r(1-u^r)(1-v^r)/r
  =\frac{(1-xu)(1-xv)}{(1-x)(1-xuv)}
  =1+\frac{x(1-u)(1-v)}{(1-x)(1-xuv)} .
\]
Compare coefficients, then span sequences on \([0,n]\) by Vandermonde interpolation. For the second identity color each slot with intensity 1 or q. Splitting \(b_r!\) pays the binomial multiplicity. The slots of the first color either sum to zero (the initial term), or use the first identity on the difference by all the slots of the second color.

## 2. Variable slack and all orders

In a world of total size \(2D\), assign part r the exponent \(r/(2D)\). For \(1\le n<D\), use the exact recursion R97j (4) on every partition of n: initial values \(g_1(r)=r(2D-r)/D^2,\ g_2(r,s)=2rs/D^2\), higher initial values zero. For each nonempty proper subset of sum m the remaining parts use
\(f_{D-m}(j)=(1-4j/(D-m))_+\) in their squared difference. Write \(a_\lambda\) for the resulting coefficient,
\(A_i(n)=\sum_{\lambda\vdash n,\#\lambda=i} a_\lambda/z_\lambda\),
\(K_j(s;U)=\sum_{\lambda\vdash s,\#\lambda=j}|\Delta_\lambda f_U(0)|^2/z_\lambda\).
Splitting the multiplicities gives
\[
 A_i(n)=\phi_i(n)-\sum_{0<m<n}\sum_{0<j<i} A_{i-j}(m)K_j(n-m;D-m),\quad
 (\phi_1,\phi_2,\phi_3,\dots)=D^{-2}(2D-n,n-1,0,\dots).
\]
Thus \(A(n)=\sum_i A_i(n)\) satisfies
\[
 A(n)=\frac{2D-1}{D^2}-\sum_{0<m<n} A(m)\widehat K(n-m;D-m),\qquad
 \widehat K(s;U)=\frac{16\min(s,\lfloor U/4\rfloor)+(U\bmod4)^2 1_{s>\lfloor U/4\rfloor}}{U^2}.
\]
The boundary interval in the last formula must be squared **after** shortening.

## 3. Receipt

Run **py -3 -B bulk97.py** in this directory. File SHA-256 7084B8F4730151A31B33C89110EBAA1265C7443F3CB91AFCA3AFC1F77C5844DF. Python standard library; assertions must remain enabled. Results at \(N=17,\ D=18,35\):
* 68 energy and two-color comparisons at \(q=1/3\); 595 all-order ramp checks; 2,422 partition rows; 306 order equations.
* \(A(17)=0\) at D=18 and \(-7410362241818435630672165264639/2041432149717165564884837812500000\) at D=35.
* The strict rational certificates used in R97k give \(1088/1089<1,\ 128/147<1,\ 2/7+2/(3\cdot 7^3)-41/150-1/80=751/411600>0\).
* Digest over the color and order fractions: 546fc10ff0c426076336919ccf52cf982fc1b0e6774bfb4e9bd9cca836bd3e7d.

R97k §5 clarification: in the complementary-largest-prime case it is the **exponent** \(y_{\max}\) that is at most one. Insert \(1/y_{\max}\ge1\) to majorize the missing factor, then account for the largest restriction. No reciprocal is bounded above by one there.
