# R13b | A sharply truncated primitive-conductor Euler test for gap two

**Status.** Paper deduction only. This uses [Hughes v1, Theorem 12, second inequality](https://arxiv.org/html/2612.15815v1#S1) as a separate preprint input, **not** the OAI Lean results or an independent validation of that preprint. Other inputs are the classical ones in [Turán window §§1–4](turan-window.md) and [Möbius BV](../../round11/lead/paper-only-hughes-strips.md). No GRH required. This changes the unknown **primitive** sum, rather than deleting large imprimitive moduli k only. It remains a reduction and does not determine its sign.

## 1. Result

Keep \(D=2,\ L=\log N,\ Y=N+2,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ j=\lfloor L/\log L\rfloor\), and
\[
 K(z)=\frac{N^z-N^{z/100}}{z(1+z/L)^{j+1}},\quad
 U_f=\sum_{\psi\bmod f}^{*}\bar\psi(-2)\sum_{\rho(\psi)} K(\rho),\quad V_d=\sum_{f\mid d}U_f .
\]
The inner sum uses nontrivial zeros with multiplicities. Denote by b the inverse Mellin weight of K. Take any **fixed** \(0<a<1/2\), put \(P=\exp(L^a)\), \(F=Y/P\), and sum over odd squarefree f. Then
\[
 L^2\pi_2(N)= S\left[N-\sum_{f\le F}
        \frac{\mu(f)}{\prod_{p\mid f}(p-2)}U_f \right]+o(N).         \tag{1}
\]
One may simultaneously impose the restrictions of [Turán window (4)–(5)](turan-window.md):
\[
 \sqrt N/L^B<f\le Y/P,\qquad .37<\Re\rho<.74,\qquad
 |\Im\rho|\le L^{7/4},\qquad {\rm ord}(\psi)>L/(5\log L).
\]
Here B is a sufficiently large fixed constant. The optional G₀ variant there is separate. **Reason:** the new coefficients are \(\ll(\log L)^2/f\), by splitting primes at L and applying Mertens, so all the conductor, height, density and order bounds there apply. Small primitive groups are removed before individual zero cuts. E.g. \(f=15\) has coefficient \(+1/3\) inside the brackets, while \(f=3\) has \(-1\). The small examples illustrate normalization, not the growing lower cutoff. A proof that the resulting real signed sum is \(\le(1-\eta)N\) for a fixed positive margin remains missing.

## 2. Why the Euler coefficients give the right arithmetic main term

For odd d put
\[
 C_d=S\prod_{p\mid d}\frac{p-1}{p-2},\qquad
 g(s)=\mu^2(s)\prod_{p\mid s}(p-2)^{-1}\quad(s\ {\rm odd}),\qquad g(s)=0\quad(s\ {\rm even}).
\]
Thus \(C_d\ll\log L\) for \(d\le Y\): primes through L give \(O(\log L)\) and larger divisors have bounded reciprocal sum. Write
\[
 J(d)=C_d\sum_{\substack{s\le F/d\\(s,2d)=1}}g(s),\qquad J(d)=0\ (d>F).
\]
Möbius inversion \(U_f=\sum_{d\mid f}\mu(f/d)V_d\) gives the exact equality
\[
 S\sum_{f\le F}\frac{\mu(f)}{\prod_{p\mid f}(p-2)}U_f
       =\sum_{d\le F,\ d\ {\rm odd}}\frac{\mu(d)J(d)}{\varphi(d)}V_d .
\]
By the termwise error estimate of [Turán window §3](turan-window.md),
\[
 V_d=K(1)-\varphi(d)\sum_{n\equiv -2\bmod d}\Lambda(n)b(n)+\mathcal R_d,\qquad
 \sum_{d\le Y,\ d\ {\rm odd\ squarefree}}|\mathcal R_d|/d=o(NL^{-A})
\]
for every fixed A. The total coefficient on \(K(1)\) is **exactly S**, since the constant function \(V_d=1\) in the inversion leaves only \(f=1\). Also \(J(d)\ll L\log L\) by its Euler majorant. Thus it suffices to identify the arithmetic sum with \(L^2\pi_2(N)+o(N)\).

For \(d\le Y/P^2\), uniformly,
\[
 J(d)=\log(Y/d)-\log P+\gamma_{\rm E}+\log 2
                 +\sum_{p\mid d}\frac{\log p}{p-1}+O_A(L^{-A}).   \tag{2}
\]
Indeed the Dirichlet series of \(g(s)1_{(s,2d)=1}\) at z is \(\zeta(1+z)H_d(z)\), with
\[
 H_d(z)=\prod_{p\mid 2d}(1-p^{-1-z})
         \prod_{p\nmid2d}(1-p^{-1-z})(1+p^{-z}/(p-2)).
\]
Here \(H_d(0)=1/C_d\), and \(H'_d(0)/H_d(0)=\sum_{p\mid2d}\log p/(p-1)\) since the other logarithmic derivatives cancel prime by prime. For \(\delta=a/2\), the coefficients \(h_d(u)\) of H have
\(\sum |h_d(u)|u^\delta\ll_\delta\exp(O_\delta(L^\delta))\).
Indeed the factors off 2d have summable \(O(p^{-2+2\delta})\) nonconstant absolute mass, and \(\sum_{p\mid2d}p^{-1+\delta}\ll_\delta L^\delta\) by splitting at L. Convolve with \(1/v\) up to \(x=F/d\ge P\). Replacing each harmonic sum by \(\log(x/u)+\gamma_{\rm E}\) and extending u to infinity costs
\(\ll_\delta x^{-\delta/2}\exp(O_\delta(L^\delta))\)
by the moment bound, even allowing a logarithm in the extension. This proves (2).

Call the displayed main expression of (2) \(J_*(d)\), continued to all odd \(d\le Y\). For odd \(m=n+2>1\), completing all divisors gives
\[
 \sum_{d\mid m}\mu(d)J_*(d)
   =\Lambda(m)-1_{m=p^j,\ j\ge1}\frac{\log p}{p-1}.
\]
This follows by inclusion–exclusion on all prime divisors except p. The last term costs \(O(L^3)\) against \(\Lambda(n)b(n)\) by summing over prime powers. The even n supported by \(\Lambda(n)\) cost \(N^{o(1)}\) by the divisor bound. Hence by [Turán window §2](turan-window.md) the completed sum is \(L^2\pi_2(N)+o(N)\); the uniform errors in (2) are harmless by the divisor first moment. We must still pay, on odd m,
\[
 R(m)=\sum_{\substack{d\mid m\\d>Y/P^2}}\mu(d)[J(d)-J_*(d)],\qquad
              \sum_n\Lambda(n)b(n)R(n+2)=o(N),                   \tag{3}
\]
setting \(R(m)=0\) on even m. Merely taking absolute values of the zeros does not give (3).

## 3. Multiplicative pieces and the all-band transfer for (3)

The following uses and extends the calculation in [all-band prime strip §§2–3](../literature/03-all-band-prime-strip.md). We give the details needed for \(C_d\), forbidden factors, and the moving integer cutoff on d.

Up to pointwise error \(O(L\tau(m)/P)\), R is a linear combination or integral of
\[
  1_{m\ {\rm odd}}\sum_{\substack{d\mid m\\ d\in I}}h(d),\qquad
 I\subset(Y/P^2,Y],\quad
 h(d)=\mu(d)1_{(d,2s)=1}\prod_{p\mid d}c(p),\quad
 c(p)=1\quad\text{or}\quad c(p)=\frac{p-1}{p-2}\ (p>2),            \tag{4}
\]
with \(s\le P\) and total absolute coefficient mass \(O(\log P)\). Use the second c for J: interchange s and d, giving \(s\le P,\ d\le F/s\) and total weight \(\le S\sum_{s\le P}g(s)\ll\log P\). For \(J_*\) write the logarithm as an integral of cuts of total length \(2\log P\). In the additive term use \(1_{p\mid d}=1-1_{(p,d)=1}\) through P, of total cost \(O(\log P)\) by Mertens. Larger prime divisors contribute at most \(O(L/P)\). This explains the stated pointwise error, negligible even against absolute prime weights.

For any \(\eta>0\), the prime-minus-model contribution of **one** piece (4), on any prefix of \([1,N]\), is
\[
       \ll_{\eta,a} N L^{-1/2+\eta},                             \tag{5}
\]
with \(w=L^b\) for a large fixed b and \(\Lambda_w(n)=\prod_{p\le w}(1-1/p)^{-1}1_{p\nmid n}\) (product over the factors including the indicators). Use dyads \(x<n\le2x\) with \(\ell=\log x=L+O(\log L)\); below \(N/L^{100}\) use the divisor first moment. At each x take all standard Hughes bands \((e^{w_i},e^{cw_i}]\), \(w_i=(8c)^{i-1}\ell^\kappa,\ cw_i\le\ell^\vartheta\), where \(a<\vartheta<1/2,\ 0<\kappa<\min(a,(1-2\vartheta)/3)\). Take \(\vartheta\) close to \(1/2\), \(\kappa\) small and c large enough that
\[
 \gamma=(\vartheta-\kappa)\frac{\log c}{\log(8c)}>1/2-\eta/10,
 \qquad \gamma_a=(a-\kappa)\frac{\log c}{\log(8c)}>a-\eta/10.
\]
For \(A=100\) fix \(K_0,B_0\) as in [Hughes Theorem 12](https://arxiv.org/html/2612.15815v1#S1), \(b>B_0\). In its second estimate, with \(\nu=2\), \(A_J\) consists of u made of one prime from each of \(K_0\) selected bands and the inner range is \(x<ut-2\le 2x\). It gives
\[
 \sum_t\left|\sum_{u\in A_J,\ x<ut-2\le2x}\xi(u)(\Lambda-\Lambda_w)(ut-2)\right|
       \ll x\ell^{-100}
\]
uniformly in products \(\xi(u)=\prod_{p\mid u}\xi_p,\ |\xi_p|\le1\), with \(\ell^{B_0}\le w\le\exp(\ell^{1-\kappa})\). In particular the **t** multiplier may be arbitrary after clipping. No varying shift or arithmetic progression on the prime is used.

**Heavy part.** On \(m=n+2\) having at least \(K_0\) occupied bands, first replace \(1_I(d)\) by \(d^{iv}\) for any real v. The resulting
\[
 G_v(m)=1_{m\ {\rm odd}}\sum_{d\mid m}h(d)d^{iv}
\]
is multiplicative with \(|G_v(m)|\ll(\log L)\tau(m)\) and \(|G_v(p)|\le3\). For a set J of \(K_0\) bands use \(\xi_p=G_v(p)/3\) and
\[
 \Gamma_J(t)=3^{K_0}G_v(t)
 1_{\omega_i(t)=0\ (i<\max J,\ i\notin J)}
 \prod_{i\in J}(1+\omega_i(t))^{-1},
\]
where \(\omega_i(t)\) counts the distinct prime divisors of t in band i. Off repeated band primes, summing \(\xi(u)\Gamma_J(t)\) over \(ut=m,\ u\in A_J\), then J, gives \(G_v(m)\) on this heavy set and zero outside: J must be the first occupied \(K_0\) bands and the multiplicity is exactly canceled. Clip \(\Gamma_J\) radially at \(\ell^{30}\); after the theorem restore this norm and pay \(O((1+\log\ell)^{K_0})\) choices. Clipping implies \(\tau(m)>\ell^{28}\) eventually. There are at most \(\tau(m)\) decompositions across all J; hence the clipped loss against absolute prime and model weights is
\(\ll \ell^{2-28}\sum_{m\le3x+2}\tau(m)^3\ll x\ell^{-19}\).
The \(O(x e^{-\ell^\kappa})\) m with repeated band primes cost less than any log power by Cauchy and the fourth divisor moment. This proves a heavy bound \(O(x\ell^{-18})\) uniformly in v and s.

To restore \(1_I(d)\), for each endpoint whose included integers end at q take a smooth function of \(y=\log d\) equal to 1 on \([0,\log q]\), zero on \(y\le-1\) and \(y\ge\log q+1/(4Y)\), using fixed rescaled smooth steps. It gives the exact integer cut. Its value and first two derivatives have \(L^1\) norms \(O(L),O(1),O(Y)\). Fourier inversion therefore costs \(O(L)\) by splitting the integral at frequencies 1 and Y. Empty cuts are zero. This uniform transfer handles the \(F/s\) endpoint **without** an independent selection for every t.

**Light part.** Omit fewer than \(K_0\) occupied bands, and on the rest avoid every band prime in m. Writing \(m=Bd\), necessarily \(B\le P^2\), and B and d both avoid these primes. For each odd B the Selberg calculation [(S) here](../literature/03-extended-strip.md) applies: on \(d\asymp x/B\) forbid \(Bd-2=0\bmod p\) for odd \(p\le x^{.01},\ p\nmid B\), and \(d=0\bmod p\) at the non-omitted bands. These are distinct residues, and no remaining band prime divides B. The count for prime \(Bd-2\) is
\[
 \ll x\ell^{-1-\gamma}/\varphi(B)+x^{.2+o(1)}.
\]
Higher prime powers across all B cost \(x^{1/2+o(1)}\). Against the model just avoid the band primes on d, costing \(O(x\ell^{-\gamma}/B+x^{.2+o(1)})\) before normalization. The product saving uses Mertens: the non-omitted bands have reciprocal mass \(\gamma\log L+O(1)\). Likewise complete non-omitted bands ending below \(P^2\) have reciprocal mass \(\gamma_a\log L+O(1)\). Thus
\[
 \sum_{B\le P^2,\ B\ {\rm avoids\ the\ remaining\ bands}}\frac1{\varphi(B)}
 \ll (\log P)L^{-\gamma_a}\ll L^{\eta/10},
\]
by the Euler product with local nonconstant mass \(p/(p-1)^2\). The logarithmic prime weight cancels \(\ell^{-1}\), while the model normalization, bound on h, and choices of omissions cost only powers of \(\log L\). Summing the dyads gives (5). Prefix uniformity allows partial summation against b(n), of variation at most 2. After the \(O(\log P)\) combination in (4), choose \(\eta<1/2-a\).

## 4. The model with forbidden factors

For clarity, the unweighted Möbius BV statement alone does not directly include h of (4). Here is the short convolution needed. Work on the same dyad, with odd \(B\le P^2\) fixed, \(M=x/B,\ d\asymp M,\ m=Bd\). The small-prime exclusions of the model concern \(Bd-2\). Truncate them by Bonferroni at \(\lfloor\log L\rfloor\) factors. The next-level absolute bound in [R11 §4](../../round11/lead/paper-only-hughes-strips.md) remains \(O_A(ML^{-A})\) for every fixed A after the extra factor \(\sup |h|\ll\log L\). Each retained odd modulus \(e\le w^{\log L+1}\) with \((B,e)=1\) selects a reduced class \(B d\equiv2\bmod e\), the others give nothing. Odd d is included in h. The interval imposed by (4) is common to all e.

Write \(h=\mu*u_s\) by Dirichlet convolution. At any prime power \(p^j,\ j\ge1\), the coefficient \(u_s(p^j)\) equals 1 for \(p\mid 2s\) and \(1-c(p)\) otherwise. Thus, uniformly for \(s\le P\),
\[
 \sum_{r\ge1}|u_s(r)|r^{-1+1/\log P}\ll(\log P)^{O(1)}.
\]
Indeed off \(2s\) the Euler product converges uniformly since \(|1-c(p)|\le1/(p-2)\); on \(2s\) the primes are \(\le P\) and \(p^{1/\log P}\le e^{1}\) (Euler's number). The tail \(r>M^{1/4}\) in the unshifted harmonic sum is therefore \(\ll(\log P)^{O(1)}\exp(-\log M/(4\log P))\). Even paying all \(w^{\log L+1}=\exp(O((\log L)^2))\) moduli absolutely by \(O(M/r)\) possible multiples in the dyad, that tail is negligible to any log power.

For \(r\le M^{1/4}\), write \(d=ru\). If \((r,e)>1\) there is no solution, else u occupies one reduced class modulo e. Apply the [Möbius BV estimate (2)](../../round11/lead/paper-only-hughes-strips.md) at scale \(M/r\) to the common interval, with \(w^{\log L+1}\) smaller than its allowed level. This yields \(O_A((M/r)L^{-A})\) after summing the absolute errors over e. Sum with \(|u_s(r)|\), then over B using \(\sum_{B\le P^2}1/B\ll\log P\). The normalization and the total mass in (4) are absorbed by arbitrary log savings. Partial summation again permits the weight b(n). This proves (3), and therefore (1).

## 5. The original large-f groups really are removed

One can also compare directly to the *full* Turán coefficients, not just the k-truncated version. For odd squarefree \(f\le F\), the full coefficient is
\[
 A_f=\frac{\mu(f)}{\varphi(f)}
       \sum_{h\le Y/f,\ (h,2f)=1}
       \frac{\mu(h)}{\varphi(h)}\log\frac{Y}{fh}
     =\frac{\mu(f)}{\varphi(f)}\big(C_f+O_A(L^{-A})\big).          \tag{6}
\]
Here is uniformity when \(Y/f\) is only \(\ge P\). The series inside, before the logarithm, is \(\zeta(1+z)^{-1}D_f(z)\), where
\[
 D_f(z)=\prod_{p\mid2f}(1-p^{-1-z})^{-1}
  \prod_{p\nmid2f}\frac{1-p^{-z}/(p-1)}{1-p^{-1-z}}.
\]
It has \(D_f(0)=C_f\). Its coefficients have absolute harmonic-free mass at z=0 of \(O(\log L)\), by the split at L. Their \(\delta=a/2\) moment is \(\ll\exp(O_\delta(L^\delta))\), as in §2. Hence truncating the D coefficient variable at \((Y/f)^{1/2}\) costs \(O_A(L^{-A})\) even with a trivial log-squared loss. On the rest use
\(\sum_{v\le t}\mu(v)\log(t/v)/v=1+O_C((\log t)^{-C})\)
from classical PNT with arbitrary log savings and \(1/\zeta(1+z)=z+O(z^2)\), taking C large since \(\log t\ge L^a/2\). This proves (6).

To pay the error in (6) use **primitive grouping first**, not the absolute values of individual zeros:
\[
 \sum_{f\le Y,\ f\ {\rm odd\ squarefree}}\frac{|U_f|}{\varphi(f)}
 \ll L\sum_{d\le Y,\ d\ {\rm odd\ squarefree}}\frac{|V_d|}{\varphi(d)}
 \ll N L^{O(1)} .
\]
Indeed inversion costs \(\sum_{h\le Y}1/\varphi(h)\ll L\); the V identity of §2 then costs only the scalar \(K(1)\), the summed remainders, and \(\sum_{n\le N}\Lambda(n)\tau(n+2)\ll NL^2\). Thus subtracting (1) from [Turán window (2)](turan-window.md) proves
\[
                       \sum_{Y/P<f\le Y} A_f U_f=o(N).
\]
This is a **signed** deletion, not an absolute sum over those f. It is not obtained by interchanging f and k in the old strip argument. Nothing here bounds the remaining signed sum at polynomial conductor scales strictly between \(N^{1/2}\) and N by the margin required for twins.
