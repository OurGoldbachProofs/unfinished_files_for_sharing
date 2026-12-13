# R8b. Crossing the nonunit barrier for an adaptive input and a true prime output

**Paper candidate for independent review.** The proof below uses the same primitive-family inputs as [the common-zero note](zero-window.md), not an estimate on each selected row individually. It is a larger domain for an already computed main term. It does not control the complementary frequencies.

## 1. Statement

Use [the adaptive input convention](../literature/adaptive-hybrid-arcs.md): $a\in[7/40,1/3)$, $I=(X,2X],\ I'=I+2$, $L=\log X$, $S=2\prod_{p>2}(1-1/(p-1)^2)$, $H=SX/L^2$. In $E_j(a)$ there are j prime factors with multiplicity, all $>X^a$. Consider
$$
 F(m)=c_1 1_{E_1(a)}(m)+\xi_{2,q}1_{E_2(a)}(m)+
 \xi_{3,q,r'}1_{E_3(a)}(m),\qquad
 G(n)=1_{I'}(n)1_{\mathbb P}(n).
$$
Here q and $r'$ are the first two ordered prime factors where used. The bounded real coefficients can be chosen from all the actual outputs; $c_1$ is constant on primes. **The output G here is prime only.** Fix $0<\delta<1/12$, and put
$$
 \theta=5/6-\delta,\quad Q=X^{5/12-\delta},\quad
 Y_r=X^\theta/r^2,\qquad
 \mathfrak D_*=\bigcup_{r\le Q}\bigcup_{c\bmod r}^*
 \{\alpha:\|\alpha-c/r\|\le Y_r/X\}.
$$
With $\widehat F(\alpha)=\sum F(m)e(\alpha m)$,
$$
 \boxed{\displaystyle
 \frac1H\int_{\mathfrak D_*}
 \widehat F(\alpha)\overline{\widehat G(\alpha)}e(2\alpha)\,d\alpha
   =\frac{L}{X}\sum_{m\in I} F(m)+o(1).} \tag{1}
$$
For the prime input term this follows from [the common-zero proof](zero-window.md) on both sides: all inputs are units, $Y_r\ge X^\delta$ rather than $X^{1/12}$, so take $J>100/\delta$ in its kernel and explicit formula estimates. The principal coefficient on each side is 1. It remains to handle only the two adaptive product terms. The proof of (1) will allow large primes of m dividing r. We never assign a prime-axis zero estimate to adaptive coefficients.

## 2. Paying all but the sparse output spectrum

In each dyad $R\le r<2R$ let $Y=X^\theta/R^2$. Then $Y/4\le Y_r\le Y$ and $Y\ge X^\delta$. The arcs are disjoint within a dyad, and we assign overlaps across dyads to the smallest denominator, as in [zero-window (2)](zero-window.md). Smooth only the output prime interval as there. Since G is prime, every output is a unit. We record precisely the decomposition needed here.

At dyads with $R\le L^A$, for any sufficiently large fixed A, the previous argument §§3–4 pays the output's entire exterior $|X\xi|>L^{B_0}$ in squared norm $O(X L^{-80})$, with $B_0$ large and $\xi=\alpha-c/r$ in the arc. It uses only the G axis. Pair this with F by Parseval. On the polylogarithmic inner arcs return to sharp G and use [the adaptive SW proof, §2](../literature/adaptive-hybrid-arcs.md) with enlarged fixed log exponents. Its last ordered prime is untwisted by the selector. This gives the right side of (1). There are no cuts on the small-denominator arcs for large X.

At $R>L^A$ expand G on units using the primitive characters inducing each character modulo r. Up to a regular part of total squared norm $O(X L^{-80})$ on all assigned arcs, the transform is a sum of terms
$$
 \frac{\tau_r(\bar\chi_r)}{\varphi(r)}\chi_r(c)\,P_\chi(\xi),
 \qquad f\mid r .
 \tag{2}
$$
Here $\chi$ is primitive of conductor f, $\chi_r$ induced, $\tau_r(\psi)=\sum_{c\bmod r}^*\psi(c)e(c/r)$, and the primitive list per dyad has cardinal $\le L^C$ for some fixed C. The choice of conjugation in (2) comes from the expansion of $e(cn/r)$ against $\chi_r(n)$, with that factor inside $P_\chi$. Each remaining polynomial is of the form
$$
 P_\chi(\xi)= X\int_\mathbb R h_\chi(t)
       \int_0^\infty w(y)y^{-1-it}e(X\xi y)\,dy\,dt,\qquad
 |t|\le100Y,\quad \|h_\chi\|_1\le L^C.
 \tag{3}
$$
We can take $\|h_\chi\|_2\le L^C$ too; $w$ is the common smooth output cutoff on $[1,3]$, with derivatives of order j bounded by $O_j(L^{100j})$. Fixed dyad-box multiplicities may be incorporated as separate summands with the same f and absorbed in C.

To see this stronger sparse form, keep in [zero-window (4)–(6)](zero-window.md) only the windows $|t+\gamma|\le L^D$ for zeros above $\sigma_0$ and $|t|\le L^D$ for the pole. Take D large **after** the near-one cutoff, so the integrated tails of $(1+|t+\gamma|)^{-J}$ outside those windows are negligible even multiplied by the polylogarithmic number of these zeros and the fixed log losses from that proof. The list includes conductor one. On the remaining windows take $h_\chi=D_\chi(t)X^{-it}/(2\pi X)$ from that proof and set it to zero elsewhere. Its pointwise size is bounded since the prime dyad has size $O(X)$, giving both norms in (3). The argument in that proof continues to apply with $J>100/\delta$. Only C and absolute implicit constants increase. All other terms are absorbed by the stated regular-part estimate. In particular no bound on the number of all critical-strip zeros by a log power was used.

In what follows symbols $C_j$ denote fixed exponents depending on this decomposition, not on the lower dyad threshold A. By Plancherel or (3), $\int |P_\chi|^2d\xi\ll X L^{C_2}$. On $|X\xi|\asymp Y$, the second derivative in $\log y$ of the phase in (3) gives
$$
 |P_\chi(\xi)|\ll X L^{C_2}Y^{-1/2};
$$
the compact amplitude has bounded variation with fixed log-power loss. These facts allow two reductions before the arithmetic calculation:

* Restore complete arcs for (2). Only $O(r X^{\theta-1}L)$ numerators per r can be cut. For each selected character use the coefficient bound $\sqrt f/\varphi(r)$, and sum the squared cost over $r\asymp R,\ f\mid r$. The total for deleted pieces, including the sparse multiplicity by Cauchy, is $\ll X^\theta L^{C_3}$ per dyad. Pair with F by Parseval **within each dyad** and then sum the dyads. Thus the error is $o(H)$.
* Put $\varepsilon=L^{-B}$, where B is chosen much larger than $C_3,C_2,C$. Smooth $1_{[-1,1]}(X\xi/Y_r)$ from inside with transition width $\varepsilon$, calling the result $\eta(X\xi/Y_r)$. The discarded boundary has length $O(\varepsilon Y/X)$, where the displayed pointwise bound applies. Summing (2) in squared norm over r and c and the sparse list gives $\ll X\varepsilon L^{C_4}$ with $C_4$ independent of B, because $\sum_{r\asymp R,f\mid r}r f/\varphi(r)^2\ll L^2$. Cauchy and dyad disjointness again suffice. The full interior and the edges have not both been charged as main terms.

## 3. Integrating the additive offset without a loss of Y

For a fixed primitive character in the list, $t$ in (3), and $r=fv$, sum over c with the common smoothed cutoff. The arithmetic kernel on m is
$$
 C_{r,\chi}(m)=
 \frac{\overline{\tau_r(\bar\chi_r)}}{\varphi(r)}
 \sum_{c\bmod r}^*\overline{\chi_r(c)}e((m+2)c/r).
 \tag{4}
$$
It vanishes unless v is squarefree and $(v,f)=1$, by the imprimitive Gauss sum at frequency 1. In this case CRT gives
$$
 |C_{r,\chi}(m)|\le \frac{f}{\varphi(r)}(v,m+2).
 \tag{5}
$$
Indeed the factor modulo f costs $\sqrt f$ and the Ramanujan sum modulo v is bounded by $(v,m+2)$ since v is squarefree. This includes $f=1$.

Write $x=(m+2)/X$. Integration over $\xi$ in (3), after conjugating the G transform, gives the common weight
$$
 {\cal W}_{r,t}(x)=\int_{\mathbb R} \check\eta(z)\,
               w(x-z/Y_r)(x-z/Y_r)^{-1+it}\,dz ,
$$
with the integrand taken zero outside the support of w. This equals $(m/X)^{it}V_{r,t}(m/X)$ with
$$
 \|V_{r,t}\|_\infty+\operatorname{Var}_{[1,2]} V_{r,t}\ll L^{C_5}. \tag{6}
$$
For $s=m/X$, $y=s+2/X-z/Y_r$ on the support, the derivative of the relative phase is bounded by $|t||1/y-1/s|\ll 1+|z|$ since $|t|\le100Y$ and $Y\le4Y_r$. The derivative of $w(y)/y$ has only fixed log loss. Finally $\int(1+|z|)|\check\eta(z)|dz\ll L^{C_5}$ by three integrations by parts and the cutoff derivative bounds. Thus (6) adds no power of Y.

The goal for each fixed f and t is to bound the sum over the dyad of
$$
 \sum_m F(m)m^{it} V_{r,t}(m/X) C_{r,\chi}(m)
$$
up to an irrelevant phase $X^{-it}$. One may take absolute values **outside each modulus sum**. We next handle nonunits and then prove the required savings even for the bounded output-dependent selectors.

## 4. Nonunits of the adaptive input

For fixed f, first remove all m with $(m,f)>1$. There are $\ll X^{1-a} L$ such m in the support since every prime of m is $>X^a$. Summing (5) over $r=fv\asymp R$ costs at most $O(L^2\tau(m+2))$ per m, by expanding the gcd into divisors and summing reciprocals. For $(m,f)=1$ and $(m,v)>1$, choose a common prime $p>X^a$. Then $p\nmid m+2$ and for squarefree v
$$
 \sum_{\substack{v\le 2R/f\\p\mid v}}
 \frac{(v,m+2)}{v}\ll \frac{L\,\tau(m+2)}{p}.
$$
There are at most three choices of p per input. By (5), (6), and $\tau(m+2)=X^{o(1)}$, both removed costs are $O(X^{1-a+o(1)})$ per character and t. This is why output-prime support, but **not** input-unit support, is required in (2).

## 5. A fixed-modulus/variable-conductor large sieve

For any array on $m\asymp M$, fixed f and $K\ge1$,
$$
 \sum_{\psi\bmod f}\ \sum_{\substack{h\le2K\\(h,f)=1}}
 \sum_{\lambda\bmod h}^{*}
 \left|\sum_m a_m\psi(m)\lambda(m)\right|^2
 \ll (M+fK^2 L)\sum_m|a_m|^2. \tag{7}
$$
Indeed first use orthogonality in all $\psi$ modulo f. On each surviving residue class $m=b+fj$ apply the primitive-character Gauss expansion for $\lambda$ and then orthogonality over all characters modulo h. This bounds the h-sum by
$\sum_{c\bmod h}^*|\sum_j a_{b+fj}e(cfj/h)|^2$;
the harmless phase $e(cb/h)$ disappeared. Multiplication by f permutes the reduced c because $(h,f)=1$. The standard additive large sieve with spacing $1/(4K^2)$ and interval length $O(1+M/f)$ gives the result after multiplying by $\varphi(f)$ and summing classes. This proof works also when $f>M$. The elementary log-loss form [Vaughan p. 10](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=10) suffices.

On the units modulo r, expand (4) itself in multiplicative characters. For a character $\nu\bmod r$ its coefficient has magnitude
$$
 \le \frac{\sqrt f\,\sqrt{\operatorname{cond}(\nu)}
        \,3\sqrt{\operatorname{cond}(\nu\overline{\chi_r})}}{\varphi(r)^2}
 \ll \frac{L^2 h}{\sqrt f\,v^2} . \tag{8}
$$
Conjugations in the last product may equivalently be reversed without changing the bound. The first inequality follows by summing over m on the units first, then over c with the frequency 2. The second follows since the v-component of $\nu$ has conductor $h\mid v$ and $\chi_r$ is principal on v, so both conductors under the square roots are at most $fh$. The frequency-2 Gauss bound is at most **three times the square root of the conductor**, by the inclusion-exclusion argument of [R7 §4](../../round07/correlation/signed-arcs.md), not just $3\sqrt r$. This extra precision matters for small h.

## 6. Bilinear conclusion

Use dyadic axes $j,k$ for the two terms: $j=q,\ k=s$ for a pair, or $j=qr',\ k=s$ for a triple with $q\le r'\le s$. The first axis can carry the adaptive coefficient since the ordered factorization of j is unique. On a nonempty box the axis lengths $M,N$ satisfy $MN\asymp X$ and both $\gg X^a$. The order cut $q\le s$ or $r'\le s$ is separated by the exact finite Fourier expansion of [R8 literature §3](../literature/adaptive-hybrid-arcs.md). Each product interval, even a partial interval, is separated by the log-grid expansion of [R7 §4](../../round07/correlation/signed-arcs.md). A detail for (6): although $V_{r,t}$ may vary with r, the log-circle frequencies are **the same** for all endpoints and moduli. The coefficients of any partial interval have the common summable envelope $O(\min(1,1/|k'|)(1+|k'|/(20XL))^{-2})$ (use 1 at zero), so partial summation against $V_{r,t}$ increases the envelope by at most $O(L^{C_5})$. Take absolute values after this expansion, then use (7) on each fixed twist. Thus no unproved large sieve maximal in the choice of twist is needed.

Let $V=R/f\ge1/2$ and dyadically restrict $h\asymp K$ with $1\le K\le 2V$. Write $v=hg$. For fixed g there are at most $O(V/K)$ possible g values overall. In (8) the sum over all characters is now over arbitrary $\psi\bmod f$ and primitive $\lambda\bmod h$, restricting the axes also by $(jk,g)=1$. This last condition is put into the two arrays before the large sieve; the character product enforces the rest of $(jk,r)=1$. The absolute values permit enlargement to all admissible h in the dyad. By (7) and Cauchy, the sum for each g of the two absolute polynomial products is
$$
 \ll L^{C_6} X
 \sqrt{(1+fK^2/M)(1+fK^2/N)}.
$$
Multiplying by the coefficient cap and the number of g gives
$$
 \begin{aligned}
 &\ll L^{C_7} X\,\frac{K}{\sqrt f V^2}\frac{V}{K}
                  \sqrt{(1+fK^2/M)(1+fK^2/N)}\\
 &\ll L^{C_7} X\left(\frac1{\sqrt f V}
        +\frac1{\sqrt M}+\frac1{\sqrt N}+\frac{\sqrt f V}{\sqrt X}\right)\\
 &\ll L^{C_8} X\left(R^{-1/2}+X^{-a/2}+R X^{-1/2}\right).
 \end{aligned} \tag{9}
$$
The last line uses $f\le2R$ and $V=R/f$. Boxes, K dyads, Fourier costs, the L1 mass in (3), and all sparse characters cost only fixed log powers. Since $R\le X^{5/12-\delta}$ and the lower split A can be chosen larger than twice all the resulting log exponents plus 100, (9) gives $o(H)$ in total. The choices are ordered: fix $\delta$ and J, choose the near-one parameter for the regular error, the exceptional-window size and sparse cost C, then the edge smoothing exponent B and all resulting log costs, then A, and finally the polylogarithmic inner width exponent $B_0$ for the small denominators. This completes (1).

## 7. Consequence and boundary

Taking $c_1=0$, $a=7/40$ and the actual secant or plain selector of [R8 literature §4](../literature/adaptive-hybrid-arcs.md), the identical normalized discrepancy $D(\xi)$ is now given by the integral over $\mathfrak D_*^c$ up to $o(1)$. The sufficient bounds there are still .547 and 1.225 respectively; neither is proved. In particular the enlargement is not a second main term.

At scales $\rho=\log_X R$ and $\tau=\log_X\max(1,X|\alpha-c/r|)$ the controlled region reaches $\rho\le5/12-\delta,\ 2\rho+\tau\le5/6-\delta$, including denominators beyond $X^a$. The proof of (2) fails if one simply substitutes triple-prime G with prime factors below the moduli: that requires its own nonunit argument. The fixed-shift Gauss step pays the sparse list, not the entire dense zero spectrum at $2\rho+\tau\approx1$. As before the union has vanishing measure, and no inference about the missing integral follows from that fact alone.
