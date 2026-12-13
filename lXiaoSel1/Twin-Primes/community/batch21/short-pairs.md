# SR · Two slopes when the prime shift is shorter

## 1. The partial result and the new question

Keep \(X,L,P,z,b,M_z\) and the prime r and odd q populations of [the two-list result](moving-prime.md). Use **only the first list**, so \(Z=Z_0\). Let \(k=(2,0)\), and let \(C_b\) be the factorial moment of the fixed mixed Poisson predictor from [CP](../batch20/critical-rows.md), i.e.
\[
 C_b=\left[2u\prod_{2<\ell\le z}
       \begin{cases}\ell/(\ell-1)&\ell\mid b,\\
                    1-(\ell-1)^{-2}&\ell\nmid b
       \end{cases}\right]^2
      \prod_{\ell>z}\big(1+(\ell-1)^{-3}\big).
\]
The primes in both products are odd. Then for each fixed \(0<\xi<1/3\), uniformly in \(X^{1/3+\xi}\le H\le X\),
\[
                   \mathbb E_r|\mathbb E_q Z(Z-1)-C_b|^2=o(1).
                                                                      \tag{1}
\]
**Research question SR:** does (1) hold when \(H=\exp(\sqrt{\log X})\)? This stays open here. We give a precise sufficient estimate, stronger than the target, in §2. The shift is twice a varying prime. No shift as small as 2 occurs.

## 2. Transfer with arbitrary signs on the prime shift

Our input is [Matomäki–Radziwiłł–Shao–Tao–Teräväinen, *Higher uniformity of arithmetic functions in short intervals II*, (1.1), Thm 1.1(ii), pp. 2–4](https://arxiv.org/pdf/2411.05770#page=3), specialized to \(e(\alpha n)\). We use the following consequence in the given polynomial range. Set \(J=X^{1/3+\xi/2}\), fix an output prime label \(p\in(P,2P]\) and split q into \((X,1.5X],(1.5X,2X]\). In each piece use respectively \(Y=.99pX\) and \(Y=1.49pX\), fixed throughout that piece; all definitions involving Y below are piecewise in q. Write
\[
 W_p(n)=\prod_{\ell<\exp((\log Y)^{1/10})}
               \frac{\ell}{\ell-1}1_{\ell\nmid n},\qquad
 F_p=\Lambda-W_p .
\]
For any fixed A, outside an exceptional subset of \(x\in[Y,2Y]\) of measure \(O_{A,\xi}(Y L^{-A})\),
\[
     \sup_\theta\left|\sum_{x<n\le x+4J} F_p(n)e(\theta n)\right|
            \ll_{A,\xi} J L^{-A}.                                    \tag{2}
\]
Indeed the length \(4J\) is between \(Y^{1/3+\xi/4}\) and \(Y^{1-\xi/4}\), and the linear phases form a fixed-complexity nilsequence family on the circle. The phase may be chosen **after** x. No common exceptional set in p is needed. For the proposed H, the same argument below works if one can establish (2) with \(J=H/2\), the same \(W_p\), and all fixed A. This is a sufficient input, not an assertion that this particular uniform Fourier estimate is necessary.

For distinct \(p,p'\) in the catalog, any \(1\)-bounded functions \(a(r)\) supported on primes \(H<r\le2H\), and \(G=\Lambda\) or \(W_{p'}\), we claim
\[
 \left|\sum_{H<r\le2H} a(r)
        \sum_{\substack{X<q\le2X\\ q\equiv b\bmod M_z}}
                    F_p(pq+2r)G(p'q+2r)\right|
                  \ll_{A,\xi,u,z} X H L^{-A}                         \tag{3}
\]
for every A. The proof applies even without the prime support.

Partition r into intervals \((R,R+J']\) with \(J'\le J\); there are \(O(H/J)\). Put \(h=J/(2P)\). For each part average the q sum over \((v,v+h]\), integrating v on \((X-h,2X]\) with measure \(dv/h\), retaining the original domain and the present q piece as well. This counts every q exactly once. Now \(pq+2r\in(x,x+4J]\), \(x=pv+2R\); likewise \(x'=p'v+2R\). The exceptional measure in v is \(O(XL^{-D})\) by (2) with exponent D. The margin in the chosen Y ensures \(Y\le x\le2Y\) whenever the q window hits that piece, since \(H\le X=o(pX)\), \(ph\le J\). Thus there is no need to compare two slightly different cutoffs on the same q piece. On bad windows use the trivial bound \(O(JhL^2)\).

On a good window translate q and r to short intervals starting near zero, and work modulo a prime \(N\in(100J,200J]\) from Bertrand's postulate. On these windows the two forms vary by less than \(4J\). Represent F and G by their values on the indicated intervals of length \(4J\), zero elsewhere on \(\mathbb Z/N\mathbb Z\), reducing original arguments modulo N. Use a similar convention for the r weight. Keep the translated q interval and progression by their finite Fourier series, whose normalized coefficient \(\ell^1\) norm is \(O(\log N)\) by the geometric sum bound (the step \(M_z\) is invertible). Shifts of the supports introduce phases only. For each q frequency l the three dual frequencies \(\alpha,\beta,\gamma\) satisfy
\[
      p\alpha+p'\beta+l=0,\qquad 2\alpha+2\beta+\gamma=0\pmod N .
\]
As \(\alpha\) varies, \(\beta\) and \(\gamma\) both run bijectively over the group; the latter uses \(p\ne p'\). Take the supremum of the normalized Fourier coefficient of F, \(O(L^{-D})\) by (2), and use Parseval and Cauchy on G and a. The nonnormalized sum on the window is \(O(J^2 L^{2-D})\), allowing for the q Fourier series. Integration and summation over the r pieces cost \(O((X/h)(H/J))\), and \(J/h=2P=O_u(L^2)\). The bad windows cost \(O(XHL^{2-D})\) in total. Taking \(D>A+6\) proves (3).

## 3. From the transfer to the actual prime labels

For fixed \(r\) in the stated prime population and distinct p and \(p'\), the model expectation over q is, up to \(O_A(L^{-A})\),
\[
  \mathbb E_{q} W_p(pq+2r)W_{p'}(p'q+2r)
       \ =\ \Sigma_b(p,p';r) + O_A(L^{-A}),                         \tag{4}
\]
where \(\Sigma_b\) is the full product of the following local factors:
at \(\ell\le z\), take \(g_\ell^2\,1_{\ell\nmid (pb+2r)(p'b+2r)}\), with \(g_2=2\). Otherwise take \(g_\ell^2\) times the probability over a uniform residue q of avoiding both roots. If \(\ell=p\) or \(p'\), the corresponding form is a nonzero constant there. If \(\ell\mid p-p'\) the roots coincide. Above the smaller cutoff the only possible exceptional large prime is r itself (at r both roots are zero in the residue field), costing \(O(1/r)\). All other large factors have deviations \(O(\ell^{-2})\) when both are imposed, and zero deviation with one imposed. Thus the full product is valid for either q piece.

For the progression error in (4), after handling \(M_z\) take consecutive Bonferroni orders \(s,s+1\) with \(s=\lceil C_A\log L\rceil\). The sum of root probabilities through both cutoffs is \(O(\log L)\) by Mertens. The model gap is at most \((O(\log L))^s/s!\); choose the constant large enough to pay also the two \(O(L^{1/10})\) normalization factors. Divisors have size at most \(\exp(O_A(L^{1/10}\log L))=X^{o(1)}\), each with at most \(2^{s+1}\) residue classes, so all rounding errors are negligible. This works uniformly at the shorter proposed H too.

By the same argument as [the collision tails above](moving-prime.md#3-collision-tails), for **every** eligible prime r, uniformly,
\[
 L^{-2}\sum_{p\ne p'}\Sigma_b(p,p';r)=C_b+o(1).                     \tag{5}
\]
Indeed beyond z the factors are independent of r except for \(1+O(1/r)\). Up to z the fixed nonzero r simply translates which single forbidden unit class of p is excluded for \(\ell\nmid b\). For an unconditioned prime \(\ell>z\), averaging over both p labels gives
\(g_\ell^2/\ell+(1-1/\ell)s_\ell^2=1+1/(\ell-1)^3\). The mean count of p labels divided by L tends to u.

Finally subtract the two model factors successively using (3). Duality in \(a(r)\) controls the average over prime r of the absolute **conditional** q discrepancy for each pair. Dividing by the two population sizes costs \(O_z(L/(XH))\). Hence even after summing over the \(O_u(L^2)\) label pairs, the average error between the two sums weighted by \(L^{-2}\Lambda\Lambda\) and \(L^{-2}W W\) is \(O_A(L^{-A})\) for every A. It is also negligible in mean square by the trivial polynomial-in-L pointwise bound. Replacing prime powers costs \(O_{u,z}(L^{O(1)}\sqrt{PX}/X)\) on each r row, by counting possible values. All prime weights satisfy \(\log(pq+2r)/L=1+O(\log L/L)\) uniformly. Nonnegativity and the just-proved bounded second moment therefore give (1) for **unweighted** ordered pairs. This proves the sufficient implication from (2), also at the proposed H.

There is no estimate here for \(p=p'\); the dual frequency \(\gamma\) would stop moving. This proof alone does not establish higher mixed moments on short intervals.
