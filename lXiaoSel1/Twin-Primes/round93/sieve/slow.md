# R93s · Every translated subgroup, no lower cutoff on its growth

This strengthens [all-translates](../../round92/sieve/all-translates.md). We track the gain against the **number of curvatures**, not against the ambient modulus. Neither \(\tau(p-1)\) nor any other \(p^{o(1)}\) error is harmless on that scale.

## 1. Claim

Let \(p\) be an odd prime, \(m=p-1,\Gamma=\mathbb Z/m\), \(\xi\) primitive modulo p. Put
\[
  0<\delta\le 1/10\ \text{as in [R91 Sidon (1)]},\qquad
  \lambda=\min(1/256,\delta/5),\qquad \kappa=\lambda/1000 .
\]
For **every** \(R\mid m,\ T=t_0+R\Gamma,\ H=m/R\), uniformly for any nonzero \(c\bmod p\), write
\(S(t,l;c)=\sum_{v\bmod m}e_m(tv^2+lv)e_p(c\xi^v)\). Then
\[
       \mathbb E_{t\in T}\sum_{l\bmod m}|S(t,l;c)|^6
                    \ll p^{9/2}H^{-\lambda}.                          \tag{1}
\]
In particular at most \(O(H^{1-\lambda/2})\) elements can fail
\(\sup_{l,c\ne0}|S(t,l;c)|\le p^{3/4}H^{-\lambda/12}\), where l can be zero. The sum over l in (1) is independent of c by translating v.

For each \(A,B\) with \(\max_{U=A,B,A+B}(U,m)\le H^\kappa\), there is an exceptional subset of T of size \(O(H^{1-\kappa})\) such that for every remaining t,
\[
 \left|\sum_{i,j\in \Gamma} g_c(i-j) a_i b_j f_{Ai+Bj}\right|
                       \ll p^{1/4}H^{-2\kappa}.                      \tag{2}
\]
As in [R91b](../../round91/lead/chirp.md), \(g_c(s)=p^{-1/2}\sum_v e_m(sv)e_p(c\xi^v)\), the Fourier signs are \(+,-,-\), normalization unitary, all vectors in counting unit balls. Any one of \(a,b,f,\widehat a,\widehat b,\widehat f\) is \(m^{-1/2}e_m(tx^2+lx)\). The same exceptional set works for all six choices, modulations, nonzero c and both other vectors arbitrary. It may depend on the slope. All losses in (1)–(2) tend to zero relative to their baseline whenever \(H\to\infty\), however slowly. This does not imply a gain for every individual curvature. For bounded H, (1) has the trivial exponent (Gauss differencing in [translate §1](../../round92/sieve/translate.md) gives the fourth moment and \(|S|^2\ll p^{3/2}\)); the exceptions in (2) can then be all of T. We suppose H large.

## 2. Keep the ambient losses out of the small group

We use the exact lifts and input estimates of [all-translates §§1–2](../../round92/sieve/all-translates.md), [translated-legs §1](../../round92/sieve/translated-legs.md), [translate §§2–3](../../round92/sieve/translate.md). In particular these include [R92a literature (4)](../../round92/literature/multifold.md) and [R92b literature (1),(3)](../../round92/literature/powers.md), with the latter relying on [R91 Sidon](../../round91/lead/sidon.md).

With \(D\le H^{42\kappa}\), \(M=Dm,\ B_0\mid m,\ m/B_0\ge H\), and any residue \(K_0\), we prove
\[
 \mathbb E_{K\bmod M:\ K\equiv K_0\ (B_0)}\sum_{l\bmod M}
 \left|\sum_{v\bmod M}e_M(Kv^2+lv)e_p(c\xi^v)\right|^6
                     \ll D^6 p^{9/2} H^{-\lambda}.                  \tag{3}
\]
On each class modulo \([D,B_0]\) use \(g=(D,2K),e=D/g,\ w=2K/g\) uniform modulo m on \(w_0+a\Gamma\), where \(a=(2[D,B_0]/g,m)\). Put \(n=m/a\ge H/(2D)\ge H^{.95}\), \(d=(w_0,a)\), \(b=a/d\). The three cases pay as follows:

* If \(d>p^{.1}\), the coset fourth moment [all-translates (3)] gives relative charge in (3) at most
\(O(p^{-1/2}+(2/d+2e\tau(n)/\sqrt n)^{1/4})\).
Indeed the fourth moment in l is \(\le 2D^4p^3\), and the mean squared supremum is at most \(D^2m+Dgm\sqrt p\) times the respective bounds 1 and the fourth root. Here \(e\le H^{42\kappa}\) and \(\tau(n)\ll n^{.01}\); the charge is \(O(H^{-.025})\).

* If \(d\le p^{.1},\ n\ge p^{.51}\), the positive count in [translated-legs §1] gives \(O(p^{-\delta/5}+p^{-.01+o(1)})\) relative to \(D^6p^{9/2}\). This is the one place where the ambient \(p^{o(1)}\) divisor losses are used. They are absorbed by \(p^{-.01}\) before comparison with \(H^{-\lambda}\). In particular this case retains the estimate after adding back the centering term, not just its signed version.

* For \(d\le p^{.1},\ n<p^{.51}\), the exceptional zero increments in the lifted moment [translated-legs (3)] cost \(O(D^6p^4)\). The Jacobi-to-Gauss error in [translate §3] relative to \(D^6p^{9/2}\) is
\[
 \ll\tau(n)(d/m+\sqrt p\,d^2 n/m^2)\ll p^{-.77}.
\]
We give the remaining loss after the two applications of fourth moments explicitly. The right side of [translate (6)] after averaging and taking the fourth power is controlled by the normalized mean of \(B_{dn\Gamma}(\Delta_{ahx}\Delta_{akx}g_1;wx)\) over \(x\bmod m,\ h,k\bmod n,\ w\in w_0+a\Gamma\). Here \(g_1\) is the Gauss sequence above, distinct from the integer g. Throw out \(r=(x,n)>n^{1/4}\), costing \(\tau(n)n^{-1/4}\). For each smaller r the differences are uniform in \(ar\Gamma\); remove the restriction on x **after** this averaging, using nonnegativity. The index \((w,m)/d\) of the new base point image in \(d\Gamma\) averages at most \(\tau(n)\). Apply [translate (3)] to the groups of orders \(b,n/r\); for the smaller and larger orders \(i,j\),
\[
 i\ge n^{.74},\quad j\ge\sqrt{m/(dr)},\qquad
 d\sqrt p/j^2\ll p^{-.3} n^{.25}\ll n^{-.33},\qquad
 d/j\ll p^{-.35}n^{.125}\ll n^{-.33}.
\]
Here \(b\gg p^{.39}\) and \(n<p^{.51}\). The whole mean is therefore \(\ll\tau(n)n^{-1/4}+\tau(n)^2(n^{-.74}+n^{-.33})\ll n^{-.2}\). Taking two fourth roots gives \(n^{-1/80}\), enough by the bound for n. Crucially we have charged \(\tau(n)\) against **n itself**.

These three estimates prove (3) and hence (1), by \(D=1,\ B_0=R\).

## 3. Inverse multiplicities on the small scale

Apply [R91b §2] as in [all-translates §4] with \(H^\kappa\) in place of \(p^\kappa\). In particular \(D\le2H^{3\kappa}\) and each line \(K\bmod m=U t\) has \((U,m)\le H^{5\kappa}\). At threshold \(p^{3/4}H^{-\lambda/12}\) the direct exceptional count is \(\ll H\,H^{5\kappa}D^7 H^{-\lambda/2}\) from (3) with \(B_0=R\).

For the three Gauss lines, whenever \(r=(2K,M)>H^{35\kappa}\), [all-translates (5)] gives a pointwise bound \(O(Dp^{3/4}H^{-4\kappa})\), since \(D/r\le 2H^{-32\kappa}\). For smaller r the completion formula [R91b (4)] uses \(D'=2rD\le4H^{38\kappa}\le H^{42\kappa}\). Its curvature lies in one class modulo \(R/(R,r)\), containing at most \(D'rH\) values, and each output there has at most \(2D^2H^{5\kappa}\) original preimages, as proved in [translated-legs §2]. Do **not** sum with a factor \(\tau(M)\). There are at most \(H^{35\kappa}\) integers r in this range. Thus (3) bounds this exceptional count by
\[
    \ll H\cdot H^{(35+6+5+7\cdot38+35)\kappa-\lambda/2}
                 = H^{1-153\kappa}.
\]
This count suffices even after union over six lines. The Schur cost of each line is at most \(2H^\kappa/(D\sqrt m)\), giving (2). No assumption on the divisor count of the ambient group is needed.

The same proof handles any subcollection of T by retaining the original **absolute** exception count. It does not guarantee that a sparser individual selection avoids these exceptions, or a power gain in p when H is subpower. An integer correlation at fixed shift is not inferred.
