# R97-L23 · A true fixed-shift sharp square lower bound in a five-order window

**Type of result.** This is a lower as well as an upper estimate on genuine shifted-prime input. It concerns a *discontinuous* Möbius sum in orders tending to infinity **after** the prime-counting limit. No assumption on a twin-prime count is made. This does not control a signed first moment or the exact centre. Inputs: [L19](angular.md), [L20](palm.md), [L22](unique.md), the compact prime cap in [LD12 (6)](../../round89/long-divisors/riesz.md), and the arithmetic sources in §2. The arrangement is inspired by [R97n §§3–4](../lead/order-tail.md); here the selected product exceeds the half level, and the complementary crossing must be paid rather than omitted.

## 1. Statement

Fix \(h=2\) or \(h=-2\). Write \(L=\log X,\ \mathfrak S=2\prod_{p>2}(1-1/(p-1)^2)\) over primes,
\[
 H=\mathfrak S X/L^2,\quad [G]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)G(n),\quad
 I_l=1_{\mu^2(n)=1,\ \Omega(n)=l},\quad
 A_a(n)=\sum_{d\mid n,\ d<n^a}\mu(d).
\]
For fixed \(0<b<1-\log 2\), set \(\delta=e^{-bj}\), \(a=1/2-\delta\), and
\[
 Z_j(X)=2^{-j}\sum_{l=j+2}^{j+6}[I_l A_a^2].
\]
Then
\[
 \boxed{\quad 8\cdot10^{-11}<\liminf_{j\to\infty}\liminf_X Z_j(X)
        \ \le\ \limsup_{j\to\infty}\limsup_X Z_j(X)<334.\quad}              \tag{1}
\]
In fact the lower bound is witnessed entirely by rows in §2 with \(1\le\Omega(m)\le5\) and only one assignment of their large labels to a surviving division. Several light assignments can survive. No order or parity within the window is guaranteed separately. The upper bound follows directly from L19 (1),(7): for each fixed \(d=2,\dots,6\), the Gaussian term at \(l=j+d\) vanishes as \(b<1\), so the bound is \(3.243310\cdot508\cdot2/\pi^2<334\). Fixed-j sharp endpoints are allowed by L19 §5.

## 2. A labelled true lower sieve slightly beyond the root

Write \(v_p=\log_X p\), and use the following constants:
\[
 r_0=.025,\quad r_1=.0251,\quad s_0=.97,\quad s_1=.98,\quad
 \eta=.00725,\qquad \log 2+b<c<1 .
\]
Fix j large enough that \(\delta<.0001\). For a further fixed \(\xi>0\) select unordered products T of j distinct primes with exponents \(y=(v_p:p\mid T)\) and a prime q, by
\[
 \xi<y_i<\eta,\qquad \min y_i<\tfrac12e^{-cj},\qquad
 r=\sum_i y_i\in(r_0,r_1),\quad z=v_q=a-rs,\quad s_0<s<s_1 .
\]
Put \(D_y(u)=\sum_{S\subseteq[j]}(-1)^{|S|}1_{\sum_{i\in S}y_i<u}\),
\(W=W(T,q)=D_y(a-z)^2\), and
\[
 \mathcal H_j(\xi)=\int W\,\frac{dz}{z}\,d\nu_j(y),
 \qquad d\nu_j(y)=\frac1{j!}\prod_i\frac{dy_i}{y_i}
\]
on precisely this domain, interpreting W by the same formula in the exponents. For fixed \(j,\xi\), prime Mertens and approximation by boxes give \(\sum W/(Tq)=\mathcal H_j(\xi)+o_X(1)\). Boundaries are finite unions of null planes at these fixed parameters, and repeated prime tags cost \(o_X(1)\).

On the **actual** input \(Tqm=n\), require \(P^-(m)>X^\eta\) and squarefreeness of n. We claim
\[
  H^{-1}\sum_{T,q,m}^{*}1_{\mathbb P}(Tqm+h)W(T,q)
     \ge \frac{2\log2}{3\eta}\,\mathcal H_j(\xi)+o_X(1),                 \tag{2}
\]
where the star imposes these restrictions and the common dyad, initially without any upper bound on \(\Omega(m)\). Every repeated factor with exponent \(\ge\xi\) costs \(O(X^{1-\xi})\) integers, up to an absolute factor, and at most \(O_\xi(1)\) marked representations on the pre-sieved set for fixed j. For the intermediate sieve omitting primes dividing T, each counted n with a repeated prime from T still has at most \(O_\xi(1)\) marked representations, so this omission is harmless. Even m cannot occur.

Use the one-dimensional lower linear sieve through odd primes \(\ell\le X^\eta,\ell\nmid T\) on m at level \(X^{3\eta}\), as in [R97n (5)](../lead/order-tail.md). The local density is \(1/(\ell-1)\), the product is \((1+o(1))\mathfrak S e^{-\gamma_{\rm E}}/(\eta L)\) uniformly, and the linear factor is \(2e^{\gamma_{\rm E}}\log 2/3\). These are the usual linear sieve constants at ratio 3 (or approach from below); one may for example use [Iwaniec's form, Lichtman Thm 2.10](https://arxiv.org/pdf/2109.02851v2#page=8). The unsieved progression has main term \((\pi(2X+h)-\pi(X+h))/\phi(Tq)\), with \(Tq/\phi(Tq)=1+o(1)\) uniformly. Multiplying the factors gives (2).

The essential change from R97n is the remainder: for \(e\mid m\) the modulus \(Tqe\) may exceed \(\sqrt X\) even at \(e=1\). In [Maynard I, v2 Thm 1.1, (1.3)–(1.5), p.3](https://arxiv.org/pdf/2006.06572v2#page=3) use \(q_1=Te,\ q_2=q\) at the two common endpoints, in class h, both factors odd. With \(w=r_1+3\eta=.04685,\ z_*=\tfrac12-r_0s_0=.47575\),
\[
 w+2z_*=.99835,\quad 12w+7z_*=3.89245,\quad
 20w+19z_*=9.97625.
\]
Thus \(Q_1=X^w,Q_2=X^{z_*}\) are valid e.g. with parameter \(10^{-6}\) at either endpoint. Absolute errors over the two factors suffice. For each pair there are at most \(\tau(q_1)\) choices for T, and \(W\le 4^j\) at fixed j. Fixed divisor powers are absorbed by Cauchy between Maynard's sum with arbitrarily high log saving and the trivial progression bound \(O(X\tau(q_1q_2)/(q_1q_2))\) summed with the squared divisor weights, as in [L10 §2](sloping-large.md). No pointwise estimates or signed cancellations in individual q are used.

## 3. Retain only one to five final primes

For the selected rows the remaining normalized size is
\[
 u=1-r-z=.5-(1-s)r+\delta\in(.499,.5).
\]
Actual \(\log_X m\) differs by \(O(1/L)\); \(m>1,\ \Omega(m)\le68\) eventually. To remove rows with \(i=\Omega(m)\ge6\) use the compact cap \(K=3.243310\) at each *fixed* \(l=j+1+i\), summing label choices. Its cost in the limsup is at most
\[
  K\int W\sum_{i=6}^{68} U_i(u,\eta)\,\frac{dz}{z}d\nu_j(y),\qquad
 U_i(u,\eta)=\int_{\sum x_i=u,\ \min x_i>\eta}
                \frac{\prod_{k<i}dx_k}{i!\prod_{k\le i}x_k}.
\]
Here and below x denotes exponents normalized to the integer on the unit simplex. For each fixed \(j,\xi\), the difference between \(\log_X\) and \(\log_n\) vanishes in this compact comparison. Subsets, the choices of T and q and endpoint cuts are bounded piecewise planar tests. The multinomial choices of the small and tagged coordinates replace the factorial \(l!\) exactly by \(j!i!\), including any multiplicity of q. This step uses the pointwise box cap as in L19 §5, not just a bound on an unlabelled sum.

Multiply by \(1=(\sum x_i)/u\) and use symmetry. Thus
\[
 U_i(u,\eta)\le\frac{1}{.499(i-1)!}
   \int_{\substack{x_k>\eta,\ \sum_{k<i}x_k<1/2}}
                      \prod_{k<i}\frac{dx_k}{x_k}.
\]
For a short directed certificate put \(g_d=\log((d+1)/\max(d,128\eta))\) for \(0\le d<64\); \(128\eta=.928\). Classify each coordinate by \(d=\lfloor128x_k\rfloor\). The sum of these indices is \(<64\). Put \(B_{0,d}=1_{d=0}\),
\(B_{k,d}=k^{-1}\sum_{e=0}^d g_e B_{k-1,d-e}\). Then
\[
 \frac{K}{.499}\sum_{k=5}^{68}\sum_{d=0}^{63} B_{k,d}
          <59,\qquad \frac{2\log2}{3\eta}>63.7.                      \tag{3}
\]
The extra \(k=68\) here is harmless. In offcentre97.py each log uses \(t=(x-1)/(x+1)\le1/3\), terms through \(2t^{47}/47\) and upper remainder \(2t^{49}/(49(1-t^2))\); each bin and recursion is rounded up to units \(10^{-18}\). The resulting upper price is \(58.260467305\) rounded up. Thus the weight in (2) still has lower limit at least \(4\mathcal H_j(\xi)\) after this deletion.

## 4. Remove other large assignments, including a near-complement

Work at the current fixed j and \(\xi\), now with \(l\in[j+2,j+6]\). Return to \(x_i=\log_n p_i\), and write \(t=\min x_i,\ v=\log(1/t)\). The minimum belongs to T and \(v\ge cj\). The distinction between the two normalizations, including in W and the choice of the lower cutoff, may be dropped at \(o_X(1)\) cost as in §3. Call the primes outside T large; each has mass \(\ge\eta\) on the limiting simplex. Pairing at t gives
\[
      A_a(n)=\sum_{S\ {\rm valid}}(-1)^{|S|},\qquad
      a-t\le x_S<a ,
\]
over subsets of the other labels. A q-division has large part exactly \(\{q\}\). Its class contributes \(-D_{x(T)}(a-x_q)\) in total, by the same minimum pairing, with \(x(T)\) the list of small masses. Thus if W is nonzero and no valid division has a different large part, \(W=A_a^2\). There is then just **one** tag q with nonzero weight, since T is the full small list. Repeated decompositions with a second tag that have weight zero add nothing.

The normalized total W charged to a valid division R of different large part is
\[
          \ll_\eta j^4\delta^{-1}4^j e^{-cj}+o_X(1).                  \tag{4}
\]
Indeed use the true cap again, and on its ordinary simplex overcount W by ordered pairs of valid q-divisions \(S,S'\). There are at most two choices of q per list (in fact S determines q). It is important that R need not have an admissible complement when \(a\ne1/2\). We do **not** reorient R. The following details prove (4) for each l; \(l-j\) is bounded.

* If \(d=x_{S\triangle S'}\ge\delta/100\), the two exclusive cells of the S and \(S'\) assignments each have mass \(\ge d/2-t/2\), while their common-in and common-out cells both have mass \(>.4\), since \(d\le r\). Choose one pivot from each of 00,11,10 of sizes \(\gg 1/l,1/l,\delta/l\) respectively. Their columns in the total, S and \(S'\) sums have absolute determinant 1. The remaining widths are \(t^2\). With ordered minimum and pivot choices, the price is at most
\[
 \ll l^3\delta^{-1}\int_{cj}^\infty e^{-2v}
                    \frac{(4v)^{l-4}}{(l-4)!}\,dv
       \ll l^3\delta^{-1}4^{l-4}e^{-cj}.
\]
* Otherwise R disagrees with S by at least \(\eta\), since it differs on a large label. The 10 and 01 cells for S and R each have mass \(\ge\eta/2-t/2\), and crucially their **00** cell has mass at least \(1-t-2a=2\delta-t\). The 11 cell may be empty. Even after discarding all flips \(S\triangle S'\), the 00,10,01 cells provide three unflipped pivots of sizes \(\gg\delta/l,\eta/l,\eta/l\). Here \(t/\delta\to0\) as \(j\to\infty\). If \(S=S'\), sum instead over the two divisions S,R and use these three pivots in the preceding estimate.
* For \(0<d<\delta/100\) add a flipped pivot of mass \(\ge e^{-m}/l\), \(m=\lceil\log(1/d)\rceil\le v+1\). The constraints are the total, \(x_S,x_R,x_{S'}-x_S\). The first three pivots have determinant of absolute value 1 on the first three rows and are zero on the last, the flipped pivot has coefficient \(\pm1\) on that row. The three widths cost \(O(t^3)\). Each other coordinate has four choices of its S,R membership and can flip only if its mass is \(<e^{1-m}\). The remaining harmonic integral per coordinate is at most \(4(2v-m+1)\). Consequently with \(k=l-5\) the price in this case is
\[
 \ll_\eta \frac{l^4}\delta\int_{cj}^\infty\sum_{1\le m\le v+1}
           e^{m-3v}\frac{[4(2v-m+1)]^k}{k!}\,dv
 \ll_\eta \frac{l^4}\delta 4^k e^{-cj}.
\]
For the last inequality use [L22 §3](unique.md): the density \(e^{-w}w^k/k!\) at \(w=2v-m+1\) sums to at most 3 over a translate of the nonnegative unit lattice. The reciprocal factors of the pivots were charged before eliminating them. Choices of the minimum and of the three or four ordered pivots leave respectively \(1/(l-4)!\) and \(1/(l-5)!\). After dropping the remaining cuts there is no multiplicity for designating T, which was determined by the size split. This proves (4) with constants independent of \(\xi\). Since \(c>b+\log2\), (4) divided by \(2^j\) tends to zero in the indicated order of limits.

## 5. The charge that survives

Take \(X\to\infty\) first, and \(\xi\downarrow0\) next. In the integral defining \(\mathcal H_j(0)\) remove \(\min y_i<e^{-cj}/2\) temporarily. The added mass is \(O_c(2^j e^{-I(c)j})\), \(I(c)=c-1-\log c>0\). Indeed \(1/z\) is bounded and \(r<1\); insert \(e^{1-r}\), integrate \(D_y(a-z)^2\) over the full breakpoint line and use [L22 §2](unique.md) with j variables, \(\tau=e^{-cj}\). The resulting integral is bounded by an absolute multiple of
\[
   \frac{2^j}{j!}\int_0^\infty e^{-w}(\min(w,cj)+C)^j\,dw
                   +O(1/j!).
\]
The same incomplete Gamma and Stirling bounds there apply. Without the minimum cut, substitute \(y=r x\) and \(z=a-rs\): the radial \(dr/r\) and the Jacobian r cancel. Thus
\[
 \mathcal H_j(0)=
 \int_{r_0}^{r_1}\int_{s_0}^{s_1}
       \int_{\max x_i<\eta/r}D_x(s)^2\,d\mu_j^1(x)
             \frac{ds\,dr}{a-rs}+O_c(2^j e^{-I(c)j}).
\]
This is finite for each sufficiently large j by L19. For fixed \(r,s\), after division by \(2^j\) the inner integral tends by [L20 §3](palm.md) to the ordinary sharp envelope \(1/(\pi^2\sqrt{s(1-s)})>1/2\) times the probability that all pieces in its two-bin law have mass \(<\eta/r\). The threshold is a continuity point. The smaller bin has size \(\le.03\). In the larger bin require its first three independent \({\rm Beta}(1,1/2)\) removal fractions to be in \((.26,.28),(.30,.38),(.49,.54)\), respectively. Each piece and the remainder is \(<\eta/r_1\), and the event has probability
\[
       (\sqrt{.74}-\sqrt{.72})(\sqrt{.70}-\sqrt{.62})
       (\sqrt{.51}-\sqrt{.46})>2\cdot10^{-5}.
\]
By Fatou, with \(1/(a-rs)>2\), this gives \(\liminf 2^{-j}\mathcal H_j(0)>2\cdot10^{-11}\). Now combine §§3–4 to prove (1). This uses no uniformity in j of the prime-distribution error.

**Limit of this argument.** When \(\delta=0\), the 00 cell can disappear and the complementary assignment can cancel the whole q-class. It would be invalid to use (4) there. Moreover the five-order lower bound does not decide a single order or any first-moment sign; it cannot be booked as progress on the twin-prime lower bound without an additional signed argument.

Check: offcentre97.py certifies the arithmetic in (3), the prime-modulus budgets and the lower probability, checks 300 exact near-complement configurations with no 11 cell, and tests the tag identity at both actual shifts at a finite auxiliary cut. These finite examples do not test the asymptotic parameter regime.
