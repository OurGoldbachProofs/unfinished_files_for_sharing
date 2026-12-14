# R92s.3 · Translating a subgroup of curvatures: interchange the two pairs of differences

Keep \(S(k,l;c)\) and \(M(k)\) of [progressions](progressions.md) and \(m=p-1,\Gamma=\mathbb Z/m\). The translation matters because translating the summation index in S can remove the multiplier c but **cannot** remove a quadratic offset. Let \(a_0\mid m\), \(k_0\in\Gamma\), and put
\[
          a=(2a_0,m),\qquad n=m/a,\qquad d=(2k_0,a),\qquad b=a/d .
\]
All powers below concern large odd primes. For each \(0<\epsilon\le1/100\) and some \(\eta>0\), uniformly whenever
\[
             n\ge p^\epsilon,\qquad
             d\le p^{1/4-\epsilon}\quad\text{or}\quad
             d\ge p^{1/3+\epsilon},
\]
we have
\[
        \boxed{\quad \mathbb E_{k\in k_0+a_0\Gamma} M(k)
                                  \ll_\epsilon p^{9/2-\eta}.\quad}     \tag{1}
\]
This also holds without any condition on d for \(n\ge p^{.51}\) or \(k_0\in a_0\Gamma\). In particular every unit offset is covered, with an arbitrarily small fixed positive power as subgroup size. By Markov, all but an \(O_\epsilon(p^{-\eta/2})\) fraction in each such coset pass simultaneously for every \(l,c\ne0\) (l can also be zero) at \(p^{3/4-\eta/12}\). Not every unit curvature is thereby covered individually. The argument for the small d, moderate n regime uses the logarithmic curve identity and [R92a multifold §§2–3](../literature/multifold.md), not a pointwise character estimate on arbitrary subgroups.

## 1. The two easy ends

For a subgroup through zero apply [R92b powers (1)](../literature/powers.md). For \(n\ge p^{.51}\), use [progressions (8)](progressions.md): upon averaging, the absolute value of every averaged determinant phase is the indicator from averaging the subgroup through zero. Discard the nonpositive correction of (8) on the translated group. Thus an upper bound is the subgroup estimate plus
\[
  m^3\,\mathbb E_{w\in a\Gamma}(w,m)^2
      =m^3\frac{a^2}n\sum_{t\bmod n}(t,n)^2
      \le m^3\frac{m^2}n\,\tau(n).
\]
This proves the assertion for large n.

If \(d\ge p^{1/3+\epsilon}\), all k in the coset have \((k,m)\ge d/2\). Apply the proof of [R91s.2 coset (3)](../../round91/sieve/coset.md) with parameter \(\epsilon/2\) also to odd k: use \(e_{2m}(k r^2+2lr),e_{2m}(k s^2), e_{2m}(-2k u^2-2lu)\) as the three normalized phases (each vector has the usual amplitude \(m^{-1/2}\)). These phases are m-periodic since m is even. At \(r=2u+s\) the product gives \(e_m(k(u+s)^2+l(u+s))\). The first inverse transform is supported in a single coset of order \(m/(k,m)\), with constant magnitude on that coset. Indeed the autocorrelation of the first phase vanishes unless \(kh=0\bmod m\), and on this kernel its value divided by m is a character of h (the cross term disappears). This is exactly the flat hypothesis in [coset (1)](../../round91/sieve/coset.md). Hence \(\max_l|S|\ll_\epsilon p^{3/4-\epsilon/64}\). Also
\(\sum_l |S|^4\le m(m^2+(m-1)p)\)
by Fourier orthogonality on the autocorrelation of the mixed phase: each nonzero shift gives a single Gauss sum. The product with \(\max |S|^2\) proves (1) in this case.

## 2. A fourth moment with two different subgroups of increments

Set \(\Delta_h f(x)=f(x)\overline{f(x+h)}\) and \(g(x)=p^{-1/2}\sum_{u\ne0}\chi^x(u)e_p(u)\), \(\chi(\xi)=e_m(1)\). For any subgroup J put
\[
  B_J(f;z)=\sum_{\lambda\in\widehat J}
   \left|\mathbb E_{w\in J} f(z+w)\overline{\lambda(w)}\right|^4
  =\mathbb E_{w,h,k\in J}\Delta_h\Delta_k f(z+w).
\]
It lies in \([0,1]\) for \(|f|\le1\). If \(h,k\ne0,\ h\ne\pm k\), then
\[
      \mathbb E_{z\in\Gamma} B_J(\Delta_h\Delta_k g;z)
                       \ll \sqrt p/|J|^2+1/|J|.                     \tag{2}
\]
This is [multifold (4)](../literature/multifold.md) on \(J\times J\), multiplied by \(p^2/|J|^4\) by ordinary diagonalization of a convolution matrix. The four distinct shifts give its required disjoint character lists. In particular the statement permits **any** J, not just order near \(\sqrt p\).

For \(I,H\le d\Gamma\), write \(j=\max(|I|,|H|),i=\min(|I|,|H|)\). We claim
\[
 \mathbb E_{z\in d\Gamma,\,u,v\in I}B_H(\Delta_u\Delta_v g;z)
       \ll 1/i+d(\sqrt p/j^2+1/j).                                    \tag{3}
\]
Indeed absorb the extra w in z. All four multiplicative difference operators commute, so the two pairs of increments in I and H can be interchanged before estimating. Take the smaller group for the first two increments, and restore the redundant w from the larger group. The first pair fails the hypotheses of (2) with probability at most \(4/i\); otherwise bound the average over z by d times the full average using the **nonnegative** fourth Fourier moment. This proves (3). No assumption of independence of I and H as subsets of the ring is used.

## 3. Scaling the Jacobi spectrum by the normals

It remains to take \(p^\epsilon\le n<p^{.51},d\le p^{1/4-\epsilon}\), so \(b\gg p^{.24}\). Write \(2k_0=ds_0\), \((s_0,b)=1\). As k runs uniformly over its coset, \(2k\) is uniform on the n values
\[
             w_t=d(s_0+bt),\qquad t\in\mathbb Z/n .
\]
On the log curve \(\mathcal P\), let \(J_w(x,y)=p^{-1/2}\sum_{P\in\mathcal P}e_m(w(x,y)\cdot P)\). Write
\[
        U_t(x,y)=g(w_t x)g(w_t y)\overline{g(w_t(x+y))}.
\]
By [homogeneous §3](homogeneous.md), for each t
\[
 \mathbb E_{x,y\in\Gamma}|J_{w_t}(x,y)-U_t(x,y)|
   \ll (w_t,m)/m+\sqrt p\,(w_t,m)^2/m^2.
\]
Since \((w_t,m)=d(s_0+bt,n)\), the t-mean of this bound is \(\ll \tau(n)(d/m+\sqrt p\,d^2n/m^2)\ll p^{-.48}\): for each divisor of n either the required divisibility is impossible or it occurs in exactly one residue class. In [progressions (8)](progressions.md) the unscaled nonzero normals \((P_0-P_1)^\perp\) are distinct and the extra phase \(e_m(-w_t(x,y)\cdot P_0)\) is a constant times a character of t. As there, dropping the negative term, it suffices for (1) to show
\[
              \mathbb E_{x,y\in\Gamma}\max_{\nu\bmod n}
              |\mathbb E_t U_t(x,y)e_n(\nu t)|\ll p^{-\epsilon/100}.   \tag{4}
\]

By the fourth moment in t, the fourth power of the left side is at most
\[
  \mathbb E_{t,h,k\bmod n}\mathbb E_{x,y\in\Gamma}
              F(x)F(y)\overline{F(x+y)},\qquad
  F(x)=\Delta_{ahx}\Delta_{akx}g(w_t x).                              \tag{5}
\]
Here h,k in (5) are t-increments, not the curvature. For each fixed triple the inner average is at most the maximum normalized Fourier coefficient of F in absolute value, by Parseval. Put \(H=dn\Gamma\), of order b. On replacing x by \(x+nz\), the two differences are unchanged and \(w_tnz\) ranges uniformly in H by \((s_0+bt,b)=1\). For any fixed character in x, its restriction under this replacement is either trivial on the kernel of \(z\mapsto w_tnz\) and descends to a character of H, or averages to zero there. Consequently
\[
 \max_\nu |\widehat F(\nu)|\le
     \mathbb E_x B_H(\Delta_{ahx}\Delta_{akx}g; w_t x)^{1/4}.          \tag{6}
\]
Upon averaging over t,h,k we can first take the fourth power of the right hand average via Jensen. We now bound
\[
             \mathbb E_{x,t,h,k} B_H(\Delta_{ahx}\Delta_{akx}g;w_t x).
\]

Discard \((x,n)>p^{\epsilon/4}\) at cost \(p^{-\epsilon/4}\tau(n)\). For a fixed smaller \(r=(x,n)\), the two increments are independent uniform on \(I=ar\Gamma\), of order \(n/r\), **even though their common coefficient x may be a nonunit**. Replace the remaining x indicator of this r by 1 *after* taking the I-average, using nonnegativity. For fixed t the new \(w_t x\) is uniform on a subgroup of index \((s_0+bt,n)\) within \(d\Gamma\), hence costs at most this factor against the full \(d\Gamma\) average. The t-average of the index is at most \(\tau(n)\). Each r therefore contributes at most \(\tau(n)\) times (3). Here \(i\ge p^{3\epsilon/4}\) for large p, and \(j\ge\sqrt{m/(dr)}\). The two nontrivial charges satisfy
\[
       d\sqrt p/j^2\ll d^2 r/\sqrt p\le p^{-7\epsilon/4},\qquad
       d/j\le d^{3/2}\sqrt{r/m}\ll p^{-1/8}.
\]
There are at most \(\tau(n)\) r values. Altogether the average after (6) is \(O_\epsilon(p^{-\epsilon/5})\) using \(\tau(n)=p^{o(1)}\). Taking the two fourth roots proves (4), hence (1).

Two cautions: the paired differences may only be interchanged after the complete H and I averages (a choice of a maximizing Fourier character need not have this symmetry). And (3) leaves a gap in the common-divisor range near \(p^{1/4}\) to \(p^{1/3}\), unless the two increment groups are sufficiently unbalanced. This is an upper bound on an averaged **auxiliary test**, not a prime-pair count.
