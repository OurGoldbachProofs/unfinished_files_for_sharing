# Selberg weights on two affine graphs with the same label

12 December 2026. Batch 11. The four fixed inputs match the listed hashes. This paper argument uses the arithmetic inputs of [joint §§1–4](../slopes/joint.md), the [affine graphs](affine-graphs.md) and [their review](audit-affine-graphs.md). No Lean execution. The only external notation taken from Matomäki, Radziwiłł, Shao, Tao and Teräväinen is [the model in (1.1), page 2 of arXiv:2411.05770v2](https://arxiv.org/pdf/2411.05770v2#page=2). The results below use no hypothesis of uniform polynomial-phase estimates after multiplication by an arithmetic mask.

## 1. Results and the extension off the primes

Work at a fixed sufficiently large even \(N\), with \(L=\log N,\ H=N/2,\ T=H/L,\ I=[N/4,3N/4]\), small fixed \(a>0\), \(\rho=1/4-a,\ R=N^\rho/L^{B_0}\). Use \(S,D(k),U,\beta_e\) of joint, \(Q_U=\sum_e\beta_e/\varphi(e)=1/H_N(R)\) and \(C_N=LQ_U/S=4+o_*(1)\). All little-oh terms with subscript \(a\) are at fixed \(a\), and \(*\) takes the absolute limsup in \(N\) before sending \(a\downarrow0\). Write
\[
 D_L(x)=LU(x)/S,\quad D_0(x)=U(x)\log x/S=X(x)+Y(x)
\]
where \(X,Y\) are the prime and composite parts respectively. In particular \(Y\) contains a composite indicator in addition to the full Selberg square.

In each dyadic block \(Q\le q<2Q\) intersected with \(N^a<q\le N^{1/2-a}\), let
\[
 z_Q=\exp((\log Q)^{1/10}),\qquad P(z)=\prod_{\ell<z}\ell .
\]
Use integer labels \(q\) squarefree and coprime to \(NP(z_Q)\). This set \(\mathcal R\) over all blocks includes every original prime label. On it put
\[
 \pi_q=\frac{\Lambda(q)}{\log q}=1_{\mathbb P}(q),\qquad
 \xi_q=\frac{P(z_Q)}{\varphi(P(z_Q))\log q},\qquad
 \Gamma_q=\pi_q-\xi_q .
\]
Thus \(\xi_q=\Lambda^\sharp(q)/\log q\) on the declared support. The squarefree condition removes prime powers. The model uses all the admissible rough composite labels too.

Write \(x_k=N-qk,\ K_q=H/q\). Valid slopes satisfy \(x_k\in I,\ (k,N)=1\). Both extensions of \(w\) are zero unless the valid \(k\) is squarefree with \(P^-(k)>q\). Let \(\psi(d)=(1-\log d/(\rho L))_+\) and use one of the following choices throughout a calculation.
\[
 w^{\rm label}_{qk}
 =\left(\sum_{d\mid k}\mu(d)(\psi(d)-\psi(qd))\right)^2,\qquad
 w^{\rm fact}_{qk}
 =\left(\sum_{d\mid qk}\mu(d)\psi(d)\right)^2.                      \tag{1}
\]
The first treats \(q\) as one label, the second uses every prime factor of \(qk\). Both equal the original \(w_{qk}\) entry by entry at prime \(q\). This distinction matters even for a purely positive test.

For each choice put
\[
 A_q=\sum_k w_{qk}D(k),\quad V_q=\sum_k D(k),\quad
 B_q=A_q+K_q/L^2,\quad c_{qk}=w_{qk}-A_q/V_q,\quad h_q=A_q/B_q .
\]
Keep **the same global** \(B=\sum_q\pi_q B_q=(3+o_*(1))T\) in every expression. In particular no model renormalization is made. For arrays supported on valid slopes write
\[
 {\cal T}_\gamma(F,G)=\frac1B\sum_{q\in\mathcal R}\frac{\gamma_q}{B_q}
       \sum_{k\ne j}F_{qk}G_{qj},\qquad (cZ)_{qk}=c_{qk}Z_{qk},
 \qquad (wZ)_{qk}=w_{qk}Z_{qk}.
\]
For a function of \(x\), use \(Z_{qk}=Z(x_k)\). In particular \({\cal T}_\pi(cY,cY)=J(Y)\) exactly.

**Cancellation for the complete square.** For both extensions, every \(|\gamma|\le\pi+\xi\) and every fixed array \(|Z_{qk}|\le D_0(x_k)\) satisfy
\[
 \begin{split}
 |{\cal T}_\gamma(cD_0,cZ)|&\ll_a L^{-1},\\
 |{\cal T}_\gamma(cD_0,cD_0)|&\ll_a L^{-2},\\
 {\cal T}_\gamma(cY,cY)&={\cal T}_\gamma(cX,cX)+O_a(L^{-1}).       \tag{2}
 \end{split}
\]
The first two estimates sum the full divisor weights before taking any norm of a graph contribution. In the third, the two-prime term is the residual. The last equation holds for a prime weight, a model weight or their difference.

**Dependence of the positive test on the extension.** For every \(A>0\),
\[
 \begin{split}
 {\cal T}^{\rm label}_\Gamma(wD_L,wD_L)&\ll_{a,A}L^{-A},\\
 {\cal T}^{\rm fact}_\Gamma(wD_L,wD_L)&=C_N^2+O_a(L^{-9/10}).
                                                                    \tag{3}
 \end{split}
\]
With \(D_0\) the first bound becomes \(O_a(L^{-1})\) and the second is unchanged. For the all-factor extension,
\[
 {\cal T}^{\rm fact}_\Gamma(wY,wY)\ge64/9-o_*(1),\qquad
 {\cal T}^{\rm fact}_\Gamma(cY,cY)=J(Y)+O_a(L^{-9/10}).              \tag{4}
\]
The first inequality holds without a miss assumption. On a central miss the second quantity is at least \(1/9-o_*(1)\). For the label extension the exact remaining issue is the prime row second moment about its comparator in §6 below. The two extensions have identical prime data. Equation (3) rules out a general small-error transfer that uses only those data and the degree of the reflected polynomial.

## 2. Average the paired graph first

In each block use precisely the two random affine evaluations \(k(q),j(q)\) and auxiliary prime \(p_Q\) of [the affine construction](affine-graphs.md). Define \(\widehat{\cal T}_\gamma\) by replacing the inner slope sum in \({\cal T}_\gamma\) with
\[
 p_Q^2 1_{k(q)\ne j(q)} F_{q,k(q)}G_{q,j(q)} .
\]
Keep the same conditional law on both affine slopes, \(0\le A,C<\lfloor p_Q Q^{-1/2+\sigma}\rfloor\) for fixed \(0<\sigma<1/2\), with unrestricted uniform independent intercepts. The maps are shared by all labels of the block. Since \(p_Q>2Q\) eventually, even the integer labels are distinct in the field. The two evaluations at one label are independent and uniform under this conditional law. For distinct labels pairwise independence holds **before** conditioning.

Every weight in (1) is \(O_a(\tau(q)^2)\), since the number of prime factors of \(k\) on that support is bounded. The centering and the functions in (2)–(4) are \(N^{o(1)}\) entrywise. Mertens gives \(\xi_q\ll_a L^{-9/10}\). Since \(p_Q^2/(BB_q)\ll_a L^3/Q\), every summand is \(Q^{-1}N^{o(1)}\). The [variance calculation and its conditional version](audit-affine-graphs.md) now give
\[
 \mathbb E_{\rm seed}\widehat{\cal T}_\gamma={\cal T}_\gamma,\qquad
 \|\widehat{\cal T}_\gamma-{\cal T}_\gamma\|_{L^2({\rm seed})}
 \le N^{-a\sigma+o(1)}.                                            \tag{5}
\]
Indeed the unconditional block variance is \(Q^{-1}N^{o(1)}\). Divide by the conditioning probability \(Q^{-1+2\sigma}(1+o(1))\), then take square roots and sum the geometric series. All tests must be fixed before the seed is drawn. The bounds are uniform in the fixed arrays, with no supremum over arrays chosen after sampling.

Thus every displayed transfer applies also to the corresponding sampled graph with the additive error (5) in seed norm. For example, the probability of an additional error exceeding \(L^{-A}\) is at most \(N^{-2a\sigma+o(1)}\) for any fixed \(A\). Unlike separate estimates for one pair \(e,e'\), this step never forms a sum of absolute estimates over divisors. It changes the problem to a product of two dense row means at the same \(q\).

## 3. Total masses of the two extensions

Write \(d\nu_\gamma(q)=\gamma_q B_q/B\) for nonnegative \(\gamma\). We need the following three bounds,
\[
 \|\nu_\pi\|=1,\qquad
 \|\nu_\xi^{\rm label}\|=1+O_{a,A}(L^{-A}),\qquad
 \|\nu_\xi^{\rm fact}\|\ll_a L^{-9/10}.                              \tag{6}
\]

### 3a. One formal label

On every subinterval of the dyadic block the ordinary prime number theorem with arbitrary logarithmic saving and elementary inclusion-exclusion give
\[
 \left|\sum_{q\in\mathcal R\ \mathrm{in\ subinterval}}
                   \Gamma_q\right|\ll_{a,A} Q L^{-A}.                \tag{7}
\]
For detail, the rough density before the factor \(1/\log q\) is \(\varphi(P(z_Q))/P(z_Q)\). Bracket exclusion of primes below \(z_Q\) by adjacent Bonferroni orders \(m,m+1\) with \(m\asymp(\log L)^2\). Rounding costs at most \(z_Q^{m+1}=Q^{o(1)}\) up to an absolute factor. The main-term gap divided by \(Q\) is at most \((O(\log L))^{m+1}/(m+1)!\), smaller than every fixed inverse power of \(L\). Among rough integers removing nonsquarefree entries and nonunits costs \(O(Q/z_Q+QL/z_Q)\) by summing over square divisors of primes and prime divisors of \(N\) above the cutoff. Removing primes dividing \(N\) in the prime count costs \(O(L)\). Partial summation proves (7).

For the label choice, extend \(A_q\) temporarily to all integers in the block by the formula in (1), imposing the unit condition only on \(k\). For each fixed \(k\) the allowed \(q\)'s form an interval before the restrictions defining \(\mathcal R\). Each \(\psi(qd)\) is monotone there. Whenever that interval is nonempty, all factors of \(k\) exceed \(N^a\), hence the squared sum has bounded variation \(O_a(1)\) including its endpoints. There are \(O(N/Q)\) candidate slopes and \(D(k)=1+o_a(1)\) on the support. Thus \(A_q\) has supremum plus variation \(O_a(N/Q)\). The same bound holds for \(B_q\) and \(A_q^2/B_q\), since \((s,t)\mapsto s^2/(s+t)\) has both partial derivatives bounded by one for \(s\ge0,t>0\). By (7) and summation by parts, increasing the initial log saving to cover the blocks and division by \(B\),
\[
 \frac1B\left|\sum_{q\in\mathcal R}\Gamma_q B_q\right|
 +\frac1B\left|\sum_{q\in\mathcal R}\Gamma_q A_q^2/B_q\right|
   \ll_{a,A} L^{-A}.                                               \tag{8}
\]
This proves the middle assertion in (6).

### 3b. Using the actual factors of the integer label

Let \(R_0=N^\rho\) and \(W_0(n)=(\sum_{d\mid n}\mu(d)\psi(d))^2\). We use the elementary bound \(\sum_{n\le N}W_0(n)\ll_a N/L\). Indeed expand the square, count multiples of \([d,e]\), and insert \((d,e)=\sum_{r\mid d,e}\varphi(r)\). The result is
\[
 \frac N{\log^2 R_0}\sum_{r\le R_0}
  \frac{\mu^2(r)\varphi(r)}{r^2}
  \left(\sum_{\substack{m\le R_0/r\\(m,r)=1}}
      \frac{\mu(m)}m\log\frac{R_0}{rm}\right)^2+O(R_0^2).
\]
The unrestricted inner sum at any real upper endpoint \(y\ge1\) is \(O(1)\). To see this, \(\sum_{m\le y}\mu(m)\lfloor y/m\rfloor=1\) gives \(\left|\sum_{m\le y}\mu(m)/m\right|=O(1)\). Also \(\sum_{m\le y}(\mu(m)/m)H_{\lfloor y/m\rfloor}^{\rm harm}=1\) by divisor inversion. Insert \(H_{\lfloor t\rfloor}^{\rm harm}=\log t+\gamma_{\rm Euler}+O(1/t)\). To impose coprimality convolve the Möbius coefficients with the indicator of integers supported on prime divisors of \(r\). The inner sum is therefore \(O(r/\varphi(r))\). Now \(\sum_{r\le R_0}1/\varphi(r)\ll\log R_0\) by expanding \(r/\varphi(r)=\sum_{d\mid r}\mu^2(d)/\varphi(d)\). This proves the square estimate.

Every \(n=qk\) on the support has \(O_a(1)\) such factorizations, since \(k\) is a subset product of prime factors of \(n\) exceeding \(N^a\). Hence \(\sum_{q\in\mathcal R}A_q^{\rm fact}\ll_a T\). The total regularizer even over all integer \(q\) is \(O(T)\), by \(\sum 1/q\ll L\). The uniform bound on \(\xi\) proves the final assertion of (6). The global denominator throughout is fixed by the prime sum.

## 4. A complete-square estimate with integer labels

For either extension let \(u_q(F)=\sum_k w_{qk}F(x_k)/B_q\), \(v_q(F)=h_q\sum_k F(x_k)/V_q\). Use \(\nu=\nu_{\pi+\xi}\), of bounded mass by (6). For every \(A>0\) we have
\[
 \|u(D_L)-C_N h\|_{L^2(\nu)}
 +\|v(D_L)-C_N' h\|_{L^2(\nu)}
 +\|v(X)-h\|_{L^2(\nu)}\ll_{a,A}L^{-A},
 \quad C_N'=\frac{L\varphi(N)}{N}\sum_e\frac{\beta_e}{e},
 \qquad C_N'-C_N=O_a(1/L).                                       \tag{9}
\]

### 4a. Keeping one free prime in the slope

The extension of [joint (7)](../slopes/joint.md) required here is, for every fixed \(b\ge0,E>0\),
\[
 \sum_{q\in\mathcal R}\tau(q)^b
     \left|\sum_k w_{qk}U(x_k)-Q_U A_q\right|
       \ll_{a,b,E} NL^{-E}.                                         \tag{10}
\]
First discard \(\tau(q)>L^M\) with \(M\) sufficiently large. The total absolute cost is
\[
 \ll_a L^{-M}\sum_{n\in I}\tau(n)^{b+3}(U(N-n)+1)
       \ll_{a,b} NL^{-M+O_b(1)} .
\]
Use the bounded orientation multiplicity, \(D(k)=1+O_a(N^{-a})\), \(\tau(q)\le\tau(n)\), Cauchy and the usual divisor moments. The same estimates replace \(A_q\) by \(\sum_k w_{qk}\) with a power saving. Dualize the absolute values with phases on \(q\) fixed across all moduli.

Write \(k\) as an ordered product of distinct primes exceeding \(q\). For fixed \(q\), both profiles have supremum and Lipschitz constant \(O_a(\tau(q)^2)\) in the normalized logarithms of those primes. For the second profile expand the divisors of \(qk\) as \(d_q d_k\) with \(d_q\mid q,\ d_k\mid k\). The cutoff in \(\psi\) is continuous. Partition \(q\) and the primes of \(k\) into multiplicative intervals of ratio \(1+L^{-F}\). On each complete box freeze only the logarithms of the primes of \(k\), leaving the dependence on \(q\) exact. Keep the condition \(q\in\mathcal R,\ \tau(q)\le L^M\) on that axis. The number of boxes is polynomial in \(L\) for fixed \(a,F\).

The boundary estimate in [joint §3](../slopes/joint.md) still applies. Product endpoints use the bounded orientation multiplicity. For close coordinates \(v,v'\) of size at least a constant times \(N^a\), there are \(O(vL^{-F}+1)\) choices for the neighbor and \(O_a(N/v^2)\) choices for the remaining product with its boundedly many orientations. The same estimates hold if one coordinate is the integer \(q\). Product and ordering boundary counts are \(O_a(NL^{1-F}+N^{1-a}L^{O(1)})\) per fixed factor count, allowing dyadic endpoints at a further logarithmic cost. After the \(\tau(q)\) truncation, Cauchy and \(\sum_{x\le N}\tau(x)^8\ll NL^{O(1)}\) pay the \(U\) weights on deleted points. The interior freezing error is \(L^{-F+O_{a,b,M}(1)}\) per point. Choose \(F\) after \(M\).

On a complete ordered box split one prime of \(k\) from the rest of \(qk\), writing the resulting sizes \(X_1 X_2\asymp N,\ \min X_i\gg N^a\). The coefficients of the other factor now have modulus at most \(L^{O_{a,b,M}(1)}\) by the same subset bound. There is a free prime even for a prime slope \(k\). The only change to the principal-character estimate of joint is the smaller lower bound \(z_{\min}=\exp((aL/2)^{1/10})\) on prime divisors of the product. In moduli \(e\le R^2,\ (e,N)=1\) the cost of products nonunit modulo \(e\) is bounded by
\[
 NL^{O(1)}\sum_{\ell\ge z_{\min}}\frac1\ell
     \sum_{\substack{e\le R^2\\\ell\mid e}}\frac1{\varphi(e)}
 \ll NL^{O(1)}/z_{\min}.
\]
Here \(\ell\) is prime, and the implied log powers may depend on the fixed parameters. This saves every log power.

For nonprincipal conductors \(t\), write \(e=tu\) and retain coprimality to \(u\) separately in both factors. Up to \(L^{D_1}\) apply Siegel–Walfisz on the free prime, removing the \(O(L)\) primes dividing \(Nu\). For \(t\asymp W>L^{D_1}\) the multiplicative large sieve and Cauchy give the same estimate as [the product calculation](../../../C-conditioned-rows.zh.md),
\[
 \frac{L^{O(1)}}{\varphi(u)}
  \left(\frac N W+\frac N{\sqrt{X_1}}+\frac N{\sqrt{X_2}}+W\sqrt N\right).
\]
The last term uses \(W\le R^2\le N^{1/2-2a}\), and the middle two save a fixed power. The first saves any required logarithms by choice of \(D_1\). Summing \(1/\varphi(u)\) costs logarithms. For a single modulus the discrepancy is \(O(L^{O(1)}N/\varphi(e))\) by counting products in a single class with bounded multiplicity. Thus Cauchy restores \(|\beta_e|\le\tau(e)^4\) using \(\sum_{e\le R^2}\tau(e)^8/\varphi(e)\ll L^{O(1)}\) and extra initial saving. Choose these savings after the box count. This proves (10).

The crude divisor expansion and \((q,N)=1\) give \(\sum_k U(x_k)\ll K_q L^{O(1)}\) uniformly, since \((q,e)>1\) gives no solutions and \(R^2\ll K_q\). Thus \(u(D_L)\ll_a\tau(q)^2 L^{O(1)}\) by the regularizer. Apply (10) with \(b=2\) to one factor of the squared error and the crude bound to the other. The first term of (9) follows.

### 4b. The comparator and its normalization

Uniformly for these integer labels,
\[
 V_q=K_q/S+O(\sqrt{K_q}N^{o(1)}),\qquad
 \sum_k U(x_k)=K_q\frac{\varphi(N)}N
          \sum_{(e,q)=1}\beta_e/e+O(R^2N^{o(1)}).
\]
These are the unit-slope expansion and CRT of joint (3), (8). Removing the coprimality condition on \(e\) costs \(O(L^{O(1)}/z_{\min})\) in the coefficient by the divisor bound and \(\ell\mid q\Rightarrow\ell\ge z_{\min}\). This proves the second term of (9).

For the difference of constants compare independent probabilities \(1/\ell\) to \(g_\ell=1/(\ell-1)\) on \(\ell\le R,\ \ell\nmid N\), as in joint (8). The outside factor \((\varphi(N)/N)\prod_{\ell\le R,\ell\nmid N}(\ell-1)^2/(\ell(\ell-2))\) is \((1+O(1/R))/S\). Inside the reference expectation of \(U\), which is \(Q_U\), an additional factor \(\prod_{\ell\mid x}(1-g_\ell)\) costs at most \(\sum g_\ell^2 Q_\ell\) by positivity. Here \(Q_\ell=\mathbf E_g[U\mid\ell\mid x]\le Q_U\), and the [folded estimate, §3](../../../C-complete-whole.zh.md) gives \(Q_\ell\ll S\log\ell/L^2\) up to \(N^a\). Consequently the cost is \(O(S/L^2+Q_U N^{-a})\). Multiplication by \(L/S\) proves \(C_N'-C_N=O_a(1/L)\).

For \(v(X)\) use ordinary maximal Bombieri–Vinogradov over the integer moduli \(q\le N^{1/2-a}\), with unit residue \(N\). A prime in \(I\) dividing \(N\) cannot occur as \(x_k\), since then it must divide \(k<x_k\). Equally, if \((k,N)>1\) a prime \(x_k\) would divide \(N\). The AP main term \(H/(S\varphi(q))\) is \(K_q/S\) up to relative \(O(L/z_{\min})\) by roughness. Therefore \(\sum_{q\in\mathcal R}|\sum_k X(x_k)-V_q|\ll_{a,A} NL^{-A}\). To use the \(\nu\) weights, \(|v_q(X)-h_q|\ll L\) and \(B_q h_q/V_q=A_q/V_q\ll_a\tau(q)^2\). Truncating \(\tau(q)\) as above absorbs this extra factor. Explicitly \(\sum_{q\le N}\tau(q)^j/q\ll_j L^{O_j(1)}\) and the raw discrepancy is \(O(K_qL)\), so the tail \(\tau(q)>L^M\) costs \(O_a(NL^{-M+O(1)})\) before division by \(B\). This completes (9).

## 5. Return to the signed sums and the two positive tests

For all the arrays used here, the discarded dense diagonal costs at most \(N^{-1/2-a+o(1)}\). Indeed each entry is \(N^{o(1)}\), the number of slots per row is \(O(K_q)\), \(B_q\ge K_q/L^2\), \(B\gg T\), and there are at most \(N^{1/2-a}\) labels. Thus each dense contraction equals the product of the corresponding normalized row sums integrated against \(\gamma_q B_q/B\), up to that error.

In \(L^2(\nu)\), (9) gives
\[
 u(D_0)=C_N h+O_a(L^{-1}),\qquad
 v(D_0)=C_N' h+O_a(L^{-1}).
\]
Indeed \(\log x/L=1+O(1/L)\) on \(I\) and both row operators are positive. The \(cD_0\) row divided by \(B_q\) has norm \(O_a(1/L)\). Every normalized \(cZ\) row in (2) is bounded in modulus by \(u(D_0)+v(D_0)\), of bounded norm. Cauchy gives the first two lines of (2). Expand \(Y=D_0-X\) with the original centering on both slopes to obtain the third. In particular no assumption on the frequency of primes among the selected \(x_k\) is used to bound the terms with a complete square.

For \(wD_L\) the normalized row is \(C_N h+O_{L^2(\nu),a,A}(L^{-A})\). Thus
\[
 {\cal T}_\Gamma(wD_L,wD_L)=
    \frac{C_N^2}{B}\sum_{q\in\mathcal R}\Gamma_q A_q^2/B_q
       + O_{a,A}(L^{-A}).
\]
Use (8) in the label extension. In the factor extension the model mass is \(O_a(L^{-9/10})\) by (6). The prime mean of \(h^2\) under \(\nu_\pi\) is \(1+O_a(1/L)\), since \(1-h^2\le2(1-h)\) and \(\sum_{q\ {\rm prime}}K_q\ll_a H\). This proves (3). Replacing \(D_L\) by \(D_0\) incurs \(O_a(L^{-1})\) by the same positivity argument.

For the factor extension the square of the \(L^2(\nu_\xi)\) norm of either \(u(Y)\) or \(v(Y)\) is \(O_a(L^{-9/10})\), since \(0\le Y\le D_L\), by (6), (9). This controls both model terms in (4). On the prime side [joint (4), (9)](../slopes/joint.md) give
\[
 \int u(Y)\,d\nu_\pi = C_N-(4-G)/3+o_*(1)
                      =(8+G)/3+o_*(1),
\]
where \(G\ge0\) counts ordered central prime pairs in units \(SH/L^2\). Jensen and the diagonal estimate give the first inequality in (4). The second follows by subtracting the negligible model term from the exact original statistic.

## 6. What remains in the formal-label model

Put \(r_q=u_q(X)\) in this extension. Combining (2), (9) and the diagonal estimate gives
\[
 \boxed{\displaystyle
 {\cal T}^{\rm label}_\Gamma(cY,cY)
   = J(Y)-
     \frac1B\sum_{q\in\mathcal R}
       \xi_q B_q\,(r_q-h_q)^2+O_a(L^{-1}).}                       \tag{11}
\]
This is a second moment about a specified comparator. Its mean has not been set to zero. Here \(w^{\rm label}\) agrees with the actual sieve on prime \(q\), yet a rough composite \(q\) is treated as one factor. The averaging in (10) uses a prime factor of \(k\) free for Siegel–Walfisz. If one adds \(N-qk\) prime to that sum, this free factor acquires another prime constraint. The product BV proof then no longer applies. The point of (11) is that all the appearances of the long Selberg divisor expansion on the \(x\) side have been removed at controlled cost, with the exact arithmetic question surviving in the prime rows.

To use the signed formal-label graph for a contradiction one would still need to control the discrepancy and the model second moment at the original \(1/9\) threshold. A bound on the discrepancy alone would only compare the two terms in (11). In the all-factor extension the model term is already small and (4) puts the entire obstruction in the discrepancy. In particular a small estimate against either one quadratic phase or a single congruence on short windows cannot simply be assumed uniform for these masks. The conclusions concern aggregation at each fixed even integer over graph seeds, with no pointwise estimate on every polynomial piece. They leave the binary Goldbach obligation open.
