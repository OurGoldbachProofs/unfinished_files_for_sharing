# R92s.5 · All translated subgroups of power size, including the missing middle

**Paper theorem; no priority claim.** Write \(m=p-1,\Gamma=\mathbb Z/m\), \(\xi\) primitive modulo the odd prime p. Use the notation of [translated-legs](translated-legs.md). Fix \(0<\epsilon\le.01\), \(\lambda=\min(\epsilon/200,\delta/5)\), \(\kappa=\lambda/1000\), where \(\delta\) is the R91 Sidon saving.

1. Uniformly on **every** translate \(T=t_0+R\Gamma,\ R\mid m,\ |T|\ge p^\epsilon\), the original [translate (1)](translate.md) holds with \(\eta=\lambda\):
\[
       \mathbb E_{t\in T}\sum_{l\bmod m}
       \left|\sum_{v\bmod m}e_m(tv^2+lv)e_p(c\xi^v)\right|^6
                 \ll_\epsilon p^{9/2-\lambda},\qquad c\ne0 .         \tag{1}
\]
In fact the summand summed over l is independent of c, so all but \(O_\epsilon(|T|p^{-\lambda/2})\) curvatures work simultaneously for all modulations and all nonzero frequencies at threshold \(p^{3/4-\lambda/12}\).
2. For **each fixed** \(A,B\) with \(\max_{r=A,B,A+B}(r,m)\le p^\kappa\), the six-leg test of translated-legs also holds on every such T: outside \(O_\epsilon(|T|p^{-\kappa})\) curvatures,
\[
     |\mathcal T|\ll_\epsilon p^{1/4-2\kappa}.
                                                                        \tag{2}
\]
Here any one of \(a,b,f,\widehat a,\widehat b,\widehat f\) is the normalized chirp \(m^{-1/2}e_m(tx^2+lx)\), the other two vectors are arbitrary in the counting unit ball, \(c\ne0\) arbitrary, all l allowed. One exceptional subset suffices for these choices. We do not take a union over all slopes.

The middle common-divisor range in R92s.3 is closed by applying fourth-moment orthogonality **inside one ordinary difference**, not by strengthening the multidifference input (3) in that paper. Frequencies constant on a multiplicative coset are still averaged with their correct dependence on the coset label.

## 1. A coset estimate with a moving character

Let \(a\mid m,\ w=w_*+a u\bmod m\) for uniform \(u\bmod n=m/a\). Put \(d=(w_*,a),\,N=m/d\), so \(n\mid N\). Fix a positive integer e coprime to d; e need not be a unit modulo m. Write \(H=\langle\xi^{eN}\rangle\) of order d, \(Z_t=\xi^{et}H\) for \(t\bmod N\). Let \(\chi\) be defined by \(\chi(\xi)=e_m(1)\); extend every character by 0 at 0. Define
\[
 A_j(t,w)=\mathbb E_{z\in Z_t}\chi^{-wt}(z-1)\chi^j(z).
\]
The magnitude is determined by \(j\bmod d\), and \(wt\bmod m\) is well-defined because \(d\mid w\). Then
\[
 \boxed{\qquad
   \mathbb E_{w,t}\max_{j\bmod d}|A_j(t,w)|^4
          \le {2\over d}+{2 e\,\tau(n)\over\sqrt n} .\qquad}             \tag{3}
\]

Indeed replace the maximum by the sum over j. Orthogonality on H forces \(z_1 z_2=z_3 z_4\); use \((z_1,z_2,z_3,z_4)=(xz,yz,xyz,z)\) with \(x,y\in H,\ z\in Z_t\). The factor d from the j-sum exactly cancels the lost draw. Omit points where any of these four arguments equals 1. What remains before the w-average is the normalized average of \(\chi^{-wt}\) evaluated at
\[
                    F_{x,y}(z)=\frac{(xz-1)(yz-1)}{(xyz-1)(z-1)} .
\]
The two cases \(x=1\) or \(y=1\) cost at most \(2/d\) in total. Otherwise \(F_{x,y}\) is nonconstant: numerator and denominator have identical constant and leading terms, with their linear coefficients differing by \((x-1)(y-1)\). For fixed t, averaging in w costs in absolute value at most the indicator that \(F_{x,y}(z)\) belongs to the subgroup of order \(mr/n\), \(r=(t,n)\). This is the kernel of \(\chi^{at}\); the residual unit phase need not be constant in z.

Group by \(r\mid n\). The share of this group is at most \(1/r\). Alternatively, retain its target subgroup but remove the restriction on t; the distribution of z under the unrestricted \((t,z)\) is that of \(\xi^{e v}\) for uniform \(v\bmod m\), with largest atom \((e,m)/m\). For each prescribed target the equation is of degree at most two and not identically zero. Hence the cost for this r is at most \(\min(1/r,2er/n)\le 2e/\sqrt n\). This proves (3). It also shows why a bound obtained by treating the label and character as independent would not justify this step.

## 2. Direct phases on an enlarged modulus

Use \(M=Dm\), \(S_D(K,l)\) and \(G_D(K,l)\) of [R91b §1](../../round91/lead/chirp.md). We prove the following extension of [translated-legs (2)](translated-legs.md):
\[
 \boxed{\quad
 \mathbb E_{K\bmod M:\,K\equiv K_0\bmod B_0}
       \sum_{l\bmod M}|S_D(K,l)|^6\ll_\epsilon D^6p^{9/2-\lambda}
 \quad}                                                              \tag{4}
\]
for \(D\le p^{42\kappa}\), **any** \(K_0\), \(B_0\mid m,\ m/B_0\ge p^\epsilon\).
Partition once more modulo \([D,B_0]\). In each child fix \(g=(D,2K),\ e=D/g\). Then \(w=2K/g\bmod m\) is uniform on a translate with \(a=(2[D,B_0]/g,m),\ n=m/a\ge p^{\epsilon/2}\). Use d and N of §1 on this child. Since \((2K/g,e)=1\), also \((d,e)=1\).

If \(d\le p^{.10}\), the proof of translated-legs §1 applies unchanged: the only use of its gcd and lift hypotheses was to ensure \(n\ge p^{\epsilon/2}\), \(d\le p^{1/4-\epsilon/2}\). In particular this invokes the original Katz-based small-d estimate for \(n<p^{.51}\), and the signed projection estimate for larger n.

Now suppose \(d>p^{.10}\). Write \(h\) for one additive difference in the full modulus M. In \(|S_D(K,l)|^2\) its term is
\[
 e_M(Kh^2+lh)\sum_{x\bmod M}e_M(2Khx)e_p(c(\xi^h-1)\xi^x).
\]
Increments with \(\xi^h=1\) cost at most \(DM\). In the others the inner sum vanishes unless \(D\mid2Kh\), i.e. \(h=ev,\ v\bmod gm\). It is then
\[
       D\sqrt p\,g_1(wv)\chi^{-wv}(c)\chi^{-wv}(\xi^{ev}-1),\qquad
       g_1(s)=p^{-1/2}\sum_{u\in\mathbb F_p^\times}\chi^s(u)e_p(u).
\]
The last character vanishes at zero, so we can sum this expression over all v without removing the already charged increments.

Group v as \(t+Nz\), \(0\le t<N,\ z\bmod gd\). The index \(wv\) is fixed modulo m. The phase \(e_M(Ke^2v^2+lev)\) is a constant times a character in z, since \(M\mid2Ke^2N\); it is periodic by the original lift. The map \(z\mapsto\xi^{eNz}\) has image H of size d. A character either averages to zero on the kernel or descends to a character on H. Since \(|g_1|\le1\), this proves uniformly in l,c that
\[
 |S_D(K,l)|^2\le D^2m+Dg m\sqrt p\,\mathbb E_{t\bmod N}\max_j|A_j(t,w)|.
\]
Even if l changes with K, (3) bounds the mean of the right side by
\(O_\epsilon(D^2p^{3/2-\lambda})\):
here \(d^{-1}\le p^{-.10}\), \(e\tau(n)/\sqrt n\le p^{42\kappa-\epsilon/4+o(1)}\).
Finally, by orthogonality in l,
\[
     \sum_l|S_D(K,l)|^4\le M\{DM^2+M D^2p\}\le2D^4p^3 .
\]
This is the same differencing formula before applying the outer triangle inequality, with squared inner magnitudes. Multiplication by the squared maximum proves (4). Setting \(D=1,B_0=R\) gives (1).

## 3. The inverse phase when its gcd is large

We record a **pointwise** companion for the Gauss side. Keep \(g,e,w\) for a single K and put \(d'=(w,m),\,N'=m/d'\). Then \(r=(2K,M)=g d'\). We claim
\[
         |G_D(K,l)|^2\ll D^2m+Dgm\sqrt p\,(e/d')^{1/4}.                \tag{5}
\]
The difference term now has inner sum
\(\sum_{x\bmod M} e_M(2Khx)g_c(x+h)\overline{g_c(x)}\), again forcing \(h=ev\). By the expansion of the two Gauss sums this is
\[
          D\,{m\over p}\sum_{u\in\mathbb F_p^\times}
                       \chi^h(u)e_p(c(1-\xi^{wv})u).
\]
When \(\xi^{wv}=1\) this vanishes unless \(m\mid h\), an aggregate cost at most \(D^2m\). Otherwise its value is \(D(m/\sqrt p)g_1(h)\chi^{-h}(c(1-\xi^{wv}))\).
In the group \(v=t+N' z\) the last factor is a constant times a character in z. The exterior quadratic phase is also such a modulation by the same divisibility as above. The h values at fixed t are uniform on \(et+J\), with \(J=eN'\Gamma=N'\Gamma\), of order \(d'\).

For \(B_J\) of [translate §2](translate.md) we have the elementary estimate
\[
               \mathbb E_{\rho\in\Gamma} B_J(g_1;\rho)\le 2/|J|.
\]
Indeed this is the mean over \(u\in J\) of
\(\sum_{\psi\in J^\perp}|\widehat{\Delta_u g_1}(\psi)|^2\)
with normalized Fourier transform on \(\Gamma\). For \(u=0\) use Parseval and \(|g_1|\le1\); for \(u\ne0\) every Fourier coefficient has modulus at most \(p^{-1/2}\) by the inner Gauss calculation just given with a freely chosen linear modulation. Since \(B_J\) is nonnegative and J-periodic, the restricted \(et\) average is at most e times the full mean. The fourth root controls the mean of the maximal Fourier coefficient on the coset. This gives (5), including when r is not a small power of p.

In fact for \(D=1\) this gives the clean bound \( |G_1(K,l)|\ll p^{3/4}(2K,m)^{-1/8}\) by absorption of the first term. This companion does not give the same individual small-gcd bound, nor is a large gcd on the Gauss side the same as one on the direct side under quadratic completion.

## 4. Returning all six legs to the original T

Use the one lifted slope and the exact table of R91b §2, as in [translated-legs §2](translated-legs.md). In particular \(D\le2p^{3\kappa}\), each \(K\bmod m=U t\) has \((U,m)\le p^{5\kappa}\), and \(K\bmod M\) lies in \(K\equiv U t_0\bmod R\). The direct exceptional count at \(p^{3/4-\lambda/12}\) is \(O_\epsilon(|T|p^{5\kappa}D^7p^{-\lambda/2})\) by (4).

For each of the other three lines use (5) whenever \(r>p^{35\kappa}\). In this case \(e/d'=D/r\le 2p^{-32\kappa}\), so
\[
           |G_D(K,l)|\ll D p^{3/4-4\kappa}.
\]
No exception is discarded in this case. Otherwise follow the inverse argument in translated-legs §2 on each \(r\mid M\): at modulus \(D'm,\ D'=2rD\le4p^{38\kappa}\le p^{42\kappa}\), the new curvature lies in one class modulo \(R'=R/(R,r)\), of size \(D'(R,r)|T|\). At most \(2D^2p^{5\kappa}\) original t map to any one output. By (4) the number failing at the same threshold is at most
\[
         O_\epsilon(\tau(M)|T|p^{(6+5+7\cdot38+35)\kappa-\lambda/2})
                       \ll_\epsilon |T|p^{-\kappa}.
\]
Union over the six lines; each Schur cost is at most \(2p^\kappa/(D\sqrt m)\) times the corresponding complete sum. Thus (2) follows. The argument selects neither a new slope nor a new T after choosing an exceptional t.

The permitted support in **curvature space** is much larger than a global-exception comparison would allow, but the unweighted dense complement and the twin-prime estimate are not consequences of this result. Finite checks: [all_translates_check.py](all_translates_check.py).
