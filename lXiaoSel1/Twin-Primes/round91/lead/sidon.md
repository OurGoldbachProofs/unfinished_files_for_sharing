# R91 · A sixth-moment route for the flat chirp test

**Claim of this paper note, not a priority or formalization claim.** Let \(p\) be an odd prime, \(m=p-1\), \(\xi\) a primitive root, \(\Gamma=\mathbb Z/m\), \(e_D(x)=\exp(2\pi i x/D)\). Put
\[
       S(k,l;c)=\sum_{u\in\Gamma}e_m(k u^2+l u)e_p(c\xi^u).
\]
For some absolute \(\delta>0\), uniformly in the choice of \(\xi\) and in \(c\ne0\) in \(\mathbb F_p\),
\[
       \boxed{\displaystyle \sum_{k,l\in\Gamma}|S(k,l;c)|^6
                       \ll p^{11/2-\delta}.}                               \tag{1}
\]
In particular apart from \(O(p^{1-\delta/2})\) values of k, one has
\(\max_{l,c\ne0}|S(k,l;c)|\le p^{3/4-\delta/12}\), where l is unrestricted and only c must be nonzero. Indeed \(c=\xi^a\) can be absorbed by translating u and changing l, and Markov costs \(p^{9/2-\delta/2}\) per exception. No coprimality on k is imposed. This beats the elementary differencing estimate \(O(p^{3/4})\) for almost all k **at once for every modulation l**, not just for most pairs \((k,l)\). The elementary estimate follows by differencing once in u: all nonzero increments leave a character times a nontrivial additive phase on \(\mathbb F_p^\times\).

The novelty to check against the literature is the particular cyclic-ring incidence input below and its use for this complete mixed sum. The proof here uses only counting, elementary Fourier orthogonality and finite sumset arguments included in full. The conclusion does **not** give the maximum over k nor an estimate for arbitrary flat vectors.

## 1. Exact reduction, including the factor 2

Define the log curve
\[
  {\cal P}=\{(\log_\xi t,\log_\xi(1-t)): t\in\mathbb F_p\setminus\{0,1\}\}
    \subset\Gamma^2 .
\]
It has \(m-1\) elements. Each nonzero ordered difference occurs at most once: the two ratios \(t/t'\), \((1-t)/(1-t')\) determine \(t,t'\) by two linear equations, with equal ratios possible only on the diagonal. Write
\[
 C({\cal P})=\#\{(P_0,P_1,P)\in{\cal P}^3:\ P_0\ne P_1,\
                      2\det(P_0-P_1,P-P_0)=0\bmod m\}.
\]
By §§2–5, \(C({\cal P})\ll m^{5/2-\delta}\) for some absolute \(\delta>0\).

Expand the sixth moment with three positive indices \(v_i+h_i\) and three negative indices \(v_i\). Summing in k,l leaves \(h_3=-h_1-h_2\) and
\[
   2(h_1 x+h_2 y+h_1^2+h_1h_2+h_2^2)=0\bmod m,\quad
   x=v_1-v_3,\quad y=v_2-v_3.                                      \tag{2}
\]
Set \(A=\xi^{h_1}, B=\xi^{h_2}\). The sum over \(v_3\) is \(p\,1_{D=0}-1\), where
\[
       D=(A-1)\xi^x+(B-1)\xi^y+(AB)^{-1}-1.
\]
If all h vanish this gives \(m^2\) pairs \((x,y)\) with \(D=0\). If exactly one vanishes there are \(3(m-1)\) increments and m pairs at each, all satisfying (2). In the remaining case \(A,B,AB\ne1\). The equation \(D=0\) parametrizes \({\cal P}\) by
\[
    t=(A-1)\xi^x/(1-(AB)^{-1}),\qquad 1-t=(B-1)\xi^y/(1-(AB)^{-1}).
\]
Two solutions correspond to \(t_0=B(A-1)/(AB-1)\) and \(t_1=(A-1)/(AB-1)\). Write \(P_0,P_1\) for their points. The first solution has \(x_0=-h_1,\ y_0=-h_1-h_2\) and satisfies (2). Also \(P_0-P_1=(h_2,-h_1)\), and \(P-P_0=(x-x_0,y-y_0)\). Thus (2) is precisely the displayed determinant condition. The increments here are in bijection with distinct ordered pairs of points: different increments have different differences and there are \((m-1)(m-2)\) increments. In particular this is **not** a division by 2 in the even-order group.

If \(T_0\) counts solutions \((h_1,h_2,x,y)\) of (2) only, then exactly
\[
 \sum_{k,l}|S(k,l;c)|^6
  =m^2\{p(m^2+3m(m-1)+C({\cal P}))-T_0\},\qquad
 T_0=m\sum_{h_1,h_2}\gcd(2h_1,2h_2,m).                               \tag{3}
\]
For the last equality use the solution \(x_0,y_0\) for every h. Dropping \(-T_0\) and decreasing \(\delta\) to less than \(1/2\) proves (1) once the incidence input is established.

## 2. A cyclic-ring incidence statement and its first reductions

**Proposition.** For any integer \(m\to\infty\), a set \({\cal P}\subset(\mathbb Z/m)^2\) of size \(m-1\) with all nonzero differences distinct satisfies \(C({\cal P})\ll m^{5/2-\delta}\). The same proof applies to size \(m-O(1)\) with a fixed implied constant.

Here and below a direction at modulus d is a primitive normal \((a,b)\) modulo d, i.e. \(\gcd(a,b,d)=1\), up to unit scaling. A line is \(a x+b y=c\bmod d\) with the intercept scaled accordingly. A primitive normal can be made the first coordinate of an invertible linear change over this ring by Bézout; one line has d points. By writing the direction at each prime power \(r^e\parallel d\) uniquely as \((1,t)\) or \((t,1)\) with \(r\mid t\) in the second case, the number of directions is \(d\prod_{r\mid d}(1+1/r)\le d\tau(d)\). Each direction modulo \(d'\mid d\) has at most \((d/d')\tau(d)\) lifts. A primitive point difference, one not divisible in both coordinates by any \(r\mid d\), determines a unique joining line. Two distinct directions with normals \((a,b),(a',b')\) have either empty line intersection or \(\gcd(ab'-a'b,d)\) points therein: straighten the first normal, then solve one linear congruence. The directions coincide modulo \(d'\) exactly when \(d'\mid ab'-a'b\), by the same change of basis.

For a coset of a subgroup of size s in the original plane, the number t of points of \({\cal P}\) satisfies \(t(t-1)\le s-1\). Moreover any nontrivial character has
\[
 \left|\sum_{P\in{\cal P}}\psi(P)\right|\ll\sqrt m,                   \tag{4}
\]
since the square is \(|{\cal P}|\) plus the character sum on the nonzero differences, and at most \(O(m)\) group elements are missing. Thus the inverse image of any primitive line modulo any divisor \(d\mid m\) contains at most \(m/d+O(\sqrt m)\) points, by one-dimensional Fourier inversion.

Suppose the claimed power saving fails. Passing to a sequence, take \(C({\cal P})\ge m^{5/2-o(1)}\), and write \(N=\sqrt m\). All \(o(1)\)'s below are along this sequence; fixed powers of \(\tau(m)=m^{o(1)}\) are harmless. For a nonzero ordered difference \(v=P_0-P_1\) put \(g=\gcd(2v_1,2v_2,m)\). The determinant constraint is one primitive line modulo \(d=m/g\) through both points; its lift has \(mg\) elements, hence \(\le1+\sqrt{mg}\) points of \({\cal P}\). At a given g there are at most \(4(m/g)^2\) possible differences, each unique. Thus the cost at g is \(O(m^{5/2}g^{-3/2})\). Select one g providing \(m^{5/2-o(1)}\) triples; necessarily \(g=m^{o(1)}\). In particular \(d=m^{1-o(1)}\).

If \(r_\lambda\) counts the points on the lifted line \(\lambda\) modulo d, the selected count is bounded by \(\sum_\lambda r_\lambda^2(r_\lambda-1)\). For each direction,
\(\sum_c r_\lambda(r_\lambda-1)\le mg\) by the difference condition; summing directions gives \(m^{2+o(1)}\). The maximum \(r_\lambda\le N^{1+o(1)}\). Consequently some family of distinct lines \({\cal L}\), necessarily of size \(N^{2+o(1)}\), has
\[
  N^{1-o(1)}\le r_\lambda\le N^{1+o(1)},\quad
  I({\cal P},{\cal L})\ge N^{3-o(1)},\quad
  \#\{\lambda\in{\cal L}\text{ of one direction}\}\le N^{o(1)}.       \tag{5}
\]
For instance retain the dyadic size class making the largest contribution. The forthcoming contradictions are uniform under these subpower losses.

## 3. Any intermediate divisor above the square-root scale

If there is a divisor \(q\mid d\) with \(m^{1/2+\eta}\le q\le m^{1-\eta}\) for some fixed \(\eta>0\) along a subsequence, project incidence modulo q. The projected lines, **counted with multiplicity**, have maximum multiplicity \(N^{o(1)}\). Here are the details. All lines above a given line lie inside its lift, which contains \(O(N)\) points by (4). Two of them meeting in \(\ge N^{1-o(1)}\) points of \({\cal P}\) must have \(\gcd(ab'-a'b,d)\ge d^{1-o(1)}\) by the coset bound (a nonempty intersection lifts to a coset of size \(g^2\gcd(ab'-a'b,d)\)). Use, more precisely, threshold \(N^{1-\eta'}\) with \(\eta'\to0\) slowly enough that \(N^{\eta'}\to\infty\) and it dominates every loss already in (5) or in \(\tau(m),g\). For a fixed line, at most \(N^{o(1)}\) others can meet this threshold, by summing the direction lift bound over divisors of d and using (5). Greedily select pairwise lower-intersection lines, losing a factor \(N^{o(1)}\). If the initial multiplicity is larger than a fixed power along a subsequence, take \(\lfloor N^{\eta'/2}\rfloor\) selected lines. The union contains at least
\[
  \lfloor N^{\eta'/2}\rfloor N^{1-o(\eta')}
    -\tbinom{\lfloor N^{\eta'/2}\rfloor}{2}N^{1-\eta'}\gg N,
\]
indeed the ratio to N tends to infinity. This contradicts (4) and proves the multiplicity claim.

Let F be the projected point counts on \((\mathbb Z/q)^2\); \(\sum F^2\le m+(m/q)^2\ll m\) by distinct differences. Choose a common representative normal \(\lambda\) for each projected direction and write \(w_\lambda(c)\) for the multiplicity of the corresponding line. With unnormalized Fourier transforms, the projected incidence count is
\[
 q^{-1}\sum_{\lambda,k}\widehat F(k\lambda)\overline{\widehat{w_\lambda}(k)}.
\]
It upper bounds (5). The term \(k=0\) is \(O(m^{2+o(1)}/q)\). For \(k\ne0,\ (k,q)>m^\eta\), the number of such k is \(\ll q m^{-\eta+o(1)}\), so their cost is \(O(m^{3/2-\eta+o(1)})\) by (4) and \(|\widehat w|\le\sum w\) per direction. Otherwise each frequency \(k\lambda\) appears at most \(m^{\eta+o(1)}\) times: its content \((k,q)\) is fixed, the direction modulo \(q/(k,q)\) is determined, and each lifted normal determines k. Cauchy and Parseval give
\[
 q^{-1}\big(m^{\eta+o(1)}q^2m\big)^{1/2}
       \left(q\sum_{\lambda,c}w_\lambda(c)^2\right)^{1/2}
     \le m^{1+\eta/2+o(1)}\sqrt q .
\]
For a strict saving use the high-content cutoff \(m^{\eta/2}\) instead of \(m^\eta\) in **both** pieces; their respective exponents are then at most \(3/2-\eta/2+o(1)\) and \(3/2-\eta/4+o(1)\). This contradicts (5).

## 4. The remaining ring reduces to a transverse grid

After passing to a subsequence, either §3 applies or d has a divisor n of size \(m^{1-o(1)}\) which is one prime, or the product of two primes each \(N^{1+o(1)}\), possibly equal. To see this take limits of the two largest prime-factor exponents to base m, counting multiplicities and padding by 1. If the largest limit is 1 use that prime. If it is less than \(1/2\), accumulate prime factors to first cross \(1/2+\eta\) in the exponent, with \(\eta>0\) sufficiently small for the overshoot to stay below \(1-\eta\). A largest limit in \((1/2,1)\) already gives §3. For largest limit \(1/2\) repeat the overshoot argument starting with that prime if the second limit is less than \(1/2\); otherwise use the two largest.

Project (5) to \(R=\mathbb Z/n\) and remove repetitions. Each point and each line loses multiplicity at most \(N^{o(1)}\) since \(m/n=N^{o(1)}\) and direction lifts were bounded in §2. Retain only incidences inherited from (5) if desired. Write \({\cal P}_R,{\cal L}_R\) for the sets. All line and point degrees are \(\le N^{1+o(1)}\). For lines use the coset bound. For a point X, each retained line through it contains at least \(N^{1-o(1)}\) distinct other points before any further pruning. The number of joining lines through X and Y is at most \(c\tau(n)\), \(c=\gcd(X_1-Y_1,X_2-Y_2,n)\), by projection to \(n/c\). For each \(c\mid n\) there are at most \(1+m/c\) points in that residue of X modulo c by the original coset bound. Summing \(c\tau(n)(1+m/c)\) over divisors gives \(N^{2+o(1)}\), proving the point degree bound.

For each prime \(r\mid n\) the sum of squares of point multiplicities modulo r is at most \(m+(m/r)^2\le N^{2+o(1)}\). Discard points in fibres of size \(>N^{o(1)}\) with the positive exponent chosen sufficiently slowly decreasing so their incident edges are \(o(I)\), using the point degree bound. Prune low degrees to retain \(N^{3-o(1)}\) incidences with minimum point and line degrees \(N^{1-o(1)}\): iteratively discard a vertex of degree below the initial edge count divided by twice the initial total number of vertices. Call two points transverse if distinct modulo each prime dividing n. Each retained point has at most \(N^{o(1)}\) nontransverse partners, and transverse partners share at most one line.

Join two retained transverse points when they share a retained line. This graph has \(N^{4-o(1)}\) directed edges by counting pairs on lines. By Cauchy there are \(\ge N^{6-o(1)}\) ordered two-edge paths. Nontransverse pairs of endpoints account for only \(N^{4+o(1)}\), so some transverse endpoints \(P_1,P_2\) have \(N^{2-o(1)}\) common neighbours. Delete neighbours collinear with these two points modulo **any** prime \(r\mid n\). This loses at most \(N^{1+o(1)}\): for \(r=N^{1+o(1)}\) use the fibre bound over the r points of the line; for \(r=n=m^{1-o(1)}\) use the original coset bound.

Regard affine points as triples with last coordinate one. Extend the two endpoint columns to an invertible triple over R, choosing the third column independently modulo each prime then lifting by CRT. In the inverse coordinates \(P_1,P_2\) are the two coordinate points at infinity. Each remaining neighbour has unit last coordinate by the noncollinearity tests, so can be normalized to \((x,y,1)\). This operation is injective; original lines transform by the inverse operation on covectors. Each of x,y is among at most \(N^{1+o(1)}\) choices, since the neighbour is on a selected ray from each endpoint and the endpoint degrees are bounded. In particular the new points form a dense subset of a grid.

For either coordinate, the points at any fixed value **modulo r** number at most \(N^{1+o(1)}\). The inverse image is on a projective line over the field modulo r, hence its original affine points lie on a line (or none); use the same two bounds as for the discarded neighbours. Trim coordinate values with fewer than \(N^{1-o(1)}\) representatives, the exponent tending to zero slowly enough to retain \(N^{2-o(1)}\) points. Now there are only \(N^{o(1)}\) coordinate values in each residue modulo each r. Color the coordinate values in each axis with \(N^{o(1)}\) colors so that within each color all differences of distinct values are units of R: the graph of nonunit differences has degree \(N^{o(1)}\). Retain a pair of colors preserving \(N^{2-o(1)}\) points. Denote their coordinate sets by X and Y; both have size \(N^{1+o(1)}\).

Each retained point still carries \(N^{1-o(1)}\) original line incidences. Hence the grid \(X\times Y\) has \(N^{3-o(1)}\) incidences on \(N^{2+o(1)}\) distinct transformed lines. Discard lines with fewer than \(N^{1-o(1)}\) hits as before. A line vertical modulo any r has all its hits at the same x (since X has unit differences), so two distinct hits with unit y-difference force the line to be exactly vertical over R. Indeed subtract the two equations and use primitivity. Likewise for horizontal lines. A line at infinity modulo some r has no hits. Removing vertical and horizontal lines costs \(N^{2+o(1)}\) incidences. We have thus obtained \(N^{2-o(1)}\) distinct lines
\[
             x=a y+b,\qquad a\in R^\times,
\]
each with at least \(N^{1-o(1)}\) hits. The next step rules out this grid.

## 5. Many rich scalars force an impossible ratio set in a cyclic ring

Count ordered triples of distinct hits per rich line; there are \(N^{5-o(1)}\). Thus some two distinct \(y_0,y_1\in Y\) allow \(N^{3-o(1)}\) choices of the line and the third hit. Each \(y_2\ne y_0,y_1\) gives at most \(|X|^2\) choices since \(y_1-y_0\) is a unit. Hence for \(N^{1-o(1)}\) choices of \(y_2\) there are \(N^{2-o(1)}\) pairs \(x_0,x_1\in X\) with
\[
      (1-\lambda)x_0+\lambda x_1\in X,\qquad
       \lambda=(y_2-y_0)/(y_1-y_0).
\]
Both \(\lambda\) and \(1-\lambda\) are units. The resulting \(t=\lambda/(1-\lambda)\) are units, with pairwise unit differences. For each t there is a graph of \(N^{2-o(1)}\) pairs with \(x_0+t x_1\) in a set of size \(N^{1+o(1)}\).

Here are details of the graph step. It gives subsets \(B_t,C_t\subset X\) of size \(N^{1-o(1)}\) with \(|B_t+t C_t|\le N^{1+o(1)}\). Write \(M=|X|\), let \(\alpha=M^{-o(1)}\le 1\) be the edge density, and discard left vertices of degree \(<\alpha M/2\). In the resulting graph pick the left neighbourhood U of a uniformly random right vertex. Then \(\Pr(|U|\ge\alpha M/4)\ge\alpha/4\). Call a pair of left vertices bad if they have fewer than \(\alpha^{12}M/10^8\) common neighbours. The expected number of ordered bad pairs in U is at most \(\alpha^{12}M^2/10^8\); hence one such large U contains \(\le\alpha^8 M^2/10^5\) bad pairs. Remove from U vertices having more than \(\alpha^2 M/32\) bad partners in U to get \(B_t\), and take \(C_t\) to be the right vertices with at least \(\alpha^2 M/16\) neighbours in U. These sets have the required size since the total degrees from U were at least \(\alpha^2 M^2/8\). For every pair of the resulting sets there are \(\ge\alpha^{14}M^2/(32\cdot10^8)\) length-three walks. The three edge sums determine the two internal vertices at fixed endpoints since t is a unit, and their alternating sum is the desired \(x_0+t x_1\). Counting distinct triples of edge sums for one representative pair of each resulting sum proves the graph step.

By Cauchy on \(X^2\), there is \(t_0\) such that for \(N^{1-o(1)}\) values of t both \(B_t\cap B_{t_0}\) and \(C_t\cap C_{t_0}\) have size \(N^{1-o(1)}\). Indeed there are \(N^{3-o(1)}\) incidences with the product sets \(B_t\times C_t\), hence \(N^{4-o(1)}\) coincidences. Put \(Z=C_{t_0}\). Use the triangle inequality
\[
                 |A-C||B|\le |A-B||B-C|
\]
(valid by fixing one representative per difference). Each of the sets \(B_t,C_t\) has small self-difference, by using the opposite set with the appropriate sign in this inequality. The shared large intersections then imply \(|B_{t_0}+t Z|\le N^{1+o(1)}\), by passing through \(B_t\cap B_{t_0}\) and \(-t(C_t\cap Z)\). Hence
\[
            |Z-uZ|\le N^{1+o(1)}\qquad(u\in T),
        \qquad T=\{t/t_0\}
\]
for \(N^{1-o(1)}\) units u with all pairwise differences units.

Call a scalar rich when \(|Z-u Z|\le N^{1+o(1)}\), with uniform subpower losses throughout any fixed finite sequence of the operations below. Products and inverses of rich **units** are rich by the triangle inequality and scaling. Sums and differences of a bounded number of rich scalars are also rich even if the result is not a unit. To see this, for each summand \(u_i\) cover \(u_iZ\) by \(N^{o(1)}\) translates of \(Z-Z\) via a maximal disjoint collection of translates of \(-Z\) with origins in \(u_i Z\). Also \(|kZ-lZ|\le N^{1+o(1)}\) for fixed k,l. For a proof choose nonempty \(Z'\subset Z\) minimizing \(K=|Z'-Z|/|Z'|\le N^{o(1)}\). For finite C one has \(|C+Z'-Z|\le K|C+Z'|\): insert translates of \(Z'\) in order, observing that the already covered part of each translate contributes to its overlap after adding \(-Z\) by at least K times the size of that part. Iterate with \(C=-(k-1)Z\), then use the triangle inequality. This proves the asserted bounded-sum rule.

The number of rich scalars with any such uniform loss is at most \(N^{1+o(1)}\). Indeed Cauchy gives \(N^{3-o(1)}\) solutions of \(z_1-z_2=u(z_3-z_4)\) at each such scalar; apart from \(O(|Z|^2)\) diagonal solutions, every solution determines u uniquely by the unit differences in Z.

Now take \({\cal R}=(T-T)/(T-T)_{\ne0}\), with denominator restricted to nonzero differences. Its elements are either zero or rich units. If some \(v\in{\cal R}\) has \(v+1\notin{\cal R}\), then the map \(T^2\to R,\ (s,t)\mapsto s+(v+1)t\) is injective. But each image is a bounded sum of the rich scalars s,t,vt (zero allowed), contradicting the rich count. It follows that \({\cal R}+1\subseteq{\cal R}\). This entails no iteration of the richness losses: at **each** v use the original difference-ratio representation of bounded length. Since the additive group of R is cyclic generated by 1, \({\cal R}=R\), again impossible by \(|R|=N^{2-o(1)}\). This proves the proposition, and hence (1). ∎

## 6. What is and is not removed

In [the six-axis test](../sieve/six-axes.md) the normalized chirp value is \(p^{-1/2}S(2k,0;1)\); allowing an arbitrary linear modulation does not enlarge the bad set bound. The factor 2 in k has at most two lifts. In particular almost every **unit** k also passes since \(\varphi(m)=m^{1-o(1)}\). The induced \(p^{1/4-\delta/12}\) estimate in that test is for this dense family only. The estimate remains uniform over nonzero c for each good k, including either sign of the original shift. Neither the worst single k nor general superpositions or actual high–high prime rows are reduced by this implication on their own. The bound \(\liminf R_{f'}\le .71512\) is still open.
