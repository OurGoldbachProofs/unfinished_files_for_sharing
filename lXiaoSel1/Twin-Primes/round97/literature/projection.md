# R97-L45 · The two-frequency least-prime line on the original signed square

## 1. A paid orthogonal complement and an unpaid line

Use either fixed \(h=\pm2\), and the **unchanged** \(f,R_f,L,\mathfrak S,H,[\cdot],B_X,U_X,z\)
of [R97r (1)](../lead/smooth.md), [R97y (1)](../lead/deconvolve.md).
Thus \(H=\mathfrak S X/L^2,\ P=1_{\mathbb P}\),
\(R_f(n)=\sum_{d\mid n}\mu(d)f(\log_Xd),\ [g]=H^{-1}\sum_{X<n\le2X}P(n+h)g(n)\).
Write
\[
 a_n=P(n+h)(-1)^{\Omega(n)}R_f(n)^2,\qquad b_n=P^-(n),\qquad X<n\le2X .
\]
For \(2\le Q<\sqrt X,\ Q<q\le2Q\) prime, use **only** \(Q<b_n\le2Q\),
with both frequencies nonzero:
\[
 S_q(c,d)=\sum_{Q<b_n\le2Q} a_n e_q(d(n+h)-cb_n),
 \qquad c,d\in\mathbb F_q^\times,\qquad e_q(v)=\exp(2\pi i v/q).
\]
The same b segment is used for every q of this block. Norms and inner
products are counting norms, linear in the first argument. Let
\(P_0\) average in d for each c. Put \(v_q(c,d)=e_q(dh)+1/(q-1)\),
\(P_v\) the orthogonal projection on that one line. For X large,
\(P_0v_q=0\) and \(\|v_q\|^2=q(q-2)\).
Then **unconditionally on the stated input upper sieve**,
\[
 \boxed{\quad\sum_{Q<q\le2Q}\|(I-P_0-P_v)S_q\|^2\ll_f (X+Q^3) H.\quad} \tag{1}
\]
The same estimate holds if \(S_q\) itself is restricted to labels \(b_n\ne q\),
even **without** projections. In fact if
\[
 A=\sum_{Q<b_n\le2Q}a_n,\qquad C_q=\sum_{Q<b_n\le2Q,\,q\mid n}a_n,\qquad
 D_q=\sum_{b_n=q}a_n ,
\]
then each measured component is exactly
\[
 \boxed{\quad Z_q:=\frac{\langle S_q,v_q\rangle}{q(q-2)}
  =D_q+\frac{(A-D_q)/(q-1)-(C_q-D_q)}{q-2}.\quad}                  \tag{2}
\]
Indeed summing in c gives \(q1_{b_n=q}-1\) and in d against
\(\overline{v_q}\) gives \(q(1_{q\mid n}-1/(q-1))\), since the shifted
prime is greater than q. The condition \(b_n=q\) implies \(q\mid n\),
even when q has higher valuation. In the block, with
\(A_+=\sum_{Q<b_n\le2Q}|a_n|\),
\[
 \sum_{Q<q\le2Q}|Z_q-D_q|\ll \frac{1+L/\log Q}{Q} A_+.            \tag{3}
\]
This uses \(\sum_q|C_q|\le(\log(2X)/\log Q)A_+\); the factor
\(1/(q-1)\) in (2) is retained before summation.

**Source and distinction.**
[Pineda Montoya, 2612.01597v1, pp. 2–4](https://hexagonmath.org/pdf/2612.01597v1#page=2)
Theorem 1.1 and (1.2) require a density-one prime set and positive
divisors of \(p-1\), with almost all \(\le\sqrt x\log x\); their theorem
does **not** imply (1) or a bound on \(U_X\).
What transfers is the pair of row and divisibility projections in
Propositions 2.1 and [2.4, p.7](https://hexagonmath.org/pdf/2612.01597v1#page=7).
Here the actual divisor divides \(p-h\), \(p=n+h\), and the direct calculation
above works with signs. The prime **label** \(b_n\) and its block matched
to q are needed in (1), and are not supplied by their general assumptions.

## 2. Proof of the bound and the signed return

The actual weights satisfy
\[
 \sum_n(|a_n|+|a_n|^2)\ll_f H,\qquad
 H^{-1}\!\!\sum_{b_n\le X^\alpha}|a_n|\ll_f\alpha^2+o(1)
                 \quad (0<\alpha<.05\text{ fixed}).                 \tag{4}
\]
For the latter use the argument of [R97z.3 (7)](../lead/first-term.md):
the proof works at each fixed small \(\alpha\) with the same constant.
Here are details for both bounds. Remove \(n/\mathrm{rad}(n)>X^{.1}\)
by a square divisor \(>X^{.1}\) and Cauchy with fixed divisor moments.
One of the exponent-one primes, take the largest r, is
\(\ge X^{.8/\omega(n)}\). Put \(n=mr\); the two-root sieve on r and
\(mr+h\) costs \(\ll \omega(n)^2 H/\phi(m)\) as in R97z.3 §4. By Fourier
inversion and Hölder, \(R_f^{2j}\), \(j=1,2\), is bounded by a constant
times the integral against \(|\widehat f(t)|dt\) of
\(\prod_{p\mid m}\min(2,2\pi|t|\log_X p)^{2j}\), r paid at \(2^{2j}\).
Absorb \(\omega(n)^2\) by \(C2^{\omega(m)}\). The ordinary Euler sum is now
\(\ll(2+|t|)^{O(1)}\) by weighted Mertens, including all valuations.
For the small-label estimate some prime of m must be \(\le X^\alpha\),
or else r would be the only exponent-one prime and too small. Marking one
costs \(\ll t^2\alpha^2\) for \(j=1\). Integrate the Schwartz majorant.

On \(b_n=q\), the contribution to \(S_q\) is precisely \(D_q e_q(dh)\),
in the span of the two projections. In its complement the following bound
holds for **arbitrary** coefficients \(a_{bk}\) supported on the indicated
labels, independent of q. For each q enlarge the c sum to all frequencies.
The b's are distinct modulo q since their interval has length \(Q<q\).
The resulting sum of squares is
\[
 q\sum_{\substack{Q<b\le2Q\\b\ {\rm prime},\ b\ne q}}
      \sum_{d\ne0}\left|\sum_{k:\ b_{bk}=b} a_{bk}e_q(bdk)\right|^2 .
\]
For fixed b, multiplication by b permutes the nonzero d for every
\(q\ne b\); the reduced fractions over the remaining prime moduli are
\((4Q^2)^{-1}\)-separated. The ordinary
[analytic large sieve, Prop. 6](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/)
at length \(\le 2X/Q\) bounds the sum over q by
\[
 \ll Q(X/Q+Q^2)\sum_n|a_n|^2 .
\]
This proves (1) by contraction and (4); no prime-distribution hypothesis
on \(k\mapsto bk+h\) has been substituted. In particular the squared flux
in the line differs in **square root norm** from
\((\sum q(q-2)|D_q|^2)^{1/2}\) by \(O_f(\sqrt{(X+Q^3)H})\).

For the other discarded end \(X^{1/2-\alpha}<b_n\) with n composite,
the number has exactly two prime factors with multiplicity, by
\(3(1/2-\alpha)>1\). Hold the smaller prime b fixed. The same two-root
upper sieve on \(k,bk+h\) costs \(\ll H/b\); \(R_f=O_f(1)\) on this set,
including squares. Summing to \(\sqrt{2X}\) by Mertens gives
\(O_f(\alpha+1/L)H\).

For a fixed \(\alpha\) take **all** consecutive \(Q=2^j X^\alpha,\ j\ge0\),
with \(Q<X^{1/2-\alpha}\). They cover exactly one interval of labels,
from \(X^\alpha\) to a point between \(X^{1/2-\alpha}\) and
\(2X^{1/2-\alpha}\), no prime n for large X. Write \(\mathcal Q\)
for these blocks. By (2)–(4), since \(a_n=-P(n+h)\) on primes,
\[
 \boxed{\quad V_\alpha(X):=\frac1H\sum_{Q\in\mathcal Q}\sum_{q\sim Q}Z_q
              =U_X+B_X+O_f(\alpha)+o_\alpha(1).\quad}               \tag{5}
\]
The sum is real; \(o_\alpha(1)\) means X grows with \(\alpha\) fixed.
For example \(M_X+B_X=\mathcal K_f(.5)+V_\alpha(X)+O_f(\alpha)+o_\alpha(1)\)
using R97y. The one-sided U gate can be run on this signed flux, but
subtracting its line to obtain (1) discards exactly the statistic needed.

## 3. A conditional energy obstruction, with quantifiers

Set \(E_Q=\sum_{q\sim Q}\|P_v S_q\|^2=\sum_{q\sim Q}q(q-2)|Z_q|^2\).
On **any sequence** \(X\to\infty\) with \(B_X\to0\), [R97r (1)](../lead/smooth.md)
gives \(\liminf (U_X+B_X)>.20570236722\).
Fix \(\alpha>0\) sufficiently small, independent of X, so (5) retains
\(V_\alpha>.20\) eventually on the sequence. Then
\[
 .20H < \sum_{Q\in\mathcal Q}\sum_{q\sim Q}|Z_q|
 \le \left(\sup_{Q\in\mathcal Q}\frac{E_Q}{(X+Q^3)H}\right)^{1/2}
       \sqrt H\sum_{Q\in\mathcal Q}
         \left((X+Q^3)\sum_{q\sim Q}\frac1{q(q-2)}\right)^{1/2}.
\]
The final sum is \(\ll_\alpha L^{-1/2}\sum_Q(\sqrt{X/Q}+Q)
\ll_\alpha X^{(1-\alpha)/2}/\sqrt L\) by the prime upper bound and
two geometric series. Hence
\[
 \boxed{\sup_{Q\in\mathcal Q}\frac{E_Q}{(X+Q^3)H}
                \gg_{f,\alpha} X^\alpha/L .}                       \tag{6}
\]
It holds at every sufficiently large X **on that sequence**, for at least
one Q which may depend on X. A finite partition of \([\alpha,1/2-\alpha]\)
gives a fixed sub-band containing such a starting exponent on a subsequence,
not a prescribed fixed dyad. No assertion that such a low-B sequence exists
is made. This disproves no unconditional signed large-sieve theorem.
Rather, a putative \((X+Q^3)H X^{o(1)}\) bound including that line, even
only after row-mean removal, would already force a positive twin proportion.
It is not an available input. Also a large quadratic energy is not a
lower bound for its signed flux. The directly usable conclusion is (1);
neither \(\mathcal K_f\) nor a prior upper price is collected twice.

## 4. Two adjacent sources, separated from (1)

* [Reichardt, 2612.01708v1, pp. 2–5](https://hexagonmath.org/pdf/2612.01708v1#page=2).
  Proposition 1 asks \(M_k>1/\theta\), \(\theta<1/2\), with a sentinel
  shift r. Lemma 3 in the internal-sentinel version bounds the ratio for
  the other coordinates by \(M_{k-1}\). For one prescribed prime coordinate
  and a prescribed r two away the corresponding ratio is at most \(M_1=1\)
  by Cauchy on a slice of length at most 1, against a required \(>2\).
  Theorem A's improving \(M_5\) supplies a choice of shifts or two primes
  at an unspecified tuple gap; Theorem B additionally gives roughness but
  does not select the +2 cell either. Lemma 1 (BV for \(\lambda\)) applies
  to coprime progressions, **not** against the additional \(P(qk+h)\)
  without a new joint estimate. Section 4 specifies weighted positivity as
  a Lean hypothesis; it is not a proof of the analytic step.
* [Aquila, 2612.00985v1, pp. 1–4](https://hexagonmath.org/pdf/2612.00985v1).
  A reflected \(N-p>0\) prime complement, N comparable with the main length
  up to logs, is not \(p-h\); setting N to h loses the support. The signed
  prime statements also require zero-free/determinant hypotheses. Theorem B
  (i),(ii) is an unconditional **prime-free model** test on scalar versus
  dyadic signed information, not an upper estimate for (2) on actual primes.

The companion projection97.py computes the two projections in small actual
prime samples. This tests signs and the lost line; (1)–(6) do not follow
from finite checks.
