# R55 · Multiplier progressions beyond all fixed log powers, up to one exceptional family

**Status.** Paper argument using the modified transfer of [R52](../../round52/correlation/exceptional-rows.md), not an application of the printed Hughes theorem at these parameters. The new step is to sum the two character expansions *before* taking absolute values on the exceptional major arcs. On the part shared with the small multiplier, the additive phase disappears completely. This avoids losing a divisor product of the prescribed modulus.

## 1. Result

Let \(L_0=\log Z,\ \ell_0=\log L_0\), and suppose
\[
   v_0=\log(\log D/\ell_0)\to\infty,\qquad
   \log D=o(\sqrt{L_0}\,\ell_0),\qquad
   \log M_0'=o(v_0\ell_0),\quad M_0'\ge1 .                          \tag{1}
\]
Fix \(b,\beta,\tau,A\ge0\). In [moving-cover (2)](../../round52/correlation/moving-cover.md) replace the modulus bound on the **multiplier** by \(m\le M_0'\), excluding at most the family below. More explicitly, for every \(I\subset(D,2D]\) of length at least \(D L_0^{-b}\), and in every class modulo a retained m compatible with oddness, all but \(o(|I|/m)\) of the odd d in that class in I satisfy
\[
 \#\{q\text{ prime}:q\equiv r\bmod Q,\ U<dq\le V,\ dq+h\text{ prime}\}
 =\left(1+O(L_0^{-A})\right)\frac{\mathfrak S(dQ)}{\varphi(Q)}
               \int_{U/d}^{V/d}\frac{dt}{\log t\,\log(dt+h)} .       \tag{2}
\]
For each such d the assertion holds simultaneously for \(h=\pm2,\ Q\le L_0^\tau\), all residues with \((r,Q)=(dr+h,Q)=1\), and all intervals \((U,V]\subset(Z,2Z]\) of length at least \(Z L_0^{-\beta}\). The singular series is that of moving-cover. The count of exceptions is a bound *within each multiplier class*, uniform under (1) with prescribed rates of convergence. The q-progression moduli are still only of fixed log-power size. No conclusion for an individually specified d or for a common q between the signs is drawn.

At each Z either there is no excluded modulus, or there is **one** primitive real conductor f, greater eventually than \(L_0^B\) for every fixed B, for which we exclude
\[
                (f,m)> f^{2/3}.                                   \tag{3}
\]
This family is the same for all shifts, endpoints, classes and tests at Z. Its size up to any \(M\le M_0'\) is at most \(M\tau_{\rm div}(f)f^{-2/3}\), by covering with the multiples of divisors of f exceeding \(f^{2/3}\). Here \(\tau_{\rm div}\) counts divisors. Any two excluded moduli have gcd exceeding \(f^{1/3}\), since the lcm of their gcds with f divides f. Thus a pairwise coprime list loses at most one entry; among prime powers there is at most one excluded base prime. All moduli with \({\rm rad}(m)\le L_0^B\) for fixed B are retained, since an odd prime divides a primitive real conductor at most once and its 2-part is at most 8. These elementary assertions use the structure of characters of order at most two modulo prime powers. There is no assertion that the potentially excluded moduli have an incorrect main term.

For example when \(\log D=L_0^\rho\) with \(0<\rho\le1/2\) fixed, (1) allows \(M_0'=\exp(o(\ell_0^2))\), including powers of 2 up to that height with no exclusion.

## 2. Moving parameters and the needed profiles

We spell out the parameters so that our use of [mixed-offmajor](../../round52/lead/mixed-offmajor.md) at smaller slot counts is explicit. Work at \(Z\le x\le8Z,\ L=\log x,\ \ell=\log L\). With the fixed threshold \(M_0\) of exceptional-rows, distinct from \(M_0'\), set
\[
 H_{\rm base}=\sqrt{v_0}+\frac{\log(2D)}{\sqrt{L_0}}
                      +\frac{10\log(2M_0')}{\ell_0},\qquad
 H=B_1^{i-1} H_{\rm base},\qquad z=L_0^{2 M_0 H}.                  \tag{4}
\]
Here \(B_1>1\) and the finite number of cutoffs are fixed before the height limit. Then \(H\to\infty,\ H=o(v_0)\) and \(\log^2(2D)/(L\ell)=o(H)\). Indeed when \(\log D\ge L_0^{.49}\) one has \(v_0\asymp\ell_0\); below it the second summand in (4) is \(o(1)\). In particular \(H=o(\ell)\), \(z=D^{o(1)}\), and every active prime \(p>z\) exceeds \(L^{M_0 H}\) and is coprime to every modulus in the multiplier range.

For a given trial write \(d=u a\) with u the complete z-smooth part. Require
\[
   u\le L_0^H,\quad a\text{ squarefree},\quad
   .7v_0\le k=\sum m_j\le1.4v_0,\quad \sum m_j^2\le 8v_0 ,        \tag{5}
\]
where \(m_j\) are the full dyadic-log band counts above z as in moving-cover. Use the same good colorings, with \(0<V_i\le1\), \(P_0=\prod V_i^{-1}\le L^{200}\). Here \(W_*=\sum_i w(i)\le\log(2D)\) for the occupied starts. In particular \(W_*\le10^{-7}\sqrt{HL\ell}\), \(k\le\ell\) and \(\sum m_j^2\le6\ell\) eventually. For \(k\ge.2\ell\) the mixed estimate holds directly. If \(k<.2\ell\), (5) implies \(v_0<.286\ell\) and **all** band starts are below \(L^{.499}\), hence all lists have the large \(J_i\). In that proof \(k'=\lceil10^4t+10^9H\rceil\le .1k+o(k)\) since \(H=o(k)\). The tail of the geometric starts uses \(\max_jm_j=o(k)\) as before. The counts \(m_{\rm excited}\le200000t\), numbers of omission choices and sector and trace bounds in mixed-offmajor §§2–3 are unchanged: they use \(k\to\infty,\ k\le\ell\) and the displayed bounds on \(W_*,P_0\), not a lower proportional bound once the \(k'\) openings are available. The arithmetic estimate (2) of exceptional-rows is therefore valid throughout (5).

Use one common possible exceptional character for \(Z\le x\le8Z\). In [exceptional-rows §2](../../round52/correlation/exceptional-rows.md) take instead \(Q_*=\exp(2\ell_0^3), T_*=\exp(3\ell_0^3)\), strip parameter \(\delta=L_0^{-4/5}\) and Perron height \(\exp(\ell_0^3)\). The proof gives the same bound (3) there with \(\ell_0\) in its exponent: the inequalities \(\log Q_*+L^{2/3}\ell^{1/3}=o(1/\delta)\) and \(H\ell=o(\ell_0^3)\) suffice. This is the source of f in (3) here, and we use the same ineffective lower bound. The constants of [Hughes v1, §8](https://arxiv.org/html/2612.15815v1#S8) are used only through the modified proof of exceptional-rows.

## 3. The extra restriction on the short factor

Fix a retained modulus, combining parity so that the actual class is \(d\equiv a_0\bmod M\), \(M=[2,m]\), \(a_0\) odd. Put
\[
         g=(a_0,M),\qquad M'=M/g,\qquad f_0=f/(f,M).
\]
When f exists \(f_0\ge f^{1/3}/2\). As \((a,M)=1\), the allowed u are of the form \(u=g v\), \((v,M')=1\), with \(a\equiv (a_0/g)\bar v\bmod M'\). This applies even to nonreduced classes and to classes with a prescribed intermediate valuation at some prime. There is no assumption that \((g,M')=1\).

In exceptional-rows (1) use the same families at a single trial, and restrict \(\xi_u(a)\) by this class; let it still be arbitrary within that class. We claim that the bound can be taken to be
\[
                    \ll_P \frac{x}{M}L^{-P}                         \tag{6}
\]
for every fixed \(P>0\). The Type I, mixed off-major, discarded tails and nonresonant errors of that argument are already strong enough because \(M\le L^{H/10}\). They require no expansion of a weight on a. If f is absent there is nothing to prove further.

To analyze double resonance we use the notation of exceptional-rows §§3–5, but call the major denominator l (instead of q), the numerator j, and a typical short product b; \(Y_s\) denotes its dyadic size there. These labels are local to the major calculation. Thus \(l\ll L^{4000H}\), \((j,l)=1\), and \(\nu=-h=\pm2\). Both long coefficients are supported on integers rough above \([u,l]\). On the first factor of (8.13) keep the averaged \(\chi\bmod u\) and Fourier \(\psi\bmod l\) restricted to
\(\eta=\chi\psi\) induced from the exceptional \(\chi_*\). For fixed \(u,l\) the long polynomials now depend only on \(\chi_*\), and all frequency restrictions are the same, so these terms can be combined **before** taking absolute values. The second factor has the conjugate identity with independent summation indices. In particular the congruence \(u\mid n\) must still have been imposed on **both** sides of the quadratic form as in exceptional-rows (4).

Put \(l_1=[u,l]\). If \(f\nmid l_1\) the sum is empty. Otherwise the rational multiplier on a short term b, including \(\mathrm e(j\nu b/l)\) and the factor \(1/\varphi(u)\), is exactly
\[
  C_l(j,b)=\frac1{\varphi(l_1)}
          \sum_{\substack{x'\bmod l_1\\ (x',l_1)=1\\x'\equiv-\nu\bmod u}}
               \overline{\chi_*(x')}\,
                    \mathrm e\!\left(\frac{jb(x'+\nu)}{l}\right).  \tag{7}
\]
Indeed on the units modulo \(l_1\) take the \(\chi_*\) Fourier coefficient of the product
\(1_{x'\equiv-\nu(u)}\mathrm e(jb(x'+\nu)/l)\). The two expansions in exceptional-rows §3 give precisely the allowed \((\chi,\psi)\) pairs and their weights. The fact that \(x'\) ranges over units is essential. We never replace the oscillatory factor involving \(\nu\) by its absolute value before this step.

## 4. Local evaluation and the new numerator bound

Write \(r_1=f/(f,u)\), which is coprime to u since u is odd and the odd part of f is squarefree. By CRT, (7) is zero unless
\[
       l=d_1 r_1 s,\quad d_1\mid u,\quad (s,uf)=1,\quad
       s\ {\rm squarefree}.                                        \tag{8}
\]
Indeed for \(p^a\Vert u\), \(x'\) is fixed to \(-\nu\bmod p^a\), a unit; the local exceptional character is already fixed there. If \(p^{a+1}\mid l\), summing the remaining lifts of \(x'\) gives zero, since \(jb\) is a unit. Otherwise \(x'+\nu\) removes that entire local phase. At primes not dividing u the primitive Gauss sum at the exact conductor power has modulus the square root of that power, and any higher power gives zero because the additive frequency is a unit. With trivial local conductor the sum is the unit-frequency Ramanujan sum, zero above the first power and \(-1\) at it. This includes 2 even though \(\nu\) is even: the coefficient of \(x'\) itself is still a unit at 2.

More precisely, with \(r'=r_1s\), for (8) the multiplier equals
\[
 \frac{\sqrt{r_1}}{\varphi(u)\varphi(r_1)\varphi(s)}
    c_{u,l}\,\chi_{r_1}(jb)
           \mathrm e\!\left(\frac{j b\nu\,\overline{d_1}}{r'}\right),\tag{9}
\]
where \(|c_{u,l}|=1\) depends on neither j nor b and \(\chi_{r_1}\) is the product of the primitive components of \(\chi_*\) outside u. For \(r'=1\) the phase is 1. In particular the denominator in the remaining additive phase is \(r'\), **not l**. This removes a potentially large factor when g and \(M'\) share primes.

Discard the scalar and the character of j in (9) for now. What remains on the short polynomial is the character of b and the reduced additive phase multiplied by the original bounded coefficients. For either factor of the major kernel, at its fixed real frequencies, let \(\mathcal B_j\) denote this modified polynomial with normalization \(P_0/Y_s\). Its b support is confined to a single class modulo \(M'\). Additive orthogonality gives
\[
 \begin{split}
 \sum_{j\bmod l}^{*}|\mathcal B_j|^2
 &\ll \frac{P_0^2 d_1 r'}{Y_s^2}\,
   \#\{b,b'\asymp Y_s:\ b,b'\text{ in that class},\
                                    r'\mid\nu(b-b')\}\\
 &\ll P_0^2 d_1\,\frac{(r',M')}{M'^2}.                              \tag{10}
 \end{split}
\]
In fact each reduced numerator modulo \(r'\) occurs at most \(d_1\) times, after which enlarge the square sum to all residues. There are \(O(Y_s/M')\) choices of b and \(O(Y_s/[M',r'/(r',2)])\) for its mate; \(M' r'\ll L^{(4001+o(1))H}\ll Y_s\) since \(Y_s\ge(L^{M_0H})^k/4\). This proves (10) with an absolute factor for 2. It remains valid with arbitrary arc indicators by restriction of the square sum, including arcs that depend on j.

## 5. Summing first the major denominators, then u

The long factors in (7) do not depend on j. Use the integrable kernel bound (6) of exceptional-rows and Cauchy over numerators as in its §5, now with (9) and (10). The long-pair \(L^2\) bounds cost \(O(L^7)\) after Cauchy in the frequency t. For the normalized quadratic form of exceptional-rows (4) the part with both terms resonant is at most
\[
 \begin{split}
 \frac{|\mathcal Q_u^{\rm res}|}{XY_s}
 &\ll \frac{L^7 P_0^2}{\varphi(u)^2 M'^2}
       \frac{r_1}{\varphi(r_1)^2}
          \sum_{d_1\mid u}d_1
          \sum_{s\ {\rm squarefree}}\frac{(r_1s,M')}{\varphi(s)^2}\\
 &\ll \frac{L^{C_1}}{u M'^2}\frac{(r_1,M')}{r_1}.                  \tag{11}
 \end{split}
\]
Here \(X\asymp x\) as in that note, and \(C_1\) is absolute. Indeed \(\sum_{d_1\mid u}d_1\le u^2/\varphi(u)\) and
\[
   \sum_{s\ {\rm squarefree}}\frac{(s,M')}{\varphi(s)^2}
      =\prod_{p}\left(1+\frac{(p,M')}{(p-1)^2}\right)
      \ll (M'/\varphi(M'))^{O(1)} .
\]
All the totient ratios are \(O(1+\ell)\) here. No growing divisor count in the prescribed modulus is used. The \(d_1\) sum is harmless specifically because (10) gained the reduced denominator rather than paying \((d_1r',M')\).

Finally
\[
     \frac{(r_1,M')}{r_1}=\frac{(f,uM')}{f}
          =\frac{(f,vM)}{f}=\frac{(f_0,v)}{f_0}.
\]
Thus the outer Cauchy of exceptional-rows (4), including its \(1/u\), gives per u on this part
\[
 \ll \frac{xL^{C_1}}{u M'}\sqrt{\frac{(f_0,v)}{f_0}}
      =\frac{xL^{C_1}}{M v}\sqrt{\frac{(f_0,v)}{f_0}}.
\]
After dropping \((v,M')=1\) for the upper bound, the v sum costs
\[
 \sum_{v\le L^H}\frac1v\sqrt{\frac{(f_0,v)}{f_0}}
      \le\frac{1+H\ell}{\sqrt{f_0}}\sum_{a'\mid f_0}\frac1{\sqrt{a'}}
      \ll \ell^2 f_0^{-1/2+o(1)} .
\]
Since \(f_0\ge f^{1/3}/2\), this pays every fixed power of L for retained moduli, also the fixed dyadic and Perron prices. This proves (6).

## 6. From the analytic estimate to (2)

The conditional coverage proof in moving-cover §2 works with (4)–(5). For precision:

* The modulus \(M\le2M_0'=D^{o(1)}\) and \(M\le L_0^{H/10}\). In the geometric model the forced small factor g thus costs \(\log g\le H\ell_0/10\). The total variation argument using the last finite cutoff works because \(\log z=O(H\ell_0)=o(\log D)\): for each \(u\le\sqrt D\) the main lower scale is \(|I|/(u M'\log z)\ge D^{1/2-o(1)}\). As in moving-cover, the chance of meeting the small-part allowance at some trial tends to at least \(1-\epsilon\) for any prescribed \(\epsilon>0\) and a suitable **fixed finite** number of trials and fixed \(B_1\).
* At every such trial the expectation of the truncated large-prime count is \(v_0-\log(2M_0H)+O(1)=(1+o(1))v_0\). The first four divisibility moments still have the uniform \(D^{-.8+o(1)}\) relative error on each squarefree monomial. Thus \(k\) is in the indicated range, and the truncated sum of squared occupancies is \(\le3v_0\), outside proportion \(o(1)\). After at most twenty larger factors this gives \(\sum m_j^2\le6v_0+800\le8v_0\) eventually. Repeated primes above z have probability \(o(1)\). The number of bands is at most \(.74\ell_0\); the same \(O(L_0^{2.21})\) profile and coloring loss of moving-cover applies.
* For each trial use (6) with the phases of the selected class, aggregated in u before removing the coloring. Thus in that class the sum of the absolute errors at a given height and q test is \(\ll_P Z L_0^{-P}/M\) for every fixed P. The model is evaluated for each d separately as in moving-cover (5). Only the q modulus Q, not the multiplier modulus M, enters the BV moduli in that step. The model errors total \(\ll_P Z L_0^{-P}/M\) since there are \(O(D/M)\) eligible d. Endpoints and proper powers also fit: the latter \(O(\sqrt Z L_0^2)\) bound is negligible even without a \(1/M\) gain because \(M=Z^{o(1)}\).
* Hence the same fixed grid, sign, q-progression and interpolation argument of moving-cover §4 gives, within the entire multiplier class at one cutoff, an excluded count \(O((D/M)L_0^{-b-5})\) by choosing P sufficiently large. This is \(o(|I|/M)\). Sum the exclusions over the finite trial list and then let \(\epsilon\downarrow0\) after the upper limit in Z. No union bound over all m or all multiplier residues is being taken.

This completes (2). The family of moduli in (3) was removed to suppress the possible exceptional zero, not by asserting a Siegel–Walfisz estimate at the new modulus height. No result for that family is supplied here.
