# R64 · The best possible independent fabrication of two complete records

**Paper deduction.** Use the settings and arithmetic dependencies of [R63](../../round63/lead/overlap.md). We also need the sharp real-variable [kernel inequality (1)](kernel.md). No external verification or priority claim.

## 1. Result

Choose p uniformly on the primes of \((X,X+H]\) in the reduced class \(a\bmod m\), \(XL^{-\beta}\le H\le X,\ m\le L^\tau,\ L=\log X\). Fix \(h\ne0\), \(0<\alpha<\theta<1\), \(W=\log U=L^\alpha,\ V=\log Z=L^\theta,\ \epsilon=W/V\). Factor \(p-h=BCT\) by primes \(\le U,\ (U,Z],\ >Z\) including multiplicities. Let P denote the law of the **exact integer pair** \((C,T)\). Then
\[
 \boxed{\ \sup_{Q_1,Q_2}
  (1-\mathrm{TV}(P,Q_1\otimes Q_2))=(1+o(1))\sqrt\epsilon.\ }          \tag{1}
\]
Both laws in the product can be arbitrary and X-dependent. Contrast this with the much smaller overlap \(\sim\epsilon J_f s/\log s\), \(s=-\log\epsilon\), if the two marginals must be correct, in R63. The upper bound in (1) needs only exact small-prime distribution estimates; the lower bound on the full discrete alphabet uses the nonclassical R61–63 chain.

In fact even if the observer uses **only**
\[
              Y=\log C/W,\qquad Y'=\log(X/T)/W
\]
rounded down on any common grid of mesh tending to zero, the supremum of overlap has the same equivalent. Laws in the product may then live on the bins themselves. No classifier is asserted to attain the worst-case guarantee without knowing the two independent laws.

Write \(c_0=e^\gamma,\ f_0=1/c_0\); keep \(f,\phi=c_0f\) as in the kernel lemma.

## 2. Upper bound by binning at the low scale

First fix \(0<\Delta<1\) and use bins \(I_j=[j\Delta,(j+1)\Delta)\), all integer j. Combining cells can only **increase** overlap, and an independent law remains independent. Under P one has exactly
\[
             Y'=Y+\log B/W-\log((p-h)/X)/W .
\]
By [R59 §2](../../round59/lead/conditional.md) as justified in R63 §2 for all \(\theta<1\), the joint law of B and C can be replaced in absolute mass by independent Euler laws, with error \(O_N(L^{-N})\). For the bin probabilities we use only an upper bound: if \(Y\in I_i,\ Y'\in I_j\), then \(\log B/W\in[(j-i-1)\Delta-2/W,(j-i+1)\Delta+2/W]\). More precisely, **conditional on each value of C**, the necessary interval for \(\log B/W\) has length only \(\Delta+4/W\). Equivalently couple \((B,C)\) to the Euler laws and outside mismatch retain the deterministic displacement bound.

The Euler law of \(\log B/W\) tends weakly to the distribution with density f, uniformly in the allowed class and interval parameters, by R63 §3 with a fixed Laplace argument (the same partial summation proof). It also has bounded first exponential moment. Its distribution functions thus converge uniformly by continuity. Consequently, for any \(x\in I_i,y\in I_j\), the conditional necessary-interval probability in the independent model is at most
\[
 \Delta\,g_X(y-x),\qquad
 g_X(z)=\min\big(\sup_{|u-z|\le4\Delta} f(u)+o_\Delta(1),
          C\Delta^{-1} e^{-z}\big)\,1_{\{z\ge-4\Delta\}},             \tag{2}
\]
where the nonnegative little-oh is uniform and C is an absolute upper constant for sufficiently large X. Endpoints or an atom in the Euler law are covered by the distribution-function error. The same bound works for every C in that bin. For fixed \(\Delta\) the functions have an integrable square-root envelope. In particular
\[
     \lim_{\Delta\downarrow0}\limsup_X
        \int \sqrt{(g_X-f)_+}\,dz=0                                 \tag{3}
\]
by dominated convergence first at fixed mesh, then for the limiting local suprema, using monotonicity and exponential tails of f.

For the Euler distribution of Y, discard \(i\Delta<A\) with A fixed large; the total probability there is \(O((A+1)\epsilon)\) by R63 §2. For all remaining bins it is at most
\[
                   \Delta\epsilon(f_0+O(1/A)+o_\Delta(1)).
\]
Indeed \(\epsilon Y\) has arbitrary inverse-log accuracy on intervals against the truncated Poisson sum \(D_s\), including its atom. Above \(x\ge A\epsilon\), its density satisfies \(|h_s(x)-f(x)|\ll\epsilon/x\) a.e.: compare the two marking identities of R63 §2, using the \(O(\epsilon)\) distribution-function bound there and the bounded density of D. No atom is in those bins.

Let \(a(x),b(y)\) be nonnegative functions constant on each bin with integrals on the bins equal to the trial masses. They each integrate to 1. Put \(M=\epsilon(f_0+O(1/A)+o_\Delta(1))\) with the upper errors just used. Up to \(O((A+1)\epsilon)+O(L^{-2})\), the overlap is bounded above by
\[
   \iint \min(Mg_X(y-x),a(x)b(y))\,dx\,dy .
\]
Indeed the necessary-interval bound times the Euler mass of bin i holds for **every** x,y in their bins. The error in replacing \(g_X\) here by f in an upper bound is at most \(\sqrt M\int\sqrt{(g_X-f)_+}\), using subadditivity of the minimum in its first argument followed by Cauchy–Schwarz on \(\int\sqrt{a(x)b(x+z)}\,dx\). For f itself the kernel lemma gives at most
\[
                        c_0\sqrt{M f_0}.
\]
Divide by \(\sqrt\epsilon\) and take X to infinity, A to infinity and then \(\Delta\downarrow0\) in (3). The constant is \(c_0 f_0=1\). For observations already rounded to a vanishing common mesh, combine consecutive bins into blocks with mesh tending to the fixed \(\Delta\), for example taking the ceiling of the ratio of widths. The same proof applies, with harmless enlargements of \(4\Delta\) in (2).

## 3. A product law attaining the constant on the original alphabet

Use \(D_0=c_0/\sqrt\epsilon\). On the permitted prime supports independently sample C with weights \(\mu_c=\epsilon/c\) restricted to \(0\le Y\le D_0\), and T with weights \(\nu_t=e^\gamma/t\) restricted to \(0\le Y'\le D_0\); normalize each. Here \(c\) denotes the middle integer and \(t\) the large integer. These supports are automatically within \(c\le X^{1/10},\ \sqrt X\le t\le3X\). R63 §2 (including the Euler replacement) and R58 quadrature give
\[
     \sum\mu_c=f_0\epsilon D_0+O(\epsilon)+O(L^{-2}),\qquad
     \sum\nu_t=\epsilon D_0+O(L^{-2}).
\]
The product of the normalizing factors is \((1+o(1))c_0\epsilon\). Hence throughout this rectangle the independent mass at a pair is \((1+o(1))e^\gamma f_0/(ct)\).

For any fixed \(0<d<R<\infty\), keep the subregion with \(d\le Y'-Y\le R\). On this region, in the sense of a lower bound up to errors summing absolutely to \(o(\epsilon)\), the true mass is at least
\[
              \frac{e^\gamma}{ct}(f(Y'-Y)-o(1)).                      \tag{4}
\]
For \(\alpha\ge1/2\) this follows from the first case of [R63 §5](../../round63/lead/overlap.md). For \(\alpha<1/2\) use the **same central lower-gap submeasure** in the second case there. On this compact the subdensity \(h_S^{\rm mid}\) tends uniformly to f, by R61 (4), continuity for parameters near 1 and concentration of the Poisson count. The retained shifts tend uniformly to zero and the omitted Euler weights have total \(o(1)\). Thus (4) holds. Importantly, (4) concerns complete identities, not bins.

The independent mass dominates the same lower comparison since \(f\le f_0\). Restrict \(0\le Y\le D_0-R\). For each c, the sum of \(\nu_t f(Y'-Y)\) over \(d\le Y'-Y\le R\) is \(\epsilon\int_d^R f+O(L^{-2})\) by R58 (5) and bounded variation, with the corresponding estimate for the indicator alone. Multiply by \(\mu_c/\epsilon\) and sum. The resulting overlap is at least
\[
                \sqrt\epsilon\,\left(\int_d^R f-o(1)\right).
\]
Taking \(d\downarrow0,\ R\uparrow\infty\) proves the lower bound for the original observations and therefore for the coarser ones too.

The approximating law is independent but drastically distorts the marginals: each is supported on a region with natural probability only of order \(\sqrt\epsilon\). These conclusions about shifted-prime records do not imply a second prime at the same input.
