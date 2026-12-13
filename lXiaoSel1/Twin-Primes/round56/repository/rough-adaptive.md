# R56 · Parity at nearly logarithmic quotient scale

Uses the arithmetic setup of [R55 rough-parity](../../round55/lead/rough-parity.md) with the simultaneous-test and collision argument of [R55 adaptive-tests](../../round55/repository/adaptive-tests.md). The shift input remains [Hughes v1, Theorem 36](https://arxiv.org/html/2612.15815v1#S10) **as stated**, not our modified transfer. We need a classical zero-free region to handle the full progression range in the signed model. The only possible exceptional family concerns the **test modulus m**, not the real height q.

## 1. Statement

Fix \(h\ne0\) integral and \(A,b,\tau,C\ge0\). Let \(Y<q\le2Y,\ L=\log Y,\ \ell=\log L\). A fixed K is chosen as in adaptive-tests with its precision constants enlarged below. Use
\[
 H=\frac{\log D}{\max(\ell,\log(2z))},\qquad
 s(H)=\min\{\ell,H/(\log H)^{4K}\},\qquad
 H_0\in[(\log\ell)(\log\log\ell)^{4K+1},\,\ell^2],\quad s_0=s(H_0).
\]
The tests are
\[
 \ell H_0\le\log D\le\ell^3,\quad z\ge1,\quad H\ge H_0,\qquad
 I\subset(D,2D],\quad |I|\ge D\exp(-b\,s(H)),\quad m\le\exp(\tau s(H)),
 \quad(q,h)=(qr+h,m)=1 .
\]
Write \(G(v)=v/\varphi(v)\), \(G_z(v)=\prod_{p\le z,\,p\mid v}(1-1/p)^{-1}\), \(\lambda(d)=(-1)^{\Omega(d)}\); the product \(\mathcal D_z\) is as in rough-parity §1: on \(d=r+mn\) exclude the roots of \(qd+h=0\bmod p\), also those of \(d=0\bmod p\) for \(p\le z\), and multiply \((1-j_p/p)/(1-1/p)\) over primes, \(j_p\) the number of distinct forbidden roots in n.

There is **one** exceptional set of q with the two bounds
\[
 |\mathcal X|\ll Ye^{-As_0},\qquad
 |\{q\in\mathcal X:uq+v\ {\rm prime}\}|
      \ll YG(u)L^{-1} e^{-As_0}
 \quad (1\le u\le L^C,\ |v|\le L^C,\ (u,v)=1).                     \tag{1}
\]
The second is uniform per affine restriction, not a union over u,v. Outside this set all tests simultaneously give, for each \(\epsilon=\pm1\),
\[
 \#\{d\in I\cap(r+m\mathbb Z):P^-(d)>z,\ \lambda(d)=\epsilon,\
                  qd+h\ {\rm prime}\}
   =\frac{\mathcal D_z}{2m}\left(1+O(1/\log H)\right)
                     \int_I\frac{dt}{\log(qt+h)},                    \tag{2}
\]
except that at each Y we may have to omit all m with \((m,f)>f^{2/3}\) for **one** possible primitive real conductor f satisfying \(f>\ell^N\) eventually for every fixed N. Thus no omission of m up to any fixed power of \(\ell\) is needed. For the **unsigned** sum of both signs, (2) added over the signs is valid without omitting any m. If the local product vanishes the count is zero. When positive, uniformly
\[
       \mathcal D_z\gg G_z(m)/\log(2z),                              \tag{3}
\]
since a prime \(p\mid m\) contributes \(G(p)\) and the other odd primes up to z contribute at least \((p-2)/(p-1)\). This result covers e.g. \(z=D^{1/(\log\ell)^2}\) if \(\log D\ge\ell(\log\ell)^2\). It does **not** count prime d, let alone \(d=1\).

## 2. A truncated mean-value estimate

Split D into dyadic slabs \(D_0<d\le2D_0\), and split \(\log(2z)\) into dyadic ranges \([a,2a)\), starting at \(a=1/2\). Use the local parameters
\[
 U=\max(\ell,2a),\quad H'=(\log D_0)/U,\quad s=\lceil s(H')\rceil .
\]
For any touching parameters, \(H'\ge H/3\), \(s\ge s(H)/4\) eventually. In particular
\(s/\log\ell\to\infty,\ H'/s\to\infty,\ s\le\ell+1\).
Here and below constants in \(O(\cdot)\) do not depend on the dyadic pair. Let \(\log V=(1+o(1))\log D_0\). For modulus l and reduced class c write \(\Sigma(V;l,c)\) for the sum of \(\lambda(n)\) in that class up to V, **with the character induced by the possible exceptional primitive character omitted** in the expansion into characters modulo l. If the primitive character does not exist or \(f\nmid l\), omit nothing. For every prescribed fixed N needed in the proof we have
\[
             \sum_{l\le V^{.01}}\max_{(c,l)=1}|\Sigma(V;l,c)|
                     \ll_N V e^{-Ns}.                              \tag{4}
\]
The exceptional primitive character can be chosen once for all dyadic pairs and endpoints.

Here are the details, since ordinary fixed-log-power savings at scale V would not suffice. Repeat rough-parity §2 first with \(\mu\), moduli \(l\le V^{.02}\), and conductor cutoff \(R=\exp((N+20)s)\). For primitive conductors above R the convolution identity there, Perron and the large sieve give \(\ll V(\log V)^{O(1)}/R+O(V^{.3})\), unchanged after deleting any one induced character, as all individual character sums were majorized in absolute value. This suffices since \(\log\log V\ll\log\ell=o(s)\).

For the smaller conductors set \(T_*=\exp((10N+400)s)\). Apply [Landau–Page, Ford–Green–Konyagin–Maynard–Tao, Lemma 7.1](https://arxiv.org/pdf/1412.5029#page=32) with one common conductor bound \(\exp((2N+100)\ell)\). There is a constant \(c_N>0\) such that the strip \(\Re w\ge 1-10c_N/\ell,\ |\Im w|\le 2\exp((20N+900)\ell)\) is zero-free for these primitive characters apart from one possible real character. Only retain that exception if its zero lies in this strip. Its conductor exceeds \(\ell^M\) for every fixed M by the ineffective Siegel bound (equivalently use the argument of [R52 exceptional-rows §2](../../round52/correlation/exceptional-rows.md) with width \(10c_N/\ell\)). Include the usual zeta zero-free region for the principal character. On the smaller strip \(\Re w\ge1-c_N/\ell,\ |\Im w|\le T_*+1\), the nonexceptional reciprocal L-functions for conductors at most R are \(\ll\ell^{O_N(1)}\). Indeed on a disk of radius \(6c_N/\ell\) centered at \(1+2c_N/\ell+it\) the L-function itself is \(O_N(\ell)\): truncate at \(\exp((30N+1200)\ell)\) and bound the tail by periodicity. For zeta use the sum-integral formula and remove the pole by \((w-1)/(w+1)\). At the center, the logarithm is \(O_N(\log\ell)\) by absolute convergence, choosing the corresponding branch. Borel–Carathéodory on the disk of radius \(4c_N/\ell\) gives the claimed bound, and farther right use absolute convergence.

For the primitive \(\mu\)-sum at any \(V'\in[\sqrt V,V]\), shift Perron at height \(T_*\) from \(1+1/\log V'\) to \(1-c_N/\ell\), with the endpoint moved to a half-integer. Including the ordinary \(O(1+V'\log(2V')/T_*)\) truncation, the relative bound is
\[
 \ll \ell^{O_N(1)}
        \left(e^{-c_N\log V'/\ell}+T_*^{-1}\right)
       \ll e^{-(5N+150)s}.
\]
Here \(\log V'/\ell\gg H'\gg s\), with the last ratio tending to infinity. Lifting to l costs at most \(G(l)\) by the smooth-divisor convolution in rough-parity §2 and \(V^{-1/4+o(1)}\) in the tail. Even \(R^2\) characters per modulus and \(\sum_{l\le V}1/\varphi(l)\ll\log(2V)\) are affordable. Finally pass to \(\lambda\) by \(\lambda(n)=\sum_{j^2\mid n}\mu(n/j^2)\) as there: in the reduced-character expansion the same character is deleted on both sides, and \(j\le V^{.03}\) keeps the endpoint between \(V^{.94}\) and V. All estimates just given hold unchanged for this enlarged endpoint range (in particular \(\log(V^{.94})/\ell\gg H'\)); the larger j tail is \(O(V^{.98})\) even with the single deleted character handled trivially. This proves (4).

## 3. Signed and unsigned model on a test

Use \(\lceil e^{(6b+8)s}\rceil\) equal d cells in a slab, any nonempty interval \(I_0\) of consecutive cells, and \(m\le e^{4\tau s}\). Thus \(T=|I_0|/m\gg D_0 e^{-(6b+4\tau+8)s}\). Use a fixed N larger than \(100(1+b+\tau)\) in (4). Choose a fixed sufficiently large projection precision P, e.g. \(P=10^4(1+A+b+\tau+C)\), in [R54 reverse-moment §1](../../round54/correlation/reverse-moment.md); take the constants in Hughes with \(4P,\theta=1/4,\kappa=1/10\) and choose \(B_2>B_1+P+4\tau+20,\ w=L^{B_2}\) as there.

On any admissible progression, the two sums over \(d\in I_0,\ d\equiv r(m),\,P^-(d)>z\) of \(\Lambda_w(qd+h)\), respectively \(\lambda(d)\Lambda_w(qd+h)\), equal
\[
                    T\mathcal D_z,\qquad 0
       \quad\text{up to additive }O(T\ell^{-20}).                 \tag{5}
\]
Only the second estimate requires the modulus restriction. As in rough-parity §3, take the union of the forbidden roots through w and z. On a nonempty test primes dividing m have no remaining exclusion. The sum of forbidden probabilities is at most \(10\log\ell\) eventually since \(\log(2z)\le\ell^3\). Take adjacent Bonferroni orders about \(1000\log\ell\) so the truncation gap is \(\ll \ell^{-100}\) times T plus floor errors. This gap suffices also for signed tests by positivity of the gap. The moduli are at most
\[
       V_0=\max(z,w)^{1000\log\ell+3}=D_0^{o(1)}
\]
since \(H'/\log\ell\to\infty\); floor costs are \(D_0^{o(1)}\) even with two roots per prime. The unsigned omitted Euler tail at \(p>w\) is \(1+O_h(L/w)\), by the two-root comparison of rough-parity. In particular the corresponding additive error fits (5), since \(\mathcal D_z\ll G(qm)\ll\ell\).

For the signed sum write \(g=(m,r)\); as in that same proof each squarefree modulus splits into \(f_1 f_2\), according as the selected root in d is zero or nonzero. Then \(d=g f_1 n\), with n in one reduced class modulo \(l=(m/g)f_2\), and the sign is \(\lambda(g f_1)\lambda(n)\). For fixed \(f_1\) the moduli l are distinct. Apply (4) at the two scaled endpoints for each \(f_1\), then sum with the weight \(1/f_1\) from the endpoint size; the total including normalization is
\(\ll \ell^{O(1)}D_0 e^{-Ns}\), which suffices.

For the deleted character use the **actual interval length**, not a full endpoint. Its absolute cost, including the \(O(\ell)\) normalizer, is at most
\[
 \ll \ell\sum_{f_1,f_2\le V_0,\ f\mid (m/g)f_2}
                 \frac{|I_0|/(gf_1)+1}{\varphi((m/g)f_2)}
 \ll T\ell^{O(1)}
       \sum_{\substack{f_2\le V_0\\ f'\mid f_2}}\frac1{f_2}
       +D_0^{o(1)},\qquad f'=f/(f,m/g).
\]
Indeed there is just one induced character per modulus and all totient ratios here are \(\ell^{O(1)}\). The last harmonic sum is \(\ll\ell^3/f'\). Since \(f'\ge f^{1/3}\) for retained m, this is negligible to every fixed power of \(\ell^{-1}\). This proves (5).

## 4. Pay the same roughness on the missing set

At each dyadic pair in §2 take consecutive bands beginning at logarithm \(F U\), \(F>C_{\flat}+B_2+20\). Double their starting logarithms as in adaptive-tests, stopping at the largest endpoint \(Z_1\) with
\[
                  \log Z_1\le\frac{\log D_0}{1000\log H'}.
\]
These bands all exceed w and every z in the pair. Their four starts are \(O_F(\ell^3)\) and so are allowed in Hughes v1. The number of bands tends to infinity and is \(O(\log H')\). Use the same first-successful-color W; put \(\eta=(\log H')^{4K-3}/H'\). For any z in this pair with no local obstruction,
\[
 \sum_{\substack{d\in I_0,\ d\equiv r(m)\\P^-(d)>z,\ W(d)<1}}
                \Lambda_w(qd+h)
                    \ll T\mathcal D_z\,\eta.                        \tag{6}
\]
Also with \(z_-=\max(1,e^a/2)\),
\[
 \mathcal E=\{d\in I_0\cap(r+m\mathbb Z):P^-(d)>z_-,\,W(d)<1\},
 \qquad |\mathcal E|\ll T\eta\frac{G_{z_-}(m)}{\log(2z_-)}.          \tag{7}
\]
For both inequalities, repeated primes cost at most \(O(\ell(T L^{-F}+Z_1))\). Otherwise at most \(4(K-1)\) bands are occupied. Exclude all primes of all unlisted bands, costing a survival fraction \(O_K(FU/\log Z_1)\) per allowed list, which is \(O_K((\log H')/H')\). There are \(O_K((\log H')^{4K-4})\) lists. Multiply the nonnegative upper Bonferroni polynomial of §3 by a separate one of even order just above \(100\log H'\) on these unlisted bands. The latter has forbidden reciprocal sum at most \(2\log H'\), so its expectation is bounded by twice its local product. Combined moduli have scale at most \(D_0^{.11}\), and all CRT floor errors are negligible even summing up to that modulus and allowing at most the modulus in root choices. With no model primes, the original survival product is at most \(O(G_{z_-}(m)/\log(2z_-))\); a forced excluded root makes the set empty. This proves (6)–(7).

Apply adaptive-tests §§3–4 to (7), with s distinct positions and its optional affine test. The estimates (4)–(7) there remain valid with \(P_0=(2H')^8\) and Hölder exponent \(t=\lceil10\log\ell\rceil\) instead of \(\lceil\log H'\rceil\). Indeed \(t=O(H')\), \(4tR/\sqrt{P_0}=o(1)\) for \(R=O((s+1)^2)\), and both \(\eta^{-1/t}\) and \((\log(2z_-))^{1/t}\) are bounded. Use the threshold
\[
        \frac{T}{L\log H'}\,\frac{G_{z_-}(m)}{\log(2z_-)}
\]
for the true prime count on \(\mathcal E\). It still exceeds \(2s\) by arbitrarily large factors. The last fraction cancels the identical fraction in the density (7); the base in the s-th moment bound is again \(O(1/\log H')\). Thus the bad q obey (8) of adaptive-tests with \(H',s\), for either choice of affine test. This pays all \(\exp(O(s))\) d tests; the remaining \(O(\ell^3\log\ell)\) dyadic pairs are paid using \(s_0/\log\ell\to\infty\). Importantly no union over finer z tests occurs in this step. For every z in this pair the threshold is \(\ll T\mathcal D_z/(L\log H')\) by (3) and monotonicity of \(G_z(m)\).

## 5. Transfer and interpolation

Use R54 reverse-moment (2) as in rough-parity §4 at each test; the chosen bands are above z, so the sign on the selected a is simply \((-1)^K\) in the signed transfer and the roughness condition acts only on the complementary factor. All other hypotheses, including prime-by-prime multiplicativity for the Perron cutoffs, are unchanged. For this projection alone use also the following finer z grid. Keep every change up to \(L^{4\tau+4}\), and thereafter group consecutive primes within a dyadic pair in blocks of reciprocal mass \(\le\ell^{-2}\), using the same greedy endpoints as rough-parity. There are at most \(O(1+\ell^2\log\ell)\) such blocks per pair; consecutive coarse endpoints with no primes cause no change. Above that cutoff a step changes a positive local product by relative \(O(\ell^{-2})\) and no new local impossibility can start. Threshold \(T L^{-2}\) and the same removal of prime powers as in R54 suffice off \(O(YL^{-A-5})\) q even after this polynomial grid union, by the choice of P.

Subtract or add the two weighted log counts in (5)–(6), divide by \(2(\log(YD_0)+O_h(1))\), and restore the missing true primes by §4. The relative error is \(O(1/\log H')\). Bracket each of the **two positive parity counts** between adjacent z grid values and between d mesh values on the at most two affected slabs. The relative length error is \(O(e^{-s(H)/2})\). These estimates imply (1) and (2) since \(H'\asymp H\); in particular the absolute q-exceptions at projection fit both bounds in (1) by \(s_0\le\ell\). The small end costs a shrinking simultaneity range rather than a claim for individual prescribed q.
