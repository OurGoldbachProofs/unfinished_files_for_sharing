# An odd translate lowers the maximum degree of universal completion

Internal paper candidate. Strengthens [universal.md](universal.md) using a four-step trace and a scalar test on imbalanced blocks. No credit on the underlying twin-prime remainder. Keep \(\kappa\) and the hypotheses in that note, let \(0<\varepsilon\le1\) be fixed.

**Claim.** In the theorem there, the maximum degree can be taken to be
\[
                p^{1/2+(3+\varepsilon)\kappa}                           \tag{1}
\]
with \(\|D(c)[1_E]\|_{\rm op}\le p^{-\varepsilon\kappa/60}\) for every \(c\ne0\), for sufficiently large p. One graph E works for all vectors. The price improvement is about a *binary enlargement*, not a sharp target bound. Only the original S is required to be covered.

## 1. Flattening the fourth moment without averaging away the target

Use \(g(x)=p^{-1/2}\sum_{v\ne0}\chi^x(v)e_p(v)\). For \(S\subseteq\Gamma=\mathbb Z/(p-1)\) of size \(1\le r\le p^{3/4}\), **there is an odd** \(t\in\Gamma\) for which
\[
  K'=D[1_{i+j\in S\cup(S+t)}],\qquad
  \operatorname{tr}((K'^*K')^2)\ll r^2/p.                               \tag{2}
\]
This is the order forced for a table with r full matchings by the Frobenius norm. We do not assert (2) for the bare S.

For a real product weight w, the fourth trace is \(p^2/m^4\) times the sum, over \(s,d,u\in\Gamma,\ m=p-1\), of
\[
 w(s)w(s+d)w(s+d+u)w(s+u)\,B_s(d,u),
\quad B_s(d,u)=2\!\!\!\!\sum_{\substack{x\in\Gamma\\x\equiv s\ (2)}}
 \overline{g(x)}g(x+d)\overline{g(x+d-u)}g(x-u).                        \tag{3}
\]
Indeed put \(s=i+j,\ d=i'-i,\ u=j'-j,\ x=i-j\); every allowed x has two lifts. Always \(|B_s|\le m\), and for \(d,u\ne0\) we have \(|B_s|\ll\sqrt p\) from [R87c §1 (2)–(3)](../../round87/lead/six-cycle.md), now with two factors on each side. The exponent multisets \(\{0,d-u\}\), \(\{d,-u\}\) are disjoint precisely then; within-side repeats are allowed.

We need two smaller averages. For \(u\ne0\), \(b_u(x)=\overline{g(x)}g(x-u)\) has normalized transform
\[
 \widehat b_u(v)=\frac{\chi^{-u}(v)}p\sum_{a\ne0}\chi^{-u}(a)e_p((v-1)a).
\]
It vanishes at 1 and has modulus \(p^{-1/2}\) elsewhere. Thus for \(du\) with **both** d and u nonzero (no unit requirement in \(\Gamma\)),
\[
 \sum_x b_u(x)\overline{b_u(x+d)}=-m/p,\qquad
 \Big|\sum_{x\equiv e\ (2)} b_u(x)\Big|=m/(2\sqrt p)\quad(e=0,1).        \tag{4}
\]
The second identity uses \(\chi(-1)=-1\). In particular the average of \(B_s(d,u)\) over d of a fixed parity has magnitude \(O(1)\) when u is fixed nonzero: the two parity sums in (4) factor, with multiplier \(4/m\). Likewise for the average over u of fixed parity at nonzero d, by writing the product as \(b_{-d}(x)\overline{b_{-d}(x-u)}\).

Choose t uniformly among the \(m/2\) odd residues. First use the **sum** weight \(w=1_S+1_{S+t}\). Assign a bit \(e_l\) to each of the four labelled positions of (3), so their values are \(s_l+e_l t,\ s_l\in S\). They must satisfy the parallelogram identity (first plus third equals second plus fourth).
* For all bits zero or all bits one, take their contributions **together**, using identical \(s_l\). The two parities in (3) give twice the full x sum. If both differences are nonzero, (4) gives \(O(1)\) per tuple; otherwise at most \(O(r^2)\) tuples cost m each.
* If \(e_1+e_3=e_2+e_4\) in the integers and the bits are not constant, exactly two adjacent positions are shifted. In the underlying parallelogram from S, either d or u then changes by \(\pm t\) while the other stays fixed. The parity of s is fixed as t varies. If the unshifted difference is nonzero use the parity average just proved, **including** any accidental zero of the shifted difference. Otherwise at most \(r^2\) tuples cost m each.
* For the other patterns, each fixed four-tuple in S admits at most two t because the coefficient of t is \(\pm1,\pm2\). The expected number is \(O(r^4/m)\). The nondegenerate terms therefore cost \(O(\sqrt p\, r^4/m)\); use the pointwise hypergeometric bound here, not an absolute parity average. Even for these patterns, at each fixed t there are \(O(r^2)\) degenerate tuples because \(d=0\) or \(u=0\) forces two equal pairs after shifting.

Accounting for at most 16 patterns and the normalization, the expected trace is
\[
        \ll r^2/p + r^3/p^2 + r^4/p^{5/2}\ll r^2/p.
\]
The expected intersection size is \(\le2r^2/m\); by positivity some t satisfies both bounds up to absolute factors. Remove the duplicate copy on the intersection. The elementary fourth-trace bound using just (3) and its pointwise estimates is \(O(k^2/p+k^3/p^{3/2})\) for k labels. For \(k\ll r^2/m\) this is \(O(r^2/p)\) throughout the specified range. The Schatten-4 triangle inequality gives (2). Equivalently expand the square of the matrix Gram difference and use \(\|A^*B\|_F^2=\operatorname{tr}(AA^*BB^*)\le\|AA^*\|_F\|BB^*\|_F\).

## 2. A degree-controlled separation test

Write \(\delta=\varepsilon/10\). Use the real nuclear dual and dyadic leverage blocks of [universal §2](universal.md). Keep all earlier notation there, with \(a,b\) the two side lengths, \(N=ab,\ b_0=\max(a,b)\), \(F=\|C\|_F\) in the block, \(T=\{i+j\in S\}\) and \(x_e=\Re(\bar C_eD_e)\). Here \(r=|S|\le p^{1/2+\kappa}\); the empty case is trivial.

If \(b_0\le p^{1/2+(3+5\delta)\kappa}\), the old geometric input applies since \(N\le p^{1+16\kappa}\). Any additions have degree at most \(b_0\) in the block. Otherwise set
\[
 \theta=p^{1/2+(3+4\delta)\kappa}/b_0 < p^{-\delta\kappa}.
\]
If \(F^2\le p^{-(2+\delta)\kappa}\), take the block of \(K'\) in (2) including the extra translated targets. This uses at most \(2r\) edges per row and column. Exactly as in (5) of that note, the pairing is bounded by
\[
    \|s(C)\|_{4/3}\|K'\|_{S_4}
       \ll F^{1/2}(r^2/p)^{1/4}\ll p^{-\delta\kappa/4}.
\]
The compression is on C, not an arbitrary edge test of \(K'\). In all remaining cases keep just T at first, with \(T_0=\sum_{e\in T} x_e\) in the block. If \(T_0\le p^{-\delta\kappa/4}\) stop. Otherwise put \(A_1=\sum_e |x_e|\). We claim \(A_1\gg1\) with a growing lower bound and \(T_0=o(\theta A_1)\) uniformly.

* For \(N\ge p^{1+(4+3\delta)\kappa}\), the diagonal loss \(16/b_0\) is negligible versus \(F^2\), and \(1/\sqrt{pN}\le p^{-1-(2+1.5\delta)\kappa}=o(F^2/p)\). By the same angle estimate (6) as before, \(A_1\gg F^2\sqrt{N/p}\ge p^{\delta\kappa/2}\). Also \(T_0\le 8(r/b_0)\sqrt{N/p}\), so \(T_0/A_1\ll p^{-3\delta\kappa}\theta\).
* For \(N<p^{1+(4+3\delta)\kappa}\), Cauchy on at most \(rN/b_0\) targets and \(\|x\|_\infty\le8/\sqrt{pN}\) give
\[
      T_0^2\le \frac{8r\sqrt N}{b_0\sqrt p}\, A_1,
      \qquad
      T_0/A_1\ll p^{-9\delta\kappa/4}\theta .
\]
Here \(r\sqrt{N/p}\le p^{1/2+(3+1.5\delta)\kappa}\), and \(T_0>p^{-\delta\kappa/4}\) also forces \(A_1\to\infty\). This unbalanced case must be checked separately: requiring an angle estimate on every long thin rectangle would be unjustified.

To control the negative mass outside T, **do not** infer an absolute bound on the target from cancellation in its signed sum. Apply the very same two upper estimates to \(T_{\rm abs}=\sum_{e\in T}|x_e|\ge T_0\). The large-block absolute estimate was already used, and in the thin block \(T_{\rm abs}^2\le8r\sqrt N\, A_1/(b_0\sqrt p)\) with \(T_{\rm abs}>p^{-\delta\kappa/4}\). Thus \(T_{\rm abs}=o(\theta A_1)\) in both cases. Since \(|\sum_e x_e|\le1\), the negative mass outside T is therefore at least \((A_1-1)/2-T_{\rm abs}\gg A_1\). Give weight \(\theta\) to negative entries outside T. The total pairing is nonpositive and the addition per row or column is at most \(\theta b_0\).

## 3. Finishing the argument

Every row or column meets \(O(\log p)\) blocks, with negligible coordinates taking only targets. Hence \(B_0=p^{1/2+(3+6\delta)\kappa}\) suffices for the two degree constraints in the separation argument. The pairing is \(O((\log p)^2p^{-\delta\kappa/4})\). Apply [universal §3](universal.md) with this budget: the fractional common operator norm has the same bound, the variance sums are at most \(4B_0/p\le4p^{-\kappa/3}\), and the same rounding error \(p^{-\kappa/9}\) suffices. Absorb logs and constants into (1) and the claimed \(p^{-\varepsilon\kappa/60}\) bound. The odd translate need not still be present in the final graph; the convex feasible set requires only the original T. As before the same graph works for every nonzero c and every vector pair. ∎
