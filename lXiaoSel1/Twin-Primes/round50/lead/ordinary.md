# R50 · Ordinary odd multipliers: simultaneous prime rows in short intervals

**Status.** Research manuscript. The assertions below use a modification of the proof of [Hughes v1, §§3–9](https://arxiv.org/html/2612.15815v1#S3), **not** an application of his printed theorem with growing parameters. They are not claims for a prescribed multiplier or for twins. The main change relative to [R49](../../round49/repository/tensor-rows.md) is from specially selected products to *almost all ordinary odd integers* in a range.

## 1. Assertion and scope

Write \(L_0=\log Z,\ \ell_0=\log L_0\). Fix nonnegative \(b,\beta,A\). Suppose
\[
 e^{L_0^{.01}}\le D\le e^{L_0^{.03}},\qquad
 I\subset(D,2D],\qquad |I|\ge D L_0^{-b}.
\]
Except for \(o(|I|)\) odd \(d\in I\), for **each** \(h\in\{-2,2\}\) and **every** interval \((U,V]\subset(Z,2Z]\) of length at least \(Z L_0^{-\beta}\),
\[
 \#\{q\ \mathrm{prime}: U<dq\le V,\ dq+h\ \mathrm{prime}\}
   =\big(1+O(L_0^{-A})\big)\mathfrak S(d)
       \int_{U/d}^{V/d}\frac{dt}{\log t\,\log(dt+h)},                 \tag{1}
\]
where
\[
 \mathfrak S(d)=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
                 \prod_{p\mid d}\frac{p-1}{p-2}.
\]
The little-oh fraction is uniform in \(I,D\), with no claim of a rate. The error tolerance A concerns the rows that pass, **not** the proportion of exceptions. The same d works for both signs, not necessarily the same q. In fact if \(3\nmid d\), large solutions for opposite signs cannot have the same q by reduction mod 3. In particular (1) gives no conclusion for \(d=1\).

## 2. Uniform transfer with a linear cutoff budget

We give details of the dependence on the precision, essential for taking finitely many cutoffs. Use \(L=\log x,\ell=\log L\) with \(x\asymp Z\). Let H be any fixed real \(\ge1\). There exist fixed absolute constants \(M_0,B_0\), \(M_0>100 B_0\), such that in [cluster](cluster.md) with \(F=M_0 H,\ \mathfrak f=L^F,\ w=L^{B_0H}\), and any coefficients bounded by 1, one has
\[
 \left|\sum_{x<an-\nu\le2x}
       \xi(a)\gamma(n)(\Lambda-\Lambda_w)(an-\nu)\right|
              \ll_H x L^{-900H}.                                  \tag{2}
\]
Here \(a\) is a product of exactly one prime per slot, \(\nu=\pm2\), and
\(\Lambda_w(v)=1_{P^-(v)>w}\prod_{p\le w}p/(p-1)\).
In particular \(\xi\) can mask any set of a and prescribe arbitrary phases there. The constants throughout (2) are independent of k, the disjoint sets, the coloring and the masks.

**Cluster scaling.** Keep J and R, multiply \(C_0,E_*,A_0\) by H (round \(C_0\) up), and use \(F\ge 10^{10}H\). All proof inequalities in [cluster](cluster.md) remain valid with savings exponents \(10^7,3700,20000,40000,3000\) likewise multiplied by H. Indeed the term \(.31(2t+C_0)\ell\) in the log-count is below \(.01\log Q\), and \(k\to\infty\) after H is fixed, so that \(.095k\) ultimately exceeds \(21000H\). In the clean and comparison estimates \(P_0\le L^{200}\) does not change. The extra restriction \(\max m_j\le k/1000\) in that proof suffices throughout. The geometry and all little-oh path costs use \(k\le 2\ell\); no interchange of the k and H limits is made.

**Type I.** Use \(Z_s=\exp(L^{.98}),\ U_s=x^{1/5},\ E=x^{.01}\) in the rough Vaughan argument, as in [R47, §2](../../round47/correlation/thin-transfer.md). For the unnormalized test \(\mathfrak F(v)=\sum_{an=v}\xi(a)\gamma(n)\), the only mass constants needed in Hughes (3.1), Lemmas 21–22 and the proof of (3.2) are
\[
 \sum_a1/a=\prod_i V_i\le1,\quad \#\{a\}\le\exp(kL^{.05})=x^{o(1)},
 \quad \min a>\mathfrak f,\quad |\mathfrak F(v)|\le\tau(v).
\]
In particular (3.1) is \(O(x/y)\) by direct summation; the large sieve in Lemma 21 is applied to two 1-bounded sequences, not to an expansion with k divisor indices. The four-factor moment and fixed divisor estimates there have absolute constants. Truncation at E costs less than any log power by Rankin with exponent \(1/\log Z_s\), with fixed divisor moments for the shifted test. The two Type I parts have moduli at most \(U_s^2 E=x^{.41}\) and fixed divisor exponents. Let \(C_2\) be the largest of the fixed log exponents in Lemma 22 for those parts and the model. With
\[
   R_0=L^{(3000+3|C_2|)H},\qquad B_0=7000+10|C_2|,
\]
we have \(R_0\le\mathfrak f^{1/10}\), \(w\ge R_0^2\). The high conductor cost is \(O(xL^{C_2+1}R_0^{-1/3})\), the low conductor mismatch \(O(xR_0 L^{1+o(1)}(1/w+1/Z_s))\), by (3.2), Hughes Lemma 23 and the bound \(\sum_{p\mid v,p>w}1/p\ll L/w\). Both fit (2). The shifted prime powers discarded by the identity cost \(x^{o(1)}\). This proves the required reduction without normalizing by any \(V_i\).

## 3. Uniform Type II and the order of constants

On \(m\sim M,\ r\sim N'\), \(M,N'\ge x^{1/6}\), \(X=MN'\asymp x\), the remaining coefficients are
\[
 \alpha_m=1_{m>U_s}\mu(m)1_{P^-(m)>Z_s}m^{iv},\quad
 \beta_r=1_{r>U_s}1_{P^-(r)>Z_s}r^{iv}
                     \sum_{d\mid r,\,d>U_s}\Lambda(d).
\]
As in [R47, §3](../../round47/correlation/thin-transfer.md), \(|v|\le x\) by Perron at half-integer endpoints with \(O(L)\) integral cost, \(x^{o(1)}\) endpoint errors, \(O(L^2)\) dyadic pairs and \(C=2\) sufficient for the amplitudes. Write \(V_*=\prod_i V_i\). For each of \(O(L)\) short-product scales Y, Cauchy on n gives \(|T_Y|^2\ll (x/Y)V_*^2 Q_Y^\xi\), with Hughes's normalized quadratic form (immediately before (8.1)). We prove
\[
             Q_Y^\xi\ll_H XY L^{-2D_*-5},\qquad D_*=1000H.          \tag{3}
\]

*Off the major term.* Use [R49, §2](../../round49/repository/tensor-rows.md) with the multipliers on the edges. The identities of Hughes Lemma 31 and (8.2)–(8.4) are algebraic and hold for disjoint slots with no count of their orderings beyond the displayed factorials there. [Cluster, §§2–4](cluster.md) replaces (8.5), the operator bound and the size checks for (8.6)–(8.9). In particular the arithmetic trace comparison costs \(x^{-1/4000}\) relatively; this is absorbed since \(R\log L=o(L)\). It uses the sum of moments with **the same G on the two ends**, not a bound only on a superposition. The exact endpoint normalization
\[
 C_*^2=\prod_i (J+1)!\,V_i^{-J-1},\qquad
 C_*^2\sum_G1/\prod G\le1
\]
prevents a loss exponential in k. Localized Hölder in (8.11) costs \(O(d_0YX L^{2C-E_*})\), \(E_*=3000H\); the local number of list and position choices has log \(o(R)\) by cluster §4. Summation over the dyadic \(d_0\) after division by \(d_0\) costs \(O(L)\). Indeed \(C_*^2\prod_i(V_i(J+1))^{-1}=\prod_i J! V_i^{-J-2}\), so the shared draws are exactly ordered harmonic draws and only \(V_*^{-2}\) remains on the two active products.

Here are explicit checks on the discarded terms from (8.1), (8.7), (8.12). For a specified prime the collisions of shared draws or intersections with specified active products cost \(O(k(J+1)^2 P_0/\mathfrak f)\) by union bound. For the pairs with common prime the pair count is \(O(Y^2/\mathfrak f)\); the absolute raw and comparison estimates in the proof of (8.1) use only \(\tau^2\le\tau_4\), and \(O(1)\) choices of one product for each other in the comparison cutoff. For the comparison at zero determinant the additional factor is \(4^k\le L^3\) in \(\tau(au)\tau(bu)\le4^k\tau(u)^2\), paid by \(1/Y\). For rejected roots use the bad measure of cluster §2, endpoint mass \(\le1\), omission probability one and total fresh-register mass \(\le1\) as in (8.7). Thus an envelope on all these errors is
\[
 \ll_H XY L^{3A_0+1000}
       \big(\mathfrak f^{-1}+L^{-10^7 H}+x^{-1/4000}\big),
\]
including \(V_*^{-2}\le L^{400}\). The main term off the major arcs is \(O_H(XY L^{5-3000H})\), which suffices for (3).

*Major term.* In (8.13)–(8.15) all four long variables are rough; the two exceptional smooth parts are 1. There are \(O(L^{2A_0})\) disjoint arcs with denominators \(\ll L^{A_0}\), \(A_0=4000H\), and absolute character expansion cost at most the sixth power of the denominator. The two normalized short polynomials have bounded sup norm by total harmonic mass. As in [R49, §2](../../round49/repository/tensor-rows.md), fix all slots except the first during Mellin inversion. With their product a′, apply Hughes Lemma 34 to coefficients \(\overline{\xi(pa')}P/p\) on \(P\le p<2P\), and integrate in \(a'\) by Minkowski under its normalized harmonic law. This costs \(O(L^{2A_0+1+200})\) in norm including all P, \(1/V_1\) and the Mellin cutoff; it does not cost a union over the other slots. The frequencies of the exceptional intervals can depend on those slots. Use \(A_\dagger=10^6H\) as target in (8.15), \(A_s=A'=3\cdot10^6H\) after extraction. On the small values (8.14) gives \(O(L^{-2A_s+2C+4+A_0})\); on the rest Lemmas 30,34 give \(O_H(L^{3+2C-2A'})\), since \(|v+t|\le x^3\) in the retained integral. These powers suffice even after the extraction. The omitted Fourier tails in (8.13) are smaller than any prescribed log power by smoothness, and the two integrations over the retained short frequencies cost \(O(L^{2A_0+1})\) after Cauchy in the other frequency. Thus (3) follows.

In Hughes Lemma 34 the required log lower exponent is \(6(2A_s+2)/c_z\), with \(c_z=c(1/6,2)>0\) fixed by Lemma 33. Take
\[
               M_0>10^{12}(1+B_0+1/c_z).
\]
This single constant works for **every fixed H**. The remaining dyadic and Perron losses in (3) fit in \(1000H-900H\), proving (2).

## 4. True integer rows at one cutoff

Fix \(H\ge 10+b+\beta+A\) and use the cutoff
\[
        F_0=2M_0 H,\quad z=L_0^{F_0},\quad c=1/(2M_0).
\]
An odd integer d is acceptable if it meets [finite-cover, (1)](../correlation/finite-cover.md) at \(F_0\), with small part \(u=\prod_{p\le z}p^{v_p(d)}\le L_0^{c F_0}=L_0^H\). Denote its remaining part by a. Use the complete bands in [ordinary-labels, §1](../correlation/ordinary-labels.md), from z up to the first upper endpoint at least \(2D\). For any \(x\in[Z,8Z]\), all these bands have \(w_i\ge M_0H\log L\) and \(2w_i\le L^{.05}\) for large Z. Their slot count and maximum repetition meet cluster §1. Restricting \(d=ua\) to its chosen dyadic interval or to further subsets is done by the mask on a at fixed u.

Use [ordinary-labels, §3](../correlation/ordinary-labels.md): at fixed u and occupancy profile, color the primes into disjoint slots. On each Good coloring the reciprocal normalization is \(\le L_0^{100+\log 2}< L^{200}\); each individual slot has mass \(\le1\), since even its whole band has mass \(\log 2+o(1)\). Every individual a in the profile is represented once on success, and succeeds together with Good with probability \(\ge1/(2L_0)\). This is used for absolute errors **after** choosing the phases for each coloring, with a nonnegative cost independent of the coloring. The profile count is \(\le L_0^{.74}\). In particular one can sum the absolute errors in (2) over the acceptable odd d, paying \(O(L_0^{H+1.74})\) for all the u, profiles and colorings together.

Let \(Q_0=3Z/D\). For one application of (2) take \(\nu=-h\) and \(\gamma(n)=1_{\{n=u q,\ q\le Q_0\ \mathrm{prime}\}}\); multiplication by u is injective. A phase for each a gives the absolute error of the q sum. Uniformly for every \(x\in[Z,8Z]\) we obtain
\[
 \sum_{d\ {\rm acceptable}}\left|
 \sum_{\substack{q\le Q_0\ {\rm prime}\\x<dq+h\le 2x}}
       (\Lambda-\Lambda_w)(dq+h)\right|
                  \ll_H Z L_0^{-896H}.                            \tag{4}
\]
Here and below rows are in \((D,2D]\). The output restriction implies \(q\gg Z/D\), so \(q\) exceeds all model primes. No character decomposition of a mask in d was used.

For clarity the \(\Lambda_w\)-sum separately for **every** such d equals
\[
     \mathfrak S(d)\int_{\substack{t\le Q_0\\x<dt+h\le 2x}}
                   \frac{dt}{\log t}
       +O_H\big((Z/D)L_0^{-1200H}\big).                            \tag{5}
\]
Indeed 2 never divides \(dq+h\); each odd prime \(p\le w,\ p\nmid d\) forbids one reduced class for q, and each \(p\mid d\) forbids none. Bonferroni at adjacent orders around \(100\ell_0\) costs a factorial tail smaller than every fixed log power, since \(\sum_{2<p\le w}1/(p-1)=O_H(1+\log\ell_0)\). The moduli are squarefree and \(\le\exp(O_H(\ell_0^2))\); each occurs only once per truncated sum. Bombieri–Vinogradov at scale \(Z/D\) with maximal reduced residue and endpoints therefore pays the q progressions to any fixed log saving, uniformly in d. This is the classical prime theorem on average, with the unweighted form obtained by partial summation, costing at most a fixed log power. Multiplying by \(\prod_{p\le w}p/(p-1)\), the model gives the displayed singular series up to relative \(O((1+L_0)/w)\): the absolutely convergent tail costs \(O(1/w)\), and larger prime divisors of d give \(O(L_0/w)\). The series is bounded below by an absolute positive constant and above by \(O(\log(2\log(3d)))\), by splitting its d-divisors at \(\log(3d)\) and using Mertens. This proves (5) for the stated \(B_0\).

## 5. Simultaneous intervals and removal of the small-part cutoff

For a prescribed \(s\in[Z,2Z]\), telescope (4)–(5) at \(x=s,2s,4s\) (sum the three adjacent ranges). Since \(dq+h\le 6Z+2<8s\), this gives the whole upper tail from s up to the common q cutoff. Replacing the lower endpoint \(dq+h>s\) by \(dq>s\) costs \(O(L_0)\) per row. Proper prime powers cost \(O(\sqrt Z L_0^2)\) in total since each \(dq\) here has at most one prime factor \(q\gg Z/D>\sqrt{7Z}\). Thus, writing
\[
 T_{d,h}(s)=
    \sum_{\substack{s/d<q\le Q_0\\ q,\ dq+h\ {\rm prime}}}\log(dq+h)
       -\mathfrak S(d)\int_{s/d}^{Q_0}\frac{dt}{\log t},
\]
we have \(\sum_{d\ {\rm acceptable}} |T_{d,h}(s)|\ll_H Z L_0^{-895H}\).

Use an equally spaced grid on \([Z,2Z]\) with \(\lceil L_0^{200H}\rceil\) steps and include both signs. Except for \(O_H(D L_0^{-495H})\) acceptable rows, the absolute error on every grid point is at most \((Z/D)L_0^{-200H}\). Each of the two nonnegative tail functions defining \(T\) is nonincreasing, and the smooth tail varies by \(O((Z/D)L_0^{-200H})\) on one step. We therefore have that same order of error at **all** s. Subtract endpoints and use partial summation with \(1/\log(dt+h)\); the unweighted absolute error is \(O_H((Z/D)L_0^{-200H-1})\), compared with a main term \(\gg (Z/D)L_0^{-2-\beta}\). In particular for all sufficiently large Z at this fixed H we may use the numerical relative tolerance \(L_0^{-A-1}\), independent of the choice of H.

Finally choose any \(\epsilon>0\). In [finite-cover, §§1–4](../correlation/finite-cover.md) take the **same** \(c=1/(2M_0)\) and any starting exponent above \(2M_0(10+b+\beta+A)\). At its finitely many exponents \(F_i\) apply the preceding proof with \(H_i=F_i/(2M_0)\). For any eligible interval I the sum of the individual exceptional counts is \(o(|I|)\) since \(495H_i>b\). The union of the acceptable sets misses at most \((\epsilon+o(1))|I|/2\) odd d. Consequently the limiting upper exceptional fraction for the common numerical tolerance is at most \(\epsilon\). Taking \(\epsilon\downarrow0\) proves (1). This is a finite-cutoff argument at each prescribed tolerance, not a log-power exceptional-set bound, and it cannot select any particular d.
