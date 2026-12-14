# R92s · Maximal thick lines and short windows of chirp curvatures

**Paper theorem, not a statement of priority.** Let \(p\) be an odd prime, \(m=p-1\), \(\Gamma=\mathbb Z/m\), \(\xi\) any primitive root, and use
\[
 S(k,l;c)=\sum_{u\in\Gamma}e_m(ku^2+lu)e_p(c\xi^u),\qquad
                       e_d(z)=\exp(2\pi i z/d)
\]
as in [R91, sidon.md](../../round91/lead/sidon.md). For each \(0<\epsilon<1/2\) there is \(\kappa>0\) such that, for **every** \(k_0\), step \(a\) with \((a,m)\le m^\kappa\), and integer \(m^{1/2+\epsilon}\le L\le m\),
\[
       \boxed{\quad \frac1L\sum_{t=0}^{L-1}\sum_{l\in\Gamma}
          |S(k_0+at,l;c)|^6\ll_\epsilon p^{9/2-\kappa}\quad(c\ne0).\quad}       \tag{1}
\]
Consequently at most \(O_\epsilon(Lp^{-\kappa/2})\) indices t in each such window have a modulation l and nonzero c giving a value larger than \(p^{3/4-\kappa/12}\). The possible overlap of the progressions and any repetitions are immaterial: the count is by t. One may impose the unit condition on k, for instance within **any interval** this contains a proportion \(m^{-o(1)}\) of the indices by ordinary inclusion-exclusion. No exception is eliminated pointwise. We do not prove the full square, a bound for the actual dense complement, or any lower bound on prime pairs.

The new issue here compared with the full-period moment is that the line condition becomes a **strip** of width \(m/L\), with a centre depending on the normal. Counting its parallel translates separately can lose more than the available power. We anchor *inside the same strip* and count a two-dimensional coefficient lattice; the short-vector error asks only for a second, smaller frequency box. No estimate on slowly growing monomial exponents in Gauss sums is used.

## 1. A uniform input for exact collinearity over the cyclic ring

For the next two sections m need not be one less than a prime. Let \(\mathcal P\subset\Gamma^2\) have \(m-1\) points and all ordered nonzero differences distinct. Use the unnormalized transform \(\widehat P(v)=\sum_{x\in\mathcal P}e_m(v\cdot x)\); thus \(|\widehat P(v)|\ll\sqrt m\) when \(v\ne0\), by taking its absolute square (only \(O(m)\) elements are missing from the difference list). For some absolute \(\eta>0\), uniformly for all divisors \(e\mid m,\ e\le m^\eta\),
\[
 C_e:=\#\{P,Q,R\in\mathcal P:P\ne R,\ e\det(P-R,Q-R)=0\bmod m\}
                    \ll m^{5/2-\eta}.                                \tag{2}
\]
Here is the precise use of the combinatorial result of [sidon.md §§2–5](../../round91/lead/sidon.md). If (2) fails for all positive \(\eta\), take a sequence with \(e=m^{o(1)}, C_e\ge m^{5/2-o(1)}\). For each nonzero \(U=P-R\) put \(g=\gcd(eU_1,eU_2,m)\). At most \(e^2(m/g)^2\) possible differences have this content, each unique. For each difference the allowed Q's lie on the lift of a primitive line mod \(d=m/g\); the lift is a coset of size \(mg\), so contains at most \(1+\sqrt{mg}\) points by distinct differences. The bound per g is \(O(e^2m^{5/2}g^{-3/2})\). Thus one g supplying \(m^{5/2-o(1)}\) triples must be \(m^{o(1)}\). For that g, each such line contains all three points. Per direction, \(\sum r_\lambda(r_\lambda-1)\le mg\) in the notation of sidon.md §2. This gives exactly (5) there by the same dyadic selection, with \(d=m^{1-o(1)}\). The contradiction in its §§3–5 uses only the rich lines, distinct differences and the size of d, not the original multiplier 2. This proves (2) with an unspecified absolute exponent. We may take \(\eta<1/10\).

Fix \(0<\kappa<\min(\epsilon,\eta)/200\). Throughout, divisor factors \(m^{o(1)}\) refer to \(m\to\infty\). Write
\[
  N(r,s)=\#\{P,Q,R\in\mathcal P:r(P-R)+s(Q-R)=0\bmod m\}.
\]
For integers \(1\le D\le m\), Fourier orthogonality gives
\[
 \begin{split}
   N(r,s)&=m^{-2}\sum_{v\in\Gamma^2}\widehat P(rv)\widehat P(sv)
                         \overline{\widehat P((r+s)v)},\\
   N(r,s)&\ll m^{3/2}+(r,m)^2+(s,m)^2+(r+s,m)^2+m(r,s,m)^2.            \tag{3}
 \end{split}
\]
The three single exceptional frequencies cost the displayed square counts since the other two transforms are \(O(\sqrt m)\); if two vanish all three do. Here and below 'vanish' for frequencies means the **argument** is zero.

Summing (3) over \(0<\max(|r|,|s|)\le D\) yields
\[
        \sum N(r,s)\ll m^{o(1)}(m^{3/2}D^2+m^2D).                    \tag{4}
\]
Indeed the three axes \(rs(r+s)=0\) pass directly by (3), since \(\sum_{1\le r\le D}(r,m)^2\le D^2\tau(m)\). Away from these axes the three squared gcd terms together cost \(O(D^3\tau(m))\) (for \(r+s\) sum up to \(2D\)), and \(\sum(r,s,m)^2\ll D^2\tau(m)\) by summing common divisors. Also, on taking \(D=L\) and retaining only \((s,m)>m^{10\kappa}\), the \(m^{3/2}L^2\) term of (4) gains a factor \(m^{-10\kappa}\) up to divisor factors, by counting the s first.

## 2. The long box and the short-vector error

We prove the stronger long-box estimate
\[
 \sum_{0<|r|,|s|<L} N(r,s)
                  \ll_\epsilon L^2m^{3/2-9\kappa}.                   \tag{5}
\]
The sum notation requires both coordinates nonzero. Discard \((s,m)>m^{10\kappa}\) by the restricted (4). If \(P=R\) then \(s(Q-R)=0\), so at most \(m+(s,m)^2\) triples arise per coefficient pair by uniqueness of nonzero differences; they satisfy the bound. For the rest put \(U=P-R,\ V=Q-R,\ G=\gcd(U_1,U_2,m)\), and consider the full-rank lattice
\[
            \mathcal L=\{(r,s)\in\mathbb Z^2:rU+sV=0\bmod m\}.
\]
It has index \(J\ge m/G\) by the order of U. Write D for the shortest nonzero sup norm in it. If the box has any nonzero lattice point, its nonzero point count is
\[
                       O(L^2/J+L/D).                                 \tag{6}
\]
Indeed take a shortest vector w. All determinants with w are multiples of J of absolute value at most \(2DL\); at each determinant a single affine line has spacing \(\ge D\) in sup norm, and \(D\le L\).

Only consider triples admitting at least one coefficient pair with \(e=(s,m)\le m^{10\kappa}\). Then \(e\det(U,V)=0\), so (2) bounds their total by \(m^{5/2-\eta+o(1)}\). In the first term of (6), \(G\le m^{20\kappa}\) is thus affordable. For larger G fix G and e. There are at most \((m/G)^2\) choices for U. Modulo the subgroup \(\langle U\rangle\), V is killed by s and hence by e (Bézout with m). Consequently V lies in a subgroup of size \(\le e^2m/G\), namely the inverse image of \(\langle U\rangle\) under multiplication by e in \(\Gamma^2\). For each U, R is fixed, so at most \(1+e\sqrt{m/G}\) choices of Q occur. Thus this part of the principal charge is at most
\[
 \ll \sum_{G,e}\frac{L^2G}m\, (m/G)^2(1+e\sqrt{m/G})
        \ll L^2m^{3/2-20\kappa+o(1)} .
\]

For \(D>\sqrt m\) the second charge of (6) is at most \(L m^{2-\eta+o(1)}\) after summation. For \(D\le\sqrt m\), each dyadic class \(D_0/2<D\le D_0\) has at most \(m^{o(1)}(m^{3/2} D_0^2+m^2 D_0)\) triples by (4) since a shortest vector is in that box. The shortest vector itself may have a zero coordinate or a large common divisor; (4) explicitly includes these. The total cost over these classes is \(O(Lm^{2+o(1)})\), sufficient since \(L\ge m^{1/2+\epsilon}\). This proves (5).

## 3. Anchoring inside the peak

Define the positive kernel on \(\Gamma\)
\[
 F_L(x)=L^{-2}\left|\sum_{j=0}^{L-1} e_m(jx)\right|^2
       =L^{-1}\sum_{|r|<L}(1-|r|/L)e_m(rx).
\]
For \(v\in\Gamma^2\) let \(B_v(y)=\sum_{P\in\mathcal P} F_L(v\cdot P-y)\). Then
\[
     \boxed{\quad \sum_{v\in\Gamma^2}\max_{y\in\Gamma}B_v(y)
                          \ll_\epsilon m^{5/2-3\kappa}.\quad}          \tag{7}
\]
Indeed let \(H_v\) be the maximum number of points whose projections are in one closed circular interval of length \(m/(4L)\). The bound \(F_L(x)\ll(1+L\|x/m\|)^{-2}\) gives \(\max_y B_v(y)\ll H_v\) by partition into such intervals and summing the tails. At all \(H_v\) points R inside a maximizing interval, \(B_v(v\cdot R)\ge (4/\pi^2) H_v\) by the geometric series formula. Hence
\[
 H_v\ll m/L+
    \left(\sum_{R\in\mathcal P}|B_v(v\cdot R)-|\mathcal P|/L|^2\right)^{1/3}.
\]
In the sum of squares over \(v,R\) the r=0 term was removed **before** expanding. Orthogonality gives a nonnegative weighted sum bounded by \(m^2L^{-2}\) times the left side of (5), using also \(s\mapsto-s\). This is \(O(m^{7/2-9\kappa})\). Hölder in the \(m^2\) normals proves (7).

## 4. The chirp window

For the log curve in [sidon.md §1](../../round91/lead/sidon.md), at fixed k put \(M(k)=\sum_l|S(k,l;c)|^6\). The same expansion, summing in l but not k, gives the exact Hermitian cubic
\[
 \begin{split}
 M(k)&=m\left[p\left(m^2+3m(m-1)+
   \sum_{P_0\ne P_1,\ P\in\mathcal P}e_m(2k\det(P_0-P_1,P-P_0))\right)
                              -m^2(2k,m)^2\right],                   \tag{8}\\
 \sum_{P_0\ne P_1,\ P\in\mathcal P}e_m(2k\det(P_0-P_1,P-P_0))
    &=\operatorname{tr}(J_k^3)-|\mathcal P|^2,\qquad
        J_k(P,Q)=e_m(-2k\det(P,Q)).
 \end{split}
\]
For the negative term the x,y sums give \(m^2\) exactly when \(2kh_1=2kh_2=0\); then the remaining phase is 1. The determinant sign follows by expanding \(\det(P_0-P_1,P-P_0)\). In (8) the symbol \((2k,m)\) is the gcd. The Hermitian description is exact, not a bound from positivity of the matrix.

Majorize the prescribed average of the nonnegative \(M(k_0+at)\) by four times its centred Fejér average with weights \(L^{-1}(1-|t|/L)_+\) about the integer location \(\lfloor L/2\rfloor\) on the t-axis. This covers all \(0\le t<L\), even for odd L. Drop the full negative term after averaging. The absolute contribution inside the large parentheses in (8), apart from \(O(m^2)\), is at most
\[
      \sum_{P_0\ne P_1}B_{2a(P_0-P_1)^\perp}
                \big(2a(P_0-P_1)^\perp\cdot P_0\big),
 \qquad (x,y)^\perp=(-y,x).
\]
All ordered differences are distinct. Scaling by \(2a\) costs at most \(4m^{2\kappa}\) in multiplicity on the plane. Thus (7) gives \(O(m^{5/2-\kappa})\), proving (1). Translating u in S absorbs c into the linear modulation, as in sidon.md. Markov gives the stated simultaneous exceptional count.

The threshold \(L\gtrsim\sqrt m\) here is specific to the maximal **positive** strip argument: the strip has mean size \((m-1)/L\), so (7) cannot hold with a fixed power saving at or below that scale. This is not a counterexample to a shorter signed window, nor a deduction of a pointwise sub-Weyl bound.
