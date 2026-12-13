# R31c · Linear interior stability for sharp factor boxes

**Conditional on the projection assumptions in [uniform cuts](../lead/uniform-cuts.md), §§1–2, or on the unproved fixed-residue estimate (D) there for the arithmetic application.** This is an interior estimate for a density with respect to the flat simplex, not a total variation estimate for a discrete distribution of primes. No lower bound on the twin scalar follows. Literature comparison is in [precedents](precedents.md).

## 1. Statement

Use the cut variables, \(g_i,R_i\) and order of limits in that note. Fix \(j\ge1,\ 0<a<1/(j+1)\). Denote by \(D_a\) the part of the simplex of \(j+1\) spacings where each is at least a. Then
\[
  \limsup_{\sigma\downarrow0}
    \|1_{D_a}(g_j-g_0)\|_{2}\ \ll_{a,j}\ \epsilon.                 \tag{1}
\]
Here the norm uses probability measure, density \(j!\) in the first j coordinates. The constant is not optimized and is not asserted uniform at the faces. No regularity of \(g_i\) is assumed.

On integers, with exactly the arithmetic hypotheses, normalization and regularity of [uniform cuts §5](../lead/uniform-cuts.md), let \(k=j+1\) and let \(\phi\) be a fixed bounded symmetric observable supported in \(D_a\), continuous except on a simplex-null set as a function in an ambient neighborhood. Then
\[
 \limsup_{X\to\infty}
 \left|J_h(\phi)-m_\phi\big(1+(-1)^j(p_X-1)\big)\right|
 \ll_{a,j} \epsilon\,
       \left\|\frac{\phi(x)}{j!\,k!\prod x_i}\right\|_2.            \tag{2}
\]
This includes the sharp two- and three-prime regions at .265 and the four-factor box of R30. Only **fixed** arithmetic tests are passed through weak limits. For these regions one takes a slightly smaller a. After the weak-limit extraction this is just (1) and Cauchy–Schwarz. We give the details of the probability argument below.

## 2. Conditional projection onto unordered spacings

For \(i\ge j\), write \(N=i+1\), let \(S=(S_1,\ldots,S_N)\) be the i-cut spacing vector, and \(Z=\sum_m S_m^2\). Let X denote the spacing vector of the first j labelled cuts, in spatial order (X here is a probability variable only). For every \(\psi\) supported in \(D_a\) we prove, with \(T_N\psi=\mathbb E(\psi(X)\mid\{S_m\}_{\rm unordered})\),
\[
 \big\|T_N\psi-\mathbb E\psi(X)-\beta(\psi)(Z-\mathbb EZ)\big\|_1
       \ll_{a,j}N^{-9/4}\|\psi\|_2,\qquad
 \beta(\psi)=-\frac{j(j+1)}2\mathbb E\psi(X).                      \tag{3}
\]
It suffices initially to take smooth compactly supported \(\psi\) of unit \(L^2\) norm on this interior. All constants below are independent of its derivatives. The extension to the indicated \(L^2\) space follows by density, shrinking a by a fixed factor if necessary. We write \(x=(x_1,\ldots,x_j)\), \(x_0=1-\sum_{r=1}^j x_r\), and use the zero extension to \(\mathbb R^j\). In particular \(\|\widehat\psi\|_\infty\ll_j1\).

Given the unordered spacings, the order is uniform and the ranks of the j old cuts are an independent uniform j-subset of the \(N-1\) cuts. Thus the group counts have the uniform law on **positive** compositions of N into \(j+1\) parts, with uniform allocation at fixed counts. Equivalently take \(p=(p_0,\dots,p_j)\) uniform on the simplex, assign each m independently to label \(A_m\) with probabilities p, and put
\(X_r=\sum_{m:A_m=r} S_m\).
Condition on all labels occurring. Indeed the multinomial probability integrated against \(j!\,dp\) is constant on all weak compositions. The probability of the conditioning event is
\[
 d_N=\binom{N-1}j/\binom{N+j}j=1+O_j(N^{-1}).
\]
So \(d_N T_N\psi\) is the unconditioned allocation average at fixed S; a missing label gives zero. In particular this representation does not condition the spacing sizes on the labels.

Insert in this average a fixed smooth cutoff \(0\le\chi(p)\le1\), equal to one when every \(p_r\ge a/2\) and supported on \(p_r\ge a/3\) for all r. The \(L^1(S)\) cost is \(O_{a,j}(e^{-cN})\). If \(p_r<a/2\), its count is below \(3aN/4\) except with exponentially small probability by the binomial tail. At each such count k between 1 and \(N-1\), the beta \((k,N-k)\) law of \(X_r\) gives
\(\Pr(X_r\ge a)=\Pr(\mathrm{Bin}(N-1,a)\le k-1)\ll e^{-c'N}\).
A zero count cannot occur on the support. Apply Cauchy–Schwarz; the second moment of the unconditioned test is \(d_N\) by the representation above. Constants c may decrease below.

## 3. Why there is no hidden smoothness loss at high frequencies

Take the Fourier convention \(e^{it\cdot x}\) in inversion, with factor \((2\pi)^{-j}\). Put \(K=\sqrt N\log N\). The cutoff allocation average of the part of \(\psi\) from \(|t|_\infty>K\) has \(L^2(S)\) norm \(O_{A,a,j}(N^{-A})\) for every fixed A. In proving this we may condition on the ordered S, since the allocation average itself is symmetric. Importantly, the conditional distribution for a single fixed S is atomic; no claim of uniform Fourier decay for that distribution is made.

Square the norm, using a second independent allocation given S, with probabilities \(p'\) also in the support of \(\chi\). Except with probability \(O(e^{-cN})\), every pair of labels \(r,s\in\{0,\dots,j\}\) occurs at least \(cN\) times. At fixed allocations, if a marginal has positive counts \(k_0,\ldots,k_j\), its density under averaging S is
\[
   \frac{(N-1)!}{\prod_r (k_r-1)!}\prod_r x_r^{k_r-1}\le N^j
\]
by the multinomial theorem. Otherwise the original test vanishes. The Fourier integral over the complementary cube \(|t|_\infty\le K\) is bounded everywhere by \(O_j(K^j)\). Thus on the exceptional allocations either high part has at most polynomial second moment in S. Cauchy–Schwarz makes their total contribution negligible, independently of the sizes of derivatives of \(\psi\).

For a good pair of allocations with counts \(n_{rs}\), set \(t_0=t'_0=0\). The joint characteristic function of the two group-sum vectors, using the complex conjugate on the second, has absolute value bounded by
\[
 C\sqrt N\int_{\mathbb R}
  \prod_{r,s}\left(1+\left|u+\frac{t_r-t'_s}{N}\right|^2\right)^{-n_{rs}/2}\,du .                               \tag{4}
\]
For verification, take N independent mean-one exponentials. Given their sum equals N their normalized values are S by change of variables. Invert the transform in the sum variable at N and divide by its gamma density \(e^{-N}N^{N-1}/(N-1)!\asymp N^{-1/2}\). The factors in (4) are the moduli of the individual transforms. This inversion at a positive point is legitimate by the continuous simplex integral and absolute integrability of the one-variable transform.

Retain only \((0,0),(r,0),(0,s)\), \(1\le r,s\le j\), replacing their counts by \(cN\). The change to the \(2j+1\) variables \(u,u+t_r/N,u-t'_s/N\) has inverse Jacobian \(N^{2j}\). When either frequency is outside the cube, at least one new variable has modulus \(>K/(2N)\). Its integrated factor is \(O_A(N^{-A})\) for all fixed A: reserve half the exponent for integrability and use \((1+K^2/(4N^2))^{-cN/4}\ll\exp(-c'\log^2 N)\). The other factors have bounded integral. By \(\|\widehat\psi\|_\infty\ll_j1\), integrating (4) therefore gives the claimed estimate. Fubini first uses the smooth test; the bounds are uniform in that preliminary choice.

## 4. Frequencies up to K and the single quadratic term

Let \(T=N^\lambda,\ \lambda=1/(4(j+5))\). With probability \(1-O_A(N^{-A})\) for every A, \(\max S_m\le (\log N)^2/N\) by the beta marginal and a union bound. In the band \(T<|t|_\infty\le K\) write the allocation characteristic function at fixed p as
\[
  e^{it\cdot p}\prod_{m=1}^N
  \left[e^{-i S_m t\cdot p}\sum_{r=0}^j p_r e^{i S_m t_r}\right].
\]
Each bracket has modulus at most one. Its first p-derivative is \(O_j(S_m^2|t|^2)\), since the constant and linear terms cancel. Each positive higher derivative of fixed order obeys the same bound, by differentiating the displayed formula and using \(S_m|t|\le1\). Derivatives of total order l of the product times \(\chi\) cost at most \(C_{a,j,l}(1+|t|^2 Z)^l\ll_{a,j,l}(1+\log^4 N)^l\) by Leibniz. Integrate by parts l times in a coordinate of maximal frequency. With l large enough, even after paying the cube volume the middle band has arbitrarily high power saving. On exceptional S use the cube volume and the trivial bound.

For \(|t|_\infty\le T\), let \(V_p,C_p,D_p\) be respectively the variance, third centered moment, and fourth cumulant (fourth centered moment minus three variance squares) of the real variable taking values \(t_r\) with probabilities \(p_r\). Put \(Z_l=\sum S_m^l\), so \(Z_2=Z\). Taylor expansion after removing \(e^{it\cdot p}\) gives
\[
  1-\tfrac12 V_p Z-\tfrac i6 C_p Z_3
         +\tfrac1{24}(D_p Z_4+3V_p^2 Z^2)+O_j(|t|^5 Z^{5/2}).
\]
Indeed the centered sum is a sum of independent centered variables bounded by \(O_j(S_m|t|)\); expanding its sixth moment, singleton indices vanish and each sum of powers of S of order \(r\ge2\) is at most \(Z^{r/2}\). Hölder bounds the fifth absolute moment as required. Jensen with weights \(S_m\) gives \(Z^3\le Z_4\), whose expectation is \(O(N^{-3})\). The integrated remainder in mean absolute value therefore costs
\(O_j(N^{-5/2}T^{j+5})=O_j(N^{-9/4})\).

Each polynomial coefficient, integrated in p with \(\chi(p)e^{it\cdot p}j!\), decays faster than any fixed inverse power of t by integration by parts. The t integral of each may be extended to the whole space, with arbitrary power saving under the supremum bound on \(\widehat\psi\). All resulting coefficients are bounded in terms of a,j. By simplex moments,
\[
 \mathbb E Z_l=\frac{N\,l!}{N^{\overline l}},\qquad
 \mathbb E Z_l^2=\frac{N(2l)!+N(N-1)(l!)^2}{N^{\overline{2l}}},
\]
where the bars denote rising powers. Hence \(\operatorname{Var} Z_l=O_l(N^{1-2l})\). The centered \(Z_3,Z_4,Z^2\) terms have \(L^1\) cost \(O_j(N^{-5/2})\); for \(Z^2\) apply Cauchy–Schwarz to \((Z-\mathbb EZ)(Z+\mathbb EZ)\) and center once more.

Only Z remains. Since \(V_p=\sum_{r,s=1}^j t_rt_s(\delta_{rs}p_r-p_rp_s)\), its full coefficient after inversion is
\[
 \frac{j!}{2}\int\psi(p)\sum_{r,s=1}^j
       \partial_r\partial_s\{\chi(p)(\delta_{rs}p_r-p_rp_s)\}\,dp
       =-\frac{j(j+1)}2\,\mathbb E\psi(X),
\]
using \(\chi=1\) on a neighborhood of the support. Division by \(d_N\) changes the **centered** Z term by only \(O_{a,j}(N^{-5/2})\). This proves (3).

## 5. Return to the approximate split equations

Here only the cancellation of the quadratic statistic is needed from the linear smooth argument. Write \(Z^{(i)}\) for Z at i cuts. Put \(C_i=\operatorname{Cov}(g_i,Z^{(i)})\). For \(0\le i\le n\) with \((n+2)\epsilon\le1/3\),
\[
                   |C_i|\le129\epsilon+o(1).                       \tag{5}
\]
Indeed multiply the **individual** spacing equation of [uniform cuts §2](../lead/uniform-cuts.md) for the m-th of N spacings by \(S_m-2/(N+1)\), then sum and integrate. In that equation \(S_mg_i\) differs by at most \(43\epsilon+o(1)\) from the integral of \(g_{i+1}\) over splits \(0<t<S_m\). The multipliers have absolute sum at most three. The first total is \(C_i\). The split integral averages to zero: in the new flat simplex the merged pair has expected sum \(2/(N+1)\) even conditional on the unordered spacings, and \(g_{i+1}\) is symmetric. This proves (5), including the zero extension below \(\sigma\).

Removing one labelled cut from \(i+1\) cuts merges a pair whose symmetric average is over all pairs. Thus for \(N=i+1\)
\[
 \operatorname{Cov}(R_i,Z^{(i)})
   =C_i-\left(1-\frac{2}{N(N+1)}\right)C_{i+1};
\]
indeed the change in the sum of squares is twice the product of the merged pair, of conditional mean \((1-Z^{(i+1)})/\binom{N+1}2\) for that change. The displayed covariances telescope to \(O(\epsilon)+o(1)\) in sum from j to \(n-1\), since the extra coefficients are summable. The errors here and below vanish as \(\sigma\downarrow0\) for fixed \(\epsilon,n\).

Now telescope \(\operatorname{Cov}(g_j,\psi(X))\) through the conditional expectations in uniform cuts: the terminal covariance is that of \(g_n\) with the test, and the other terms are those of \(R_i,\ j\le i<n\). Each multiplier is a function of the unordered spacings at its own level, so (3) applies. The single common coefficient \(\beta(\psi)\) times the preceding Z covariance sum (including the endpoint) costs \(O_j(\epsilon)+o(1)\). All other terms cost at most
\[
 O_{a,j}\left(n^{-9/4}+\epsilon\sum_{i=j}^{n-1}(i+1)^{-5/4}\right)+o(1)
\]
by (3)–(4) of uniform cuts. The mean drift through the first j levels is \(O_j(\epsilon)+o(1)\). Take \(n=\lfloor\epsilon^{-1/2}\rfloor\), then let \(\sigma\downarrow0\). The bounds for fixed \(\epsilon,n\) hold **uniformly** on the indicated unit ball of tests. Duality proves (1).
