# R51 · Most register sectors in the small-K problem are negligible

**Scope.** Paper refinement of [R50 few-tags](../../round50/repository/few-tags.md) in its fixed-K setting, with the altered tests below. The \(K=8,10\) consequences there do not use this note. Here \(K\ge2\) is fixed, \(0<r<1\), and the powers \(j,\vartheta,\kappa,b\) satisfy the strict size conditions in [R48 slope-net](../../round48/lead/slope-net.md), not necessarily its norm target. We retain the original spacing \(w_{i+1}\ge16w_i\), and \(\mathfrak f\) exceeds every fixed power of L. Source: [Hughes v1, §7 (7.2), Lemma 27](https://arxiv.org/html/2612.15815v1#S7), with the weights of [R49 tensor-rows](../../round49/repository/tensor-rows.md).

## 1. A collision test using a free arrival

Retain the two tests in Hughes (4.2)–(4.3). At a state \((z,G)\), add the following for every omission product D and **nonempty proper** set \(I\subset [K]\). Draw \(T\) as the product of independent primes from the slots outside I, using probabilities \(1/(pV_i)\), and let \(T'\) be an independent copy. Require
\[
 \Pr\big(\|D(T-T')r_z\|\le 32/\mathfrak f\big)
                 \le \mathfrak f^{-1/2}.                            \tag{1}
\]
Here \(r_z\) is the state's slope coordinate in Hughes §4. The maximum atom of T is at most \(L^b/\mathfrak f\), by fixing all but one of the free slots. Thus, for each D,I at a uniform slope, the mean of the left side is at most \((64+L^b)/\mathfrak f\), by measure preservation for multiplication by any nonzero integer. The additional bad slope measure is at most
\[
                  2^K(J+1)^K(64+L^b)\mathfrak f^{-1/2}.
\]
This saves every fixed log power. Its boundaries come from the individual integer distance tests, since the weights do not vary with the slope. There are \(\exp(O_K((1+J)L^\vartheta))\) such endpoints and the same bound on the integer multipliers. The R48 §4 comparison, including one-step paths, thus still applies; the extra test does not vary with the random projective lines. Compressing the clean operator by a smaller diagonal mask preserves the ordered-list bound.

## 2. Schur prices

Fix the forward state \((z',G',E',\lambda')\) in (7.2), its omissions and every excited arrival \(b_i\in E'\) in I. Suppose \(\varnothing\ne I\ne[K]\). Take one such prime p. With \(P'=\prod G'\), and \(U=\prod_{i\in I}b_i/p\) meaning the product divided by p, the raw determinant is
\(d=\det(z',z)=P'-D p U T\).
Since \(p\nmid P'\), the prescribed line at p fixes a residue \(h_*\bmod p\) of the coefficient in \(z=d w_{z'}+h z'\), or else there is no transition. This residue is independent of T. The geometry gives \(1/16\le h+d r_{z'}\le16\); therefore
\[
    \left\|D U T r_{z'}-(P'r_{z'}+h_*)/p\right\|\le16/p.
\]
To apply (1) here without any dependence on U, one must account for the **additional excited primes**. There are two equivalent choices; use the following strengthened definition of (1) when \(|I|>1\).

Take p in the **largest** slot \(i_*=\max I\), set \(W=\exp(w_{i_*})\), and require (1) with \(D U\) in place of D, \(32/W\) in place of \(32/\mathfrak f\), and threshold \(\mathfrak f^{-1/4}\), for **all** possible U supported in the other slots of I. The diagonal \(T=T'\) has mass at most \(L^b/\mathfrak f=o(\mathfrak f^{-1/4})\) once and for all; remove it **before** the union bound. The remaining mean is at most \(64/W\). Since \(2\sum_{i<i_*}w_i\le 2w_{i_*}/15\), at most \(W^{2/15}\) choices of U occur. The added bad measure is bounded by
\[
          2^K(J+1)^K\cdot128\,\mathfrak f^{1/4}
                    \max_{i_*}\exp(-(1-2/15)w_{i_*}),
\]
still negligible. Complexity and line-independence are unchanged. For \(|I|=1\) the basic test suffices.

If compatible T have probability \(\eta\), then two independent compatible draws differ by at most \(32/p\) on the circle after multiplication by \(DUr_{z'}\). Hence \(\eta\le\mathfrak f^{-1/8}\) in all cases. Each valid T produces at most 16 positions. The actual free weights \(1/(V_i(p_i+1))\) are dominated by the draw law. With \(B=KR\) and \(P_0=\prod_i V_i^{-1}\), summing over excited tuples and averaging over all omissions proves
\[
          \mathrm F^{\rm raw}\ll_K P_0 B^{|I|}\mathfrak f^{-1/8}
              \qquad(\varnothing\ne I\ne[K]).
\]
The backward estimate exchanges I and \(\mathcal S\). The comparison part is already negligible whenever one side changes; one may use the basic one-prime bound of Lemma 27 with \(P_0\) losses. Thus every sector with a nonempty proper changing set in either direction is negligible in norm to arbitrary fixed log precision. The all/all raw sector has both sides \(O_K(P_0 B(J+1)^{-K})\) up to negligible terms, by the old (4.3) proof, without taking another square root.

## 3. Remaining obstruction

The only off-vacuum maps **at the old limiting price** are full removal against empty creation, and its adjoint. They create or erase one complete tuple of K registers simultaneously. In particular the first-order collision estimate cannot be invoked on those maps: T is then an atom of mass 1, and the diagonal in (1) has full mass. For \(j=.98,\ r=.986,\ b=.001,\ K=7\), the all/all exponent is \(5.867\), but full/empty Schur gives only \(2.9335\), short of the single-prime requirement \(E_*>3+2\kappa\) even before binning. An estimate improving that map, or the sum over dyadic m, is still required for a seven-factor theorem.
