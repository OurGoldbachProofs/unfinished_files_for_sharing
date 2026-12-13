# R43 · Two arbitrary prime subsets at half level, and a four-rectangle rigidity test

**Status and restriction.** This is an upper bound and an implication, not a proof of an overlap. It uses the ordinary multiplicative large sieve, prime BV, PNT and, in §4, Hughes v1 Theorems 12 and 36 as in [R41](../../round41/repository/one-deletion.md). The pinning of both sides to half density uses the hypothesis of no shared multiplier **at the scales being compared**, not just no shared multiplier in one dyad. Even a successful implication would give two possibly different prime cofactors at a common multiplier, not twin primes.

## 1. Fixed local cells and a bilinear upper bound

Put \(L=\log Y\), fix \(R\ge10\), and write
\[
 W=\prod_{l\le R}l,\qquad
 S_W=\frac W{\varphi(W)}\prod_{l>R}\left(1-\frac1{(l-1)^2}\right),
\]
where l denotes a prime. Let \(h=\pm2\), and suppose
\[
 L^{2000}\le P\le Q,\quad Y^\epsilon\le Q\le Y,\quad
 1\le e\le L^C,\quad P^-(e)>L^{2000}
\]
for fixed \(C,\epsilon>0\), with \(P^-(1)=\infty\). The two axes are all primes in \((P,(1+c_1)P]\) and \((Q,(1+c_2)Q]\), in respective unit classes \(r,s\bmod W\), with \(0<c_1,c_2<1\) fixed. Use independent uniform probabilities on the axes. Assume
\[
                              (ers+h,W)=1.                            \tag{1}
\]
Write \(A(p),B(q)\) for arbitrary zero-one selectors on the axes and \(a,b\) for their mean values. They can depend on all fixed data, including e and the classes. Uniformly,
\[
 \frac{\log(PQ)}{S_W}\,\mathbb E_{p,q} A(p)B(q)1_{\mathbb P}(epq+h)
               \le 4\left(ab+\frac{36}{R-1}\right)+o(1).            \tag{2}
\]
The \(o(1)\) is in the limsup sense; in particular one may first keep a fixed small slack in 4. The \(36\) is independent of W, of both fixed widths and of the fixed power bounds. The cell conditioning in (1) is essential.

## 2. Small-conductor Bessel estimate

Let \(F=L^{120}\). For the prime probability measure on either axis, say the first one, uniformly for \(|A|\le1\),
\[
   \sum_{\substack{f\le F\\(f,W)=1}}
   \ \sum_{\chi\bmod f}^{*}|\mathbb E_p A(p)\chi(p)|^2\le 12          \tag{3}
\]
eventually, including conductor 1. We give the argument to allow P to be only a large fixed log power, where a character-by-character SW assertion to F would be unjustified.

Use the independent-divisor square summarized here. Given a chosen set of primes with independent Bernoulli variables \(I_l\) of means \(0<g_l\le1/2\), put
\[
 H_Z=\sum_{d\le Z}\prod_{l\mid d}\frac{g_l}{1-g_l},\qquad
 B_Z(I)=\left[\frac1{H_Z}\sum_{d\le Z}
             \prod_{l\mid d}\frac{g_l-I_l}{1-g_l}\right]^2,           \tag{4}
\]
where d runs over squarefree numbers built from those primes, including 1. Orthogonality gives \(\mathbb E B_Z=1/H_Z\). At all indicators zero \(B_Z=1\). Expanding the bracket in \(I_d=\prod_{l\mid d}I_l\), the coefficient at d has modulus at most \(\prod_{l\mid d}(1-g_l)^{-1}\le2^{\omega(d)}\), where \(\omega\) counts distinct prime divisors. The coefficients \(\lambda_d\) of its square on idempotent indicators therefore satisfy
\[
          |\lambda_d|\le 8^{\omega(d)},\quad d\le Z^2.               \tag{5}
\]
Indeed each prime in d occurs on the left, right or both at total local cost \(2+2+4\).

For (3) take primes not dividing W, \(g_l=1/l,\ Z=P^{1/10}\); evaluate (4) at the integer divisibility indicators on the progression \(n\equiv r\bmod W\) in the P interval. This nonnegative weight is 1 at every prime there. We have
\(H_Z\sim(\varphi(W)/W)\log Z\). This follows by convolution with \(1/n\): the residual Euler factors, after extracting \(\sum n^{-1-z}\), at \(z=0\) are \(1-1/l\) for \(l\mid W\) and 1 elsewhere, with absolute coefficient convergence since the degree-one and degree-two errors outside W are \(O(l^{-2})\).

The weighted total is \(c_1P/(W H_Z)+O(P^{.2+o(1)})\) by CRT, hence \((10+o(1))\) times the number of primes in that cell. Off-diagonal inner products of distinct primitive characters in (3), using the same weight, are \(O(F^2P^{.2+o(1)})\). Indeed after expanding the square, if d meets a conductor the characters vanish, otherwise a complete period on the resulting progression sums to zero, since the induced characters on the common modulus differ. The period is at most \(F^2\), and there are at most \(F^2\) characters. Consequently \(F^4 P^{.2+o(1)}\) is negligible relative to the prime count. Diagonal terms are at most the weighted total. Apply this Gram matrix bound first to arbitrary linear combinations on the integer progression, restrict to primes by positivity, and use duality. This proves (3) with the same constant on either axis.

## 3. Proof of (2), including the nonprincipal price

Put \(U=PQ,\ Z=U^{1/4-\delta}\) for fixed \(0<\delta<1/20\). Now use (4) on \(l\nmid We\) with \(g_l=1/(l-1)\), evaluated at divisibility of \(epq+h\). The output prime test is majorized since the output exceeds Z. Here
\[
                 H_Z^{-1}=(1+o(1))\, S_W/\log Z.                     \tag{6}
\]
Without e this follows by the same convolution: off W the local residual factor is \((1-1/l)(1+1/(l-2))=(1-1/(l-1)^2)^{-1}\) with absolute coefficient convergence. Removing the divisors of e changes the positive H sum by at most a relative \(O(\sum_{l\mid e}1/(l-2))=o(1)\), since terms containing each l have the elementary bound \(H_Z/(l-2)\).

For each squarefree d in (5), count \(pq\equiv-h/e\bmod d\) by characters with factor \(1/\varphi(d)\). First retain the primitive conductors \(f\le F\) dividing d. We may omit the induced coprimality restrictions from \(d/f\) here. In fact \(d\le U^{1/2-2\delta}<Q\), so only p can meet d, and for fixed p
\[
    \sum_{d\le Z^2,\ p\mid d}\frac{8^{\omega(d)}}{\varphi(d)}
                       \ll L^9/P.
\]
This follows by Euler products on squarefree d. Even the crude \(F^2\) low character count costs \(o(L^{-2})\) in the original probability scale after this replacement.

The principal term is \(ab/H_Z\). For \(1<f\le F\) the factor multiplying the primitive character product, apart from the fixed phase of \(-h/e\), is
\[
 C_f=\sum_{f\mid d}\frac{\lambda_d}{\varphi(d)}
     =\mathbb E\left[B_Z(I)\prod_{l\mid f}\frac{I_l-g_l}{1-g_l}\right].
\]
Indeed pairing each factor with \(I_d\) selects exactly the multiples of f. For any \(l\mid f\), on \(I_l=1\) the terms indexed by m and lm with \((m,l)=1,\ m\le Z/l\) in the bracket in (4) cancel. By orthogonality of the remaining terms
\(\mathbb E(B_Z\mid I_l=1)\le1/H_Z\). Each other factor has modulus at most one; hence
\[
        |C_f|\le (g_l+g_l/(1-g_l))/H_Z\le 3/((R-1)H_Z).
\]
By (3) on both axes and Cauchy, all these nonprincipal terms cost at most \(36/((R-1)H_Z)\) together. Neither selected axis has been declared SW.

It remains to bound the conductors \(f>F\). For the moduli with \(8^{\omega(d)}>L^{85}\), use the full congruence count minus the low conductors, here retaining their induced restrictions. The congruence probability is \(O_{W,c_2}(L/d)\) by fixing p and counting integers q in one class (or no class if \(p\mid d\)). By (3) applied also after imposing coprimality to d, the low terms cost at most \(12/\varphi(d)\) per modulus. Thus these exceptional moduli cost \(o(L^{-2})\), using
\(\sum_{d\le Z^2}\mu^2(d)64^{\omega(d)}/\varphi(d)\ll L^{64}\).

On the rest write \(d=fz\) and fix z. Keep the coprimality to z on each axis. For a dyad \(f\asymp T>F/2\), Cauchy and the primitive multiplicative large sieve give at most
\[
 \ll\frac{L^{85}}{T\varphi(z)}
         \sqrt{\frac{(P+T^2)(Q+T^2)}{N_p N_q}}
 \ll_{W,c_1,c_2}
      \frac{L^{87}}{\varphi(z)}
       \left(\frac1T+\frac1{\sqrt P}+\frac1{\sqrt Q}
                           +\frac T{\sqrt U}\right),
\]
where \(N_p,N_q\) are the unselected prime cell sizes. This uses \(1/\varphi(f)\ll(f/\varphi(f))/T\). Summing all dyads and z costs \(o(L^{-2})\), since \(P\ge L^{2000}\) and \(T\le U^{1/2-2\delta}\). This proves (2) by (6) and \(\delta\downarrow0\).

## 4. Matched micro cells with a common e

We now use the base letter X, \(L=\log X\), so (2) applies with \(Y=X\). Fix \(0<\eta<.1,\ 0<\zeta<1\). Choose
\[
               36/(R-1)\le\eta^2/128,\qquad \tau=\eta^2/32.
\]
Use Hughes v1, Theorems 12 and 36 (second estimate), with \(c=2,\vartheta=1/3,\kappa=1/20,A=50\). Let \(K=K_0,B_0,C_\flat\) be its parameters. Take
\[
  C_*>\max(2001,2C_\flat),\quad
  n\ge K+1\quad\text{fixed sufficiently large in terms of }K,\eta,\zeta .
\]
In particular \(n> 100 K/(\zeta\tau^2)\) suffices. Use the prime intervals
\[
 Y_i=L^{C_*16^{i-1}},\quad
 \mathcal P_i=(Y_i,(1+.01/n)Y_i],\quad
 \mathcal Q_z=(X^z,1.1 X^z],\qquad z=.35,\ .65 .
\]
For each small axis independently first choose a sign \(r_i\in\{-1,1\}\) with equal probabilities, then a uniform prime \(p_i\) from \(\mathcal P_i\) in that class modulo W. We may instead fix the full sign vector \(\mathbf r\) first. Each large axis uses a uniform prime q of \(\mathcal Q_z\) in the specified sign class \(s\bmod W\). Let i be a uniformly chosen deleted coordinate, independent, and
\[
       e=\prod_{j\ne i}p_j,\qquad
       \varepsilon=\prod_{j\ne i}r_j\equiv e\bmod W .
\]
The p and q cells tested below are independent of e. In particular e has at most a fixed log power size, and its prime factors exceed \(L^{2000}\). For each \(z,r,s\), use the legal sign
\[
                   h=-2\varepsilon r s,\qquad ers+h\equiv-\varepsilon rs\bmod W .
\]
With probability greater than \(1-\zeta\) in i and the remaining labelled product e, **all eight** of the following hold:
\[
 \left|
  \frac{\log(Y_i X^z)}{S_W}
   \Pr_{\substack{p\in\mathcal P_i,\ p\equiv r\\
                   q\in\mathcal Q_z,\ q\equiv s}}
                        (epq+h\ {\rm prime})-1\right|\le\tau .         \tag{7}
\]
Here and below congruences on axes are modulo W. No claim is made for each particular i.

To prove (7), fix z, s and the entire vector \(\mathbf r\). Put \(a=\prod_i p_i\),
\[
   x=X^z\prod_{i=1}^n Y_i,\qquad
   \Pi(a)=\frac{\log x}{S_W}\Pr_{q\equiv s,\ q\in\mathcal Q_z}
                        (a q-2s\textstyle\prod_j r_j\ {\rm prime}).
\]
Uniformly \(0\le\Pi\le4+o(1)\): for each a use the ordinary linear upper sieve on primes q in this fixed cell. Prime BV with moduli \(W d\) supplies level \((X^z)^{1/2-\delta}\) for each fixed \(\delta>0\), the residues are given by CRT, and at primes not dividing Wa there is one forbidden reduced class. The product at primes dividing a outside W costs \(1+o(1)\). Sieving through \((X^z)^{.2}\) gives, after \(\delta\downarrow0\), the price \(4\log x/\log(X^z)=4+o(1)\); the factor \(S_W\) is exactly the local product since the W primes were omitted. Alternatively use the one-axis Selberg square (4) with the same prime BV input and \(Z=(X^z)^{1/4-\delta}\); coefficient losses are handled by Cauchy with BV and the trivial progression bound.

Write \(E_i\) for averaging within the fixed i-th residue cell and \(E_T\) for their product on T. For every K-subset T,
\[
                   \|E_T(\Pi-1)\|_2^2=o(1)                           \tag{8}
\]
in the remaining labels. Indeed all tuples satisfy \(x<aq<2x\). The Hughes band start \(C_*\log L\) lies between \(C_\flat\log\log x\) and \((\log x)^\kappa\), and all n bands are admissible since n is fixed. On the selected bands use the indicator weights of the specified cells, including the specified residue classes. The free cofactor \(q\prod_{j\notin T}p_j\) recovers the entire outer tuple because q is its unique prime of power size. Thus an absolute value may be placed outside the q average at fixed outer labels, by the triangle inequality in Hughes. The endpoint change of at most two integers is harmless, and proper prime powers have multiplicity at most \(O(x^{1/2+o(1)})\) in total. The number of tuples in the fixed cells is \(\gg_{n,W,C_*} x/(L(\log L)^n)\), by the prime number theorem in fixed residue classes; hence the Hughes discrepancy \(O(x(\log x)^{-50})\) is negligible in the normalized first moment.

For the model take \(w\asymp(\log x)^{|B_0|+4}\), nonintegral. At each fixed a, average \(\Lambda_w(aq+h)\) over the q cell. The primes of W are all avoided by construction; those dividing a contribute only \(1+o(1)\), whether below or above w. Other odd primes through w have probability \(1/(l-1)\) in the main term. Prime BV on q at fixed W, with the two Bonferroni orders around \(100\log L\) (moduli \(\le W\exp(O((\log L)^2))\)), gives \(S_W+o(1)\), uniformly. On actual prime outputs the log differs from \(\log x\) by \(O(1)\). This proves the first absolute moment version of (8); boundedness of \(\Pi\) gives (8).

Now decompose \(f=\Pi-1\) into orthogonal product components \(f_D\) as in [R41 §3](../../round41/repository/one-deletion.md). Components missing at least K slots have total squared norm \(o(1)\) by (8) since n is fixed. Each remaining component survives at most \(K-1\) one-slot averages. Hence
\[
       \sum_i\|E_i f\|_2^2\le (K-1)(3+o(1))+o(1),
\]
using \(\mathbb E\Pi=1+o(1)\) and the cap 4. Replacing \(\log x\) by \(\log(Y_i X^z)\) costs \(o(1)\) in this sum for fixed n. Average over \(\mathbf r\) and i. The omitted residue \(r_i\) has been uniform on its two choices, independent of e; requiring both choices therefore costs a factor two, **not** \(2^n\). The two s and two z give another factor four. Chebyshev bounds the bad fraction by \((24(K-1)+o(1))/(n\tau^2)<\zeta\). This proves (7).

## 5. Four rectangles force nearly balanced colors

On a retained e from §4 consider sign sets on each of the three full prime pools (the deleted one and the two power axes), restricted to classes \(\pm1\). Assume that within a pool the two sign sets are disjoint, and that every tested prime output \(epq+h\) forces both vertices to have sign h. We allow vertices in neither sign set. These hypotheses hold if no \(a=e t\), t one vertex, has both signs represented by prime outputs \(a t_+ +2,\ a t_- -2\) using partners from the other pools. Indeed color each vertex by the signs on incident prime-output edges. This construction allows inclusion of the edges between the two power pools, even though they were not tested in (7).

Fix z, and write \(a_h(r),b_h(s)\) for the proportions of the two respective classes in the sign-h sets. Using (2) and (7), every one of the four rectangles \((r,s)\), with its legal h, satisfies
\[
        a_h(r)b_h(s)\ge\frac{1-\tau}{4}-\frac{36}{R-1}-o(1)
                        \ge\frac14-\frac{\eta^2}{32}.
\]
Across the four rectangles, the assignment \(h=-2\varepsilon rs\) uses each sign exactly once on each class of each axis. Multiplying yields
\[
 \prod_{r=\pm1} a_{+2}(r)a_{-2}(r)
 \prod_{s=\pm1} b_{+2}(s)b_{-2}(s)
                \ \ge\ 4^{-4}(1-\eta^2/8)^4 .                      \tag{9}
\]
Each of the four paired products is at most \(1/4\) by disjointness. Thus each is at least \((1-\eta^2/2)/4\), and every individual density differs from \(1/2\) by less than \(\eta\). Apply this to both z on **the same e**. In particular for an edge between the two power pools, each relevant class on either side has at most \(1/2+\eta\) of its vertices in its required color.

This is a genuine rigidity alternative. It is not yet a contradiction: a half-level price 4 on the two power axes can charge \(4(1/2)^2=1\). A strict improvement there must apply to **two arbitrary selected prime subsets**, with the local classes retained, not just to the full prime sets or a separable selection on one side. If the colors were forced by comparing edges at different scales, the two prime partners at a common multiplier need not be comparable in size.
