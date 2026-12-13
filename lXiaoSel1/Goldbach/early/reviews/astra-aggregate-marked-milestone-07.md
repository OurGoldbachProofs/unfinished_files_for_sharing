# Independent review of the aggregate divisor estimate and compensated sum

**S — conditional PASS. Same-\(Q\) reduction — conditional PASS.** The analytic inputs are the GRH clause of Assing–Blomer–Li, the GRH prime number theorem, and the previously reviewed Type I and small-factor estimates. The remaining signed correlation involves squarefree products with at least three distinct prime factors. Its size is open. This is a paper result with no new numerical \(a\) or analytic Lean assembly. All five frozen input hashes matched. Input manifest

## The signed divisor estimate

Put \(x=N/2,\ I=(x/2,x],\ W=\log x,\ Q=W^L\), and use the frozen \(w_h=\Lambda(N-h)-b_h^*\). For ABL's constants \(\delta,\delta'>0\), set \(\eta=\rho=\nu=\min(\delta,\delta',1/20)/100\). For fixed \(C_0,A>0\), sufficiently large fixed \(L\), and all sufficiently large even \(N\), S gives
\[
\sum_{d\le x^\eta}\tau(d)^{C_0}
\sup_{H\subset I\ \mathrm{interval}}
\left|\sum_{h\in H,\ d\mid h}w_h\tau(h)\right|
\ll x/W^A .
\]

Nonunit \(h\) contribute only when \(N-h=p^a\) for \(p\mid N\), at most one power per \(p\) in the reflected interval. For the large-square exception \(t(h)^2>x^\rho\), where \(t(h)^2\) is the largest square divisor, write \(h=t^2m\). The inner divisor moment must be taken at **\(m\le x/t^2\)**. With \(\tau(t^2m)^j\le\tau(t)^{2j}\tau(m)^j\) this pays \(O(x^{1-\rho/2}W^{L+O_{C_0}(1)})\), including the physical \(d,q\) multiplicities.

Choose an interval \(H_d\) separately for each \(d\). Use mesh cells \((\alpha,\beta]\) starting at \(\lfloor x/2\rfloor\), of length \(\le x/W^{H_0}+1\). In the divisor-pair expansion of \(\tau(h)\), the moving part has \(q^2\le h<q^2+(\beta-\alpha)\). For each \(d,q\) this costs at most \(1+(x/W^{H_0}+1)/[d,q]\) over all cells together. Summing uses \((d,q)=\sum_{r\mid(d,q)}\phi(r)\) and fixed divisor moments. The square correction costs \(O(\sqrt x\,W^{L+O_{C_0}(1)})\).

For \(q\le\sqrt\alpha\), let \(e\) be its full \(d\)-supported part, \(q'=q/e\), \(d'=[d,e]\). On retained inputs \(e\le d x^\rho\), \([d,q]=d'q'\), and \((q',d'N)=1\). Enlarge to complete progressions \(d'q'\mid h\) before using ABL. For fixed \(d,h\), each included pair \(e,q'\) recovers a distinct divisor \(q\mid h\), even on exceptional inputs. Restoring the exceptions therefore costs the bounds above.

Apply ABL at each reflected endpoint with its two auxiliary moduli both \(d'\), \(a_1=N,\ a_2=1,\ d_0=N\bmod d'\), and one unit class \(c_0\bmod d'\). The actual upper limit is **\(\sqrt\alpha/e\)**. The signed \(q'\)-aggregate is unweighted. At most \(x^{4\eta+2\rho}W^{H_0+O_{C_0}(1)}\) weighted applications are needed, using a sum moment for \(\tau(d)^{C_0}\). The exponent \(6\eta<\delta'\) preserves a power saving. [ABL, Theorem 2.1, pp. 3–4](https://arxiv.org/pdf/2005.13915v1#page=3)

For \(\ell=[d,q]\), each physical pair divides \(\ell\) in both coordinates, giving weighted multiplicity \(\le\tau(\ell)^{C_0+2}\). The ABL main term on each integer subinterval \(K\) becomes \(|K|/\phi(\ell)\) by the prime number theorem. The actual masked comparator gives \((|K|/\ell)\sum_{j\mid\ell,\ j\le Q}\mu^2(j)/\phi(j)\) plus \(x^{o(1)}QW^{O(1)}\) per progression, with \(\ell\le x^{1/2+\eta}\). For each fixed physical pair, the lengths \(|H_d\cap(\alpha,\beta]|\) sum to at most \(x\). The \(j>Q\) tail thus costs \(xW^{O_{C_0}(1)}/Q\) **without** a mesh multiplier. Writing \(j_0=\lceil C_0\rceil\), one sufficient choice for S is \(L>A+2^{j_0+3}+2\), then \(H_0>A+L+2^{j_0+1}+5\). The latter uses \(\sum_{d,q}\tau(d)^{C_0}/[d,q]\ll W^{2^{j_0+1}+1}\) over the displayed ranges. [Corrected S proof](../workers/check-aggregate-marked-short-07/parent-answer.md)

## Compensation and the surviving coefficient

Fix the final saving \(R>0\), \(0<\kappa<\eta/2\), and \(\epsilon<\min(.01,\eta-2\kappa)\) positive. Use \(C_0=4\), Type I exponent \(D\ge\max(4,R+5)\), and one \(L\) sufficient for Type I, S at saving \(R+2\), and the old small-factor estimate at \(R+2\). Then choose \(K\) with \(K(\log K-4)>R+L+10\), \(k=\lceil K\log W\rceil\), and \(0<c<\min(c_{\rm old},\epsilon/(2K),1)\). Decreasing \(c\) reuses the old Bonferroni proof at the same \(Q\). For \(z=x^{c/\log W}\), the exact formulas are \(z^k=x^{ck/\log W}\le x^\epsilon\) eventually and \(\log\log z=\log W+\log c-\log\log W\).

Truncate rough inclusion to **squarefree** \(s\), \(\omega(s)\le k\). Against \(\tau(h)^j,\ j=1,2\), its omitted absolute tail is
\[
\ll_{j,K} xW^{2^j-1} K^{-k}(\log z)^{2^jK}
\le O_{j,K}(xW^{2^j-1-K\log K+2^jK}).
\]
This controls the unmarked and marked errors with \(K\) fixed before \(x\) grows. The physical rows are \([s,a]\) and \([s,ab]\). At row \(\ell\) their multiplicities are \(\le\tau(\ell)^2\) and \(\le\tau(\ell)^2\log\ell\) with the \(\Lambda(b)\) weight. Interval partial summation pays the logarithmic term. For \(t=.24,\kappa\) the unmarked rows lie below \(x^{.49}\). For the marked estimate only \(t=\kappa\) is used, with rows below \(x^\eta\). S and Type I control the marker \(M=(\tau-2)/2\). The direct \(\Lambda M\) term involves only proper prime powers. Reserve one power of \(W\) when multiplying the normalized marked estimate by \(W\).

Write \(B_\kappa=(\mu_{>x^\kappa}*\Lambda_{>x^\kappa}*1)/W\). The old unmarked cutoff comparison and the marked estimate give
\[
\sum_{h\in I}w_h\Lambda(h)=
W\!\!\sum_{\substack{h\in I,\ P^-(h)>z\\ h\ \mathrm{squarefree},\ r=\omega(h)\ge3}}
w_h B_\kappa(h)(2-2^{r-1})+O_R(x/W^R).
\]
Indeed \(B_\kappa(p)=0\), and the compensated coefficient vanishes on distinct semiprimes. A rough nonsquarefree \(h\) has \(p^2\mid h,\ p>z\). The second divisor moment and \(\tau(p^2m)\le3\tau(m)\) give absolute cost \(O(xW^{L+6}/z)\). On the retained products \(WB_\kappa(h)=\sum_{p\mid h,\ p>x^\kappa}\log p\,\sum_{d\mid h/p,\ d>x^\kappa}\mu(d)\), counting each \(h\) once. These signed terms remain unpaid. Vanishing of a compensated coefficient gives no separate estimate on the original semiprime subsum. [Corrected join](../workers/check-aggregate-compensated-join-07/parent-answer.md)
