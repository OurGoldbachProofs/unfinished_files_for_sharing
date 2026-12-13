# R50 · Cluster tests and averaged omissions with an increasing number of slots

**Scope.** This modifies the proof of [Hughes v1, §§4–8](https://arxiv.org/html/2612.15815v1#S4) further. Theorem 24 as printed, with a constant depending on K, is **not** invoked for increasing K. We prove a uniform replacement, including the test data needed in §8. The [arbitrary product coefficient of R49](../../round49/repository/tensor-rows.md) is allowed. This note does not give a prime-pair assertion on its own.

## 1. Setting

Use \(L=\log x,\ \ell=\log L\) and fix
\[
 J=\lfloor L^{.30}\rfloor,\quad R=\lceil L^{.40}\rceil,\quad
 C_0=100000,\quad E_*=3000,\quad A_0=4000,\qquad F\ge 10^{10}.
\]
F is fixed before x grows and can be increased to meet any other fixed constraints. Take
\[
          .0005\ell\le k\le 2\ell,\qquad \mathfrak f=L^F .
\]
There are k disjoint finite sets \(\mathcal P_i\) of primes exceeding \(\mathfrak f\) (disjoint **as sets**, not necessarily in disjoint ranges), each in
\((\exp(w_i),\exp(2w_i)]\), with \(2w_i\le L^{.05}\). Here \(w_i=2^{j_i}w_0,\ j_i\in\mathbb Z_{\ge0},\ w_0\ge F\ell\); repeated j are allowed. Assume
\[
    V_i=\sum_{p\in\mathcal P_i}1/p\le 1,\qquad
    P_0=\prod_i V_i^{-1}\le L^{200},\qquad
    \max_j\#\{i:j_i=j\}=o(k).                                      \tag{1}
\]
The last hypothesis can be replaced below by \(\max_j\#\{i:j_i=j\}\le k/1000\). Retain Hughes's definitions in (4.1)–(4.4), (5.1)–(5.6) with K replaced by k, with the following new good-state tests. Use only the indicated sets in the lists, in the registers and in the two tests. The products a,b of the k active primes still have unique representations. We may take \(Y\ge \mathfrak f^k/4\): otherwise no active product can satisfy the cutoff. Write \(B=kR\le L^{.41}\), \(\nu_i(p)=1/(V_i(p+1))\).

Our claim is that the operator after projection to at most B excited registers has norm at most \(L^{-E_*}\), uniformly in the model data, with the same conclusion if the matrix entries are multiplied by \(\xi(b)\overline{\xi(a)}\) for any 1-bounded function on active products. In particular the sum of the same-list diagonal moments, with the same G on both ends of each moment as at (8.8), is at most \(L^{-2R E_*}\). Moreover, for each fixed list, the set of bad root slopes has measure \(\le L^{-10^7}\) and the tests have the boundary-complexity property needed in (8.9).

## 2. Averaging over the frozen part of the omission

Retain the first test at (4.2). For a nonempty index set I, write
\[
  m=|I|,\quad t=\min(m,\lfloor k/2\rfloor),\quad
  T=\text{indices of the t largest } w_i\text{ in I},\quad
  Q=\exp\Big(\sum_{i\in T}w_i\Big).
\]
Break ties by index. Then \(Q\ge\mathfrak f^t\) and
\[
              2\sum_{i\in I\setminus T}w_i\le .05\log Q.           \tag{2}
\]
In fact, if any indices remain and the smallest start in T is w, the sum of all remaining starts is at most \(2w\max_j\#\{i:j_i=j\}\) by the geometric series, whereas \(\log Q\ge tw\).

Choose any fixed subset of \(k'=\min(k,2t+C_0)\) slots, say the first \(k'\). **Freeze** the omissions in the other slots, with independent uniform choices from the \(J+1\) primes of each list. Independently choose the free arrivals in \(i\notin I\) by the probabilities \(1/(V_i p)\); let \(T_f\) be their product. For this draw let D vary over all omission products with the frozen choices, and Z over all products of one prime of each \(\mathcal P_i,\ i\in I\setminus T\) (empty product one). Replace (4.3) by the requirement that, except for draws of probability at most \(Q^{-1/4}\),
\[
    \|(DZ-D'Z')T_f r_z\|\ge100/Q
            \quad\text{for every distinct pair of integers } DZ,D'Z'.    \tag{3}
\]
The requirement holds separately for each I. Here \(r_z\) is the shape parameter of the state as in Hughes §4, modulo one. The exception refers to the joint law of the **frozen** omissions and the free arrivals, not to a law on the other \(k'\) omissions or on excited registers.

For a fixed draw, the log count of possible DZ is at most
\[
 k'\log(J+1)+2\sum_{I\setminus T}w_i
 \le .31(2t+C_0)\ell+.05\log Q<.06\log Q.
\]
Each distinct pair in (3) gives bad measure \(200/Q\) or less for a uniform slope, independently of the draw. The expected bad probability over slopes is at most \(200 Q^{-.88}\), so the measure failing for I is at most \(200 Q^{-.63}\). The first test fails on measure at most \(2(J+1)^kY^{-1/2}\), as at (8.5). Adding over \(2^k\le L^2\) sets gives the asserted bound. With real slopes the test uses only the scalar \(r_z\), fixed probabilities, and finitely many integer congruence-distance comparisons; no choice depends on the other positions of a path.

## 3. Cluster CRT and the norm

The vacuum bound is exactly \(\|\mathbf u\|^2\le\prod_i(\sum_p\nu_i(p))^{J+1}\le1\). The sector decomposition and one-label-per-register frame of (5.2)–(5.6) are algebraic for these disjoint sets. Each step changes at most k registers in either direction; the number of pairs of sector types is \(4^k\le L^3\).

For the clean part apply the ordered-list proof of Lemma 26. The ordered operator, before compression, allows a diagonal contraction on each side by [R49 §2.1](../../round49/repository/tensor-rows.md). At (6.1) the only test used is the unchanged first one. The bound \(Ym(a)\ll P_0\), with \(m(a)=\prod_i\nu_i(a_i)\), costs at most \(O(P_0)\) across both sides. The Fourier estimate there is \(O(L^{.06-A_0}+Y^{-.1}\log Y)\), since \(\log Y\le kL^{.05}+O(1)\) on the active support. The coincidence Schur sum is at most \(O(k(1+L^{3A_0})P_0/\mathfrak f)\) by a union over the prescribed prime; all remaining harmonic masses are at most 1. Thus the clean norm is \(O(L^{-3700})\). Constants here are absolute for fixed cutoffs: the integer Fourier estimate uses only injectivity of the active products, and no partition by slot assignments.

Consider the forward Schur sum in (7.2) with \(I\ne\varnothing\), for fixed incoming lifted state \((z',G',E',\lambda')\). The k departing \(a_i\)'s from \(G'\) are chosen uniformly, and \(b_i\in E'\) for \(i\in I\). The other arrivals have masses \(\nu_i\le1/(V_i p)\). Apart from the explicit normalizing inverses on I (bounded by \(P_0\)), consider a nonexceptional draw in §2, with the frozen departures and free arrivals now fixed. Fix also the t excited primes \(b_i,\ i\in T\), at most \(B^t\) choices, and put \(P_T=\prod_{i\in T}b_i\ge Q\).

In the raw term, with \(P'=\prod G'\), the signed determinant is
\[
       j=\det(z',z)=P'-D P_T ZT_f,\qquad
       Z=\prod_{i\in I\setminus T} b_i .
\]
Its reduction at every prime \(p\mid P_T\) is \(P'\not\equiv0\bmod p\) since the excited registers and \(G'\) are disjoint. Write \(z=jw_{z'}+h z'\) as in (4.2). The line at each such p prescribed in \(\lambda'\) either is impossible or fixes h modulo p, since \(z',w_{z'}\) are independent modulo p. Therefore these conditions give **one** residue \(h_*\bmod P_T\), independently of D,Z. Since \(1/16\le h+jr_{z'}\le16\), it follows that
\[
          \left\|DZ T_f r_{z'}-(P' r_{z'}+h_*)/P_T\right\|
                         \le 16/P_T\le16/Q.
\]
By (3) at most one integer DZ is possible. Its factorization recovers D from the primes of \(G'\), and Z from primes outside \(G'\); slots are disjoint. Hence it recovers all remaining omissions, whose joint probability is \((J+1)^{-k'}\), and every remaining excited arrival. There are at most 16 positions z. On exceptional draws simply allow \(B^m\) choices and full omission mass. Thus the raw forward sum is
\[
 \ll P_0\left(B^t(J+1)^{-k'}+B^m Q^{-1/4}\right).              \tag{4}
\]
If \(k'=2t+C_0\), the exponent in the first term before \(P_0\) is at most \(-.19t-.30C_0\); if \(k'=k\), it is at most \(-.095k\). Since k tends to infinity, both suffice. For the second term \(m\le3t\). Thus (4) is \(O(L^{-20000})\) eventually. For empty I the raw forward sum is \(O(1)\).

For the comparison term, use all m prescribed lines at once. Their product modulus \(P_I=\prod_{i\in I}b_i\) is coprime to D and squarefree. In the coordinates of (6.1) each condition gives a nonzero linear congruence. **Even if the pivot coordinate differs with the prime**, the number of points is
\[
 \ll A'B'/P_I+A'+B'+1 .
\]
Indeed at primes with zero second coefficient the first coordinate is fixed, say modulo U; after choosing it the second is fixed modulo \(P_I/U\). Multiply the two interval counts. Since \(A'B'\asymp Y,\ \max(A',B')\ll Y^{.9}\), this gives a forward sum
\[
  \ll P_0 L^{3A_0} B^m\big(\mathfrak f^{-m}+Y^{-.1}\big)
\]
for nonempty I, and \(O(L^{3A_0})\) for empty I. The former is \(O(L^{-40000})\), using \(Y\ge\mathfrak f^k/4\). The backward bounds use the same tests with the other changing subset, based at the other state. Apply Schur to raw and comparison **separately** and sum the sector norms. In a nontrivial sector at least one side is small for each part, so even \(L^3\) types are absorbed. The empty part has already been bounded. This proves the norm claim and hence, by (5.4) applied separately to each \(\mathbf u_G\), the same-list moment claim.

## 4. Boundary and growth bookkeeping for §8

In (8.8)–(8.9) use the unchanged projective line conditions, the altered goodness tests, and the edge multipliers of R49. For a path of length at most \(2R\) the total log prime product is \(O(k(J+1+2R)L^{.05})=o(L)\). We have
\[
 \log(d_0Y)\ll k(J+1)L^{.05}=o(R),\quad
 \log C_*^2\ll k(J+1)\log(J+1)+(J+1)\log P_0=o(L).
\]
One may bound the number of lists at one step by \(\exp(k(J+1)L^{.05})\) and the number of positions by \(O((Rd_0Y)^2)\); even their \(2R+1\) fold product, with \(C_*^2\) and the kernel weights (at worst \(O(P_0)\) per step), is \(\exp(o(L))\), since \(.40+.30+.05<1\). Test (3) at any one position uses only \(\exp(o(L))\) frozen choices, free prime choices, and integer comparisons with multipliers of size \(\exp(o(L))\). The comparison of a **weighted probability** to its threshold is constant on any interval on which all its constituent indicators are constant. Their endpoints, including isolated equalities, add no other boundaries. The monotonicity and derivative in (8.8)–(8.9) for \(r_z\) are unchanged. Thus the mesh \(x^{-1/3600}\), Lemma 35 and the argument of §8 give the same comparison error \(x^{-1/3600+o(1)}\) relative to \(d_0YMN'\) after summing paths. The identical calculation on one-step paths applies to (8.7); there (8.5) is replaced by \(L^{-10^7}\). The position count at (8.11) after the \(1/(2R)\) power is bounded since \(k(J+1)(L^{.05}+\log L)=o(R)\). This controls the dependence on k in the moment and its localization, without an unspecified constant raised to an unbounded parameter.
