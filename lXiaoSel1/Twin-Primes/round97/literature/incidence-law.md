# R97-L26 · An actual centre law: both Möbius signs, the depth, and the near-half gap

**Paper transfer, with [Hughes, v1 Theorem 12](https://arxiv.org/html/2612.15815v1#S1) taken as stated.** No formal check or priority claim. The sample and the range differ from the fixed-order estimates. We count **oriented witnesses**, not rows weighted at most once. The estimate has an error small compared with the total witness mass, not with H alone.

## 1. Joint statement

Take [L25](true-centre.md) notation \(h=\pm2\) fixed, \(L=\log X,\ \ell=\log L,\ H=\mathfrak S_2 X/L^2,\ \mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2)\), \([F]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)F(n)\), \(I_j=1_{\mu^2(n)=1,\Omega(n)=j}\). For \(p=P^-(n)\) and every
\[
 d\mid n/p,\qquad \sqrt n/p<d<\sqrt n
\]
write
\[
 t=\log_X p,\quad v=\log(1/t),\quad m=\Omega(d)-1,\quad
 w=(\tfrac12\log n-\log d)/\log p.
\]
Thus \(0<w<1\), and for large j, \(0\le m\le k=j-3\). Write \(A^\#\) for the number of such d and \(A=\sum\mu(d)\) over them; the latter equals the sharp sum over *all* divisors of n below the square root by pairing at p.

Fix \(1/2<\alpha<\beta<1\). Uniformly for every integer \(\alpha\ell\le j\le\beta\ell\), put
\[
 \mathcal N_m(V,u)=2^{-j}
 \left[I_j\sum_{d\ {\rm above}}1_{\Omega(d)=m+1,\ v\le V,\ w\le u}\right],
 \quad b_{k,m}=2^{-k}\binom{k}{m},\quad
 G_k(V)=\frac1{k!}\int_0^{\max(V,0)}e^{-v}v^k\,dv .
\]
Then
\[
 \boxed{\quad
 \sum_{m=0}^k\ \sup_{V\in\mathbb R,\ 0\le u\le1}
 \left|\mathcal N_m(V,u)-\frac{e^{-\gamma_E}}{\pi}\,b_{k,m}G_k(V)u\right|=o(1).
 \quad}                                                             \tag{1}
\]
The discrete marginal is controlled in total variation; on the two continuous coordinates (1) controls lower rectangles, **not** variation of an atomic measure versus a continuous one. In particular
\[
 2^{-j}[I_j A^\#]\longrightarrow e^{-\gamma_E}/\pi,\qquad
 2^{-j}[I_j A]\longrightarrow 0.                                    \tag{2}
\]
Both signs have oriented mass \((e^{-\gamma_E}/(2\pi)+o(1))2^j\). Unlike the elementary complementary cancellation on even j, the signed assertion applies also to every **odd** j in the range. It does not imply an asymptotic for rows with one unordered split, or for \([I_j A^2]\). L25 gives a lower bound for those rows separately.

It suffices to test arbitrary choices \(0\le B_m\le1\), \(V_m\in\mathbb R,\ u_m\in[0,1]\) and sum \(B_m\mathcal N_m(V_m,u_m)\). Indeed choose near maximizers and split the indices by the sign of their error. All estimates below are uniform in these choices.

## 2. Reducing to two marked pivots and K high bands

Put \(\mathcal C=\{|v-j|\le\ell^{2/3}\}\). The Gamma mass outside \(\mathcal C\) is \(o(1)\). The true incidence there is \(o(2^j)\) inside brackets. To see this, use the last estimate in [L25 §6](true-centre.md), restricted in p. Per unit interval \([a,a+1)\) of v its normalized charge, after the convergent dyadic sum, is
\[
 \ll e^{-a}(a+C)^k/k!
\]
by Mertens, with an absolute \(C\ge1\). Each such bound is at most \(e^{1+C}\) times the integral of the Gamma density over \([a+C,a+1+C]\), giving the assertion. In \(\mathcal C\), \(t=o(1)\) and \(\log p\ge L^{1-\beta-o(1)}\).

In each oriented split write \(d=qA_0,\ n/(pd)=rB_0\), distinguishing **any** one prime q and r on their respective sides, not necessarily the largest. Give each choice weight \(4(\log_X q)(\log_X r)\). Summing these weights gives \(1+O(t+1/L)\) uniformly. We may restrict q and r to \(>X^\delta\), for a small fixed \(\delta>0\), at cost \(o_{\delta\to0}(1)+o_{X;\delta}(1)\) after normalization by \(2^j\). In detail, use the original largest pivots of L25 §6 only for this error estimate. If either maximum is at most \(X^\delta\) the convergent dyadic tail tends to zero. Otherwise the missing fraction is at most a constant times the sum of \(\log_X l\) over non-pivot primes \(l\le X^\delta\). In the \(k\)-label majorant of that proof this insertion costs at most
\[
    C k\,(\delta+1/L)\,(v+C)^{k-1}
\]
in place of \((v+C)^k\), by designating one label and using Mertens with the bounded individual tilt. This is \(O(\delta+1/L)\) of that majorant on \(\mathcal C\).

Choose \(1-\alpha<\theta_0<\theta<1/2\) and \(\kappa\) as in L25 with \(\vartheta=\theta\). In the standard Hughes bands \((w_i,2w_i]\) in **logarithms**, \(w_i=16^{i-1}L^\kappa\), retain the segment \(w_i\ge L^{\theta_0},\ 2w_i\le L^\theta\). Use the fixed K and B of L25 (saving exponent 10). Discard n with fewer than K occupied bands in this segment. Its normalized true cost is \(o(1)\): both original largest primes have log \(\gg L/j\), and the minimum lies below all these bands. Given the at most \(K-1\) occupied bands, in the L25 upper bound the remaining harmonic mass per non-pivot label is at most \(v+C-c_0\ell\) for a fixed \(c_0>0\), by Mertens on the forbidden bands. The tilt and singular factors are at least one there. Thus the loss over the central region is exponentially small in \(\ell\), absorbing \(O(\ell^K)\) choices. The same saving applies in the unrestricted reciprocal sums later, without a tilt.

## 3. A Fourier transfer before evaluating the model

Use the first K occupied bands **of the retained segment**, say T. For \(a\in\mathcal A_T\) consisting of one prime per band, put \(n=ag\). As in [Hughes, first-mark identity (Lemma 14)](https://arxiv.org/html/2612.15815v1), weight g by
\[
 \rho_T(g)=\prod_{i\in T}(1+\omega_i(g))^{-1}
           \prod_{i<\max T,\ i\notin T\ {\rm in\ segment}}1_{\omega_i(g)=0},
\]
where \(\omega_i\) counts distinct primes in the band. On squarefree n the weights of all choices sum to one by direct multiplication. Require g squarefree with \(j-K\) primes and its minimum p central. Then p is automatically the actual minimum, and both selected pivots are in g. The extra condition \((a,g)=1\) can be dropped and reinstated: every failure has some prime \(l>\exp(L^{\theta_0})\) with \(l^2\mid n\). There are \(O(X\exp(-L^{\theta_0}))\) such n in the interval by summing multiples of squares, and representations/weights, including both output weights below, cost at most a fixed power of L since \(\Omega(ag)=j\). This reasoning applies equally to the model.

For each of the \(2^K\) assignments of the chosen band primes to sides, the choices of the two pivots, the remaining partition of g/p, m, and all cutoffs except the gap window and the product interval are functions of g and this assignment alone. Write \(d=d_g a_S\) for the corresponding factor. The gap test is
\[
       0<\tfrac12\log g-\log d_g+
                \sum_{i\in T}(\tfrac12-1_{i\in S})\log l_i
                      \le u_m\log p .                                \tag{3}
\]
At \(u_m=1\) equality at the right endpoint is impossible on squarefree n. Use upper and lower continuous traps: enlarge or shrink the interval by 1 at both ends and convolve with the probability tent supported on \([-1,1]\), taking an empty shrink as zero. Both Fourier transforms are bounded by
\[
           C\min(L,1/|\xi|)(1+|\xi|)^{-2}.
\]
One can require \(g\le3X\), since the product interval implies it. The bound has integral \(O(\log L)\). Per frequency the band weight is the product of \(l_i^{i_{\rm imag}\xi(1/2-1_{i\in S})}\), with \(i_{\rm imag}=\sqrt{-1}\); disjoint bands make this a single permitted function of primes. Every other multiplier, including the transforms of intervals with **g-dependent endpoints**, is on g. After factoring out the envelope, its absolute value summed over all remaining choices for a given g is \(\ll j^2 2^j\).

Now apply the **second display** of Hughes Theorem 12 with shift \(-h\) and \(z=L^{\max(B,2)}\). The total error in replacing \(\Lambda(ag+h)\) by \(\Lambda_z(ag+h)\) for either trap is
\[
        \ll X L^{-10}\ell^{K+1}j^2 2^{j+K}=o(HL\,2^j).
\]
Here \(\Lambda_z(m)=\prod_{l\le z,\ l\ {\rm prime}} (1-1/l)^{-1}1_{l\nmid m}\). The theorem uses \(X<ag+h\le2X\); changing at either end to \(X<ag\le2X\) costs only polylogarithms. On the true side prime powers contribute \(O(X^{1/2}L^{O(1)})\); division by L changes the desired prime statistic by a multiplicative \(1+O(1/L)\), harmless for a positive sandwich. No estimate for an individually specified a is used.

## 4. Model computation and passage to (1)

Reassemble the marked identity with \((a,g)=1\). Both traps lie between the same gap test shortened and lengthened by a bounded amount in logarithms. We can replace \(\tfrac12\log n\) by \(\tfrac12 L\) with another bounded displacement. Write
\[
 U=\tfrac12-\log_X A_0,\quad V'=\tfrac12-\log_X B_0,\qquad
 Y=X/(pA_0B_0q),\quad m=\Omega(A_0).
\]
The q reciprocal interval in \(\log_X q\) is \([U-u_m t,U]\) up to endpoints \(O(1/L)\). On this interval \(\log_X Y=V'+O(t+1/L)\). For each \(p,A_0,B_0,q\), we can bound the r sum by including or excluding all \(Y<r\le2Y\) according as \(V'\) exceeds \(\delta\) up to \(O(t+1/L)\). Likewise for U and q. When included, \(Y\ge X^{\delta/2}\); every input prime is \(>z\). Thus [L25 (5)](true-centre.md), by the very same Bonferroni and maximal-residue BV computation with this fixed exponent margin, gives
\[
    \sum_{Y<r\le2Y}(\log_X r)\Lambda_z(pA_0B_0qr+h)
            =(\mathfrak S_2+o_\delta(1))\,Y/L .
\]
Forbidding the at most j repetitions at r costs \(O(j\log z)\), negligible uniformly. At q, excluding repetitions likewise costs \(O(jX^{-\delta/2})\); Mertens gives
\[
            \sum_q\frac{\log_X q}{q}=u_m t+O(1/L).
\]
This last formula holds for the full interval on the included side of the sandwich, with an empty shortened interval charged using the same absolute error. Since \(1/L=o(t)\) uniformly on \(\mathcal C\), all these errors are harmless in absolute mass, even when \(u_m\to0\).

After the normalization of §1 and the factor \(1/L\) for the output, the resulting upper and lower sums are
\[
 \frac4{2^j}\sum_{p:\mathcal C}\frac t p
 \sum_{\substack{A_0,B_0\ {\rm disjoint\ squarefree}\\
                   \Omega(A_0B_0)=k,\ p<l\le X\ (l\mid A_0B_0)}}
 \frac{B_m u_m\,1_{v\le V_m}}{A_0B_0}
      1_{U,V'>\delta\ \pm O(t+1/L)}+o_\delta(1).                         \tag{4}
\]
Here l ranges over primes. The occupancy restriction was removed by the final estimate of §2 since q and r are outside the bands. The same formula without cutoffs, with the numerator bounded by one, has bounded mass by L25 §6, justifying all uniform absolute errors.

Replace the ordered labels by k independent reciprocal draws in \((p,X]\) split into the two sides, dividing by \(k!\) before summing all assignments. Total reciprocal mass per draw is \(v+O(1/\log p)\), and the relative collision cost is \(O(k^2/p)=o(1)\). Thus for each m the factor in the inner sum before the U and \(V'\) cutoff is \(2^k b_{k,m}v^k/k!\) up to a uniform relative \(o(1)\), excluding the test itself. The first m and last \(k-m\) draws are independent. A logarithmic coordinate \(x=\log_X l\) of a draw can be coupled to density \(dx/(v x)\) on \((t,1)\) with log-coordinate discrepancy \(O(1/\log p)\): in \(\log(x/t)\) the cdf differs from uniform by \(O(1/(v\log p))\) by Mertens; use a common quantile. Hence the sum discrepancy is \(O(k/\log p)=o(1)\).

Except for \(o(1)\) binomial mass one has \(|m-k/2|\le k^{2/3}\). Uniformly on these choices and central p, \(m/v,(k-m)/v\to1/2\). The two independent sum probabilities for the cuts in (4) therefore tend to the same constant \(C_{1/2}\sqrt{1/2-\delta}\), by [L21 §2](incidence.md) (Laplace transform and continuity argument), where \(C_{1/2}=e^{-\gamma_E/2}/\Gamma(3/2)\). Uniformity follows by considering arbitrary sequences of the allowed parameters.

Lastly
\[
 \sum_{p:\mathcal C,\ v\le V}\frac{t}{p}\frac{v^k}{k!}
                         =G_k(V)+o(1)
\]
uniformly in V. Indeed \(\sum_{p\le X^t}(\log p)/(pL)=t+O(1/L)\); the monotone weight on the central interval is bounded by \(e^{j+\ell^{2/3}}=o(L)\) after division by \(k!\). Integrate, change variable \(t=e^{-v}\), then discard the two Gamma tails. The resulting coefficient of \(\sum_m B_m u_m b_{k,m}G_k(V_m)\) is \(4\cdot2^{-3} C_{1/2}^2(1/2-\delta)\). Letting \(\delta\downarrow0\) and using §2 yields \(e^{-\gamma_E}/\pi\), as claimed.

**Reproduction and boundary.** Run `py -3 -B incidence-law97.py` for exact finite checks of the pivot and marked decompositions, moving-window signs and the normalization constants. The two orientations of h give 1178/1194 rows with incidences in this diagnostic; 8476 marked pivot recoveries pass. The toy bands verify the combinatorial identity only; the asymptotic replacement uses the preprint, not that test. The prime sample in (1) is genuine and fixed-shift, but its central witness order is constrained to grow. In particular (2) does not prove cancellation at any prescribed small order or settle the twin-prime problem.
