# R97-L33 · A moving near-half cut, sharp to H scale with every tiny factor revealed

**Paper transfer.** Use [L31](occupied.md), the four starts of [L32](exceptional.md) (hence [Hughes v1, Theorem 36](https://arxiv.org/html/2612.15815v1#S10) as stated), and [BFI III](https://doi.org/10.1090/S0894-0347-1989-0976723-6) in the form [Fiorilli v1, Theorem 1.2, pp.1–2](https://arxiv.org/pdf/1108.0439v1#page=2), as in [R86-LD1 §2](../../round86/long-divisors/ledger.md). No uniformity in shrinking parameters of LD57 is used. The two tools work in **different** regions: valid signed cancellation where enough labels occur allows a very narrow moving boundary to be priced by counting only the exceptional patterns. Then common-endpoint BFI can afford the variation of the smoothed sum. Neither step alone gives the argument.

## 1. Joint statement

Fix \(h=\pm2,\ L=\log X,\ \ell=\log L,\ H=\mathfrak S_2X/L^2,\
\mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2)\) and \([f]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)f(n)\). Let \(Y=\exp L^\kappa,\ b(n)=\prod_{p\le Y}p^{v_p(n)}\), and
\[
 D(n;\alpha,\rho)=\sum_{d\mid n}\mu(d)1_{\log d<\alpha\log n+\rho L}.
\]
Fix \(0<\delta<1/5,\ 0\le\lambda<1/3,\ B\ge0,\ \epsilon>0\). There exists \(\kappa_*>0\) depending only on these parameters such that for every fixed \(0<\kappa<\kappa_*\)
\[
 \boxed{\displaystyle
 \sum_b \tau(b)^B
    \sup_{\substack{\delta\le\alpha\le 1-\delta,\ |\rho|\le\delta/4\\
               \alpha+\rho\le 1/2+L^{\lambda-1}}}
 \big|[1_{b(n)=b}D(n;\alpha,\rho)]\big|
          \ll L^{-(1-3\lambda)/2+\epsilon}.}                      \tag{1}
\]
Each record b can choose its own cut and phase. Either choice at equality is allowed. The same conclusion holds on squarefree inputs, since squarefreeness of b is a record test and larger repeated primes have negligible charge. The proof is on one fixed true prime shift; it does not require a prime proxy or any assertion about exactly how many factors remain after b is revealed.

In particular for \(A(n)=\sum_{d\mid n,\ d<\sqrt n}\mu(d)\), use \(\lambda=0\) and the middle cut. This gives \(O(L^{-1/2+\epsilon})\) including **the empty record** \(b=1\). As every prime input in this dyad has \(b=1\),
\[
  \frac{\#\{X<n\le2X:n,n+h\ {\rm prime}\}}H
   +[1_{P^-(n)>Y,\ \mu^2(n)=1,\ \Omega(n)\ge3\ {\rm odd}} A(n)]
      =O(L^{-1/2+\epsilon}).                                       \tag{2}
\]
Even squarefree orders give zero by complementation at the centre. Relation (2) still contains the signed odd composite term; its sign or separation from zero is **not proved**. This is not a lower bound on the twin count, and the conclusion of (1) must not be read with n's full order appended to the record.

## 2. Smoothing with actual sparse-boundary cost

We may take \(0<\epsilon<(1-3\lambda)/4\). Write \(\sigma=(1-3\lambda)/2,\ \eta=L^{-\sigma}\). Choose \(0<\vartheta<1/2\) sufficiently close to \(1/2\), and then \(\kappa>0\) sufficiently small so the starts of L32 are legal. For each b choose a slope and shift in (1) and an arbitrary phase \(|u_b|\le1\). Average the sharp step after adding a uniform shift in its **logarithmic threshold** from \([-\eta,\eta]\). Equivalently replace it by \(W_\eta(\alpha\log n+\rho L-\log d)\), where \(W_\eta(t)=\min(1,\max(0,(t+\eta)/(2\eta)))\). We show the cost of moving from the sharp to the smoothed sum is \(O(L^{-\sigma+\epsilon})\) in the bracket, including \(\tau(b)^B u_b\).

Partition by the full octaves of L32. On the cells having at least K occupied octaves in any one of its four start classes, apply the strong signed estimate in L32 §2 (i.e. L31 with the four starts), with a large fixed saving and \(R=1\). The extra shift \(\eta/L\) is harmless: in L31 the u cut allows \(|\rho|\le\delta/2\) and factoring through \(b\le X^{\delta/8}\) uses at most \(\delta/8\); here \(\delta/4+\delta/8+\eta/L<\delta/2\). This pays **both** sharp and averaged sums, not a claim on their individual unsigned terms.

The rest meets \(O_K(1)\) octaves, in \(L^{o(1)}\) patterns. As in L32 §§2–3 discard \(\Omega(n)>C\ell\) and prime squares above \(M=X^{\delta/(4C\ell)}\) at cost \(O(L^{-10})\); using \(\tau(n)^{B+1}\) instead is harmless in the Rankin estimate with tilt \(2^{\Omega(n)}\) since n is odd. The remaining unsigned price requires
\[
 n=de,\qquad |\log d-\alpha\log n-\rho L|\le\eta .
\]
Both sides exceed \(X^{\delta/2}\) for large X. Extract their largest primes \(d=qD,\ e=rE\), both \(>M\), distinct. Thus b is fixed by DE alone. With D and E fixed, q is in a log interval of bounded length since \(X<n\le2X\), hence its reciprocal mass is \(O(\ell/L)\). With q also fixed, r is in a subinterval of \((W,2W]\), \(W=X/(qDE)\), of length \(\ll_\delta\eta W\), because \(\alpha\ge\delta\). Count r and \(qDEr+h\) both prime at cost
\[
       \ll_{\delta,C}\frac{\eta W\ell^2}{L^2}\mathcal S(qDE),
       \qquad \mathcal S(t)=\prod_{p\mid t,\ p>2}\frac{p-1}{p-2}.
\]
This is L25 §6 with the same two roots, applied on a containing interval of length \(\asymp_\delta\eta W\): when a solution exists \(W\ge M/2\), so \(\log(\eta W)\gg_{\delta,C} L/\ell\) and a fixed small power of the interval length still pays the CRT errors, uniformly in the slope \(qDE\).

As in L32 (3) the harmonic cost of allowed primes above Y is \((1-\vartheta)\ell+O_K(1)\), and below Y use the extra \(\tau(b)^B\). Since \(\tau((DE)_{\le Y})\le\tau(D_{\le Y})\tau(E_{\le Y})\), each of D and E contributes at most \(O_{K,B}(L^{1-\vartheta+2^B\kappa})\) to the reciprocal sum with \(\mathcal S\), by multiplying the Euler factors. The local linear coefficients are 1 above Y and \(2^B\) below. The total cost after division by H is therefore
\[
            \ll \eta L^{1-2\vartheta+2^{B+1}\kappa+o(1)}
            \ll L^{-\sigma+\epsilon},                               \tag{3}
\]
taking \(1-2\vartheta<\epsilon/3,\ 2^{B+1}\kappa<\epsilon/3\). In particular the estimate includes \(b=1\); there is no distinguished minimum in this boundary count.

## 3. Exact record expansion and common-endpoint price

We now sum the smoothed expression on **all** n. For each d and real t in the dyad let
\[
 F_{d,t}(b)=\tau(b)^B u_b W_\eta(\alpha_b\log t+\rho_b L-\log d),
   \qquad f_{d,t}(k)=\sum_{v\mid k}\mu(k/v)F_{d,t}(v).
\]
The expansion \(F_{d,n}(b(n))=\sum_{k\mid n,\ P^+(k)\le Y}f_{d,n}(k)\) is exact. For \(k\) odd,
\[
 |f_{d,t}(k)|\le\tau(k)^{B+1},\qquad
 |\partial_t f_{d,t}(k)|\le \tau(k)^{B+1}/(X\eta)\quad\text{a.e.}
\]
All functions here are absolutely continuous. Restrict \(k\le K_X=\exp(L^{2\kappa})\): omitted terms require \(b(n)>K_X\), and even after charging \(\tau(n)^{B+3}\) their total is \(\ll X L^{O_B(1)}e^{-L^\kappa}\) by tilting \(b^{1/\log Y}\) as in L31 §2.

Collect the resulting moduli \(m=[d,k]\) (least common multiple). We only need odd m, and
\[
 m\le Q=4\sqrt X\,\exp(L^\lambda+L^{2\kappa}),\quad
 a_m(t)=\sum_{[d,k]=m}\mu(d) f_{d,t}(k),
 \quad |a_m(t)|+ X\eta |a_m'(t)|\le 2\tau(m_{\le Y})^{B+3}.          \tag{4}
\]
In (4) keep the stated restrictions on k. Indeed above Y the d-part is determined, while on the tiny part at most \(\tau(m_{\le Y})^2\) divisor pairs are possible. The factor is thus a power of the **small-part** divisor count, not a full divisor moment.

For \(X\le t\le2X\) let \(E_m(t)=\pi(t+h;m,h)-\pi(t+h)/\phi(m)\). By summation by parts at **common** t, it is enough to bound
\[
   \eta^{-1}\sup_{X\le t\le2X}
      H^{-1}\sum_{m\le Q,\ 2\nmid m}\tau(m_{\le Y})^{B+3}|E_m(t)|.
                                                                     \tag{5}
\]
No supremum is taken separately inside the m sum. For \(m\le Q_0=\sqrt X L^{-C'}\) this costs arbitrarily little by ordinary BV and Cauchy with a fixed divisor moment, \(C'\) sufficiently large. Put \(\beta=\max(\lambda,2\kappa)\). On \(Q_0<m\le Q\) the cited BFI III, with \(a=h,\ x=t+h,\ Q'=Q_0\), gives
\[
 H^{-1}\sum |E_m(t)|\ll L^{-1+3\beta},
\]
since \(\log_X Q=1/2+O(L^{\beta-1})\) and \(\sum 1/\phi(m)\ll L^\beta\), uniformly also on replacing X by \(t+h\) in the exponent. For fixed integer \(p\ge2\), Brun–Titchmarsh gives \(|E_m(t)|\ll X/(L\phi(m))\) in this range and
\[
 H^{-1}\sum \tau(m_{\le Y})^{p(B+3)} |E_m(t)|
            \ll L^{1+\beta+2^{p(B+3)}\kappa}.                        \tag{6}
\]
To verify the harmonic sum, factor \(m=u v,\ u=m_{\le Y}\). For each u, dropping the rough restriction on v costs at most \(O(1+\log(Q/Q_0))\) in \(\sum 1/\phi(v)\), even when \(Q_0/u<1\). The u Euler product has first coefficient \(2^{p(B+3)}\) and convergent higher tail. Hölder with the unweighted estimate therefore bounds the high part of (5) by
\[
   \ll L^{\sigma-1+3\beta+2/p+2^{p(B+3)}\kappa/p}.
\]
Choose \(p>6/\epsilon\) then shrink \(\kappa_*\) to make \(6\kappa+2^{p(B+3)}\kappa/p<\epsilon/2\). This is \(O(L^{-\sigma+\epsilon})\) as required. The choice of a large fixed p can make the permitted \(\kappa_*\) quite small; no uniformity in p or B is intended.

## 4. The signed model is small, not a hidden second main term

After this replacement the remaining sum is
\[
  H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)
               \sum_{k\le K_X,\ P^+(k)\le Y,\ 2\nmid k}
                  \sum_{d\ {\rm odd}}\frac{\mu(d) f_{d,n}(k)}{\phi([d,k])}.
\]
For fixed k, expand v in f. Write \(d=e u,\ e=(d,k)\mid \operatorname{rad}(k)\) on squarefree d, \((u,2k)=1\); then \([d,k]=ku\). Undo the average defining \(W_\eta\). Each sum on u is of the form
\[
       \sum_{u<U,\ (u,2k)=1}\mu(u)/\phi(u),\qquad
       X^{\delta/2}\le U\le 3X .
\]
Uniformly this is \(O_{A,\delta}(L^{-A})\) for every fixed A. Indeed its Dirichlet series is \(\zeta(1+s)^{-1}G_k(s)\) with
\[
   G_k(s)=
    \prod_{p\mid 2k}(1-p^{-1-s})^{-1}
    \prod_{p\nmid 2k}\frac{1-p^{-s}/(p-1)}{1-p^{-1-s}} .
\]
Writing \(G_k=\sum g_k(a)a^{-s}\), one has \(\sum_a |g_k(a)|a^{1/\log Y}\ll L^{O(1)}\) by Mertens at the primes \(\le Y\) dividing \(2k\); at the rest the local deviations are \(O(p^{-2+1/\log Y})\). For \(a\le\sqrt U\) use the ordinary Möbius PNT on the inner harmonic sum, and for larger a take the Rankin tail. The remaining sum of \(\tau(k)^{B+2}/\phi(k)\) over k is a fixed log power, absorbing all count and record choices. This proves (1).

**Check.** [sharp-record97.py](sharp-record97.py) tests both signs, pointwise sharp and smoothed versions, exact small-part inversion with overlaps, the lcm bound, and the two log exponent margins. Finite tests do not verify the distribution inputs.
