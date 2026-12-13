# R9 red | A negative raw Liouville phase for two fixed rough cutoffs

**Paper estimate.** No conjectural input. No claim that the negative sign proven on the full shell survives the prime restriction. This is a separate estimate from the [local saturation lemma](local-saturation.md): it supplies a genuinely signed arithmetic example to that lemma.

Use \(I=(X,2X],\ m\in I,\ n=m+2,\ L=\log X,\ R_a(m)=1_{P^-(m)>X^a}\), \(M_0=X/L,\ S=\mathfrak S_2,\ H=SX/L^2,\ \lambda(m)=(-1)^{\Omega(m)}\). Fix \(a=.265,\ d=.10\). Then
\[
 \boxed{\displaystyle -.466<
 \mathcal A=\frac1H\sum_{m\in I}R_a(m)\lambda(m)R_d(n)<-.402}
\]
for all sufficiently large X. This is a bound on the **uncentered** raw sign, not a centered proxy statement. The sign is not predicted to be zero: on \(R_a\) there is more odd than even input mass.

## 1. Proof with classical distribution of products

Only one-, two- and three-prime inputs are possible. Their masses in units of \(M_0\) approach \(1,\ c_2=\log(147/53),\ c_3=c_3(.265)\) respectively with the notation of [R6 lead](../../round06/lead/rough-parity-gate.md). For each of these **nonnegative** shells separately, sieve \(n=m+2\) to \(X^d\), using level \(D=X^{1/2}/L^B\) with B a sufficiently large fixed constant. For odd squarefree modulus e the class on m is \(-2\bmod e\), reduced. Local density at an odd prime p is \(1/(p-1)\); 2 can be omitted. The ordinary Bombieri–Vinogradov theorem suffices for the prime shell. For the other shells use [R1 §2, (3)](../../round01/repository/two-shell.md), the absolute product discrepancy, with the stronger lower cutoff .265. To spell out both directions:

* Use the disjoint geometric boxes on the labelled prime factors with ratio \(1+L^{-2}\). For an upper sieve use all boxes meeting the allowed interval-product range. For a lower sieve use only boxes fully contained therein. Both unions have the same leading mass, since the inner boxes cover the interval with endpoints moved inward by at most the corresponding \(k\)th power of the ratio. The PNT simplex proof in R1 applies to either moving endpoint.
* The prime character axis and the remaining product axis have lengths at least a constant times \(X^a\). The R1 large-sieve proof of (3) applies uniformly to each box. Repeated factors cost \(O(X^{1-a})=o(H)\). Use both signs of the [Rosser–Iwaniec weights, Wu Lemma 3.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/72EAECCAFD5999EB571250462322EF91/S144678871800023Xa.pdf/on-values-taken-by-the-largest-prime-factor-of-shifted-primes.pdf#page=5). Pay errors with the absolute sum in (3), choosing accuracy before B to cover all \(O(L^{3k})\) boxes. Divide by \(k!\) after summing. Here every modulus in the presieve has prime factors \(\le X^d<X^a\), so there is no coprimality issue on the boxes. The linear-sieve dimension condition and the singular factor are as in R1 §1.

With \(s=\log D/(d L)\to5\) from below, a shell of limiting mass c has double-rough count between \(cH \cdot 4L_5+o(H)\) and \(cH\cdot 4U_5+o(H)\), where
\[
 U_5=\frac{5F(5)}{2e^{\gamma_E}}=1+\int_1^3\frac{\log v}{1+v}\,dv
       =1+c_3(.20),
\]
\[
 L_5=\frac{5f(5)}{2e^{\gamma_E}}=\log4+
 \int_0^1\frac{1}{3+x}\int_0^x\frac{\log(1+t)}{2+t}\,dt\,dx.
\]
Indeed use \((sF(s))'=f(s-1),\ (sf(s))'=F(s-1)\), and normalize by \(e^{-\gamma_E}/d\). For a simple lower bound, \(\log(1+t)\ge 2t/(2+t)\), \((2+t)^{-2}\ge 1/9+2(1-t)/27\) by the tangent at 1, and \((3+x)^{-1}\ge 1/4\). Reversing the integration order in this lower estimate gives
\[
 L_5\ge\log4+\int_0^1\frac{1-t}{4}\,2t
        \left(\frac19+\frac{2(1-t)}{27}\right)dt=\log4+1/81 .
\]
The numerical bounds \(1.020140<c_2<1.020141,\ .0975095<c_3<.097510,\ c_3(.20)<.406092,\ \log4>1.386294\) follow from [the R6 rational expressions](../../round05/lead/cap-check.py), equivalently the positive series in R6 lead for .265. Combining the **upper even with lower odd**, and reversing for the other direction, gives
\[
 \begin{split}
 \mathcal A&\le4(1.406092\cdot1.020141-(1.386294+1/81)\cdot1.0975095)+o(1)
                <-.40243+o(1),\\
 \mathcal A&\ge4((1.386294+1/81)\cdot1.020140-1.406092\cdot1.097510)+o(1)
                >-.46557+o(1).
 \end{split}
\]
The strict statement follows with room for the asymptotic errors.

## 2. Composite-only test, and what would force a sign reversal

Write \(\mathcal C\) for the same normalized sum restricted to composite n. Every such n can be recorded exactly once as \(n=q h\), q prime, \(X^{.10}<q\le \sqrt{2X+2}\), \(P^-(h)\ge q\), \(h\ge q\). In particular the following is a **true composite** test, with no output-prime weight:
\[
 \mathcal C=\frac1H\sum_{q,h:\ qh-2\in I,\ X^{.10}<q\le P^-(h),\ h\ge q}
                 R_{.265}(qh-2)\lambda(qh-2),
\]
where q is prime. By the exact split \(\mathcal A=\mathcal C+D_{.265}/H\), the [R6 best-axis sign estimate](../../round06/sieve/r6-parity-axis.md) yields
\[
               \mathcal C\le -.50768+2B_{\rm twin}/H+o(1).
\]
Consequently \(\mathcal C\ge-.50+o(1)\) on unbounded scales would suffice. This last lower comparison is **not proved**. Even the original (non-best-axis) lower \(D_{.265}+2B_{\rm twin}\ge(.09523+o(1))H\) gives an alternative sufficient test \(\mathcal C\ge-.49+o(1)\). Neither criterion should be confused with an independent signed asymptotic for composites.

Under cessation of twins the true output-prime contribution would be positive, at least \(.10525H+o(H)\), while the full double-rough sign is strictly negative. This is a necessary sign reversal, not a logical contradiction. In the [R9 local moment](local-saturation.md) one may change the common support exponent throughout from .175 to .10: the elementary four-root sieves still use levels only \(\le(2X)^{.01}\), so all estimates persist. Take f on the double-rough support equal to \(\lambda(m)\), and the second array successively its unsigned support, its composite-n subset, or its prime-n subset. Their local signed means in **every** prescribed packet of that lemma are respectively \(\mathcal A,\mathcal C,D_{.265}/H\), up to \(o(1)\). Thus the first is an actually paid negative local signed mean. It cannot be transferred to the third by discarding the second.
