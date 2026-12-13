# Four independent integer factors at level \(x^{.561}\) for one moving residue

12 December 2026. A paper deduction for review. The external inputs are [Karalis–Cleveland, Proposition 7.1, p. 18](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18), a preprint, and [Assing–Blomer–Li, Theorem 2.3, pp. 4–5](https://arxiv.org/pdf/2005.13915v1#page=4) as used in [the composite-factor Type I estimate](abl-composite.md). The combinatorial argument is [empty-pattern §3](../round2/empty-pattern.md) with different endpoints. [Stopped presieving](../round2/stopped-presieve.md), [the multiplicity review](audit-stopped-presieve.md) and [grouped prime rectangles](../round2/five-odd.md) are used below. No priority assertion is intended.

## 1. Statement

Let \(N=2x\) be a sufficiently large even integer, \(L=\log x\), and \(I\) any common subinterval of \([x,3x/2)\). Take positive integers
\[
     a\le x^{.120},\quad b\le x^{.194},\quad
     c\le x^{.206},\quad e\le x^{.041},\qquad (abce,N)=1.
\]
For fixed \(A,C>0\) let \(\alpha,\beta,\gamma,\lambda\) be independent complex arrays with each coefficient at \(n\) bounded by \(\tau(n)^C\). Then
\[
 \sum_{a,b,c,e} \alpha_a\beta_b\gamma_c\lambda_e
  \left(\sum_{\substack{p\in I\ {\rm prime}\\p\equiv N\bmod abce}}\log p
       -\frac{|I|}{\varphi(abce)}\right)
              \ll_{A,C} xL^{-A}.                                      \tag{1}
\]
The four factors may share primes with each other. Their weights may depend on \(N,I\). The conclusion includes the absolute value in any one array index **after** summing over the other three with common weights. Joint phases on the full modulus are outside this claim. For example the terms with \(a,b,c\) in the separate prime exponent intervals \([.111,.120],[.192,.194],[.198,.206]\) all have \(abce\ge x^{.501}\). Larger ranges in some coordinates of [the earlier cell](../round2/empty-pattern.md) remain useful.

## 2. The multiplicities and Type I estimate

Write \(q=abce\), let \(w(q)\) be the convolution of the four arrays truncated to their displayed ranges and to units modulo \(N\), and put
\[
 F(v)=\sum_q w(q)
      \left(1_{q\mid N-v}-\frac{1_{(v,q)=1}}{\varphi(q)}\right).
\]
Set \(B=4\lceil C\rceil+4\). The sum of absolute values of all representations of any \(q\) is at most \(\tau(q)^B\), by bounding the number of choices of each divisor by \(\tau(q)\). The same holds for every sub-convolution. For \(v\in I\) this gives
\[
 |F(v)|\le \tau(N-v)^{B+1}+\sum_{q\le x^{.561}}\tau(q)^{B+1}/q
 \ll_C \tau(N-v)^{B+1}+L^{O_C(1)}.
\]
Use \(q/\varphi(q)\le\tau(q)\) and \(\tau(n)^j\le\tau_{2^j}(n)\) for fixed integer \(j\). In particular for every fixed integer \(k\ge0\),
\[
 \sum_{v\in I}\tau(v)^k |F(v)|^2\ll_{k,C} xL^{O_{k,C}(1)}
\]
by Cauchy, since both \(v,N-v\) are positive and \(O(x)\).

For each unit-bounded array \(c_d\) use [the general ABL reduction §1](abl-composite.md) with
\[
 d\le x^u,\quad t=b,\quad m=ace,\quad
 u=.630,\quad v_{\rm mod}=.561,\quad
 b_{\rm mod}=.367,\quad w=.194.
\]
The coefficient on \(m\) has size \(x^{o(1)}\) and \(m\) is odd. Here \(v_{\rm mod}+b_{\rm mod}=.928\) and \(u+w=.824\). The bound \(DM\ll x^{.997}\) on every dyad gives the required saving on \(H/T\) in that proof. For \(b\le x^{.001}\) one can directly sum the \(O(1)\) discrepancy on each coprime triple, for a cost \(x^{.998+o(1)}\). On the rest the composite-factor result applies with its blockwise alternative to \(h_0<w_0\), since the other inequalities read
\[
 h_0=.191,\qquad h_0+3w=.773<25/32,\qquad
 u+2v_{\rm mod}+w=1.946,\qquad 3u+v_{\rm mod}+w=2.645.
\]
Thus the main term for \(d\mid v,\ q\mid N-v\) on \((d,q)=1\) is \(|I|/(dq)\) in the weighted aggregate with a power saving. The model term \(1_{(v,q)=1}/\varphi(q)\) on \(d\mid v\) has exactly this main term, with error \(O(\tau(q)/\varphi(q))\) by inclusion-exclusion. Both terms vanish for \((d,q)>1\). Summing the endpoint errors costs \(x^{.630}L^{O_C(1)}\). This proves the uniform input
\[
 \sum_{d\le x^{.630}}c_d \sum_{v\in I,\ d\mid v} F(v)
              \ll_{A,C}xL^{-A}.                                       \tag{2}
\]

## 3. Bilinear estimates

Write \(P,M\) for the two scales of a full rectangle with product \(X=PM\asymp x\), and \(p_0=\log_x P\). Use K5 lines 1655–1698 at scale \(X\) and residue \(N\), with \(\epsilon=10^{-7}\). Its first array is one-bounded, rough at scale \(X\), and satisfies its Siegel–Walfisz condition with fixed data. Its second array is one-bounded. If \(p_0\) is within \(O(1/L)\) of a row \([l,h]\) below, then the sum of these two arrays against \(F(rm)\) for the rectangle of products \(rm\in I\) is \(O_{A,C}(xL^{-A})\) for fixed data. Product-endpoint restrictions are imposed by retaining full rectangles only.

For slot exponent upper bounds \(i,j,k\) the margins in the table are
\[
  10^6(l-i,\ 1-2h-j-2k,\ 57/32-h-i-5j-2k,\ 2-2h-i-4j-3k).
\]
The minimum 10 permits all the \(15\epsilon\) losses and constant changes of scale eventually. The singleton 1 uses scale \(1/2\). Each slot is a separate convolution of the indicated arrays. Any smaller dyadic scales only improve the bounds.

| range of \(p_0\) | first | second | third | margins |
|---|---|---|---|---|
| 0.00001–0.04110 | 1 | c | abe | 10,1800,150,28800 |
| 0.04110–0.08200 | e | c | ab | 100,2000,250,29000 |
| 0.12010–0.16110 | a | c | be | 100,1800,150,28800 |
| 0.16110–0.20210 | ae | c | b | 100,1800,150,28800 |
| 0.20210–0.23510 | b | c | ae | 8100,1800,150,28800 |
| 0.23510–0.27610 | be | c | a | 100,1800,150,28800 |
| 0.27610–0.28200 | ce | b | a | 29100,2000,42250,53000 |
| 0.31410–0.35510 | ab | c | e | 100,1800,150,28800 |
| 0.35510–0.39610 | abe | c | 1 | 100,1800,150,28800 |
| 0.39610–0.40200 | ace | b | 1 | 29100,2000,42250,53000 |
| 0.40200–0.41900 | bc | ae | 1 | 2000,1000,157250,118000 |

For each row discard any slot index with \(\tau(q_i)>L^D\), where \(D\) is a sufficiently large fixed number. This preserves independence. Every discarded tuple has \(\tau(q)>L^D\). Thus at each \(v\) its total absolute contribution, summed over the discarded tuples, is bounded by
\[
 L^{-D}\left(\tau(N-v)^{B+2}+\sum_{q\le x^{.561}}\tau(q)^{B+2}/q\right).
\]
Each \(v\) occurs at most \(\tau(v)\) times as \(rm\). Hence the discarded cost in a bilinear rectangle is \(O_C(x L^{-D+O_C(1)})\). The retained slot weights are bounded by \(L^{BD}\). Divide each by that bound, use K5 on \(O(L^3)\) dyadic triples with a correspondingly larger requested saving, and restore the normalization. This proves the asserted bilinear input for every fixed logarithmic saving. There is no need to discard repeated or common prime factors of \(q\).

## 4. Rough transfer and elimination of composites

For any one-bounded coefficients \(c_d\) put
\[
 W(v)=\sum_{\substack{d\mid v,\ d\le x^{.629}\\P^-(d)\ge x^{.082}}} c_d.
\]
Allow \(P^-(1)=\infty\). Then for every \(A>0\),
\[
 \sum_{\substack{v\in I,\ \mu^2(v)=1\\P^-(v)\ge x^{.082}}}
       W(v)F(v)\ll_{A,C}xL^{-A}.                                      \tag{3}
\]
Here is how [the stopped proof §§3–6](../round2/stopped-presieve.md) and [its weighted review §§3–4](audit-stopped-presieve.md) apply. The short part of the stopping identity uses \(d\) times a divisor at most \(x^{.0005}\), hence fits (2). The crossing product is in \((x^{.0005},x^{.00051})\). Removing its smooth part of size at most \(x^{.0001}\) leaves a rough first array in the first table row. Its uniform Siegel–Walfisz proof is unaffected since the four weights enter only in the modulus slots. The larger smooth parts have support \(O_K(xL^{-K})\) for arbitrary \(K\) by the Rankin bound in the stopped proof. The final single-prime removal uses \([.00001,.082]\) from the first two rows in place of \([.00001,.09]\). Those primes do not divide any \(d\) in \(W\). The number of factors above the new threshold is at most twelve eventually, and \(|W(v)|\le2^{12}\). Exceptional sets of cardinality \(O_K(xL^{-K})\) with multiplicity \(O(\tau(v)^2)\) cost \(O_C(xL^{-K/2+O_C(1)})\) by the moment estimate in §2. Take \(K\) sufficiently large in terms of \(A,C\), and then the requested saving in §3 sufficiently large for the partition sizes. This proves (3) keeping the full coprimality term.

Write
\[
 S=[.082,.1201],\qquad M_0=[.282,.3141],\qquad G=[.419,\infty).
\]
Let \(i,j\) count prime factors of \(v\) with \(\log_x\) in \(S,M_0\), respectively, and let \(h\) count primes dividing \(v\) in \((\sqrt v,x^{.582}]\). On the support of (3) use
\[
                   H=1-i-j-h+2ij+\binom j2 .
\]
The terms are bounded combinations of allowed divisor polynomials since \(2(.3141)=.6282<.629\) and \(.1201+.3141=.4342\). For \(h\) freeze the root at the left endpoint on each interval of ratio \(1+L^{-D'}\). The total boundary error is supported on \(v=pm\) with \(|p-m|\ll L^{-D'}\sqrt x+1\), of cardinality \(O(L^{-D'}x+\sqrt x)\). The moment bound gives the required saving with \(D'\) large. Use the uniform estimate (3) with a larger logarithmic saving for this partition.

Delete all products having a nonempty subproduct with log exponent in \((.1201,.282)\) or \((.3141,.419)\). In detail, use [the grouped-factor proof §2](../round2/five-odd.md) with at most twelve prime factors. Partition the prime ranges geometrically, discarding boundary strips for subproduct membership, endpoints of \(I\), and the moving square root. A strip of ratio \(1+O(L^{-D'})\) around \(x^\theta\), \(\theta\ge.082\), for a subproduct costs \(O(xL^{-D'}+x^{1-\theta})\) integers by summing over its multiples. The moving cutoff costs the strip above. On each retained box \(H\) and the choice of a first eligible subset are constant. Permit repetitions with a negligible square-divisor error. The selected factors make a rough Siegel–Walfisz array by fixing all but one prime and using K5 lines 1653–1654, with bounded multiplicities. Apply §3 to that array and its complementary group. The number of boxes is polynomial in \(L\) for fixed \(D'\), and the exceptional-set estimate used for (3) still applies. Thus deletion costs \(O_{A,C}(xL^{-A})\).

Every surviving nonempty subproduct now has exponent in \(S\cup M_0\cup G\). Two small factors are impossible since \([.164,.2402]\subset(.1201,.282)\). A small and a middle factor together have exponent at least \(.364>.3141\), hence at least \(.419\). With no large factor the only composite count by size could be one small and three middle factors, but their total is at least \(3(.419)-2(.1201)=1.0168\). Three large factors cannot occur. Two large factors exclude any middle one. With no small factor the larger of the two is above \(\sqrt v\) and at most \(x^{.581+o(1)}\), giving \(h=1\). With a small factor both are below \(\sqrt v\) since \(.419+.082>.5\), giving \(h=0\).

With exactly one large factor the possible composite counts and values are
\[
 (i,j,h)=(1,0,0),\quad (0,1,0),\quad (0,2,0),\quad (1,1,1).
\]
Indeed \(1-.3141>.582,\ 2(.282)>.5,\ .1201+.3141<.5,\ 1-.419<.582\), and \(.082+2(.282)+.419>1\). Errors of \(O(1/L)\) in the total exponent cause no change. Substitution gives \(H=0\) in every composite case and \(H=1\) for primes. This proves the unweighted prime version against \(F\), uniformly in \(I\). Partial summation restores \(\log p\). On primes \(p\ge x\) the indicator \(1_{(p,q)=1}\) is one. The ordinary PNT and \(\sum_q |w(q)|/\varphi(q)\ll_C L^{O_C(1)}\) give (1).

## 5. Reuse and limitation

The same truncation and moment argument works for any other fixed number of independent divisor-bounded integer arrays whenever all the slot and Type I bounds hold. For example the original \((.14010,.15410,.20620,.033)\) table in [empty-pattern §2](../round2/empty-pattern.md) also covers arbitrary integer labels by taking \(t=a,\ m=bce\) in [the composite estimate](abl-composite.md). At \(u=.592\), \(v_{\rm mod}=.5334\), \(w=.14010\), one has \(\log_x(DM)\le.98530+o(1)\), \(h_0+3w=.54570\), \(u+2v_{\rm mod}+w=1.79890\), \(3u+v_{\rm mod}+w=2.44950\). For \(a\le x^{.001}\) use the trivial discrepancy as in §2.

The product of three primes each above \(x^{.14868}\) and of total exponent above \(.5\) cannot occur as \(abce\) in (1). Both \(a,e\) would have to equal 1 and the other slots together have upper exponent \(.400\). Thus the estimate extends small-factor coverage, while the large-factor obstruction in the original fixed-even problem remains.
