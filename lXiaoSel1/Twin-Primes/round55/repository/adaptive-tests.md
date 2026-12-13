# R55 · A simultaneous quotient theorem down to almost the first power of log log

This deduction uses [R53 reverse](../../round53/lead/reverse.md) and the four-color multiplicative weight of [R54 reverse-moment](../../round54/correlation/reverse-moment.md), hence only the **printed** second estimate of [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10) as its deep input. The point is to trade the number of simultaneous arithmetic tests for the minimum quotient. It does not give the entire log-power test family with a log-power saving at the smaller end.

## 1. Statement

Fix \(h\ne0\) integral, \(B>0,\ A,b,\tau,C\ge0\). Write \(L=\log Y,\ \ell=\log L,\ G(v)=v/\varphi(v)\). There is a fixed K, chosen in §2, for which we use
\[
 H(D)=\min\{\ell^2,(\log D)/\ell\},\qquad
 s(H)=\min\{\ell,H/(\log H)^{4K}\}.
\]
Choose \(H_0\) anywhere in
\[
              (\log\ell)(\log\log\ell)^{4K+1}\le H_0\le\ell^2,
 \qquad s_0=s(H_0).
\]
In particular any \(H_0=(\log\ell)^{1+\delta}\) with fixed \(\delta>0\) is eventually possible. For \(Y<q\le2Y\) outside **one** set \(\mathcal X\), simultaneously whenever
\[
 \ell H_0\le\log D\le B L,\quad H=H(D),\quad
 I\subset(D,2D],\quad |I|\ge D\exp(-b\,s(H)),\quad
 1\le m\le \exp(\tau\,s(H)),\quad (q,h)=(qr+h,m)=1 ,
\]
we have
\[
 \#\{d\in I\cap\mathbb Z:\ d\equiv r\bmod m,\ dq+h\text{ prime}\}
  =\left(1+O(1/\log H)\right)\frac q{\varphi(qm)}
                   \int_I\frac{dt}{\log(qt+h)}.                    \tag{1}
\]
The exceptional set satisfies both
\[
 |\mathcal X|\ll Y e^{-A s_0},\qquad
 |\{q\in\mathcal X:u q+v\text{ prime}\}|
       \ll \frac{Y G(u)}L e^{-A s_0}
              \quad(1\le u\le L^C,\ |v|\le L^C,\ (u,v)=1).       \tag{2}
\]
The second estimate is uniform in u,v for this same set; it is not a union over the affine tests. Its normalization has the correct order by the ordinary prime number theorem in log-power progressions. This includes prime q and shifted prime q. We have neither imposed nor deduced simultaneous primality of two different affine restrictions on q. The cofactor d still grows faster than every fixed power of L.

## 2. Tests, deterministic omissions and logarithmic weights

For \(\log D\ge\ell^3\), [R54 growing-moment](../../round54/repository/growing-moment.md) with \(\epsilon=1\) at exceptional exponent \(A+5\) already suffices for both statements in (2) by absolute count. For the rest, cover by dyadic slabs \(D_0<d\le2D_0\) affected by those D. Thus there are \(O(\ell^3)\) slabs; put \(H=\min\{\ell^2,\log D_0/\ell\}\) locally and \(s=\lceil s(H)\rceil\). We have \(H\ge H_0-O(1/\ell)\), \(s\ge s_0/2\), \(s_0/\log\ell\to\infty\), and both H and s are asymptotic to their counterparts for a D meeting this slab.

On this slab make \(\lceil\exp((3b+4)s)\rceil\) equal cells. For a test use any union \(I_0\) of consecutive cells and any progression \(r\bmod m,\ m\le\exp(2\tau s)\). Write \(T=|I_0|/m\gg D_0\exp(-(3b+2\tau+4)s)\). There are \(\exp(O_{b,\tau}(s))\) tests per slab. Throughout, all constants can depend on the fixed parameters, never on growing s or a choice of \(H_0\).

Use R54 reverse-moment §1 with \(\theta=1/4,\kappa=1/10,\ J=\lceil 4b+10\rceil,\ \tau'=2\tau+2,\ A'=A+20\) in selecting its fixed precision P and hence K, \(B_2,F\). Its first microband starts at \(F\ell\) in logarithmic scale, the common model cutoff is \(w=L^{B_2}\); end the consecutive bands instead at \(z=\exp(2^N F\ell)\), with N maximal subject to
\[
                  \log z\le\frac{\ell H}{1000\log H}.
\]
The four starts still meet Hughes's printed restrictions and all used bands end far below \(\exp((\log x)^{1/4})\) at the four heights \(x\asymp YD_0\). In particular \(N=O(\log H)\to\infty\) and K is fixed. For the first color with K occupied bands use the first K of those bands, forming the same weight \(0\le W(d)\le1\). The skipped-band tests depend only on the unselected factor; the selected product receives only multiplicative weights. The uniform estimate (2) there is unchanged, since our mesh is within its log-power budget.

Let \(\mathcal E=\{d\in I_0:d\equiv r\bmod m,\ W(d)<1\}\). Put
\[
                  \eta_H=(\log H)^{4K-3}/H.
\]
Uniformly in all tests,
\[
 |\mathcal E|\ll T\eta_H,\qquad
 \sum_{d\in I_0,\ d\equiv r(m)} W(d)\Lambda_w(dq+h)
        =T G(qm)(1+O(\eta_H))                                      \tag{3}
\]
for admissible q (no condition on q for the first bound). To check this, repeated band primes cost \(O(T L^{-F}+z)\) and the same cost times \(O(\ell)\) in the model. Otherwise all occupied bands fit in one of \(O_K((\log H)^{4K-4})\) sets of at most \(4(K-1)\) bands. Requiring the complementary bands empty costs a product \(O_K(F\ell/\log z)\ll_K (\log H)/H\). Even *with* the model this last estimate is relative to the unmodified model mass because all band primes exceed w and are prime to m.

For a precise elementary justification, in the variable \(d=r+mj\) use separate even upper Bonferroni polynomials at order nearest above \(100\log\ell\) for \(p\le w\) and \(100\log H\) for omitted-band primes. Each prime excludes one residue when active. Use the first polynomial alone with its adjacent odd lower bound for the unrestricted model; for omitted d it suffices to use the product of the two nonnegative uppers. Sums of excluded fractions are at most \(2\log\ell\) and \(2\log H\), respectively, by Mertens. The absolute factorial tails are \(O(\ell^{-100})\) and \(O(H^{-100})\), negligible even as relative errors of their respective factors. Products have distinct squarefree moduli and accumulated floor cost at most
\(w^{100\log\ell+3}z^{100\log H+3}\le D_0^{.12}\)
eventually, since \(H/\log\ell\to\infty\). At primes dividing qm below w there is no forbidden class for the model, the omitted Euler tail being \(O_B(L/w)\). This proves (3) without multiplying \(\eta_H\) by the pointwise maximum of \(\Lambda_w\).

As in R54 reverse-moment §4, use threshold \(T L^{-2}\) to remove projection errors and proper powers, obtaining a W-weighted log-prime count \(T G(qm)(1+O(\eta_H))\) for the tests off \(O(YL^{-A-5})\) exceptions in total. The power and divisor bounds only require \(D_0\) larger than every fixed log power. Here and below a larger implied constant in (1) absorbs \(O(1/L)\).

## 3. Growing moment averaged over the omitted d's

Take \(\sigma=0\) without an extra restriction on q, and \(\sigma=1\) for \(uq+v\) prime. In the former case set \(u=1,v=0\) and ignore affine factors. Given s **distinct** \(d_i\in\mathcal E\), sieve q for the \(s+\sigma\) primes \(d_iq+h\) and, if required, \(uq+v\). The aim here is a collision price independent of \(\log\ell\), which can be much larger than \(\log H\).

Put \(P_0=(2H)^8,\ y=Y^{1/(10000(s+1))}\); use only primes \(P_0<p\le y\) with \(p\nmid mh\). All outputs in the test exceed y. For such p the number of missing roots out of \(s+\sigma\) is bounded by
\[
 \sum_i1_{p\mid d_i}+\sum_{i<j}1_{p\mid d_i-d_j}
 +\sigma\left(1_{p\mid u}
       +\sum_i 1_{p\nmid v,\ p\mid uh-vd_i}\right).               \tag{4}
\]
In fact a zero leading coefficient contributes no root; collisions amongst the remaining roots are counted by their equal pairs. For the affine test with \(p\mid v,\ p\nmid u\) its root zero cannot collide. Define
\[
 g(n)=\prod_{\substack{p>P_0\\p\nmid mh,\ p\mid n}}(1-1/p)^{-1},
 \qquad g_v(n)=\prod_{\substack{p>P_0\\p\nmid mhv,\ p\mid n}}(1-1/p)^{-1},
\]
with zero argument assigned value zero in both definitions, and
\[
 \mathscr P(\mathbf d)=\prod_i g(d_i)\prod_{i<j}g(d_i-d_j)
                     \prod_i g_v(uh-vd_i)^\sigma .
\]
All arguments in use are nonzero since \(d_i\gg D_0\gg |uh|\) and the tuple is distinct. Use \(g_v=1\) at nonzero arguments for \(v=0\).

The number of q for this tuple is at most
\[
           2Y \left(\frac{C_1 s\log H}{L}\right)^{s+\sigma}
                   G(u)^\sigma\,\mathscr P(\mathbf d).             \tag{5}
\]
Indeed the survival factor with \(\nu_p\) distinct roots is at most \((1-1/p)^{\nu_p}\). Restore \((1-1/p)^{s+\sigma}\) using (4). The missing primes up to \(P_0\) cost \(O(\log H)\) per position. Those dividing mh above \(P_0\) cost \(O(1)\) per position since \(\log m=O_\tau(s)\); primes dividing u cost \(G(u)\) only **once**. The sieve estimate follows by the same growing-dimensional Bonferroni argument as R54 growing-moment §3: order \(100(s+1)+2j\) in block \(y^{2^{-j-1}}<p\le y^{2^{-j}}\), relative block errors summing to \(o(1)\), total floor error \(O(Y^{1/10})\). This latter error is negligible even before the collision factors.

Let \(\mathcal D\) be the entire grid progression, with cardinality \(T+O(1)\). Choose d's independently uniformly in \(\mathcal D\). Set \(t=\lceil\log H\rceil\) and let R be the number of displayed factors of \(\mathscr P\), so \(R\ll(s+1)^2\). Then
\[
                       \mathbb E\,\mathscr P(\mathbf d)^t\ll1.      \tag{6}
\]
By Hölder it suffices to bound each factor to the power \(tR\) on average. For a difference condition on its second coordinate. Every tested nonzero integer n now has \(|n|\le D_0^2\), and divisibility by any squarefree product f of the primes in its factor corresponds to one class of the remaining variable's progression index; in the affine case \(p\nmid v\) was built into the product. The zero argument never contributes. Expand the power with squarefree coefficients bounded by \((4tR)^{\omega(f)}/f\), since \(P_0\gg tR\). For \(f\le\sqrt{D_0}\) the probability is at most \(2/f\), giving an upper bound
\[
                    2\prod_{p>P_0}(1+4tR/p^2)=O(1).
\]
Larger f cost pointwise at most
\[
 D_0^{-1/4}\prod_{p\mid n,\ p>P_0}(1+4tR/\sqrt p)
      \le D_0^{-1/4+o(1)}
\]
uniformly: \(4tR/\sqrt{P_0}=o(1)\) and \(\omega(|n|)\le2\log D_0/\log 2\). This proves (6), including possible repetitions under the auxiliary independent draws, which contribute zero when s exceeds one.

One more Hölder inequality against the indicator that all s indices are in \(\mathcal E\) gives
\[
 \sum_{\mathbf d\ {\rm distinct}\ \in\mathcal E^s}\mathscr P(\mathbf d)
   \ll (T+O(1))^s (C_2\eta_H)^{s(1-1/t)}
   \le (C_3T\eta_H)^s ,                                           \tag{7}
\]
because \(\eta_H^{-1/t}\le e\). This avoids the square-root loss in the sparsity parameter.

## 4. Common exception count and reassembly

For \(R_q=\#\{d\in\mathcal E:dq+h\text{ prime}\}\), sum \((R_q)_s\) over q, with the additional test if required. For \(R_q>T/(L\log H)\), the summand is at least \((T/(2L\log H))^s\) since \(T/L\) exceeds every fixed log power. Thus (5) and (7) bound the number of such q by
\[
 \ll Y\left(\frac{C_4G(u)s\log H}L\right)^\sigma
              (C_4s(\log H)^2\eta_H)^s
 \ll Y\left(\frac{G(u)}L\right)^\sigma
                    \exp(-\tfrac12 s\log\log H).                   \tag{8}
\]
Here \(s\ll H/(\log H)^{4K}\), and the base before the exponent s is only \(O(1/\log H)\). Both bounds are uniform for every permitted affine test.

Define the exceptional set by the previous absolute exceptions and **any** test failing the displayed threshold on \(R_q\), independently of u,v. For \(\sigma=1\) count the intersection of this very same set with the affine prime condition, not the union over u,v. On each slab absorb \(\exp(O(s))\) tests into (8); then sum over \(O(\ell^3)\) slabs, using \(s\ge s_0/2\) and \(s_0/\log\ell\to\infty\). This proves (2). Since \(0\le1-W\le1_{\mathcal E}\), reinserting the missing primes now costs relative \(O_B(1/\log H)\) and replacing a constant denominator by the integral is harmless. Bracketing I on at most two adjacent meshes costs relative \(O(e^{-s(H)})\). This proves (1).

**Limit.** A single prescribed \(d\), as well as a pair of prescribed shifts hitting primes at a common d, are not obtained. When \(H\ll\ell\) the simultaneous test ranges shrink and the relative exceptional estimate is weaker than every fixed log-power saving. The second estimate in (2) is an upper estimate for *failures* on prime or affine-prime rows; their row main term is still (1), not a new independence hypothesis.
