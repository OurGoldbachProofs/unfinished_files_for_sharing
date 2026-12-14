# R92a · Adaptive products of several label masks: the hypergeometric fourth trace

**Result and limit.** For a fixed number \(r\ge2\) of slants, allow *all* per-label coefficients to change with the displacement and, from the third slant on, even the lists. Outside \(\le p^{1/2+\epsilon}\) exceptional displacements the **product** is small in operator norm. The proof does not require a prime divisor of \(p-1\) of any particular size, small doubling, or small Wiener norms. Its new input here is the exact Mellin transform of a multiple derivative of normalized Gauss sums and the single exposed singularity of one tensor factor. [R91a](../../round91/literature/moving-mask.md) still gives fewer exceptional displacements for arbitrary **fixed** edge weights, [R91b](../../round91/literature/direction.md) gives all displacements for pairs passing its direction test. Neither this result nor the sources imply anything decisive about a given exceptional displacement. Paper draft, not a priority claim.

## 1. Counting norms and statement

Let \(p\) be an odd prime, \(m=p-1,\ \Gamma=\mathbb Z/m,\ G=\mathbb F_p^\times,\ N=\sqrt p\), with \(\chi\) a generator of the multiplicative characters. Set
\[
 g(x)=p^{-1/2}\sum_{a\in G}e_p(a)\chi^x(a),\qquad
 \widehat f(z)=m^{-1}\sum_{x\in\Gamma}f(x)\chi^{-x}(z).
\]
For fixed \(r\ge2,\ 0<\epsilon<1/4\), there is a \(\kappa>0\) such that the following holds for all large p. Choose forms \(s_j(i,b)=A_j i+B_j b\) satisfying
\[
 \max_j\max_{t=A_j,B_j,A_j+B_j}\gcd(t,m)\le p^\kappa,\quad
 \gcd(A_1 B_2-A_2 B_1,m)\le p^\kappa .
\]
Choose fixed \(S_1,S_2\subset\Gamma\) of size \(\le Np^\kappa\). Apart from at most \(Np^\epsilon\) values of \(\rho\in\Gamma\),
\[
 \boxed{\displaystyle
   \sup_{w_1,\ldots,w_r}
   \left\|\left(\frac{\sqrt p}{m}\,g(i-b+\rho)
               \prod_{j=1}^r w_j(s_j(i,b))\right)_{b,i}\right\|_{\rm op}
                    \le p^{-\kappa}.}                                    \tag{1}
\]
The supremum is over arbitrary functions of modulus \(\le1\), the first two supported in \(S_1,S_2\) respectively, all others with arbitrary support of size \(\le Np^\kappa\). The vectors are also optimized for each \(\rho\). Arbitrary *edge* phases would make (1) false. The forms must be fixed before counting the exceptions.

One can remove the determinant condition and the fixed \(S_1,S_2\) if the two axis sets \(I,J\) are themselves fixed in advance, \(|I|,|J|\le Np^{12\kappa}\), and one restricts to \(i\in I,b\in J\). In this version **every** list can be chosen afterwards.

## 2. Multiple derivative and one exposed singularity

Write \(\Delta_h f(x)=f(x)\overline{f(x+h)}\). For a tuple \(\mathbf h=(h_1,\ldots,h_r)\) put \(P=\Delta_{h_1}\cdots\Delta_{h_r}g\). Suppose all its subset sums are distinct modulo m (actually only the even and odd lists need be disjoint). Set \(d=2^{r-1}\). Form the two lists of characters \(\mathcal A=(\chi^{\sum_{j\in U}h_j}:|U|\text{ even})\), \(\mathcal B\) analogously for odd. By expanding every Gauss sum,
\[
 \widehat P(z)=p^{-d}\!\!\!\!
       \sum_{\substack{x_1,\ldots,x_d,y_1,\ldots,y_d\in G\\
                        \prod x_i=z\prod y_i}}
        e_p\!\left(\sum x_i-\sum y_i\right)
             \prod_i\mathcal A_i(x_i)\overline{\mathcal B_i(y_i)}
         =-p^{-1/2}F(z).                                                  \tag{2}
\]
Here \(F=p^{-(2d-1)/2}\operatorname{Hyp}(e_p;\mathcal A;\mathcal B)\) **with** Katz's trace sign \((-1)^{2d-1}=-1\). This identity keeps \(g(0)=-p^{-1/2}\); no exception at the trivial character is necessary.

The geometric input is [Katz, *Another Look at the Dwork Family*, §4, pp.9–10](https://web.math.princeton.edu/~nmk/dworkfam64.pdf#page=9), recalling *Exponential Sums and Differential Equations*, ch.8. Here the common character order bound can be taken to be \(p-1\), and the two lists are disjoint. Thus the trace in (2) after the constant field normalization has a geometrically irreducible sheaf, of rank d, pure of weight zero on the lisse open, tame at \(0,1,\infty\), lisse elsewhere. **At 1 there is a genuine tame pseudoreflection, even if its determinant is one.** We need no assertion of full classical monodromy or of a trivial projective automorphism group.

For \(u,v\in G\) define
\[
 B(u,v)=\sum_{z\in G} F(z)\overline{F(uz)}F(uvz)\overline{F(vz)}.
\]
We claim
\[
 |B(u,v)|\ll_r\begin{cases}
 \sqrt p &\text{if some multiplier in }(1,u,uv,v)\text{ occurs once},\\
 p &\text{otherwise}.
 \end{cases}                                                              \tag{3}
\]
Indeed work on the common lisse open, using duals for conjugations. At the inverse of the unique multiplier, all the other factors are unramified. If the geometric tensor representation had a nonzero trivial quotient, the unique factor would admit a nonzero map into the dual of the tensor of all the others. This map is injective by geometric irreducibility (unchanged on further restricting the lisse open, by surjectivity on geometric fundamental groups). But its image must be unramified at the indicated point, a contradiction. Thus the geometric coinvariants vanish, equivalently there is no compactly supported degree-two term. Apply [Fouvry–Kowalski–Michel, *A study in sums of products*, Proposition 1.1, p.3, proof pp.28–29](https://arxiv.org/pdf/1405.2293#page=3) with constant extra sheaf. The rank and number of punctures are bounded in terms of r alone and the sheaves are tame; at the at most four removed nonzero points the traces are bounded by d. This proves (3); the remaining case uses the trivial bound. Only \(u=1\), \(v=1\), or \(u=v=-1\) can have no unique multiplier.

## 3. A fourth-trace bound with no doubling assumption

For arbitrary \(I,J\subset\Gamma\) let \(M_\rho\) have entries \(p^{-1/2}P(i-b+\rho)\) restricted to \(i\in I,\ b\in J\). Then
\[
 \boxed{\displaystyle
 \mathbb E_\rho\|M_\rho\|_{S_4}^4\ll_r
       \frac{\sqrt p\,|I||J|}{m^2}
         +\frac{p\,|I||J|(|I|+|J|)}{m^3}.}                              \tag{4}
\]
Under the unitary map \(m^{-1/2}(\chi^i(z))_{z,i}\) the full uncut convolution is diagonal with multiplier \(-(m/p)\chi^\rho(z)F(z)\) by (2). The axis projections have entries \(U(w/z),V(w/z)\) respectively, where \(U=\widehat{1_I},V=\widehat{1_J}\). In the cyclic trace with successive factors (diagonal, I, dual diagonal, J) twice, averaging over \(\rho\) requires \(z_1z_3=z_2z_4\). Put the four indices equal to \(z,uz,uvz,vz\). Thus the left side equals
\[
                (m/p)^4\sum_{u,v\in G}|U(u)|^2|V(v)|^2B(u,v).
\]
Use (3), Parseval \(\sum|U|^2=|I|/m\) and \(\max|U|\le|I|/m\), and likewise V. For the isolated pair \((-1,-1)\) one can majorize by the entire row \(u=-1\). This proves (4). Notice that the two energies appear with no Wiener loss.

## 4. Retaining many shifts at each Cauchy step

Write \(\lambda_0=10,\ \lambda_{j+1}=4\lambda_j+64\) and \(C_r=\sum_{j=0}^r(4\lambda_j+84)\). Choose \(\kappa\) positive with \((C_r+4)\kappa<\epsilon\). In the first version of §1 the first two lists define at most \(p^{1+4\kappa}\) edges by the adjugate bound on the determinant; all degrees are at most \(Np^{2\kappa}\). Keep the columns and rows with respective degree \(\ge Np^{-8\kappa}\) as I,J, independent of \(\rho\). By Schur the loss in (1) is \(O(p^{-3\kappa})\), and \(|I|,|J|\le Np^{12\kappa}\). In the second version these sets are already given.

At a bad \(\rho\) take scalar unit vectors witnessing failure. Remove entries of modulus \(>p^{4\kappa}/\sqrt N\). Each side loses at most \(Np^{-8\kappa}\) coordinates, hence operator cost \(O(p^{-3\kappa})\) by the degree bound and Hilbert–Schmidt. Rescale each remaining vector by \(\sqrt N p^{-4\kappa}\) into a function bounded by 1. The resulting raw sum of \(g(i-b+\rho)\) times the r functions and the two axis functions has absolute value \(\ge N^2p^{-\lambda_0\kappa}\).

After j steps the sum has the form
\[
 T_j=\sum_{i,b} a(i)b_0(b)
        \prod_{\ell>j} w_\ell^{(j)}(s_\ell(i,b))
        \Delta_{h_1}\cdots\Delta_{h_j}g(i-b+\rho)
\]
where all functions still have modulus at most 1 and supports contained in their original sets. If \(|T_j|\ge N^2p^{-\lambda_j\kappa}\), apply Cauchy on \(s_{j+1}\), summing its squared fibres over the entire label group after taking out the weight. Then
\[
 |T_j|^2\le Np^\kappa\!
        \sum_{A_{j+1}d+B_{j+1}e=0}|T_{j+1}(d,e)|.
\]
This is the full expansion for the pairs \((i,b),(i+d,b+e)\); replace each other weight by itself times its translated conjugate, and put \(h_{j+1}=d-e\). In particular \(|T_{j+1}(d,e)|\le I_d J_e\) where \(I_d=|I\cap(I-d)|,\ J_e=|J\cap(J-e)|\).

Put \(\theta_j=2\lambda_j+32\). Retain only pairs with \(I_d,J_e\ge Np^{-\theta_j\kappa}\); a **fixed pool** independent of \(\rho\) and all optimizers. The discarded cost in \(\sum|T_{j+1}|\) is at most \(2Np^{-\theta_j\kappa}p^\kappa (Np^{12\kappa})^2=2N^3p^{-(2\lambda_j+7)\kappa}\), using \(\sum J_e=|J|^2\) and its counterpart. The pool has size \(\le Np^{(2\lambda_j+57)\kappa}\) by \(\sum I_d=|I|^2\) and the gcd. Its children below \(N^2p^{-\lambda_{j+1}\kappa}\) cost at most \(N^3p^{-(2\lambda_j+7)\kappa}\). Since the original sum is at least \(N^3p^{-(2\lambda_j+1)\kappa}\) and each child is bounded by \(N^2p^{24\kappa}\), there remain at least \(Np^{-(2\lambda_j+27)\kappa}\) successful children **even after** removing the at most \(3^j p^\kappa\) pairs for which \(d-e\) is a signed subset sum of the previous increments. Indeed each prescribed \(d-e\) has at most \(\gcd(A_{j+1}+B_{j+1},m)\) lifts on this line. This exclusion enforces the disjointness required in (2).

If there are M bad shifts, pigeonhole one tuple of r pool choices successful at no fewer than \(Mp^{-\sum_{j<r}(4\lambda_j+84)\kappa}\) shifts. At each such shift the last two axis functions have 2-norm product \(\le Np^{12\kappa}\); the successful last sum therefore forces
\(\|M_\rho\|_{S_4}\ge\|M_\rho\|_{\rm op}\ge p^{-(\lambda_r+12)\kappa}\).
But (4) gives \(\sum_\rho\|M_\rho\|_{S_4}^4\ll_r Np^{36\kappa}\); at most \(O_r(Np^{(4\lambda_r+84)\kappa})\) shifts qualify. Thus
\[
                            M\ll_r Np^{C_r\kappa},
\]
proving (1).

## 5. Use and counterlimits

* For the unshifted kernel and a fixed first list, translate just the second list by \(\tau\). In each coset of \(\Delta\Gamma\), \(\Delta=A_1B_2-A_2B_1\), vary \((i,b)\) by \((B_1 t,-A_1 t)\) to absorb that shift with one fixed residual representative. The kernel shift changes by \((A_1+B_1)t\). There are at most \(p^\kappa\) cosets and \(p^\kappa\) lifts of each bad kernel shift, so the count stays \(\le Np^\epsilon\). The other lists may be reselected at will. Replacing \(e_p(x)\) by \(e_p(cx)\), \(c\ne0\), changes only separate unit phases.
* If \(I,J\) are cosets of the **same subgroup** K of order \(n\in[Np^{-\kappa},Np^\kappa]\), the bad set for the fixed-axis version is K-periodic (translate i and reselect all weights). Thus at most \(p^{(C_r+2)\kappa}\) difference cosets are exceptional for large p. Equivalently, on translations of one such coset only that many differences could support a large operator. A more intrinsic estimate follows by using \(I=J=K\) in the Fourier calculation: \(\mathbb E_{\rho\bmod K}\|g(\rho+\cdot)\|_{U^{r+2}(K)}^{2^{r+2}}\ll_r p^{-1/2+2\kappa}\). Indeed use normalized averages in the Gowers norms. For independent \(h_j\in K\) the subset collision probability is \(O_r(1/n)\); for the others the normalized fourth Fourier moment on K is \((\sqrt p/n)^4\|M_\rho\|_{S_4}^4\) by convolution on K. Equation (4) gives the displayed bound.
* For a first-hit union of a **fixed** number of lists, one can use [R90](../../round90/lead/bare.md) on the parents, and (1) on every higher product in the ordinary ordered expansion. This requires the given displacement to pass every test used, with a transverse first pair for each product. One still pays only \(O_r(1)\) terms. With the hypotheses of R90 §2 for the actual integrated scalar and at the same eligible primes this costs \(o(X)\) in the log-weighted normalization, \(o(H)\) in the unweighted one, \(H=\mathfrak S_2 X/\log^2 X\). This covers neither an arbitrary selection made inside the exceptional set nor a prescribed union with no verification of the displacement. It does not reduce the unbounded complementary contribution or prove a twin-prime lower bound.
* The counting threshold \(Np^\epsilon\) is **larger** than one natural list of size N. It cannot replace R91a's sub-list threshold. The improvement here is the number of independently changing label functions, not a saving on every list-size test.

Finite verification: see multifold_check.py. It checks the Mellin signs, the removed diagonal of no unique multiplier, the full fourth-trace identity before applying (3), and the coset normalization. It is not a verification of the geometric input or the asymptotic saving.
