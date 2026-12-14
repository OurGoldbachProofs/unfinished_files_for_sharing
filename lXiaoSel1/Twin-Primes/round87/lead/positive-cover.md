# R87e · Exact target erasure with a positive, budgeted collar

**Internal paper proposition, no precedence claim.** On an odd prime row prescribe *any* list S of at most \(\sqrt p(\log p)^{1/10}\) product matchings. We produce a multiplier in \([0,1]\) that vanishes on S and changes the operator by \(O((\log p)^{-11/10})\). Outside S there is a price: additional **fractional** deletions. Even the total extra weight is bounded. This is not a bound on the original S-sum alone. In particular it is invalid to delete just the positive terms and keep all negative terms by this result. The construction accepts the actual high-order exclusions, not just the unrestricted kernel.

## 1. Statement and inputs

Use \(m=p-1,\ \Gamma=\mathbb Z/m,\ T=\log p\), a generating multiplicative character \(\chi\), and
\[
 D_{ji}=m^{-1}\sum_{v\ne0}\chi^{i-j}(v)e_p(cv)\qquad (c\ne0\bmod p).
\]
For a function w on \(\Gamma\), put \(D[w]_{ji}=D_{ji}w(i+j)\); \(\widehat w\) denotes the Fourier transform normalized by \(1/m\), \(\|w\|_W=\sum|\widehat w|\). Thus \(\|w\|_\infty\le\|w\|_W\) and pointwise multiplication is submultiplicative for this norm. We use two preceding paper bounds.

* [R87c (1)](six-cycle.md), from the Katz bound in Xi's Lemma 2.2 and a six-step cycle count: for \(|w|\le1\) on a set U, zero elsewhere,
\[
 \|D[w]\|^6\ll |U|^3/p^2+E_3(U)/p^{5/2},
 \qquad E_k(U)=\|1_U^{*k}\|_2^2 ,
 \tag{1}
\]
where convolution and vector norms are unnormalized, and matrix norms here are operator norms.
* [R87d §2](affine.md), from weighted BSG, affine-group growth and the curve \((z^2,cz)\): if \(\|w\|_W=p^{o(1)}\) (an upper bound) and \(\sum_s|w(s)|\le p^{1-\epsilon}\) with fixed \(\epsilon>0\), then \(\|D[w]\|\ll_\epsilon p^{-\sigma}\) with \(\sigma=\sigma(\epsilon)>0\), since \(\|\widehat w\|_\infty\le\sum |w|/m\). The zero mask is included. A fixed number of Fourier restrictions of projective cost \(p^{o(1)}\) can still multiply this latter bound at the expense of reducing \(\sigma\). Such a loss **cannot** be taken on a logarithmic saving.

**Proposition.** Given any \(S\subseteq\Gamma,\ |S|\le\sqrt p\,T^{1/10}\), there is \(w:\Gamma\to[0,1]\) with
\[
 w|_S=1,\qquad \sum w\ll\sqrt p\,T^8,\qquad
 \|D[w]\|\ll T^{-11/10}.
 \tag{2}
\]
Thus \(1-w\) is the multiplier in the opening claim. A second version is valid on the table after deleting the union of any fixed number J of [R86 slants](../../round86/literature/slanted-order.md):
\[
 \operatorname{ord}(\chi^{a i-b j-d})\le p^{1-\delta},
 \qquad \gcd(a,m),\gcd(b,m)\le p^{\delta/4},\quad 0<\delta<1
 \tag{3}
\]
with fixed gap exponent, possibly different fixed exponents at different slants. If B is the resulting binary mask, then
\[
 w|_S=1,\quad 0\le w\le1,\quad
 \sum w\ll_{J,\delta}\sqrt p\,T^8+p^{1-\delta/5},\qquad
 \|B\odot D[w]\|\ll_{J,\delta} T^{-11/10}.
 \tag{4}
\]
Use the minimum exponent for the displayed sum bound; \(\odot\) denotes entrywise product. The selected w may depend on S and on the slants. Neither result needs randomness. In (4) one may additionally keep the good part of one R87c power-saving low-energy cut and one of the R87d power-saving real masks in \([0,1]\) (a product filter or two axis filters with both factors bounded by one), with the same type of norm estimate. Allowed parameters in those cuts must stay fixed.

**Sign consequence.** On the indicated table with any unit input and output vectors let \(x_s\) denote the real part of their contribution at \(i+j=s\), after a common rotation if desired. If S contains only nonnegative contributions, (2) or (4) implies
\[
 \sum_{s\in S}x_s\le
  \sum_{s\notin S} w(s)(x_s)_-+O(T^{-11/10}).
 \tag{5}
\]
The negative mass needed is now at least the **full** prescribed positive mass up to the error. It need not lie at the original positions. Its weighted sum can in turn be bounded by the sum of the \(\lceil\sum w\rceil\) largest negative magnitudes outside S, by \(0\le w\le1\). This strengthens a localization consequence of R87d for this narrower size range, not its absolute bound on the unpaid scalar.

## 2. Why fifth powers rather than a direct union

We first record a polynomial fact. For \(0<t\le B/2,\ M\ge2\), there is a real polynomial \(P\) of degree \(O(\sqrt{B/t}\log M)\) with \(P(0)=0,\ 0\le P\le1\) on \([0,B]\) and \(1-P\le M^{-1}\) on \([t,B]\). Take
\[
 P(x)=1-\left(
 \frac{T_n((B+t-2x)/(B-t))}{T_n((B+t)/(B-t))}
 \right)^2 ,
\]
where \(T_n\) is the Chebyshev polynomial. In fact the denominator is \(\cosh(2n\,\operatorname{artanh}\sqrt{t/B})\); \(n=\lceil\sqrt{B/t}\log(2M)\rceil\) suffices. As a polynomial in \(x/B\) the sum of coefficient magnitudes is at most \(C^{n+1}\) by the elementary three-term recurrence: the affine argument has coefficient sum at most 7. Markov's inequality on \([0,B]\) gives \(P(x)\ll n^2 x/B\ll(\log M)^2 x/t\). We will always take \(M=T^{12}\), with p sufficiently large.

Start with \(U=S\). While \(E=E_3(U)>p^{5/2}T^{-33/5}\), put \(r=|U|\) and form the **nonnegative** potential
\[
 V=1_U*1_U*1_U*1_{-U}*1_{-U},\quad
 t=E/(2r),\quad B_0=r^{1/4}E^{3/4}.
\]
Its sum on U is E. More importantly,
\[
 \|V\|_\infty\le\|V\|_W
 =m^{-1}\sum_z|\textstyle\sum_{s\in U}\chi^s(z)|^5
 \le\sqrt{E_2(U) E}\le r^{1/4} E^{3/4}.
 \tag{6}
\]
The last step is Cauchy between moments 2 and 6. This is the reason that a positive clipping procedure can reach the desired logarithm. Using the degree bound with only \(V\le r^4\) would not suffice. In particular \(t\le B_0/2\), and
\[
 \sqrt{B_0/t}=\sqrt 2(r^5/E)^{1/8}\le\sqrt2\,T^{71/80}.
 \tag{7}
\]
Use \(P(V)\) with parameters \(t,B_0,M\), then replace U by \(U\cap\{V<t\}\). The new energy is at most E/2 by positivity of convolution and summing the old V over the new U. There are \(O(\log T)\) steps since the initial energy is at most \(|S|^5\).

Let \(F=1-\prod(1-P(V))\), product over the executed steps, with empty product 1. Then \(F\in[0,1]\), \(1-F\le T^{-12}\) on every discarded label of S, and
\[
 \log(1+\|F\|_W)\ll T^{71/80}(\log T)^2=o(T),\qquad
 \sum F\ll (\log T)^3\sqrt p\,T^{36/5}\ll\sqrt p\, T^8 .
\]
Indeed (6) bounds the Wiener norm of \(V/B_0\) by one, and for the mass one sums \((\log M)^2 r^5/t\) using \(r^6/E\le\sqrt p\,T^{36/5}\). By R87d, \(D[F]\) saves a fixed power of p.

Take \(w=F+(1-F)1_S\). On the discarded labels the correction costs at most \(\sqrt p\,|S|T^{-12}/m\) by Schur, since each row and column sees one entry per label. On the final U it costs \(O(T^{-11/10})\) by (1). This proves (2). No cancellation under a change in the sign of V, and no large collection of overlapping approximate subgroups, is needed.

## 3. Preserving the earlier order exclusions

Simply expanding all order tests after (1) would lose \(\tau(m)^{O(1)}\), more than the gain justified by (7). The following second polynomial is used **before** applying (1).

Start with the final U from §2. For every fixed row and every fixed column, each bad slant in (3) gives a set of labels \(s=i+j\) on that line. While any such set hits at least \(\sqrt p\,T^{-11/10}\) of the remaining labels, record that line and slant and remove those labels. There are \(k\le T^{6/5}\) recordings. On the final remainder the union of bad entries has maximum row and column degrees \(\le J\sqrt p\,T^{-11/10}\). Thus for any matching coefficients bounded by one, **on that remainder**, (1) still gives \(O(T^{-11/10})\) after the slant restrictions: subtract from the unrestricted matrix its bad edges, using Schur on that sparse intersection. The low energy still holds by monotonicity.

To price all the recorded labels at once, write their order tests as \(\operatorname{ord}\chi^{c_i s+d_i}\le p^{1-\delta_i}\), \(1\le i\le k\), with \(\gcd(c_i,m)\le p^{\delta_i/4}\). Put
\[
 x_i(s)=\log_p\gcd(c_i s+d_i,m).
\]
Then \(0\le x_i\le1\) and \(\|x_i\|_W\le1\): expand the logarithm into the sum of \((\log_p l)1_{l^j\mid c_i s+d_i}\) over prime powers dividing m. Every congruence indicator is empty or the indicator of a coset, with Wiener norm at most one. Every recorded hit has \(x_i\ge3\delta_i/4\) for p sufficiently large. Set
\[
 J_i=1_{x_i\ge\delta_i/2}.
\]
It is a union by exact gcd of divisibility tests, so \(\|J_i\|_W\le \tau(m)^2=p^{o(1)}\). Its support has size at most \(\tau(m) p^{1-\delta_i/4}\): sum over divisors \(d\mid m,\ d\ge p^{\delta_i/2}\) and use \(\gcd(c_i,d)\le p^{\delta_i/4}\).

There are polynomials \(u_i(s)\) in \(x_i(s)\) of degree \(O_\delta(\log T)\) valued in \([0,1]\), with \(u_i\le T^{-20}\) if \(x_i<\delta_i/2\) and \(1-u_i\le T^{-20}\) if \(x_i\ge3\delta_i/4\). Use the binomial upper tail of \(n\gg_\delta\log T\) independent Bernoulli trials of parameter \(x_i\), at threshold \(5n\delta_i/8\); the two bounds follow from Hoeffding. By binomial expansion and the norm of \(x_i\), \(\|u_i\|_W\le3^n=T^{O_\delta(1)}\). Put \(Z=\sum u_i\). If \(k>0\) use the polynomial fact with \(t=1/2,\ B=k,\ M=T^{12}\), and set
\[
      F_1=\left(\sum_{i=1}^k J_i u_i\right)\frac{P(Z)}Z ,
 \tag{8}
\]
where the quotient is the polynomial obtained by deleting the zero constant coefficient. If \(k=0\), use \(F_1=0\). This is a soft union, **not** a termwise addition of prices. The first factor lies between \(Z-kT^{-20}\) and Z, so \(0\le F_1\le1\) (including at \(Z=0\)); on every recorded label \(Z\ge1/2\) and \(1-F_1\le2T^{-12}\). Its support is inside \(\bigcup_i\{J_i=1\}\), of size \(\le p^{1-\delta/5}\) eventually. Finally,
\[
 \log(1+\|F_1\|_W)\ll_\delta
 \log(2\tau(m))+T^{3/5}(\log T)^2=o(T).
\]
Indeed the coefficient bound for \(P(Z)/Z\) contributes \(C^{O(\sqrt k\log T)}\) in powers of \(Z/k\), with overall prefactor \(1/k\). The essential feature is that the large Wiener cost of \(J_i\) is paid just **once** in (8), never raised to this degree.

For (4) use \(G=1-(1-F)(1-F_1)\) and \(w=G+(1-G)1_S\). The mass and Wiener bounds permit R87d on G, even after the slants. The correction on the discarded or recorded labels is handled by Schur as before. The remaining labels were dealt with at the beginning of §3. For an extra R87c removal its intersection with the correction has the old power saving before order masks, by (1) with the old small energy and arbitrary matching weights; the loss \(p^{o(1)}\) is then harmless. For an extra R87d removal, its intersection with G is still of small Wiener norm and mass, or an axis contraction. Its intersection with the correction is an allowed product weight bounded by one, or an axis contraction of the same correction. These arguments also handle the joint intersection of the two extra cuts. ∎

## 4. The arithmetic cost and range

Use precisely the signed complete rows of [R87c §3](six-cycle.md), \(L=\log X,\ \ell=\log L,\ h=\pm2,\ H=\mathfrak S_2 X/L^2\), true lists \(LP,Lf'\) on \(X<n\le2X\) and the conductor cuts there. Recall \(P\) indicates primes, \(F_I\) indicates distinct two-prime products whose smaller prime's base-X logarithm belongs to I, and
\(f'=-P+\tfrac12 F_{(.161,.170]}+\tfrac12 F_{(.206,.46]}+F_{(.46,\infty)}\).
At every \(p\parallel q\) with \(\log p\ge L^{.96}\), prescribe a set \(S_p\) satisfying (2)'s cardinality constraint, possibly depending measurably on the actual two vectors at that \(q,\beta\). At each prime use one w from (4) and retain the multiplier
\[
                  \prod_{p}(1-w_p(i_p+j_p)).
\]
This makes **every entry** targeted by at least one \(S_p\) exactly zero. Ties may be ordered lexicographically throughout. The cost after complete numerator summation, summed absolutely in q and integrated in \(\beta\), for each fixed h, is \(o(X)\); hence \(o(H)\) after the log weights are removed. This allows targeting the largest real contributions of either sign within each local product classification. No change to the arc complement is made.

Indeed there are at most \(L^{.04}\) eligible primes per q. The local logarithmic costs sum to \(O(L^{.04-1.1\cdot.96})=O(L^{-1.016})\). The CRT proof in R87c §3 applies with the following replacements: at these primes the old good operator and the further restricted one both cost \(\le 1+O((\log p)^{-1.1})\); the removed part has norm \(O((\log p)^{-1.1})\). At primes forced diagonal by the two R83 divisor cutoffs the allowance is still \(8/(p-1)\) by entrywise domination. Thus the union in first-hit order has operator bound \(O(\ell^{O(1)}L^{-1.016})\). All remaining older cuts away from these primes are as before. The oscillation in \(\beta\) has modulus one. If the optional earlier graph was removed, its intersection with the aggregate mask is priced once at the stricter R86 graph budget since that aggregate mask is in \([0,1]\). With the original integrated energies \(O(XL)\), the asserted cost follows. The even relative projection is used only where justified, e.g. in the mean of the two orientations.

The exponents are not special: for \(|S|\le\sqrt p\,T^\alpha,\ \alpha\ge0\), local saving \(T^{-\beta_0}\) with \(\beta_0>1\), (7) and (8) require \(5\alpha+6\beta_0<8\) and \(\alpha+\beta_0<2\). Use \(E\le p^{5/2}T^{-6\beta_0}\) as the stopping condition and increase the accuracy parameters if needed. With \(\log p\ge L^\rho\) one needs \((1+\beta_0)\rho>2\) for simultaneous deletion at all such primes. Thus every fixed \(\alpha<2/5\) is possible at some fixed \(\rho<1\). No statement about a fixed positive power beyond \(\sqrt p\) for **arbitrary** masks follows. Repeating the procedure does not come free: a new mask may depend on existing corrections whose Wiener norm or multiplicity is not controlled. On the entire table the operator is unitary, and no general theorem permits erasing every sign. In particular these are not costs to subtract from the unproved sufficient bound \(\liminf R_{f'}\le.71512\).

## 5. Finite verification and a sign warning

Run *py -3 -B round87/lead/erase87.py* from the report root. At \(X=2^{21},p=257,\beta=0\), use [R87a's true lists](matching.md), the same three finite slants and the 64-edge graph, both h. Choose both signs of the labels \(10,66,98,70,22,106,62,110,102\bmod256\) (18 labels). These were chosen to illustrate a large positive actual subtotal. The script checks (6) in integers: \(E_2=2598,\ E_3=669504,\ \max V=40216\), cap \(\lceil\sqrt{E_2E_3}\rceil=41706\); in this small example no labels survive the first energy halving. For an independent stress test also include the two symmetric heavy-column filters at \(i=\pm1\) for the finite relative order test, before final exact correction. This deliberately runs both layers even though the second is redundant. Small fixed degrees 3 and 8 check only the algebra of the construction, not the asymptotic constants. Invert the same Galois images as in [R87c §4](six-cycle.md), separately on each conjugate pair before rational weighting. The table omits both L factors.

|quantity|edges with nonzero weight|exact constant coefficient in the power basis|real diagnostic|
|---|---:|---:|---:|
|target alone|1116|−141867855/8192|+628774.43|
|target plus the positive collar|3968|nonzero, digest 23555c824903a056…|−61574.44|

In this row the two diagnostics even have opposite signs. Exact nonvanishing follows from the power-basis coefficients, not from rounding. This is a warning against applying (2) or (4) to S alone. It is not a claim that these tiny parameters realize an asymptotic saving or that they prove the outstanding sign of the residual.
