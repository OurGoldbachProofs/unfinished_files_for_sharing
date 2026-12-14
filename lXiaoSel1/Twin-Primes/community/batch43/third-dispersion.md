# One three-mark correction and its remaining true-prime dispersion

**Local result and one open test.** In the original B37 box I we single out one genuine third-tag term of [B41's wide correction](../batch41/union.md). We prove its full mixed term with the short divisor sum, and the short-modulus part with a **true prime on the second quotient**. The latter does not cover the whole true-prime term. Its one remaining signed AP error is enough to control the effect of removing this three-tag component from the original upper-bound condition. We do not infer cancellation of the entire wide-band or the unmarked double-long term.

## 1. One marked block, with the other leg unchanged

Use \(L=\log X,\ H=\mathfrak S_2X/L^2,\ D=X^{.165}\) and the original box-I primes \(p,p'\in(X^{.15},X^{.16}],\ r,r'\in(X^{.015},X^{.02}]\). On the first and second rows, respectively,
\[
 X<pq=rs-2\le2X,\qquad X<p'q'=r's-2\le2X .
\]
Both share the same ordinary integer \(s\) with \((s,6)=1\). Use B37's weights \(\omega_{pr}\omega_{p'r'}s\), ordering and star \(p\ne p',\,s(r-r')^2>X\). All forms \(\mathcal C\) and restored Gram norms \(\|\cdot\|_s\) are on the **full** B37 box. Put \(P=1_{\mathbb P}\), \(T=T_D\), \(B=\Lambda/\log-T_D\) as in [B40](../batch40/wide-mark.md). Let \(B_0\) be the B41 completely unmarked part and \(Z\) the remaining long-product correction (either before or after the payment in [B42](../batch42/pair-payment.md)); in the restored norm \(B-B_0-Z\) is \(O_A(XL^{-A})\) for every fixed \(A\).

The marker \(W_3\) below is supported only on the first-label cell \(\mathcal K\):
\[
        X^{.15}<p\le X^{.151},\qquad X^{.015}<r\le X^{.016}.
\]
The second labels are unrestricted within the original box. A shared row forces \(r'\asymp r\), in particular \(r'=O(X^{.016})\) in this calculation. Take three disjoint true-prime bands \(\mathcal V_1,\mathcal V_2,\mathcal V_3\) with exponents
\[
         (.079,.0794],\quad (.0796,.080],\quad (.0835,.084].
\]
Let \(\mathcal F\) be the products \(f=v_1v_2v_3\) with \(v_i\in\mathcal V_i\). Write \(f_S=\prod_{i\in S}v_i,\ f_\varnothing=1\). The exponent range of \(f\) is \((.2421,.2434]\); each pair is below \(D\) and the triple is above it. Set
\[
                W_3(q)=1_{\mathcal K}(p,r)\, B(q)\sum_{f\in\mathcal F}1_{f\mid q}.
\]
It is an actual component of \(Z\), since its coefficient there is \(-\mu(f)=+1\). Under B42's [M6 identity](../batch42/pair-payment.md#4-what-m6-does-and-where-it-no-longer-pays-the-exact-counts), \(\mathcal V_1,\mathcal V_2\) are both in the lower band and \(\mathcal V_3\) in the other band. Each such triple occurs twice at the first new (single-exclusion) term of M6. Here we count it **once** as a component of \(Z\), not twice as a change to the exact two-colour indicator.

Write \(\mathcal M_{\rm all}\) for [B37 (3)](../batch37/window.md) and \(\mathcal M_\circ\) for that same model with only the first label restricted to \(\mathcal K\). The latter is still of order \(X^2/L^3\): it is bounded by the full nonnegative sum, and its lower bound follows by taking both legs inside the fixed positive-width cell, with disjoint interior label subintervals and \(r\equiv r'\bmod3\), as in B37 §4. Define the **exact** scale
\[
 \xi_3=\sum_{f\in\mathcal F}\prod_{v\mid f}(v-2)^{-1},\qquad
 \mathcal M_3=\xi_3\,\mathcal M_\circ .
\]
By Mertens, \(\xi_3\to \log(794/790)\log(800/796)\log(840/835)>0\).

## 2. Split after the least common multiple, not before it

On \(f\mid q\), \(\Lambda(q)=0\) exactly. In \(T_D(q)\) write every squarefree \(d\mid q,\ d\le D\) as \(d=f_S e\) with \((e,f)=1\). Then \(e\le D/f_S,\ |S|\le2\). Define
\[
 \kappa_f(q,e)=
 \sum_{\substack{S\subseteq\{1,2,3\}\\ f_S e\le D}}
   \mu(f_S)\,\frac{\log(q/(f_S e))}{\log q}.
\]
Thus
\[
 W_3(q)=-1_{\mathcal K}
     \sum_{f\in\mathcal F}1_{f\mid q}
        \sum_{\substack{e\le D,\ (e,f)=1\\ e\mid q}}\mu(e)\kappa_f(q,e).
                                                                  \tag{1}
\]
Importantly the combined congruence is \(fe\mid q\), not \(f f_S e\mid q\). All \(|S|=2\) terms have \(e\le X^{.165-(.079+.0796)}=X^{.0064}\). Let \(E_0=X^{.009}\) and use \(W_3^{\rm short}\) for (1) restricted to \(e\le E_0\).

When the second quotient \(q'\) is prime, use it as the true counting variable, set \(\Delta=r-r'\), and impose
\[
  rp' q'\equiv -2\Delta \pmod{p r' f e}.
\]
The original \((s,6)=1\) gives at most one usable reduced class \(a\bmod m\), with \(m=[6,p r' f e]_{\rm lcm}\). A prime \(q'\gg X^{.84}\) cannot lie in a nonunit class, because \(m\ll X^{.151+.016+.2434+.165}<q'\). A factor \(r\) or \(p'\) in \(e\) is incompatible (it divides the slope but not the right side); \(p\) or \(r'\) in \(e\) only lifts its modulus. The usual log factors and the real interval for \(q'\) come from the two original row inequalities and the star gap. The weight \(s\,\kappa_f(q,e)\), in the real \(q'\) variable, has sup plus variation \(O(X/R_0)\) when \(r,r'\asymp R_0\). All this is still true on \(e>E_0\); that part will not be estimated by BV.

For \(e\le E_0\), the largest exponent of \(m\) is
\[
                    .151+.016+.2434+.009=.4194<.42.            \tag{2}
\]
Use maximal prime-counting BV. In dyads fix \(p',r\) and sum the errors for \(p,r',f,e\). The modulus uniquely locates the p-, r'- and the three tag-primes by their separated ranges, since \(e\le X^{.009}<r'\). Removing \([6,\cdot]\) costs at most four choices of \(e\); the number of \(S\)'s is bounded. Thus the total of weighted errors over all labels is \(O_A(X^2L^{-A})\): at fixed \(p',r\) use the BV error \(O_A((X/P'_0)L^{-A})\), multiply by \(X/R_0\), the \(O(P'_0 R_0)\) free choices and log-power dyad factors. This estimate keeps \(q'\) genuinely prime, without simultaneously asking that \(q\) be a prime.

**Exact short main.** With \(q'\) prime, the B37 local factors on \(e\) are those of B37 §2 with the two labels interchanged, except that \(e\) is coprime to \(f\). In particular \(g_2=0\); \(g_3=1_{3\nmid\Delta}\) because \(r's\equiv1\bmod3\) on the admissible class; at \(r,p'\) the local factor is zero, at \(p,r'\) it is \(1/\ell\), and away from these it is \(1_{\ell\nmid\Delta}/(\ell-1)\). A forced \(v\mid f\) lies outside the label primes and \(\Delta\), with \(q'\) a unit there. Forcing it costs \(1/(v-1)\); excluding it from \(e\) replaces \(1-1/(v-1)\) by 1 in the corresponding numerator of the Möbius main coefficient. The combined factor is \(1/(v-2)\). Thus the base model is exactly \(\mathcal M_3\), prior to the sign of (1). For each \(|S|\le2\), the one-variable sum over \(e\) ends at \(\min(E_0,D/f_S)\ge X^{.001}\) and has the weight \(\log(q/(f_S e))\). Extract \(\mu(n)/n\) as in B37 (5), with Rankin exponent \(1/8\), cutting the correction indices at \(X^{.0005}\). This leaves length at least \(X^{.0005}\) in the inner Möbius-PNT sum; terms from excluding \(v\mid f\) have bounded local weighted norm. The main coefficient is independent of the surviving cutoff and \(f_S\). Since \(\sum_{|S|\le2}\mu(f_S)=1-3+3=1\),
\[
           \mathcal C(W_3^{\rm short},P)=-\mathcal M_3+O_A(X^2L^{-A}).
                                                                 \tag{3}
\]
This is a signed cross estimate at the actual shared \(s\) and true second prime, not a signed one-row mean. The full length model for \(e>E_0\) is \(O_A(X^2L^{-A})\), by subtracting the two Möbius sums with cutoffs \(D/f_S\) and \(E_0\); only \(|S|\le1\) can occur. This last computation refers to the *residue-density model*, not the error in using it.

## 3. An unconditional mixed term with the full \(T_D\)

In \(\mathcal C(W_3,T_D)\) both divisor variables are ordinary CRT counts, so no true prime is replaced by a heuristic. Expand (1) on the first leg and \(T_D\) on the second. At fixed labels, subsets, \(f,e\) and second divisor, a progression has endpoint cost \(O(X/R_0)\). Summing those costs on the directed box uses at most
\[
           X^{\,1+.151+.16+.016+.2434+2(.165)+o(1)}
                         =X^{1.9004+o(1)}.
\]
Here \(f\) appears only **once**, not on both legs. The ordinary unforced \(s\)-class has density \(1/(3pp')\). Conditioning on \(f\mid q\) costs \(1/f\) relative to that class; at \(v\mid f\) the other quotient cannot have \(v\mid q'\), since \(v>|\Delta|\). The first divisor \(e\) also excludes \(v\) by construction. At this prime the conditional two-variable local polynomial for the two remaining divisor factors is therefore \(1\), replacing the factor \(1-z_1/v-z_2/v\) of the unforced model. After extracting \(\mu(n)/n\) on both coordinates and evaluating at 1, the relative factor with \(1/v\) is again \(1/(v-2)\).

At other primes use B37's two-variable factors. No large forced-coordinate penalty remains, because the tags in the two divisor indices have already been split off in \(f_S\). The weighted convolution tails, cut at \(X^{.0005}\), are power-small, and the available lengths are \(D/f_S\ge X^{.001}\) and \(D\) on the two sides. Use the same Möbius-PNT calculation while retaining the true logarithms and the exact \(s\)-interval. As before \(1-3+3=1\), so
\[
          \mathcal C(W_3,T_D)=-\mathcal M_3+O_A(X^2L^{-A}).       \tag{4}
\]
By [B37 §3](../batch37/window.md), \(\|T_D\|_s^2=\mathcal M_{\rm all}+O_A(X^2L^{-A})\) for this \(D\), including the restoration by the ordinary divisor bound. Applying Cauchy to (4) in the restored form, then reimposing the star, gives the useful unconditional lower bound
\[
                  \mathcal C(W_3,W_3)\ge
        \frac{\mathcal M_3^2}{\mathcal M_{\rm all}}-O_A(X^2L^{-A})
                         \gg LH^2 .                            \tag{5}
\]
In particular this three-tag term does not have the negligible norm of the two-tag payment in B42. Directly trying to replicate that two-sided short-short proof would already lose the endpoint margin: even with both legs in \(\mathcal K\), \(1+.302+.016+2(.165+.2434)=2.1348>2\).

## 4. The only remaining error and a one-sided sufficient target

For each compatible \(p,r,p',r',f,e\) of §2, let \(I\) be the actual real \(q'\)-interval including the star gap, \(m,a\) its modulus and reduced class, and write \(\psi(u)=s(u)\kappa_f(q(u),e)\) for its true weight (with \(s(u)=(p'u+2)/r'\) and \(q(u)=(rs(u)-2)/p\)). Set the error to zero on incompatible terms and define
\[
 \begin{split}
 \mathfrak D_X={}&
 \sum_{\substack{(p,r)\in\mathcal K\\p',r'\ {\rm in\ box}}}
 \omega_{pr}\omega_{p'r'}
 \sum_{f\in\mathcal F}\sum_{\substack{E_0<e\le D\\(e,f)=1}}
 \mu(e)\left(
   \sum_{\substack{q'\in I\cap(a\bmod m)\\q'\ {\rm prime}}}\psi(q')
     -\frac1{\phi(m)}\int_I\frac{\psi(u)\,du}{\log u}
           \right).
 \end{split}                                                     \tag{6}
\]
All row restrictions are as before, in particular \(p\ne p'\); the term vanishes when \(I\) is empty. This is one signed projection on the given AP errors, with the zero- and one-overlap weights combined in \(\kappa_f\). No new independent label weight is allowed on \(q'\). By (3) and the zero main on the remainder,
\(\mathcal C(W_3,P)=-\mathcal M_3-\mathfrak D_X+O_A(X^2L^{-A})\).
Replacing \(P\) by \(\Lambda/\log\) costs a power: proper prime powers on the second row can be counted by choosing \(p',q'\), then \(O(1)\) choices of \(r'\), with \(s\#\{\text{partners at }s\}\ll X\). Subtract (4). This gives
\[
                       \mathcal C(W_3,B)=-\mathfrak D_X+O_A(X^2L^{-A}).
\]
Let \(\mathcal Q(Y)=\mathcal C(Y,Y)+2\mathcal C(Y,B_0)\). Cauchy with the already negligible \(B-B_0-Z\) yields
\[
       \mathcal Q(Z)-\mathcal Q(Z-W_3)
             =-2\mathfrak D_X-\mathcal C(W_3,W_3)+O_A(X^2L^{-A}). \tag{7}
\]
Thus one explicit sufficient target for the **original upper-bound problem** is
\[
       \liminf_{X\to\infty}
       \frac{\mathfrak D_X+\mathcal M_3^2/(2\mathcal M_{\rm all})}{H^2}
                           \ \ge 0 .                           \tag{8}
\]
The exact non-increase criterion is the same with \(\mathcal C(W_3,W_3)/2\) instead of the explicit lower price. In particular \(\mathfrak D_X=o(H^2)\) would more than suffice, with a negative credit in (7) of order \(LH^2\). None of these one-sided estimates on (6) is claimed. A bound for \(\sum|\cdot|\) of its many AP errors, or uniform estimates for arbitrary second legs, would be stronger than (8).

**First uncovered moduli.** In the worst cell the ordinary BV bound would require
\[
             .151+.016+.2434+\log_X e < (1-.16)/2=.42,
          \quad\text{so}\quad \log_X e<.0096 .
\]
The short proof takes .009 with a margin. For a nonempty parameter example take \(p,p'\) near exponents .1509 and .1598, \(r,r'\) both at exponent .0159 in separated comparable subintervals, and tags at .0793,.0799,.0839, with sum .2431. Take \(e\) a prime near exponent .0105 not dividing \(\Delta\). This gives modulus exponent \(.1509+.0159+.2431+.0105=.4204\), above the square-root exponent .4201 on the **actual** \(q'\)-length. All tag and slope primes are distinct; all classes remain units once the one mod-3 class is chosen. One may take \(r'/r\) near 1.1, so the two \(n\)-intervals overlap and the star gap holds there for large X. At this \(e\) all one-overlap terms really occur, no two-overlap term occurs, and the combined coefficient is \((-2\log(q/e)+\log f)/\log q\ne0\). There is no formal disappearance of this excess-modulus portion because of summing over \(S\). This is a failed **applicability inequality**, not a disproof of a stronger signed distribution theorem.

The companion [third_check.py](third_check.py) checks these exponent inequalities, the local \((v-2)^{-1}\) on both calculations, the sign/overlap split, and the aggregate identity. It does not simulate (6) or estimate its sign.
