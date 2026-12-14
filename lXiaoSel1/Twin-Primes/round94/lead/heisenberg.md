# R94c-I · Cancelling the class-two obstruction on four additive lines

**Paper lemma; not a priority claim.** Let \(k=\overline{\mathbb F}_p\), let \(a\in k\setminus\{0,1\}\), and set
\[
 (\ell_1,\ell_2,\ell_3,\ell_4)=(x,y,x+y,x+ay).
\]
Use [R94a §2](carry.md) notation: \(\mathcal G=G_{k(x,y)}\), \(G_i=G_{k(\ell_i)}\), with restrictions \(g\mapsto g_i\), and \([F]\) the geometric Artin–Schreier character for \(F\in k(x,y)\). Work with continuous finite-dimensional representations defined over finite auxiliary-adic extensions, auxiliary prime different from p. Fix \(e:\mathbb F_p\to\overline{\mathbb Q}_\ell^\times\) a nontrivial additive character to read off p-th roots of unity. We use additive notation for products of characters.

**Claim.** The following conditions are equivalent:

* For some representations \(E_i\) of \(G_i,\ i=1,3,4\), the tensor \([F]\otimes E_1\otimes E_3\otimes E_4\) has nonzero coinvariants under \(\mathcal N=G_{\overline{k(y)}(x)}\).
* For finite p-primary characters \(\alpha_i\) on the four individual fields,
\[
                    [F]=\sum_i\alpha_i(\ell_i).                         \tag{1}
\]

The converse is immediate by choosing the inverse characters. The point of necessity is that three simultaneous lifts killing three other projections need not exist. Pairwise surjectivity alone gives class two, not commutativity. We will remove the commutator forms simultaneously; they need not separately vanish.

## 1. Reduction to alternating forms

As in R94a §2 the surviving quotient is a representation of \(G_2\), so adjoining its dual gives a nonzero \(\mathcal G\)-invariant functional on the full tensor including \([F]\). Every pair of restrictions \(\mathcal G\to G_i\times G_j\) is onto, by independence of the two linear coordinates and the integral-product argument there.

Fix i. Lift any three elements of \(G_i\) to \(\mathcal G\), with the first lift trivial on the first other projection, the second on the second other projection and the third on the last. The word \([[g,h],r]\), with \([g,h]=ghg^{-1}h^{-1}\), is then trivial on all other projections and on \([F]\). Hence the functional factors through coinvariants of each \(E_i\) by the closed third lower central subgroup. Pass to irreducible constituents \(R_i\) for which
\[
                         [F]\otimes\bigotimes_i R_i
\]
has a trivial constituent on \(\mathcal G\). This only uses exactness of tensor product and finite filtrations, not semisimplicity on restriction.

On \(R_i\) every commutator is central, so acts by a scalar \(\beta_i(g,h)\) by Schur's lemma. This is an alternating bicharacter of \(G_i\), continuous and of exponent dividing the dimension (take determinants). On the tensor those scalars must multiply to one:
\[
              \prod_i\beta_i(g_i,h_i)=1\qquad(g,h\in\mathcal G).          \tag{2}
\]
Fix any \(g_i\) and lift it to g with one *other* coordinate trivial. The other three terms including i give a relation between finite characters on three additive lines, as h varies. Each character in that relation is \([ct]\) in its own coordinate t. Indeed rescale those three coordinates to \(u,v,u+v\) and use the restriction argument at the start of [R94a §3](carry.md): after finite ramification disappears, the common character is additive, killed by p, and its reduced Artin–Schreier polynomial is linear. That argument does not require that the three characters already have p-power order.

Only finitely many such linear characters occur: a continuous map from the compact product to a finite discrete group factors through a finite quotient in each variable (use finitely many open coset rectangles). Choose a common finite-dimensional \(\mathbb F_p\)-space \(W\subset k\) of coefficients, stable under \(A:b\mapsto ab\), by taking their span over \(\mathbb F_p(a)\). For a variable t write
\[
      \delta_t:G_{k(t)}\to W^*,\qquad e(\delta_t(g)(b))=[bt] (g).
\]
These maps are onto: otherwise a nonzero linear polynomial bt would be Artin–Schreier trivial, impossible at its simple pole. Each \(\beta_i\) factors in both arguments through this map by alternation. Thus it is \(e(B_i(\delta g,\delta h))\) for an alternating form \(B_i\in W\otimes_{\mathbb F_p}W\), including zero diagonal in characteristic two.

## 2. A simultaneous choice of bilinear lifts

Put
\[
 L_1b=(b,0),\quad L_2b=(0,b),\quad L_3b=(b,b),\quad L_4b=(b,Ab).
\]
Then \(\delta_{\ell_i}(g_i)=L_i^*(\delta_x(g_1),\delta_y(g_2))\) by linearity of the Artin–Schreier equation. Pairwise surjectivity on x and y and (2) imply
\[
                    \sum_i(L_i\otimes L_i)B_i=0.                       \tag{3}
\]
We need tensors \(T_i\) satisfying the **two** identities
\[
   T_i-T_i^{\mathsf t}=B_i,\qquad \sum_i(L_i\otimes L_i)T_i=0.           \tag{4}
\]
For odd p take \(B_i/2\). For \(p=2\), writing \(B=B_4\), the four blocks of (3) read
\[
 B_3=-(1\otimes A)B=-(A\otimes1)B,\qquad
 B_1=-B_3-B,\qquad B_2=-B_3-(A\otimes A)B.
\]
Over k, A is diagonalizable since a belongs to a finite separable extension. The tensor B has components only in equal-eigenvalue blocks. In an eigenbasis lift its alternating matrix by keeping just its strict upper triangle, including nothing across unequal eigenvalues. This solves \(T-T^{\mathsf t}=B,\ (1\otimes A)T=(A\otimes1)T\). This linear system over \(\mathbb F_p\) has a solution over \(\mathbb F_p\) since it has one over k. Use that solution for \(T_4\) and the displayed formulas with T in place of B for the rest. Transposition preserves the balance relation, giving (4).

## 3. Actual cochains, not a formal subtraction of phases

Choose \(\mathbb F_p\)-linear solutions \(U_b(t)\) in the variable b to \(U_b(t)^p-U_b(t)=bt\) for \(t=x,y\) in the common overfield. For \(t=\ell_i\) use
\[
        U_b(\ell_i)=U_{(L_i b)_1}(x)+U_{(L_i b)_2}(y).
\]
They do belong to the corresponding separable closures since they solve the displayed equations. In each such closure choose
\[
       Z_{bc}(t)^p-Z_{bc}(t)=U_c(t)\,bt
\]
bilinearly on W by choosing solutions on a basis. Define for \(g\in G_{k(t)}\)
\[
 \gamma_{bc}(g)=gZ_{bc}(t)-Z_{bc}(t)-\delta_t(g)(c)\,U_b(t)
                       \ \in\mathbb F_p .
\]
Here the sign convention is \(\delta_t(g)(c)=gU_c(t)-U_c(t)\). Subtracting the p-th powers verifies the indicated range; evaluating on \(gh\) gives
\[
       \gamma_{bc}(gh)=\gamma_{bc}(g)+\gamma_{bc}(h)
                      +\delta_t(g)(b)\delta_t(h)(c).
\]
Contract against \(T_i\), i.e. \(b\otimes c\mapsto Z_{bc},\gamma_{bc}\), to obtain \(Z_i,\gamma_i\). Equation (4) implies
\[
          \sum_i Z_i\in\mathbb F_p,\qquad \sum_i\gamma_i(g_i)=0.          \tag{5}
\]
Indeed the sum of the right sides of the equations for \(Z_i^p-Z_i\) is zero upon applying the two linear maps \((b_1,b_2)\mapsto b_1x+b_2y\) and \((c_1,c_2)\mapsto U_{c_1}(x)+U_{c_2}(y)\) to the two tensor slots in (4). The subtracted terms in the cochains likewise sum to zero by applying the maps \(U\) and \((\delta_x,\delta_y)\).

Define \(H_i\) on the finite basis \(e_v,\ v\in W^*\), by
\[
       H_i(g)e_v=e\big(\gamma_i(g)+T_i(\delta_t(g),v)\big)
                       e_{v+\delta_t(g)} .
\]
The multiplication formula for the cochain makes this a representation. Comparing \(gh\) and \(hg\) shows that its commutator is exactly \(\beta_i(g,h)\). Thus \(R_i\otimes H_i^\vee\) is abelian, whereas the global tensor of all \(H_i\) factors through \((\delta_x,\delta_y)\) by (5). In particular its global constituents are **linear** Artin–Schreier characters in x and y.

## 4. Return to one-dimensional characters

Tensor the trivial constituent from §1 with \(\bigotimes H_i^\vee\). At least one of its linear characters is a constituent of
\[
                   [F]\otimes\bigotimes_i(R_i\otimes H_i^\vee).
\]
Each parenthesized factor may now be triangularized. Consequently \([F]\) is a sum of four one-variable characters after absorbing the linear characters of x and y. Project onto the p-primary roots in a finite auxiliary-adic extension as in R94a §2 to get (1). All constructions used only finitely many algebraic coefficient choices.

This argument proves a structural statement, **not** yet a bound from the necessary condition alone. The companion [four-line test](four-lines.md) computes (1) and descends the exceptional phases. Beyond four directions the initial commutator word would permit higher nilpotence class; we have not eliminated that possibility here.
